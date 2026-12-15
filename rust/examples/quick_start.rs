use crawlora_netshort::{Client, ModelNetshortHomeResponseDoc, NetshortHomeParams};

#[tokio::main]
async fn main() -> Result<(), Box<dyn std::error::Error>> {
    let api_key = std::env::var("CRAWLORA_API_KEY")?;
    let client = Client::new(api_key)?;
    let response = client
        .netshort
        .home(NetshortHomeParams {
            ..Default::default()
        })
        .await?;
    let data: ModelNetshortHomeResponseDoc = response.into_json()?;
    println!("{data:#?}");
    Ok(())
}
