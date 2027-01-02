#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xab850fef

# Compiled with Coconut version 3.4.0-post_dev144
# This file was compiled from ../../../../prelude-source/Network/Mail/SMTP/__init__.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Network.Mail.SMTP (the smtp-mail package): sending emails through a server.

    mail = simpleMail(
        fromString("ada@example.com"),
        [fromString("charles@example.com")],
        [],
        [],
        "The engine",
        [plainPart("It works!"), htmlPart("<p>It <b>works</b>!</p>")],
    )
    sendMailWithLoginTLS("smtp.example.com", "ada", password, mail)

The names of these functions say how they connect: with TLS from the start
(TLS), after asking for it (STARTTLS), or without any encryption. Those that
end in _, Haskell's ', take a port too.

Nobody is told who a mail's mailBcc are, though Haskell's puts them in its
headers, and a connection is closed also if something goes wrong.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev144', '39', True)
    _coconut_cached__coconut__ = _coconut_sys.modules.get('__coconut__')
    _coconut_file_dir = _coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.abspath(__file__)))))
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
            _coconut_module_name = ".".join((__name__ if "__path__" in globals() else __name__.rpartition(".")[0]).split(".")[:-3])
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



import re  #22 (line in Coconut source)
import socket as _socket  #23 (line in Coconut source)
import ssl as _ssl  #24 (line in Coconut source)
if TYPE_CHECKING:  #25 (line in Coconut source)
    import typing as T  #25 (line in Coconut source)
else:  #25 (line in Coconut source)
    try:  #25 (line in Coconut source)
        T = _coconut.typing  #25 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #25 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #25 (line in Coconut source)

import prelude.base.http1 as _H  #27 (line in Coconut source)
from prelude.base.classes import bind  #28 (line in Coconut source)
from prelude.base.classes import seqM  #28 (line in Coconut source)
from prelude.base.do_notation import do  #29 (line in Coconut source)
from prelude.base.io import IO  #30 (line in Coconut source)
from prelude.base.io import ioError  #30 (line in Coconut source)
from prelude.base.io import userError  #30 (line in Coconut source)
from prelude.base.types import Just  #31 (line in Coconut source)
from prelude.base.types import Maybe  #31 (line in Coconut source)
from prelude.base.types import Nothing  #31 (line in Coconut source)
from prelude.base.types import nothing  #31 (line in Coconut source)
from prelude.base.types import Unit  #31 (line in Coconut source)
from prelude.Control.Exception import bracketOnError  #32 (line in Coconut source)
from prelude.Control.Exception import finally_  #32 (line in Coconut source)
from prelude.Control.Exception import try_  #32 (line in Coconut source)
from prelude.Control.Monad import mapM_  #33 (line in Coconut source)
from prelude.Control.Monad import unless  #33 (line in Coconut source)
from prelude.Network.Mail.Mime import Address  #34 (line in Coconut source)
from prelude.Network.Mail.Mime import filePart  #34 (line in Coconut source)
from prelude.Network.Mail.Mime import fromString  #34 (line in Coconut source)
from prelude.Network.Mail.Mime import htmlPart  #34 (line in Coconut source)
from prelude.Network.Mail.Mime import Mail  #34 (line in Coconut source)
from prelude.Network.Mail.Mime import Part  #34 (line in Coconut source)
from prelude.Network.Mail.Mime import plainPart  #34 (line in Coconut source)
from prelude.Network.Mail.Mime import renderMail_  #34 (line in Coconut source)
from prelude.Network.Mail.Mime import renderSendMail  #34 (line in Coconut source)
from prelude.Network.Mail.Mime import renderSendMailCustom  #34 (line in Coconut source)
from prelude.Network.Mail.Mime import sendmail  #34 (line in Coconut source)
from prelude.Network.Mail.Mime import sendmailCustom  #34 (line in Coconut source)
from prelude.Network.Mail.SMTP.Auth import auth  #48 (line in Coconut source)
from prelude.Network.Mail.SMTP.Auth import authName  #48 (line in Coconut source)
from prelude.Network.Mail.SMTP.Auth import encodeLogin  #48 (line in Coconut source)
from prelude.Network.Mail.SMTP.Auth import encodeLoginOAuth  #48 (line in Coconut source)
from prelude.Network.Mail.SMTP.Auth import Token  #48 (line in Coconut source)
_coconut_star_import_0 = _coconut_star_import(_coconut.globals(), "prelude.Network.Mail.SMTP.Types")  # NOQA (re-exported)  #55 (line in Coconut source)
from prelude.Network.Mail.SMTP.Types import *  # NOQA (re-exported)  #55 (line in Coconut source)
_coconut_star_import_0.finish()  # NOQA (re-exported)  #55 (line in Coconut source)


class SMTPConnection():  #58 (line in Coconut source)
    """
    data SMTPConnection
    -- a connection to a server, and what else the server says it can do
    """  #62 (line in Coconut source)
    __slots__ = ("connection", "extensions")  #63 (line in Coconut source)

    def __init__(self, connection: _H.Connection, extensions: _coconut.typing.Sequence[bytes]=()) -> None:  #65 (line in Coconut source)
        self.connection = connection  # NOQA (initialization)  #66 (line in Coconut source)
        self.extensions = extensions  # NOQA (initialization)  #67 (line in Coconut source)


    def __eq__(self, other: object) -> bool:  #69 (line in Coconut source)
        return (isinstance)(other, SMTPConnection) and (  #70 (line in Coconut source)
            self.connection is T.cast(SMTPConnection, other).connection)  #71 (line in Coconut source)


    @_coconut_tco  #74 (line in Coconut source)
    def __hash__(self) -> int:  #74 (line in Coconut source)
        return _coconut_tail_call_of(hash)(self.connection)  #74 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #74 (line in Coconut source)

if TYPE_CHECKING:  #77 (line in Coconut source)
    _Reply = _coconut.TypeAliasType("_Reply", '(_coconut.typing.Tuple[ReplyCode, bytes])')  # type: _coconut.typing.TypeAlias  #77 (line in Coconut source)
else:  #77 (line in Coconut source)
    _Reply = _coconut_type_alias('_Reply', '(_coconut.typing.Tuple[ReplyCode, bytes])', _coconut.globals())  #77 (line in Coconut source)


#: how long to wait for an answer, which RFC 5321 says should be minutes
_PATIENCE = 600  #80 (line in Coconut source)


# Reading and writing:


def _reply_lines(connection: _H.Connection) -> _coconut.typing.Iterable[(_coconut.typing.Tuple[bytes, bytes])]:  #86 (line in Coconut source)
    """The code and the text of each line of a reply; all but the last have a - between them."""  #87 (line in Coconut source)
    line = _H.read_line(connection)  #88 (line in Coconut source)
    found = re.fullmatch(br"(?s)(\d{3})(?:([ -])(.*))?", line)  #89 (line in Coconut source)
    if found is None:  #90 (line in Coconut source)
        raise userError(f"not a reply from a mail server: {line!r}")  #91 (line in Coconut source)
    code, separator, text = found.groups(b"")  #92 (line in Coconut source)
    return (_coconut_chain(_coconut_lazy_list(_coconut_func() for _coconut_func in  #93 (line in Coconut source)
        (lambda: [(code, text),], lambda: (_reply_lines(connection) if separator == b"-" else [])))))  #94 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_reply_lines)  #86 (line in Coconut source)


def _read_reply(connection: _H.Connection) -> _Reply:  #98 (line in Coconut source)
    connection.set_timeout(_PATIENCE)  #99 (line in Coconut source)
    try:  #100 (line in Coconut source)
        lines = list(_reply_lines(connection))  #101 (line in Coconut source)
    except _H.HttpError:  #102 (line in Coconut source)
        raise userError("the mail server closed the connection") from None  #103 (line in Coconut source)
    return (int(lines[-1][0]), b"".join((text + b"\n" for _, text in lines)))  #104 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_read_reply)  #98 (line in Coconut source)


def _write_line(connection: _H.Connection, line: bytes) -> None:  #107 (line in Coconut source)
    if b"\n" in line or b"\r" in line:  #108 (line in Coconut source)
        raise ValueError(f"a command to a mail server is one line, not {line!r}")  #109 (line in Coconut source)
    connection.set_timeout(_PATIENCE)  #110 (line in Coconut source)
    connection.send(line + b"\r\n")  #111 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_write_line)  #107 (line in Coconut source)


@_coconut_tco  #114 (line in Coconut source)
def _asked(conn: SMTPConnection, line: bytes) -> IO[_Reply]:  #114 (line in Coconut source)
    """The reply to a line."""  #115 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: _ask(conn.connection, line))  #116 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_asked)  #114 (line in Coconut source)


@_coconut_tco  #119 (line in Coconut source)
def _ask(connection: _H.Connection, line: bytes) -> _Reply:  #119 (line in Coconut source)
    _write_line(connection, line)  #120 (line in Coconut source)
    return _coconut_tail_call_of(_read_reply)(connection)  #121 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_ask)  #119 (line in Coconut source)


def _transparent(content: bytes) -> bytes:  #124 (line in Coconut source)
    """Lines of a mail, in the way that they're sent: one with a . by itself ends them."""  #125 (line in Coconut source)
    return b"".join(  #126 (line in Coconut source)
        ((b"." if line.startswith(b".") else b"") + line.removesuffix(b"\r") + b"\r\n"  #127 (line in Coconut source)
        for line in content.removesuffix(b"\n").split(b"\n"))  #128 (line in Coconut source)
        ) + b".\r\n"  #129 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_transparent)  #124 (line in Coconut source)


@_coconut_tco  #132 (line in Coconut source)
def _send_content(connection: _H.Connection, content: bytes) -> _Reply:  #132 (line in Coconut source)
    connection.set_timeout(None)  #133 (line in Coconut source)
    connection.send(_transparent(content))  #134 (line in Coconut source)
    return _coconut_tail_call_of(_read_reply)(connection)  #135 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_send_content)  #132 (line in Coconut source)


@_coconut_tco  #138 (line in Coconut source)
def _expecting(expected: ReplyCode, problem: str, reply: _Reply) -> IO[Unit]:  #138 (line in Coconut source)
    return _coconut_tail_call_of(unless)(reply[0] == expected, ioError(userError(f"{problem} ({_described(reply)})")))  #139 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_expecting)  #138 (line in Coconut source)


def _described(reply: _Reply) -> str:  #142 (line in Coconut source)
    return (f"{reply[0]} {' '.join(reply[1].decode('utf-8', 'replace').split())}")  #143 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_described)  #142 (line in Coconut source)


if TYPE_CHECKING:  #147 (line in Coconut source)
    def _command_line(command: Command) -> bytes:  #147 (line in Coconut source)
        """A command that's a line, and has one reply."""  #147 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_0() -> None:  #147 (line in Coconut source)
            if _coconut.isinstance(command, _coconut.unhandled_data_type(HELO, 1)[0] or HELO) or _coconut.isinstance(command, _coconut.unhandled_data_type(EHLO, 1)[0] or EHLO) or _coconut.isinstance(command, _coconut.unhandled_data_type(MAIL, 1)[0] or MAIL) or _coconut.isinstance(command, _coconut.unhandled_data_type(RCPT, 1)[0] or RCPT) or _coconut.isinstance(command, _coconut.unhandled_data_type(EXPN, 1)[0] or EXPN) or _coconut.isinstance(command, _coconut.unhandled_data_type(VRFY, 1)[0] or VRFY) or _coconut.isinstance(command, _coconut.unhandled_data_type(HELP, 1)[0] or HELP) or _coconut.isinstance(command, _coconut.unhandled_data_type(DATA, 1)[0] or DATA) or _coconut.isinstance(command, _coconut.unhandled_data_type(AUTH, 3)[0] or AUTH) or _coconut.isinstance(command, _coconut.unhandled_data_type(NOOP, 0)[0] or NOOP) or _coconut.isinstance(command, _coconut.unhandled_data_type(RSET, 0)[0] or RSET) or _coconut.isinstance(command, _coconut.unhandled_data_type(QUIT, 0)[0] or QUIT) or _coconut.isinstance(command, _coconut.unhandled_data_type(STARTTLS, 0)[0] or STARTTLS):  #147 (line in Coconut source)
                pass  #147 (line in Coconut source)
            else:  #147 (line in Coconut source)
                _coconut.match_must_be_total(command)  #147 (line in Coconut source)
        _coconut_case_fields_0 = _coconut_match_fields(None, HELO, 'HELO', 1)  # type: _coconut_matched_fields  #150 (line in Coconut source)
        _coconut_case_fields_1 = _coconut_match_fields(None, EHLO, 'EHLO', 1)  # type: _coconut_matched_fields  #151 (line in Coconut source)
        _coconut_case_fields_2 = _coconut_match_fields(None, MAIL, 'MAIL', 1)  # type: _coconut_matched_fields  #152 (line in Coconut source)
        _coconut_case_fields_3 = _coconut_match_fields(None, RCPT, 'RCPT', 1)  # type: _coconut_matched_fields  #153 (line in Coconut source)
        _coconut_case_fields_4 = _coconut_match_fields(None, EXPN, 'EXPN', 1)  # type: _coconut_matched_fields  #154 (line in Coconut source)
        _coconut_case_fields_5 = _coconut_match_fields(None, VRFY, 'VRFY', 1)  # type: _coconut_matched_fields  #155 (line in Coconut source)
        _coconut_case_fields_6 = _coconut_match_fields(None, HELP, 'HELP', 1)  # type: _coconut_matched_fields  #156 (line in Coconut source)
        _coconut_case_fields_7 = _coconut_match_fields(None, DATA, 'DATA', 1)  # type: _coconut_matched_fields  #157 (line in Coconut source)
        _coconut_case_fields_8 = _coconut_match_fields(None, AUTH, 'AUTH', 3)  # type: _coconut_matched_fields  #158 (line in Coconut source)
        _coconut_case_fields_9 = _coconut_match_fields(None, NOOP, 'NOOP', 0)  # type: _coconut_matched_fields  #159 (line in Coconut source)
        _coconut_case_fields_10 = _coconut_match_fields(None, RSET, 'RSET', 0)  # type: _coconut_matched_fields  #160 (line in Coconut source)
        _coconut_case_fields_11 = _coconut_match_fields(None, QUIT, 'QUIT', 0)  # type: _coconut_matched_fields  #161 (line in Coconut source)
        _coconut_case_fields_12 = _coconut_match_fields(None, STARTTLS, 'STARTTLS', 0)  # type: _coconut_matched_fields  #162 (line in Coconut source)
        if _coconut.isinstance(command, HELO):  #150 (line in Coconut source)
            _coconut_case_host_0 = _coconut.data_fields_tuple(_coconut.fields_of(HELO)(command))[0]  #150 (line in Coconut source)
            return b"HELO " + _coconut_case_host_0  #150 (line in Coconut source)
        if _coconut.isinstance(command, EHLO):  #151 (line in Coconut source)
            _coconut_case_host_1 = _coconut.data_fields_tuple(_coconut.fields_of(EHLO)(command))[0]  #151 (line in Coconut source)
            return b"EHLO " + _coconut_case_host_1  #151 (line in Coconut source)
        if _coconut.isinstance(command, MAIL):  #152 (line in Coconut source)
            sender = _coconut.data_fields_tuple(_coconut.fields_of(MAIL)(command))[0]  #152 (line in Coconut source)
            return b"MAIL FROM:<%b>" % sender  #152 (line in Coconut source)
        if _coconut.isinstance(command, RCPT):  #153 (line in Coconut source)
            receiver = _coconut.data_fields_tuple(_coconut.fields_of(RCPT)(command))[0]  #153 (line in Coconut source)
            return b"RCPT TO:<%b>" % receiver  #153 (line in Coconut source)
        if _coconut.isinstance(command, EXPN):  #154 (line in Coconut source)
            _coconut_case_name_0 = _coconut.data_fields_tuple(_coconut.fields_of(EXPN)(command))[0]  #154 (line in Coconut source)
            return b"EXPN " + _coconut_case_name_0  #154 (line in Coconut source)
        if _coconut.isinstance(command, VRFY):  #155 (line in Coconut source)
            _coconut_case_name_1 = _coconut.data_fields_tuple(_coconut.fields_of(VRFY)(command))[0]  #155 (line in Coconut source)
            return b"VRFY " + _coconut_case_name_1  #155 (line in Coconut source)
        if _coconut.isinstance(command, HELP):  #156 (line in Coconut source)
            topic = _coconut.data_fields_tuple(_coconut.fields_of(HELP)(command))[0]  #156 (line in Coconut source)
            return b"HELP " + topic if topic else b"HELP"  #156 (line in Coconut source)
        if _coconut.isinstance(command, DATA):  #157 (line in Coconut source)
            return b"DATA"  #157 (line in Coconut source)
        if _coconut.isinstance(command, AUTH):  #158 (line in Coconut source)
            kind = _coconut.data_fields_tuple(_coconut.fields_of(AUTH)(command))[0]  #158 (line in Coconut source)
            return b"AUTH " + authName(kind).encode()  #158 (line in Coconut source)
        _coconut_case_instance_0 = _coconut.instance_of(NOOP, _coconut.typing.cast(NOOP, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #159 (line in Coconut source)
        if _coconut.is_instance(command, _coconut_case_instance_0):  #159 (line in Coconut source)
            return b"NOOP"  #159 (line in Coconut source)
        _coconut_case_instance_1 = _coconut.instance_of(RSET, _coconut.typing.cast(RSET, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #160 (line in Coconut source)
        if _coconut.is_instance(command, _coconut_case_instance_1):  #160 (line in Coconut source)
            return b"RSET"  #160 (line in Coconut source)
        _coconut_case_instance_2 = _coconut.instance_of(QUIT, _coconut.typing.cast(QUIT, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #161 (line in Coconut source)
        if _coconut.is_instance(command, _coconut_case_instance_2):  #161 (line in Coconut source)
            return b"QUIT"  #161 (line in Coconut source)
        _coconut_case_instance_3 = _coconut.instance_of(STARTTLS, _coconut.typing.cast(STARTTLS, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #162 (line in Coconut source)
        if _coconut.is_instance(command, _coconut_case_instance_3):  #162 (line in Coconut source)
            return b"STARTTLS"  #162 (line in Coconut source)


        raise _coconut.NotImplementedError  #147 (line in Coconut source)
else:  #147 (line in Coconut source)
    @_coconut_match_params('1 command', {"command": 'Command', "return": 'bytes'})  #147 (line in Coconut source)
    def _command_line(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #147 (line in Coconut source)
        """A command that's a line, and has one reply."""  #147 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #147 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #147 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #147 (line in Coconut source)
        if not _coconut_match_check_0:  #150 (line in Coconut source)
            if _coconut_match_args_len == 1:  #150 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[0]  #150 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_0, HELO if TYPE_CHECKING or _coconut_type(HELO) is _coconut_type else _coconut_checkable(HELO)):  #150 (line in Coconut source)
                    _coconut_match_temp_1 = _coconut_match_fields(_coconut_match_temp_0, HELO, 'HELO', 1)  # type: _coconut_matched_fields  #150 (line in Coconut source)
                    if _coconut_match_temp_1 is not None:  #150 (line in Coconut source)
                        _coconut_match_set_name_host = _coconut_match_temp_1[0]  #150 (line in Coconut source)
                        if not _coconut_match_kwargs:  #150 (line in Coconut source)
                            _coconut_match_check_0 = True  #150 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_1 is None:  #150 (line in Coconut source)
                        _coconut_match_check_0 = None  #150 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_0, HELO, 'HELO', 1, ())  #150 (line in Coconut source)
            if _coconut_match_check_0:  #150 (line in Coconut source)
                host = _coconut_match_set_name_host  #150 (line in Coconut source)

                return b"HELO " + host  #150 (line in Coconut source)

        if not _coconut_match_check_0:  #151 (line in Coconut source)
            if _coconut_match_args_len == 1:  #151 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_args[0]  #151 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_2, EHLO if TYPE_CHECKING or _coconut_type(EHLO) is _coconut_type else _coconut_checkable(EHLO)):  #151 (line in Coconut source)
                    _coconut_match_temp_3 = _coconut_match_fields(_coconut_match_temp_2, EHLO, 'EHLO', 1)  # type: _coconut_matched_fields  #151 (line in Coconut source)
                    if _coconut_match_temp_3 is not None:  #151 (line in Coconut source)
                        _coconut_match_set_name_host = _coconut_match_temp_3[0]  #151 (line in Coconut source)
                        if not _coconut_match_kwargs:  #151 (line in Coconut source)
                            _coconut_match_check_0 = True  #151 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_3 is None:  #151 (line in Coconut source)
                        _coconut_match_check_0 = None  #151 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_2, EHLO, 'EHLO', 1, ())  #151 (line in Coconut source)
            if _coconut_match_check_0:  #151 (line in Coconut source)
                host = _coconut_match_set_name_host  #151 (line in Coconut source)

                return b"EHLO " + host  #151 (line in Coconut source)

        if not _coconut_match_check_0:  #152 (line in Coconut source)
            if _coconut_match_args_len == 1:  #152 (line in Coconut source)
                _coconut_match_temp_4 = _coconut_match_args[0]  #152 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_4, MAIL if TYPE_CHECKING or _coconut_type(MAIL) is _coconut_type else _coconut_checkable(MAIL)):  #152 (line in Coconut source)
                    _coconut_match_temp_5 = _coconut_match_fields(_coconut_match_temp_4, MAIL, 'MAIL', 1)  # type: _coconut_matched_fields  #152 (line in Coconut source)
                    if _coconut_match_temp_5 is not None:  #152 (line in Coconut source)
                        _coconut_match_set_name_sender = _coconut_match_temp_5[0]  #152 (line in Coconut source)
                        if not _coconut_match_kwargs:  #152 (line in Coconut source)
                            _coconut_match_check_0 = True  #152 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_5 is None:  #152 (line in Coconut source)
                        _coconut_match_check_0 = None  #152 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_4, MAIL, 'MAIL', 1, ())  #152 (line in Coconut source)
            if _coconut_match_check_0:  #152 (line in Coconut source)
                sender = _coconut_match_set_name_sender  #152 (line in Coconut source)

                return b"MAIL FROM:<%b>" % sender  #152 (line in Coconut source)

        if not _coconut_match_check_0:  #153 (line in Coconut source)
            if _coconut_match_args_len == 1:  #153 (line in Coconut source)
                _coconut_match_temp_6 = _coconut_match_args[0]  #153 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_6, RCPT if TYPE_CHECKING or _coconut_type(RCPT) is _coconut_type else _coconut_checkable(RCPT)):  #153 (line in Coconut source)
                    _coconut_match_temp_7 = _coconut_match_fields(_coconut_match_temp_6, RCPT, 'RCPT', 1)  # type: _coconut_matched_fields  #153 (line in Coconut source)
                    if _coconut_match_temp_7 is not None:  #153 (line in Coconut source)
                        _coconut_match_set_name_receiver = _coconut_match_temp_7[0]  #153 (line in Coconut source)
                        if not _coconut_match_kwargs:  #153 (line in Coconut source)
                            _coconut_match_check_0 = True  #153 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_7 is None:  #153 (line in Coconut source)
                        _coconut_match_check_0 = None  #153 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_6, RCPT, 'RCPT', 1, ())  #153 (line in Coconut source)
            if _coconut_match_check_0:  #153 (line in Coconut source)
                receiver = _coconut_match_set_name_receiver  #153 (line in Coconut source)

                return b"RCPT TO:<%b>" % receiver  #153 (line in Coconut source)

        if not _coconut_match_check_0:  #154 (line in Coconut source)
            if _coconut_match_args_len == 1:  #154 (line in Coconut source)
                _coconut_match_temp_8 = _coconut_match_args[0]  #154 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_8, EXPN if TYPE_CHECKING or _coconut_type(EXPN) is _coconut_type else _coconut_checkable(EXPN)):  #154 (line in Coconut source)
                    _coconut_match_temp_9 = _coconut_match_fields(_coconut_match_temp_8, EXPN, 'EXPN', 1)  # type: _coconut_matched_fields  #154 (line in Coconut source)
                    if _coconut_match_temp_9 is not None:  #154 (line in Coconut source)
                        _coconut_match_set_name_name = _coconut_match_temp_9[0]  #154 (line in Coconut source)
                        if not _coconut_match_kwargs:  #154 (line in Coconut source)
                            _coconut_match_check_0 = True  #154 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_9 is None:  #154 (line in Coconut source)
                        _coconut_match_check_0 = None  #154 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_8, EXPN, 'EXPN', 1, ())  #154 (line in Coconut source)
            if _coconut_match_check_0:  #154 (line in Coconut source)
                name = _coconut_match_set_name_name  #154 (line in Coconut source)

                return b"EXPN " + name  #154 (line in Coconut source)

        if not _coconut_match_check_0:  #155 (line in Coconut source)
            if _coconut_match_args_len == 1:  #155 (line in Coconut source)
                _coconut_match_temp_10 = _coconut_match_args[0]  #155 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_10, VRFY if TYPE_CHECKING or _coconut_type(VRFY) is _coconut_type else _coconut_checkable(VRFY)):  #155 (line in Coconut source)
                    _coconut_match_temp_11 = _coconut_match_fields(_coconut_match_temp_10, VRFY, 'VRFY', 1)  # type: _coconut_matched_fields  #155 (line in Coconut source)
                    if _coconut_match_temp_11 is not None:  #155 (line in Coconut source)
                        _coconut_match_set_name_name = _coconut_match_temp_11[0]  #155 (line in Coconut source)
                        if not _coconut_match_kwargs:  #155 (line in Coconut source)
                            _coconut_match_check_0 = True  #155 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_11 is None:  #155 (line in Coconut source)
                        _coconut_match_check_0 = None  #155 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_10, VRFY, 'VRFY', 1, ())  #155 (line in Coconut source)
            if _coconut_match_check_0:  #155 (line in Coconut source)
                name = _coconut_match_set_name_name  #155 (line in Coconut source)

                return b"VRFY " + name  #155 (line in Coconut source)

        if not _coconut_match_check_0:  #156 (line in Coconut source)
            if _coconut_match_args_len == 1:  #156 (line in Coconut source)
                _coconut_match_temp_12 = _coconut_match_args[0]  #156 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_12, HELP if TYPE_CHECKING or _coconut_type(HELP) is _coconut_type else _coconut_checkable(HELP)):  #156 (line in Coconut source)
                    _coconut_match_temp_13 = _coconut_match_fields(_coconut_match_temp_12, HELP, 'HELP', 1)  # type: _coconut_matched_fields  #156 (line in Coconut source)
                    if _coconut_match_temp_13 is not None:  #156 (line in Coconut source)
                        _coconut_match_set_name_topic = _coconut_match_temp_13[0]  #156 (line in Coconut source)
                        if not _coconut_match_kwargs:  #156 (line in Coconut source)
                            _coconut_match_check_0 = True  #156 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_13 is None:  #156 (line in Coconut source)
                        _coconut_match_check_0 = None  #156 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_12, HELP, 'HELP', 1, ())  #156 (line in Coconut source)
            if _coconut_match_check_0:  #156 (line in Coconut source)
                topic = _coconut_match_set_name_topic  #156 (line in Coconut source)

                return b"HELP " + topic if topic else b"HELP"  #156 (line in Coconut source)

        if not _coconut_match_check_0:  #157 (line in Coconut source)
            if _coconut_match_args_len == 1:  #157 (line in Coconut source)
                _coconut_match_temp_14 = _coconut_match_args[0]  #157 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_14, DATA if TYPE_CHECKING or _coconut_type(DATA) is _coconut_type else _coconut_checkable(DATA)):  #157 (line in Coconut source)
                    _coconut_match_temp_15 = _coconut_match_fields(_coconut_match_temp_14, DATA, 'DATA', 1)  # type: _coconut_matched_fields  #157 (line in Coconut source)
                    if _coconut_match_temp_15 is not None:  #157 (line in Coconut source)
                        if not _coconut_match_kwargs:  #157 (line in Coconut source)
                            _coconut_match_check_0 = True  #157 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_15 is None:  #157 (line in Coconut source)
                        _coconut_match_check_0 = None  #157 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_14, DATA, 'DATA', 1, ())  #157 (line in Coconut source)
            if _coconut_match_check_0:  #157 (line in Coconut source)

                return b"DATA"  #157 (line in Coconut source)

        if not _coconut_match_check_0:  #158 (line in Coconut source)
            if _coconut_match_args_len == 1:  #158 (line in Coconut source)
                _coconut_match_temp_16 = _coconut_match_args[0]  #158 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_16, AUTH if TYPE_CHECKING or _coconut_type(AUTH) is _coconut_type else _coconut_checkable(AUTH)):  #158 (line in Coconut source)
                    _coconut_match_temp_17 = _coconut_match_fields(_coconut_match_temp_16, AUTH, 'AUTH', 3)  # type: _coconut_matched_fields  #158 (line in Coconut source)
                    if _coconut_match_temp_17 is not None:  #158 (line in Coconut source)
                        _coconut_match_set_name_kind = _coconut_match_temp_17[0]  #158 (line in Coconut source)
                        if not _coconut_match_kwargs:  #158 (line in Coconut source)
                            _coconut_match_check_0 = True  #158 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_17 is None:  #158 (line in Coconut source)
                        _coconut_match_check_0 = None  #158 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_16, AUTH, 'AUTH', 3, ())  #158 (line in Coconut source)
            if _coconut_match_check_0:  #158 (line in Coconut source)
                kind = _coconut_match_set_name_kind  #158 (line in Coconut source)

                return b"AUTH " + authName(kind).encode()  #158 (line in Coconut source)

        if not _coconut_match_check_0:  #159 (line in Coconut source)
            if _coconut_match_args_len == 1:  #159 (line in Coconut source)
                _coconut_match_temp_18 = _coconut_match_args[0]  #159 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_18, NOOP if TYPE_CHECKING or _coconut_type(NOOP) is _coconut_type else _coconut_checkable(NOOP)):  #159 (line in Coconut source)
                    _coconut_match_temp_19 = _coconut_match_fields(_coconut_match_temp_18, NOOP, 'NOOP', 0)  # type: _coconut_matched_fields  #159 (line in Coconut source)
                    if _coconut_match_temp_19 is not None:  #159 (line in Coconut source)
                        if not _coconut_match_kwargs:  #159 (line in Coconut source)
                            _coconut_match_check_0 = True  #159 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_19 is None:  #159 (line in Coconut source)
                        _coconut_match_check_0 = None  #159 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_18, NOOP, 'NOOP', 0, ())  #159 (line in Coconut source)
            if _coconut_match_check_0:  #159 (line in Coconut source)

                return b"NOOP"  #159 (line in Coconut source)

        if not _coconut_match_check_0:  #160 (line in Coconut source)
            if _coconut_match_args_len == 1:  #160 (line in Coconut source)
                _coconut_match_temp_20 = _coconut_match_args[0]  #160 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_20, RSET if TYPE_CHECKING or _coconut_type(RSET) is _coconut_type else _coconut_checkable(RSET)):  #160 (line in Coconut source)
                    _coconut_match_temp_21 = _coconut_match_fields(_coconut_match_temp_20, RSET, 'RSET', 0)  # type: _coconut_matched_fields  #160 (line in Coconut source)
                    if _coconut_match_temp_21 is not None:  #160 (line in Coconut source)
                        if not _coconut_match_kwargs:  #160 (line in Coconut source)
                            _coconut_match_check_0 = True  #160 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_21 is None:  #160 (line in Coconut source)
                        _coconut_match_check_0 = None  #160 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_20, RSET, 'RSET', 0, ())  #160 (line in Coconut source)
            if _coconut_match_check_0:  #160 (line in Coconut source)

                return b"RSET"  #160 (line in Coconut source)

        if not _coconut_match_check_0:  #161 (line in Coconut source)
            if _coconut_match_args_len == 1:  #161 (line in Coconut source)
                _coconut_match_temp_22 = _coconut_match_args[0]  #161 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_22, QUIT if TYPE_CHECKING or _coconut_type(QUIT) is _coconut_type else _coconut_checkable(QUIT)):  #161 (line in Coconut source)
                    _coconut_match_temp_23 = _coconut_match_fields(_coconut_match_temp_22, QUIT, 'QUIT', 0)  # type: _coconut_matched_fields  #161 (line in Coconut source)
                    if _coconut_match_temp_23 is not None:  #161 (line in Coconut source)
                        if not _coconut_match_kwargs:  #161 (line in Coconut source)
                            _coconut_match_check_0 = True  #161 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_23 is None:  #161 (line in Coconut source)
                        _coconut_match_check_0 = None  #161 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_22, QUIT, 'QUIT', 0, ())  #161 (line in Coconut source)
            if _coconut_match_check_0:  #161 (line in Coconut source)

                return b"QUIT"  #161 (line in Coconut source)

        if not _coconut_match_check_0:  #162 (line in Coconut source)
            if _coconut_match_args_len == 1:  #162 (line in Coconut source)
                _coconut_match_temp_24 = _coconut_match_args[0]  #162 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_24, STARTTLS if TYPE_CHECKING or _coconut_type(STARTTLS) is _coconut_type else _coconut_checkable(STARTTLS)):  #162 (line in Coconut source)
                    _coconut_match_temp_25 = _coconut_match_fields(_coconut_match_temp_24, STARTTLS, 'STARTTLS', 0)  # type: _coconut_matched_fields  #162 (line in Coconut source)
                    if _coconut_match_temp_25 is not None:  #162 (line in Coconut source)
                        if not _coconut_match_kwargs:  #162 (line in Coconut source)
                            _coconut_match_check_0 = True  #162 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_25 is None:  #162 (line in Coconut source)
                        _coconut_match_check_0 = None  #162 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_24, STARTTLS, 'STARTTLS', 0, ())  #162 (line in Coconut source)
            if _coconut_match_check_0:  #162 (line in Coconut source)

                return b"STARTTLS"  #162 (line in Coconut source)



        if not _coconut_match_check_0:  #147 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _command_line', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_0 is None and _coconut_match_left_out_0)  #147 (line in Coconut source)




if TYPE_CHECKING:  #165 (line in Coconut source)
    @_coconut_tco  #165 (line in Coconut source)
    def sendCommand(conn: SMTPConnection, command: Command) -> IO[_Reply]:  #165 (line in Coconut source)
        """
    sendCommand :: SMTPConnection -> Command -> IO (ReplyCode, ByteString)
    -- the reply to a command, or to the last part of one that has several
    """  #165 (line in Coconut source)

        _coconut_case_instance_4 = _coconut.instance_of(DATA, _coconut.typing.cast(DATA, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #171 (line in Coconut source)
        if _coconut.is_instance(command, _coconut_case_instance_4):  #171 (line in Coconut source)
            _coconut_case_command_0 = command  #171 (line in Coconut source)
            return (seqM)((bind)(_asked(conn, _command_line(_coconut_case_command_0)),  #172 (line in Coconut source)
                (lambda reply: _expecting(354, "this server cannot accept any data", reply))),  #173 (line in Coconut source)
                IO(lambda: _send_content(conn.connection, _coconut_case_command_0.content)))  #174 (line in Coconut source)
        _coconut_case_instance_5 = _coconut.instance_of(AUTH, _coconut.typing.cast(AUTH, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #175 (line in Coconut source)
        if _coconut.is_instance(command, _coconut_case_instance_5):  #175 (line in Coconut source)
            _coconut_case_command_1 = command  #175 (line in Coconut source)
            return _authenticated(conn, _coconut_case_command_1)  #175 (line in Coconut source)
        return _asked(conn, _command_line(command))  #176 (line in Coconut source)


else:  #165 (line in Coconut source)
    @_coconut_tco  #165 (line in Coconut source)
    @_coconut_match_params('0 conn, command', {"conn": 'SMTPConnection', "command": 'Command', "return": 'IO[_Reply]'})  #165 (line in Coconut source)
    def sendCommand(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #165 (line in Coconut source)
        """
    sendCommand :: SMTPConnection -> Command -> IO (ReplyCode, ByteString)
    -- the reply to a command, or to the last part of one that has several
    """  #165 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #165 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #165 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #165 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #165 (line in Coconut source)
        if not _coconut_match_check_1:  #171 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #171 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("conn" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("command" in _coconut_match_kwargs)):  #171 (line in Coconut source)
                _coconut_match_temp_26 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("conn")  #171 (line in Coconut source)
                _coconut_match_temp_27 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("command")  #171 (line in Coconut source)
                _coconut_match_set_name_conn = _coconut_match_temp_26  #171 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_27, DATA):  #171 (line in Coconut source)
                    _coconut_match_set_name_command = _coconut_match_temp_27  #171 (line in Coconut source)
                    if not _coconut_match_kwargs:  #171 (line in Coconut source)
                        _coconut_match_check_1 = True  #171 (line in Coconut source)
            if _coconut_match_check_1:  #171 (line in Coconut source)
                conn = _coconut_match_set_name_conn  #171 (line in Coconut source)
                command = _coconut_match_set_name_command  #171 (line in Coconut source)

                return _coconut_tail_call_of((seqM))(  #174 (line in Coconut source)
                    (bind)(_asked(conn, _command_line(command)),  #172 (line in Coconut source)
                    (lambda reply: _expecting(354, "this server cannot accept any data", reply))),  #173 (line in Coconut source)
                    IO(lambda: _send_content(conn.connection, command.content)))  #174 (line in Coconut source)

        if not _coconut_match_check_1:  #175 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #175 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("conn" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("command" in _coconut_match_kwargs)):  #175 (line in Coconut source)
                _coconut_match_temp_28 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("conn")  #175 (line in Coconut source)
                _coconut_match_temp_29 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("command")  #175 (line in Coconut source)
                _coconut_match_set_name_conn = _coconut_match_temp_28  #175 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_29, AUTH):  #175 (line in Coconut source)
                    _coconut_match_set_name_command = _coconut_match_temp_29  #175 (line in Coconut source)
                    if not _coconut_match_kwargs:  #175 (line in Coconut source)
                        _coconut_match_check_1 = True  #175 (line in Coconut source)
            if _coconut_match_check_1:  #175 (line in Coconut source)
                conn = _coconut_match_set_name_conn  #175 (line in Coconut source)
                command = _coconut_match_set_name_command  #175 (line in Coconut source)

                return _coconut_tail_call_of(_authenticated)(conn, command)  #175 (line in Coconut source)

        if not _coconut_match_check_1:  #176 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #176 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("conn" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("command" in _coconut_match_kwargs)):  #176 (line in Coconut source)
                _coconut_match_temp_30 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("conn")  #176 (line in Coconut source)
                _coconut_match_temp_31 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("command")  #176 (line in Coconut source)
                _coconut_match_set_name_conn = _coconut_match_temp_30  #176 (line in Coconut source)
                _coconut_match_set_name_command = _coconut_match_temp_31  #176 (line in Coconut source)
                if not _coconut_match_kwargs:  #176 (line in Coconut source)
                    _coconut_match_check_1 = True  #176 (line in Coconut source)
            if _coconut_match_check_1:  #176 (line in Coconut source)
                conn = _coconut_match_set_name_conn  #176 (line in Coconut source)
                command = _coconut_match_set_name_command  #176 (line in Coconut source)

                return _coconut_tail_call_of(_asked)(conn, _command_line(command))  #176 (line in Coconut source)



        if _coconut_match_check_1 is False:  #165 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def sendCommand', _coconut_match_args, _coconut_match_kwargs)  #165 (line in Coconut source)




_REFUSED = "authentication failed"  #179 (line in Coconut source)


if TYPE_CHECKING:  #182 (line in Coconut source)
    @_coconut_tco  #182 (line in Coconut source)
    def _authenticated(conn: SMTPConnection, command: AUTH) -> IO[_Reply]:  #182 (line in Coconut source)

        _coconut_case_fields_13 = _coconut_match_fields(None, AUTH, 'AUTH', 3)  # type: _coconut_matched_fields  #184 (line in Coconut source)
        _coconut_case_fields_14 = _coconut_match_fields(None, LOGIN, 'LOGIN', 0)  # type: _coconut_matched_fields  #184 (line in Coconut source)
        _coconut_case_fields_15 = _coconut_match_fields(None, AUTH, 'AUTH', 3)  # type: _coconut_matched_fields  #187 (line in Coconut source)
        _coconut_case_fields_16 = _coconut_match_fields(None, LOGIN_OAUTH, 'LOGIN_OAUTH', 0)  # type: _coconut_matched_fields  #187 (line in Coconut source)
        _coconut_case_instance_6 = _coconut.instance_of(LOGIN, _coconut.typing.cast(LOGIN, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #184 (line in Coconut source)
        if _coconut.isinstance(command, AUTH) and _coconut.bool():  #184 (line in Coconut source)
            _coconut_case_item_0 = _coconut.data_fields_tuple(_coconut.fields_of(AUTH)(command))[0]  #184 (line in Coconut source)
            assert _coconut.is_instance(_coconut_case_item_0, _coconut_case_instance_6)  #184 (line in Coconut source)
            _coconut_case_user_0 = _coconut.data_fields_tuple(_coconut.fields_of(AUTH)(command))[1]  #184 (line in Coconut source)
            password = _coconut.data_fields_tuple(_coconut.fields_of(AUTH)(command))[2]  #184 (line in Coconut source)
            return _logged_in(  #184 (line in Coconut source)
                conn, [b"AUTH LOGIN", *encodeLogin(_coconut_case_user_0, password)])  #185 (line in Coconut source)
        _coconut_case_instance_7 = _coconut.instance_of(LOGIN_OAUTH, _coconut.typing.cast(LOGIN_OAUTH, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #187 (line in Coconut source)
        if _coconut.isinstance(command, AUTH) and _coconut.bool():  #187 (line in Coconut source)
            _coconut_case_item_1 = _coconut.data_fields_tuple(_coconut.fields_of(AUTH)(command))[0]  #187 (line in Coconut source)
            assert _coconut.is_instance(_coconut_case_item_1, _coconut_case_instance_7)  #187 (line in Coconut source)
            _coconut_case_user_1 = _coconut.data_fields_tuple(_coconut.fields_of(AUTH)(command))[1]  #187 (line in Coconut source)
            token = _coconut.data_fields_tuple(_coconut.fields_of(AUTH)(command))[2]  #187 (line in Coconut source)
            return _logged_in(  #187 (line in Coconut source)
                conn, [b"AUTH XOAUTH2", encodeLoginOAuth(_coconut_case_user_1, token)])  #188 (line in Coconut source)
        _coconut_case_command_2 = _coconut_sentinel  #190 (line in Coconut source)
        return (bind)(_asked(conn, _command_line(_coconut_case_command_2))  #190 (line in Coconut source)
            , (lambda reply: (seqM)(_expecting(334, _REFUSED, reply), _asked(  #191 (line in Coconut source)
                conn, auth(_coconut_case_command_2.kind, reply[1].decode(), _coconut_case_command_2.user, _coconut_case_command_2.password)))))  #192 (line in Coconut source)


else:  #182 (line in Coconut source)
    @_coconut_tco  #182 (line in Coconut source)
    @_coconut_match_params('0 conn, command', {"conn": 'SMTPConnection', "command": 'AUTH', "return": 'IO[_Reply]'})  #182 (line in Coconut source)
    def _authenticated(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #182 (line in Coconut source)

        _coconut_match_check_2 = False  # type: _coconut.bool  #182 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #182 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #182 (line in Coconut source)
        if not TYPE_CHECKING:  #182 (line in Coconut source)
            _coconut_match_temp_32 = _coconut_sentinel  #182 (line in Coconut source)
        if not _coconut_match_check_2:  #184 (line in Coconut source)
            if not TYPE_CHECKING:  #184 (line in Coconut source)
                _coconut_case_fact_0 = (_coconut.isinstance(_coconut_match_args[1], AUTH if TYPE_CHECKING or _coconut_type(AUTH) is _coconut_type else _coconut_checkable(AUTH))) if _coconut_match_args_len == 2 else False  #184 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_0:  #184 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("conn" not in _coconut_match_kwargs):  #184 (line in Coconut source)
                    _coconut_match_set_name_conn = _coconut_match_args[0]  #184 (line in Coconut source)
                    _coconut_match_temp_33 = _coconut_match_args[1]  #184 (line in Coconut source)
                    if (not TYPE_CHECKING or _coconut.isinstance(_coconut_match_temp_33, AUTH if TYPE_CHECKING or _coconut_type(AUTH) is _coconut_type else _coconut_checkable(AUTH))):  #184 (line in Coconut source)
                        _coconut_match_temp_32 = _coconut_match_fields(_coconut_match_temp_33, AUTH, 'AUTH', 3)  # type: _coconut_matched_fields  #184 (line in Coconut source)
                        if _coconut_match_temp_32 is not None:  #184 (line in Coconut source)
                            _coconut_match_temp_34 = _coconut_match_temp_32[0]  #184 (line in Coconut source)
                            _coconut_match_set_name_user = _coconut_match_temp_32[1]  #184 (line in Coconut source)
                            _coconut_match_set_name_password = _coconut_match_temp_32[2]  #184 (line in Coconut source)
                            if _coconut.isinstance(_coconut_match_temp_34, LOGIN if TYPE_CHECKING or _coconut_type(LOGIN) is _coconut_type else _coconut_checkable(LOGIN)):  #184 (line in Coconut source)
                                _coconut_match_temp_35 = _coconut_match_fields(_coconut_match_temp_34, LOGIN, 'LOGIN', 0)  # type: _coconut_matched_fields  #184 (line in Coconut source)
                                if _coconut_match_temp_35 is not None:  #184 (line in Coconut source)
                                    if not _coconut_match_kwargs:  #184 (line in Coconut source)
                                        _coconut_match_check_2 = True  #184 (line in Coconut source)
                                elif not TYPE_CHECKING and _coconut_match_temp_35 is None:  #184 (line in Coconut source)
                                    _coconut_match_check_2 = None  #184 (line in Coconut source)
                                    _coconut_match_left_out_1 = (_coconut_match_temp_34, LOGIN, 'LOGIN', 0, ())  #184 (line in Coconut source)
                        elif not TYPE_CHECKING and _coconut_match_temp_32 is None:  #184 (line in Coconut source)
                            _coconut_match_check_2 = None  #184 (line in Coconut source)
                            _coconut_match_left_out_1 = (_coconut_match_temp_33, AUTH, 'AUTH', 3, ())  #184 (line in Coconut source)
                if _coconut_match_check_2:  #184 (line in Coconut source)
                    conn = _coconut_match_set_name_conn  #184 (line in Coconut source)
                    user = _coconut_match_set_name_user  #184 (line in Coconut source)
                    password = _coconut_match_set_name_password  #184 (line in Coconut source)

                    return _coconut_tail_call_of(_logged_in)(  #184 (line in Coconut source)
                        conn, [b"AUTH LOGIN", *encodeLogin(user, password)])  #185 (line in Coconut source)

        if not _coconut_match_check_2:  #187 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_0:  #187 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("conn" not in _coconut_match_kwargs):  #187 (line in Coconut source)
                    _coconut_match_set_name_conn = _coconut_match_args[0]  #187 (line in Coconut source)
                    _coconut_match_temp_36 = _coconut_match_args[1]  #187 (line in Coconut source)
                    if (not TYPE_CHECKING or _coconut.isinstance(_coconut_match_temp_36, AUTH if TYPE_CHECKING or _coconut_type(AUTH) is _coconut_type else _coconut_checkable(AUTH))):  #187 (line in Coconut source)
                        _coconut_match_temp_37 = _coconut_match_fields(_coconut_match_temp_36, AUTH, 'AUTH', 3) if TYPE_CHECKING or _coconut_match_temp_32 is not _coconut_match_temp_36 else _coconut_match_temp_36  # type: _coconut_matched_fields  #187 (line in Coconut source)
                        if _coconut_match_temp_37 is not None:  #187 (line in Coconut source)
                            _coconut_match_temp_38 = _coconut_match_temp_37[0]  #187 (line in Coconut source)
                            _coconut_match_set_name_user = _coconut_match_temp_37[1]  #187 (line in Coconut source)
                            _coconut_match_set_name_token = _coconut_match_temp_37[2]  #187 (line in Coconut source)
                            if _coconut.isinstance(_coconut_match_temp_38, LOGIN_OAUTH if TYPE_CHECKING or _coconut_type(LOGIN_OAUTH) is _coconut_type else _coconut_checkable(LOGIN_OAUTH)):  #187 (line in Coconut source)
                                _coconut_match_temp_39 = _coconut_match_fields(_coconut_match_temp_38, LOGIN_OAUTH, 'LOGIN_OAUTH', 0)  # type: _coconut_matched_fields  #187 (line in Coconut source)
                                if _coconut_match_temp_39 is not None:  #187 (line in Coconut source)
                                    if not _coconut_match_kwargs:  #187 (line in Coconut source)
                                        _coconut_match_check_2 = True  #187 (line in Coconut source)
                                elif not TYPE_CHECKING and _coconut_match_temp_39 is None:  #187 (line in Coconut source)
                                    _coconut_match_check_2 = None  #187 (line in Coconut source)
                                    _coconut_match_left_out_1 = (_coconut_match_temp_38, LOGIN_OAUTH, 'LOGIN_OAUTH', 0, ())  #187 (line in Coconut source)
                        elif not TYPE_CHECKING and _coconut_match_temp_37 is None:  #187 (line in Coconut source)
                            _coconut_match_check_2 = None  #187 (line in Coconut source)
                            _coconut_match_left_out_1 = (_coconut_match_temp_36, AUTH, 'AUTH', 3, ())  #187 (line in Coconut source)
                if _coconut_match_check_2:  #187 (line in Coconut source)
                    conn = _coconut_match_set_name_conn  #187 (line in Coconut source)
                    user = _coconut_match_set_name_user  #187 (line in Coconut source)
                    token = _coconut_match_set_name_token  #187 (line in Coconut source)

                    return _coconut_tail_call_of(_logged_in)(  #187 (line in Coconut source)
                        conn, [b"AUTH XOAUTH2", encodeLoginOAuth(user, token)])  #188 (line in Coconut source)

        if not _coconut_match_check_2:  #190 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("conn" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("command" in _coconut_match_kwargs)):  #190 (line in Coconut source)
                _coconut_match_temp_40 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("conn")  #190 (line in Coconut source)
                _coconut_match_temp_41 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("command")  #190 (line in Coconut source)
                _coconut_match_set_name_conn = _coconut_match_temp_40  #190 (line in Coconut source)
                _coconut_match_set_name_command = _coconut_match_temp_41  #190 (line in Coconut source)
                if not _coconut_match_kwargs:  #190 (line in Coconut source)
                    _coconut_match_check_2 = True  #190 (line in Coconut source)
            if _coconut_match_check_2:  #190 (line in Coconut source)
                conn = _coconut_match_set_name_conn  #190 (line in Coconut source)
                command = _coconut_match_set_name_command  #190 (line in Coconut source)

                return _coconut_tail_call_of((bind))(_asked(conn, _command_line(command))  #190 (line in Coconut source)
                    , (lambda reply: (seqM)(_expecting(334, _REFUSED, reply), _asked(  #191 (line in Coconut source)
                        conn, auth(command.kind, reply[1].decode(), command.user, command.password)))))  #192 (line in Coconut source)



        if not _coconut_match_check_2:  #182 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _authenticated', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_2 is None and _coconut_match_left_out_1)  #182 (line in Coconut source)




@do  #197 (line in Coconut source)
@_coconut_lazy_annotated  #198 (line in Coconut source)
async def _logged_in(conn: SMTPConnection, lines: _coconut.typing.Sequence[bytes]) -> IO[_Reply]:  #198 (line in Coconut source)
    """Every line but the last should be asked to go on."""  #199 (line in Coconut source)
    await mapM_(  #200 (line in Coconut source)
        lambda line: (bind)(_asked(conn, line), _coconut_partial(_expecting, 334, _REFUSED)), lines[:-1])  #201 (line in Coconut source)
    reply = await _asked(conn, lines[-1])  #203 (line in Coconut source)
    await _expecting(235, _REFUSED, reply)  #204 (line in Coconut source)
    return IO.__pure__(reply)  #205 (line in Coconut source)



@_coconut_tco  #208 (line in Coconut source)
def _hang_up(conn: SMTPConnection) -> IO[Unit]:  #208 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: (() if (__coconut_none_coalesce_0__ := conn.connection.close()) is None else __coconut_none_coalesce_0__))  #208 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_hang_up)  #208 (line in Coconut source)


@_coconut_tco  #211 (line in Coconut source)
def _try_command(  #211 (line in Coconut source)
    tries: int,  #212 (line in Coconut source)
    conn: SMTPConnection,  #213 (line in Coconut source)
    command: Command,  #214 (line in Coconut source)
    expected: ReplyCode  #215 (line in Coconut source)
    ) -> IO[bytes]:  #216 (line in Coconut source)
    """The text of the reply, if it's the one that's expected, after up to this many tries."""  #217 (line in Coconut source)
    return _coconut_tail_call_of((bind))(sendCommand(conn, command), (lambda reply: (  #218 (line in Coconut source)
        IO.__pure__(reply[1]) if reply[0] == expected  #219 (line in Coconut source)
        else _try_command(tries - 1, conn, command, expected) if tries > 1  #220 (line in Coconut source)
        else ioError(userError(  #221 (line in Coconut source)
            f"Unexpected reply to: {command}, Expected reply code: {expected}, "  #222 (line in Coconut source)
            + f"Got this instead: {_described(reply)}")))))  #223 (line in Coconut source)


# Connecting:

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_try_command)  #211 (line in Coconut source)


_getHostName: IO[str] = IO(_socket.gethostname)  #230 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #230 (line in Coconut source)


@_coconut_tco  #233 (line in Coconut source)
def _connected(host: str, port: int, tls: Maybe[_ssl.SSLContext]) -> _H.Connection:  #233 (line in Coconut source)
    sock = _H.connect_tcp(host, port, 60)  #234 (line in Coconut source)
    _coconut_case_match_to_0 = tls  #235 (line in Coconut source)
    _coconut_case_match_check_0 = False  # type: _coconut.bool  #236 (line in Coconut source)
    if TYPE_CHECKING:  #236 (line in Coconut source)
        _coconut_case_match_to_0_orig = _coconut_case_match_to_0  #236 (line in Coconut source)
        _coconut_match_set_name_context = _coconut.unmatched  #236 (line in Coconut source)
        context = _coconut.unmatched  #236 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_0, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just)):  #236 (line in Coconut source)
        _coconut_match_temp_42 = _coconut_match_fields(_coconut_case_match_to_0, Just, 'Just', 1)  # type: _coconut_matched_fields  #236 (line in Coconut source)
        if _coconut_match_temp_42 is not None:  #236 (line in Coconut source)
            _coconut_match_set_name_context = _coconut_match_temp_42[0]  #236 (line in Coconut source)
            _coconut_case_match_check_0 = True  #236 (line in Coconut source)
    if _coconut_case_match_check_0:  #236 (line in Coconut source)
        context = _coconut_match_set_name_context  #236 (line in Coconut source)
    if _coconut_case_match_check_0 is True:  #236 (line in Coconut source)
        return _coconut_tail_call_of(_secured)(sock, context, host)  #237 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #238 (line in Coconut source)
        if TYPE_CHECKING:  #238 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #238 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_0, Nothing if TYPE_CHECKING or _coconut_type(Nothing) is _coconut_type else _coconut_checkable(Nothing)):  #238 (line in Coconut source)
            _coconut_match_temp_43 = _coconut_match_fields(_coconut_case_match_to_0, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #238 (line in Coconut source)
            if _coconut_match_temp_43 is not None:  #238 (line in Coconut source)
                _coconut_case_match_check_0 = True  #238 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #238 (line in Coconut source)
            return _coconut_tail_call_of(_H.Connection)(sock)  #239 (line in Coconut source)


    if _coconut_case_match_check_0 is False:  #235 (line in Coconut source)
        if TYPE_CHECKING:  #235 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #235 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_0, _coconut.unhandled_data_type(Just, 1)[0] or Just) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.unhandled_data_type(Nothing, 0)[0] or Nothing):  #235 (line in Coconut source)
                _coconut.match_already_handled()  #235 (line in Coconut source)
            else:  #235 (line in Coconut source)
                _coconut.match_must_be_total(_coconut_case_match_to_0)  #235 (line in Coconut source)
                _coconut.match_unhandled(_coconut_case_match_to_0)  #235 (line in Coconut source)
            assert not _coconut.isinstance(tls, (_coconut.unhandled_data_type(Just, 1)[0] or Just, _coconut.unhandled_data_type(Nothing, 0)[0] or Nothing))  #235 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_connected)  #233 (line in Coconut source)


def _secured(sock: T.Any, context: _ssl.SSLContext, host: str) -> _H.Connection:  #242 (line in Coconut source)
    try:  #243 (line in Coconut source)
        sock.settimeout(60)  #244 (line in Coconut source)
        return _H.Connection(context.wrap_socket(sock, server_hostname=host))  #245 (line in Coconut source)
    except BaseException:  #246 (line in Coconut source)
        sock.close()  #247 (line in Coconut source)
        raise  #248 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_secured)  #242 (line in Coconut source)


@_coconut_tco  #251 (line in Coconut source)
def _greeted(connection: _H.Connection) -> IO[Unit]:  #251 (line in Coconut source)
    return _coconut_tail_call_of((bind))(IO(lambda: _read_reply(connection)), _coconut_partial(_expecting,  #252 (line in Coconut source)
        220, "cannot connect to the server"))  #253 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_greeted)  #251 (line in Coconut source)


def _extensions(reply: bytes) -> _coconut.typing.Sequence[bytes]:  #257 (line in Coconut source)
    """What a server can do is in the lines after the first."""  #258 (line in Coconut source)
    return reply.splitlines()[1:]  #259 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_extensions)  #257 (line in Coconut source)


@do  #262 (line in Coconut source)
@_coconut_lazy_annotated  #263 (line in Coconut source)
async def _introduced(  #263 (line in Coconut source)
    getMailHostName: IO[str],  #264 (line in Coconut source)
    connection: _H.Connection  #265 (line in Coconut source)
    ) -> IO[SMTPConnection]:  #266 (line in Coconut source)
    conn = SMTPConnection(connection)  #267 (line in Coconut source)
    await _greeted(connection)  #268 (line in Coconut source)
    name = (await getMailHostName).encode()  #269 (line in Coconut source)
    code, text = await sendCommand(conn, EHLO(name))  #270 (line in Coconut source)
    # (an old server only knows HELO)
    known = IO.__pure__(text) if code == 250 else _try_command(3, conn, HELO(name), 250)  #272 (line in Coconut source)
    return known.__fmap__(lambda reply: SMTPConnection(connection, _extensions(reply)))  #273 (line in Coconut source)



@_coconut_tco  #276 (line in Coconut source)
def connectSMTPWithHostNameAndTlsSettings(  #276 (line in Coconut source)
    hostname: str,  #277 (line in Coconut source)
    port: int,  #278 (line in Coconut source)
    getMailHostName: IO[str],  #279 (line in Coconut source)
    tlsSettings: Maybe[_ssl.SSLContext]  #280 (line in Coconut source)
    ) -> IO[SMTPConnection]:  #281 (line in Coconut source)
    """
    connectSMTPWithHostNameAndTlsSettings :: HostName -> PortNumber -> IO String -> Maybe TLSSettings -> IO SMTPConnection
    -- getMailHostName gives the name to say that this computer has
    """  #285 (line in Coconut source)
    return _coconut_tail_call_of(bracketOnError)(  #286 (line in Coconut source)
        IO(lambda: _connected(hostname, port, tlsSettings)),  #287 (line in Coconut source)
        lambda connection: _hang_up(SMTPConnection(connection)),  #288 (line in Coconut source)
        _coconut_partial(_introduced, getMailHostName))  #289 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(connectSMTPWithHostNameAndTlsSettings)  #276 (line in Coconut source)


@_coconut_tco  #293 (line in Coconut source)
def _start_tls(  #293 (line in Coconut source)
    connection: _H.Connection,  #294 (line in Coconut source)
    context: _ssl.SSLContext,  #295 (line in Coconut source)
    hostname: str  #296 (line in Coconut source)
    ) -> _H.Connection:  #297 (line in Coconut source)
    # (whatever comes before the handshake could be from anyone)
    if connection.is_stale():  #299 (line in Coconut source)
        raise userError("the mail server sent something unencrypted after STARTTLS")  #300 (line in Coconut source)
    return _coconut_tail_call_of(_secured)(connection.sock, context, hostname)  #301 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_start_tls)  #293 (line in Coconut source)


@do  #304 (line in Coconut source)
@_coconut_lazy_annotated  #305 (line in Coconut source)
async def _upgraded(  #305 (line in Coconut source)
    hostname: str,  #306 (line in Coconut source)
    getMailHostName: IO[str],  #307 (line in Coconut source)
    context: _ssl.SSLContext,  #308 (line in Coconut source)
    connection: _H.Connection  #309 (line in Coconut source)
    ) -> IO[SMTPConnection]:  #310 (line in Coconut source)
    plain = SMTPConnection(connection)  #311 (line in Coconut source)
    await _greeted(connection)  #312 (line in Coconut source)
    name = (await getMailHostName).encode()  #313 (line in Coconut source)
    await _try_command(3, plain, EHLO(name), 250)  #314 (line in Coconut source)
    await _try_command(1, plain, STARTTLS(), 220)  #315 (line in Coconut source)
    return bracketOnError(  #316 (line in Coconut source)
        IO(lambda: _start_tls(connection, context, hostname)),  #317 (line in Coconut source)
        lambda secure: _hang_up(SMTPConnection(secure)),  #318 (line in Coconut source)
        lambda secure: _try_command(1, SMTPConnection(secure), EHLO(name), 250).__fmap__(  #319 (line in Coconut source)
            lambda reply: SMTPConnection(secure, _extensions(reply))))  #320 (line in Coconut source)



@_coconut_tco  #325 (line in Coconut source)
def connectSMTPWithHostNameAndTlsSettingsSTARTTLS(  #325 (line in Coconut source)
    hostname: str,  #326 (line in Coconut source)
    port: int,  #327 (line in Coconut source)
    getMailHostName: IO[str],  #328 (line in Coconut source)
    tlsSettings: _ssl.SSLContext  #329 (line in Coconut source)
    ) -> IO[SMTPConnection]:  #330 (line in Coconut source)
    """
    connectSMTPWithHostNameAndTlsSettingsSTARTTLS :: HostName -> PortNumber -> IO String -> TLSSettings -> IO SMTPConnection
    """  #333 (line in Coconut source)
    return _coconut_tail_call_of(bracketOnError)(  #334 (line in Coconut source)
        IO(lambda: _connected(hostname, port, nothing)),  #335 (line in Coconut source)
        lambda connection: _hang_up(SMTPConnection(connection)),  #336 (line in Coconut source)
        _coconut_partial(_upgraded, hostname, getMailHostName, tlsSettings))  #337 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(connectSMTPWithHostNameAndTlsSettingsSTARTTLS)  #325 (line in Coconut source)


@_coconut_tco  #341 (line in Coconut source)
def connectSMTPWithHostName(  #341 (line in Coconut source)
    hostname: str,  #342 (line in Coconut source)
    port: int,  #343 (line in Coconut source)
    getMailHostName: IO[str]  #344 (line in Coconut source)
    ) -> IO[SMTPConnection]:  #345 (line in Coconut source)
    """
    connectSMTPWithHostName :: HostName -> PortNumber -> IO String -> IO SMTPConnection
    """  #348 (line in Coconut source)
    return _coconut_tail_call_of(connectSMTPWithHostNameAndTlsSettings)(hostname, port, getMailHostName, nothing)  #349 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(connectSMTPWithHostName)  #341 (line in Coconut source)


@_coconut_tco  #352 (line in Coconut source)
def connectSMTP_(hostname: str, port: int) -> IO[SMTPConnection]:  #352 (line in Coconut source)
    """
    connectSMTP' :: HostName -> PortNumber -> IO SMTPConnection
    """  #355 (line in Coconut source)
    return _coconut_tail_call_of(connectSMTPWithHostName)(hostname, port, _getHostName)  #356 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(connectSMTP_)  #352 (line in Coconut source)


@_coconut_tco  #359 (line in Coconut source)
def connectSMTP(hostname: str) -> IO[SMTPConnection]:  #359 (line in Coconut source)
    """
    connectSMTP :: HostName -> IO SMTPConnection
    -- without encryption, to port 25
    """  #363 (line in Coconut source)
    return _coconut_tail_call_of(connectSMTP_)(hostname, 25)  #364 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(connectSMTP)  #359 (line in Coconut source)


_default_tls: IO[_ssl.SSLContext] = IO(_ssl.create_default_context)  #367 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #367 (line in Coconut source)


@_coconut_tco  #370 (line in Coconut source)
def connectSMTPS_(hostname: str, port: int) -> IO[SMTPConnection]:  #370 (line in Coconut source)
    """
    connectSMTPS' :: HostName -> PortNumber -> IO SMTPConnection
    """  #373 (line in Coconut source)
    return _coconut_tail_call_of((bind))(_default_tls, (lambda context: (  #374 (line in Coconut source)
        connectSMTPWithHostNameAndTlsSettings(  #375 (line in Coconut source)
            hostname, port, _getHostName, Just(context)))))  #376 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(connectSMTPS_)  #370 (line in Coconut source)


@_coconut_tco  #381 (line in Coconut source)
def connectSMTPS(hostname: str) -> IO[SMTPConnection]:  #381 (line in Coconut source)
    """
    connectSMTPS :: HostName -> IO SMTPConnection
    -- with TLS from the start, to port 465, which is the best way if the
    --  server has it
    """  #386 (line in Coconut source)
    return _coconut_tail_call_of(connectSMTPS_)(hostname, 465)  #387 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(connectSMTPS)  #381 (line in Coconut source)


@_coconut_tco  #390 (line in Coconut source)
def connectSMTPSTARTTLS_(hostname: str, port: int) -> IO[SMTPConnection]:  #390 (line in Coconut source)
    """
    connectSMTPSTARTTLS' :: HostName -> PortNumber -> IO SMTPConnection
    """  #393 (line in Coconut source)
    return _coconut_tail_call_of((bind))(_default_tls, (lambda context: (  #394 (line in Coconut source)
        connectSMTPWithHostNameAndTlsSettingsSTARTTLS(  #395 (line in Coconut source)
            hostname, port, _getHostName, context))))  #396 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(connectSMTPSTARTTLS_)  #390 (line in Coconut source)


@_coconut_tco  #401 (line in Coconut source)
def connectSMTPSTARTTLS(hostname: str) -> IO[SMTPConnection]:  #401 (line in Coconut source)
    """
    connectSMTPSTARTTLS :: HostName -> IO SMTPConnection
    -- to port 587, going on with TLS once it's connected
    """  #405 (line in Coconut source)
    return _coconut_tail_call_of(connectSMTPSTARTTLS_)(hostname, 587)  #406 (line in Coconut source)


# Using a connection:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(connectSMTPSTARTTLS)  #401 (line in Coconut source)


@_coconut_tco  #412 (line in Coconut source)
def closeSMTP(conn: SMTPConnection) -> IO[Unit]:  #412 (line in Coconut source)
    """
    closeSMTP :: SMTPConnection -> IO ()
    -- says goodbye, and closes the connection. (It doesn't matter if the
    --  server didn't wait for that, as what was sent has arrived)
    """  #417 (line in Coconut source)
    return _coconut_tail_call_of(finally_(try_(sendCommand(conn, QUIT()), OSError), _hang_up(conn)).__fmap__)(  #418 (line in Coconut source)
        const(()))  #419 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(closeSMTP)  #412 (line in Coconut source)


@_coconut_tco  #423 (line in Coconut source)
def login(conn: SMTPConnection, user: UserName, password: Password) -> IO[_Reply]:  #423 (line in Coconut source)
    """
    login :: SMTPConnection -> UserName -> Password -> IO (ReplyCode, ByteString)
    """  #426 (line in Coconut source)
    return _coconut_tail_call_of(sendCommand)(conn, AUTH(LOGIN(), user, password))  #427 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(login)  #423 (line in Coconut source)


@_coconut_tco  #430 (line in Coconut source)
def _email(address: Address) -> bytes:  #430 (line in Coconut source)
    return _coconut_tail_call_of(address.addressEmail.encode)()  #430 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_email)  #430 (line in Coconut source)


@_coconut_tco  #433 (line in Coconut source)
def renderAndSendFrom(sender: bytes, conn: SMTPConnection, mail: Mail) -> IO[Unit]:  #433 (line in Coconut source)
    """
    renderAndSendFrom :: ByteString -> SMTPConnection -> Mail -> IO ()
    -- the sender is who to tell if it can't be delivered
    """  #437 (line in Coconut source)
    return _coconut_tail_call_of((bind))(renderMail_(mail._replace(mailBcc=())), (lambda content: mapM_(  #438 (line in Coconut source)
        lambda command: _try_command(1, conn, command, 250), [  #439 (line in Coconut source)
            MAIL(sender), *(  #441 (line in Coconut source)
                RCPT(_email(to))  #443 (line in Coconut source)
                for to in [*mail.mailTo, *mail.mailCc, *mail.mailBcc]),  #444 (line in Coconut source)
            DATA(content)])))  #446 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(renderAndSendFrom)  #433 (line in Coconut source)


@_coconut_tco  #451 (line in Coconut source)
def renderAndSend(conn: SMTPConnection, mail: Mail) -> IO[Unit]:  #451 (line in Coconut source)
    """
    renderAndSend :: SMTPConnection -> Mail -> IO ()
    """  #454 (line in Coconut source)
    return _coconut_tail_call_of(renderAndSendFrom)(_email(mail.mailFrom), conn, mail)  #455 (line in Coconut source)


# Sending one mail:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(renderAndSend)  #451 (line in Coconut source)


@_coconut_tco  #461 (line in Coconut source)
def _sending(  #461 (line in Coconut source)
    connect: IO[SMTPConnection],  #462 (line in Coconut source)
    use: _coconut.typing.Callable[[SMTPConnection], IO[T.Any]]  #463 (line in Coconut source)
    ) -> IO[Unit]:  #464 (line in Coconut source)
    return _coconut_tail_call_of(bracketOnError)(connect, _hang_up, lambda conn: (seqM)(use(conn), closeSMTP(conn)))  #465 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_sending)  #461 (line in Coconut source)


def _with_login(  #468 (line in Coconut source)
    kind: AuthType,  #469 (line in Coconut source)
    user: UserName,  #470 (line in Coconut source)
    password: Password,  #471 (line in Coconut source)
    mail: Mail) -> _coconut.typing.Callable[[SMTPConnection], IO[Unit]]:  #472 (line in Coconut source)
    return lambda conn: (seqM)(sendCommand(conn, AUTH(kind, user, password)), renderAndSend(  #474 (line in Coconut source)
        conn, mail))  #475 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_with_login)  #468 (line in Coconut source)


@_coconut_tco  #479 (line in Coconut source)
def sendMail(host: str, mail: Mail) -> IO[Unit]:  #479 (line in Coconut source)
    """
    sendMail :: HostName -> Mail -> IO ()
    """  #482 (line in Coconut source)
    return _coconut_tail_call_of(_sending)(connectSMTP(host), _coconut_complex_partial(renderAndSend, {1: mail}, 2, ()))  #483 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(sendMail)  #479 (line in Coconut source)


@_coconut_tco  #486 (line in Coconut source)
def sendMail_(host: str, port: int, mail: Mail) -> IO[Unit]:  #486 (line in Coconut source)
    """
    sendMail' :: HostName -> PortNumber -> Mail -> IO ()
    """  #489 (line in Coconut source)
    return _coconut_tail_call_of(_sending)(connectSMTP_(host, port), _coconut_complex_partial(renderAndSend, {1: mail}, 2, ()))  #490 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(sendMail_)  #486 (line in Coconut source)


@_coconut_tco  #493 (line in Coconut source)
def sendMailWithLogin(  #493 (line in Coconut source)
    host: str,  #494 (line in Coconut source)
    user: UserName,  #495 (line in Coconut source)
    password: Password,  #496 (line in Coconut source)
    mail: Mail  #497 (line in Coconut source)
    ) -> IO[Unit]:  #498 (line in Coconut source)
    """
    sendMailWithLogin :: HostName -> UserName -> Password -> Mail -> IO ()
    """  #501 (line in Coconut source)
    return _coconut_tail_call_of(_sending)(connectSMTP(host), _with_login(LOGIN(), user, password, mail))  #502 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(sendMailWithLogin)  #493 (line in Coconut source)


@_coconut_tco  #505 (line in Coconut source)
def sendMailWithLogin_(  #505 (line in Coconut source)
    host: str,  #506 (line in Coconut source)
    port: int,  #507 (line in Coconut source)
    user: UserName,  #508 (line in Coconut source)
    password: Password,  #509 (line in Coconut source)
    mail: Mail  #510 (line in Coconut source)
    ) -> IO[Unit]:  #511 (line in Coconut source)
    """
    sendMailWithLogin' :: HostName -> PortNumber -> UserName -> Password -> Mail -> IO ()
    """  #514 (line in Coconut source)
    return _coconut_tail_call_of(_sending)(connectSMTP_(host, port), _with_login(LOGIN(), user, password, mail))  #515 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(sendMailWithLogin_)  #505 (line in Coconut source)


@_coconut_tco  #518 (line in Coconut source)
def sendMailWithSender(sender: bytes, host: str, mail: Mail) -> IO[Unit]:  #518 (line in Coconut source)
    """
    sendMailWithSender :: ByteString -> HostName -> Mail -> IO ()
    """  #521 (line in Coconut source)
    return _coconut_tail_call_of(_sending)(connectSMTP(host), _coconut_complex_partial(renderAndSendFrom, {0: sender, 2: mail}, 3, ()))  #522 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(sendMailWithSender)  #518 (line in Coconut source)


@_coconut_tco  #525 (line in Coconut source)
def sendMailWithSender_(sender: bytes, host: str, port: int, mail: Mail) -> IO[Unit]:  #525 (line in Coconut source)
    """
    sendMailWithSender' :: ByteString -> HostName -> PortNumber -> Mail -> IO ()
    """  #528 (line in Coconut source)
    return _coconut_tail_call_of(_sending)(connectSMTP_(host, port), _coconut_complex_partial(renderAndSendFrom, {0: sender, 2: mail}, 3, ()))  #529 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(sendMailWithSender_)  #525 (line in Coconut source)


@_coconut_tco  #532 (line in Coconut source)
def sendMailTLS(host: str, mail: Mail) -> IO[Unit]:  #532 (line in Coconut source)
    """
    sendMailTLS :: HostName -> Mail -> IO ()
    """  #535 (line in Coconut source)
    return _coconut_tail_call_of(_sending)(connectSMTPS(host), _coconut_complex_partial(renderAndSend, {1: mail}, 2, ()))  #536 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(sendMailTLS)  #532 (line in Coconut source)


@_coconut_tco  #539 (line in Coconut source)
def sendMailTLS_(host: str, port: int, mail: Mail) -> IO[Unit]:  #539 (line in Coconut source)
    """
    sendMailTLS' :: HostName -> PortNumber -> Mail -> IO ()
    """  #542 (line in Coconut source)
    return _coconut_tail_call_of(_sending)(connectSMTPS_(host, port), _coconut_complex_partial(renderAndSend, {1: mail}, 2, ()))  #543 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(sendMailTLS_)  #539 (line in Coconut source)


@_coconut_tco  #546 (line in Coconut source)
def sendMailWithLoginTLS(  #546 (line in Coconut source)
    host: str,  #547 (line in Coconut source)
    user: UserName,  #548 (line in Coconut source)
    password: Password,  #549 (line in Coconut source)
    mail: Mail  #550 (line in Coconut source)
    ) -> IO[Unit]:  #551 (line in Coconut source)
    """
    sendMailWithLoginTLS :: HostName -> UserName -> Password -> Mail -> IO ()
    """  #554 (line in Coconut source)
    return _coconut_tail_call_of(_sending)(connectSMTPS(host), _with_login(LOGIN(), user, password, mail))  #555 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(sendMailWithLoginTLS)  #546 (line in Coconut source)


@_coconut_tco  #558 (line in Coconut source)
def sendMailWithLoginTLS_(  #558 (line in Coconut source)
    host: str,  #559 (line in Coconut source)
    port: int,  #560 (line in Coconut source)
    user: UserName,  #561 (line in Coconut source)
    password: Password,  #562 (line in Coconut source)
    mail: Mail  #563 (line in Coconut source)
    ) -> IO[Unit]:  #564 (line in Coconut source)
    """
    sendMailWithLoginTLS' :: HostName -> PortNumber -> UserName -> Password -> Mail -> IO ()
    """  #567 (line in Coconut source)
    return _coconut_tail_call_of(_sending)(connectSMTPS_(host, port), _with_login(LOGIN(), user, password, mail))  #568 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(sendMailWithLoginTLS_)  #558 (line in Coconut source)


@_coconut_tco  #571 (line in Coconut source)
def sendMailWithSenderTLS(sender: bytes, host: str, mail: Mail) -> IO[Unit]:  #571 (line in Coconut source)
    """
    sendMailWithSenderTLS :: ByteString -> HostName -> Mail -> IO ()
    """  #574 (line in Coconut source)
    return _coconut_tail_call_of(_sending)(connectSMTPS(host), _coconut_complex_partial(renderAndSendFrom, {0: sender, 2: mail}, 3, ()))  #575 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(sendMailWithSenderTLS)  #571 (line in Coconut source)


@_coconut_tco  #578 (line in Coconut source)
def sendMailWithSenderTLS_(sender: bytes, host: str, port: int, mail: Mail) -> IO[Unit]:  #578 (line in Coconut source)
    """
    sendMailWithSenderTLS' :: ByteString -> HostName -> PortNumber -> Mail -> IO ()
    """  #581 (line in Coconut source)
    return _coconut_tail_call_of(_sending)(connectSMTPS_(host, port), _coconut_complex_partial(renderAndSendFrom, {0: sender, 2: mail}, 3, ()))  #582 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(sendMailWithSenderTLS_)  #578 (line in Coconut source)


@_coconut_tco  #585 (line in Coconut source)
def sendMailSTARTTLS(host: str, mail: Mail) -> IO[Unit]:  #585 (line in Coconut source)
    """
    sendMailSTARTTLS :: HostName -> Mail -> IO ()
    """  #588 (line in Coconut source)
    return _coconut_tail_call_of(_sending)(connectSMTPSTARTTLS(host), _coconut_complex_partial(renderAndSend, {1: mail}, 2, ()))  #589 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(sendMailSTARTTLS)  #585 (line in Coconut source)


@_coconut_tco  #592 (line in Coconut source)
def sendMailSTARTTLS_(host: str, port: int, mail: Mail) -> IO[Unit]:  #592 (line in Coconut source)
    """
    sendMailSTARTTLS' :: HostName -> PortNumber -> Mail -> IO ()
    """  #595 (line in Coconut source)
    return _coconut_tail_call_of(_sending)(connectSMTPSTARTTLS_(host, port), _coconut_complex_partial(renderAndSend, {1: mail}, 2, ()))  #596 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(sendMailSTARTTLS_)  #592 (line in Coconut source)


@_coconut_tco  #599 (line in Coconut source)
def sendMailWithLoginSTARTTLS(  #599 (line in Coconut source)
    host: str,  #600 (line in Coconut source)
    user: UserName,  #601 (line in Coconut source)
    password: Password,  #602 (line in Coconut source)
    mail: Mail  #603 (line in Coconut source)
    ) -> IO[Unit]:  #604 (line in Coconut source)
    """
    sendMailWithLoginSTARTTLS :: HostName -> UserName -> Password -> Mail -> IO ()
    """  #607 (line in Coconut source)
    return _coconut_tail_call_of(_sending)(connectSMTPSTARTTLS(host), _with_login(LOGIN(), user, password, mail))  #608 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(sendMailWithLoginSTARTTLS)  #599 (line in Coconut source)


@_coconut_tco  #611 (line in Coconut source)
def sendMailWithLoginSTARTTLS_(  #611 (line in Coconut source)
    host: str,  #612 (line in Coconut source)
    port: int,  #613 (line in Coconut source)
    user: UserName,  #614 (line in Coconut source)
    password: Password,  #615 (line in Coconut source)
    mail: Mail  #616 (line in Coconut source)
    ) -> IO[Unit]:  #617 (line in Coconut source)
    """
    sendMailWithLoginSTARTTLS' :: HostName -> PortNumber -> UserName -> Password -> Mail -> IO ()
    """  #620 (line in Coconut source)
    return _coconut_tail_call_of(_sending)(  #621 (line in Coconut source)
        connectSMTPSTARTTLS_(host, port), _with_login(LOGIN(), user, password, mail))  #622 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(sendMailWithLoginSTARTTLS_)  #611 (line in Coconut source)


@_coconut_tco  #626 (line in Coconut source)
def sendMailWithLoginOAuthSTARTTLS(  #626 (line in Coconut source)
    host: str,  #627 (line in Coconut source)
    user: UserName,  #628 (line in Coconut source)
    token: Token,  #629 (line in Coconut source)
    mail: Mail  #630 (line in Coconut source)
    ) -> IO[Unit]:  #631 (line in Coconut source)
    """
    sendMailWithLoginOAuthSTARTTLS :: HostName -> UserName -> Token -> Mail -> IO ()
    """  #634 (line in Coconut source)
    return _coconut_tail_call_of(_sending)(connectSMTPSTARTTLS(host), _with_login(LOGIN_OAUTH(), user, token, mail))  #635 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(sendMailWithLoginOAuthSTARTTLS)  #626 (line in Coconut source)


@_coconut_tco  #638 (line in Coconut source)
def sendMailWithLoginOAuthSTARTTLS_(  #638 (line in Coconut source)
    host: str,  #639 (line in Coconut source)
    port: int,  #640 (line in Coconut source)
    user: UserName,  #641 (line in Coconut source)
    token: Token,  #642 (line in Coconut source)
    mail: Mail  #643 (line in Coconut source)
    ) -> IO[Unit]:  #644 (line in Coconut source)
    """
    sendMailWithLoginOAuthSTARTTLS' :: HostName -> PortNumber -> UserName -> Token -> Mail -> IO ()
    """  #647 (line in Coconut source)
    return _coconut_tail_call_of(_sending)(  #648 (line in Coconut source)
        connectSMTPSTARTTLS_(host, port), _with_login(LOGIN_OAUTH(), user, token, mail))  #649 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(sendMailWithLoginOAuthSTARTTLS_)  #638 (line in Coconut source)


@_coconut_tco  #653 (line in Coconut source)
def sendMailWithSenderSTARTTLS(sender: bytes, host: str, mail: Mail) -> IO[Unit]:  #653 (line in Coconut source)
    """
    sendMailWithSenderSTARTTLS :: ByteString -> HostName -> Mail -> IO ()
    """  #656 (line in Coconut source)
    return _coconut_tail_call_of(_sending)(connectSMTPSTARTTLS(host), _coconut_complex_partial(renderAndSendFrom, {0: sender, 2: mail}, 3, ()))  #657 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(sendMailWithSenderSTARTTLS)  #653 (line in Coconut source)


@_coconut_tco  #660 (line in Coconut source)
def sendMailWithSenderSTARTTLS_(  #660 (line in Coconut source)
    sender: bytes,  #661 (line in Coconut source)
    host: str,  #662 (line in Coconut source)
    port: int,  #663 (line in Coconut source)
    mail: Mail  #664 (line in Coconut source)
    ) -> IO[Unit]:  #665 (line in Coconut source)
    """
    sendMailWithSenderSTARTTLS' :: ByteString -> HostName -> PortNumber -> Mail -> IO ()
    """  #668 (line in Coconut source)
    return _coconut_tail_call_of(_sending)(connectSMTPSTARTTLS_(host, port), _coconut_complex_partial(renderAndSendFrom, {0: sender, 2: mail}, 3, ()))  #669 (line in Coconut source)


# Making mails:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(sendMailWithSenderSTARTTLS_)  #660 (line in Coconut source)


@_coconut_tco  #675 (line in Coconut source)
def simpleMail(  #675 (line in Coconut source)
    sender: Address,  #676 (line in Coconut source)
    to: _coconut.typing.Sequence[Address],  #677 (line in Coconut source)
    cc: _coconut.typing.Sequence[Address],  #678 (line in Coconut source)
    bcc: _coconut.typing.Sequence[Address],  #679 (line in Coconut source)
    subject: str,  #680 (line in Coconut source)
    parts: _coconut.typing.Sequence[Part]  #681 (line in Coconut source)
    ) -> Mail:  #682 (line in Coconut source)
    """
    simpleMail :: Address -> [Address] -> [Address] -> [Address] -> Text -> [Part] -> Mail
    -- the parts are versions of the same thing, with the best one last
    """  #686 (line in Coconut source)
    return _coconut_tail_call_of(Mail)(sender, to, cc, bcc, ((b"Subject", subject),), (parts,))  #687 (line in Coconut source)


#: plainTextPart :: Text -> Part
#: -- plainPart, by the name it had first
if not TYPE_CHECKING: _coconut_lazy_annotate_def(simpleMail)  #675 (line in Coconut source)


plainTextPart = plainPart  #692 (line in Coconut source)


__all__ = [  #695 (line in Coconut source)
    "sendMail",  #696 (line in Coconut source)
    "sendMail_",  #697 (line in Coconut source)
    "sendMailWithLogin",  #698 (line in Coconut source)
    "sendMailWithLogin_",  #699 (line in Coconut source)
    "sendMailWithSender",  #700 (line in Coconut source)
    "sendMailWithSender_",  #701 (line in Coconut source)
    "sendMailTLS",  #702 (line in Coconut source)
    "sendMailTLS_",  #703 (line in Coconut source)
    "sendMailWithLoginTLS",  #704 (line in Coconut source)
    "sendMailWithLoginTLS_",  #705 (line in Coconut source)
    "sendMailWithSenderTLS",  #706 (line in Coconut source)
    "sendMailWithSenderTLS_",  #707 (line in Coconut source)
    "sendMailSTARTTLS",  #708 (line in Coconut source)
    "sendMailSTARTTLS_",  #709 (line in Coconut source)
    "sendMailWithLoginSTARTTLS",  #710 (line in Coconut source)
    "sendMailWithLoginSTARTTLS_",  #711 (line in Coconut source)
    "sendMailWithLoginOAuthSTARTTLS",  #712 (line in Coconut source)
    "sendMailWithLoginOAuthSTARTTLS_",  #713 (line in Coconut source)
    "sendMailWithSenderSTARTTLS",  #714 (line in Coconut source)
    "sendMailWithSenderSTARTTLS_",  #715 (line in Coconut source)
    "simpleMail",  #716 (line in Coconut source)
    "plainTextPart",  #717 (line in Coconut source)
    "plainPart",  #718 (line in Coconut source)
    "htmlPart",  #719 (line in Coconut source)
    "filePart",  #720 (line in Coconut source)
    "fromString",  #721 (line in Coconut source)
    "SMTPConnection",  #722 (line in Coconut source)
    "sendmail",  #723 (line in Coconut source)
    "sendmailCustom",  #724 (line in Coconut source)
    "renderSendMail",  #725 (line in Coconut source)
    "renderSendMailCustom",  #726 (line in Coconut source)
    "connectSMTP",  #727 (line in Coconut source)
    "connectSMTPS",  #728 (line in Coconut source)
    "connectSMTPSTARTTLS",  #729 (line in Coconut source)
    "connectSMTP_",  #730 (line in Coconut source)
    "connectSMTPS_",  #731 (line in Coconut source)
    "connectSMTPSTARTTLS_",  #732 (line in Coconut source)
    "connectSMTPWithHostName",  #733 (line in Coconut source)
    "connectSMTPWithHostNameAndTlsSettings",  #734 (line in Coconut source)
    "connectSMTPWithHostNameAndTlsSettingsSTARTTLS",  #735 (line in Coconut source)
    "sendCommand",  #736 (line in Coconut source)
    "login",  #737 (line in Coconut source)
    "closeSMTP",  #738 (line in Coconut source)
    "renderAndSend",  #739 (line in Coconut source)
    "renderAndSendFrom",  #740 (line in Coconut source)
    "Command",  #741 (line in Coconut source)
    "HELO",  #742 (line in Coconut source)
    "EHLO",  #743 (line in Coconut source)
    "MAIL",  #744 (line in Coconut source)
    "RCPT",  #745 (line in Coconut source)
    "DATA",  #746 (line in Coconut source)
    "EXPN",  #747 (line in Coconut source)
    "VRFY",  #748 (line in Coconut source)
    "HELP",  #749 (line in Coconut source)
    "AUTH",  #750 (line in Coconut source)
    "NOOP",  #751 (line in Coconut source)
    "RSET",  #752 (line in Coconut source)
    "QUIT",  #753 (line in Coconut source)
    "STARTTLS",  #754 (line in Coconut source)
    "ReplyCode",  #755 (line in Coconut source)
    "Response",  #756 (line in Coconut source)
    "Ok",  #757 (line in Coconut source)
    "SystemStatus",  #758 (line in Coconut source)
    "HelpMessage",  #759 (line in Coconut source)
    "ServiceReady",  #760 (line in Coconut source)
    "ServiceClosing",  #761 (line in Coconut source)
    "UserNotLocal",  #762 (line in Coconut source)
    "CannotVerify",  #763 (line in Coconut source)
    "StartMailInput",  #764 (line in Coconut source)
    "ServiceNotAvailable",  #765 (line in Coconut source)
    "MailboxUnavailable",  #766 (line in Coconut source)
    "ErrorInProcessing",  #767 (line in Coconut source)
    "InsufficientSystemStorage",  #768 (line in Coconut source)
    "SyntaxError",  #769 (line in Coconut source)
    "ParameterError",  #770 (line in Coconut source)
    "CommandNotImplemented",  #771 (line in Coconut source)
    "BadSequence",  #772 (line in Coconut source)
    "ParameterNotImplemented",  #773 (line in Coconut source)
    "MailboxUnavailableError",  #774 (line in Coconut source)
    "UserNotLocalError",  #775 (line in Coconut source)
    "ExceededStorage",  #776 (line in Coconut source)
    "MailboxNotAllowed",  #777 (line in Coconut source)
    "TransactionFailed",  #778 (line in Coconut source)
    "UserName",  #779 (line in Coconut source)
    "Password",  #780 (line in Coconut source)
    "AuthType",  #781 (line in Coconut source)
    "PLAIN",  #782 (line in Coconut source)
    "LOGIN",  #783 (line in Coconut source)
    "LOGIN_OAUTH",  #784 (line in Coconut source)
    "CRAM_MD5",  #785 (line in Coconut source)
    "Address"]  #786 (line in Coconut source)
