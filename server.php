<?php
if ($_SERVER['REQUEST_METHOD'] === "POST"){
  $n_1 = (int)$_POST["n_1"];
  $n_2 = (int)$_POST["n_2"];
  echo $n_1, $n_2;
}
?>
