$(document).ready( function () {
    var domain = 'https://master.zeelinfotech.co.in/api/v1/';
//    var domain = 'http://127.0.0.1:8000/api/v1/';

  $("#search-recharge").on("keyup", function() {
    var value = $(this).val().toLowerCase();
    $("#eway-recharge-body tr").filter(function() {
      $(this).toggle($(this).text().toLowerCase().indexOf(value) > -1)
    });
  });

    $("#searchbox").on("keyup", function() {
        if ($("#searchbox").val().length == 0){
            $("#searchform").submit();
        }
    });

    $('#eway-recharge-edit-form').on('submit', function(e){
        e.preventDefault();
        var recharge = $("#originalbalance").val();
        var months = $("#months").val();
        var str = "Please confirm details <br><br>"
            + "Recharge: " + recharge
            + "<br>Subscription months: " + months;
        $("#eway-recharge-edit-modal .modal-body").html(str);
        $('#eway-recharge-edit-modal').modal('show');
        $(".modal-footer").removeAttr("hidden");
    });

    $('#confirm-eway-recharge-edit').click(function(){
        var clientid = $('#clientid').val();
        var balance = $('#originalbalance').val();
        var months = $('#months').val();
        $.ajax({
            url: domain+'ewayrecharge/'+clientid,
            dataType: 'json',
            type: 'PUT',
            data: {
                    "clientid": clientid,
                    "original_balance": balance,
                    "subscription_months": months
                },
            success: function (response,status,xhr) {
                $("#error-msg").attr("hidden")
                var str = "<p class='success text-success success-icon'><i class='fa-solid fa-circle-check'></i></p><p class='success-msg'>Recharge successful!</p>";
                $("#eway-recharge-edit-modal .modal-body").html(str);
                $(".modal-footer").attr("hidden", true);
                setTimeout(function(){
                    $('#eway-recharge-edit-modal').modal('hide');
                    location.reload();
                }, 2000);
            },
            error: function (response,status,xhr) {
                $("#error-msg").empty();
                $('#eway-recharge-edit-modal').modal('hide');
                $.each(response.responseJSON, function(i, value){
                    $("#error-msg").append("<p><strong>"+i.replace('original_balance','Recharge').replace('subscription_months','Months')+": </strong></p>");
                     $.each(value, function(j, msg){
                           $("#error-msg").append("<span>"+msg+"</span>");
                     })
                })
                $("#error-msg").removeAttr("hidden")
            }
        });
    });

    $('#eway-recharge-utlize-form').on('submit', function(e){
        e.preventDefault();
        var utilize = $("#utilize").val();
        var str = "Please confirm details <br><br>"
            + "Utilize: " + utilize
        $("#eway-recharge-utilize-modal .modal-body").html(str);
        $('#eway-recharge-utilize-modal').modal('show');
        $(".modal-footer").removeAttr("hidden");
    });

    $('#confirm-eway-recharge-utilize').click(function(){
        var clientid = $('#utilizeclientid').val();
        var utilize = $('#utilize').val();
        $.ajax({
            url: domain+'ewayrecharge/'+clientid+'/utilize',
            dataType: 'json',
            type: 'POST',
            data: {
                    "used_balance": utilize,
                },
            success: function (response,status,xhr) {
                $("#error-msg-utilize").attr("hidden")
                var str = "<p class='success text-success success-icon'><i class='fa-solid fa-circle-check'></i></p><p class='success-msg'>Utilized successfully!</p>";
                $("#eway-recharge-utilize-modal .modal-body").html(str);
                $(".modal-footer").attr("hidden", true);
                setTimeout(function(){
                    $('#eway-recharge-utilize-modal').modal('hide');
                    location.reload();
                }, 2000);
            },
            error: function (response,status,xhr) {
                $("#error-msg-utilize").empty();
                $('#eway-recharge-utilize-modal').modal('hide');
                $.each(response.responseJSON, function(i, value){
                    $("#error-msg-utilize").append("<p><strong>"+i+": </strong></p>");
                     $.each(value, function(j, msg){
                           $("#error-msg-utilize").append("<span>"+msg+"</span>");
                     })
                })
                $("#error-msg-utilize").removeAttr("hidden")
            }
        });
    });

    $('#eway-recharge-create-form').on('submit', function(e){
        e.preventDefault();
        var recharge = $("#originalbalance").val();
        var months = $("#months").val();
        var clientid = $("#clientid").val();
        var clientname = $("#clientid option:selected").text();

        var str = "Please confirm details <br><br>"
            + "Client: " + clientname + " - " + clientid
            + "<br>Recharge: " + recharge
            + "<br>Subscription months: " + months;
        $("#eway-recharge-create-modal .modal-body").html(str);
        $('#eway-recharge-create-modal').modal('show');
        $(".modal-footer").removeAttr("hidden");
    });

    $('#confirm-eway-recharge-create').click(function(){
            var recharge = $("#originalbalance").val();
            var months = $("#months").val();
            var clientid = $("#clientid").val();
            var clientname = $("#clientid option:selected").text();

            $.ajax({
                url: domain+'ewayrecharge',
                dataType: 'json',
                type: 'POST',
                data: {
                        "clientid": clientid,
                        "original_balance": recharge,
                        "subscription_months": months
                },
                success: function (response,status,xhr) {
                    $("#error-msg").attr("hidden")
                    var str = "<p class='success text-success success-icon'><i class='fa-solid fa-circle-check'></i></p><p class='success-msg'>Recharge successful!</p>";
                    $("#eway-recharge-create-modal .modal-body").html(str);
                    $(".modal-footer").attr("hidden", true);
                    setTimeout(function(){
                        $('#eway-recharge-create-modal').modal('hide');
                        location.reload();
                    }, 2000);
                },
                error: function (response,status,xhr) {
                    $("#error-msg").empty();
                    $('#eway-recharge-create-modal').modal('hide');
                    $.each(response.responseJSON, function(i, value){
                        $("#error-msg").append("<p><strong>"+i.replace('original_balance','Recharge').replace('subscription_months','Months').replace('clientid','Client')+": </strong></p>");
                         $.each(value, function(j, msg){
                               $("#error-msg").append("<span>"+msg+"</span>");
                         })
                    })
                    $("#error-msg").removeAttr("hidden")
                }
            });
        });


      $("#search-party").on("keyup", function() {
        var value = $(this).val().toLowerCase();
        $("#party-body tr").filter(function() {
          $(this).toggle($(this).text().toLowerCase().indexOf(value) > -1)
        });
      });



    $("#whatsapp-search-recharge").on("keyup", function() {
        var value = $(this).val().toLowerCase();
        $("#whatsapp-recharge-body tr").filter(function() {
          $(this).toggle($(this).text().toLowerCase().indexOf(value) > -1)
        });
    });

    $('#whatsapp-recharge-edit-form').on('submit', function(e){
        e.preventDefault();
        var recharge = $("#originalbalance").val();
        var months = $("#months").val();
        var str = "Please confirm details <br><br>"
            + "Recharge: " + recharge
            + "<br>Subscription months: " + months;
        $("#whatsapp-recharge-edit-modal .modal-body").html(str);
        $('#whatsapp-recharge-edit-modal').modal('show');
        $(".modal-footer").removeAttr("hidden");
    });

    $('#confirm-whatsapp-recharge-edit').click(function(){
        var clientid = $('#clientid').val();
        var balance = $('#originalbalance').val();
        var months = $('#months').val();
        $.ajax({
            url: domain+'whatsapprecharge/'+clientid,
            dataType: 'json',
            type: 'PUT',
            data: {
                    "clientid": clientid,
                    "original_balance": balance,
                    "subscription_months": months
                },
            success: function (response,status,xhr) {
                $("#error-msg").attr("hidden")
                var str = "<p class='success text-success success-icon'><i class='fa-solid fa-circle-check'></i></p><p class='success-msg'>Recharge successful!</p>";
                $("#whatsapp-recharge-edit-modal .modal-body").html(str);
                $(".modal-footer").attr("hidden", true);
                setTimeout(function(){
                    $('#whatsapp-recharge-edit-modal').modal('hide');
                    location.reload();
                }, 2000);
            },
            error: function (response,status,xhr) {
                $("#error-msg").empty();
                $('#whatsapp-recharge-edit-modal').modal('hide');
                $.each(response.responseJSON, function(i, value){
                    $("#error-msg").append("<p><strong>"+i.replace('original_balance','Recharge').replace('subscription_months','Months')+": </strong></p>");
                     $.each(value, function(j, msg){
                           $("#error-msg").append("<span>"+msg+"</span>");
                     })
                })
                $("#error-msg").removeAttr("hidden")
            }
        });
    });

    $('#whatsapp-recharge-utlize-form').on('submit', function(e){
        e.preventDefault();
        var utilize = $("#utilize").val();
        var str = "Please confirm details <br><br>"
            + "Utilize: " + utilize
        $("#whatsapp-recharge-utilize-modal .modal-body").html(str);
        $('#whatsapp-recharge-utilize-modal').modal('show');
        $(".modal-footer").removeAttr("hidden");
    });

    $('#confirm-whatsapp-recharge-utilize').click(function(){
        var clientid = $('#utilizeclientid').val();
        var utilize = $('#utilize').val();
        $.ajax({
            url: domain+'whatsapprecharge/'+clientid+'/utilize',
            dataType: 'json',
            type: 'POST',
            data: {
                    "used_balance": utilize,
                },
            success: function (response,status,xhr) {
                $("#error-msg-utilize").attr("hidden")
                var str = "<p class='success text-success success-icon'><i class='fa-solid fa-circle-check'></i></p><p class='success-msg'>Utilized successfully!</p>";
                $("#whatsapp-recharge-utilize-modal .modal-body").html(str);
                $(".modal-footer").attr("hidden", true);
                setTimeout(function(){
                    $('#whatsapp-recharge-utilize-modal').modal('hide');
                    location.reload();
                }, 2000);
            },
            error: function (response,status,xhr) {
                $("#error-msg-utilize").empty();
                $('#whatsapp-recharge-utilize-modal').modal('hide');
                $.each(response.responseJSON, function(i, value){
                    $("#error-msg-utilize").append("<p><strong>"+i+": </strong></p>");
                     $.each(value, function(j, msg){
                           $("#error-msg-utilize").append("<span>"+msg+"</span>");
                     })
                })
                $("#error-msg-utilize").removeAttr("hidden")
            }
        });
    });

    $('#whatsapp-recharge-create-form').on('submit', function(e){
        e.preventDefault();
        var recharge = $("#originalbalance").val();
        var months = $("#months").val();
        var clientid = $("#clientid").val();
        var clientname = $("#clientid option:selected").text();

        var str = "Please confirm details <br><br>"
            + "Client: " + clientname + " - " + clientid
            + "<br>Recharge: " + recharge
            + "<br>Subscription months: " + months;
        $("#whatsapp-recharge-create-modal .modal-body").html(str);
        $('#whatsapp-recharge-create-modal').modal('show');
        $(".modal-footer").removeAttr("hidden");
    });

    $('#confirm-whatsapp-recharge-create').click(function(){
        var recharge = $("#originalbalance").val();
        var months = $("#months").val();
        var clientid = $("#clientid").val();
        var clientname = $("#clientid option:selected").text();

        $.ajax({
            url: domain+'whatsapprecharge',
            dataType: 'json',
            type: 'POST',
            data: {
                    "clientid": clientid,
                    "original_balance": recharge,
                    "subscription_months": months
            },
            success: function (response,status,xhr) {
                $("#error-msg").attr("hidden")
                var str = "<p class='success text-success success-icon'><i class='fa-solid fa-circle-check'></i></p><p class='success-msg'>Recharge successful!</p>";
                $("#whatsapp-recharge-create-modal .modal-body").html(str);
                $(".modal-footer").attr("hidden", true);
                setTimeout(function(){
                    $('#whatsapp-recharge-create-modal').modal('hide');
                    location.reload();
                }, 2000);
            },
            error: function (response,status,xhr) {
                $("#error-msg").empty();
                $('#whatsapp-recharge-create-modal').modal('hide');
                $.each(response.responseJSON, function(i, value){
                    $("#error-msg").append("<p><strong>"+i.replace('original_balance','Recharge').replace('subscription_months','Months').replace('clientid','Client')+": </strong></p>");
                     $.each(value, function(j, msg){
                           $("#error-msg").append("<span>"+msg+"</span>");
                     })
                })
                $("#error-msg").removeAttr("hidden")
            }
        });
    });

    $('.select2').select2();
});