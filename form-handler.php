<?php
/**
 * KEE启英官网 · 询价表单后端
 * 接收 POST 表单 -> 通过腾讯企业邮箱 SMTP(SSL) 发送询价到 panjie@kee-qy.com
 * 自包含实现，无需 PHPMailer / composer，仅需 PHP openssl 扩展（宝塔PHP默认已开）。
 *
 * 部署：将此文件放到网站根目录（与 contact/index.html 同级），
 *       并把下方 $smtp_pass 替换为你的企业邮箱 SMTP 授权码。
 */

// ============ 配置区（部署前必改） ============
$smtp_host = 'ssl://smtp.exmail.qq.com'; // 腾讯企业邮箱 SMTP（SSL）
$smtp_port = 465;
$smtp_user = 'lixiang1@kee-qy.com';       // 发件邮箱（即企业邮箱完整地址，SMTP 授权码所属账号）
$smtp_pass = 'p9DRXqrbAQFjjSH7';      // ★ 企业邮箱 SMTP 授权码（非登录密码，后台获取）
$mail_to   = 'lixiang1@kee-qy.com';        // 收件邮箱（先收于此账号，验证后可改回 panjie@kee-qy.com）
$site_name = 'KEE启英';
$allowed_hosts = array('kee-qy.com', 'www.kee-qy.com'); // 允许的 Referer 来源
// =============================================

header('Content-Type: application/json; charset=utf-8');

// 仅接受 POST
if ($_SERVER['REQUEST_METHOD'] !== 'POST') {
    http_response_code(405);
    echo json_encode(array('ok' => false, 'msg' => '请求方式错误'));
    exit;
}

// Honeypot：隐藏字段被填 = 机器人，返回假成功迷惑之
if (!empty($_POST['website'])) {
    echo json_encode(array('ok' => true, 'msg' => 'ok'));
    exit;
}

// Referer 来源校验，防止被站外滥用
$referer = isset($_SERVER['HTTP_REFERER']) ? $_SERVER['HTTP_REFERER'] : '';
$referer_ok = false;
foreach ($allowed_hosts as $h) {
    if (stripos($referer, $h) !== false) { $referer_ok = true; break; }
}
if (!$referer_ok) {
    echo json_encode(array('ok' => false, 'msg' => '来源校验失败'));
    exit;
}

// 取并清理字段
$name   = trim(strip_tags($_POST['name']   ?? ''));
$phone  = trim(strip_tags($_POST['phone']  ?? ''));
$model  = trim(strip_tags($_POST['model']  ?? ''));
$detail = trim(strip_tags($_POST['detail'] ?? ''));

// 必填校验
if ($name === '' || $phone === '' || $model === '') {
    echo json_encode(array('ok' => false, 'msg' => '必填项（称呼、联系电话、所需型号）未填写'));
    exit;
}
if (!preg_match('/^[0-9\-\+\s]{6,20}$/', $phone)) {
    echo json_encode(array('ok' => false, 'msg' => '电话格式不正确'));
    exit;
}

// 简单限频：同一 IP 60 秒内最多提交 1 次
$ip = isset($_SERVER['REMOTE_ADDR']) ? $_SERVER['REMOTE_ADDR'] : 'unknown';
$cache = sys_get_temp_dir() . '/kee_form_' . md5($ip) . '.txt';
if (file_exists($cache) && (time() - filemtime($cache)) < 60) {
    echo json_encode(array('ok' => false, 'msg' => '提交过于频繁，请稍后再试'));
    exit;
}
@touch($cache);

$subject = '【网站询价】' . $name . ' - ' . $model;
$body = "您收到一条来自官网的询价：\n\n"
      . "称呼：{$name}\n"
      . "电话：{$phone}\n"
      . "型号/规格：{$model}\n"
      . "需求描述：{$detail}\n\n"
      . "提交时间：" . date('Y-m-d H:i:s') . "\n"
      . "来源IP：{$ip}\n";

if (send_smtp_mail($smtp_host, $smtp_port, $smtp_user, $smtp_pass, $smtp_user, $mail_to, $subject, $body)) {
    echo json_encode(array('ok' => true, 'msg' => '提交成功！我们已收到您的询价，会尽快与您联系。'));
} else {
    echo json_encode(array('ok' => false, 'msg' => '邮件发送失败，请稍后重试或直接电话联系。'));
}

/**
 * 极简 SMTP 发送（SSL/TLS，AUTH LOGIN）
 */
function send_smtp_mail($host, $port, $user, $pass, $from, $to, $subject, $body) {
    $sock = @stream_socket_client($host . ':' . $port, $errno, $errstr, 10);
    if (!$sock) return false;

    $get_line = function($s) {
        $r = '';
        while (($l = @fgets($s, 512)) !== false) {
            $r .= $l;
            if (isset($l[3]) && $l[3] === ' ') break;
        }
        return $r;
    };
    $cmd = function($s, $c) use ($get_line) {
        @fwrite($s, $c . "\r\n");
        return $get_line($s);
    };

    $get_line($sock); // 读取服务器欢迎语
    $cmd($sock, 'EHLO kee-qy.com');
    $r = $cmd($sock, 'AUTH LOGIN');
    if (substr($r, 0, 3) !== '235') {
        @fwrite($sock, base64_encode($user) . "\r\n");
        $get_line($sock);
        @fwrite($sock, base64_encode($pass) . "\r\n");
        $auth = $get_line($sock);
        if (substr($auth, 0, 3) !== '235') { @fclose($sock); return false; }
    }
    $cmd($sock, 'MAIL FROM:<' . $from . '>');
    $cmd($sock, 'RCPT TO:<' . $to . '>');
    $cmd($sock, 'DATA');

    $headers = 'From: =?UTF-8?B?' . base64_encode('KEE启英官网') . '?= <' . $from . ">\r\n"
             . 'To: <' . $to . ">\r\n"
             . 'Subject: =?UTF-8?B?' . base64_encode($subject) . "?=\r\n"
             . "MIME-Version: 1.0\r\n"
             . "Content-Type: text/plain; charset=UTF-8\r\n"
             . "Content-Transfer-Encoding: 8bit\r\n";

    @fwrite($sock, $headers . "\r\n" . $body . "\r\n.\r\n");
    $get_line($sock);
    $cmd($sock, 'QUIT');
    @fclose($sock);
    return true;
}
