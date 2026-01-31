function deletePost(postId) {
  fetch("/delete-post", {
    method: "POST",
    body: JSON.stringify({ postId: postId }),
    headers: { "Content-Type": "application/json" }
  }).then(res => {
    if (res.ok) {
      window.location.reload(); // reload page to reflect deletion
    } else {
      alert("Failed to delete post");
    }
  });
}