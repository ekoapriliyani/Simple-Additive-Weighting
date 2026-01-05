<?php 
if (auth()->user()->role !== 'admin') {
    abort(403, 'Access denied');
}

?>


