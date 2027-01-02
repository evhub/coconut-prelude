#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x3a5a123a

# Compiled with Coconut version 3.4.0-post_dev142
# This file was compiled from ../../../../prelude-source/Database/PostgreSQL/LibPQ/Connection.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Database.PostgreSQL.LibPQ.Connection: a connection, in terms of version 3 of
PostgreSQL's protocol, whose messages have a letter for their kind, and their
length.

Everything here is a plain function, for LibPQ's IO actions to call, which
have to be masked: then an exception only arrives while a socket is waited
for, when nothing is half done. A query that's interrupted is still
answered, so whatever uses the connection next cancels it first, and leaves
out its results.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev142', '39', True)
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
if TYPE_CHECKING:
    from __coconut__ import TYPE_CHECKING, Expected, reduce, takewhile, dropwhile, tee, makedata, derive_data_methods, consume, process_map, thread_map, addpattern, recursive_generator, fmap, starmap, reiterable, scan, groupsof, memoize, zip_longest, override, flatten, ident, call, safe_call, flip, const, lift, lift_apart, all_equal, collectby, mapreduce, multi_enumerate, cartesian_product, multiset, frozendict, sentinel, cycle, iterate, unfold, windowsof, and_then, and_then_await, async_map, py_bytes, py_chr, py_dict, py_hex, py_input, py_int, py_map, py_object, py_oct, py_open, py_print, py_range, py_str, py_super, py_zip, py_filter, py_reversed, py_enumerate, py_repr, py_breakpoint, py_min, py_max, py_sum, py_pow, py_round, py_isinstance, py_issubclass, MatchError, CoconutWarning, MYPY, enumerate, filter, isinstance, issubclass, map, max, min, reversed, zip, concurrent_map, datamaker, of, parallel_map, prepattern, recursive_iterator  # pyright: ignore[reportAssignmentType, reportWildcardImportFromLibrary]
else:
    from __coconut__ import *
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

if TYPE_CHECKING:
    _coconut_recursive_func_0 = None  # type: _coconut.typing.Any
    _coconut_recursive_func_1 = None  # type: _coconut.typing.Any
    _coconut_recursive_func_2 = None  # type: _coconut.typing.Any
    _coconut_recursive_func_3 = None  # type: _coconut.typing.Any
    _coconut_recursive_func_4 = None  # type: _coconut.typing.Any
    _coconut_recursive_func_5 = None  # type: _coconut.typing.Any
    _coconut_recursive_func_6 = None  # type: _coconut.typing.Any
    _coconut_recursive_func_7 = None  # type: _coconut.typing.Any
    _coconut_recursive_func_8 = None  # type: _coconut.typing.Any


import io as _io  #13 (line in Coconut source)
import os as _os  #14 (line in Coconut source)
import socket as _socket  #15 (line in Coconut source)
import struct as _struct  #16 (line in Coconut source)
if TYPE_CHECKING:  #17 (line in Coconut source)
    import typing as T  #17 (line in Coconut source)
else:  #17 (line in Coconut source)
    try:  #17 (line in Coconut source)
        T = _coconut.typing  #17 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #17 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #17 (line in Coconut source)
from collections import deque as _deque  #18 (line in Coconut source)
from itertools import count as count  #19 (line in Coconut source)

from prelude.base.masking import _interruptible_point  #21 (line in Coconut source)
from prelude.base.http1 import Connection as _Link  #22 (line in Coconut source)
from prelude.base.http1 import connect_tcp  #22 (line in Coconut source)
from prelude.base.http1 import _is_ready  #22 (line in Coconut source)
from prelude.base.http1 import ready_ways  #22 (line in Coconut source)
from prelude.Database.PostgreSQL.LibPQ.Auth import AuthenticationError  #23 (line in Coconut source)
from prelude.Database.PostgreSQL.LibPQ.Auth import Scram  #23 (line in Coconut source)
from prelude.Database.PostgreSQL.LibPQ.Auth import md5_password  #23 (line in Coconut source)
from prelude.Database.PostgreSQL.LibPQ.Conninfo import ConninfoError  #28 (line in Coconut source)
from prelude.Database.PostgreSQL.LibPQ.Conninfo import Options  #28 (line in Coconut source)
from prelude.Database.PostgreSQL.LibPQ.Conninfo import addresses  #28 (line in Coconut source)
from prelude.Database.PostgreSQL.LibPQ.Conninfo import all_options  #28 (line in Coconut source)
from prelude.Database.PostgreSQL.LibPQ.Conninfo import saved_password  #28 (line in Coconut source)
from prelude.Database.PostgreSQL.LibPQ.Conninfo import tls_context  #28 (line in Coconut source)
from prelude.Database.PostgreSQL.LibPQ.Types import BadResponse  #31 (line in Coconut source)
from prelude.Database.PostgreSQL.LibPQ.Types import ColumnInfo  #31 (line in Coconut source)
from prelude.Database.PostgreSQL.LibPQ.Types import CommandOk  #31 (line in Coconut source)
from prelude.Database.PostgreSQL.LibPQ.Types import CopyIn  #31 (line in Coconut source)
from prelude.Database.PostgreSQL.LibPQ.Types import CopyOut  #31 (line in Coconut source)
from prelude.Database.PostgreSQL.LibPQ.Types import Diagnostics  #31 (line in Coconut source)
from prelude.Database.PostgreSQL.LibPQ.Types import EmptyQuery  #31 (line in Coconut source)
from prelude.Database.PostgreSQL.LibPQ.Types import FatalError  #31 (line in Coconut source)
from prelude.Database.PostgreSQL.LibPQ.Types import Notify  #31 (line in Coconut source)
from prelude.Database.PostgreSQL.LibPQ.Types import Result  #31 (line in Coconut source)
from prelude.Database.PostgreSQL.LibPQ.Types import Row  #31 (line in Coconut source)
from prelude.Database.PostgreSQL.LibPQ.Types import TuplesOk  #31 (line in Coconut source)
from prelude.Database.PostgreSQL.LibPQ.Types import shown_error  #31 (line in Coconut source)


_HEADER = _struct.Struct(">cI")  #46 (line in Coconut source)
_INT32 = _struct.Struct(">i")  #47 (line in Coconut source)
_COUNT = _struct.Struct(">H")  #48 (line in Coconut source)
_COLUMN = _struct.Struct(">IhIhih")  #49 (line in Coconut source)

#: 3.0 of the protocol, and the numbers that are in its place for something else
_PROTOCOL = 3 << 16  #52 (line in Coconut source)
_CANCEL = 80877102  #53 (line in Coconut source)
_TLS = 80877103  #54 (line in Coconut source)


class LibPQError(OSError):  #57 (line in Coconut source)
    """
    A connection that couldn't be made, or was lost; diagnostics says more, if
    the server did.
    """  #61 (line in Coconut source)

    def __init__(self, message: str, diagnostics: Diagnostics=frozendict()) -> None:  #63 (line in Coconut source)
        super().__init__(message)  #64 (line in Coconut source)
        self.diagnostics = diagnostics  # NOQA (an exception's fields)  #65 (line in Coconut source)



    if not TYPE_CHECKING:  # type: ignore[misc, unused-ignore]  # NOQA (an exception's fields)  #65 (line in Coconut source)
        _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  # NOQA (an exception's fields)  #65 (line in Coconut source)

def packet(kind: bytes, body: bytes) -> bytes:  #68 (line in Coconut source)
    """A message: its kind, its length (which includes itself), and what it says."""  #69 (line in Coconut source)
    return kind + _INT32.pack(len(body) + 4) + body  #70 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(packet)  #68 (line in Coconut source)


def text(*parts: bytes) -> bytes:  #73 (line in Coconut source)
    """Strings, with the zero byte that's after each."""  #74 (line in Coconut source)
    return b"".join((part + b"\0" for part in parts))  #75 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(text)  #73 (line in Coconut source)


@_coconut_tco  #78 (line in Coconut source)
def _startup(options: Options) -> bytes:  #78 (line in Coconut source)
    _coconut_where_settings_0 = {  #82 (line in Coconut source)
        "user": options["user"],  #83 (line in Coconut source)
        "database": options["dbname"],  #84 (line in Coconut source)
        "client_encoding": options["client_encoding"],  #85 (line in Coconut source)
        "application_name": options.get("application_name", ""),  #86 (line in Coconut source)
        "options": options.get("options", "")}  #87 (line in Coconut source)


    # Parts of messages:


    return _coconut_tail_call_of(packet)(b"", _INT32.pack(_PROTOCOL) + text(*flatten(  #79 (line in Coconut source)
        ((name.encode(), value.encode()) for name, value in _coconut_where_settings_0.items() if value))  #80 (line in Coconut source)
        ) + b"\0")  #81 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_startup)  #78 (line in Coconut source)


@_coconut_tco  #94 (line in Coconut source)
def _diagnostics(body: bytes) -> Diagnostics:  #94 (line in Coconut source)
    return _coconut_tail_call_of(frozendict)({  #94 (line in Coconut source)
        part[:1]: part[1:] for part in body.split(b"\0") if part})  #95 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_diagnostics)  #94 (line in Coconut source)


def _column(body: bytes, state: (_coconut.typing.Tuple[int, int])) -> _coconut.typing.Optional[(_coconut.typing.Tuple[ColumnInfo, (_coconut.typing.Tuple[int, int])])]:  #99 (line in Coconut source)
    """The column at a position, and how many are left, and where."""  #100 (line in Coconut source)
    left, at = state  #101 (line in Coconut source)
    if not left:  #102 (line in Coconut source)
        return None  #103 (line in Coconut source)
    end = body.index(b"\0", at)  #104 (line in Coconut source)
    table, number, oid, size, mod, fmt = _COLUMN.unpack_from(body, end + 1)  #105 (line in Coconut source)
    return (  #106 (line in Coconut source)
        ColumnInfo(body[at:end], table, number, oid, size, mod, fmt == 1),  #107 (line in Coconut source)
        (left - 1, end + 1 + _COLUMN.size))  #108 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_column)  #99 (line in Coconut source)


def _columns(body: bytes) -> T.List[ColumnInfo]:  #112 (line in Coconut source)
    return [*unfold(_coconut_partial(_column, body), (_COUNT.unpack_from(body)[0], 2)),]  #113 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_columns)  #112 (line in Coconut source)


def _row(body: bytes) -> Row:  #116 (line in Coconut source)
    """A row's values, each of which has its length first, or -1 if it's NULL."""  #117 (line in Coconut source)
    read = _io.BytesIO(body).read  #118 (line in Coconut source)
    (number,) = _COUNT.unpack(read(2))  #119 (line in Coconut source)
    return [  #120 (line in Coconut source)
        None if size < 0 else read(size)  #121 (line in Coconut source)
        for (size,) in (_INT32.unpack(read(4)) for _ in range(number))]  #122 (line in Coconut source)


# Connections:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_row)  #116 (line in Coconut source)


class Connection():  #129 (line in Coconut source)
    """
    data Connection
    -- a connection to a server, for one thread at a time
    """  #133 (line in Coconut source)
    __slots__ = (  #134 (line in Coconut source)
        "options",  #135 (line in Coconut source)
        "address",  #136 (line in Coconut source)
        "link",  #137 (line in Coconut source)
        "buffer",  #138 (line in Coconut source)
        "at",  #139 (line in Coconut source)
        "transaction",  #140 (line in Coconut source)
        "busy",  #141 (line in Coconut source)
        "copying",  #142 (line in Coconut source)
        "parameters",  #143 (line in Coconut source)
        "process", "secret", "notifications", "notices", "on_notice", "error")  #144 (line in Coconut source)

    def __init__(self, options: Options, address: (_coconut.typing.Tuple[str, str]), link: _Link) -> None:  #147 (line in Coconut source)
        self.options = options  # NOQA (a connection's state)  #148 (line in Coconut source)
        self.address = address  # NOQA (a connection's state)  #149 (line in Coconut source)
        self.link: _coconut.typing.Optional[_Link] = link  # NOQA (a connection's state)  #150 (line in Coconut source)
        #: what was received, of which everything before at has been read
        self.buffer = bytearray()  # NOQA (a connection's state)  #152 (line in Coconut source)
        self.at = 0  # NOQA (a connection's state)  #153 (line in Coconut source)
        #: I for idle, T for in a transaction, and E for one that failed
        self.transaction = b"I"  # NOQA (a connection's state)  #155 (line in Coconut source)
        #: whether the server hasn't finished answering
        self.busy = False  # NOQA (a connection's state)  #157 (line in Coconut source)
        self.copying: _coconut.typing.Optional[str] = None  # NOQA (a connection's state)  #158 (line in Coconut source)
        self.parameters: dict[bytes, bytes] = {}  # NOQA (a connection's state)  #159 (line in Coconut source)
        self.process = 0  # NOQA (a connection's state)  #160 (line in Coconut source)
        self.secret = b""  # NOQA (a connection's state)  #161 (line in Coconut source)
        self.notifications: _deque[Notify] = _deque()  # NOQA (a connection's state)  #162 (line in Coconut source)
        self.notices: _deque[Diagnostics] = _deque(maxlen=100)  # NOQA (a connection's state)  #163 (line in Coconut source)
        self.on_notice: _coconut.typing.Optional[(_coconut.typing.Callable[[Diagnostics], T.Any])] = None  # NOQA (a connection's state)  #164 (line in Coconut source)
        self.error = b""  # NOQA (a connection's state)  #165 (line in Coconut source)


    def __repr__(self) -> str:  #167 (line in Coconut source)
        return f"<Connection to {self.address[0]}:{self.address[1]}>"  #167 (line in Coconut source)

    # Sending and receiving:


    def _open(self) -> _Link:  #171 (line in Coconut source)
        if self.link is None:  #172 (line in Coconut source)
            raise LibPQError("the connection is closed")  #173 (line in Coconut source)
        return self.link  #174 (line in Coconut source)


    def _lost(self, why: object) -> LibPQError:  #176 (line in Coconut source)
        self.close()  #177 (line in Coconut source)
        return LibPQError(f"the connection to the server was lost: {why}")  #178 (line in Coconut source)


    def send(self, data: bytes) -> None:  #180 (line in Coconut source)
        link = self._open()  #181 (line in Coconut source)
        try:  #182 (line in Coconut source)
            link.send(data)  #183 (line in Coconut source)
        except OSError as err:  #184 (line in Coconut source)
            raise self._lost(err) from err  #185 (line in Coconut source)
        except BaseException:  #186 (line in Coconut source)
            # (something that's only half sent can't be finished)
            self.close()  #188 (line in Coconut source)
            raise  #189 (line in Coconut source)


    def _fill(self) -> None:  #191 (line in Coconut source)
        try:  #192 (line in Coconut source)
            received = self._open().receive()  #193 (line in Coconut source)
        except OSError as err:  #194 (line in Coconut source)
            raise self._lost(err) from err  #195 (line in Coconut source)
        if not received:  #196 (line in Coconut source)
            raise self._lost(  #197 (line in Coconut source)
                self.error.decode("utf-8", "replace") or "the server closed it")  #198 (line in Coconut source)
        del self.buffer[:self.at]  # NOQA (a connection's state)  #200 (line in Coconut source)
        self.at = 0  # NOQA (a connection's state)  #201 (line in Coconut source)
        self.buffer += received  # NOQA (a connection's state)  #202 (line in Coconut source)


    def _peek(self) -> _coconut.typing.Optional[(_coconut.typing.Tuple[bytes, int])]:  #204 (line in Coconut source)
        """The kind of the next message, and where it ends, if all of it is there."""  #205 (line in Coconut source)
        if len(self.buffer) - self.at < 5:  #206 (line in Coconut source)
            return None  #207 (line in Coconut source)
        kind, size = _HEADER.unpack_from(self.buffer, self.at)  #208 (line in Coconut source)
        end = self.at + size + 1  #209 (line in Coconut source)
        return (kind, end) if end <= len(self.buffer) else None  #210 (line in Coconut source)


    @_coconut_tco  #212 (line in Coconut source)
    def _next(self) -> (_coconut.typing.Tuple[bytes, bytes]):  #212 (line in Coconut source)
        """The next message, of any kind."""  #213 (line in Coconut source)
        while True:  #212 (line in Coconut source)
            found = self._peek()  #214 (line in Coconut source)
            if found is None:  #215 (line in Coconut source)
                self._fill()  #216 (line in Coconut source)
                _coconut_tre_method_0 = self._next  #217 (line in Coconut source)
                try:  #217 (line in Coconut source)
                    _coconut_tre_check_0 = _coconut_tre_method_0.__func__ is _coconut_recursive_func_0 and _coconut_tre_method_0.__self__ is self  # type: ignore[attr-defined, union-attr, unused-ignore]  #217 (line in Coconut source)
                except (_coconut.NameError, _coconut.AttributeError):  #217 (line in Coconut source)
                    _coconut_tre_check_0 = False  #217 (line in Coconut source)
                if not TYPE_CHECKING and _coconut_tre_check_0:  #217 (line in Coconut source)
                    continue  #217 (line in Coconut source)
                else:  #217 (line in Coconut source)
                    return _coconut_tail_call_of(_coconut_tre_method_0)()  #217 (line in Coconut source)

            kind, end = found  #218 (line in Coconut source)
            body = bytes(self.buffer[self.at + 5:end])  #219 (line in Coconut source)
            self.at = end  # NOQA (a connection's state)  #220 (line in Coconut source)
            return (kind, body)  #221 (line in Coconut source)
            return None  #212 (line in Coconut source)

    if not TYPE_CHECKING:  #212 (line in Coconut source)
        global _coconut_recursive_func_0  #212 (line in Coconut source)
        _coconut_recursive_func_0 = _next  #212 (line in Coconut source)


    @_coconut_tco  #223 (line in Coconut source)
    def receive(self) -> (_coconut.typing.Tuple[bytes, bytes]):  #223 (line in Coconut source)
        """The next message that isn't about something else."""  #224 (line in Coconut source)
        while True:  #223 (line in Coconut source)
            kind, body = self._next()  #225 (line in Coconut source)
            if kind not in _ASIDES:  #226 (line in Coconut source)
                return (kind, body)  #227 (line in Coconut source)
            _ASIDES[kind](self, body)  #228 (line in Coconut source)
            _coconut_tre_method_0 = self.receive  #229 (line in Coconut source)
            try:  #229 (line in Coconut source)
                _coconut_tre_check_0 = _coconut_tre_method_0.__func__ is _coconut_recursive_func_1 and _coconut_tre_method_0.__self__ is self  # type: ignore[attr-defined, union-attr, unused-ignore]  #229 (line in Coconut source)
            except (_coconut.NameError, _coconut.AttributeError):  #229 (line in Coconut source)
                _coconut_tre_check_0 = False  #229 (line in Coconut source)
            if not TYPE_CHECKING and _coconut_tre_check_0:  #229 (line in Coconut source)
                continue  #229 (line in Coconut source)
            else:  #229 (line in Coconut source)
                return _coconut_tail_call_of(_coconut_tre_method_0)()  #229 (line in Coconut source)
            return None  #223 (line in Coconut source)

    if not TYPE_CHECKING:  #223 (line in Coconut source)
        global _coconut_recursive_func_1  #223 (line in Coconut source)
        _coconut_recursive_func_1 = receive  #223 (line in Coconut source)


    def _noted_parameter(self, body: bytes) -> None:  #231 (line in Coconut source)
        name, value, _ = body.split(b"\0")  #232 (line in Coconut source)
        self.parameters[name] = value  # NOQA (a connection's state)  #233 (line in Coconut source)


    def _noted_notice(self, body: bytes) -> None:  #235 (line in Coconut source)
        notice = _diagnostics(body)  #236 (line in Coconut source)
        self.notices.append(notice)  # NOQA (what the server sent)  #237 (line in Coconut source)
        if self.on_notice is not None:  #238 (line in Coconut source)
            self.on_notice(notice)  #239 (line in Coconut source)


    def _noted_notification(self, body: bytes) -> None:  #241 (line in Coconut source)
        name, extra, _ = body[4:].split(b"\0")  #242 (line in Coconut source)
        self.notifications.append(Notify(name, _INT32.unpack_from(body)[0], extra))  # NOQA (what the server sent)  #243 (line in Coconut source)


    def look(self) -> None:  #245 (line in Coconut source)
        """Read whatever's there already, for notifications, which can come at any time."""  #246 (line in Coconut source)
        while _is_ready(self._open().sock, False, 0) and not self.busy:  #247 (line in Coconut source)
            self._fill()  #248 (line in Coconut source)
            self._asides()  #249 (line in Coconut source)


    def _asides(self) -> None:  #251 (line in Coconut source)
        while self._peek() is not None:  #252 (line in Coconut source)
            self._aside(*self._next())  #253 (line in Coconut source)


    def _aside(self, kind: bytes, body: bytes) -> None:  #255 (line in Coconut source)
        if kind in _ASIDES:  #256 (line in Coconut source)
            _ASIDES[kind](self, body)  #257 (line in Coconut source)
        elif kind == b"E":  #258 (line in Coconut source)
            # (such as when the server is being shut down)
            self.error = shown_error(_diagnostics(body)).encode()  # NOQA (a connection's state)  #260 (line in Coconut source)


    def wait(self) -> None:  #262 (line in Coconut source)
        """Wait until something arrives, or another thread has noted a notification that did."""  #263 (line in Coconut source)
        sock = self._open().sock  #264 (line in Coconut source)
        while not (  #265 (line in Coconut source)
            self.notifications  #266 (line in Coconut source)
            or self.link is None  #267 (line in Coconut source)
            or (hasattr)(sock, "pending") and sock.pending()  #268 (line in Coconut source)
            or _is_ready(sock, False, 0.05)):  #269 (line in Coconut source)
            _interruptible_point()  #271 (line in Coconut source)

    # Starting and ending:


    def log_in(self) -> None:  #275 (line in Coconut source)
        self.send(_startup(self.options))  #276 (line in Coconut source)
        self._authenticate(None)  #277 (line in Coconut source)
        self._until_ready()  #278 (line in Coconut source)


    def _password(self) -> str:  #280 (line in Coconut source)
        password = (saved_password(  #281 (line in Coconut source)
            self.options, *self.address) if  #282 (line in Coconut source)
            (__coconut_none_coalesce_0__ := self.options.get("password")) is None else __coconut_none_coalesce_0__)  #281 (line in Coconut source)
        if password is None:  #284 (line in Coconut source)
            raise AuthenticationError("the server asks for a password, and there's none")  #285 (line in Coconut source)
        return password  #286 (line in Coconut source)


    @_coconut_tco  #288 (line in Coconut source)
    def _authenticate(self, scram: _coconut.typing.Optional[(_coconut.typing.Tuple[Scram, bytes])]) -> None:  #288 (line in Coconut source)
        while True:  #288 (line in Coconut source)
            kind, body = self.receive()  #289 (line in Coconut source)
            if kind == b"E":  #290 (line in Coconut source)
                diagnostics = _diagnostics(body)  #291 (line in Coconut source)
                raise LibPQError(shown_error(diagnostics), diagnostics)  #292 (line in Coconut source)
            if kind != b"R":  #293 (line in Coconut source)
                raise AuthenticationError(  #294 (line in Coconut source)
                    f"the server's answer isn't PostgreSQL's: {kind + body[:40]!r}")  #295 (line in Coconut source)
            (wanted,), said = _INT32.unpack_from(body), body[4:]  #297 (line in Coconut source)
            if wanted == 0:  #298 (line in Coconut source)
                return None  #299 (line in Coconut source)
            _coconut_tre_method_0 = self._authenticate  #300 (line in Coconut source)
            try:  #300 (line in Coconut source)
                _coconut_tre_check_0 = _coconut_tre_method_0.__func__ is _coconut_recursive_func_2 and _coconut_tre_method_0.__self__ is self  # type: ignore[attr-defined, union-attr, unused-ignore]  #300 (line in Coconut source)
            except (_coconut.NameError, _coconut.AttributeError):  #300 (line in Coconut source)
                _coconut_tre_check_0 = False  #300 (line in Coconut source)
            if not TYPE_CHECKING and _coconut_tre_check_0:  #300 (line in Coconut source)
                (scram,) = (self._answered(wanted, said, scram),)  #300 (line in Coconut source)
                continue  #300 (line in Coconut source)
            else:  #300 (line in Coconut source)
                return _coconut_tail_call_of(_coconut_tre_method_0)(self._answered(wanted, said, scram))  #300 (line in Coconut source)
            return None  #288 (line in Coconut source)

    if not TYPE_CHECKING:  #288 (line in Coconut source)
        global _coconut_recursive_func_2  #288 (line in Coconut source)
        _coconut_recursive_func_2 = _authenticate  #288 (line in Coconut source)


    def _answered(  #302 (line in Coconut source)
        self,  #303 (line in Coconut source)
        wanted: int,  #304 (line in Coconut source)
        said: bytes,  #305 (line in Coconut source)
        scram: _coconut.typing.Optional[(_coconut.typing.Tuple[Scram, bytes])]) -> _coconut.typing.Optional[(_coconut.typing.Tuple[Scram, bytes])]:  #306 (line in Coconut source)
        """Answer what the server wants to know, resulting in the state of a longer conversation."""  #308 (line in Coconut source)
        _coconut_case_match_to_0 = (wanted, scram)  #309 (line in Coconut source)
        _coconut_case_match_check_0 = False  # type: _coconut.bool  #310 (line in Coconut source)
        if not TYPE_CHECKING:  #310 (line in Coconut source)
            _coconut_case_fact_0 = _coconut.len(_coconut_case_match_to_0) if (_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_case_match_to_0, "ndim", 1) != 0)) else -1  #310 (line in Coconut source)
        if TYPE_CHECKING or _coconut_case_fact_0 == 2:  #310 (line in Coconut source)
            if TYPE_CHECKING:  #310 (line in Coconut source)
                _coconut_case_match_to_0_orig = _coconut_case_match_to_0  #310 (line in Coconut source)
                _coconut.must_not_be_text(_coconut.matched_text((_coconut_case_match_to_0,)))  #310 (line in Coconut source)
            if ((_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_case_match_to_0, "ndim", 1) != 0))) and (_coconut.len(_coconut_case_match_to_0) == 2) and (_coconut_case_match_to_0[0] == 3):  #310 (line in Coconut source)
                _coconut_case_match_check_0 = True  #310 (line in Coconut source)
            if _coconut_case_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list)) and _coconut.isinstance(_coconut_case_match_to_0, _coconut.str_like_types)):  #310 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case (3, _)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #310 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #310 (line in Coconut source)
            if TYPE_CHECKING:  #310 (line in Coconut source)
                assert wanted is not None  #310 (line in Coconut source)
            self.send(packet(b"p", text(self._password().encode())))  #311 (line in Coconut source)
        else:  #312 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_0 == 2:  #312 (line in Coconut source)
                if TYPE_CHECKING:  #312 (line in Coconut source)
                    _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #312 (line in Coconut source)
                    assert wanted not in (3,)  #312 (line in Coconut source)
                    _coconut.must_not_be_text(_coconut.matched_text((_coconut_case_match_to_0,)))  #312 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_case_match_to_0, "ndim", 1) != 0))) and (_coconut.len(_coconut_case_match_to_0) == 2) and (_coconut_case_match_to_0[0] == 5):  #312 (line in Coconut source)
                    _coconut_case_match_check_0 = True  #312 (line in Coconut source)
                if _coconut_case_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list)) and _coconut.isinstance(_coconut_case_match_to_0, _coconut.str_like_types)):  #312 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case (5, _)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #312 (line in Coconut source)
            if _coconut_case_match_check_0 is True:  #312 (line in Coconut source)
                if TYPE_CHECKING:  #312 (line in Coconut source)
                    assert (wanted is not None) and wanted not in (3,)  #312 (line in Coconut source)
                user = self.options["user"].encode()  #313 (line in Coconut source)
                self.send(  #314 (line in Coconut source)
                    packet(  #315 (line in Coconut source)
                        b"p", text(md5_password(user, self._password().encode(), said))))  #316 (line in Coconut source)
            else:  #319 (line in Coconut source)
                if TYPE_CHECKING or _coconut_case_fact_0 == 2:  #319 (line in Coconut source)
                    if TYPE_CHECKING:  #319 (line in Coconut source)
                        _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #319 (line in Coconut source)
                        _coconut.must_not_be_text(_coconut.matched_text((_coconut_case_match_to_0,)))  #319 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_case_match_to_0, "ndim", 1) != 0))) and (_coconut.len(_coconut_case_match_to_0) == 2) and (_coconut_case_match_to_0[0] == 10):  #319 (line in Coconut source)
                        _coconut_case_match_check_0 = True  #319 (line in Coconut source)
                    if _coconut_case_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list)) and _coconut.isinstance(_coconut_case_match_to_0, _coconut.str_like_types)):  #319 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case (10, _)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #319 (line in Coconut source)
                if _coconut_case_match_check_0 is True:  #319 (line in Coconut source)
                    if b"SCRAM-SHA-256" not in said.split(b"\0"):  #320 (line in Coconut source)
                        raise AuthenticationError(  #321 (line in Coconut source)
                            f"only knows ways to log in that aren't supported: {said!r}")  #322 (line in Coconut source)
                    started = Scram.new(self._password())  #324 (line in Coconut source)
                    self.send(packet(  #325 (line in Coconut source)
                        b"p",  #326 (line in Coconut source)
                        text(b"SCRAM-SHA-256") + _INT32.pack(  #327 (line in Coconut source)
                            len(started.first)  #328 (line in Coconut source)
                        ) + started.first))  #329 (line in Coconut source)
                    return (started, b"")  #331 (line in Coconut source)
                if _coconut_case_match_check_0 is False:  #332 (line in Coconut source)
                    if TYPE_CHECKING or _coconut_case_fact_0 == 2:  #332 (line in Coconut source)
                        if TYPE_CHECKING:  #332 (line in Coconut source)
                            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #332 (line in Coconut source)
                            _coconut.must_not_be_text(_coconut.matched_text((_coconut_case_match_to_0,)))  #332 (line in Coconut source)
                            _coconut_match_set_name_conversation = _coconut.unmatched  #332 (line in Coconut source)
                            conversation = _coconut.unmatched  #332 (line in Coconut source)
                        if ((_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_case_match_to_0, "ndim", 1) != 0))) and (_coconut.len(_coconut_case_match_to_0) == 2) and (_coconut_case_match_to_0[0] == 11):  #332 (line in Coconut source)
                            _coconut_match_temp_0 = _coconut_case_match_to_0[1]  #332 (line in Coconut source)
                            if ((_coconut.isinstance(_coconut_match_temp_0, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_0, _coconut.list) or _coconut.isinstance(_coconut_match_temp_0, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_0, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_0) == 2):  #332 (line in Coconut source)
                                _coconut_match_set_name_conversation = _coconut_match_temp_0[0]  #332 (line in Coconut source)
                                _coconut_case_match_check_0 = True  #332 (line in Coconut source)
                        if _coconut_case_match_check_0:  #332 (line in Coconut source)
                            conversation = _coconut_match_set_name_conversation  #332 (line in Coconut source)
                        if _coconut_case_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list)) and _coconut.isinstance(_coconut_case_match_to_0, _coconut.str_like_types) or not (_coconut.isinstance(_coconut_match_temp_0, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_0, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_0, _coconut.str_like_types)):  #332 (line in Coconut source)
                            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case (11, (conversation, _))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #332 (line in Coconut source)
                    if _coconut_case_match_check_0 is True:  #332 (line in Coconut source)
                        proof, expected = conversation.answer(said)  #333 (line in Coconut source)
                        self.send(packet(b"p", proof))  #334 (line in Coconut source)
                        return (conversation, expected)  #335 (line in Coconut source)
                if _coconut_case_match_check_0 is False:  #336 (line in Coconut source)
                    if TYPE_CHECKING or _coconut_case_fact_0 == 2:  #336 (line in Coconut source)
                        if TYPE_CHECKING:  #336 (line in Coconut source)
                            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #336 (line in Coconut source)
                            assert wanted not in (5, 10)  #336 (line in Coconut source)
                            _coconut.must_not_be_text(_coconut.matched_text((_coconut_case_match_to_0,)))  #336 (line in Coconut source)
                            _coconut_match_set_name_right = _coconut.unmatched  #336 (line in Coconut source)
                            right = _coconut.unmatched  #336 (line in Coconut source)
                        if ((_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_case_match_to_0, "ndim", 1) != 0))) and (_coconut.len(_coconut_case_match_to_0) == 2) and (_coconut_case_match_to_0[0] == 12):  #336 (line in Coconut source)
                            _coconut_match_temp_1 = _coconut_case_match_to_0[1]  #336 (line in Coconut source)
                            if ((_coconut.isinstance(_coconut_match_temp_1, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_1, _coconut.list) or _coconut.isinstance(_coconut_match_temp_1, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_1, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_1) == 2):  #336 (line in Coconut source)
                                _coconut_match_set_name_right = _coconut_match_temp_1[1]  #336 (line in Coconut source)
                                _coconut_case_match_check_0 = True  #336 (line in Coconut source)
                        if _coconut_case_match_check_0:  #336 (line in Coconut source)
                            right = _coconut_match_set_name_right  #336 (line in Coconut source)
                        if _coconut_case_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list)) and _coconut.isinstance(_coconut_case_match_to_0, _coconut.str_like_types) or not (_coconut.isinstance(_coconut_match_temp_1, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_1, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_1, _coconut.str_like_types)):  #336 (line in Coconut source)
                            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case (12, (_, right))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #336 (line in Coconut source)
                    if _coconut_case_match_check_0 is True:  #336 (line in Coconut source)
                        if TYPE_CHECKING:  #336 (line in Coconut source)
                            assert ((wanted is not None) and wanted not in (3, 5, 10)) and (scram is not None)  #336 (line in Coconut source)
                        if said != right or not right:  #337 (line in Coconut source)
                            raise AuthenticationError("the server doesn't know the password")  #338 (line in Coconut source)
                    else:  #339 (line in Coconut source)
                        raise AuthenticationError(  #340 (line in Coconut source)
                            f"the server wants a way to log in that isn't supported ({wanted})")  #341 (line in Coconut source)
        return None  #343 (line in Coconut source)


    @_coconut_tco  #345 (line in Coconut source)
    def _until_ready(self) -> None:  #345 (line in Coconut source)
        while True:  #345 (line in Coconut source)
            kind, body = self.receive()  #346 (line in Coconut source)
            _coconut_case_match_to_1 = kind  #347 (line in Coconut source)
            _coconut_case_match_check_1 = False  # type: _coconut.bool  #348 (line in Coconut source)
            if TYPE_CHECKING:  #348 (line in Coconut source)
                _coconut_case_match_to_1_orig = _coconut_case_match_to_1  #348 (line in Coconut source)
            if _coconut_case_match_to_1 == b"K":  #348 (line in Coconut source)
                _coconut_case_match_check_1 = True  #348 (line in Coconut source)
            if _coconut_case_match_check_1 is True:  #348 (line in Coconut source)
                self.process = _INT32.unpack_from(body)[0]  # NOQA (a connection's state)  #349 (line in Coconut source)
                self.secret = body[4:]  # NOQA (a connection's state)  #350 (line in Coconut source)
            if _coconut_case_match_check_1 is False:  #351 (line in Coconut source)
                if TYPE_CHECKING:  #351 (line in Coconut source)
                    _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #351 (line in Coconut source)
                if _coconut_case_match_to_1 == b"Z":  #351 (line in Coconut source)
                    _coconut_case_match_check_1 = True  #351 (line in Coconut source)
                if _coconut_case_match_check_1 is True:  #351 (line in Coconut source)
                    self._ready(body)  #352 (line in Coconut source)
                    return None  #353 (line in Coconut source)
            if _coconut_case_match_check_1 is False:  #354 (line in Coconut source)
                if TYPE_CHECKING:  #354 (line in Coconut source)
                    _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #354 (line in Coconut source)
                if _coconut_case_match_to_1 == b"E":  #354 (line in Coconut source)
                    _coconut_case_match_check_1 = True  #354 (line in Coconut source)
                if _coconut_case_match_check_1 is True:  #354 (line in Coconut source)
                    diagnostics = _diagnostics(body)  #355 (line in Coconut source)
                    raise LibPQError(shown_error(diagnostics), diagnostics)  #356 (line in Coconut source)
            if _coconut_case_match_check_1 is False:  #357 (line in Coconut source)
                pass  #358 (line in Coconut source)
            _coconut_tre_method_0 = self._until_ready  #359 (line in Coconut source)
            try:  #359 (line in Coconut source)
                _coconut_tre_check_0 = _coconut_tre_method_0.__func__ is _coconut_recursive_func_3 and _coconut_tre_method_0.__self__ is self  # type: ignore[attr-defined, union-attr, unused-ignore]  #359 (line in Coconut source)
            except (_coconut.NameError, _coconut.AttributeError):  #359 (line in Coconut source)
                _coconut_tre_check_0 = False  #359 (line in Coconut source)
            if not TYPE_CHECKING and _coconut_tre_check_0:  #359 (line in Coconut source)
                continue  #359 (line in Coconut source)
            else:  #359 (line in Coconut source)
                return _coconut_tail_call_of(_coconut_tre_method_0)()  #359 (line in Coconut source)
            return None  #345 (line in Coconut source)

    if not TYPE_CHECKING:  #345 (line in Coconut source)
        global _coconut_recursive_func_3  #345 (line in Coconut source)
        _coconut_recursive_func_3 = _until_ready  #345 (line in Coconut source)


    def _ready(self, body: bytes) -> None:  #361 (line in Coconut source)
        self.transaction = body  # NOQA (a connection's state)  #362 (line in Coconut source)
        self.busy = False  # NOQA (a connection's state)  #363 (line in Coconut source)
        self.copying = None  # NOQA (a connection's state)  #364 (line in Coconut source)


    def close(self) -> None:  #366 (line in Coconut source)
        link = self.link  #367 (line in Coconut source)
        self.link = None  # NOQA (a connection's state)  #368 (line in Coconut source)
        if link is not None:  #369 (line in Coconut source)
            try:  #370 (line in Coconut source)
                link.set_timeout(1)  #371 (line in Coconut source)
                link.send(packet(b"X", b""))  #372 (line in Coconut source)
            except (OSError, ValueError):  #373 (line in Coconut source)
                pass  #374 (line in Coconut source)
            finally:  #375 (line in Coconut source)
                link.close()  #376 (line in Coconut source)

    # Queries:


    @_coconut_tco  #380 (line in Coconut source)
    def _results(self, last: _coconut.typing.Optional[Result]) -> Result:  #380 (line in Coconut source)
        """The last of the results up to when the server is ready again (or wants to copy something)."""  #381 (line in Coconut source)
        while True:  #380 (line in Coconut source)
            kind, body = self.receive()  #382 (line in Coconut source)
            _coconut_case_match_to_2 = kind  #383 (line in Coconut source)
            _coconut_case_match_check_2 = False  # type: _coconut.bool  #384 (line in Coconut source)
            if TYPE_CHECKING:  #384 (line in Coconut source)
                _coconut_case_match_to_2_orig = _coconut_case_match_to_2  #384 (line in Coconut source)
            if _coconut_case_match_to_2 == b"Z":  #384 (line in Coconut source)
                _coconut_case_match_check_2 = True  #384 (line in Coconut source)
            if _coconut_case_match_check_2 is True:  #384 (line in Coconut source)
                self._ready(body)  #385 (line in Coconut source)
                if last is None:  #386 (line in Coconut source)
                    return _coconut_tail_call_of(Result)(BadResponse())  #386 (line in Coconut source)
                return last  #386 (line in Coconut source)
            if _coconut_case_match_check_2 is False:  #387 (line in Coconut source)
                if TYPE_CHECKING:  #387 (line in Coconut source)
                    _coconut_case_match_to_2 = _coconut_case_match_to_2_orig  #387 (line in Coconut source)
                if _coconut_case_match_to_2 == b"T":  #387 (line in Coconut source)
                    _coconut_case_match_check_2 = True  #387 (line in Coconut source)
                if _coconut_case_match_check_2 is True:  #387 (line in Coconut source)
                    _coconut_tre_method_0 = self._results  #388 (line in Coconut source)
                    try:  #388 (line in Coconut source)
                        _coconut_tre_check_0 = _coconut_tre_method_0.__func__ is _coconut_recursive_func_4 and _coconut_tre_method_0.__self__ is self  # type: ignore[attr-defined, union-attr, unused-ignore]  #388 (line in Coconut source)
                    except (_coconut.NameError, _coconut.AttributeError):  #388 (line in Coconut source)
                        _coconut_tre_check_0 = False  #388 (line in Coconut source)
                    if not TYPE_CHECKING and _coconut_tre_check_0:  #388 (line in Coconut source)
                        (last,) = (Result(  #388 (line in Coconut source)
                            TuplesOk(),  #389 (line in Coconut source)
                            columns=_columns(body),  #390 (line in Coconut source)
                            rows=T.cast(  #391 (line in Coconut source)
                                T.List[Row],  #392 (line in Coconut source)
                                [*takewhile((_coconut_complex_partial(_coconut.operator.is_not, {1: None}, 2, ())), map(self._row, count())),]),  #393 (line in Coconut source)
                            paramTypes=() if last is None else last.paramTypes),)  #395 (line in Coconut source)
                        continue  #388 (line in Coconut source)
                    else:  #388 (line in Coconut source)
                        return _coconut_tail_call_of(_coconut_tre_method_0)(Result(  #388 (line in Coconut source)
                            TuplesOk(),  #389 (line in Coconut source)
                            columns=_columns(body),  #390 (line in Coconut source)
                            rows=T.cast(  #391 (line in Coconut source)
                                T.List[Row],  #392 (line in Coconut source)
                                [*takewhile((_coconut_complex_partial(_coconut.operator.is_not, {1: None}, 2, ())), map(self._row, count())),]),  #393 (line in Coconut source)
                            paramTypes=() if last is None else last.paramTypes))  #395 (line in Coconut source)

            if _coconut_case_match_check_2 is False:  #397 (line in Coconut source)
                if TYPE_CHECKING:  #397 (line in Coconut source)
                    _coconut_case_match_to_2 = _coconut_case_match_to_2_orig  #397 (line in Coconut source)
                if _coconut_case_match_to_2 == b"C":  #397 (line in Coconut source)
                    _coconut_case_match_check_2 = True  #397 (line in Coconut source)
                if _coconut_case_match_check_2 is True:  #397 (line in Coconut source)
                    tag = body[:-1]  #398 (line in Coconut source)
                    # (after rows, it's theirs)
                    _coconut_tre_method_0 = self._results  #400 (line in Coconut source)
                    try:  #400 (line in Coconut source)
                        _coconut_tre_check_0 = _coconut_tre_method_0.__func__ is _coconut_recursive_func_4 and _coconut_tre_method_0.__self__ is self  # type: ignore[attr-defined, union-attr, unused-ignore]  #400 (line in Coconut source)
                    except (_coconut.NameError, _coconut.AttributeError):  #401 (line in Coconut source)
                        _coconut_tre_check_0 = False  #401 (line in Coconut source)
                    if not TYPE_CHECKING and _coconut_tre_check_0:  #401 (line in Coconut source)
                        (last,) = (last._replace(commandTag=tag)  #401 (line in Coconut source)
                            if last is not None  #402 (line in Coconut source)
                            and last.commandTag == b""  #403 (line in Coconut source)
                            and last.status == TuplesOk()  #404 (line in Coconut source)
                            else Result(CommandOk(), tag),)  #405 (line in Coconut source)
                        continue  #401 (line in Coconut source)
                    else:  #401 (line in Coconut source)
                        return _coconut_tail_call_of(_coconut_tre_method_0)(last._replace(commandTag=tag)  #401 (line in Coconut source)
                            if last is not None  #402 (line in Coconut source)
                            and last.commandTag == b""  #403 (line in Coconut source)
                            and last.status == TuplesOk()  #404 (line in Coconut source)
                            else Result(CommandOk(), tag))  #405 (line in Coconut source)

            if _coconut_case_match_check_2 is False:  #407 (line in Coconut source)
                if TYPE_CHECKING:  #407 (line in Coconut source)
                    _coconut_case_match_to_2 = _coconut_case_match_to_2_orig  #407 (line in Coconut source)
                if _coconut_case_match_to_2 == b"1":  #407 (line in Coconut source)
                    _coconut_case_match_check_2 = True  #407 (line in Coconut source)
                if _coconut_case_match_check_2 is True:  #407 (line in Coconut source)
                    _coconut_tre_method_0 = self._results  #408 (line in Coconut source)
                    try:  #408 (line in Coconut source)
                        _coconut_tre_check_0 = _coconut_tre_method_0.__func__ is _coconut_recursive_func_4 and _coconut_tre_method_0.__self__ is self  # type: ignore[attr-defined, union-attr, unused-ignore]  #408 (line in Coconut source)
                    except (_coconut.NameError, _coconut.AttributeError):  #408 (line in Coconut source)
                        _coconut_tre_check_0 = False  #408 (line in Coconut source)
                    if not TYPE_CHECKING and _coconut_tre_check_0:  #408 (line in Coconut source)
                        (last,) = (Result(CommandOk()),)  #408 (line in Coconut source)
                        continue  #408 (line in Coconut source)
                    else:  #408 (line in Coconut source)
                        return _coconut_tail_call_of(_coconut_tre_method_0)(Result(CommandOk()))  #408 (line in Coconut source)

            if _coconut_case_match_check_2 is False:  #409 (line in Coconut source)
                if TYPE_CHECKING:  #409 (line in Coconut source)
                    _coconut_case_match_to_2 = _coconut_case_match_to_2_orig  #409 (line in Coconut source)
                if _coconut_case_match_to_2 == b"I":  #409 (line in Coconut source)
                    _coconut_case_match_check_2 = True  #409 (line in Coconut source)
                if _coconut_case_match_check_2 is True:  #409 (line in Coconut source)
                    _coconut_tre_method_0 = self._results  #410 (line in Coconut source)
                    try:  #410 (line in Coconut source)
                        _coconut_tre_check_0 = _coconut_tre_method_0.__func__ is _coconut_recursive_func_4 and _coconut_tre_method_0.__self__ is self  # type: ignore[attr-defined, union-attr, unused-ignore]  #410 (line in Coconut source)
                    except (_coconut.NameError, _coconut.AttributeError):  #410 (line in Coconut source)
                        _coconut_tre_check_0 = False  #410 (line in Coconut source)
                    if not TYPE_CHECKING and _coconut_tre_check_0:  #410 (line in Coconut source)
                        (last,) = (Result(EmptyQuery()),)  #410 (line in Coconut source)
                        continue  #410 (line in Coconut source)
                    else:  #410 (line in Coconut source)
                        return _coconut_tail_call_of(_coconut_tre_method_0)(Result(EmptyQuery()))  #410 (line in Coconut source)

            if _coconut_case_match_check_2 is False:  #411 (line in Coconut source)
                if TYPE_CHECKING:  #411 (line in Coconut source)
                    _coconut_case_match_to_2 = _coconut_case_match_to_2_orig  #411 (line in Coconut source)
                if _coconut_case_match_to_2 == b"E":  #411 (line in Coconut source)
                    _coconut_case_match_check_2 = True  #411 (line in Coconut source)
                if _coconut_case_match_check_2 is True:  #411 (line in Coconut source)
                    diagnostics = _diagnostics(body)  #412 (line in Coconut source)
                    self.error = shown_error(diagnostics).encode()  # NOQA (a connection's state)  #413 (line in Coconut source)
                    # (after some errors, there's nothing more)
                    if self._is_over(diagnostics):  #415 (line in Coconut source)
                        return _coconut_tail_call_of(Result)(FatalError(), diagnostics=diagnostics)  #415 (line in Coconut source)
                    _coconut_tre_method_0 = self._results  #415 (line in Coconut source)
                    try:  #415 (line in Coconut source)
                        _coconut_tre_check_0 = _coconut_tre_method_0.__func__ is _coconut_recursive_func_4 and _coconut_tre_method_0.__self__ is self  # type: ignore[attr-defined, union-attr, unused-ignore]  #415 (line in Coconut source)
                    except (_coconut.NameError, _coconut.AttributeError):  #416 (line in Coconut source)
                        _coconut_tre_check_0 = False  #416 (line in Coconut source)
                    if not TYPE_CHECKING and _coconut_tre_check_0:  #416 (line in Coconut source)
                        (last,) = (Result(FatalError(), diagnostics=diagnostics),)  #416 (line in Coconut source)
                        continue  #416 (line in Coconut source)
                    else:  #416 (line in Coconut source)
                        return _coconut_tail_call_of(_coconut_tre_method_0)(Result(FatalError(), diagnostics=diagnostics))  #416 (line in Coconut source)

            if _coconut_case_match_check_2 is False:  #418 (line in Coconut source)
                if TYPE_CHECKING:  #418 (line in Coconut source)
                    _coconut_case_match_to_2 = _coconut_case_match_to_2_orig  #418 (line in Coconut source)
                if _coconut_case_match_to_2 == b"G":  #418 (line in Coconut source)
                    _coconut_case_match_check_2 = True  #418 (line in Coconut source)
                if _coconut_case_match_check_2 is True:  #418 (line in Coconut source)
                    self.copying = "in"  # NOQA (a connection's state)  #419 (line in Coconut source)
                    return _coconut_tail_call_of(Result)(CopyIn())  #420 (line in Coconut source)
            if _coconut_case_match_check_2 is False:  #421 (line in Coconut source)
                if TYPE_CHECKING:  #421 (line in Coconut source)
                    _coconut_case_match_to_2 = _coconut_case_match_to_2_orig  #421 (line in Coconut source)
                if _coconut_case_match_to_2 == b"H":  #421 (line in Coconut source)
                    _coconut_case_match_check_2 = True  #421 (line in Coconut source)
                if _coconut_case_match_check_2 is True:  #421 (line in Coconut source)
                    self.copying = "out"  # NOQA (a connection's state)  #422 (line in Coconut source)
                    return _coconut_tail_call_of(Result)(CopyOut())  #423 (line in Coconut source)
            if _coconut_case_match_check_2 is False:  #424 (line in Coconut source)
                if TYPE_CHECKING:  #424 (line in Coconut source)
                    _coconut_case_match_to_2 = _coconut_case_match_to_2_orig  #424 (line in Coconut source)
                if _coconut_case_match_to_2 == b"t":  #424 (line in Coconut source)
                    _coconut_case_match_check_2 = True  #424 (line in Coconut source)
                if _coconut_case_match_check_2 is True:  #424 (line in Coconut source)
                    (number,) = _COUNT.unpack_from(body)  #425 (line in Coconut source)
                    types = _struct.unpack_from(f">{number}I", body, 2)  #426 (line in Coconut source)
                    _coconut_tre_method_0 = self._results  #427 (line in Coconut source)
                    try:  #427 (line in Coconut source)
                        _coconut_tre_check_0 = _coconut_tre_method_0.__func__ is _coconut_recursive_func_4 and _coconut_tre_method_0.__self__ is self  # type: ignore[attr-defined, union-attr, unused-ignore]  #427 (line in Coconut source)
                    except (_coconut.NameError, _coconut.AttributeError):  #427 (line in Coconut source)
                        _coconut_tre_check_0 = False  #427 (line in Coconut source)
                    if not TYPE_CHECKING and _coconut_tre_check_0:  #427 (line in Coconut source)
                        (last,) = (Result(CommandOk(), paramTypes=types),)  #427 (line in Coconut source)
                        continue  #427 (line in Coconut source)
                    else:  #427 (line in Coconut source)
                        return _coconut_tail_call_of(_coconut_tre_method_0)(Result(CommandOk(), paramTypes=types))  #427 (line in Coconut source)

            if _coconut_case_match_check_2 is False:  #428 (line in Coconut source)
                _coconut_tre_method_0 = self._results  #429 (line in Coconut source)
                try:  #429 (line in Coconut source)
                    _coconut_tre_check_0 = _coconut_tre_method_0.__func__ is _coconut_recursive_func_4 and _coconut_tre_method_0.__self__ is self  # type: ignore[attr-defined, union-attr, unused-ignore]  #429 (line in Coconut source)
                except (_coconut.NameError, _coconut.AttributeError):  #429 (line in Coconut source)
                    _coconut_tre_check_0 = False  #429 (line in Coconut source)
                if not TYPE_CHECKING and _coconut_tre_check_0:  #429 (line in Coconut source)
                    continue  #429 (line in Coconut source)
                else:  #429 (line in Coconut source)
                    return _coconut_tail_call_of(_coconut_tre_method_0)(last)  #429 (line in Coconut source)

            return None  #380 (line in Coconut source)
    if not TYPE_CHECKING:  #380 (line in Coconut source)
        global _coconut_recursive_func_4  #380 (line in Coconut source)
        _coconut_recursive_func_4 = _results  #380 (line in Coconut source)


    def _is_over(self, diagnostics: Diagnostics) -> bool:  #431 (line in Coconut source)
        if diagnostics.get(b"V", diagnostics.get(b"S")) not in (b"FATAL", b"PANIC"):  #432 (line in Coconut source)
            return False  #433 (line in Coconut source)
        self.close()  #434 (line in Coconut source)
        return True  #435 (line in Coconut source)


    @_coconut_tco  #437 (line in Coconut source)
    def _row(self, _: int) -> _coconut.typing.Optional[Row]:  #437 (line in Coconut source)
        """The next row, if that's what's next."""  #438 (line in Coconut source)
        kind, body = self.receive()  #439 (line in Coconut source)
        if kind == b"D":  #440 (line in Coconut source)
            return _coconut_tail_call_of(_row)(body)  #441 (line in Coconut source)
        self.at -= len(body) + 5  # NOQA (a connection's state)  #442 (line in Coconut source)
        return None  #443 (line in Coconut source)


    @_coconut_tco  #445 (line in Coconut source)
    def ask(self, messages: bytes) -> Result:  #445 (line in Coconut source)
        """Send something that's answered with results."""  #446 (line in Coconut source)
        self.settle()  #447 (line in Coconut source)
        self.busy = True  # NOQA (a connection's state)  #448 (line in Coconut source)
        self.error = b""  # NOQA (a connection's state)  #449 (line in Coconut source)
        self.send(messages)  #450 (line in Coconut source)
        return _coconut_tail_call_of(self._results)(None)  #451 (line in Coconut source)


    @_coconut_tco  #453 (line in Coconut source)
    def results(self) -> Result:  #453 (line in Coconut source)
        return _coconut_tail_call_of(self._results)(None)  #453 (line in Coconut source)


    @_coconut_tco  #455 (line in Coconut source)
    def ask_each(self, messages: bytes) -> (_coconut.typing.Tuple[T.List[Result], int]):  #455 (line in Coconut source)
        """
        Send queries together (with one sync, after the last), resulting in
        the result of each one, up to the first that fails, and how many
        statements were prepared.
        """  #460 (line in Coconut source)
        self.settle()  #461 (line in Coconut source)
        self.busy = True  # NOQA (a connection's state)  #462 (line in Coconut source)
        self.error = b""  # NOQA (a connection's state)  #463 (line in Coconut source)
        self._send_while_receiving(memoryview(messages))  #464 (line in Coconut source)
        return _coconut_tail_call_of(self._each_result)([], 0, None)  #465 (line in Coconut source)


    @_coconut_tco  #467 (line in Coconut source)
    def _send_while_receiving(self, messages: memoryview) -> None:  #467 (line in Coconut source)
        """Send a lot, without waiting for a server that's waiting to send its answers first."""  #468 (line in Coconut source)
        if not messages:  #469 (line in Coconut source)
            return None  #470 (line in Coconut source)
        link = self._open()  #471 (line in Coconut source)
        try:  #472 (line in Coconut source)
            link.is_sent_given_up = self._took_waiting  # NOQA (a connection's state)  #473 (line in Coconut source)
            self._until_writable()  #474 (line in Coconut source)
            sent = link._send_some(messages)  #475 (line in Coconut source)
        except OSError as err:  #476 (line in Coconut source)
            raise self._lost(err) from err  #477 (line in Coconut source)
        except BaseException:  #478 (line in Coconut source)
            self.close()  #479 (line in Coconut source)
            raise  #480 (line in Coconut source)
        finally:  #481 (line in Coconut source)
            link.is_sent_given_up = lambda: False  # NOQA (a connection's state)  #482 (line in Coconut source)
        return _coconut_tail_call_of(self._send_while_receiving)(messages[sent:])  #483 (line in Coconut source)


    @_coconut_tco  #485 (line in Coconut source)
    def _until_writable(self) -> None:  #485 (line in Coconut source)
        """Take in whatever arrives until something can be sent."""  #486 (line in Coconut source)
        while True:  #485 (line in Coconut source)
            readable, writable = ready_ways(self._open().sock, 0.05)  #487 (line in Coconut source)
            if readable:  #488 (line in Coconut source)
                self._fill()  #489 (line in Coconut source)
            if writable:  #490 (line in Coconut source)
                return None  #491 (line in Coconut source)
            _interruptible_point()  #492 (line in Coconut source)
            _coconut_tre_method_0 = self._until_writable  #493 (line in Coconut source)
            try:  #493 (line in Coconut source)
                _coconut_tre_check_0 = _coconut_tre_method_0.__func__ is _coconut_recursive_func_5 and _coconut_tre_method_0.__self__ is self  # type: ignore[attr-defined, union-attr, unused-ignore]  #493 (line in Coconut source)
            except (_coconut.NameError, _coconut.AttributeError):  #493 (line in Coconut source)
                _coconut_tre_check_0 = False  #493 (line in Coconut source)
            if not TYPE_CHECKING and _coconut_tre_check_0:  #493 (line in Coconut source)
                continue  #493 (line in Coconut source)
            else:  #493 (line in Coconut source)
                return _coconut_tail_call_of(_coconut_tre_method_0)()  #493 (line in Coconut source)
            return None  #485 (line in Coconut source)

    if not TYPE_CHECKING:  #485 (line in Coconut source)
        global _coconut_recursive_func_5  #485 (line in Coconut source)
        _coconut_recursive_func_5 = _until_writable  #485 (line in Coconut source)


    def _took_waiting(self) -> bool:  #495 (line in Coconut source)
        """
        Take in what has arrived, also where only part of a TLS record could be
        sent; never a reason to give up.
        """  #499 (line in Coconut source)
        while _is_ready(self._open().sock, False, 0):  #500 (line in Coconut source)
            self._fill()  #501 (line in Coconut source)
        return False  #502 (line in Coconut source)


    @_coconut_tco  #504 (line in Coconut source)
    def _each_result(  #504 (line in Coconut source)
        self,  #505 (line in Coconut source)
        results: T.List[Result],  #506 (line in Coconut source)
        prepared: int,  #507 (line in Coconut source)
        last: _coconut.typing.Optional[Result]) -> (  #508 (line in Coconut source)
        _coconut.typing.Tuple[T.List[Result], int]):  #509 (line in Coconut source)
        """Each of the results, where last is one that isn't finished."""  #510 (line in Coconut source)
        while True:  #504 (line in Coconut source)
            kind, body = self.receive()  #511 (line in Coconut source)
            _coconut_case_match_to_3 = kind  #512 (line in Coconut source)
            _coconut_case_match_check_3 = False  # type: _coconut.bool  #513 (line in Coconut source)
            if TYPE_CHECKING:  #513 (line in Coconut source)
                _coconut_case_match_to_3_orig = _coconut_case_match_to_3  #513 (line in Coconut source)
            if _coconut_case_match_to_3 == b"Z":  #513 (line in Coconut source)
                _coconut_case_match_check_3 = True  #513 (line in Coconut source)
            if _coconut_case_match_check_3 is True:  #513 (line in Coconut source)
                self._ready(body)  #514 (line in Coconut source)
                return (results, prepared)  #515 (line in Coconut source)
            if _coconut_case_match_check_3 is False:  #516 (line in Coconut source)
                if TYPE_CHECKING:  #516 (line in Coconut source)
                    _coconut_case_match_to_3 = _coconut_case_match_to_3_orig  #516 (line in Coconut source)
                if _coconut_case_match_to_3 == b"1":  #516 (line in Coconut source)
                    _coconut_case_match_check_3 = True  #516 (line in Coconut source)
                if _coconut_case_match_check_3 is True:  #516 (line in Coconut source)
                    _coconut_tre_method_0 = self._each_result  #517 (line in Coconut source)
                    try:  #517 (line in Coconut source)
                        _coconut_tre_check_0 = _coconut_tre_method_0.__func__ is _coconut_recursive_func_6 and _coconut_tre_method_0.__self__ is self  # type: ignore[attr-defined, union-attr, unused-ignore]  #517 (line in Coconut source)
                    except (_coconut.NameError, _coconut.AttributeError):  #517 (line in Coconut source)
                        _coconut_tre_check_0 = False  #517 (line in Coconut source)
                    if not TYPE_CHECKING and _coconut_tre_check_0:  #517 (line in Coconut source)
                        (results, prepared, last,) = (results, prepared + 1, None,)  #517 (line in Coconut source)
                        continue  #517 (line in Coconut source)
                    else:  #517 (line in Coconut source)
                        return _coconut_tail_call_of(_coconut_tre_method_0)(results, prepared + 1, None)  #517 (line in Coconut source)

            if _coconut_case_match_check_3 is False:  #518 (line in Coconut source)
                if TYPE_CHECKING:  #518 (line in Coconut source)
                    _coconut_case_match_to_3 = _coconut_case_match_to_3_orig  #518 (line in Coconut source)
                if _coconut_case_match_to_3 == b"T":  #518 (line in Coconut source)
                    _coconut_case_match_check_3 = True  #518 (line in Coconut source)
                if _coconut_case_match_check_3 is True:  #518 (line in Coconut source)
                    rows = [*takewhile((_coconut_complex_partial(_coconut.operator.is_not, {1: None}, 2, ())), map(self._row, count())),]  #519 (line in Coconut source)
                    _coconut_tre_method_0 = self._each_result  #520 (line in Coconut source)
                    try:  #520 (line in Coconut source)
                        _coconut_tre_check_0 = _coconut_tre_method_0.__func__ is _coconut_recursive_func_6 and _coconut_tre_method_0.__self__ is self  # type: ignore[attr-defined, union-attr, unused-ignore]  #520 (line in Coconut source)
                    except (_coconut.NameError, _coconut.AttributeError):  #520 (line in Coconut source)
                        _coconut_tre_check_0 = False  #520 (line in Coconut source)
                    if not TYPE_CHECKING and _coconut_tre_check_0:  #520 (line in Coconut source)
                        (results, prepared, last,) = (results, prepared, Result(  #520 (line in Coconut source)
                            TuplesOk(), columns=_columns(body), rows=T.cast(T.List[Row], rows)),)  #521 (line in Coconut source)
                        continue  #520 (line in Coconut source)
                    else:  #520 (line in Coconut source)
                        return _coconut_tail_call_of(_coconut_tre_method_0)(results, prepared, Result(  #520 (line in Coconut source)
                            TuplesOk(), columns=_columns(body), rows=T.cast(T.List[Row], rows)))  #521 (line in Coconut source)

            if _coconut_case_match_check_3 is False:  #523 (line in Coconut source)
                if TYPE_CHECKING:  #523 (line in Coconut source)
                    _coconut_case_match_to_3 = _coconut_case_match_to_3_orig  #523 (line in Coconut source)
                if _coconut_case_match_to_3 == b"C":  #523 (line in Coconut source)
                    _coconut_case_match_check_3 = True  #523 (line in Coconut source)
                if _coconut_case_match_check_3 is True:  #523 (line in Coconut source)
                    done = (Result(CommandOk()) if last is None else last)  #524 (line in Coconut source)
                    results.append(done._replace(commandTag=body[:-1]))  # NOQA (what's arrived)  #525 (line in Coconut source)
                else:  #526 (line in Coconut source)
                    if TYPE_CHECKING:  #526 (line in Coconut source)
                        _coconut_case_match_to_3 = _coconut_case_match_to_3_orig  #526 (line in Coconut source)
                    if _coconut_case_match_to_3 == b"I":  #526 (line in Coconut source)
                        _coconut_case_match_check_3 = True  #526 (line in Coconut source)
                    if _coconut_case_match_check_3 is True:  #526 (line in Coconut source)
                        results.append(Result(EmptyQuery()))  # NOQA (what's arrived)  #527 (line in Coconut source)
                    else:  #528 (line in Coconut source)
                        if TYPE_CHECKING:  #528 (line in Coconut source)
                            _coconut_case_match_to_3 = _coconut_case_match_to_3_orig  #528 (line in Coconut source)
                        if _coconut_case_match_to_3 == b"E":  #528 (line in Coconut source)
                            _coconut_case_match_check_3 = True  #528 (line in Coconut source)
                        if _coconut_case_match_check_3 is True:  #528 (line in Coconut source)
                            diagnostics = _diagnostics(body)  #529 (line in Coconut source)
                            self.error = shown_error(diagnostics).encode()  # NOQA (a connection's state)  #530 (line in Coconut source)
                            results.append(Result(FatalError(), diagnostics=diagnostics))  # NOQA (what's arrived)  #531 (line in Coconut source)
                            if self._is_over(diagnostics):  #532 (line in Coconut source)
                                return (results, prepared)  #533 (line in Coconut source)
                        else:  #534 (line in Coconut source)
                            if TYPE_CHECKING:  #534 (line in Coconut source)
                                _coconut_case_match_to_3 = _coconut_case_match_to_3_orig  #534 (line in Coconut source)
                            if _coconut_case_match_to_3 == b"G":  #534 (line in Coconut source)
                                _coconut_case_match_check_3 = True  #534 (line in Coconut source)
                            if _coconut_case_match_check_3 is True:  #534 (line in Coconut source)
                                # (which makes it ignore the sync that it's already been sent)
                                self.send(  #536 (line in Coconut source)
                                    packet(b"f", text(b"COPY isn't supported here")) + packet(b"S", b""))  #537 (line in Coconut source)
                            else:  #539 (line in Coconut source)
                                pass  #540 (line in Coconut source)
            _coconut_tre_method_0 = self._each_result  #541 (line in Coconut source)
            try:  #541 (line in Coconut source)
                _coconut_tre_check_0 = _coconut_tre_method_0.__func__ is _coconut_recursive_func_6 and _coconut_tre_method_0.__self__ is self  # type: ignore[attr-defined, union-attr, unused-ignore]  #541 (line in Coconut source)
            except (_coconut.NameError, _coconut.AttributeError):  #542 (line in Coconut source)
                _coconut_tre_check_0 = False  #542 (line in Coconut source)
            if not TYPE_CHECKING and _coconut_tre_check_0:  #542 (line in Coconut source)
                (results, prepared, last,) = (results, prepared, None if kind in (b"C", b"I", b"E") else last,)  #542 (line in Coconut source)
                continue  #542 (line in Coconut source)
            else:  #542 (line in Coconut source)
                return _coconut_tail_call_of(_coconut_tre_method_0)(results, prepared, None if kind in (b"C", b"I", b"E") else last)  #542 (line in Coconut source)
            return None  #504 (line in Coconut source)

    if not TYPE_CHECKING:  #504 (line in Coconut source)
        global _coconut_recursive_func_6  #504 (line in Coconut source)
        _coconut_recursive_func_6 = _each_result  #504 (line in Coconut source)


    def settle(self) -> None:  #545 (line in Coconut source)
        """Finish whatever was interrupted."""  #546 (line in Coconut source)
        if not self.busy or self.link is None:  #547 (line in Coconut source)
            return None  #548 (line in Coconut source)
        if self.copying == "in":  #549 (line in Coconut source)
            self.send(packet(b"f", text(b"the copy was interrupted")))  #550 (line in Coconut source)
        else:  #551 (line in Coconut source)
            self.cancel()  #552 (line in Coconut source)
        self._drain()  #553 (line in Coconut source)


    @_coconut_tco  #555 (line in Coconut source)
    def _drain(self) -> None:  #555 (line in Coconut source)
        while True:  #555 (line in Coconut source)
            kind, body = self.receive()  #556 (line in Coconut source)
            if kind == b"Z":  #557 (line in Coconut source)
                return _coconut_tail_call_of(self._ready)(body)  #558 (line in Coconut source)
            _coconut_tre_method_0 = self._drain  #559 (line in Coconut source)
            try:  #559 (line in Coconut source)
                _coconut_tre_check_0 = _coconut_tre_method_0.__func__ is _coconut_recursive_func_7 and _coconut_tre_method_0.__self__ is self  # type: ignore[attr-defined, union-attr, unused-ignore]  #559 (line in Coconut source)
            except (_coconut.NameError, _coconut.AttributeError):  #559 (line in Coconut source)
                _coconut_tre_check_0 = False  #559 (line in Coconut source)
            if not TYPE_CHECKING and _coconut_tre_check_0:  #559 (line in Coconut source)
                continue  #559 (line in Coconut source)
            else:  #559 (line in Coconut source)
                return _coconut_tail_call_of(_coconut_tre_method_0)()  #559 (line in Coconut source)
            return None  #555 (line in Coconut source)

    if not TYPE_CHECKING:  #555 (line in Coconut source)
        global _coconut_recursive_func_7  #555 (line in Coconut source)
        _coconut_recursive_func_7 = _drain  #555 (line in Coconut source)


    def cancel(self) -> None:  #561 (line in Coconut source)
        """Ask the server to stop what it's doing for this connection, which takes another one."""  #562 (line in Coconut source)
        link = _connected(  #563 (line in Coconut source)
            self.address, self.options, (hasattr)(self._open().sock, "pending"))  #564 (line in Coconut source)
        try:  #566 (line in Coconut source)
            link.set_timeout(10)  #567 (line in Coconut source)
            link.send(  #568 (line in Coconut source)
                packet(  #569 (line in Coconut source)
                    b"", _INT32.pack(_CANCEL) + _INT32.pack(self.process) + self.secret))  #570 (line in Coconut source)
            # (the server closes it once it's passed that on)
            link.receive()  #574 (line in Coconut source)
        except (OSError, ValueError):  #575 (line in Coconut source)
            pass  #576 (line in Coconut source)
        finally:  #577 (line in Coconut source)
            link.close()  #578 (line in Coconut source)

    # Copying:


    @_coconut_tco  #582 (line in Coconut source)
    def copy_row(self) -> _coconut.typing.Optional[bytes]:  #582 (line in Coconut source)
        """The next piece of what's copied out, or None at its end; what comes after that is a result."""  #583 (line in Coconut source)
        while True:  #582 (line in Coconut source)
            kind, body = self.receive()  #584 (line in Coconut source)
            _coconut_case_match_to_4 = kind  #585 (line in Coconut source)
            _coconut_case_match_check_4 = False  # type: _coconut.bool  #586 (line in Coconut source)
            if TYPE_CHECKING:  #586 (line in Coconut source)
                _coconut_case_match_to_4_orig = _coconut_case_match_to_4  #586 (line in Coconut source)
            if _coconut_case_match_to_4 == b"d":  #586 (line in Coconut source)
                _coconut_case_match_check_4 = True  #586 (line in Coconut source)
            if _coconut_case_match_check_4 is True:  #586 (line in Coconut source)
                return body  #587 (line in Coconut source)
            if _coconut_case_match_check_4 is False:  #588 (line in Coconut source)
                if TYPE_CHECKING:  #588 (line in Coconut source)
                    _coconut_case_match_to_4 = _coconut_case_match_to_4_orig  #588 (line in Coconut source)
                if _coconut_case_match_to_4 == b"c":  #588 (line in Coconut source)
                    _coconut_case_match_check_4 = True  #588 (line in Coconut source)
                if _coconut_case_match_check_4 is True:  #588 (line in Coconut source)
                    return None  #589 (line in Coconut source)
            if _coconut_case_match_check_4 is False:  #590 (line in Coconut source)
                if TYPE_CHECKING:  #590 (line in Coconut source)
                    _coconut_case_match_to_4 = _coconut_case_match_to_4_orig  #590 (line in Coconut source)
                if _coconut_case_match_to_4 == b"E":  #590 (line in Coconut source)
                    _coconut_case_match_check_4 = True  #590 (line in Coconut source)
                if _coconut_case_match_check_4 is True:  #590 (line in Coconut source)
                    self.at -= len(body) + 5  # NOQA (a connection's state)  #591 (line in Coconut source)
                    return None  #592 (line in Coconut source)
            if _coconut_case_match_check_4 is False:  #593 (line in Coconut source)
                _coconut_tre_method_0 = self.copy_row  #594 (line in Coconut source)
                try:  #594 (line in Coconut source)
                    _coconut_tre_check_0 = _coconut_tre_method_0.__func__ is _coconut_recursive_func_8 and _coconut_tre_method_0.__self__ is self  # type: ignore[attr-defined, union-attr, unused-ignore]  #594 (line in Coconut source)
                except (_coconut.NameError, _coconut.AttributeError):  #594 (line in Coconut source)
                    _coconut_tre_check_0 = False  #594 (line in Coconut source)
                if not TYPE_CHECKING and _coconut_tre_check_0:  #594 (line in Coconut source)
                    continue  #594 (line in Coconut source)
                else:  #594 (line in Coconut source)
                    return _coconut_tail_call_of(_coconut_tre_method_0)()  #594 (line in Coconut source)

            return None  #582 (line in Coconut source)
    if not TYPE_CHECKING:  #582 (line in Coconut source)
        global _coconut_recursive_func_8  #582 (line in Coconut source)
        _coconut_recursive_func_8 = copy_row  #582 (line in Coconut source)


    def copy_data(self, data: bytes) -> None:  #596 (line in Coconut source)
        self._open()  #597 (line in Coconut source)
        if self.copying != "in":  #598 (line in Coconut source)
            raise LibPQError("no COPY in progress")  #599 (line in Coconut source)
        self.send(packet(b"d", data))  #600 (line in Coconut source)


    @_coconut_tco  #602 (line in Coconut source)
    def copy_end(self, problem: _coconut.typing.Optional[bytes]) -> Result:  #602 (line in Coconut source)
        if self.copying != "in":  #603 (line in Coconut source)
            raise LibPQError("no COPY in progress")  #604 (line in Coconut source)
        self.send(packet(b"c", b"") if problem is None else packet(b"f", text(problem)))  #605 (line in Coconut source)
        return _coconut_tail_call_of(self._results)(None)  #606 (line in Coconut source)


    #: messages that can come in the middle of any others

    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #606 (line in Coconut source)

_ASIDES: dict[bytes, _coconut.typing.Callable[[Connection, bytes], None]] = {  #610 (line in Coconut source)
    b"S": Connection._noted_parameter,  #611 (line in Coconut source)
    b"N": Connection._noted_notice,  #612 (line in Coconut source)
    b"A": Connection._noted_notification}  #613 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #610 (line in Coconut source)


# Connecting:


def _seconds(options: Options) -> _coconut.typing.Optional[float]:  #620 (line in Coconut source)
    seconds = float(options.get("connect_timeout", "0"))  #621 (line in Coconut source)
    return None if seconds <= 0 else max(seconds, 2)  #622 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_seconds)  #620 (line in Coconut source)


def _unix_socket(path: str, seconds: _coconut.typing.Optional[float]) -> _socket.socket:  #625 (line in Coconut source)
    sock = _socket.socket(_socket.AF_UNIX, _socket.SOCK_STREAM)  #626 (line in Coconut source)
    try:  #627 (line in Coconut source)
        sock.settimeout(seconds)  #628 (line in Coconut source)
        sock.connect(path)  #629 (line in Coconut source)
    except BaseException:  #630 (line in Coconut source)
        sock.close()  #631 (line in Coconut source)
        raise  #632 (line in Coconut source)
    return sock  #633 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_unix_socket)  #625 (line in Coconut source)


def _connected(address: (_coconut.typing.Tuple[str, str]), options: Options, with_tls: bool) -> _Link:  #636 (line in Coconut source)
    """A connection that nothing has been said on yet, except to start TLS."""  #637 (line in Coconut source)
    host, port = address  #638 (line in Coconut source)
    seconds = _seconds(options)  #639 (line in Coconut source)
    is_local = host.startswith("/")  #640 (line in Coconut source)
    sock = (  #641 (line in Coconut source)
        _unix_socket(_os.path.join(host, f".s.PGSQL.{port}"), seconds) if is_local  #642 (line in Coconut source)
        else connect_tcp(host, int(port), seconds))  #643 (line in Coconut source)
    try:  #645 (line in Coconut source)
        sock.setsockopt(_socket.SOL_SOCKET, _socket.SO_KEEPALIVE, 1)  #646 (line in Coconut source)
        return _Link(sock if is_local or not with_tls else _secured(sock, host, options))  #647 (line in Coconut source)
    except BaseException:  #648 (line in Coconut source)
        sock.close()  #649 (line in Coconut source)
        raise  #650 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_connected)  #636 (line in Coconut source)


@_coconut_tco  #653 (line in Coconut source)
def _secured(sock: _socket.socket, host: str, options: Options) -> _socket.socket:  #653 (line in Coconut source)
    sock.sendall(packet(b"", _INT32.pack(_TLS)))  #654 (line in Coconut source)
    if sock.recv(1) != b"S":  #655 (line in Coconut source)
        raise _NoTLS("the server doesn't support TLS, but it was required")  #656 (line in Coconut source)
    return _coconut_tail_call_of(tls_context(options).wrap_socket)(  #657 (line in Coconut source)
        sock, server_hostname=options["host"] if options.get("hostaddr") else host)  #658 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_secured)  #653 (line in Coconut source)


class _NoTLS(OSError):  #662 (line in Coconut source)
    """The server doesn't have TLS, which only matters if it's required."""  #663 (line in Coconut source)


def _attempt(options: Options, address: (_coconut.typing.Tuple[str, str]), with_tls: bool) -> Connection:  #666 (line in Coconut source)
    link = _connected(address, options, with_tls)  #667 (line in Coconut source)
    conn = Connection(options, address, link)  #668 (line in Coconut source)
    try:  #669 (line in Coconut source)
        link.set_timeout(_seconds(options))  #670 (line in Coconut source)
        conn.log_in()  #671 (line in Coconut source)
        link.set_timeout(None)  #672 (line in Coconut source)
        return conn  #673 (line in Coconut source)
    except BaseException:  #674 (line in Coconut source)
        link.close()  #675 (line in Coconut source)
        raise  #676 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_attempt)  #666 (line in Coconut source)


@_coconut_tco  #679 (line in Coconut source)
def _ways(options: Options, address: (_coconut.typing.Tuple[str, str])) -> T.List[bool]:  #679 (line in Coconut source)
    """Whether to use TLS, in the order to try them in."""  #680 (line in Coconut source)
    if address[0].startswith("/"):  #681 (line in Coconut source)
        return [False,]  #681 (line in Coconut source)
    return _coconut_tail_call_of({"disable": [False,], "allow": [False, True], "prefer": [True, False]  #682 (line in Coconut source)
        }.get)(options["sslmode"], [True,])  #683 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_ways)  #679 (line in Coconut source)


@_coconut_tco  #686 (line in Coconut source)
def connect(conninfo: str) -> Connection:  #686 (line in Coconut source)
    """The first connection that works, of the hosts and ways to connect that there are."""  #687 (line in Coconut source)
    options = all_options(conninfo)  #688 (line in Coconut source)
    return _coconut_tail_call_of(_first)([  #689 (line in Coconut source)
        (options, address, with_tls)  #690 (line in Coconut source)
        for address in addresses(options) for with_tls in _ways(options, address)], ())  #691 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(connect)  #686 (line in Coconut source)


def reconnect(conn: Connection) -> None:  #695 (line in Coconut source)
    """Close a connection, and connect again with the same settings, in place."""  #696 (line in Coconut source)
    conn.close()  #697 (line in Coconut source)
    options = conn.options  #698 (line in Coconut source)
    fresh = _first([  #699 (line in Coconut source)
        (options, address, with_tls)  #700 (line in Coconut source)
        for address in addresses(options) for with_tls in _ways(options, address)], ())  #701 (line in Coconut source)
    on_notice = conn.on_notice  #703 (line in Coconut source)
    consume(map(lambda name: setattr(conn, name, getattr(fresh, name)), Connection.__slots__))  #704 (line in Coconut source)
    conn.on_notice = on_notice  # NOQA (a connection's state)  #705 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(reconnect)  #695 (line in Coconut source)


@_coconut_tco  #708 (line in Coconut source)
def _first(attempts: T.List[T.Any], problems: T.Tuple[str, ...]) -> Connection:  #708 (line in Coconut source)
    while True:  #708 (line in Coconut source)
        (options, address, with_tls), *others = attempts  #709 (line in Coconut source)
        host, port = address  #710 (line in Coconut source)
        try:  #711 (line in Coconut source)
            return _attempt(options, address, with_tls)  #712 (line in Coconut source)
        except (OSError, AuthenticationError) as err:  #713 (line in Coconut source)
            problem = f"connection to server at {host!r}, port {port}, failed: {err}"  #714 (line in Coconut source)
            # (neither the same thing again nor something that wasn't required is worth saying)
            is_new = problem not in problems and not ((_coconut.isinstance)(err, _NoTLS) and others)  #716 (line in Coconut source)
            all_problems = (*problems, problem) if is_new else problems  #717 (line in Coconut source)
            if not others:  #718 (line in Coconut source)
                raise LibPQError(  #719 (line in Coconut source)
                    "\n".join(all_problems), getattr(err, "diagnostics", frozendict())  #720 (line in Coconut source)
                    ) from err  #721 (line in Coconut source)
        try:  #722 (line in Coconut source)
            _coconut_tre_check_0 = _first is _coconut_recursive_func_9  #722 (line in Coconut source)
        except _coconut.NameError:  #722 (line in Coconut source)
            _coconut_tre_check_0 = False  #722 (line in Coconut source)
        if not TYPE_CHECKING and _coconut_tre_check_0:  #722 (line in Coconut source)
            (attempts, problems,) = (others, all_problems,)  #722 (line in Coconut source)
            continue  #722 (line in Coconut source)
        else:  #722 (line in Coconut source)
            return _coconut_tail_call_of(_first)(others, all_problems)  #722 (line in Coconut source)
        return None  #708 (line in Coconut source)


_coconut_recursive_func_9 = _first  #708 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_first)  #708 (line in Coconut source)


__all__ = [  #725 (line in Coconut source)
    "LibPQError",  #726 (line in Coconut source)
    "packet",  #727 (line in Coconut source)
    "text",  #728 (line in Coconut source)
    "Connection",  #729 (line in Coconut source)
    "connect",  #730 (line in Coconut source)
    "reconnect",  #731 (line in Coconut source)
    "ConninfoError",  #732 (line in Coconut source)
    "AuthenticationError"]  #733 (line in Coconut source)
