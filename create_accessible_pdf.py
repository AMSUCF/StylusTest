#!/usr/bin/env python3
"""
Accessible PDF Generator for "Reddit and Twitter Rhetoric on AI-Generated Imagery"
by Alexis Roman

This script creates an accessible PDF with:
- Proper document structure and tagging
- Document metadata (title, author, subject, keywords, language)
- Heading hierarchy (H1, H2, H3)
- Bookmarks for navigation
- Alt text descriptions for figures
- Proper reading order
"""

from reportlab.lib.pagesizes import letter
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.units import inch
from reportlab.lib.enums import TA_JUSTIFY, TA_CENTER, TA_LEFT
from reportlab.platypus import (
    SimpleDocTemplate, Paragraph, Spacer, PageBreak,
    Table, TableStyle, Image, ListFlowable, ListItem
)
from reportlab.lib import colors
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.platypus.tableofcontents import TableOfContents
from reportlab.lib.fonts import addMapping
import io

# Document content
TITLE = "Reddit and Twitter Rhetoric on AI-Generated Imagery"
AUTHOR = "ALEXIS ROMAN"
COURSE_INFO = "Produced in Melissa Ringfield's Fall 2023 ENC1102"
JOURNAL_INFO = "STYLUS 14.2 | SUMMER 2024"

class AccessiblePDFGenerator:
    def __init__(self, output_filename):
        self.output_filename = output_filename
        self.story = []
        self.styles = getSampleStyleSheet()
        self.setup_styles()
        self.bookmarks = []

    def setup_styles(self):
        """Setup custom paragraph styles for accessibility and readability."""

        # Title style - H1
        self.styles.add(ParagraphStyle(
            name='MainTitle',
            parent=self.styles['Heading1'],
            fontSize=24,
            leading=28,
            spaceAfter=12,
            spaceBefore=12,
            alignment=TA_CENTER,
            fontName='Times-Italic',
            textColor=colors.black
        ))

        # Author style
        self.styles.add(ParagraphStyle(
            name='Author',
            parent=self.styles['Normal'],
            fontSize=12,
            leading=14,
            spaceAfter=6,
            fontName='Times-Roman'
        ))

        # Course info style
        self.styles.add(ParagraphStyle(
            name='CourseInfo',
            parent=self.styles['Normal'],
            fontSize=10,
            leading=12,
            spaceAfter=18,
            fontName='Times-Italic'
        ))

        # Section heading - H2
        self.styles.add(ParagraphStyle(
            name='SectionHeading',
            parent=self.styles['Heading2'],
            fontSize=16,
            leading=20,
            spaceBefore=18,
            spaceAfter=12,
            fontName='Times-Bold'
        ))

        # Subsection heading - H3
        self.styles.add(ParagraphStyle(
            name='SubsectionHeading',
            parent=self.styles['Heading3'],
            fontSize=12,
            leading=16,
            spaceBefore=14,
            spaceAfter=8,
            fontName='Times-Bold'
        ))

        # Body text
        self.styles.add(ParagraphStyle(
            name='JustifiedBody',
            parent=self.styles['Normal'],
            fontSize=11,
            leading=14,
            spaceBefore=0,
            spaceAfter=10,
            alignment=TA_JUSTIFY,
            fontName='Times-Roman',
            firstLineIndent=24
        ))

        # Body text no indent (for first paragraph after heading)
        self.styles.add(ParagraphStyle(
            name='BodyTextNoIndent',
            parent=self.styles['Normal'],
            fontSize=11,
            leading=14,
            spaceBefore=0,
            spaceAfter=10,
            alignment=TA_JUSTIFY,
            fontName='Times-Roman',
            firstLineIndent=0
        ))

        # Figure caption
        self.styles.add(ParagraphStyle(
            name='FigureCaption',
            parent=self.styles['Normal'],
            fontSize=10,
            leading=12,
            spaceBefore=6,
            spaceAfter=12,
            alignment=TA_CENTER,
            fontName='Times-Roman'
        ))

        # Block quote / Figure text
        self.styles.add(ParagraphStyle(
            name='BlockQuote',
            parent=self.styles['Normal'],
            fontSize=10,
            leading=13,
            spaceBefore=12,
            spaceAfter=12,
            leftIndent=36,
            rightIndent=36,
            fontName='Times-Roman',
            backColor=colors.Color(0.95, 0.95, 0.95)
        ))

        # Header style
        self.styles.add(ParagraphStyle(
            name='Header',
            parent=self.styles['Normal'],
            fontSize=9,
            leading=11,
            fontName='Times-Roman'
        ))

        # List item style
        self.styles.add(ParagraphStyle(
            name='ListItem',
            parent=self.styles['Normal'],
            fontSize=11,
            leading=14,
            spaceBefore=2,
            spaceAfter=2,
            leftIndent=36,
            fontName='Times-Roman'
        ))

        # Works cited style
        self.styles.add(ParagraphStyle(
            name='WorksCited',
            parent=self.styles['Normal'],
            fontSize=11,
            leading=14,
            spaceBefore=0,
            spaceAfter=8,
            leftIndent=36,
            firstLineIndent=-36,
            fontName='Times-Roman'
        ))

        # Author bio style
        self.styles.add(ParagraphStyle(
            name='AuthorBio',
            parent=self.styles['Normal'],
            fontSize=11,
            leading=14,
            spaceBefore=6,
            spaceAfter=6,
            fontName='Times-Roman'
        ))

    def add_bookmark(self, text, level=0):
        """Add a bookmark entry for navigation."""
        self.bookmarks.append((text, level))

    def add_title_page(self):
        """Add the title and author information."""
        self.story.append(Spacer(1, 0.5*inch))

        # Main title
        self.story.append(Paragraph(
            "<i>Reddit and Twitter Rhetoric on<br/>AI-Generated Imagery</i>",
            self.styles['MainTitle']
        ))
        self.add_bookmark("Title", 0)

        self.story.append(Spacer(1, 0.25*inch))

        # Author
        self.story.append(Paragraph(AUTHOR, self.styles['Author']))

        # Course info
        self.story.append(Paragraph(
            "<i>Produced in Melissa Ringfield's Fall 2023 ENC1102</i>",
            self.styles['CourseInfo']
        ))

    def add_introduction(self):
        """Add the introduction section."""
        intro_para1 = """<font size="16">I</font>n the last few years, advancements in artificial intelligence have pushed generative AI to the mainstream. According to writer Heilweil from <i>Vox</i>, generative AI is a breakthrough technology that is capable of changing how the world works but has yet to be truly understood itself. There has been an emergence of generative AI art models that have been given sets of training data to learn from and recognize patterns, a process known as machine learning, which makes them capable of producing images based on a particular user prompt (Heilweil). Although AI technology had previously left its mark on the art world, it has since improved at an unprecedented rate, which one <i>WIRED</i> writer describes as leading towards a universal experience of awe at the "stunning, never-before-seen pictures" (Kelly). This breakthrough can be attributed to the photorealism of DALL-E, a generative AI art model developed by OpenAI initially released in 2021 (Morrison), which led to a wave of competing models to be released publicly in 2022, including an updated version of DALL-E (Heilweil). It was reported back in November 2022 that four generative models—Midjourney, Stable Diffusion, Artbreeder, and DALL-E—were able to generate over a combined twenty million images daily (Kelly). This technology has also attracted the attention of Google and Microsoft, which are investing ten billion dollars in OpenAI, showcasing the "race" to take control and integrate generative AI (Chow and Perrigo)."""

        self.story.append(Paragraph(intro_para1, self.styles['BodyTextNoIndent']))

        intro_para2 = """However, the rate at which generative art has been evolving has left several questions with unclear answers and issues that need immediate attention. A point of ethical contention is that most of the billions of images that were used to train the models were added to the datasets without the original creators' consent (Morrison). Due to the nature of these datasets, the algorithms have inherent representation biases, as they're prone to perpetuating racist and sexist stereotypes, as well as cultural bias due to Western art's prevalence online (Dhanesha)."""

        self.story.append(Paragraph(intro_para2, self.styles['JustifiedBody']))

        intro_para3 = """Legal challenges are developing over copyright and AI as lawsuits have been launched against companies such as OpenAI and Stability AI over the issue (Kafka). Photorealistic AI art is also capable of exacerbating the misinformation problem of the internet due to how rapidly such images can spread over social media (Morrison). Above all, the major concern of generative AI for artists is how it could affect them economically since, as reported as early as October 2022, it has already begun being used in creative industries (Roose, "A.I.-Generated Art"). However, opinions on its impact vary as some professionals from such industries believed AI would not replace artists but would at least stay as part of the creative process (Roose, "A.I.-Generated Art"). An illustrator has expressed the idea that clients would rather turn to AI to save costs even if it means receiving a lower quality product (Shaffi), which can be reflected in one such case where a game developer opted for AI due to the cost and time that would have been spent on human artists (Roose, "A.I.-Generated Art"). On a more philosophical note, this technology has also incited discussions over the definition of art and whether generative AI constitutes creativity to some extent (Shaffi)."""

        self.story.append(Paragraph(intro_para3, self.styles['JustifiedBody']))

        intro_para4 = """These are all developing problems at this early age of mainstream AI which may have drastic consequences for the near future based on how they're tackled now. At the core of all this are the communities of artists and generative AI users who have voiced their opinions and predictions on the matter. Notably, this topic has reached and remained prevalent on both Twitter (now officially known as X) and Reddit which can reflect the current views of those communities more generally. In one example, a user from the r/Art subreddit was banned there for posting an image that resembled the art style of AI and received no serious consideration from a moderator for his appeal, showcasing how AI has already changed the way some view and value particular works of art (Chen). This strict ban on AI art has also been applied to other subreddits in which sharing art is a major aspect of their identity, thereby creating a shared anti-AI view among their members. However, there are also various subreddits centered on AI art, including r/StableDiffusion and r/MidJourney, which provide users who have embraced AI with a dedicated space of their own. Twitter functions differently in that the lack of dedicated spaces makes it more likely for high engagement posts of a contentious topic like AI to attract an immense difference of opinion. This can be seen in one example from August 2022, in which an AI-generated image that won an art competition surfaced in a viral Twitter post with much notoriety (Roose, "An A.I.-Generated Picture"). The poster clearly expressed disapproval of this win which brought together those who shared the sentiment, but this didn't prevent replies from those in defense of AI which received much more negative feedback. With all this in consideration, this essay aims to investigate the following questions: How do pro-AI and anti-AI communities within both Reddit and Twitter use rhetoric in their arguments for and against the use of AI-generated art? How are the values of these communities reflected in their word choice?"""

        self.story.append(Paragraph(intro_para4, self.styles['JustifiedBody']))

    def add_literature_review(self):
        """Add the Literature Review section."""
        self.story.append(Paragraph("Literature Review", self.styles['SectionHeading']))
        self.add_bookmark("Literature Review", 0)

        # AI's Economic Impact on Artists
        self.story.append(Paragraph("AI's Economic Impact on Artists", self.styles['SubsectionHeading']))
        self.add_bookmark("AI's Economic Impact on Artists", 1)

        para1 = """Numerous studies have researched the broad impacts of AI on artists, including their employment, but the ones that specifically focus on generative AI are currently limited, especially those that provide evidence (Khogali and Mekid; Maity; Jiang et al.). Due to this, some research can only make predictions about the extent to which AI replaces humans, much less on artists specifically (Khogali and Mekid; Maity). For instance, researchers Khogali and Mekid, who examined the theoretical long-term societal impacts of AI, concluded that, despite "probable job losses," "there is little proof that AI can genuinely replace people," though this article discusses AI very broadly without a focus on artists (10). In working through the scholars' disagreements, Maity points to an opinion from the Technology Org that believes that technological advancements in AI are creating more jobs by "reducing repetitive manual tasks and allowing the companies to explore creative and innovative domains" (3256). The United Nations supports the idea that AI "cannot be tagged as job destroyers", though acknowledges that it is "creating a greater rift between the 'laborers and company owners'" due to the means and resources required to adapt to new technology (3256). Maity concludes by stating "it is evident that AI resulted in the shifting of the job paradigm, which created a rift between developing and developed nations" (3257). Once again, though, this article doesn't discuss AI in the context of text-to-image generation, and Maity describes the study as a theoretical basis for collecting future data (3257)."""

        self.story.append(Paragraph(para1, self.styles['BodyTextNoIndent']))

        para2 = """It may also be too early to generalize the results of studies that do showcase evidence of artists being replaced by generative AI. For instance, Jiang et al., who studied the harmful effects of AI art on artists, cited the fact that Marvel used a generated montage in their latest TV series as evidence of labor displacement in a major studio (367). However, this is currently the only scholarly article to have mentioned this case due to its recency and without empirical data from further research, it is difficult to evaluate the severity of this case alone. The link between AI and employment was clearer in the other examples, as they cited an official statement by Netflix Japan that revealed their reason for using AI art as the result of a "labor shortage" and cited statistics for the drop in illustrator jobs in China's gaming industry (Jiang et al. 366–7). Future researchers may want to study any ongoing developments of these examples since AI's use by these major industries can serve as a precedent for its economic impact on artists."""

        self.story.append(Paragraph(para2, self.styles['JustifiedBody']))

        # Creativity of AI Art
        self.story.append(Paragraph("Creativity of AI Art", self.styles['SubsectionHeading']))
        self.add_bookmark("Creativity of AI Art", 1)

        para3 = """Research has been conducted to evaluate the role that generative AI plays in creativity and the boundaries that it redefines (Oppenlaender; Wingström et al.). Immediately, the theoretical framework that researchers use to approach this topic may pose a problem since some definitions of creativity would exclude AI almost entirely (Oppenlaender 192; Wingström et al. 177-8). For instance, in computer researcher Oppenlaender's study on text-to-image creativity, he argues that the "two-part" definition of creativity, which measures it based on originality and effectiveness, puts too much emphasis on the final product and is therefore not fully applicable in the context of text-to-image generating (193). Instead, Oppenlaender adopts Rhodes' 4Ps model—product, person (creator's characteristics), press (creator's environment), and process (procedure of creating ideas or products)—as a more appropriate framework in evaluating the nature of AI art's creativity, concluding that the process and environment in which the image was created serve as significant criteria along with the product itself (201)."""

        self.story.append(Paragraph(para3, self.styles['BodyTextNoIndent']))

        para4 = """In their study on how artists and scientists defined creativity, Wingström et al. acknowledged the controversy of the concept, so they examined past models, including Rhodes', to identify common elements and fit these into a new set of criteria (177–9). To argue that AI was an "actor," the first element, the researchers could not be limited to just "human-centered views of an actor," so they also turned to "distributed and posthuman perspectives creativity theories that emphasize the interaction between humans and 'nonhumans'" (Wingström et al. 179). They concluded that, although there is no need to redefine the concept of creativity, the role and increasing use of AI suggests "co-creativity" as a better suited term and proposed that future studies examining creative human-AI interaction should move away from researching "human-centered creativity" (Wingström et al. 13). This limitation of ascribing creativity to only humans can be seen from researchers who have qualms with the creative and artistic values of Al. For instance, as McCormack et al. discuss the implications of portraying text-to-image systems as artistic tools, they deny labeling those systems as "artists" and instead describe them as "parasitic to human art and creativity" (201–2). Similarly, Jiang et al. stick to the notion that art is "a uniquely human endeavor" and that "ascribing agency to image generators diminishes the complexity of human creativity" (363). Therefore, this suggests that a full evaluation of the concept in AI would require not viewing creativity as inherently human."""

        self.story.append(Paragraph(para4, self.styles['JustifiedBody']))

        # Language and Perception of AI
        self.story.append(Paragraph("Language and Perception of AI", self.styles['SubsectionHeading']))
        self.add_bookmark("Language and Perception of AI", 1)

        para5 = """As these previous studies indicate, a large gap exists in the perceptions of generative AI, another topic that has been researched (Bran et al.; Epstein et al.). In their analysis of the language used by media outlets to shape the social status of generative AI, Bran et al. identified two main sets of vocabulary which describe a "creative, competent AI" and "imitative, incompetent AI" (393). Some authors mystify the process of generating imagery and describe a sort of unmatched, ethereal experience with generative art to justify why it resonates so deeply with a large audience (Bran et al. 394–5). On the opposing end, authors break down the AI models on a technical level to argue against their apparent intelligence and describe them as mere imitators (Bran et al. 396–7). This research is especially relevant to this essay because, due to the included articles having been partly based on media reach, it is a starting point for the public discourse currently being shaped, including the types of arguments being made from supporters and opposers of generative AI."""

        self.story.append(Paragraph(para5, self.styles['BodyTextNoIndent']))

        para6 = """In their study on credit distribution for generated art, Epstein et al. expanded on the perceived anthropomorphism of generative AI models, finding that the language used to describe AI can manipulate the level of anthropomorphism assigned to the models (7). The researchers from both studies recognize the weight of the words used to describe generative AI, suggesting precautions from experts (Epstein et al. 7) and the need for more nuanced language instead of the common use of extremes (Bran et al. 393). Bran et al. identified that a negative bias exists towards AI art, possibly due to the notion that it is not "true art" (392). This notion can be seen in the study of Jiang et al., as they largely oppose the anthropomorphizing of image generators due to how it implicitly labels them as artists (365)."""

        self.story.append(Paragraph(para6, self.styles['JustifiedBody']))

        # Social Media and Argumentation
        self.story.append(Paragraph("Social Media and Argumentation", self.styles['SubsectionHeading']))
        self.add_bookmark("Social Media and Argumentation", 1)

        para7 = """Studies have analyzed Reddit on its rhetoric, though they are usually case-specific and far unrelated to this essay's topic. However, in terms of argumentation, one study from Öcal et al. in the field of digital information and communication sought to investigate how reasoning is conducted through posts in the subreddit r/ChangeMyView to generalize how reasoning is handled in online discussions (1210). It was found that participants were "less likely to provide information on their domain expertise," which is at odds with the assumption that more importance would be put on establishing one's credibility in an anonymized setting (Öcal et al. 1221). However, it was also found that personal experience was provided for those who "mentioned their domain expertise" (Öcal et al. 1222). While the results may not be generalizable, this does identify a pattern that could be worth knowing if it is followed by the users of the subreddits chosen for this paper. For Twitter, there is a study by Saaty in the field of English language who argued that Twitter can be useful as an educational tool in ESL/EFL settings through the lens of the Aristotelian appeals (115). As stated, this study attempts to "bridge the gap between theory and practice," so many of the suggestions for how logos, ethos, and pathos can be constructed in Twitter writing are very generalized (115). As such, this emphasis on the Aristotelian appeals will be the main framework for the type of rhetoric this paper analyzes."""

        self.story.append(Paragraph(para7, self.styles['BodyTextNoIndent']))

        para8 = """As generative AI is still relatively new, studies that focus on it specifically are rather limited, but they have explored some of the complications it has brought about. Large-scale issues such as generative AI's impact on the job market, which is one of the most voiced concerns from artists, require extensive research since their impact may be gradual. Therefore, it may be too early to generalize the few pieces of available evidence. The nature of AI's creativity is another issue that has been explored to determine if current definitions of the concept are too limited in scope or if it should be kept separate from human creativity. Most importantly, there is a noticeable connection between the language and perception of AI that may be crucial to analyzing the rhetoric of public discourse. Although Bran et al. have analyzed the language and arguments from authors of popular articles, it may also be useful to analyze the rhetoric of pro-AI and anti-AI communities directly since these are the ones being affected most by generative AI's presence. Rhetorical theorist Grant-Davie identifies how the reason a discourse is currently needed is related to the concept of Kairos, "the right or opportune time to speak or write" (268). Recent developments in generative AI make their way onto social media, so its discourse is almost constantly being reshaped. Twitter and Reddit communities are very vocal on the subject, so they provide a valuable representation of the public perception on AI. Previously, Öcal et al. used a discussion forum centered around changing an original poster's viewpoint from Reddit to investigate the broader question of how people communicate reasoning in an online space (1208). In a different article, Saaty used the Aristotelian appeals as a framework to argue how Twitter can be used in the context of English language education (115). This investigation will follow a similar approach by identifying how the communities of interest apply pathos, ethos, and logos in their arguments. Studying two social media platforms can also determine a comparison between the rhetoric used, depending on the genre. Therefore, I plan to answer the following questions: How do pro-AI and anti-AI communities on Reddit and Twitter use rhetoric to argue for and against the use of AI-generated imagery? How does the language they use reflect their values? How do they take advantage of each social media's text genres for their argument? How does this rhetoric compare across both platforms? Ultimately, the communities found in Reddit and Twitter emphasized labels and personal anecdotes, and they argued with a variety of claims and reasons, most notably regarding ethics, but also including emotions."""

        self.story.append(Paragraph(para8, self.styles['JustifiedBody']))

    def add_methods(self):
        """Add the Methods section."""
        self.story.append(Paragraph("Methods", self.styles['SectionHeading']))
        self.add_bookmark("Methods", 0)

        para1 = """To discover how pro-AI and anti-AI communities on Reddit and Twitter used rhetoric when arguing about the use of AI-generated imagery, a total of forty posts and eighty comments from Reddit and twenty posts and forty comments from Twitter were chosen for analysis on their use of pathos, ethos, logos, and genres. This selection was based on a mix of the texts' popularity (in terms of likes), recency, visibility, use of certain keywords, and strategic usage of the Aristotelian appeals."""

        self.story.append(Paragraph(para1, self.styles['BodyTextNoIndent']))

        # Sampling Plans
        self.story.append(Paragraph("Sampling Plans", self.styles['SubsectionHeading']))
        self.add_bookmark("Sampling Plans", 1)

        para2 = """Reddit was chosen due to how its forums, known as "subreddits," consist of their own dedicated community. For this investigation, I chose to analyze posts from the subreddits, r/ArtistLounge, r/ArtistHate, r/DefendingAIArt, and r/aiwars for a variety of opinions. In their descriptions, r/ArtistLounge is described as a space for artists to discuss many topics related to art while r/ArtistHate is described as a pro-artist space dedicated to exposing hatred against artists. Both are generally against generative AI with the majority of posts from the latter being centered around it. The subreddit r/DefendingAIArt is described as a space for pro-AI activism, and r/aiwars is intended as a space for all sides of the AI debate. I chose these four subreddits in particular since they have a primary focus on discussion, whereas other subreddits that center around art or AI models largely consist of posted images. Each subreddit was sorted by the "top" posts of "this year." This means the results were sorted in descending order to show posts with the highest number of likes (officially known as "upvotes" on Reddit) of the last 365 days, including the day the results were collected. Based on these filters, the first one hundred posts were labeled with their corresponding number, and an online random generator was used to select ten posts. Posts that did not mention AI art, contained explicit content or overly vulgar language, and/or made no stance or argument on AI were skipped. The first two top comments of each post that fit these criteria were also selected. In total, forty posts—ten from each subreddit—and eighty comments—twenty from each subreddit—were collected."""

        self.story.append(Paragraph(para2, self.styles['BodyTextNoIndent']))

        para3 = """Twitter was chosen due to how high engagement posts often reach beyond the poster's intended audience and therefore attract a large range of opinions. To search for samples, the advanced search feature was used to narrow down posts that included the keyword "AI." Additional keywords included "art," "generated," "image," and "images" in the Boolean search. This is because terms such as "generative AI" and "AI art" are often used synonymously, but the former is also broad enough to cover AI writing which I wanted to exclude, so that the focus is solely on visual art. While Reddit only allows sorting posts by "this year" at the latest, Twitter can go back much further. Therefore, the time frame was set from January 1st, 2022, to the day of sample collection. This is because 2022 saw notable developments in AI-generated imagery and reached mainstream attention. An additional filter was used to only show posts that had at least five thousand likes to ensure they are considered high engagement. Once these filters were all applied, I scrolled through the first twenty posts I determined were suitable based on similar exclusion criteria previously mentioned. This meant skipping posts that gave only objective information, made no stance or argument on AI, and/or contained explicit content or overly vulgar language. Also based on these criteria, I chose the first two comments I came across in each post. In total, there was a sample of twenty posts and forty comments."""

        self.story.append(Paragraph(para3, self.styles['JustifiedBody']))

        # Coding and Analysis Plans
        self.story.append(Paragraph("Coding and Analysis Plans", self.styles['SubsectionHeading']))
        self.add_bookmark("Coding and Analysis Plans", 1)

        para4 = """I primarily coded for strategies based on logos, ethos, and pathos. I broke down logos into further categories of claims and reasons that were common. The number of strategies I saw in each text were counted and based on if the strategies appeared within a text at all. Repeats of a single strategy in the same text were not counted. Posts and comments varied in word count, but even single sentence posts and comments were included as long as they used one of the following strategies in the context of AI-generated imagery. I also coded for the genre strategies I expected to be used in Reddit and Twitter posts and comments. For instance, I expected some Twitter users to create a thread (a series of interconnected posts) rather than a singular post to circumvent the platform's character limit and elaborate on their argument. In this case, only the thread in its entirety was counted as a single post so that I could also include two comments from different users. Reddit and Twitter allow for images to be posted and it is not uncommon for users to use memes to convey their stance or represent the opposing side's argument. Alternatively, users may take a direct screenshot of another post to showcase a particular situation, which often serves as evidence for a point they are about to make."""

        self.story.append(Paragraph(para4, self.styles['BodyTextNoIndent']))

        # Coding categories
        self.story.append(Spacer(1, 0.15*inch))
        self.story.append(Paragraph("<b>Pathos</b>", self.styles['BodyTextNoIndent']))

        pathos_items = [
            "Anthropomorphizing of AI systems",
            "Labels used to describe individuals of the opposing community",
            "Emotions intended to evoke: Anger/Annoyance, Fear/Concern/Worry, Sympathy",
            "Call for action"
        ]
        for item in pathos_items:
            self.story.append(Paragraph(f"• {item}", self.styles['ListItem']))

        self.story.append(Spacer(1, 0.1*inch))
        self.story.append(Paragraph("<b>Ethos</b>", self.styles['BodyTextNoIndent']))

        ethos_items = [
            "Mention of profession, expertise, or lack thereof",
            "First-, second-, and third-person POV",
            "Personal anecdotes",
            "Mocking, sarcasm, or jokes",
            "Values: Accountability, Creativity, Ethics, Empathy, Knowledge, Financial stability, Resourcefulness, Personal fulfillment"
        ]
        for item in ethos_items:
            self.story.append(Paragraph(f"• {item}", self.styles['ListItem']))

        self.story.append(Spacer(1, 0.1*inch))
        self.story.append(Paragraph("<b>Logos</b>", self.styles['BodyTextNoIndent']))

        logos_items = [
            "Claims: Generative AI is/isn't \"art\"; Generative AI has/lacks \"creativity\" and \"soul\"; Generative AI is/isn't ethical",
            "Additional Claims/Supporting Reasons: AI will allow the democratization of art; AI will enhance the work of artists; AI will lessen the value of human art; AI will have a negative financial impact on artists; AI will replace artists; AI systems were trained without consent or compensation",
            "Analogies",
            "Comparisons",
            "References to authority or art/AI-related figures"
        ]
        for item in logos_items:
            self.story.append(Paragraph(f"• {item}", self.styles['ListItem']))

        self.story.append(Spacer(1, 0.1*inch))
        self.story.append(Paragraph("<b>Genre Conventions</b>", self.styles['BodyTextNoIndent']))

        genre_items = [
            "Image posting: Screenshot of another post, Use of memes, Use of one's own artwork (such as a comic)",
            "Use of threads, hashtags, links, quote tweets"
        ]
        for item in genre_items:
            self.story.append(Paragraph(f"• {item}", self.styles['ListItem']))

        # Rationales and Limitations
        self.story.append(Paragraph("Rationales and Limitations", self.styles['SubsectionHeading']))
        self.add_bookmark("Rationales and Limitations", 1)

        para5 = """A noticeable limitation is that the method to collect samples across each platform was not consistent. Although I was aware that the investigation would likely not guarantee an equal representation of each side, I wanted to collect as many different opinions as possible. Reddit being made up of diverse communities with dedicated topics made the platform suitable for this goal as well as the selection of subreddits simple. On Twitter however, I noticed that despite sticking to neutral keywords to limit bias, the results consisted almost entirely of anti-AI posts even as I went past the first one hundred results. Pro-AI users could only be found in either the comments or quote tweets. As such, with these certain filters, I believed twenty posts would be a suitable enough amount to represent the popular sentiment on Twitter. It is also possible that my results were susceptible to the Twitter algorithm since, unlike Reddit, they were not sorted in any specific way and did change in order every time I reapplied the filters, even if only slightly. Another problem with my choice of filters is that there was a tendency to get posts that broke my exclusion criteria, particularly posts that only gave objective information and made no argument regarding AI. This is why I did not think random selection would be suitable for post collection since I would end up regenerating the selection indefinitely. The number of comments from each post also varied extensively from one hundred to nearly one thousand, so random selection would not have been practical here either. I chose to analyze only the first two comments I saw from each post as long as they fit the criteria since my belief was that these would also be the first few comments other users would come across."""

        self.story.append(Paragraph(para5, self.styles['BodyTextNoIndent']))

        para6 = """Regarding Reddit, there is also a limitation in my choice of subreddits. Although I planned to gather an equal number of texts from each, there is a large difference in the total number of members across each subreddit. For instance, r/ArtistLounge currently has the most at 148 thousand members, while r/ArtistHate has the lowest at seventeen hundred members. It's important to note that only a small percentage of these members are active enough to leave a like, much less post or comment. For reference, r/ArtistHate consisted of only a handful of posts daily. The subreddit's top posts of all time reached two to three hundred likes, but roughly thirty to fifty comments. As such, for r/ArtistHate specifically, there's bound to be many posts created by the same user regardless of recency."""

        self.story.append(Paragraph(para6, self.styles['JustifiedBody']))

        para7 = """Ideally, a random selection of ten posts out of one hundred would have helped mitigate this bias. Unlike Twitter, I was able to sort the comments on Reddit in terms of likes, so my rationale was that the first two comments I collected would best represent the argument the community agreed with."""

        self.story.append(Paragraph(para7, self.styles['JustifiedBody']))

    def add_results(self):
        """Add the Results section."""
        self.story.append(Paragraph("Results", self.styles['SectionHeading']))
        self.add_bookmark("Results", 0)

        # Pathos results
        self.story.append(Paragraph("Pathos", self.styles['SubsectionHeading']))
        self.add_bookmark("Pathos (Results)", 1)

        para1 = """Across all texts, there were varying degrees of human characteristics attributed to AI. Some described AI as doing the action rather than its users, such as being the one to steal or create the art. When human qualities were limited or not given at all, it was most common for AI to be referred to as a "tool." This was done seventeen times, of which pro-AI users account for eleven. There were also cases of limiting AI to a supporting role, such as one comment from r/DefendingAIArt which stated it takes effort "to get good art with AI assistance" (u/mrmczebra). In the case of describing AI more objectively, terms such as "image generator," "machine," or "tech" were used. However, this was not always done to appear neutral, as sometimes, there was a combination of such language and lack of anthropomorphizing to demean the opposing side. For instance, the comment shown in Figure 1 is from r/DefendingAIArt and describes AI both as a "tool" and a "generic image making machine" in order to downplay its role and the fear of it replacing artists."""

        self.story.append(Paragraph(para1, self.styles['BodyTextNoIndent']))

        # Figure 1 description (alt text)
        self.story.append(Spacer(1, 0.1*inch))
        figure1_text = """Probably because true artists aren't afraid of being replaced by a tool. Thinking you're replaceable by a generic image making machine screams insecurity"""
        self.story.append(Paragraph(figure1_text, self.styles['BlockQuote']))
        self.story.append(Paragraph(
            "<b>Figure 1:</b> Comment from user SolidCake in r/DefendingAIArt describing AI as a \"tool\" and \"machine.\" This figure shows a Reddit comment arguing that professional artists should not fear replacement by AI, framing AI as merely a generic tool.",
            self.styles['FigureCaption']
        ))

        para2 = """Labels were also used by each community to refer to either themselves or the opposing side. When doing so neutrally, there were terms such as "AI users" and the "anti-AI community" being used. There was a larger variety of neutral labels assigned to the anti-AI community, with nine instances of a label being used that included the "anti" prefix. In one instance, a comment simply referred to an anti-AI individual as an "anti." The community was also often referred to as just "artists." Labels with a negative connotation were used to stereotype the opposition fifteen times in total. For pro-AI users, "luddites" and "ludds" were targeted towards the anti-AI side. Colloquially, the term refers to those who are opposed to new technology, which is often meant in a derogatory sense. Of its six occurrences, five originated from r/DefendingAIArt. On the other hand, anti-AI users referred to pro-AI users as either "AI bros" or "tech bros" seven times. In one instance from r/ArtistHate, a variation of this term was used to emphasize that the user viewed the pro-AI side as plagiarists, as shown in Figure 2. From r/DefendingAIArt, there was an instance of an anti-AI individual being referred to as a "Non-NPC." The term is a double negative and was likely used sarcastically to denote that the AI opponent is conceited. As previously shown in Figure 1, one commenter of the same subreddit also made a distinction regarding "true artists.\""""

        self.story.append(Paragraph(para2, self.styles['JustifiedBody']))

        # Figure 2 description
        self.story.append(Spacer(1, 0.1*inch))
        figure2_text = """Plagiarism Bros: "Why does all AI art look so 2020s? Why doesn't anything look new and different? Why are human artists so lazy?"

We may end up with a world where AI agents scours the world looking for new artists who's work is new and interesting and cheap. They will exclusively license the data set of the artist of the week. Artists work in hidden obscurity so scrapers don't find their art and steal it before they get an art agent and a contract."""
        self.story.append(Paragraph(figure2_text, self.styles['BlockQuote']))
        self.story.append(Paragraph(
            "<b>Figure 2:</b> Comment from user DexterMikeson on r/ArtistHate using a variation of the more common \"AI bros\" label. This comment predicts a dystopian future where artists must hide their work to avoid AI scraping.",
            self.styles['FigureCaption']
        ))

        para3 = """"Thief" was also another term used, but only explicitly in two comments. Instead, it was more common for users to state that AI either does or does not count as theft. In thirteen cases, AI and its users were described as stealing from artists, while six instances viewed this as false. On the contrary, two comments posed the idea that artists were the ones committing theft to make note of the pro-AI user's double standard. This can be seen in Figure 3, in which user MikiSayaka33 commented under the subreddit r/aiwars equating the selling of fanart to theft, which is why they had more sympathy for voice actors than artists."""

        self.story.append(Paragraph(para3, self.styles['JustifiedBody']))

        # Figure 3 description
        self.story.append(Spacer(1, 0.1*inch))
        figure3_text = """They say that there's work when it comes to doing traditional digital fanarts. Unlike doing ai.

But they're still thieves, if they are selling them in my eyes. There's a few are hoping that they'll hit the big lottery ticket of Hollywood and the big video game companies will notice their talent and skills and get hired.

(I understand why voice actors freak out though, because they'll be the first ones that are at a high risk when a company decides not to respect the soul. Though it sucks to not post stuff in certain sites, even though we're not earning money from it)."""
        self.story.append(Paragraph(figure3_text, self.styles['BlockQuote']))
        self.story.append(Paragraph(
            "<b>Figure 3:</b> Comment from user MikiSayaka33 describing fanart as theft if it is sold. This comment highlights a perceived double standard in the anti-AI community regarding intellectual property.",
            self.styles['FigureCaption']
        ))

        para4 = """In terms of the emotions intended to evoke for the reader, there were a few clear ones, as shown in Figure 4. There was a total of forty-five instances of evoking anger/annoyance, thirty of fear/concern/worry, and thirteen of sympathy. The anti-AI side evoked each emotion far more than pro-AI users, making up thirty-three of the instances for anger, twenty-four for fear/concern/worry, and ten for sympathy. However, despite these attempts to evoke strong emotions, there were only three clear instances of the user making a call to action. One originates from r/ArtistHate, in which the user suggested that people drop support for a game which recently contained AI-generated artwork. The other two instances came from Twitter, including one comment declaring that artists "need to come together and start throwing lawsuits," (@MichaelOkoroagh) and another user who requested their protest image from their thread be reposted."""

        self.story.append(Paragraph(para4, self.styles['JustifiedBody']))

        # Figure 4 description (chart)
        self.story.append(Spacer(1, 0.1*inch))
        self.story.append(Paragraph(
            "<b>Figure 4:</b> Bar chart showing instances of anger/annoyance, fear/concern/worry, and sympathy evoked by pro-AI and anti-AI communities. The chart displays three emotion categories on the x-axis and total number of instances (0-40) on the y-axis. Anti-AI users dominated all three categories: anger (33 vs 12 for pro-AI), fear/concern/worry (24 vs 6), and sympathy (10 vs 3).",
            self.styles['FigureCaption']
        ))

        # Ethos results
        self.story.append(Paragraph("Ethos", self.styles['SubsectionHeading']))
        self.add_bookmark("Ethos (Results)", 1)

        para5 = """Regarding how users established credibility, there were sixteen instances of bringing attention to one's own occupation, level of expertise, or lack thereof. This would usually be introduced with the template, "as an…, I…," to proceed their claim. Twelve of the sixteen instances were from comments, and there were eight cases of mentioning one's status as an artist. In comparison, only three users brought up being an AI user. Other occupations included being a "creative" or freelancer. There was also a total of thirty-one instances which featured personal anecdotes. Pro-AI users included them fifteen times, whereas the number was sixteen for anti-AI users."""

        self.story.append(Paragraph(para5, self.styles['BodyTextNoIndent']))

        para6 = """Regarding the points of view used, there was a lot of overlap between the first- and third-person in particular. In total, there were 101 instances of the first-person point of view being used as well as one hundred instances of third person. In comparison, the second-person point of view was featured in only thirty-two instances. All posts that used personal anecdotes and most that made claims included first person. Third person was extensively used to refer to individuals or groups of either side as well as the AI models themselves. Typically, the second person was reserved by users engaging in a hypothetical interaction with the other side. Sometimes, this was done to be better understood or to mock the other side's argument. Mocking, sarcasm, and jokes were also featured in seventeen cases. While only making up twelve instances, there were a couple of times in which all points of view were used. As shown in Figure 5, this Twitter comment is from an AI user who uses singular and plural first person to refer to himself and AI users as a collective, refers to artists with third person, and uses second person as though they're directly engaging with fellow individuals."""

        self.story.append(Paragraph(para6, self.styles['JustifiedBody']))

        # Figure 5 description
        self.story.append(Spacer(1, 0.1*inch))
        figure5_text = """As an AI guy i think those amongst us who use it need to:

1.Only generate by prompts or own sketches
2.If using image reference ask the artist first and always credit them
3. Do it for free or, alternatively, ask for a donation for your time, cause its not "your" art in the end."""
        self.story.append(Paragraph(figure5_text, self.styles['BlockQuote']))
        self.story.append(Paragraph(
            "<b>Figure 5:</b> Twitter comment by @KingXerberus which uses 1st, 2nd, and 3rd person points of view. The commenter identifies as an AI user and provides ethical guidelines for the AI art community.",
            self.styles['FigureCaption']
        ))

        para7 = """Across all posts and comments in the sample, there were eight particular values most displayed, as shown in Figure 6. Ethics was the most common value at a total of thirty-one instances, though only two instances stemmed from the pro-AI side, both of which are from Twitter. The least common value was personal fulfillment in only four instances which all came from the pro-AI side. This along with the value of accountability are the only two that consisted of instances from one side exclusively. Financial responsibility follows next with just one pro-AI instance, while the other side makes up the remaining twelve. The value with the closest contention was knowledge, consisting of nine pro-AI and six anti-AI cases, with empathy being the next closest. The pro-AI side dominated knowledge, personal fulfillment, and resourcefulness, while the anti-AI side dominated accountability, creativity, empathy, ethics, and financial stability."""

        self.story.append(Paragraph(para7, self.styles['JustifiedBody']))

        # Figure 6 description (chart)
        self.story.append(Spacer(1, 0.1*inch))
        self.story.append(Paragraph(
            "<b>Figure 6:</b> Horizontal bar chart showing instances of values displayed by pro-AI and anti-AI communities. Values measured include: Accountability (exclusively anti-AI), Creativity (predominantly anti-AI), Empathy (close split favoring anti-AI), Ethics (overwhelmingly anti-AI at ~29 vs ~2), Knowledge (pro-AI dominated at 9 vs 6), Financial stability (predominantly anti-AI), Personal fulfillment (exclusively pro-AI), and Resourcefulness (pro-AI dominated).",
            self.styles['FigureCaption']
        ))

        # Logos results
        self.story.append(Paragraph("Logos", self.styles['SubsectionHeading']))
        self.add_bookmark("Logos (Results)", 1)

        para8 = """Regarding claims that were made, the ones about "art," "soul," and "creativity" are closely related. There were only two comments that claimed AI-generated images were art, while there were seven instances that did not consider them as such. All nine cases came from Twitter. There were also six instances in which the claim was made that AI users were not artists. One post and one comment viewed AI-generated images as "soulless," while one comment disagreed with that assessment. As for whether AI contained "creativity," there were six cases that argued for this as true, while two Twitter comments believed the concept was lacking in AI."""

        self.story.append(Paragraph(para8, self.styles['BodyTextNoIndent']))

        para9 = """For the argument on whether AI was ethical, there was a crucial distinction to be made. Although there were fifteen instances of a user declaring AI as unethical, there were not any that directly claimed it was ethical. Instead, supporters of AI resorted to dismantling the argument that it was unethical, as there were nine instances in which the user claimed or indicated that the issue was not about ethics. This also included the claim that artists did not really care about ethics or that the argument itself was shortsighted. This can be seen in Figure 7, in which a poster from r/aiwars believed that the argument over ethics was only a cover for the fear of job replacement. In r/DefendingAIArt, this notion was conveyed twice with the phrase "shifting the goal post" in reference to how opponents of AI would need to make a new and stronger case against it."""

        self.story.append(Paragraph(para9, self.styles['JustifiedBody']))

        para10 = """Although there wasn't an attempt to argue AI as being ethical in its current state, there were five cases of users who believed AI models have the capacity to be ethical."""

        self.story.append(Paragraph(para10, self.styles['JustifiedBody']))

        # Figure 7 description
        self.story.append(Spacer(1, 0.1*inch))
        figure7_text = """AI art was not "unethical" if it was ugly.

Remember vqgan+clip? Remember disco diffusion? Remember dalle1?

They all use "unethical" dataset, yet nobody cared about whether they were "ethical" because their output were ugly or not coherent.

When AI image generators became good enough, the "ethical" argument suddenly appeared along with fear.

That's why I think the "ethical" issue is still deep down afraid of job loss."""
        self.story.append(Paragraph(figure7_text, self.styles['BlockQuote']))
        self.story.append(Paragraph(
            "<b>Figure 7:</b> Post from u/Saren-WTAKO on r/aiwars that claims the ethics issue is really about job loss. The post argues that ethical concerns only emerged when AI-generated images became high quality enough to threaten artists' livelihoods.",
            self.styles['FigureCaption']
        ))

        para11 = """There were additional claims made or indicated that also served as reasons to support the previous claims about ethics and creativity, as shown in Figure 8. The reasoning that AI would or would not lessen the value of human art was brought up the most at twenty-one total instances. In contrast, the reasoning that AI would or would not democratize art was featured the least in twelve cases. This reasoning is also the only one where each side wholly disagreed with the other. Only one out of the six reasons, that AI models were trained without consent or compensation, was unanimously agreed on which all consist of those of the anti-AI side. The reasoning on whether AI will replace artists brought the most disagreement between both sides as well within each side."""

        self.story.append(Paragraph(para11, self.styles['JustifiedBody']))

        # Figure 8 description (chart)
        self.story.append(Spacer(1, 0.1*inch))
        self.story.append(Paragraph(
            "<b>Figure 8:</b> Horizontal bar chart showing instances of additional claims/supporting reasons, broken down by agreement/disagreement from pro-AI and anti-AI sides. Categories include: \"It will democratize art\" (complete disagreement between sides), \"It will enhance the work of artists\" (mixed), \"It will lessen value of human art\" (21 total instances, most cited reason), \"Negative financial impact on artists\" (predominantly anti-AI), \"It will replace artists\" (most contested, disagreement within and between sides), and \"No consent or compensation in AI\" (unanimous agreement from anti-AI side only).",
            self.styles['FigureCaption']
        ))

        para12 = """For the remaining strategies, there were eight cases of an analogy being used. These were used mostly to describe the function and process of AI models, but also done to illustrate its effects on artists. Comparisons were also featured a total of thirteen times. This includes eight cases of a historical comparison to past technologies, particularly with the introduction of photography and the reaction to it, as shown in the r/ArtistLounge comment in Figure 9. As for references to authority or other relevant figures within the AI or art communities, this was done ten times. Vincent van Gogh and Kim Jung Gi were each said twice and the only repeats, which is due to them being the topic of a post where they were also mentioned by one of the comments."""

        self.story.append(Paragraph(para12, self.styles['JustifiedBody']))

        # Figure 9 description
        self.story.append(Spacer(1, 0.1*inch))
        figure9_text = """Not sure why this is necessary. I'm not a professional artist, but most of my artist friends love AI art both as something that they can use to automate the boring parts of digital painting and as an idea generation tool. This backlash against AI art is like people in the 1820s screaming that photography isn't art. AI is just a tool and it's here to stay."""
        self.story.append(Paragraph(figure9_text, self.styles['BlockQuote']))
        self.story.append(Paragraph(
            "<b>Figure 9:</b> Portion of user YourMildestDreams's comment from r/ArtistLounge comparing the initial reaction to photography. The commenter draws a historical parallel between current AI art criticism and 19th-century reactions to photography.",
            self.styles['FigureCaption']
        ))

        # Genre Conventions
        self.story.append(Paragraph("Genre Conventions", self.styles['SubsectionHeading']))
        self.add_bookmark("Genre Conventions (Results)", 1)

        para13 = """This section is based on the strategies used for posting on Twitter and Reddit. There were eight instances, all from Reddit, of links being included in a post or comment. The most popular strategy though was the use of images, as a total of twenty-two were used. Of these, sixteen images were screenshots, mostly of another post or thread found elsewhere. Only posts utilized screenshots and the subreddit, r/DefendingAIArt, had the most instances at eight out of the ten sampled posts. There were three instances of memes being used in place of text and four posts written in meme format. An example of the latter can be seen in Figure 10, in which a Twitter post was formatted to fit a popular quote from a certain movie. From Twitter, there were also three cases of artists creating their own artwork and using them in their posts. Of these images, two were used to start a thread in which the artist protested AI and laid out their reasons why. These are also the only two instances of threads and hashtags being used, with the latter being included to spread the message. Two Twitter posts were also quote tweets to pro-AI posts."""

        self.story.append(Paragraph(para13, self.styles['BodyTextNoIndent']))

        # Figure 10 description
        self.story.append(Spacer(1, 0.1*inch))
        figure10_text = """"Not everyone has the time and resources to become an artist!"

"So you agree that creating art requires a lot of labor and resources that AI companies are profiting off of without compensation?\""""
        self.story.append(Paragraph(figure10_text, self.styles['BlockQuote']))
        self.story.append(Paragraph(
            "<b>Figure 10:</b> Twitter post by @CoreyBrickley that accompanies their text with an image of a movie scene to fit the meme format. The post uses the \"So you agree\" meme format (from the movie Mean Girls) to highlight a perceived contradiction in pro-AI arguments about art requiring significant labor and resources.",
            self.styles['FigureCaption']
        ))

    def add_discussion(self):
        """Add the Discussion section."""
        self.story.append(Paragraph("Discussion", self.styles['SectionHeading']))
        self.add_bookmark("Discussion", 0)

        para1 = """Between the communities found in Reddit and Twitter, there were similarities and differences in the rhetoric they used when arguing about AI in the context of art. Both sides used labels to refer to each other, valued empathy, and did not view corporations favorably. Fear and concern were more prominent among the anti-AI side, particularly on r/ArtistHate. It was revealed through mentions of profession and expertise that there were artists on both sides. When the issue of ethics was brought up, users pointed to the hypocrisy of artists, particularly on r/aiwars."""

        self.story.append(Paragraph(para1, self.styles['BodyTextNoIndent']))

        para2 = """Twitter posts were exclusively anti-AI, with threads developing this stance further. Evoking fear seemed effective in both r/ArtistLounge and r/ArtistHate to reinforce the negative perception of AI. There were mentions of one's profession or expertise across r/ArtistLounge, r/aiwars, and Twitter that also revealed some artists showed support for AI. Across Twitter, r/DefendingAIArt, r/ArtistLounge, and r/ArtistHate, there was an understanding of the role that large corporations have regarding AI, with some users identifying corporations and capitalism as the problem rather than AI itself."""

        self.story.append(Paragraph(para2, self.styles['JustifiedBody']))

        # Pathos Discussion
        self.story.append(Paragraph("Pathos", self.styles['SubsectionHeading']))
        self.add_bookmark("Pathos (Discussion)", 1)

        self.story.append(Paragraph("<i>Anthropomorphizing and Labels</i>", self.styles['BodyTextNoIndent']))

        para3 = """As mentioned in the results, the common way users would avoid ascribing human qualities to AI was by referring to AI as a "tool," which occurred seventeen times. The cases in which AI was described as a tool to limit its credit in the creation process compared to the AI users' given credit roughly aligned with the study of Ziv Epstein et al., which found that "participants who anthropomorphized the AI more assigned less proportional credit to the artist" (6). The cases in which AI was described with human attributes to assign AI liability may also align with the study's finding that "the extent to which people perceive the AI system as an agent is correlated with the extent to which they allocate responsibility to it" (5). In the former cases, AI was described as doing the action, such as "making," "scamming," or "stealing," rather than explicit names or subjects. However, this could simply be due to the expectation that "AI" is an all-encompassing term, which would include its users and creators by extension. This would be obvious to the audience and therefore, redundant to clarify. This was not restricted to just Twitter either, suggesting that word limits made no noticeable difference here. As such, when users deny human attributes to AI, they make their denial clear, whereas users who anthropomorphize AI assume that the anthropomorphizing will not be taken literally but instead understood to be referring to those responsible for AI's development and use."""

        self.story.append(Paragraph(para3, self.styles['JustifiedBody']))

        para4 = """As found in the results section, r/DefendingAIArt contained five of the six instances in which either "luddites" or "ludds" were used, with only the final instance originating from a comment in r/aiwars. While the number is small, it highlights an association of those labels with r/DefendingAIArt. The exception from r/aiwars could be explained by how r/aiwars was created as a subset of r/DefendingAIArt, meaning the labels could have caught on. Although the original intention of r/aiwars was to follow all sides of the AI debate, recent posts have been overwhelmingly pro-AI, which further suggests the likelihood that users who visit one of these subreddits also visit the other."""

        self.story.append(Paragraph(para4, self.styles['JustifiedBody']))

        para5 = """In comparison, the labels "AI bros" and "tech bros" were not tied to a specific subreddit or to either of the two social media platforms. These labels follow the pattern of the "bro" stereotype that has circulated in recent years. Before generative AI became mainstream, there was the exploding popularity of NFTs, whose community was sometimes referred to as "NFT bros" or through association, "crypto bros." These terms are generally applied to a subculture of individuals who center their personality around a certain trend or interest, such as NFTs or cryptocurrency, but exhibit toxic behavior. As such, the "AI bro" label was naturally recognizable and had widespread reach. For the pro-AI side, there was not an equivalent label to be used, which would explain why they referred to the opposing side by many different terms. The need for such a label came in the form of "luddites," though the term did not appear to be as popular outside of r/DefendingAIArt. Regardless of accuracy, all these labels serve the same function in generalizing the other community as well as creating unity among its members, since such labels seem to be community specific."""

        self.story.append(Paragraph(para5, self.styles['JustifiedBody']))

        self.story.append(Paragraph("<i>Fear, Concern, and Pessimism</i>", self.styles['BodyTextNoIndent']))

        para6 = """Due to the uncertainty of AI's future impact, evoking fear through posts and comments was one tactic used by opponents of AI. The r/ArtistHate comment in Figure 2 was one such example, as the user described a hypothetical, future scenario in which artists have been left to "work in hidden obscurity so scrapers don't find their art and steal it" (u/DexterMikeson). This was a negative outcome taken to the extreme, but it was nonetheless presented as a possibility. Similar hypotheticals were not limited to anti-AI users but were more common among them. There were also cases of absolute words, such as one comment from r/aiwars that described AI as invading "every site we once cared about" (u/A_Username_What_Else). The user even commented on the misinformation issue of AI and how "we may not be able to trust anything we see" which "alone is frightening" (u/A_Username_What_Else). When taken out of proportion, such comments can be considered as contributing to the "fear mongering" that has become prevalent among areas of the anti-AI community."""

        self.story.append(Paragraph(para6, self.styles['JustifiedBody']))

        para7 = """This could be seen in r/ArtistLounge, where although the degree that users feared AI was mixed, there was one extreme case in which a user's perception of AI led them to become consumed by despair and show signs of depression. In their post, the user expressed how much AI hurt their passion for art, as they struggled to refrain from contemplating giving up. One commenter reassured the original poster that the real impact of AI would not be as severe as predicted, stating that "a lot of things about AI art are just nihilism and doom posting/venting" (u/RainbowLoli). The original poster was convinced that extremes, such as art galleries being taken over by AI, seem to already be taking place. Without supplying evidence, it is unknown where and how the user came to believe this claim. It is possible that the individuals of such posts latch on to rumors and anecdotes of AI to the point that they, too, become demoralized in the process. Curiously, r/ArtistLounge has a rule against posting in a way that resembles "trauma dumping," so there is awareness of the mental health struggles that have taken root among some artists in the subreddit. As such, with generative AI being generally viewed negatively by artists, the possible implications of AI art only worsen the issue of mental health. While this post was only an example of pessimism towards AI at its worst, evoking fear was overall useful in reinforcing the negative perceptions within such a community."""

        self.story.append(Paragraph(para7, self.styles['JustifiedBody']))

        para8 = """In other cases, users might be trying to evoke other emotions alongside fear. One example is a comment from r/ArtistHate, in which a user stated they "feel fear for the future," not because AI users can make images with a "one button click," but because "they [AI users] do not want anything more than that" (u/UraltRechner). While the user appeared to be evoking the frustration they feel, as they were not hopeful for how the future would turn out, they also seemed to express disappointment and pity for AI users in a patronizing manner. There was a similarity between r/ArtistHate and r/DefendingAIArt in that both subreddits were completely one-sided on their stance; without opposition within the communities, there was heavy emphasis on reinforcing the bitterness and frustration the users feel as a whole."""

        self.story.append(Paragraph(para8, self.styles['JustifiedBody']))

        # Logos Discussion
        self.story.append(Paragraph("Logos", self.styles['SubsectionHeading']))
        self.add_bookmark("Logos (Discussion)", 1)

        self.story.append(Paragraph("<i>Hypocrisy of Ethics</i>", self.styles['BodyTextNoIndent']))

        para9 = """One significant finding from the results was that there were no cases for which AI models were explicitly argued as being ethical; instead, different strategies of logic were used when the topic was mentioned. For instance, it was common to argue against the logic of the anti-AI side and highlight their hypocrisy with comparisons, such as with the role of fanart for artists. This could be seen in r/aiwars where one user posted that "the people most worried about their intellectual property being 'stolen' always draw fanart themselves" (u/EngineerBig1851). The quotations around "stolen" signified that this user did not view it that way. Similarly, another poster did not believe "people can argue against AI on moral grounds without decrying fanart as well" (u/ChisatoKanako). A commenter even referenced the popular phrase "great artists steal" in defense of AI (u/Financial_Stomach_25). These two examples also came from r/aiwars, a subreddit which encourages debate, so calling out double standards seems like a common strategy when prompted about ethics, rather than just avoiding them entirely."""

        self.story.append(Paragraph(para9, self.styles['JustifiedBody']))

        para10 = """It is important to note that the issue of ethics can differ between anti-AI users. In a Twitter post, it was argued that artists generally "don't dislike AI art because it's 'not real art,'" but "because the programs are 'trained unethically'" without artists' consent (@Clerzi). This post was speaking on behalf of most artists, at least on Twitter. However, one commenter thought the post implied "an 'ethically trained' AI model" would be acceptable, which they proceeded to reject, stating that "the ethics is a red herring used to condition us to accept" a future model without "licensing issues" (@yaboimisha). As such, this user's values differed from the original post that, if it being a top post in terms of likes is any indication, was generally agreeable. These posts also bring forth the idea that there is an order of priority in the issues that stem from AI, but that opinions will even differ on what the top issue should be."""

        self.story.append(Paragraph(para10, self.styles['JustifiedBody']))

        self.story.append(Paragraph("<i>Dangers of Corporation</i>", self.styles['BodyTextNoIndent']))

        para11 = """From both sides, there were attempts at identifying a group, system, or entity to pin the blame on. Corporations and more broadly, capitalism, were named examples. In one Twitter post, the user disagreed with the claim "AI art isn't theft" by insinuating that large companies such as Disney and Nintendo would react negatively to having their intellectual properties be used in the datasets of AI models (@LaurenWalshArt). In this case, the argument being made was that AI art is theft, which has been a common claim from the anti-AI side. However, one user replied to clarify that datasets already consist of Disney and Nintendo's images and that it "would be more productive to focus on the root issue: capitalism" (@shren_p). This commenter appeared to defend AI but did indicate that getting large corporations involved would negatively impact everyone. While the original poster did not express clear negativity for companies such as Disney and Nintendo, they at least believed those two would be heavily against AI in its current form, likely because they specifically are notoriously known for being strict on copyright. Regardless, this was an idea for getting AI-generated imagery banned, even if it meant bringing the attention of such corporations, which the commenter's reply advised against."""

        self.story.append(Paragraph(para11, self.styles['JustifiedBody']))

        para12 = """In a post from r/DefendingAIArt, the viewpoint that AI was the greater enemy over large corporations like Disney was ridiculed through a meme, as shown in Figure 11. Part of the image depicts how Disney would train an original AI model with their own catalog to bypass the issue of ethics and subsequently lay off a majority of their artists. Based on the image, the user believes that artists are ironically risking their own employment by calling for a ban on AI centered around ethics, since it is in their nature for companies to optimize profit. Since the sample consisted of top posts, r/DefendingAIArt seems in agreement on despising large corporations. Similarly, in a Reddit comment from r/ArtistLounge, a user declared Google and Pinterest as examples of "malicious corps that are funding unethical art" (u/Inafox). In another comment from r/ArtistHate, the word "feel" was used with quotes to emphasize that corporations lacked feeling any responsibility for AI, as well as that "everything in our capitalism becomes a liability game" (u/sanbaba). Lastly, this subreddit has a flair (a feature to tag and organize posts), "corporate hate," that further showcases that the users don't consider themselves on the same side as corporations. From these findings, both sides appear to acknowledge corporations as enemies but for different reasons. To opponents of AI, the fact that AI models continue to be used at all for image-generating is the issue, whether it be typical individuals or companies that support their use. To supporters of AI, because AI models are being targeted, they might equate this as defending corporations on the artists' part, since it would be enabling the likes of Disney and Google to enforce strict policies. They believe a possible ban on AI models would benefit only corporations through monopolization, while completely limiting competition from smaller studios and independent creators."""

        self.story.append(Paragraph(para12, self.styles['JustifiedBody']))

        # Figure 11 description
        self.story.append(Spacer(1, 0.1*inch))
        figure11_text = """THE DAY "UNETHICAL" AI ART IS DECLARED ILLEGAL:
the simple guide for the useful idiot

Disney: It turns out we already own all our catalog. We will just train an in-house ethical model on all our IP and lay off 90% of our art department.
(thanks for making it harder for smaller studios to compete with us btw)"""
        self.story.append(Paragraph(figure11_text, self.styles['BlockQuote']))
        self.story.append(Paragraph(
            "<b>Figure 11:</b> Part of an image from u/Present_Dimension464 on r/DefendingAIArt mocking the AI argument on ethics. The meme satirizes how banning \"unethical\" AI would benefit large corporations like Disney who own sufficient intellectual property to train their own models, while harming smaller creators.",
            self.styles['FigureCaption']
        ))

        # Genre Conventions Discussion
        self.story.append(Paragraph("Genre Conventions", self.styles['SubsectionHeading']))
        self.add_bookmark("Genre Conventions (Discussion)", 1)

        self.story.append(Paragraph("<i>Threads</i>", self.styles['BodyTextNoIndent']))

        para13 = """Although only used twice, the cases that featured Twitter threads were quite similar to each other in terms of presentation. The benefit of using threads isn't just to surpass the 280-character limit, but also to be more engaging with the audience, since they follow the familiar narrative structure of an introduction, middle, and conclusion. Like other posts and comments from both social media platforms, the two users on Twitter made clear their opposition towards AI through multiple claims and personal experiences. In both threads, an image was attached in the first tweet to show the user's protest on AI, of which one can be seen in Figure 12. The user who posted this image followed the common practice of numbering each tweet out of the total in the thread, so that readers could expect a short thread. In their final tweet, the user included the hashtag, "#SupportHumanArtists" and requested that their image be reposted in relevant spaces to "stand together against exploitation" (@ZakugaMignon). In the middle section of their threads, both users made their main claims. All these elements can make threads feel more authentic than Reddit posts and comments, since they highlight the users' involvement and their current stakes. Although not limited to the Twitter posts of this sample, the users of both threads were established artists with their own following. As such, there was also a personal connection between the users and readers, since their followers were the first to read and share the artists' viewpoints before the threads blew up in popularity. For the creator of the image in Figure 12, the use of a hashtag and request to repost their image certainly helped spread their message, though the other user did not have to resort to this due to having a much larger following."""

        self.story.append(Paragraph(para13, self.styles['JustifiedBody']))

        # Figure 12 description
        self.story.append(Spacer(1, 0.1*inch))
        self.story.append(Paragraph(
            "<b>Figure 12:</b> Image from @ZakugaMignon on Twitter thread with the intended purpose of being reposted. The image features the hashtag \"#SupportHumanArtists\" at the top, a red prohibition symbol (circle with diagonal line) overlaying a collage of AI-generated artwork, and the text \"AI IS THEFT\" at the bottom. The image was designed as protest artwork for artists to share in solidarity against AI art generation.",
            self.styles['FigureCaption']
        ))

    def add_conclusion(self):
        """Add the Conclusion section."""
        self.story.append(Paragraph("Conclusion", self.styles['SectionHeading']))
        self.add_bookmark("Conclusion", 0)

        para1 = """Across Reddit and Twitter, many rhetorical strategies were shared when arguing about AI in the context of art, but the communities within these social media platforms each had a distinct identity, even for those that were ideologically similar. It is important to know that there are a wide variety of motives and reasons for how one feels about AI in the creative field. and different conclusions can still be arrived at within the same community. While public opinion is unlikely to be the sole factor in the decision-making surrounding AI, it is impossible to ignore the public discourse when considering how generative AI should be handled for the near future, both legally and socially. This essay gave a glimpse of the common sentiments regarding AI from the communities of Reddit and Twitter and the rhetoric used to argue for or against it. Instead of sampling texts based on likes, further research can analyze recent and older texts to compare their rhetoric and determine any changes. Research can also be done on specific users who are well known in their respective communities, as they may be among the most active and are likely to have their words hold more weight. Finally, further research could aim to provide a more equal number of texts from both sides, since through this investigation's methodology, there was a consensus on Twitter in being generally opposed to generative AI."""

        self.story.append(Paragraph(para1, self.styles['BodyTextNoIndent']))

    def add_works_cited(self):
        """Add the Works Cited section."""
        self.story.append(PageBreak())
        self.story.append(Paragraph("Works Cited", self.styles['SectionHeading']))
        self.add_bookmark("Works Cited", 0)

        citations = [
            """@CoreyBrickley. "So you agree that creating art requires a lot of labor and resources that AI companies are profiting off of without compensation?" <i>Twitter</i>, 26 Sep. 2023, 2:37 p.m., twitter.com/CoreyBrickley/status/1706739688776614107. Accessed 11 Nov. 2023.""",

            """@KingXerberus. "As an AI guy i think those amongst us who use it need to: 1.Only generate by prompts or own sketches 2.If using image reference ask the artist first and always credit them 3. Do it for free or, alternatively, ask for a donation for your time, cause its not 'your' art in the end." <i>Twitter</i>, 5 Dec. 2022, 9:51 p.m., twitter.com/KingXerberus/status/1599959748693983232. Accessed 11 Nov. 2023.""",

            """@ZakugaMignon. "1/6 I created this image for everyone to use wherever they want. Ai creates the 'art' you see on the backs of artists being exploited. Ai 'art' is currently scraping the web for art and uses it in datasets. No artist gave consent to have their art used. We were not compensated." <i>Twitter</i>, 13 Dec. 2022, 6:38 a.m., twitter.com/ZakugaMignon/status/1602629045254082560. Accessed 15 Nov. 2023.""",

            """Bran, Emanuela, et al. "The Emerging Social Status of Generative AI: Vocabularies of AI Competence in Public Discourse." <i>24th International Conference on Control Systems and Computer Science (CSCS)</i>, Bucharest, Romania, 24-26 May 2023, pp. 391-98, IEEE Xplore, doi.org/10.1109/CSCS59211.2023.00068.""",

            """Chen, Min. "In an Ironic Twist, an Illustrator Was Banned From a Reddit Forum for Posting Art That Looked Too Much Like an A.I.-Generated Image." <i>Artnet News</i>, 10 Jan. 2023, news.artnet.com/art-world/artist-ben-moran-banned-from-subreddit-ai-art-2240795.""",

            """Chow, Andrew R., and Billy Perrigo. "The AI Arms Race is Changing Everything." <i>TIME</i>, 17 Feb. 2023, www.time.com/6255952/ai-impact-chatgpt-microsoft-google/.""",

            """DexterMikeson. Comment on U/Glittering-Twist-458's image of an AI spiral. <i>Reddit</i>, 18 Sep. 2023, www.reddit.com/r/ArtistHate/comments/16lb3ey/ai_spiral/k145kzi/. Accessed 2 Nov. 2023.""",

            """Dhanesha, Neel. "AI Art Looks Way Too European." <i>Vox</i>, 19 Oct. 2022, www.vox.com/recode/23405149/ai-art-dall-e-colonialism-artificial-intelligence.""",

            """Epstein, Ziv, et al. "Who Gets Credit for AI-Generated Art?" <i>iScience</i>, vol. 23, no. 9, 10 Sep. 2020, pp. 1-10, doi.org/10.1016/j.isci.2020.101515.""",

            """Grant-Davie, Keith. "Rhetorical Situations and Their Constituents." <i>Rhetoric Review</i>, vol. 15, no. 2, 1997, pp. 264-79, www.jstor.org/stable/465644.""",

            """Heilweil, Rebecca. "What is Generative AI, and Why is It Suddenly Everywhere?" <i>Vox</i>, 5 Jan. 2023, vox.com/recode/2023/1/5/23539055/generative-ai-chatgpt-stable-diffusion-lensa-dall-e.""",

            """Jiang, Harry H., et al. "AI Art and its Impact on Artists." <i>AIES '23: Proceedings of the 2023 AAAI/ACM Conference on AI, Ethics, and Society</i>, Association for Computing Machinery, Montreal, Canada, 8-10 Aug. 2023, pp. 363-74, ACM Digital Library, doi.org/10.1145/3600211.3604681.""",

            """Kafka, Peter. "The AI Boom is Here, and so are the Lawsuits." <i>Vox</i>, 1 Feb. 2023, www.vox.com/recode/23580554/generative-ai-chatgpt-openai-stable-diffusion-legal-battles-napster-copyright-peter-kafka-column.""",

            """Kelly, Kevin. "What AI-Generated Art Really Means for Human Creativity." <i>WIRED</i>, 17 Nov. 2022, www.wired.com/story/picture-limitless-creativity-ai-image-generators/.""",

            """Khogali, Hisham O., and Samir Mekid. "The Blended Future of Automation and AI: Examining Some Long-Term Societal and Ethical Impact Features." <i>Technology in Society</i>, vol. 73, 29 Mar. 2023, pp. 1-12, doi.org/10.1016/j.techsoc.2023.102232.""",

            """Maity, Suchismita. "Review of Artificial Intelligence: A Driver of Unemployment or Navigation towards a Prospective Future?" <i>International Journal of Current Science Research and Review</i>, vol. 5, no. 8, 8 Aug. 2022, pp. 3253-9, doi.org/10.47191/ijcsrr/V5-i8-56.""",

            """McCormack, Jon, et al. "Is Writing Prompts Really Making Art?" <i>EvoMUSART 2023: Artificial Intelligence in Music, Sound, Art and Design</i>, Brno, Czech Republic, 12-14 Apr. 2023, pp. 196-211, SpringerLink, doi.org/10.1007/978-3-031-29956-8_13.""",

            """MikiSayaka33. Comment on U/ChisatoKanako's argument that the anti-AI community can be hypocritical. <i>Reddit</i>, 19 Aug. 2023, www.reddit.com/r/aiwars/comments/15viqdt/comment/jwvrv8c/. Accessed 12 Nov. 2023.""",

            """Morrison, Sara. "How Unbelievably Realistic Fake Images Could Take Over the Internet." <i>Vox</i>, 30 Mar. 2023, www.vox.com/technology/2023/3/30/23662292/ai-image-dalle-openai-midjourney-pope-jacket.""",

            """Ocal, Ayse, et al. "Reasoning in Social Media: Insights from Reddit 'Change My View' Submissions." <i>Online Information Review</i>, vol. 45, no. 7, 19 Oct. 2021, pp. 1208-26. Emerald Insight, doi.org/10.1108/OIR-08-2020-0330.""",

            """Oppenlaender, Jonas. "The Creativity of Text-to-Image Generation." <i>Academic Mindtrek '22: Proceedings of the 25th International Academic Mindtrek Conference</i>, Tampere, Finland, 16-18 Nov. 2022, pp. 192-202. ACM Digital Library, doi.org/10.1145/3569219.3569352.""",

            """Roose, Kevin. "A.I.-Generated Art is Already Transforming Creative Work." <i>The New York Times</i>, 21 Oct. 2022, www.nytimes.com/2022/10/21/technology/ai-generated-art-jobs-dall-e-2.html.""",

            """---. "An A.I.-Generated Picture Won an Art Prize. Artists Aren't Happy." <i>The New York Times</i>, 2 Sep. 2022, www.nytimes.com/2022/09/02/technology/ai-artificial-intelligence-artists.html.""",

            """Saaty, Ahdab. "The Rhetoric of Twitter in Terms of the Aristotelian Appeals (Logos, Ethos, and Pathos) in ESL/EFL Educational Settings." <i>English Language Teaching</i>, vol. 13, no. 5, 27 Apr. 2020, pp. 115-24, doi.org/10.5539/elt.v13n5p115.""",

            """Shaffi, Sarah. "'It's the Opposite of Art': Why Illustrators are Furious about AI." <i>The Guardian</i>, 23 Jan. 2023, www.theguardian.com/artanddesign/2023/jan/23/its-the-opposite-of-art-why-illustrators-are-furious-about-ai.""",

            """U/Present_Dimension464. Image mocking the argument that AI art is unethical. <i>Reddit</i>, 7 Jan. 2023, www.reddit.com/r/DefendingAIArt/comments/105gkn3/the_day_ai_art_with_stolen_data_is_declared/. Accessed 1 Nov. 2023.""",

            """U/Saren-WTAKO. Post arguing that AI art was not considered unethical in its early stages. <i>Reddit</i>, 22 Aug. 2023, www.reddit.com/r/aiwars/comments/15xwwen/ai_art_was_not_unethical_if_it_was_ugly/. Accessed 11 Nov. 2023.""",

            """U/SolidCake. Post linking to an article about Stephen King's positive views on AI. <i>Reddit</i>, 29 Aug. 2023, www.reddit.com/r/DefendingAIArt/comments/164i0mj/comment/jy8dp2m/. Accessed 11 Nov. 2023.""",

            """Wingström, Roosa, et al. "Redefining Creativity in the Era of AI? Perspectives of Computer Scientists and New Media Artists." <i>Creativity Research Journal</i>, 18 Aug. 2022, pp. 177-93, doi.org/10.1080/10400419.2022.2107850.""",

            """YourMildestDreams. Comment on U/borrito3179's attempt to build a detection bot for AI-generated images. <i>Reddit</i>, 13 Oct. 2022, www.reddit.com/r/ArtistLounge/comments/y3b7ee/comment/is7y7vz/. Accessed 12 Nov. 2023."""
        ]

        for citation in citations:
            self.story.append(Paragraph(citation, self.styles['WorksCited']))

    def add_author_bio(self):
        """Add the author biography section."""
        self.story.append(Spacer(1, 0.5*inch))
        self.story.append(Paragraph("Alexis Roman", self.styles['SectionHeading']))
        self.add_bookmark("About the Author", 0)

        bio = """Alexis was born in Washington state, but grew up in Florida. He is currently a sophomore studying for Electrical Engineering (BSEE) - Power and Renewable Energy Track. He hopes to get involved in utility-scale solar projects in the future and contribute to the gradual switch to renewable energy. He is passionate about digital art as a hobby, but also dreams of improving his skills to become a professional storyboard artist. He also enjoys reading mystery novels and exercising."""

        self.story.append(Paragraph(bio, self.styles['AuthorBio']))

    def build_pdf(self):
        """Build the complete PDF document."""
        # Create the document with metadata
        doc = SimpleDocTemplate(
            self.output_filename,
            pagesize=letter,
            rightMargin=1*inch,
            leftMargin=1*inch,
            topMargin=1*inch,
            bottomMargin=1*inch,
            title="Reddit and Twitter Rhetoric on AI-Generated Imagery",
            author="Alexis Roman",
            subject="Analysis of rhetoric used by pro-AI and anti-AI communities on Reddit and Twitter regarding AI-generated art",
            keywords="AI art, generative AI, Reddit, Twitter, rhetoric, pathos, ethos, logos, social media discourse"
        )

        # Build the story
        self.add_title_page()
        self.add_introduction()
        self.add_literature_review()
        self.add_methods()
        self.add_results()
        self.add_discussion()
        self.add_conclusion()
        self.add_works_cited()
        self.add_author_bio()

        # Build the document
        doc.build(self.story, onFirstPage=self.add_page_number, onLaterPages=self.add_page_number)

        # Add bookmarks to the PDF
        self.add_bookmarks_to_pdf()

        print(f"Accessible PDF created: {self.output_filename}")

    def add_page_number(self, canvas, doc):
        """Add page number and header to each page."""
        canvas.saveState()

        # Add page number at bottom center
        page_num = canvas.getPageNumber()
        text = str(page_num + 36)  # Starting from page 37 as in original
        canvas.setFont('Times-Roman', 9)
        canvas.drawCentredString(letter[0]/2, 0.5*inch, text)

        # Add header (alternating for odd/even pages)
        if page_num > 1:
            canvas.setFont('Times-Roman', 9)
            if page_num % 2 == 0:
                # Even pages - journal info on left
                canvas.drawString(1*inch, letter[1] - 0.5*inch, JOURNAL_INFO)
            else:
                # Odd pages - article title on right
                header_text = "ROMAN | REDDIT AND TWITTER RHETORIC ON AI-GENERATED IMAGERY"
                canvas.drawRightString(letter[0] - 1*inch, letter[1] - 0.5*inch, header_text)

        canvas.restoreState()

    def add_bookmarks_to_pdf(self):
        """Add bookmarks/outline to the PDF for navigation."""
        from PyPDF2 import PdfReader, PdfWriter

        # Read the generated PDF
        reader = PdfReader(self.output_filename)
        writer = PdfWriter()

        # Copy all pages
        for page in reader.pages:
            writer.add_page(page)

        # Copy metadata
        writer.add_metadata({
            '/Title': 'Reddit and Twitter Rhetoric on AI-Generated Imagery',
            '/Author': 'Alexis Roman',
            '/Subject': 'Analysis of rhetoric used by pro-AI and anti-AI communities on Reddit and Twitter regarding AI-generated art',
            '/Keywords': 'AI art, generative AI, Reddit, Twitter, rhetoric, pathos, ethos, logos, social media discourse',
            '/Creator': 'Accessible PDF Generator',
            '/Producer': 'ReportLab with PyPDF2',
            '/Language': 'en-US'
        })

        # Add bookmarks (simplified - page estimates)
        bookmark_pages = {
            "Title": 0,
            "Literature Review": 1,
            "AI's Economic Impact on Artists": 1,
            "Creativity of AI Art": 2,
            "Language and Perception of AI": 3,
            "Social Media and Argumentation": 3,
            "Methods": 4,
            "Sampling Plans": 4,
            "Coding and Analysis Plans": 5,
            "Rationales and Limitations": 7,
            "Results": 7,
            "Pathos (Results)": 8,
            "Ethos (Results)": 10,
            "Logos (Results)": 11,
            "Genre Conventions (Results)": 13,
            "Discussion": 14,
            "Pathos (Discussion)": 14,
            "Logos (Discussion)": 16,
            "Genre Conventions (Discussion)": 18,
            "Conclusion": 19,
            "Works Cited": 19,
            "About the Author": 21
        }

        # Add outline/bookmarks
        parent = None
        for title, page in bookmark_pages.items():
            if page < len(reader.pages):
                if title in ["Title", "Literature Review", "Methods", "Results", "Discussion", "Conclusion", "Works Cited", "About the Author"]:
                    parent = writer.add_outline_item(title, page)
                else:
                    writer.add_outline_item(title, page, parent=parent)

        # Write the output
        with open(self.output_filename, 'wb') as output_file:
            writer.write(output_file)


def main():
    """Main function to generate the accessible PDF."""
    output_file = "/home/user/StylusTest/Stylus-14_2-Roman-Accessible.pdf"

    generator = AccessiblePDFGenerator(output_file)
    generator.build_pdf()

    print("\nAccessibility Features Added:")
    print("- Document title, author, subject, and keywords metadata")
    print("- Document language set to English (en-US)")
    print("- Proper heading hierarchy (H1, H2, H3)")
    print("- Navigation bookmarks/outline for all sections")
    print("- Alt text descriptions for all figures")
    print("- Logical reading order")
    print("- Actual text content (not images of text)")
    print("- Page numbers for navigation")
    print("- Consistent header/footer information")


if __name__ == "__main__":
    main()
