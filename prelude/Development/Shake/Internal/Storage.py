#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xc6201e0a

# Compiled with Coconut version 3.4.0-post_dev75
# This file was compiled from ../../../../prelude-source/Development/Shake/Internal/Storage.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Development.Shake.Internal.Storage: the file of what was built, a log with a
record for each result, so that what was finished is kept even if the build is
interrupted. The last record of each key counts, and the file is written again
when most of its records don't.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev75', '39', True)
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



import json as _json  #8 (line in Coconut source)
import os as _os  #9 (line in Coconut source)
import struct as _struct  #10 (line in Coconut source)
if TYPE_CHECKING:  #11 (line in Coconut source)
    import typing as T  #11 (line in Coconut source)
else:  #11 (line in Coconut source)
    try:  #11 (line in Coconut source)
        T = _coconut.typing  #11 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #11 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #11 (line in Coconut source)

from prelude.base.io import IO  #13 (line in Coconut source)
from prelude.base.types import Unit  #14 (line in Coconut source)
from prelude.base.types import error  #14 (line in Coconut source)


class Record(_coconut.NamedTuple("Record", [("key", 'int'), ("kind", 'int'), ("encoded", 'bytes'), ("store", 'bytes'), ("built", 'int'), ("changed", 'int'), ("execution", 'float'), ("depends", 'T.Tuple[T.Tuple[int, ...], ...]'), ("traces", 'T.Tuple[(_coconut.typing.Tuple[str, float, float]), ...]')])):  #17 (line in Coconut source)
    """What's kept of a result: numbers for its key and the kind of rule, and both of them as bytes."""  #28 (line in Coconut source)


    # the key, the kind, when it was built and changed, how long it took, and the sizes of what follows:
    __slots__ = ()  #17 (line in Coconut source)
    _coconut_is_data = True  #17 (line in Coconut source)
    __match_args__ = ('key', 'kind', 'encoded', 'store', 'built', 'changed', 'execution', 'depends', 'traces')  #17 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #17 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #17 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #17 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #17 (line in Coconut source)
    def __eq__(self, other):  #17 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #17 (line in Coconut source)
    def __hash__(self):  #17 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #17 (line in Coconut source)
    if not TYPE_CHECKING:  #17 (line in Coconut source)
        key: int  #17 (line in Coconut source)
        kind: int  #17 (line in Coconut source)
        encoded: bytes  #17 (line in Coconut source)
        store: bytes  #17 (line in Coconut source)
        built: int  #17 (line in Coconut source)
        changed: int  #17 (line in Coconut source)
        execution: float  #17 (line in Coconut source)
        depends: T.Tuple[T.Tuple[int, ...], ...]  #17 (line in Coconut source)
        traces: T.Tuple[(_coconut.typing.Tuple[str, float, float]), ...]  #17 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #17 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #17 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #17 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #17 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #17 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (key, kind, encoded, store, built, changed, execution, depends, traces,) = _coconut.data_field_getters(9)  #17 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #17 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('key', 'kind', 'encoded', 'store', 'built', 'changed', 'execution', 'depends', 'traces'))  #17 (line in Coconut source)

_fixed = _struct.Struct("<IIIIdIIII")  #32 (line in Coconut source)
_size = _struct.Struct("<I")  #33 (line in Coconut source)


def _encode(r: Record) -> bytes:  #36 (line in Coconut source)
    _coconut_where_counts_0 = [n for group in r.depends for n in (len(group), *group)]  #37 (line in Coconut source)
    _coconut_where_traces_0 = _json.dumps(r.traces).encode("utf-8") if r.traces else b""  #38 (line in Coconut source)
    _coconut_where_body_0 = b"".join([  #39 (line in Coconut source)
        _fixed.pack(  #40 (line in Coconut source)
            r.key,  #41 (line in Coconut source)
            r.kind,  #42 (line in Coconut source)
            r.built,  #43 (line in Coconut source)
            r.changed,  #44 (line in Coconut source)
            r.execution,  #45 (line in Coconut source)
            len(r.encoded),  #46 (line in Coconut source)
            len(r.store),  #47 (line in Coconut source)
            len(_coconut_where_counts_0),  #48 (line in Coconut source)
            len(_coconut_where_traces_0)),  #49 (line in Coconut source)
        r.encoded,  #51 (line in Coconut source)
        r.store,  #52 (line in Coconut source)
        _struct.pack(f"<{len(_coconut_where_counts_0)}I", *_coconut_where_counts_0), _coconut_where_traces_0])  #53 (line in Coconut source)


    return _size.pack(len(_coconut_where_body_0)) + _coconut_where_body_0  #36 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_encode)  #36 (line in Coconut source)


def _group(counts: T.Tuple[int, ...]) -> _coconut.typing.Optional[(_coconut.typing.Tuple[T.Tuple[int, ...], T.Tuple[int, ...]])]:  #58 (line in Coconut source)
    # (the groups are one after another, with the size of each before it)
    return (counts[1:counts[0] + 1], counts[counts[0] + 1:]) if counts else None  #60 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_group)  #58 (line in Coconut source)


def _decode(body: bytes) -> Record:  #63 (line in Coconut source)
    _coconut_where_fixed_0 = _fixed.size  #75 (line in Coconut source)
    _coconut_where_key_0, _coconut_where_kind_0, _coconut_where_built_0, _coconut_where_changed_0, _coconut_where_execution_0, *_coconut_where_sizes_0 = _fixed.unpack_from(body)  #76 (line in Coconut source)
    _coconut_where_keys_0 = _coconut_where_fixed_0 + _coconut_where_sizes_0[0]  #77 (line in Coconut source)
    _coconut_where_stores_0 = _coconut_where_keys_0 + _coconut_where_sizes_0[1]  #78 (line in Coconut source)
    _coconut_where_counts_1 = _struct.unpack_from(f"<{_coconut_where_sizes_0[2]}I", body, _coconut_where_stores_0)  #79 (line in Coconut source)
    _coconut_where_traces_1 = (  #80 (line in Coconut source)
        tuple(map(tuple, _json.loads(body[_coconut_where_stores_0 + 4 * _coconut_where_sizes_0[2]:])))  #81 (line in Coconut source)
        if _coconut_where_sizes_0[3]  #82 (line in Coconut source)
        else ())  #83 (line in Coconut source)


    return Record(  #64 (line in Coconut source)
        _coconut_where_key_0, _coconut_where_kind_0,  #66 (line in Coconut source)
        body[_coconut_where_fixed_0:_coconut_where_keys_0],  #67 (line in Coconut source)
        body[_coconut_where_keys_0:_coconut_where_stores_0],  #68 (line in Coconut source)
        _coconut_where_built_0, _coconut_where_changed_0, _coconut_where_execution_0,  #71 (line in Coconut source)
        tuple(unfold(_group, _coconut_where_counts_1)), _coconut_where_traces_1)  #72 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_decode)  #63 (line in Coconut source)


def _record(data: bytes, start: int) -> _coconut.typing.Optional[(_coconut.typing.Tuple[(_coconut.typing.Tuple[int, Record]), int])]:  #87 (line in Coconut source)
    # (the record at start, and where it ends; one that was cut off is the last thing in the file)
    body = start + _size.size  #89 (line in Coconut source)
    if body > len(data) or (end := body + _size.unpack_from(data, start)[0]) > len(data):  #90 (line in Coconut source)
        return None  #91 (line in Coconut source)
    return ((end, _decode(data[body:end])), end)  #92 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_record)  #87 (line in Coconut source)


class Storage(_coconut.NamedTuple("Storage", [("records", 'T.List[Record]'), ("kinds", 'T.List[str]'), ("file", 'T.BinaryIO'), ("lock", '_coconut.typing.Optional[T.BinaryIO]'), ("note", 'str')])):  #95 (line in Coconut source)
    """The open file, with what was in it, the names of the kinds of rules, and anything to say about it."""  #102 (line in Coconut source)


    __slots__ = ()  #95 (line in Coconut source)
    _coconut_is_data = True  #95 (line in Coconut source)
    __match_args__ = ('records', 'kinds', 'file', 'lock', 'note')  #95 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #95 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #95 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #95 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #95 (line in Coconut source)
    def __eq__(self, other):  #95 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #95 (line in Coconut source)
    def __hash__(self):  #95 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #95 (line in Coconut source)
    if not TYPE_CHECKING:  #95 (line in Coconut source)
        records: T.List[Record]  #95 (line in Coconut source)
        kinds: T.List[str]  #95 (line in Coconut source)
        file: T.BinaryIO  #95 (line in Coconut source)
        lock: _coconut.typing.Optional[T.BinaryIO]  #95 (line in Coconut source)
        note: str  #95 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #95 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #95 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #95 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #95 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #95 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (records, kinds, file, lock, note,) = _coconut.data_field_getters(5)  #95 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #95 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('records', 'kinds', 'file', 'lock', 'note'))  #95 (line in Coconut source)

def _header(version: str, kinds: _coconut.typing.Sequence[str]) -> bytes:  #105 (line in Coconut source)
    return _json.dumps(["shake-1", version, list(kinds)]).encode("utf-8") + b"\n"  #106 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_header)  #105 (line in Coconut source)


def _parsed(data: bytes) -> _coconut.typing.Optional[(_coconut.typing.Tuple[str, T.List[str], int])]:  #109 (line in Coconut source)
    # (the version, the kinds of rules, and where the records start)
    line, newline, _ = data.partition(b"\n")  #111 (line in Coconut source)
    if not newline or not line.startswith(b'["shake-1", '):  #112 (line in Coconut source)
        return None  #113 (line in Coconut source)
    _, version, kinds = _json.loads(line)  #114 (line in Coconut source)
    return (version, kinds, len(line) + 1)  #115 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_parsed)  #109 (line in Coconut source)


def _read(path: str) -> bytes:  #118 (line in Coconut source)
    if not _os.path.exists(path):  #119 (line in Coconut source)
        return b""  #120 (line in Coconut source)
    with open(path, "rb") as file:  #121 (line in Coconut source)
        return file.read()  #122 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_read)  #118 (line in Coconut source)


@_coconut_tco  #125 (line in Coconut source)
def _lock(path: str) -> _coconut.typing.Optional[T.BinaryIO]:  #125 (line in Coconut source)
    if _os.name == "nt":  #126 (line in Coconut source)
        return None  #127 (line in Coconut source)
    import fcntl  #128 (line in Coconut source)
    file = open(path, "wb")  #129 (line in Coconut source)
    try:  #130 (line in Coconut source)
        fcntl.flock(file, fcntl.LOCK_EX | fcntl.LOCK_NB)  #131 (line in Coconut source)
        return file  #132 (line in Coconut source)
    except OSError:  #133 (line in Coconut source)
        file.close()  #134 (line in Coconut source)
        return _coconut_tail_call_of(error)(  #135 (line in Coconut source)
            f"Shake failed to acquire a file lock on {path}\nThis usually means that another build is using the "  #136 (line in Coconut source)
            + "same shakeFiles directory.")  #137 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_lock)  #125 (line in Coconut source)


def _open(directory: str, version: _coconut.typing.Optional[str], kinds: _coconut.typing.Sequence[str]) -> Storage:  #141 (line in Coconut source)
    path = _os.path.join(directory, ".shake.database")  #142 (line in Coconut source)
    _os.makedirs(directory, exist_ok=True)  #143 (line in Coconut source)
    lock = _lock(_os.path.join(directory, ".shake.lock"))  #144 (line in Coconut source)
    data = _read(path)  #145 (line in Coconut source)
    parsed = _parsed(data)  #146 (line in Coconut source)
    note = (  #147 (line in Coconut source)
        "" if not data  #148 (line in Coconut source)
        else "The Shake database was made by something else. All rules will be rebuilt." if parsed is None  #149 (line in Coconut source)
        else (  #150 (line in Coconut source)
            "The version of the rules changed. All rules will be rebuilt.\n"  #151 (line in Coconut source)
            + f"  Old version: {parsed[0]}\n  New version: {version}"  #152 (line in Coconut source)
        ) if version is not None and parsed[0] != version  #153 (line in Coconut source)
        else "")  #154 (line in Coconut source)
    if parsed is None or note:  #156 (line in Coconut source)
        return Storage(  #157 (line in Coconut source)
            [], list(kinds), _rewritten(path, version or "", kinds, []), lock, note)  #158 (line in Coconut source)
    old_version, old_kinds, start = parsed  #160 (line in Coconut source)
    records = list(unfold(_coconut_partial(_record, data), start))  #161 (line in Coconut source)
    # (the last record of each key, in the order that they were written)
    latest = [  #163 (line in Coconut source)
        records[i][1]  #164 (line in Coconut source)
        for i in sorted({r.key: i for i, (_, r) in enumerate(records)}.values())]  #165 (line in Coconut source)
    # (new kinds go after the old ones, so that the numbers in the records stay right)
    all_kinds = [*old_kinds, *(kind for kind in kinds if kind not in old_kinds)]  #168 (line in Coconut source)
    current = (  #169 (line in Coconut source)
        all_kinds == old_kinds  #170 (line in Coconut source)
        and len(records) <= 2 * len(latest) + 100  #171 (line in Coconut source)
        and (records[-1][0] if records else start) == len(data))  #172 (line in Coconut source)
    return Storage(  #174 (line in Coconut source)
        latest,  #175 (line in Coconut source)
        all_kinds,  #176 (line in Coconut source)
        open(path, "ab", buffering=0) if current else _rewritten(  #177 (line in Coconut source)
            path, old_version, all_kinds, latest),  #178 (line in Coconut source)
        lock,  #180 (line in Coconut source)
        "")  #181 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_open)  #141 (line in Coconut source)


@_coconut_tco  #185 (line in Coconut source)
def _rewritten(path: str, version: str, kinds: _coconut.typing.Sequence[str], records: _coconut.typing.Iterable[Record]) -> T.BinaryIO:  #185 (line in Coconut source)
    with open(path + ".new", "wb") as file:  #186 (line in Coconut source)
        file.write(_header(version, kinds))  #187 (line in Coconut source)
        file.writelines(map(_encode, records))  #188 (line in Coconut source)
    _os.replace(path + ".new", path)  #189 (line in Coconut source)
    return _coconut_tail_call_of(open)(path, "ab", buffering=0)  #190 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_rewritten)  #185 (line in Coconut source)


@_coconut_tco  #193 (line in Coconut source)
def openStorage(directory: str, version: _coconut.typing.Optional[str], kinds: _coconut.typing.Sequence[str]) -> IO[Storage]:  #193 (line in Coconut source)
    """What was kept in directory, if its version is the same (or there's no version to check)."""  #194 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: _open(directory, version, kinds))  #195 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(openStorage)  #193 (line in Coconut source)


@_coconut_tco  #198 (line in Coconut source)
def closeStorage(storage: Storage) -> IO[Unit]:  #198 (line in Coconut source)
    return _coconut_tail_call_of(IO)(  #199 (line in Coconut source)
        lambda: (lambda _: ())((  #203 (line in Coconut source)
            storage.file.close(),  #201 (line in Coconut source)
            storage.lock.close() if storage.lock is not None else None)))  #202 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(closeStorage)  #198 (line in Coconut source)


@_coconut_tco  #207 (line in Coconut source)
def writeRecord(storage: Storage, r: Record) -> IO[Unit]:  #207 (line in Coconut source)
    # (a write of its own for each, so that threads can do it at once)
    return _coconut_tail_call_of(IO)(lambda: (lambda _: ())(storage.file.write(_encode(r))))  #209 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(writeRecord)  #207 (line in Coconut source)


__all__ = [  #212 (line in Coconut source)
    "Record",  #213 (line in Coconut source)
    "Storage",  #214 (line in Coconut source)
    "openStorage",  #215 (line in Coconut source)
    "closeStorage",  #216 (line in Coconut source)
    "writeRecord"]  #217 (line in Coconut source)
