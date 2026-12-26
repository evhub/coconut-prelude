#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xd261a2b1

# Compiled with Coconut version 3.4.0-post_dev75
# This file was compiled from ../../../../prelude-source/Database/Redis/Commands/Sets.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Database.Redis.Commands.Sets: sets of bytes.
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
if TYPE_CHECKING:
    from __coconut__ import TYPE_CHECKING, Expected, reduce, takewhile, dropwhile, tee, count, makedata, derive_data_methods, consume, process_map, thread_map, addpattern, recursive_generator, starmap, reiterable, scan, groupsof, memoize, zip_longest, override, flatten, ident, call, safe_call, flip, const, lift, lift_apart, all_equal, collectby, mapreduce, multi_enumerate, cartesian_product, multiset, frozendict, sentinel, cycle, iterate, unfold, windowsof, and_then, and_then_await, async_map, py_bytes, py_chr, py_dict, py_hex, py_input, py_int, py_map, py_object, py_oct, py_open, py_print, py_range, py_str, py_super, py_zip, py_filter, py_reversed, py_enumerate, py_repr, py_breakpoint, py_min, py_max, py_sum, py_pow, py_round, MatchError, CoconutWarning, MYPY, enumerate, filter, map, max, min, reversed, zip, concurrent_map, datamaker, of, parallel_map, prepattern, recursive_iterator  # pyright: ignore[reportAssignmentType]
else:
    from __coconut__ import *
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



from prelude.base.classes import fmap  #5 (line in Coconut source)
from prelude.base.types import Maybe  #6 (line in Coconut source)
from prelude.base.types import nothing  #6 (line in Coconut source)
from prelude.Database.Redis.Commands.Keys import _addScanOpts  #7 (line in Coconut source)
from prelude.Database.Redis.Commands.Keys import Cursor  #7 (line in Coconut source)
from prelude.Database.Redis.Commands.Keys import defaultScanOpts  #7 (line in Coconut source)
from prelude.Database.Redis.Commands.Keys import ScanOpts  #7 (line in Coconut source)
from prelude.Database.Redis.Core import Returning  #10 (line in Coconut source)
from prelude.Database.Redis.Core import sendRequest  #10 (line in Coconut source)
from prelude.Database.Redis.Types import ByteString  #11 (line in Coconut source)
from prelude.Database.Redis.Types import encode  #11 (line in Coconut source)
from prelude.Database.Redis.Types import option  #11 (line in Coconut source)


@_coconut_tco  #14 (line in Coconut source)
def sadd(key: ByteString, member: _coconut.typing.Sequence[ByteString]) -> Returning[int]:  #14 (line in Coconut source)
    """
    sadd :: RedisCtx m f => ByteString -> NonEmpty ByteString -> m (f Integer)
    -- for each element added
    """  #18 (line in Coconut source)
    return _coconut_tail_call_of(sendRequest)(int, ["SADD", key, *fmap(encode, member)])  #19 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(sadd)  #14 (line in Coconut source)


@_coconut_tco  #22 (line in Coconut source)
def scard(key: ByteString) -> Returning[int]:  #22 (line in Coconut source)
    """
    scard :: RedisCtx m f => ByteString -> m (f Integer)
    -- get the number of members in a set
    """  #26 (line in Coconut source)
    return _coconut_tail_call_of(sendRequest)(int, ["SCARD", key])  #27 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(scard)  #22 (line in Coconut source)


@_coconut_tco  #30 (line in Coconut source)
def sdiff(keys: _coconut.typing.Sequence[ByteString]) -> Returning[_coconut.typing.Sequence[bytes]]:  #30 (line in Coconut source)
    """
    sdiff :: RedisCtx m f => NonEmpty ByteString -> m (f [ByteString])
    -- subtract multiple sets
    """  #34 (line in Coconut source)
    _coconut_type_expr_0 = lambda: not TYPE_CHECKING and _coconut.typing.Sequence[bytes]  #35 (line in Coconut source)
    return _coconut_tail_call_of(sendRequest)(_coconut.Annotated['_coconut.typing.Sequence[bytes]', _coconut_type_expr_0], ["SDIFF", *keys])  #35 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(sdiff)  #30 (line in Coconut source)


@_coconut_tco  #38 (line in Coconut source)
def sdiffstore(destination: ByteString, keys: _coconut.typing.Sequence[ByteString]) -> Returning[int]:  #38 (line in Coconut source)
    """
    sdiffstore :: RedisCtx m f => ByteString -> NonEmpty ByteString -> m (f Integer)
    -- subtract multiple sets and store the resulting set in a key
    """  #42 (line in Coconut source)
    return _coconut_tail_call_of(sendRequest)(int, ["SDIFFSTORE", destination, *keys])  #43 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(sdiffstore)  #38 (line in Coconut source)


@_coconut_tco  #46 (line in Coconut source)
def sinter(keys: _coconut.typing.Sequence[ByteString]) -> Returning[_coconut.typing.Sequence[bytes]]:  #46 (line in Coconut source)
    """
    sinter :: RedisCtx m f => NonEmpty ByteString -> m (f [ByteString])
    -- intersect multiple sets
    """  #50 (line in Coconut source)
    _coconut_type_expr_1 = lambda: not TYPE_CHECKING and _coconut.typing.Sequence[bytes]  #51 (line in Coconut source)
    return _coconut_tail_call_of(sendRequest)(_coconut.Annotated['_coconut.typing.Sequence[bytes]', _coconut_type_expr_1], ["SINTER", *keys])  #51 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(sinter)  #46 (line in Coconut source)


@_coconut_tco  #54 (line in Coconut source)
def sintercard(keys: _coconut.typing.Sequence[ByteString]) -> Returning[int]:  #54 (line in Coconut source)
    """
    sintercard :: RedisCtx m f => NonEmpty ByteString -> m (f Integer)
    -- returns the cardinality of the intersection of multiple sets
    """  #58 (line in Coconut source)
    return _coconut_tail_call_of(sintercardOpts)(keys, defaultSintercardOpts)  #59 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(sintercard)  #54 (line in Coconut source)


class SintercardOpts(_coconut.NamedTuple("SintercardOpts", [("sintercardLimit", 'Maybe[int]')])):  #62 (line in Coconut source)
    """
    data SintercardOpts = SintercardOpts {..}
    """  #65 (line in Coconut source)


    #: defaultSintercardOpts :: SintercardOpts
    __slots__ = ()  #62 (line in Coconut source)
    _coconut_is_data = True  #62 (line in Coconut source)
    __match_args__ = ('sintercardLimit',)  #62 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #62 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #62 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #62 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #62 (line in Coconut source)
    def __eq__(self, other):  #62 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #62 (line in Coconut source)
    def __hash__(self):  #62 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #62 (line in Coconut source)
    if not TYPE_CHECKING:  #62 (line in Coconut source)
        sintercardLimit: Maybe[int]  #62 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #62 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #62 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #62 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #62 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #62 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (sintercardLimit,) = _coconut.data_field_getters(1)  #62 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #62 (line in Coconut source)
    def __new__(cls, sintercardLimit: Maybe[int]=nothing):  #62 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (sintercardLimit,))  #62 (line in Coconut source)
    if not TYPE_CHECKING:  #62 (line in Coconut source)
        _coconut_data_defaults = {0: __new__.__defaults__[0]}  #62 (line in Coconut source)
        _field_defaults = {"sintercardLimit": __new__.__defaults__[0]}  #62 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('sintercardLimit',))  #62 (line in Coconut source)

defaultSintercardOpts: SintercardOpts = SintercardOpts()  #69 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #69 (line in Coconut source)


@_coconut_tco  #72 (line in Coconut source)
def sintercardOpts(keys: _coconut.typing.Sequence[ByteString], opts: SintercardOpts) -> Returning[int]:  #72 (line in Coconut source)
    """
    sintercardOpts :: RedisCtx m f => NonEmpty ByteString -> SintercardOpts -> m (f Integer)
    -- returns the cardinality of the intersection of multiple sets
    """  #76 (line in Coconut source)
    return _coconut_tail_call_of(sendRequest)(  #77 (line in Coconut source)
        int, ["SINTERCARD", len(keys), *keys, *option(opts.sintercardLimit, "LIMIT")])  #78 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(sintercardOpts)  #72 (line in Coconut source)


@_coconut_tco  #82 (line in Coconut source)
def sinterstore(destination: ByteString, keys: _coconut.typing.Sequence[ByteString]) -> Returning[int]:  #82 (line in Coconut source)
    """
    sinterstore :: RedisCtx m f => ByteString -> NonEmpty ByteString -> m (f Integer)
    -- intersect multiple sets and store the resulting set in a key
    """  #86 (line in Coconut source)
    return _coconut_tail_call_of(sendRequest)(int, ["SINTERSTORE", destination, *keys])  #87 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(sinterstore)  #82 (line in Coconut source)


@_coconut_tco  #90 (line in Coconut source)
def sismember(key: ByteString, member: ByteString) -> Returning[bool]:  #90 (line in Coconut source)
    """
    sismember :: RedisCtx m f => ByteString -> ByteString -> m (f Bool)
    -- determine if a given value is a member of a set
    """  #94 (line in Coconut source)
    return _coconut_tail_call_of(sendRequest)(bool, ["SISMEMBER", key, member])  #95 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(sismember)  #90 (line in Coconut source)


@_coconut_tco  #98 (line in Coconut source)
def smembers(key: ByteString) -> Returning[_coconut.typing.Sequence[bytes]]:  #98 (line in Coconut source)
    """
    smembers :: RedisCtx m f => ByteString -> m (f [ByteString])
    -- get all the members in a set
    """  #102 (line in Coconut source)
    _coconut_type_expr_2 = lambda: not TYPE_CHECKING and _coconut.typing.Sequence[bytes]  #103 (line in Coconut source)
    return _coconut_tail_call_of(sendRequest)(_coconut.Annotated['_coconut.typing.Sequence[bytes]', _coconut_type_expr_2], ["SMEMBERS", key])  #103 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(smembers)  #98 (line in Coconut source)


@_coconut_tco  #106 (line in Coconut source)
def smismember(key: ByteString, members: _coconut.typing.Sequence[ByteString]) -> Returning[_coconut.typing.Sequence[bool]]:  #106 (line in Coconut source)
    """
    smismember :: RedisCtx m f => ByteString -> NonEmpty ByteString -> m (f [Bool])
    -- determines whether multiple members belong to a set
    """  #110 (line in Coconut source)
    _coconut_type_expr_3 = lambda: not TYPE_CHECKING and _coconut.typing.Sequence[bool]  #111 (line in Coconut source)
    return _coconut_tail_call_of(sendRequest)(_coconut.Annotated['_coconut.typing.Sequence[bool]', _coconut_type_expr_3], ["SMISMEMBER", key, *members])  #111 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(smismember)  #106 (line in Coconut source)


@_coconut_tco  #114 (line in Coconut source)
def smove(  #114 (line in Coconut source)
    source: ByteString,  #115 (line in Coconut source)
    destination: ByteString,  #116 (line in Coconut source)
    member: ByteString  #117 (line in Coconut source)
    ) -> Returning[bool]:  #118 (line in Coconut source)
    """
    smove :: RedisCtx m f => ByteString -> ByteString -> ByteString -> m (f Bool)
    -- move a member from one set to another
    """  #122 (line in Coconut source)
    return _coconut_tail_call_of(sendRequest)(bool, ["SMOVE", source, destination, member])  #123 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(smove)  #114 (line in Coconut source)


@_coconut_tco  #126 (line in Coconut source)
def spop(key: ByteString) -> Returning[Maybe[bytes]]:  #126 (line in Coconut source)
    """
    spop :: RedisCtx m f => ByteString -> m (f (Maybe ByteString))
    -- remove and return one or multiple random members from a set
    """  #130 (line in Coconut source)
    return _coconut_tail_call_of(sendRequest)(Maybe[bytes], ["SPOP", key])  #131 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(spop)  #126 (line in Coconut source)


@_coconut_tco  #134 (line in Coconut source)
def spopN(key: ByteString, count: int) -> Returning[_coconut.typing.Sequence[bytes]]:  #134 (line in Coconut source)
    """
    spopN :: RedisCtx m f => ByteString -> Integer -> m (f [ByteString])
    -- remove and return one or multiple random members from a set
    """  #138 (line in Coconut source)
    _coconut_type_expr_4 = lambda: not TYPE_CHECKING and _coconut.typing.Sequence[bytes]  #139 (line in Coconut source)
    return _coconut_tail_call_of(sendRequest)(_coconut.Annotated['_coconut.typing.Sequence[bytes]', _coconut_type_expr_4], ["SPOP", key, count])  #139 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(spopN)  #134 (line in Coconut source)


@_coconut_tco  #142 (line in Coconut source)
def srandmember(key: ByteString) -> Returning[Maybe[bytes]]:  #142 (line in Coconut source)
    """
    srandmember :: RedisCtx m f => ByteString -> m (f (Maybe ByteString))
    -- get one or multiple random members from a set
    """  #146 (line in Coconut source)
    return _coconut_tail_call_of(sendRequest)(Maybe[bytes], ["SRANDMEMBER", key])  #147 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(srandmember)  #142 (line in Coconut source)


@_coconut_tco  #150 (line in Coconut source)
def srandmemberN(key: ByteString, count: int) -> Returning[_coconut.typing.Sequence[bytes]]:  #150 (line in Coconut source)
    """
    srandmemberN :: RedisCtx m f => ByteString -> Integer -> m (f [ByteString])
    -- get one or multiple random members from a set
    """  #154 (line in Coconut source)
    _coconut_type_expr_5 = lambda: not TYPE_CHECKING and _coconut.typing.Sequence[bytes]  #155 (line in Coconut source)
    return _coconut_tail_call_of(sendRequest)(_coconut.Annotated['_coconut.typing.Sequence[bytes]', _coconut_type_expr_5], ["SRANDMEMBER", key, count])  #155 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(srandmemberN)  #150 (line in Coconut source)


@_coconut_tco  #158 (line in Coconut source)
def srem(key: ByteString, members: _coconut.typing.Sequence[ByteString]) -> Returning[int]:  #158 (line in Coconut source)
    """
    srem :: RedisCtx m f => ByteString -> NonEmpty ByteString -> m (f Integer)
    -- where N is the number of members to be removed
    """  #162 (line in Coconut source)
    return _coconut_tail_call_of(sendRequest)(int, ["SREM", key, *members])  #163 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(srem)  #158 (line in Coconut source)


@_coconut_tco  #166 (line in Coconut source)
def sscan(key: ByteString, cursor: Cursor) -> Returning[(_coconut.typing.Tuple[Cursor, _coconut.typing.Sequence[bytes]])]:  #166 (line in Coconut source)
    """
    sscan :: RedisCtx m f => ByteString -> Cursor -> m (f (Cursor, [ByteString]))
    -- incrementally iterate Set elements
    """  #170 (line in Coconut source)
    return _coconut_tail_call_of(sscanOpts)(key, cursor, defaultScanOpts)  #171 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(sscan)  #166 (line in Coconut source)


@_coconut_tco  #174 (line in Coconut source)
def sscanOpts(  #174 (line in Coconut source)
    key: ByteString,  #175 (line in Coconut source)
    cursor: Cursor,  #176 (line in Coconut source)
    opts: ScanOpts  #177 (line in Coconut source)
    ) -> Returning[(_coconut.typing.Tuple[Cursor, _coconut.typing.Sequence[bytes]])]:  #178 (line in Coconut source)
    """
    sscanOpts :: RedisCtx m f => ByteString -> Cursor -> ScanOpts -> m (f (Cursor, [ByteString]))
    -- incrementally iterate Set elements
    """  #182 (line in Coconut source)
    _coconut_type_expr_6 = lambda: not TYPE_CHECKING and (_coconut.typing.Tuple[Cursor, _coconut.typing.Sequence[bytes]])  #183 (line in Coconut source)
    return _coconut_tail_call_of(sendRequest)(_coconut.Annotated['(_coconut.tuple[Cursor, _coconut.typing.Sequence[bytes]])', _coconut_type_expr_6], _addScanOpts(["SSCAN", key, cursor], opts))  #183 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(sscanOpts)  #174 (line in Coconut source)


@_coconut_tco  #186 (line in Coconut source)
def sunion(keys: _coconut.typing.Sequence[ByteString]) -> Returning[_coconut.typing.Sequence[bytes]]:  #186 (line in Coconut source)
    """
    sunion :: RedisCtx m f => NonEmpty ByteString -> m (f [ByteString])
    -- add multiple sets
    """  #190 (line in Coconut source)
    _coconut_type_expr_7 = lambda: not TYPE_CHECKING and _coconut.typing.Sequence[bytes]  #191 (line in Coconut source)
    return _coconut_tail_call_of(sendRequest)(_coconut.Annotated['_coconut.typing.Sequence[bytes]', _coconut_type_expr_7], ["SUNION", *keys])  #191 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(sunion)  #186 (line in Coconut source)


@_coconut_tco  #194 (line in Coconut source)
def sunionstore(destination: ByteString, keys: _coconut.typing.Sequence[ByteString]) -> Returning[int]:  #194 (line in Coconut source)
    """
    sunionstore :: RedisCtx m f => ByteString -> NonEmpty ByteString -> m (f Integer)
    -- add multiple sets and store the resulting set in a key
    """  #198 (line in Coconut source)
    return _coconut_tail_call_of(sendRequest)(int, ["SUNIONSTORE", destination, *keys])  #199 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(sunionstore)  #194 (line in Coconut source)


__all__ = [  #202 (line in Coconut source)
    "sadd",  #203 (line in Coconut source)
    "scard",  #204 (line in Coconut source)
    "sdiff",  #205 (line in Coconut source)
    "sdiffstore",  #206 (line in Coconut source)
    "sinter",  #207 (line in Coconut source)
    "sintercard",  #208 (line in Coconut source)
    "SintercardOpts",  #209 (line in Coconut source)
    "defaultSintercardOpts",  #210 (line in Coconut source)
    "sintercardOpts",  #211 (line in Coconut source)
    "sinterstore",  #212 (line in Coconut source)
    "sismember",  #213 (line in Coconut source)
    "smembers",  #214 (line in Coconut source)
    "smismember",  #215 (line in Coconut source)
    "smove",  #216 (line in Coconut source)
    "spop",  #217 (line in Coconut source)
    "spopN",  #218 (line in Coconut source)
    "srandmember",  #219 (line in Coconut source)
    "srandmemberN",  #220 (line in Coconut source)
    "srem",  #221 (line in Coconut source)
    "sscan",  #222 (line in Coconut source)
    "sscanOpts",  #223 (line in Coconut source)
    "sunion",  #224 (line in Coconut source)
    "sunionstore"]  #225 (line in Coconut source)
