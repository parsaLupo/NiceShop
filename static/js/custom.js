function sendArticlecomment(article_id){
    var comment = $('#commentText').val();
    var parent_id=$('#parent_id').val()
    $.get('/articles/add-article-comment',{
       article_comment: comment,
       article_id:article_id,
        parent_id:parent_id
    }).then(res=>{
        console.log(res);
        $('#comments_area').html(res);
        $('#commentText').val('');
        $('#parent_id').val('');
        document.getElementById('comments_area').scrollIntoView({behavior:'smooth'})
        if(parent_id !== null && parent_id !==''){
             document.getElementById('single_comment_box_' + parent_id).scrollIntoView({behavior:'smooth'})
        }else{
             document.getElementById('comments_area').scrollIntoView({behavior:'smooth'})
        }
    })
}

function fillparentid(parent_id){
 $('#parent_id').val(parent_id)
  document.getElementById('comment_form').scrollIntoView({behavior:'smooth'})
}

function show_large_image(imagesrc){
    console.log(imagesrc)
    $('#main_image').attr('src',imagesrc)
}

function addproducttoorder(product_id){
    const product_count=$('#product_count').val()
    console.log(product_id)
    $.get('/order/add-to-order?product_id=' + product_id + '&count='+product_count).then(res=>{

        Swal.fire({
                title:'اعلان',
                 text:res.text,
                icon: res.icon,
                showCancelButton:false,
                confirmButtonColor: "#3085d6",
                cancelButtonColor: "#d33",
                confirmButtonText: res.confirm_button_text
                 }).then((result) => {
                     if (result.isConfirmed && res.status==='not auth') {
                         window.location.href= '/login';
  }
});

    })
}

function removeorderdetail(detail_id){
    $.get('/user/remove-order-detail?detail_id='+detail_id).then(res=>{
        if(res.status === 'success'){
            $('#order-detail-content').html(res.body)
        }
    })
}

function changeorderdetail(detail_id,state){
        $.get('/user/change-order-detail?detail_id='+detail_id + '&state=' + state).then(res=>{
        if(res.status === 'success'){
            $('#order-detail-content').html(res.body)
        }
    })

}