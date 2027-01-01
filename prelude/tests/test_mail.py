#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x7242a769

# Compiled with Coconut version 3.4.0-post_dev138
# This file was compiled from ../../prelude-source/tests/test_mail.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Tests of Network.Mail.Mime, some of them the Haskell package's, and of
Network.Mail.SMTP, with a server that writes down what it's told.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev138', '39', True)
    _coconut_cached__coconut__ = _coconut_sys.modules.get('__coconut__')
    _coconut_file_dir = _coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.abspath(__file__)))
    _coconut_pop_path = False
    _coconut_other_header = None
    if _coconut_cached__coconut__ is None or getattr(_coconut_cached__coconut__, "_coconut_header_info", None) != _coconut_header_info and _coconut_os.path.dirname(_coconut_cached__coconut__.__file__ or "") != _coconut_file_dir:
        # (when the header in sys.modules is another package's, compiled by another version of Coconut or with other options,
        #  use the header that was already loaded for this package if there is one, since running it again would give
        #  this module different built-ins than the rest of its package, and put the other package's header back afterwards)
        _coconut_other_header = _coconut_cached__coconut__
        if _coconut_other_header is not None:
            _coconut_sys.modules['_coconut_cached__coconut__'] = _coconut_other_header
        _coconut_headers = _coconut_sys.__dict__.setdefault("_coconut_headers", {})
        _coconut_loaded_header = _coconut_headers.get(_coconut_header_info, _coconut_headers.get(_coconut_file_dir))
        if _coconut_loaded_header is not None:
            _coconut_sys.modules['__coconut__'] = _coconut_loaded_header
        else:
            _coconut_sys.modules.pop('__coconut__', None)
            _coconut_sys.path.insert(0, _coconut_file_dir)
            _coconut_pop_path = True
            # (pickling what the header defines needs the name that other processes can import it by)
            _coconut_module_name = ".".join((__name__ if "__path__" in globals() else __name__.rpartition(".")[0]).split(".")[:-1])
            if not _coconut_module_name:
                _coconut_module_name = _coconut_os.path.splitext(_coconut_os.path.basename(_coconut_file_dir))[0]
                if not (_coconut_module_name[:1].isalpha() and _coconut_module_name.replace("_", "").isalnum() and _coconut_os.path.exists(_coconut_os.path.join(_coconut_file_dir, "__init__.py"))):
                    _coconut_module_name = None
            if _coconut_module_name:
                _coconut_full_module_name = str(_coconut_module_name + ".__coconut__")
                import __coconut__ as _coconut__coconut__
                _coconut__coconut__.__name__ = _coconut_full_module_name
                for _coconut_v in vars(_coconut__coconut__).values():
                    if getattr(_coconut_v, "__module__", None) == '__coconut__':
                        try:
                            _coconut_v.__module__ = _coconut_full_module_name
                        except AttributeError:
                            _coconut_v_type = type(_coconut_v)
                            if getattr(_coconut_v_type, "__module__", None) == '__coconut__':
                                _coconut_v_type.__module__ = _coconut_full_module_name
                _coconut_sys.modules[_coconut_full_module_name] = _coconut__coconut__
from __coconut__ import *  # pyright: ignore[reportAssignmentType, reportWildcardImportFromLibrary]
from __coconut__ import _coconut_tail_call_of, _coconut_tco, _coconut_async_yield_from, _coconut_async_gen_return, _coconut_returning_async_gen, _coconut_unionable, _coconut_except_star, _namedtuple_of, _coconut, _coconut_Expected, _coconut_MatchError, _coconut_iter, _coconut_iter_getitem, _coconut_base_compose, _coconut_forward_compose, _coconut_back_compose, _coconut_forward_star_compose, _coconut_back_star_compose, _coconut_forward_dubstar_compose, _coconut_back_dubstar_compose, _coconut_pipe, _coconut_star_pipe, _coconut_dubstar_pipe, _coconut_back_pipe, _coconut_back_star_pipe, _coconut_back_dubstar_pipe, _coconut_none_pipe, _coconut_none_star_pipe, _coconut_none_dubstar_pipe, _coconut_bool_and, _coconut_bool_or, _coconut_none_coalesce, _coconut_minus, _coconut_map, _coconut_partial, _coconut_lambda_partial, _coconut_builtin_partial, _coconut_left_section, _coconut_complex_partial, _coconut_get_function_match_error, _coconut_pattern_calls, _coconut_base_pattern_func, _coconut_addpattern, _coconut_sentinel, _coconut_assert, _coconut_raise, _coconut_mark_as_match, _coconut_mark_new_as_match, _coconut_match_params, _coconut_new_match_params, _coconut_gen_return, _coconut_returning_gen, _coconut_lazy_list, _coconut_isinstance, _coconut_checkable, _coconut_matched_class, _coconut_self_match_types, _coconut_self_match, _coconut_iterable_types, _coconut_match_take, _coconut_match_rest, _coconut_match_iterators, _coconut_pattern_iterators, _coconut_caught, _coconut_except_if, _coconut_is_data_type, _coconut_match_fields, _coconut_match_data_fields, _coconut_matched_fields, _coconut_tuple_getitem, _coconut_tuple_len, _coconut_fields_eq, _coconut_fields_hash, _coconut_all_fields, _coconut_dict_merge, _coconut_exec, _coconut_comma_op, _coconut_chain_op, _coconut_data_reduce, _coconut_arr_concat_op, _coconut_mk_anon_namedtuple, _coconut_mk_dict, _coconut_matmul, _coconut_py_str, _coconut_flatten, _coconut_chain, _coconut_multiset, _coconut_frozendict, _coconut_back_none_pipe, _coconut_back_none_star_pipe, _coconut_back_none_dubstar_pipe, _coconut_forward_none_compose, _coconut_back_none_compose, _coconut_forward_none_star_compose, _coconut_back_none_star_compose, _coconut_forward_none_dubstar_compose, _coconut_back_none_dubstar_compose, _coconut_call_or_coefficient, _coconut_in, _coconut_not_in, _coconut_attritemgetter, _coconut_if_op, _coconut_CoconutWarning, _coconut_lazy_module, _coconut_lazy_get, _coconut_type, _coconut_assert_msg, _coconut_eager_thunk, _coconut_update, _coconut_updater, _coconut_update_target, _coconut_match_signature, _coconut_implicit_lambda, _coconut_lazy_annotate_def, _coconut_lazy_annotated, _coconut_lazy_annotated_method, _coconut_lazy_annotated_in, _coconut_lazy_annotate_namespace, _coconut_type_alias, _coconut_star_import, _coconut_header_vars
if not TYPE_CHECKING:
    if _coconut_pop_path:
        _coconut_sys.path.pop(0)
        _coconut_loaded_header = _coconut_sys.modules.get('__coconut__')
        if _coconut_loaded_header is not None:
            _coconut_headers = _coconut_sys.__dict__.setdefault("_coconut_headers", {})
            _coconut_headers.setdefault(getattr(_coconut_loaded_header, "_coconut_header_info", None), _coconut_loaded_header)
            _coconut_headers.setdefault(_coconut_os.path.dirname(getattr(_coconut_loaded_header, "__file__", None) or ""), _coconut_loaded_header)
    if _coconut_other_header is not None:
        _coconut_sys.modules['__coconut__'] = _coconut_other_header
if not TYPE_CHECKING:
    try:
        __file__ = _coconut_os.path.abspath(__file__) if __file__ else __file__
    except NameError:
        pass
    else:
        if __file__ and '__coconut_cache__' in __file__:
            _coconut_file_comps = []
            while __file__:
                __file__, _coconut_file_comp = _coconut_os.path.split(__file__)
                if not _coconut_file_comp:
                    _coconut_file_comps.append(__file__)
                    break
                if _coconut_file_comp != '__coconut_cache__':
                    _coconut_file_comps.append(_coconut_file_comp)
            __file__ = _coconut_os.path.join(*reversed(_coconut_file_comps))

# Compiled Coconut: -----------------------------------------------------------



import base64  #6 (line in Coconut source)
import email  #7 (line in Coconut source)
import email.header  #8 (line in Coconut source)
import email.policy  #9 (line in Coconut source)
import shutil  #10 (line in Coconut source)
import socket  #11 (line in Coconut source)
import ssl  #12 (line in Coconut source)
import subprocess  #13 (line in Coconut source)
import threading  #14 (line in Coconut source)
if TYPE_CHECKING:  #15 (line in Coconut source)
    import typing as T  #15 (line in Coconut source)
else:  #15 (line in Coconut source)
    try:  #15 (line in Coconut source)
        T = _coconut.typing  #15 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #15 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #15 (line in Coconut source)

import pytest  #17 (line in Coconut source)

_coconut_star_import_0 = _coconut_star_import(_coconut.globals(), "prelude")  # NOQA (all of it is tested)  #19 (line in Coconut source)
from prelude import *  # NOQA (all of it is tested)  #19 (line in Coconut source)
_coconut_star_import_0.finish()  # NOQA (all of it is tested)  #19 (line in Coconut source)
from prelude.Control.Exception import finally_  #20 (line in Coconut source)
_coconut_star_import_1 = _coconut_star_import(_coconut.globals(), "prelude.Network.Mail.Mime")  # NOQA (all of it is tested)  #21 (line in Coconut source)
from prelude.Network.Mail.Mime import *  # NOQA (all of it is tested)  #21 (line in Coconut source)
_coconut_star_import_1.finish()  # NOQA (all of it is tested)  #21 (line in Coconut source)
from prelude.Network.Mail.SMTP import AUTH  #22 (line in Coconut source)
from prelude.Network.Mail.SMTP import connectSMTP_  #22 (line in Coconut source)
from prelude.Network.Mail.SMTP import connectSMTPWithHostNameAndTlsSettings  #22 (line in Coconut source)
from prelude.Network.Mail.SMTP import connectSMTPWithHostNameAndTlsSettingsSTARTTLS  #22 (line in Coconut source)
from prelude.Network.Mail.SMTP import closeSMTP  #22 (line in Coconut source)
from prelude.Network.Mail.SMTP import CRAM_MD5  #22 (line in Coconut source)
from prelude.Network.Mail.SMTP import HELP  #22 (line in Coconut source)
from prelude.Network.Mail.SMTP import LOGIN  #22 (line in Coconut source)
from prelude.Network.Mail.SMTP import login  #22 (line in Coconut source)
from prelude.Network.Mail.SMTP import LOGIN_OAUTH  #22 (line in Coconut source)
from prelude.Network.Mail.SMTP import NOOP  #22 (line in Coconut source)
from prelude.Network.Mail.SMTP import PLAIN  #22 (line in Coconut source)
from prelude.Network.Mail.SMTP import RCPT  #22 (line in Coconut source)
from prelude.Network.Mail.SMTP import renderAndSend  #22 (line in Coconut source)
from prelude.Network.Mail.SMTP import sendCommand  #22 (line in Coconut source)
from prelude.Network.Mail.SMTP import sendMail_  #22 (line in Coconut source)
from prelude.Network.Mail.SMTP import sendMailWithLogin_  #22 (line in Coconut source)
from prelude.Network.Mail.SMTP import sendMailWithSender_  #22 (line in Coconut source)
from prelude.Network.Mail.SMTP import SMTPConnection  #22 (line in Coconut source)
import prelude.Network.Mail.SMTP as SMTP  #43 (line in Coconut source)
from prelude.Network.Mail.SMTP.Auth import auth  #44 (line in Coconut source)
from prelude.System.Random import mkStdGen  #45 (line in Coconut source)
from prelude.System.Random import random  #45 (line in Coconut source)
from prelude.Test.QuickCheck import quickCheck  #46 (line in Coconut source)
from prelude.tests.helpers import needs_sh  #47 (line in Coconut source)
from prelude.tests.helpers import raised  #47 (line in Coconut source)


# Making mails:


@_coconut_tco  #53 (line in Coconut source)
def _quoted(isText: bool, content: bytes) -> bytes:  #53 (line in Coconut source)
    return _coconut_tail_call_of(quotedPrintable(  #53 (line in Coconut source)
        isText, content  #54 (line in Coconut source)
        ).build)()  #55 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_quoted)  #53 (line in Coconut source)


def test_quoted_printable():  #58 (line in Coconut source)
    assert _quoted(  #59 (line in Coconut source)
        True,  #60 (line in Coconut source)
        b"If you believe that truth=beauty, then surely mathematics is the most beautiful branch of philosophy."  #61 (line in Coconut source)
        ) == (  #62 (line in Coconut source)
        b"If you believe that truth=3Dbeauty, then surely mathematics is the most bea="  #63 (line in Coconut source)
        + b"\r\nutiful branch of philosophy=2E")  #64 (line in Coconut source)
    assert [_quoted(isText, "</a>についてのテスト".encode()) for isText in (True, False)] == [  #66 (line in Coconut source)
        b"</a>=E3=81=AB=E3=81=A4=E3=81=84=E3=81=A6=E3=81=AE=E3=83=86=E3=82=B9=E3=83=\r\n=88",  #67 (line in Coconut source)
        ] * 2  #68 (line in Coconut source)
    assert _quoted(True, b"a \r\nb\t\n c") == b"a=20\r\nb=09\r\n c"  #69 (line in Coconut source)
    assert _quoted(False, b"a\r\nb") == b"a=0D=0Ab"  #70 (line in Coconut source)
    assert _quoted(True, b"") == b""  #71 (line in Coconut source)



@quickCheck  #74 (line in Coconut source)
@_coconut_lazy_annotated  #75 (line in Coconut source)
def test_quoted_printable_lines_are_short(content: bytes, isText: bool) -> bool:  #75 (line in Coconut source)
    encoded = _quoted(isText, content * 9)  #76 (line in Coconut source)
    assert all((len(line) <= 76 for line in encoded.split(b"\r\n")))  #77 (line in Coconut source)
    decoded = email.message_from_bytes(  #78 (line in Coconut source)
        b"Content-Transfer-Encoding: quoted-printable\n\n" + encoded  #79 (line in Coconut source)
        ).get_payload(decode=True)  #80 (line in Coconut source)
    expected = content * 9  #81 (line in Coconut source)
    return decoded == (  #82 (line in Coconut source)
        expected.replace(b"\r", b"").replace(b"\n", b"\r\n") if isText else expected)  #83 (line in Coconut source)



def test_addresses():  #87 (line in Coconut source)
    assert renderAddress(Address(Just("Name_ (is): @hi?"), "user@domain.tld")) == (  #88 (line in Coconut source)
        "=?utf-8?Q?Name=5F_=28is=29=3A_=40hi=3F?= <user@domain.tld>")  #89 (line in Coconut source)
    assert renderAddress(fromString("a@b\r\nBcc: c@d")) == "<a@bBcc: c@d>"  #91 (line in Coconut source)



@_coconut_tco  #94 (line in Coconut source)
def _parsed(content: bytes) -> T.Any:  #94 (line in Coconut source)
    return _coconut_tail_call_of(email.message_from_bytes)(content, policy=email.policy.default)  #95 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_parsed)  #94 (line in Coconut source)


def test_long_headers():  #98 (line in Coconut source)
    subject = "これはとても長い件名です。" * 9  #99 (line in Coconut source)
    content, _ = renderMail(mkStdGen(1), simpleMail_(  #100 (line in Coconut source)
        Address(Just("Zoë, " * 30), "z@example.com"),  #101 (line in Coconut source)
        fromString("a@example.com"),  #102 (line in Coconut source)
        subject,  #103 (line in Coconut source)
        "x"))  #104 (line in Coconut source)
    assert all((len(line) <= 76 for line in content.split(b"\n\n")[0].split(b"\n")))  #106 (line in Coconut source)
    parsed = _parsed(content)  #107 (line in Coconut source)
    assert parsed["Subject"] == subject, TYPE_CHECKING or _coconut_assert_msg('parsed["Subject"] == subject', 'parsed["Subject"]', parsed["Subject"], 'subject', subject)  #108 (line in Coconut source)
    assert parsed["To"].addresses[0].addr_spec == "z@example.com", TYPE_CHECKING or _coconut_assert_msg('parsed["To"].addresses[0].addr_spec == "z@example.com"', 'parsed["To"].addresses[0].addr_spec', parsed["To"].addresses[0].addr_spec)  #109 (line in Coconut source)
    # (the parsed name has spaces between its words in Python 3.9)
    written = renderAddress(Address(Just("Zoë, " * 30), "z@example.com"))  #111 (line in Coconut source)
    name, end = email.header.decode_header(written)  #112 (line in Coconut source)
    assert (name[0].decode(name[1]), end[0]) == ("Zoë, " * 30, b" <z@example.com>")  #113 (line in Coconut source)



def test_headers_cannot_be_added_by_a_subject():  #116 (line in Coconut source)
    content, _ = renderMail(mkStdGen(1), simpleMail_(  #117 (line in Coconut source)
        fromString("a@b"), fromString("c@d"), "Hello\nBcc: e@f", "x"))  #118 (line in Coconut source)
    assert _parsed(content)["Subject"] == "HelloBcc: e@f"  #120 (line in Coconut source)
    assert _parsed(content)["Bcc"] is None  #121 (line in Coconut source)



def test_the_simplest_mail():  #124 (line in Coconut source)
    mail = simpleMail_(  #125 (line in Coconut source)
        Address(nothing, "to@example.com"),  #126 (line in Coconut source)
        Address(nothing, "from@example.com"),  #127 (line in Coconut source)
        "Hi",  #128 (line in Coconut source)
        "1 = 1\n"  #129 (line in Coconut source)
        )._replace(mailCc=[fromString("b@c"), fromString("d@e")])  #130 (line in Coconut source)
    assert renderMail(mkStdGen(1), mail)[0] == (  #131 (line in Coconut source)
        b"From: <from@example.com>\nTo: <to@example.com>\nCc: <b@c>,\n <d@e>\n"  #132 (line in Coconut source)
        + b"Subject: Hi\nMIME-Version: 1.0\n"  #133 (line in Coconut source)
        + b"Content-Type: text/plain; charset=utf-8\n"  #134 (line in Coconut source)
        + b"Content-Transfer-Encoding: quoted-printable\n\n1 =3D 1\r\n")  #135 (line in Coconut source)



def _shape(message: T.Any) -> T.Any:  #139 (line in Coconut source)
    return ((message.get_content_subtype(), [*map(_shape, message.iter_parts()),])  #140 (line in Coconut source)
        if message.is_multipart()  #141 (line in Coconut source)
        else (message.get_content_type(), message.get_filename(), message.get_content()))  #142 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_shape)  #139 (line in Coconut source)


def test_attachments(tmp_path):  #146 (line in Coconut source)
    path = tmp_path / "a file.txt"  #147 (line in Coconut source)
    path.write_text("Some text", encoding="utf-8")  #148 (line in Coconut source)
    a, b = fromString("a@x"), fromString("b@x")  #149 (line in Coconut source)
    mail = (addAttachmentBS)("application/x", "naïve\".bin", bytes(range(200)), unIO(simpleMailWithImages(  #150 (line in Coconut source)
        [a, b],  #151 (line in Coconut source)
        b,  #152 (line in Coconut source)
        "Pictures",  #153 (line in Coconut source)
        "Look",  #154 (line in Coconut source)
        '<img src="cid:pic.png">',  #155 (line in Coconut source)
        [InlineImage("image/png", ImageByteString(b"\x89PNG"), "pic.png"),],  #156 (line in Coconut source)
        [("text/plain", str(path)),])))  #157 (line in Coconut source)
    parsed = _parsed(unIO(renderMail_(mail)))  #159 (line in Coconut source)
    assert _shape(parsed) == ("mixed", [  #160 (line in Coconut source)
        ("alternative", [  #161 (line in Coconut source)
            ("text/plain", None, "Look"),  #162 (line in Coconut source)
            ("related", [  #163 (line in Coconut source)
                ("text/html", None, '<img src="cid:pic.png">'),  #164 (line in Coconut source)
                ("image/png", "pic.png", b"\x89PNG")])]),  #165 (line in Coconut source)
        ("text/plain", "a file.txt", "Some text"),  #168 (line in Coconut source)
        ("application/x", 'naïve".bin', bytes(range(200)))])  #169 (line in Coconut source)
    image = parsed.get_payload()[0].get_payload()[1].get_payload()[1]  #171 (line in Coconut source)
    assert image["Content-ID"] == "<pic.png>", TYPE_CHECKING or _coconut_assert_msg('image["Content-ID"] == "<pic.png>"', 'image["Content-ID"]', image["Content-ID"])  #172 (line in Coconut source)
    assert _shape(_parsed(renderMail(mkStdGen(3), simpleMailInMemory(  #173 (line in Coconut source)
        a, b, "s", "p", "h", [("image/gif", "g.gif", b"GIF"),]  #174 (line in Coconut source)
        ))[0])) == ("mixed", [  #175 (line in Coconut source)
        ("alternative", [("text/plain", None, "p"), ("text/html", None, "h")]),  #176 (line in Coconut source)
        ("image/gif", "g.gif", b"GIF")])  #177 (line in Coconut source)
    assert raised(lambda: renderMail(mkStdGen(1), emptyMail(a))) is not None  #179 (line in Coconut source)



def test_boundaries_come_from_the_generator():  #182 (line in Coconut source)
    mail = simpleMailInMemory(fromString("a@x"), fromString("b@x"), "s", "p", "h", [])  #183 (line in Coconut source)
    assert renderMail(mkStdGen(1), mail) == renderMail(mkStdGen(1), mail)  #184 (line in Coconut source)
    assert renderMail(mkStdGen(1), mail)[0] != renderMail(mkStdGen(2), mail)[0]  #185 (line in Coconut source)
    boundary, _ = random(Boundary, mkStdGen(1))  #186 (line in Coconut source)
    assert boundary.unBoundary.encode() in renderMail(mkStdGen(1), mail)[0]  #187 (line in Coconut source)
    assert len(randomString(12, mkStdGen(0))[0]) == 12  #188 (line in Coconut source)



@needs_sh  #191 (line in Coconut source)
def test_sendmail(tmp_path):  #192 (line in Coconut source)
    program = tmp_path / "sendmail"  #193 (line in Coconut source)
    program.write_text(  #194 (line in Coconut source)
        '#!/bin/sh\necho "$@"; cat; echo oops >&2; exit $2\n', encoding="utf-8")  #195 (line in Coconut source)
    program.chmod(0o755)  #197 (line in Coconut source)
    run = _coconut_partial(sendmailCustomCaptureOutput, str(program))  #198 (line in Coconut source)
    assert unIO(run(["-t", "0"], b"hello\n")) == (b"-t 0\nhello\n", b"oops\n")  #199 (line in Coconut source)
    failed = raised(lambda: unIO(run(["-t", "3"], b"")))  #200 (line in Coconut source)
    assert "sendmail exited with error code ExitFailure" in str(failed)  #201 (line in Coconut source)
    mail = simpleMail_(fromString("a@x"), fromString("b@x"), "s", "p")  #202 (line in Coconut source)
    assert (  #203 (line in Coconut source)
        raised(lambda: unIO(renderSendMailCustom(str(program), ["-t", "2"], mail)))  #204 (line in Coconut source)
        is not None)  #205 (line in Coconut source)


# Sending them:



class _Server():  #212 (line in Coconut source)
    """A mail server for one connection, which writes down the lines that it gets."""  #213 (line in Coconut source)

    def __init__(  #215 (line in Coconut source)
        self,  #216 (line in Coconut source)
        replies: _coconut.typing.Optional[T.Mapping[str, _coconut.typing.Sequence[str]]]=None,  #217 (line in Coconut source)
        context: _coconut.typing.Optional[ssl.SSLContext]=None,  #218 (line in Coconut source)
        early: bytes=b""  #219 (line in Coconut source)
        ) -> None:  #220 (line in Coconut source)
        self.lines: T.List[str] = []  # NOQA (what it's been told)  #221 (line in Coconut source)
        self.replies = {} if replies is None else replies  # NOQA (initialization)  #222 (line in Coconut source)
        self.context = context  # NOQA (initialization)  #223 (line in Coconut source)
        self.early = early  # NOQA (initialization)  #224 (line in Coconut source)
        self.listening = socket.create_server(("127.0.0.1", 0))  # NOQA (initialization)  #225 (line in Coconut source)
        self.port: int = self.listening.getsockname()[1]  # NOQA (initialization)  #226 (line in Coconut source)
        self.thread = threading.Thread(target=self.serve, daemon=True)  # NOQA (initialization)  #227 (line in Coconut source)
        self.thread.start()  #228 (line in Coconut source)


    def serve(self) -> None:  #230 (line in Coconut source)
        with self.listening:  #231 (line in Coconut source)
            conn, _ = self.listening.accept()  #232 (line in Coconut source)
            conn.settimeout(20)  #233 (line in Coconut source)
            try:  #234 (line in Coconut source)
                self.talk(conn, self.replies.get("greeting", ["220 hello",]))  #235 (line in Coconut source)
            except OSError:  #236 (line in Coconut source)
                pass  #237 (line in Coconut source)


    def talk(self, conn: T.Any, greeting: _coconut.typing.Sequence[str]) -> None:  #239 (line in Coconut source)
        with conn:  #240 (line in Coconut source)
            with conn.makefile("rb") as reader:  #241 (line in Coconut source)
                self.say(conn, greeting)  #242 (line in Coconut source)
                while self.answer(conn, reader):  #243 (line in Coconut source)
                    pass  #244 (line in Coconut source)


    def say(self, conn: T.Any, lines: _coconut.typing.Sequence[str]) -> None:  #246 (line in Coconut source)
        conn.sendall("".join([line + "\r\n" for line in lines]).encode())  #247 (line in Coconut source)


    def next_line(self, reader: T.Any) -> str:  #249 (line in Coconut source)
        line = reader.readline().decode()  #250 (line in Coconut source)
        assert not line or line.endswith("\r\n")  #251 (line in Coconut source)
        self.lines.append(line.removesuffix("\r\n"))  # NOQA (what it's been told)  #252 (line in Coconut source)
        return line  #253 (line in Coconut source)


    def answer(self, conn: T.Any, reader: T.Any) -> bool:  #255 (line in Coconut source)
        line = self.next_line(reader)  #256 (line in Coconut source)
        if not line:  #257 (line in Coconut source)
            return False  #258 (line in Coconut source)
        word = line.split()[0]  #259 (line in Coconut source)
        self.say(  #260 (line in Coconut source)
            conn, self.replies.get(line.strip(), self.replies.get(word, ["250 fine",])))  #261 (line in Coconut source)
        if word == "DATA":  #263 (line in Coconut source)
            while self.next_line(reader) not in (".\r\n", ""):  #264 (line in Coconut source)
                pass  #265 (line in Coconut source)
            self.say(conn, self.replies.get("sent", ["250 sent",]))  #266 (line in Coconut source)
        if word == "STARTTLS" and self.context is not None:  #267 (line in Coconut source)
            conn.sendall(self.early)  #268 (line in Coconut source)
            self.talk(self.context.wrap_socket(conn, server_side=True), [])  #269 (line in Coconut source)
            return False  #270 (line in Coconut source)
        return word != "QUIT"  #271 (line in Coconut source)


    def told(self) -> _coconut.typing.Sequence[str]:  #273 (line in Coconut source)
        self.thread.join(20)  #274 (line in Coconut source)
        return [line for line in self.lines if line]  #275 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #275 (line in Coconut source)

_REPLIES = {  #278 (line in Coconut source)
    "EHLO": ["250-mail.example.com", "250-AUTH LOGIN PLAIN", "250 STARTTLS"],  #279 (line in Coconut source)
    "DATA": ["354 go on",],  #280 (line in Coconut source)
    "AUTH": ["334 VXNlcm5hbWU6",],  #281 (line in Coconut source)
    "dXNlcg==": ["334 UGFzc3dvcmQ6",],  #282 (line in Coconut source)
    "cMOkc3M=": ["235 welcome",],  #283 (line in Coconut source)
    "STARTTLS": ["220 ready",],  #284 (line in Coconut source)
    "QUIT": ["221 bye",]}  #285 (line in Coconut source)

_MAIL = Mail(  #288 (line in Coconut source)
    Address(Just("Me"), "me@example.com"),  #289 (line in Coconut source)
    [fromString("a@example.com"),],  #290 (line in Coconut source)
    [fromString("b@example.com"),],  #291 (line in Coconut source)
    [fromString("secret@example.com"),],  #292 (line in Coconut source)
    [(b"Subject", "Dots"),], [[  #293 (line in Coconut source)
            plainPart("x")._replace(  #296 (line in Coconut source)
                partEncoding=NoEncoding(), partContent=Content(b".\n..a\n")),],])  #297 (line in Coconut source)

_SENT = [  #303 (line in Coconut source)
    "MAIL FROM:<me@example.com>",  #304 (line in Coconut source)
    "RCPT TO:<a@example.com>",  #305 (line in Coconut source)
    "RCPT TO:<b@example.com>",  #306 (line in Coconut source)
    "RCPT TO:<secret@example.com>",  #307 (line in Coconut source)
    "DATA",  #308 (line in Coconut source)
    "From: =?utf-8?Q?Me?= <me@example.com>",  #309 (line in Coconut source)
    "To: <a@example.com>",  #310 (line in Coconut source)
    "Cc: <b@example.com>",  #311 (line in Coconut source)
    "Subject: Dots",  #312 (line in Coconut source)
    "MIME-Version: 1.0",  #313 (line in Coconut source)
    "Content-Type: text/plain; charset=utf-8",  #314 (line in Coconut source)
    "..",  #315 (line in Coconut source)
    "...a",  #316 (line in Coconut source)
    ".",  #317 (line in Coconut source)
    "QUIT"]  #318 (line in Coconut source)


def test_sending_a_mail():  #322 (line in Coconut source)
    server = _Server(_REPLIES)  #323 (line in Coconut source)
    unIO(sendMail_("127.0.0.1", server.port, _MAIL))  #324 (line in Coconut source)
    told = server.told()  #325 (line in Coconut source)
    assert told[0].startswith("EHLO ")  #326 (line in Coconut source)
    assert told[1:] == _SENT  #327 (line in Coconut source)



def test_sending_with_a_login():  #330 (line in Coconut source)
    server = _Server(_REPLIES)  #331 (line in Coconut source)
    unIO(sendMailWithLogin_("127.0.0.1", server.port, "user", "päss", _MAIL))  #332 (line in Coconut source)
    assert server.told()[1:4] == ["AUTH LOGIN", "dXNlcg==", "cMOkc3M="]  #333 (line in Coconut source)



def test_sending_as_someone_else():  #336 (line in Coconut source)
    server = _Server(_REPLIES)  #337 (line in Coconut source)
    unIO(sendMailWithSender_(b"bounces@example.com", "127.0.0.1", server.port, _MAIL))  #338 (line in Coconut source)
    assert server.told()[1] == "MAIL FROM:<bounces@example.com>"  #339 (line in Coconut source)



def test_a_wrong_password():  #342 (line in Coconut source)
    server = _Server(_REPLIES)  #343 (line in Coconut source)
    refused = raised(lambda: unIO(  #344 (line in Coconut source)
        sendMailWithLogin_("127.0.0.1", server.port, "user", "wrong", _MAIL)))  #345 (line in Coconut source)
    assert "authentication failed (250 fine)" in str(refused)  #347 (line in Coconut source)
    assert "DATA" not in server.told()  #348 (line in Coconut source)



def test_servers_that_refuse():  #351 (line in Coconut source)
    server = _Server({**_REPLIES, "RCPT": ["550-no such", "550 mailbox"]})  #352 (line in Coconut source)
    refused = raised(lambda: unIO(sendMail_("127.0.0.1", server.port, _MAIL)))  #353 (line in Coconut source)
    assert "Got this instead: 550 no such mailbox" in str(refused)  #354 (line in Coconut source)
    assert server.told()[1:] == _SENT[:2]  #355 (line in Coconut source)
    results = [  #356 (line in Coconut source)
        str(raised(lambda: unIO(connectSMTP_("127.0.0.1", _Server(replies).port))))  #357 (line in Coconut source)
        for replies in [  #358 (line in Coconut source)
            {"greeting": ["554 no",]},  #359 (line in Coconut source)
            {"greeting": ["hello?",]},  #360 (line in Coconut source)
            {"EHLO": ["500 what",], "HELO": ["500 what",]}]]  #361 (line in Coconut source)
    assert "cannot connect to the server (554 no)" in results[0], TYPE_CHECKING or _coconut_assert_msg('"cannot connect to the server (554 no)" in results[0]', 'results[0]', results[0])  #364 (line in Coconut source)
    assert "not a reply from a mail server" in results[1], TYPE_CHECKING or _coconut_assert_msg('"not a reply from a mail server" in results[1]', 'results[1]', results[1])  #365 (line in Coconut source)
    assert "Unexpected reply to: HELO" in results[2], TYPE_CHECKING or _coconut_assert_msg('"Unexpected reply to: HELO" in results[2]', 'results[2]', results[2])  #366 (line in Coconut source)



def test_servers_that_only_know_helo():  #369 (line in Coconut source)
    server = _Server({"EHLO": ["500 what",], "HELO": ["250 hello",]})  #370 (line in Coconut source)
    unIO((bind)(connectSMTP_("127.0.0.1", server.port), closeSMTP))  #371 (line in Coconut source)
    assert [line.split()[0] for line in server.told()] == ["EHLO", "HELO", "QUIT"]  #372 (line in Coconut source)



def test_a_server_that_does_not_say_goodbye():  #375 (line in Coconut source)
    server = _Server({**_REPLIES, "QUIT": []})  #376 (line in Coconut source)
    unIO(sendMail_("127.0.0.1", server.port, _MAIL))  #377 (line in Coconut source)
    assert server.told()[1:] == _SENT  #378 (line in Coconut source)



def test_commands():  #381 (line in Coconut source)
    server = _Server({  #382 (line in Coconut source)
        **_REPLIES,  #383 (line in Coconut source)
        "AUTH": ["334 " + base64.b64encode(b"<1896@x>").decode(),],  #384 (line in Coconut source)
        "HELP": ["214-Ask", "214"]})  #385 (line in Coconut source)

    @do  #388 (line in Coconut source)
    @_coconut_lazy_annotated_in(None, lambda: {"IO": lambda: not TYPE_CHECKING and IO, "T": lambda: not TYPE_CHECKING and T})  #389 (line in Coconut source)
    async def talked() -> IO[T.Any]:  #389 (line in Coconut source)
        conn = await connectSMTP_("127.0.0.1", server.port)  #390 (line in Coconut source)
        replies = (  #391 (line in Coconut source)
            await sendCommand(conn, HELP(b"")),  #392 (line in Coconut source)
            await sendCommand(conn, NOOP()),  #393 (line in Coconut source)
            await sendCommand(conn, AUTH(CRAM_MD5(), "tim", "tanstaaf")))  #394 (line in Coconut source)
        await renderAndSend(conn, _MAIL)  #396 (line in Coconut source)
        await closeSMTP(conn)  #397 (line in Coconut source)
        return pure((conn.extensions, replies))  #398 (line in Coconut source)


    assert unIO(talked()) == (  #400 (line in Coconut source)
        [b"AUTH LOGIN PLAIN", b"STARTTLS"],  #401 (line in Coconut source)
        ((214, b"Ask\n\n"), (250, b"fine\n"), (250, b"fine\n")))  #402 (line in Coconut source)
    told = server.told()  #404 (line in Coconut source)
    assert told[1:4] == ["HELP", "NOOP", "AUTH CRAM-MD5"]  #405 (line in Coconut source)
    assert told[4].encode() == auth(CRAM_MD5(), "PDE4OTZAeD4=", "tim", "tanstaaf")  #406 (line in Coconut source)



def test_a_command_is_one_line():  #409 (line in Coconut source)
    server = _Server(_REPLIES)  #410 (line in Coconut source)

    @do  #412 (line in Coconut source)
    @_coconut_lazy_annotated_in(None, lambda: {"IO": lambda: not TYPE_CHECKING and IO, "T": lambda: not TYPE_CHECKING and T})  #413 (line in Coconut source)
    async def injected() -> IO[T.Any]:  #413 (line in Coconut source)
        conn = await connectSMTP_("127.0.0.1", server.port)  #414 (line in Coconut source)
        return finally_(sendCommand(conn, RCPT(b"a>\r\nDATA")), closeSMTP(conn))  #415 (line in Coconut source)


    assert (isinstance)(raised(lambda: unIO(injected())), ValueError)  #417 (line in Coconut source)
    assert server.told()[1:] == ["QUIT",]  #418 (line in Coconut source)



def test_ways_to_log_in():  #421 (line in Coconut source)
    assert (  #422 (line in Coconut source)
        auth(PLAIN(), "", "tim", "tanstaaftanstaaf")  #423 (line in Coconut source)
        == b"dGltAHRpbQB0YW5zdGFhZnRhbnN0YWFm")  #424 (line in Coconut source)
    # (RFC 2195's example)
    assert base64.b64decode(auth(  #427 (line in Coconut source)
        CRAM_MD5(),  #428 (line in Coconut source)
        base64.b64encode(b"<1896.697170952@postoffice.reston.mci.net>").decode(),  #429 (line in Coconut source)
        "tim",  #430 (line in Coconut source)
        "tanstaaftanstaaf"  #431 (line in Coconut source)
        )) == b"tim b913a602c7eda7a495b4e6e7334d3890"  #432 (line in Coconut source)
    assert auth(LOGIN(), "", "user", "päss") == b"dXNlcg== cMOkc3M="  #433 (line in Coconut source)
    assert base64.b64decode(auth(LOGIN_OAUTH(), "", "u", "t")) == (  #434 (line in Coconut source)
        b"user=u\x01auth=Bearer t\x01\x01")  #435 (line in Coconut source)
    assert [*map(str, [PLAIN(), LOGIN(), LOGIN_OAUTH(), CRAM_MD5()]),] == [  #437 (line in Coconut source)
        "PLAIN", "LOGIN", "XOAUTH2", "CRAM-MD5"]  #438 (line in Coconut source)
    assert "hunter2" not in repr(AUTH(LOGIN(), "user", "hunter2"))  #440 (line in Coconut source)


# With TLS:



@pytest.fixture(scope="module")  #446 (line in Coconut source)
def certificate(tmp_path_factory):  #447 (line in Coconut source)
    folder = tmp_path_factory.mktemp("certificate")  #448 (line in Coconut source)
    cert, key = str(folder / "cert.pem"), str(folder / "key.pem")  #449 (line in Coconut source)
    if shutil.which("openssl") is None:  #450 (line in Coconut source)
        pytest.skip("there's no openssl to make a certificate with")  #451 (line in Coconut source)
    subprocess.run([  #452 (line in Coconut source)
        "openssl",  #453 (line in Coconut source)
        "req",  #454 (line in Coconut source)
        "-x509",  #455 (line in Coconut source)
        "-newkey",  #456 (line in Coconut source)
        "rsa:2048",  #457 (line in Coconut source)
        "-nodes",  #458 (line in Coconut source)
        "-keyout",  #459 (line in Coconut source)
        key,  #460 (line in Coconut source)
        "-out",  #461 (line in Coconut source)
        cert,  #462 (line in Coconut source)
        "-days",  #463 (line in Coconut source)
        "2",  #464 (line in Coconut source)
        "-subj",  #465 (line in Coconut source)
        "/CN=localhost",  #466 (line in Coconut source)
        "-addext",  #467 (line in Coconut source)
        "subjectAltName=DNS:localhost"],  #468 (line in Coconut source)
        capture_output=True, check=True)  #469 (line in Coconut source)
    context = ssl.SSLContext(ssl.PROTOCOL_TLS_SERVER)  #470 (line in Coconut source)
    context.load_cert_chain(cert, key)  #471 (line in Coconut source)
    return (context, ssl.create_default_context(cafile=cert))  #472 (line in Coconut source)



@_coconut_tco  #475 (line in Coconut source)
def _upgrading(server: _Server, context: ssl.SSLContext) -> IO[SMTPConnection]:  #475 (line in Coconut source)
    return _coconut_tail_call_of(connectSMTPWithHostNameAndTlsSettingsSTARTTLS)(  #476 (line in Coconut source)
        "localhost", server.port, IO.__pure__("me"), context)  #477 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_upgrading)  #475 (line in Coconut source)


def test_starttls(certificate):  #481 (line in Coconut source)
    theirs, ours = certificate  #482 (line in Coconut source)
    server = _Server(_REPLIES, theirs)  #483 (line in Coconut source)

    @do  #485 (line in Coconut source)
    @_coconut_lazy_annotated_in(None, lambda: {"IO": lambda: not TYPE_CHECKING and IO, "Unit": lambda: not TYPE_CHECKING and Unit})  #486 (line in Coconut source)
    async def sent() -> IO[Unit]:  #486 (line in Coconut source)
        conn = await _upgrading(server, ours)  #487 (line in Coconut source)
        await login(conn, "user", "päss")  #488 (line in Coconut source)
        await renderAndSend(conn, _MAIL)  #489 (line in Coconut source)
        return closeSMTP(conn)  #490 (line in Coconut source)


    unIO(sent())  #492 (line in Coconut source)
    assert server.told() == [  #493 (line in Coconut source)
        "EHLO me", "STARTTLS", "EHLO me", "AUTH LOGIN", "dXNlcg==", "cMOkc3M=", *_SENT]  #494 (line in Coconut source)



def test_starttls_with_something_wrong(certificate):  #498 (line in Coconut source)
    theirs, ours = certificate  #499 (line in Coconut source)
    untrusted = _Server(_REPLIES, theirs)  #500 (line in Coconut source)
    assert (  #501 (line in Coconut source)
        (isinstance)(  #503 (line in Coconut source)
        raised(lambda: unIO(_upgrading(untrusted, ssl.create_default_context()))),  #502 (line in Coconut source)
        ssl.SSLError))  #503 (line in Coconut source)
    without = _Server({**_REPLIES, "STARTTLS": ["454 no",]})  #505 (line in Coconut source)
    assert "Got this instead: 454 no" in str(  #506 (line in Coconut source)
        raised(lambda: unIO(_upgrading(without, ours))))  #507 (line in Coconut source)
    # (what an attacker could add, before there's any encryption)
    early = _Server({**_REPLIES, "STARTTLS": ["220 ready", "250 trust me"]}, theirs)  #510 (line in Coconut source)
    assert "unencrypted" in str(raised(lambda: unIO(_upgrading(early, ours))))  #511 (line in Coconut source)



def test_tls_from_the_start(certificate):  #514 (line in Coconut source)
    theirs, ours = certificate  #515 (line in Coconut source)
    server = _Server(_REPLIES)  #516 (line in Coconut source)
    plain = server.talk  #517 (line in Coconut source)
    server.talk = lambda conn, greeting: plain(theirs.wrap_socket(conn, server_side=True), greeting)  # type: ignore  # NOQA (a server that begins with TLS)  #518 (line in Coconut source)
    unIO(  #521 (line in Coconut source)
        (bind)(  #524 (line in Coconut source)
        connectSMTPWithHostNameAndTlsSettings(  #522 (line in Coconut source)
            "localhost", server.port, IO.__pure__("me"), Just(ours)),  #523 (line in Coconut source)
        closeSMTP))  #524 (line in Coconut source)
    assert server.told() == ["EHLO me", "QUIT"]  #526 (line in Coconut source)



def test_every_way_of_sending_is_there():  #529 (line in Coconut source)
    assert all(  #530 (line in Coconut source)
        (callable(getattr(SMTP, f"sendMail{kind}{tls}{port}"))  #531 (line in Coconut source)
        for kind in ["", "WithLogin", "WithSender"]  #532 (line in Coconut source)
        for tls in ["", "TLS", "STARTTLS"]  #533 (line in Coconut source)
        for port in ["", "_"]))  #534 (line in Coconut source)
