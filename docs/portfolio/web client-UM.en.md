# Before Use

## Prepare the Operation Environment

To ensure the optimum performance of the Integrated Command and Control (CCC) system, the operation environment should meet the following requirements:

| Item | Description |
| --- | --- |
| CPU | Intel Core i5 or Intel Core i7 |
| Memory | 16 GB or above |
| Sound card | At least one integrated sound card or dedicated sound card |
| Microphone | Inputs audios, at least one |
| Speaker | Outputs audios, at least one |
| Web browser | Google Chrome 109.0.5414.75 or later |
| Operating system | Microsoft Windows 10, 64-bit |

## Import the Digital Certificate

1. Open your Google Chrome browser, enter the URL "https://CCC IPaddress:8000/web" in the address bar, and then press **Enter**.

    The browser displays a prompt "Your connection is not private".

2. Click **Advanced**, and then click **Proceed to CCC IP address (unsafe)**.

3. On the left of the address bar, go to **Not secure** > **Certificate is not valid**.

4. In the dialog, go to **Details** > **Export**.

5. Select the local path, and then click **Save**.

6. In the upper right corner of your browser, go to > **Settings** > **Privacy and security** > **Security** > **Manage device certificates** > **Trusted Root Certification Authorities** > **Import** > **Next**.

7. Click **Browse**, and then follow the on-screen instructions to import the exported digital certificate.

8. Close your browser.

## Grant Browser Access Permissions to CCC

1. Open your Google Chrome browser, enter the URL "https://CCC IP address:8000/web" in the address bar, and then press **Enter**.

    The sign-in screen appears.

2. On the left of the address bar, go to **Not secure** > **Site settings**.

3. Under **Permissions**, set **Location**, **Microphone**, **Pop-ups and redirects**, and **Sound** to "Allow".

4. Go back to the login interface, and then click **Reload**.

    The changes in permissions take effect.

## Get Your Sign-in Credentials

You need to get your user name and password before sign-in.

The administrator creates account for other users and does not handle incidents.

| Role | Sign-in Credential |
| --- | --- |
| Administrator | Default user name: admin<br>Default password: Command_123 |
| Other users | Contact the administrator. |

# Manage the Block List

## Add a Number to the Block List

You can use the block list to reduce nuisance calls.

1. On the navigation pane of the main screen, go to **Call Screening** > **Block List**.

2. Click .

3. In the **Add to Block List** dialog, set the parameters.

    | Parameter | Description |
    | --- | --- |
    | Supervisor | Your supervisor who reviews the request.<br>If you are a supervisor yourself, the request is automatically approved after you submit it. |
    | Number | The number to be added to the block list. Country code and area code are applicable. |
    | End | The time that the number will be removed from the block list.<br>If this field is blank, the number will be on the block list until further operation. |
    | Reason | The reason why you add the number to the block list. |

4. Click **OK**.

!!! note
    The number will be added to the block list only after your supervisor approves your request.

## Edit the Block List

If you want to change the end date or the reason, you can edit the record. Note that you cannot change the number.

1. On the navigation pane of the main screen, go to **Call Screening** > **Block List**.

2. Select a number.

3. Click .

4. In the **Edit Block List** dialog, select another date or edit the reason.

5. Click **OK**.

## Remove a Number from the Block List

If you want to stop blocking a number, you can remove it from the block list.

1. On the navigation pane of the main screen, go to **Call Screening** > **Block List**.

2. Select a number.

3. Click .

4. Click **OK**.

## Search for a Number on the Block List

You can search for a number to quickly find the target number.

1. On the navigation pane of the main screen, go to **Call Screening** > **Block List**.

2. In the search bar, enter the number.

3. Click **Search**.

4. To reset the number, click **Reset**.

## Query Block-listed Call History

With data of calls from block-listed numbers, you can know to what extent nuisance calls affect call taking.

1. On the navigation pane of the main screen, go to **Call Screening** > **Block List**.

2. Click the **Block List Calls** tab.

3. Specify the search criteria.

    | Parameter | Description |
    | --- | --- |
    | Start Time | Allows you to specify a custom period. |
    | End Time |  |
    | Caller | Allows you to query block-listed calls from a specified caller. |
    | Callee | Allows you to query block-listed calls to a specified callee. |

4. Click **Search**.

5. To reset the search criteria, click **Reset**.

## Query Block List Number History

You can view all requests to add a number to the block list on the Block List History screen, no matter the request is approved or denied.

1. On the navigation pane of the main screen, go to **Call Screening** > **Block List**.

2. Click the **Block List History** tab.

3. Specify the search criteria.

    | Parameter | Description |
    | --- | --- |
    | Number | Number that you requested to add to the block list. |
    | Submitted By | Officer who submitted the request. |
    | Reviewed By | Officer who reviewed the request. |
    | Validity Status | Valid: approved requests<br>Invalid: denied requests |

4. Click **Search**.

5. To reset the search criteria, click **Reset**.
