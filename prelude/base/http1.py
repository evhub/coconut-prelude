#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x65bfe9d9

# Compiled with Coconut version 3.4.0-post_dev22
# This file was compiled from ../../prelude-source/base/http1.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
The parts of HTTP/1.1 that Network.HTTP.Client and Network.Wai.Handler.Warp
have in common: sockets whose waits can be interrupted by throwTo, reading
headers, and the ways of saying where a body ends. All of this is plain
Python functions, for the IO actions of those modules to call.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
import os as _coconut_os
_coconut_header_info = ('3.4.0-post_dev22', '39', True)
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
        _coconut_module_name = _coconut_os.path.splitext(_coconut_os.path.basename(_coconut_file_dir))[0]
        if _coconut_module_name and _coconut_module_name[0].isalpha() and all(c.isalpha() or c.isdigit() for c in _coconut_module_name) and _coconut_os.path.exists(_coconut_os.path.join(_coconut_file_dir, "__init__.py")):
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
from __coconut__ import *  # pyright: ignore[reportAssignmentType]
from __coconut__ import _coconut_tail_call_of, _coconut_tco, _coconut_async_yield_from, _coconut_async_gen_return, _coconut_returning_async_gen, _namedtuple_of, _coconut, _coconut_Expected, _coconut_MatchError, _coconut_SupportsAdd, _coconut_SupportsMinus, _coconut_SupportsMul, _coconut_SupportsPow, _coconut_SupportsTruediv, _coconut_SupportsFloordiv, _coconut_SupportsMod, _coconut_SupportsAnd, _coconut_SupportsXor, _coconut_SupportsOr, _coconut_SupportsLshift, _coconut_SupportsRshift, _coconut_SupportsMatmul, _coconut_SupportsInv, _coconut_iter_getitem, _coconut_base_compose, _coconut_forward_compose, _coconut_back_compose, _coconut_forward_star_compose, _coconut_back_star_compose, _coconut_forward_dubstar_compose, _coconut_back_dubstar_compose, _coconut_pipe, _coconut_star_pipe, _coconut_dubstar_pipe, _coconut_back_pipe, _coconut_back_star_pipe, _coconut_back_dubstar_pipe, _coconut_none_pipe, _coconut_none_star_pipe, _coconut_none_dubstar_pipe, _coconut_bool_and, _coconut_bool_or, _coconut_none_coalesce, _coconut_minus, _coconut_map, _coconut_partial, _coconut_lambda_partial, _coconut_builtin_partial, _coconut_left_section, _coconut_complex_partial, _coconut_get_function_match_error, _coconut_pattern_calls, _coconut_base_pattern_func, _coconut_addpattern, _coconut_sentinel, _coconut_assert, _coconut_raise, _coconut_mark_as_match, _coconut_mark_new_as_match, _coconut_match_params, _coconut_new_match_params, _coconut_gen_return, _coconut_returning_gen, _coconut_reiterable, _coconut_self_match_types, _coconut_self_match, _coconut_caught, _coconut_except_if, _coconut_is_data_type, _coconut_match_fields, _coconut_match_data_fields, _coconut_tuple_getitem, _coconut_tuple_len, _coconut_all_fields, _coconut_dict_merge, _coconut_exec, _coconut_comma_op, _coconut_chain_op, _coconut_data_reduce, _coconut_arr_concat_op, _coconut_mk_anon_namedtuple, _coconut_mk_dict, _coconut_matmul, _coconut_py_str, _coconut_flatten, _coconut_multiset, _coconut_frozendict, _coconut_back_none_pipe, _coconut_back_none_star_pipe, _coconut_back_none_dubstar_pipe, _coconut_forward_none_compose, _coconut_back_none_compose, _coconut_forward_none_star_compose, _coconut_back_none_star_compose, _coconut_forward_none_dubstar_compose, _coconut_back_none_dubstar_compose, _coconut_call_or_coefficient, _coconut_in, _coconut_not_in, _coconut_attritemgetter, _coconut_if_op, _coconut_CoconutWarning, _coconut_lazy_module, _coconut_lazy_get, _coconut_type, _coconut_assert_msg, _coconut_eager_thunk, _coconut_update, _coconut_updater, _coconut_update_target, _coconut_match_signature, _coconut_implicit_lambda, _coconut_lazy_annotate_def, _coconut_lazy_annotate_namespace, _coconut_type_alias
if _coconut_pop_path:
    _coconut_sys.path.pop(0)
    _coconut_loaded_header = _coconut_sys.modules.get('__coconut__')
    if _coconut_loaded_header is not None:
        _coconut_headers = _coconut_sys.__dict__.setdefault("_coconut_headers", {})
        _coconut_headers.setdefault(getattr(_coconut_loaded_header, "_coconut_header_info", None), _coconut_loaded_header)
        _coconut_headers.setdefault(_coconut_os.path.dirname(getattr(_coconut_loaded_header, "__file__", None) or ""), _coconut_loaded_header)
if _coconut_other_header is not None:
    _coconut_sys.modules['__coconut__'] = _coconut_other_header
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

if TYPE_CHECKING:
    _coconut_recursive_func_0 = None  # type: _coconut.typing.Any


import io as _io  #8 (line in Coconut source)
import re  #9 (line in Coconut source)
import select as _select  #10 (line in Coconut source)
import socket as _socket  #11 (line in Coconut source)
import ssl as _ssl  #12 (line in Coconut source)
import time as _time  #13 (line in Coconut source)
if TYPE_CHECKING:  #14 (line in Coconut source)
    import typing as T  #14 (line in Coconut source)
else:  #14 (line in Coconut source)
    try:  #14 (line in Coconut source)
        T = _coconut.typing  #14 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #14 (line in Coconut source)
        raise _coconut.ImportError(_coconut.str(_coconut_imp_err))  #14 (line in Coconut source)

from prelude.base.masking import _interruptible_point  #16 (line in Coconut source)
from prelude.Data.CaseInsensitive import CI  #17 (line in Coconut source)
from prelude.Data.CaseInsensitive import mk  #17 (line in Coconut source)


_CHUNK = 65536  #20 (line in Coconut source)

#: the longest line, and the most headers, to read
_MAX_LINE = 65536  #23 (line in Coconut source)
_MAX_HEADERS = 256  #24 (line in Coconut source)


class HttpError(Exception):  #27 (line in Coconut source)
    """What the other side sent isn't HTTP; the client and the server turn these into their own exceptions."""  #28 (line in Coconut source)


class ClosedEarly(HttpError):  #31 (line in Coconut source)
    """The connection was closed before anything was sent."""  #32 (line in Coconut source)


class IncompleteHead(HttpError):  #35 (line in Coconut source)
    """The connection was closed in the middle of the headers."""  #36 (line in Coconut source)


class LineTooLong(HttpError):  #39 (line in Coconut source)
    """A line of the headers is longer than _MAX_LINE."""  #40 (line in Coconut source)


class TooManyHeaders(HttpError):  #43 (line in Coconut source)
    """There are more than _MAX_HEADERS of them."""  #44 (line in Coconut source)


class BadHeader(HttpError):  #47 (line in Coconut source)
    """A line of the headers (the exception's argument) isn't one."""  #48 (line in Coconut source)


class BadChunk(HttpError):  #51 (line in Coconut source)
    """A chunked body isn't in chunks."""  #52 (line in Coconut source)


class BodyTooShort(HttpError):  #55 (line in Coconut source)
    """The body ended early: the arguments are how long it should be, and how long it was."""  #56 (line in Coconut source)


# Sockets:


def _is_ready(sock: T.Any, writing: bool, seconds: float) -> bool:  #62 (line in Coconut source)
    if (hasattr)(_select, "poll"):  #63 (line in Coconut source)
# (which, unlike select, works for any number of files)
        poll = _select.poll()  #65 (line in Coconut source)
        poll.register(sock, _select.POLLOUT if writing else _select.POLLIN)  #66 (line in Coconut source)
        return bool(poll.poll(seconds * 1000))  #67 (line in Coconut source)
    return any(_select.select([] if writing else [sock,], [sock,] if writing else [], [], seconds))  #68 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_is_ready)  #62 (line in Coconut source)


def wait_for(sock: T.Any, writing: bool, deadline: _coconut.typing.Optional[float]) -> None:  #71 (line in Coconut source)
    """Wait until sock can be read from or written to; interruptible, as every blocking operation should be."""  #72 (line in Coconut source)
    while not _is_ready(sock, writing, 0.05):  #73 (line in Coconut source)
        _interruptible_point()  #74 (line in Coconut source)
        if deadline is not None and _time.monotonic() > deadline:  #75 (line in Coconut source)
            raise TimeoutError("timed out")  #76 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(wait_for)  #71 (line in Coconut source)


class _Incoming(_io.RawIOBase):  #79 (line in Coconut source)
    """What a connection's peer sends, for a BufferedReader to read."""  #80 (line in Coconut source)

    def __init__(self, connection: Connection) -> None:  #82 (line in Coconut source)
        self._connection = connection  # NOQA (what it reads from)  #83 (line in Coconut source)
        self._received = 0  # NOQA (how much it's read)  #84 (line in Coconut source)


    def readable(self) -> bool:  #86 (line in Coconut source)
        return True  #86 (line in Coconut source)


    def tell(self) -> int:  #88 (line in Coconut source)
        return self._received  #88 (line in Coconut source)


    def readinto(self, buffer: T.Any) -> int:  #90 (line in Coconut source)
        size = self._connection.receive_into(buffer)  #91 (line in Coconut source)
        self._received += size  # NOQA (how much it's read)  #92 (line in Coconut source)
        return size  #93 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #93 (line in Coconut source)

_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #113 (line in Coconut source)
class Connection():  #96 (line in Coconut source)
    """
    A socket, used without blocking, so that the thread that uses it can
    always be interrupted. The deadline (in terms of time.monotonic), if
    there's one, is for whatever's being waited for.
    """  #101 (line in Coconut source)
    __slots__ = ("sock", "reader", "deadline")  #102 (line in Coconut source)

    def __init__(self, sock: T.Any) -> None:  #104 (line in Coconut source)
        sock.setblocking(False)  #105 (line in Coconut source)
        self.sock = sock  # NOQA (a connection's state)  #106 (line in Coconut source)
        self.reader = _io.BufferedReader(_Incoming(self), _CHUNK)  # NOQA (a connection's state)  #107 (line in Coconut source)
        self.deadline: _coconut.typing.Optional[float] = None  # NOQA (a connection's state)  #108 (line in Coconut source)


    def set_timeout(self, seconds: _coconut.typing.Optional[float]) -> None:  #110 (line in Coconut source)
        self.deadline = None if seconds is None else _time.monotonic() + seconds  # NOQA (a connection's state)  #111 (line in Coconut source)


    def _once_ready(self, writing: bool, operation: _coconut.typing.Callable[[], _coconut_typevar_A_0]) -> _coconut_typevar_A_0:  #113 (line in Coconut source)
        """What the operation gives, waiting for the socket and trying again until it doesn't have to."""  #114 (line in Coconut source)
        while True:  #115 (line in Coconut source)
            try:  #116 (line in Coconut source)
                return operation()  #117 (line in Coconut source)
            except BlockingIOError:  #118 (line in Coconut source)
                wait_for(self.sock, writing, self.deadline)  #119 (line in Coconut source)
# (with TLS, which way it has to wait can be the opposite of what it's doing)
            except _ssl.SSLWantReadError:  #121 (line in Coconut source)
                wait_for(self.sock, False, self.deadline)  #122 (line in Coconut source)
            except _ssl.SSLWantWriteError:  #123 (line in Coconut source)
                wait_for(self.sock, True, self.deadline)  #124 (line in Coconut source)


    @_coconut_tco  #126 (line in Coconut source)
    def receive_into(self, buffer: T.Any) -> int:  #126 (line in Coconut source)
        return _coconut_tail_call_of(self._once_ready)(False, lambda: self.sock.recv_into(buffer))  #126 (line in Coconut source)


    @_coconut_tco  #128 (line in Coconut source)
    def _send_some(self, data: memoryview) -> int:  #128 (line in Coconut source)
        return _coconut_tail_call_of(self._once_ready)(True, lambda: self.sock.send(data[:_CHUNK]))  #128 (line in Coconut source)


    @_coconut_tco  #130 (line in Coconut source)
    def handshake(self) -> None:  #130 (line in Coconut source)
        return _coconut_tail_call_of(self._once_ready)(False, self.sock.do_handshake)  #130 (line in Coconut source)


    @_coconut_tco  #132 (line in Coconut source)
    def _send_from(self, data: memoryview) -> None:  #132 (line in Coconut source)
        while True:  #132 (line in Coconut source)
            if data:  #132 (line in Coconut source)
                _coconut_tre_method_0 = self._send_from  #132 (line in Coconut source)
                try:  #132 (line in Coconut source)
                    _coconut_tre_check_0 = _coconut_tre_method_0.__func__ is _coconut_recursive_func_0 and _coconut_tre_method_0.__self__ is self  # type: ignore[attr-defined, union-attr, unused-ignore]  #132 (line in Coconut source)
                except (_coconut.NameError, _coconut.AttributeError):  #132 (line in Coconut source)
                    _coconut_tre_check_0 = False  #132 (line in Coconut source)
                if _coconut_tre_check_0:  #132 (line in Coconut source)
                    (data,) = (data[self._send_some(data):],)  #132 (line in Coconut source)
                    continue  #132 (line in Coconut source)
                else:  #132 (line in Coconut source)
                    return _coconut_tail_call_of(_coconut_tre_method_0)(data[self._send_some(data):])  #132 (line in Coconut source)
            return None  #132 (line in Coconut source)
            return None  #132 (line in Coconut source)

    global _coconut_recursive_func_0  #132 (line in Coconut source)
    _coconut_recursive_func_0 = _send_from  #132 (line in Coconut source)


    @_coconut_tco  #134 (line in Coconut source)
    def send(self, data: bytes) -> None:  #134 (line in Coconut source)
        return _coconut_tail_call_of(self._send_from)(memoryview(data))  #134 (line in Coconut source)


    @_coconut_tco  #136 (line in Coconut source)
    def is_stale(self) -> bool:  #136 (line in Coconut source)
        """Whether an idle connection was closed by the other side, which is something to read, as is anything unexpected."""  #137 (line in Coconut source)
        if TYPE_CHECKING:  #138 (line in Coconut source)
            return self.reader.raw.tell() > self.reader.tell() or _is_ready(self.sock, False, 0)  #138 (line in Coconut source)
        else:  #138 (line in Coconut source)
            _coconut_tail_operand_0 = self.reader.raw.tell() > self.reader.tell()  #138 (line in Coconut source)
            if _coconut_tail_operand_0:  #138 (line in Coconut source)
                return _coconut_tail_operand_0  #138 (line in Coconut source)
            return _coconut_tail_call_of(_is_ready)(self.sock, False, 0)  #138 (line in Coconut source)



    def close(self) -> None:  #140 (line in Coconut source)
        try:  #141 (line in Coconut source)
# (which tells the other side at once, even if something else still has the socket)
            self.sock.shutdown(_socket.SHUT_RDWR)  #143 (line in Coconut source)
        except (OSError, ValueError):  #144 (line in Coconut source)
            pass  #145 (line in Coconut source)
        self.sock.close()  #146 (line in Coconut source)


    def finish(self) -> None:  #148 (line in Coconut source)
        """
        Close it once the other side has read everything that's been sent,
        or in a second. (Closing a socket that has something left to read
        makes the other side lose what it hasn't read yet.)
        """  #153 (line in Coconut source)
        try:  #154 (line in Coconut source)
            self.sock.shutdown(_socket.SHUT_WR)  #155 (line in Coconut source)
            self.set_timeout(1)  #156 (line in Coconut source)
            (  #157 (line in Coconut source)
                (consume)(  #160 (line in Coconut source)
                _coconut_iter_getitem((until_closed(self)), (_coconut.slice(None, 64)))))  #158 (line in Coconut source)
        except (OSError, ValueError):  #162 (line in Coconut source)
            pass  #163 (line in Coconut source)
        self.close()  #164 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #164 (line in Coconut source)

def connect_tcp(host: str, port: int, seconds: _coconut.typing.Optional[float]) -> T.Any:  #167 (line in Coconut source)
    """A socket that's connected, without waiting for more to send before sending small pieces."""  #168 (line in Coconut source)
    sock = _socket.create_connection((host, port), seconds)  #169 (line in Coconut source)
    sock.setsockopt(_socket.IPPROTO_TCP, _socket.TCP_NODELAY, 1)  #170 (line in Coconut source)
    return sock  #171 (line in Coconut source)


# Headers:

if not TYPE_CHECKING: _coconut_lazy_annotate_def(connect_tcp)  #167 (line in Coconut source)


if TYPE_CHECKING:  #176 (line in Coconut source)
    Headers: _coconut.typing.TypeAlias = '_coconut.typing.Sequence[(_coconut.typing.Tuple[CI[bytes], bytes])]'  #176 (line in Coconut source)
else:  #176 (line in Coconut source)
    Headers = _coconut_type_alias('Headers', '_coconut.typing.Sequence[(_coconut.typing.Tuple[CI[bytes], bytes])]', _coconut.globals())  #176 (line in Coconut source)


_NAME = re.compile(br"[!#$%&'*+\-.^_`|~0-9A-Za-z]+")  #178 (line in Coconut source)
_BAD_IN_VALUE = re.compile(br"[\r\n\0]")  #179 (line in Coconut source)


def read_line(connection: Connection) -> bytes:  #182 (line in Coconut source)
    """The next line, without its end; b"" is an empty line, and it's an error if there are no more."""  #183 (line in Coconut source)
    line = connection.reader.readline(_MAX_LINE + 1)  #184 (line in Coconut source)
    if not line:  #185 (line in Coconut source)
        raise ClosedEarly()  #186 (line in Coconut source)
    if not line.endswith(b"\n"):  #187 (line in Coconut source)
        raise LineTooLong() if len(line) > _MAX_LINE else IncompleteHead()  #188 (line in Coconut source)
    return line[:-2] if line.endswith(b"\r\n") else line[:-1]  #189 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(read_line)  #182 (line in Coconut source)


def _parse_header(line: bytes) -> (_coconut.typing.Tuple[CI[bytes], bytes]):  #192 (line in Coconut source)
    name, colon, value = line.partition(b":")  #193 (line in Coconut source)
# (a space before the colon, or before the name, isn't allowed, and some servers would read it differently)
    if not colon or not _NAME.fullmatch(name) or _BAD_IN_VALUE.search(value):  #195 (line in Coconut source)
        raise BadHeader(line)  #196 (line in Coconut source)
    return (mk(name), value.strip(b" \t"))  #197 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_parse_header)  #192 (line in Coconut source)


def read_headers(connection: Connection) -> Headers:  #200 (line in Coconut source)
    """The headers, up to the empty line after them."""  #201 (line in Coconut source)
    try:  #202 (line in Coconut source)
        lines = (  #203 (line in Coconut source)
            (list)(  #206 (line in Coconut source)
            _coconut_iter_getitem((iter(lambda: read_line(connection), b"")), (_coconut.slice(None,  #204 (line in Coconut source)
            _MAX_HEADERS + 1)))))  #205 (line in Coconut source)
    except ClosedEarly:  #208 (line in Coconut source)
        raise IncompleteHead() from None  #209 (line in Coconut source)
    if len(lines) > _MAX_HEADERS:  #210 (line in Coconut source)
        raise TooManyHeaders()  #211 (line in Coconut source)
    return [_parse_header(line) for line in lines]  #212 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(read_headers)  #200 (line in Coconut source)


def render_headers(headers: Headers) -> bytes:  #215 (line in Coconut source)
    """The headers as they're sent, with the empty line after them."""  #216 (line in Coconut source)
    return b"".join((_render_header(name.original, value) for name, value in headers)) + b"\r\n"  #217 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(render_headers)  #215 (line in Coconut source)


def _render_header(name: bytes, value: bytes) -> bytes:  #220 (line in Coconut source)
    if not _NAME.fullmatch(name) or _BAD_IN_VALUE.search(value):  #221 (line in Coconut source)
# (such as a line break, which would let whoever wrote the value add headers of their own)
        raise BadHeader(name + b": " + value)  #223 (line in Coconut source)
    return name + b": " + value + b"\r\n"  #224 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_render_header)  #220 (line in Coconut source)


def header_values(name: bytes, headers: Headers) -> _coconut.typing.Sequence[bytes]:  #227 (line in Coconut source)
    """Each value of a header."""  #228 (line in Coconut source)
    _coconut_where_wanted_0 = mk(name)  #230 (line in Coconut source)


    return [value for other, value in headers if other == _coconut_where_wanted_0]  #229 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(header_values)  #227 (line in Coconut source)


def header_tokens(name: bytes, headers: Headers) -> _coconut.typing.Sequence[bytes]:  #233 (line in Coconut source)
    """The parts, in lower case, of a header that's a list, such as Connection."""  #234 (line in Coconut source)
    return [token.strip().lower() for value in header_values(name, headers) for token in value.split(b",") if token.strip()]  #235 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(header_tokens)  #233 (line in Coconut source)


def content_length(headers: Headers) -> _coconut.typing.Optional[int]:  #238 (line in Coconut source)
    """The Content-Length, if there's one."""  #239 (line in Coconut source)
    lengths = frozenset(header_tokens(b"content-length", headers))  #240 (line in Coconut source)
    if not lengths:  #241 (line in Coconut source)
        return None  #242 (line in Coconut source)
    if len(lengths) > 1 or not all((length.isdigit() for length in lengths)):  #243 (line in Coconut source)
        raise BadHeader(b"Content-Length: " + b", ".join(sorted(lengths)))  #244 (line in Coconut source)
    return int(max(lengths))  #245 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(content_length)  #238 (line in Coconut source)


def is_chunked(headers: Headers) -> bool:  #248 (line in Coconut source)
    return header_tokens(b"transfer-encoding", headers)[-1:] == [b"chunked",]  #248 (line in Coconut source)


# Bodies, each an iterator over its pieces:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(is_chunked)  #248 (line in Coconut source)


@_coconut_tco  #254 (line in Coconut source)
def with_length(connection: Connection, size: int) -> _coconut.typing.Iterable[bytes]:  #254 (line in Coconut source)
    """A body that's size long."""  #255 (line in Coconut source)
    def _coconut_where_step_0(left: int) -> _coconut.typing.Optional[(_coconut.typing.Tuple[bytes, int])]:  #257 (line in Coconut source)
        if not left:  #258 (line in Coconut source)
            return None  #259 (line in Coconut source)
        piece = connection.reader.read1(min(left, _CHUNK))  #260 (line in Coconut source)
        if not piece:  #261 (line in Coconut source)
            raise BodyTooShort(size, size - left)  #262 (line in Coconut source)
        return (piece, left - len(piece))  #263 (line in Coconut source)


    if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_where_step_0, None, {"int": lambda: int, "_coconut": lambda: _coconut, "bytes": lambda: bytes})  #257 (line in Coconut source)


    return _coconut_tail_call_of(unfold)(_coconut_where_step_0, size)  #256 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(with_length)  #254 (line in Coconut source)


def _chunk_size(connection: Connection) -> int:  #266 (line in Coconut source)
    try:  #267 (line in Coconut source)
        size = read_line(connection).partition(b";")[0].strip()  #268 (line in Coconut source)
    except HttpError:  #269 (line in Coconut source)
        raise BadChunk() from None  #270 (line in Coconut source)
    if not re.fullmatch(br"[0-9A-Fa-f]{1,16}", size):  #271 (line in Coconut source)
        raise BadChunk()  #272 (line in Coconut source)
    return int(size, 16)  #273 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_chunk_size)  #266 (line in Coconut source)


def _next_chunk(connection: Connection, left: int) -> _coconut.typing.Optional[(_coconut.typing.Tuple[bytes, int])]:  #276 (line in Coconut source)
    """Some of the chunk that has this much left (or of the next one, if that's nothing), and how much is left then."""  #277 (line in Coconut source)
    size = left or _chunk_size(connection)  #278 (line in Coconut source)
    if not size:  #279 (line in Coconut source)
# (the last chunk, with any more headers after it)
        read_headers(connection)  #281 (line in Coconut source)
        return None  #282 (line in Coconut source)
    piece = connection.reader.read1(min(size, _CHUNK))  #283 (line in Coconut source)
    if not piece or len(piece) == size and connection.reader.read(2) != b"\r\n":  #284 (line in Coconut source)
        raise BadChunk()  #285 (line in Coconut source)
    return (piece, size - len(piece))  #286 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_next_chunk)  #276 (line in Coconut source)


@_coconut_tco  #289 (line in Coconut source)
def in_chunks(connection: Connection) -> _coconut.typing.Iterable[bytes]:  #289 (line in Coconut source)
    return _coconut_tail_call_of(unfold)(_coconut_partial(_next_chunk, connection), 0)  #289 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(in_chunks)  #289 (line in Coconut source)


def until_closed(connection: Connection) -> _coconut.typing.Iterable[bytes]:  #292 (line in Coconut source)
    return iter(lambda: connection.reader.read1(_CHUNK), b"")  #292 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(until_closed)  #292 (line in Coconut source)


def as_chunk(piece: bytes) -> bytes:  #295 (line in Coconut source)
    return b"%x\r\n%b\r\n" % (len(piece), piece) if piece else b""  #295 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(as_chunk)  #295 (line in Coconut source)


LAST_CHUNK: bytes = b"0\r\n\r\n"  #298 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #298 (line in Coconut source)
