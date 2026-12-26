#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x3269c5c8

# Compiled with Coconut version 3.4.0-post_dev75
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
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev75', '39', True)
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
from __coconut__ import *  # pyright: ignore[reportAssignmentType]
from __coconut__ import _coconut_tail_call_of, _coconut_tco, _coconut_async_yield_from, _coconut_async_gen_return, _coconut_returning_async_gen, _coconut_except_star, _namedtuple_of, _coconut, _coconut_Expected, _coconut_MatchError, _coconut_SupportsAdd, _coconut_SupportsMinus, _coconut_SupportsMul, _coconut_SupportsPow, _coconut_SupportsTruediv, _coconut_SupportsFloordiv, _coconut_SupportsMod, _coconut_SupportsAnd, _coconut_SupportsXor, _coconut_SupportsOr, _coconut_SupportsLshift, _coconut_SupportsRshift, _coconut_SupportsMatmul, _coconut_SupportsInv, _coconut_SupportsLt, _coconut_SupportsLe, _coconut_SupportsGt, _coconut_SupportsGe, _coconut_StdlibProtocol, _coconut_iter_getitem, _coconut_base_compose, _coconut_forward_compose, _coconut_back_compose, _coconut_forward_star_compose, _coconut_back_star_compose, _coconut_forward_dubstar_compose, _coconut_back_dubstar_compose, _coconut_pipe, _coconut_star_pipe, _coconut_dubstar_pipe, _coconut_back_pipe, _coconut_back_star_pipe, _coconut_back_dubstar_pipe, _coconut_none_pipe, _coconut_none_star_pipe, _coconut_none_dubstar_pipe, _coconut_bool_and, _coconut_bool_or, _coconut_none_coalesce, _coconut_minus, _coconut_map, _coconut_partial, _coconut_lambda_partial, _coconut_builtin_partial, _coconut_left_section, _coconut_complex_partial, _coconut_get_function_match_error, _coconut_pattern_calls, _coconut_base_pattern_func, _coconut_addpattern, _coconut_sentinel, _coconut_assert, _coconut_raise, _coconut_mark_as_match, _coconut_mark_new_as_match, _coconut_match_params, _coconut_new_match_params, _coconut_gen_return, _coconut_returning_gen, _coconut_reiterable, _coconut_self_match_types, _coconut_self_match, _coconut_iterable_types, _coconut_match_take, _coconut_match_rest, _coconut_match_iterators, _coconut_pattern_iterators, _coconut_caught, _coconut_except_if, _coconut_is_data_type, _coconut_match_fields, _coconut_match_data_fields, _coconut_matched_fields, _coconut_tuple_getitem, _coconut_tuple_len, _coconut_fields_eq, _coconut_fields_hash, _coconut_all_fields, _coconut_dict_merge, _coconut_exec, _coconut_comma_op, _coconut_chain_op, _coconut_data_reduce, _coconut_arr_concat_op, _coconut_mk_anon_namedtuple, _coconut_mk_dict, _coconut_matmul, _coconut_py_str, _coconut_flatten, _coconut_multiset, _coconut_frozendict, _coconut_back_none_pipe, _coconut_back_none_star_pipe, _coconut_back_none_dubstar_pipe, _coconut_forward_none_compose, _coconut_back_none_compose, _coconut_forward_none_star_compose, _coconut_back_none_star_compose, _coconut_forward_none_dubstar_compose, _coconut_back_none_dubstar_compose, _coconut_call_or_coefficient, _coconut_in, _coconut_not_in, _coconut_attritemgetter, _coconut_if_op, _coconut_CoconutWarning, _coconut_lazy_module, _coconut_lazy_get, _coconut_type, _coconut_assert_msg, _coconut_eager_thunk, _coconut_update, _coconut_updater, _coconut_update_target, _coconut_match_signature, _coconut_implicit_lambda, _coconut_lazy_annotate_def, _coconut_lazy_annotate_namespace, _coconut_type_alias, _coconut_star_import, _coconut_header_vars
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

if TYPE_CHECKING:
    _coconut_recursive_func_0 = None  # type: _coconut.typing.Any


import io as _io  #8 (line in Coconut source)
import re  #9 (line in Coconut source)
import select as _select  #10 (line in Coconut source)
import socket as _socket  #11 (line in Coconut source)
import ssl as _ssl  #12 (line in Coconut source)
import sys as _sys  #13 (line in Coconut source)
import time as _time  #14 (line in Coconut source)
if TYPE_CHECKING:  #15 (line in Coconut source)
    import typing as T  #15 (line in Coconut source)
else:  #15 (line in Coconut source)
    try:  #15 (line in Coconut source)
        T = _coconut.typing  #15 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #15 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #15 (line in Coconut source)

from prelude.base.masking import _interruptible_point  #17 (line in Coconut source)
from prelude.Data.CaseInsensitive import CI  #18 (line in Coconut source)
from prelude.Data.CaseInsensitive import mk  #18 (line in Coconut source)


_CHUNK = 65536  #21 (line in Coconut source)

#: the longest line, and the most headers, to read
_MAX_LINE = 65536  #24 (line in Coconut source)
_MAX_HEADERS = 256  #25 (line in Coconut source)


class HttpError(Exception):  #28 (line in Coconut source)
    """What the other side sent isn't HTTP; the client and the server turn these into their own exceptions."""  #29 (line in Coconut source)


class ClosedEarly(HttpError):  #32 (line in Coconut source)
    """The connection was closed before anything was sent."""  #33 (line in Coconut source)


class IncompleteHead(HttpError):  #36 (line in Coconut source)
    """The connection was closed in the middle of the headers."""  #37 (line in Coconut source)


class LineTooLong(HttpError):  #40 (line in Coconut source)
    """A line of the headers is longer than _MAX_LINE."""  #41 (line in Coconut source)


class TooManyHeaders(HttpError):  #44 (line in Coconut source)
    """There are more than _MAX_HEADERS of them."""  #45 (line in Coconut source)


class BadHeader(HttpError):  #48 (line in Coconut source)
    """A line of the headers (the exception's argument) isn't one."""  #49 (line in Coconut source)


class BadChunk(HttpError):  #52 (line in Coconut source)
    """A chunked body isn't in chunks."""  #53 (line in Coconut source)


class BodyTooShort(HttpError):  #56 (line in Coconut source)
    """The body ended early: the arguments are how long it should be, and how long it was."""  #57 (line in Coconut source)


# Sockets:


def _is_ready(sock: T.Any, writing: bool, seconds: float) -> bool:  #63 (line in Coconut source)
    if (hasattr)(_select, "poll"):  #64 (line in Coconut source)
        # (which, unlike select, works for any number of files)
        poll = _select.poll()  #66 (line in Coconut source)
        poll.register(sock, _select.POLLOUT if writing else _select.POLLIN)  #67 (line in Coconut source)
        return bool(poll.poll(seconds * 1000))  #68 (line in Coconut source)
    return any(  #69 (line in Coconut source)
        _select.select([] if writing else [sock,], [sock,] if writing else [], [], seconds))  #70 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_is_ready)  #63 (line in Coconut source)


def wait_for(sock: T.Any, writing: bool, deadline: _coconut.typing.Optional[float]) -> None:  #74 (line in Coconut source)
    """Wait until sock can be read from or written to; interruptible, as every blocking operation should be."""  #75 (line in Coconut source)
    while not _is_ready(sock, writing, 0.05):  #76 (line in Coconut source)
        _interruptible_point()  #77 (line in Coconut source)
        if deadline is not None and _time.monotonic() > deadline:  #78 (line in Coconut source)
            raise TimeoutError("timed out")  #79 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(wait_for)  #74 (line in Coconut source)


class _Incoming(_io.RawIOBase):  #82 (line in Coconut source)
    """What a connection's peer sends, for a BufferedReader to read."""  #83 (line in Coconut source)

    def __init__(self, connection: Connection) -> None:  #85 (line in Coconut source)
        self._connection = connection  # NOQA (what it reads from)  #86 (line in Coconut source)
        self._received = 0  # NOQA (how much it's read)  #87 (line in Coconut source)


    def readable(self) -> bool:  #89 (line in Coconut source)
        return True  #89 (line in Coconut source)


    def tell(self) -> int:  #91 (line in Coconut source)
        return self._received  #91 (line in Coconut source)


    def readinto(self, buffer: T.Any) -> int:  #93 (line in Coconut source)
        size = self._connection.receive_into(buffer)  #94 (line in Coconut source)
        self._received += size  # NOQA (how much it's read)  #95 (line in Coconut source)
        return size  #96 (line in Coconut source)



    if not TYPE_CHECKING:  # type: ignore[misc, unused-ignore]  #96 (line in Coconut source)
        _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #96 (line in Coconut source)

_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #116 (line in Coconut source)
class Connection():  #99 (line in Coconut source)
    """
    A socket, used without blocking, so that the thread that uses it can
    always be interrupted. The deadline (in terms of time.monotonic), if
    there's one, is for whatever's being waited for.
    """  #104 (line in Coconut source)
    __slots__ = ("sock", "reader", "deadline")  #105 (line in Coconut source)

    def __init__(self, sock: T.Any) -> None:  #107 (line in Coconut source)
        sock.setblocking(False)  #108 (line in Coconut source)
        self.sock = sock  # NOQA (a connection's state)  #109 (line in Coconut source)
        self.reader = _io.BufferedReader(_Incoming(self), _CHUNK)  # NOQA (a connection's state)  #110 (line in Coconut source)
        self.deadline: _coconut.typing.Optional[float] = None  # NOQA (a connection's state)  #111 (line in Coconut source)


    def set_timeout(self, seconds: _coconut.typing.Optional[float]) -> None:  #113 (line in Coconut source)
        self.deadline = None if seconds is None else _time.monotonic() + seconds  # NOQA (a connection's state)  #114 (line in Coconut source)


    def _once_ready(self, writing: bool, operation: _coconut.typing.Callable[[], _coconut_typevar_A_0]) -> _coconut_typevar_A_0:  #116 (line in Coconut source)
        """What the operation gives, waiting for the socket and trying again until it doesn't have to."""  #117 (line in Coconut source)
        while True:  #118 (line in Coconut source)
            try:  #119 (line in Coconut source)
                return operation()  #120 (line in Coconut source)
            except BlockingIOError:  #121 (line in Coconut source)
                wait_for(self.sock, writing, self.deadline)  #122 (line in Coconut source)
            # (with TLS, which way it has to wait can be the opposite of what it's doing)
            except _ssl.SSLWantReadError:  #124 (line in Coconut source)
                wait_for(self.sock, False, self.deadline)  #125 (line in Coconut source)
            except _ssl.SSLWantWriteError:  #126 (line in Coconut source)
                wait_for(self.sock, True, self.deadline)  #127 (line in Coconut source)


    @_coconut_tco  #129 (line in Coconut source)
    def receive_into(self, buffer: T.Any) -> int:  #129 (line in Coconut source)
        return _coconut_tail_call_of(self._once_ready)(  #129 (line in Coconut source)
            False, lambda: self.sock.recv_into(buffer))  #130 (line in Coconut source)


    @_coconut_tco  #133 (line in Coconut source)
    def receive(self) -> bytes:  #133 (line in Coconut source)
        return _coconut_tail_call_of(self._once_ready)(False, lambda: self.sock.recv(_CHUNK))  #133 (line in Coconut source)


    @_coconut_tco  #135 (line in Coconut source)
    def _send_some(self, data: memoryview) -> int:  #135 (line in Coconut source)
        return _coconut_tail_call_of(self._once_ready)(  #135 (line in Coconut source)
            True, lambda: self.sock.send(data[:_CHUNK]))  #136 (line in Coconut source)


    @_coconut_tco  #139 (line in Coconut source)
    def handshake(self) -> None:  #139 (line in Coconut source)
        return _coconut_tail_call_of(self._once_ready)(False, self.sock.do_handshake)  #139 (line in Coconut source)


    @_coconut_tco  #141 (line in Coconut source)
    def _send_from(self, data: memoryview) -> None:  #141 (line in Coconut source)
        while True:  #141 (line in Coconut source)
            if data:  #142 (line in Coconut source)
                _coconut_tre_method_0 = self._send_from  #141 (line in Coconut source)
                try:  #141 (line in Coconut source)
                    _coconut_tre_check_0 = _coconut_tre_method_0.__func__ is _coconut_recursive_func_0 and _coconut_tre_method_0.__self__ is self  # type: ignore[attr-defined, union-attr, unused-ignore]  #141 (line in Coconut source)
                except (_coconut.NameError, _coconut.AttributeError):  #142 (line in Coconut source)
                    _coconut_tre_check_0 = False  #142 (line in Coconut source)
                if _coconut_tre_check_0:  #142 (line in Coconut source)
                    (data,) = (data[self._send_some(data):],)  #142 (line in Coconut source)
                    continue  #142 (line in Coconut source)
                else:  #142 (line in Coconut source)
                    return _coconut_tail_call_of(_coconut_tre_method_0)(data[self._send_some(data):])  #142 (line in Coconut source)
            return None  #141 (line in Coconut source)
            return None  #141 (line in Coconut source)

    if not TYPE_CHECKING:  #141 (line in Coconut source)
        global _coconut_recursive_func_0  #142 (line in Coconut source)
        _coconut_recursive_func_0 = _send_from  #142 (line in Coconut source)


    @_coconut_tco  #145 (line in Coconut source)
    def send(self, data: bytes) -> None:  #145 (line in Coconut source)
        return _coconut_tail_call_of(self._send_from)(memoryview(data))  #145 (line in Coconut source)


    @_coconut_tco  #147 (line in Coconut source)
    def is_stale(self) -> bool:  #147 (line in Coconut source)
        """Whether an idle connection was closed by the other side, which is something to read, as is anything unexpected."""  #148 (line in Coconut source)
        if TYPE_CHECKING:  #149 (line in Coconut source)
            return self.reader.raw.tell() > self.reader.tell() or _is_ready(self.sock, False, 0)  #149 (line in Coconut source)
        else:  #149 (line in Coconut source)
            _coconut_tail_operand_0 = self.reader.raw.tell() > self.reader.tell()  #149 (line in Coconut source)
            if _coconut_tail_operand_0:  #149 (line in Coconut source)
                return _coconut_tail_operand_0  #149 (line in Coconut source)
            return _coconut_tail_call_of(_is_ready)(self.sock, False, 0)  #149 (line in Coconut source)



    def close(self) -> None:  #151 (line in Coconut source)
        try:  #152 (line in Coconut source)
            # (which tells the other side at once, even if something else still has the socket)
            self.sock.shutdown(_socket.SHUT_RDWR)  #154 (line in Coconut source)
        except (OSError, ValueError):  #155 (line in Coconut source)
            pass  #156 (line in Coconut source)
        self.sock.close()  #157 (line in Coconut source)


    def finish(self) -> None:  #159 (line in Coconut source)
        """
        Close it once the other side has read everything that's been sent,
        or in a second. (Closing a socket that has something left to read
        makes the other side lose what it hasn't read yet.)
        """  #164 (line in Coconut source)
        try:  #165 (line in Coconut source)
            self.sock.shutdown(_socket.SHUT_WR)  #166 (line in Coconut source)
            self.set_timeout(1)  #167 (line in Coconut source)
            (  #168 (line in Coconut source)
                (consume)(  #171 (line in Coconut source)
                _coconut_iter_getitem((until_closed(self)), (_coconut.slice(None, 64)))))  #169 (line in Coconut source)
        except (OSError, ValueError):  #173 (line in Coconut source)
            pass  #174 (line in Coconut source)
        self.close()  #175 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #175 (line in Coconut source)

def accept(sock: T.Any, server: str) -> _coconut.typing.Optional[(_coconut.typing.Tuple[T.Any, T.Any])]:  #178 (line in Coconut source)
    """A connection to a server, if one comes soon."""  #179 (line in Coconut source)
    _interruptible_point()  #180 (line in Coconut source)
    if not _is_ready(sock, False, 0.05):  #181 (line in Coconut source)
        return None  #182 (line in Coconut source)
    try:  #183 (line in Coconut source)
        return sock.accept()  #184 (line in Coconut source)
    except (BlockingIOError, ConnectionError):  #185 (line in Coconut source)
        return None  #186 (line in Coconut source)
    except OSError as err:  #187 (line in Coconut source)
        # (such as having too many files open, which might not last)
        print(f"{server}: {err}", file=_sys.stderr)  #189 (line in Coconut source)
        _time.sleep(0.1)  #190 (line in Coconut source)
        return None  #191 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(accept)  #178 (line in Coconut source)


def connect_tcp(host: str, port: int, seconds: _coconut.typing.Optional[float]) -> T.Any:  #194 (line in Coconut source)
    """A socket that's connected, without waiting for more to send before sending small pieces."""  #195 (line in Coconut source)
    sock = _socket.create_connection((host, port), seconds)  #196 (line in Coconut source)
    sock.setsockopt(_socket.IPPROTO_TCP, _socket.TCP_NODELAY, 1)  #197 (line in Coconut source)
    return sock  #198 (line in Coconut source)


# Headers:

if not TYPE_CHECKING: _coconut_lazy_annotate_def(connect_tcp)  #194 (line in Coconut source)


if TYPE_CHECKING:  #203 (line in Coconut source)
    Headers = _coconut.TypeAliasType("Headers", '_coconut.typing.Sequence[(_coconut.typing.Tuple[CI[bytes], bytes])]')  # type: _coconut.typing.TypeAlias  #203 (line in Coconut source)
else:  #203 (line in Coconut source)
    Headers = _coconut_type_alias('Headers', '_coconut.typing.Sequence[(_coconut.typing.Tuple[CI[bytes], bytes])]', _coconut.globals())  #203 (line in Coconut source)


_NAME = re.compile(br"[!#$%&'*+\-.^_`|~0-9A-Za-z]+")  #205 (line in Coconut source)
_BAD_IN_VALUE = re.compile(br"[\r\n\0]")  #206 (line in Coconut source)


def read_line(connection: Connection) -> bytes:  #209 (line in Coconut source)
    """The next line, without its end; b"" is an empty line, and it's an error if there are no more."""  #210 (line in Coconut source)
    line = connection.reader.readline(_MAX_LINE + 1)  #211 (line in Coconut source)
    if not line:  #212 (line in Coconut source)
        raise ClosedEarly()  #213 (line in Coconut source)
    if not line.endswith(b"\n"):  #214 (line in Coconut source)
        raise LineTooLong() if len(line) > _MAX_LINE else IncompleteHead()  #215 (line in Coconut source)
    return line[:-2] if line.endswith(b"\r\n") else line[:-1]  #216 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(read_line)  #209 (line in Coconut source)


def _parse_header(line: bytes) -> (_coconut.typing.Tuple[CI[bytes], bytes]):  #219 (line in Coconut source)
    name, colon, value = line.partition(b":")  #220 (line in Coconut source)
    # (a space before the colon, or before the name, isn't allowed, and some servers would read it differently)
    if not colon or not _NAME.fullmatch(name) or _BAD_IN_VALUE.search(value):  #222 (line in Coconut source)
        raise BadHeader(line)  #223 (line in Coconut source)
    return (mk(name), value.strip(b" \t"))  #224 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_parse_header)  #219 (line in Coconut source)


def read_headers(connection: Connection) -> Headers:  #227 (line in Coconut source)
    """The headers, up to the empty line after them."""  #228 (line in Coconut source)
    try:  #229 (line in Coconut source)
        lines = (  #230 (line in Coconut source)
            (list)(  #233 (line in Coconut source)
            _coconut_iter_getitem((iter(lambda: read_line(connection), b"")), (_coconut.slice(None,  #231 (line in Coconut source)
            _MAX_HEADERS + 1)))))  #232 (line in Coconut source)
    except ClosedEarly:  #235 (line in Coconut source)
        raise IncompleteHead() from None  #236 (line in Coconut source)
    if len(lines) > _MAX_HEADERS:  #237 (line in Coconut source)
        raise TooManyHeaders()  #238 (line in Coconut source)
    return [_parse_header(line) for line in lines]  #239 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(read_headers)  #227 (line in Coconut source)


def render_headers(headers: Headers) -> bytes:  #242 (line in Coconut source)
    """The headers as they're sent, with the empty line after them."""  #243 (line in Coconut source)
    return (  #244 (line in Coconut source)
        b"".join((_render_header(name.original, value) for name, value in headers))  #245 (line in Coconut source)
        + b"\r\n")  #246 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(render_headers)  #242 (line in Coconut source)


def _render_header(name: bytes, value: bytes) -> bytes:  #250 (line in Coconut source)
    if not _NAME.fullmatch(name) or _BAD_IN_VALUE.search(value):  #251 (line in Coconut source)
        # (such as a line break, which would let whoever wrote the value add headers of their own)
        raise BadHeader(name + b": " + value)  #253 (line in Coconut source)
    return name + b": " + value + b"\r\n"  #254 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_render_header)  #250 (line in Coconut source)


def header_values(name: bytes, headers: Headers) -> _coconut.typing.Sequence[bytes]:  #257 (line in Coconut source)
    """Each value of a header."""  #258 (line in Coconut source)
    _coconut_where_wanted_0 = mk(name)  #260 (line in Coconut source)


    return [value for other, value in headers if other == _coconut_where_wanted_0]  #259 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(header_values)  #257 (line in Coconut source)


def header_tokens(name: bytes, headers: Headers) -> _coconut.typing.Sequence[bytes]:  #263 (line in Coconut source)
    """The parts, in lower case, of a header that's a list, such as Connection."""  #264 (line in Coconut source)
    return [  #265 (line in Coconut source)
        token.strip().lower()  #266 (line in Coconut source)
        for value in header_values(name, headers)  #267 (line in Coconut source)
        for token in value.split(b",")  #268 (line in Coconut source)
        if token.strip()]  #269 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(header_tokens)  #263 (line in Coconut source)


def content_length(headers: Headers) -> _coconut.typing.Optional[int]:  #273 (line in Coconut source)
    """The Content-Length, if there's one."""  #274 (line in Coconut source)
    lengths = frozenset(header_tokens(b"content-length", headers))  #275 (line in Coconut source)
    if not lengths:  #276 (line in Coconut source)
        return None  #277 (line in Coconut source)
    if len(lengths) > 1 or not all((length.isdigit() for length in lengths)):  #278 (line in Coconut source)
        raise BadHeader(b"Content-Length: " + b", ".join(sorted(lengths)))  #279 (line in Coconut source)
    return int(max(lengths))  #280 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(content_length)  #273 (line in Coconut source)


def is_chunked(headers: Headers) -> bool:  #283 (line in Coconut source)
    return (header_tokens(b"transfer-encoding", headers)[-1:] == [b"chunked",])  #284 (line in Coconut source)


# Bodies, each an iterator over its pieces:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(is_chunked)  #283 (line in Coconut source)


@_coconut_tco  #291 (line in Coconut source)
def with_length(connection: Connection, size: int) -> _coconut.typing.Iterable[bytes]:  #291 (line in Coconut source)
    """A body that's size long."""  #292 (line in Coconut source)
    def _coconut_where_step_0(left: int) -> _coconut.typing.Optional[(_coconut.typing.Tuple[bytes, int])]:  #294 (line in Coconut source)
        if not left:  #295 (line in Coconut source)
            return None  #296 (line in Coconut source)
        piece = connection.reader.read1(min(left, _CHUNK))  #297 (line in Coconut source)
        if not piece:  #298 (line in Coconut source)
            raise BodyTooShort(size, size - left)  #299 (line in Coconut source)
        return (piece, left - len(piece))  #300 (line in Coconut source)


    if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_where_step_0, None, lambda: {"int": lambda: int, "_coconut": lambda: _coconut, "bytes": lambda: bytes})  #294 (line in Coconut source)


    return _coconut_tail_call_of(unfold)(_coconut_where_step_0, size)  #293 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(with_length)  #291 (line in Coconut source)


def _chunk_size(connection: Connection) -> int:  #303 (line in Coconut source)
    try:  #304 (line in Coconut source)
        size = read_line(connection).partition(b";")[0].strip()  #305 (line in Coconut source)
    except HttpError:  #306 (line in Coconut source)
        raise BadChunk() from None  #307 (line in Coconut source)
    if not re.fullmatch(br"[0-9A-Fa-f]{1,16}", size):  #308 (line in Coconut source)
        raise BadChunk()  #309 (line in Coconut source)
    return int(size, 16)  #310 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_chunk_size)  #303 (line in Coconut source)


def _next_chunk(connection: Connection, left: int) -> _coconut.typing.Optional[(_coconut.typing.Tuple[bytes, int])]:  #313 (line in Coconut source)
    """Some of the chunk that has this much left (or of the next one, if that's nothing), and how much is left then."""  #314 (line in Coconut source)
    size = left or _chunk_size(connection)  #315 (line in Coconut source)
    if not size:  #316 (line in Coconut source)
        # (the last chunk, with any more headers after it)
        read_headers(connection)  #318 (line in Coconut source)
        return None  #319 (line in Coconut source)
    piece = connection.reader.read1(min(size, _CHUNK))  #320 (line in Coconut source)
    if not piece or len(piece) == size and connection.reader.read(2) != b"\r\n":  #321 (line in Coconut source)
        raise BadChunk()  #322 (line in Coconut source)
    return (piece, size - len(piece))  #323 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_next_chunk)  #313 (line in Coconut source)


@_coconut_tco  #326 (line in Coconut source)
def in_chunks(connection: Connection) -> _coconut.typing.Iterable[bytes]:  #326 (line in Coconut source)
    return _coconut_tail_call_of(unfold)(_coconut_partial(_next_chunk, connection), 0)  #326 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(in_chunks)  #326 (line in Coconut source)


def until_closed(connection: Connection) -> _coconut.typing.Iterable[bytes]:  #329 (line in Coconut source)
    return iter(  #329 (line in Coconut source)
        lambda: connection.reader.read1(_CHUNK), b"")  #330 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(until_closed)  #329 (line in Coconut source)


def as_chunk(piece: bytes) -> bytes:  #334 (line in Coconut source)
    return (b"%x\r\n%b\r\n" % (len(piece), piece) if piece else b"")  #335 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(as_chunk)  #334 (line in Coconut source)


LAST_CHUNK: bytes = b"0\r\n\r\n"  #339 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #339 (line in Coconut source)
