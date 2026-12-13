def function(n):
    if n==0:
        return
    function(n-1)
    print(n)
function(5)