<?php
if ($_SERVER[REQUEST_METHOD] === "POST"):
  $n_1 = htmlspecialchar(["n_1"] ?? '');
  $n_2 = htmlspecialchar(["n_2"] ?? '');
  echo $n_1, $n_2;
?>
