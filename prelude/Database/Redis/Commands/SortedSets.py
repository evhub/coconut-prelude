#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x4f017c22

# Compiled with Coconut version 3.4.0-post_dev144
# This file was compiled from ../../../../prelude-source/Database/Redis/Commands/SortedSets.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Database.Redis.Commands.SortedSets: sets whose members have scores, which
they're sorted by.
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



if TYPE_CHECKING:  #6 (line in Coconut source)
    import typing as T  #6 (line in Coconut source)
else:  #6 (line in Coconut source)
    try:  #6 (line in Coconut source)
        T = _coconut.typing  #6 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #6 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #6 (line in Coconut source)

from prelude.base.types import Maybe  #8 (line in Coconut source)
from prelude.base.types import nothing  #8 (line in Coconut source)
from prelude.Database.Redis.Commands.Keys import _addScanOpts  #9 (line in Coconut source)
from prelude.Database.Redis.Commands.Keys import Cursor  #9 (line in Coconut source)
from prelude.Database.Redis.Commands.Keys import defaultScanOpts  #9 (line in Coconut source)
from prelude.Database.Redis.Commands.Keys import ScanOpts  #9 (line in Coconut source)
from prelude.Database.Redis.Commands.Strings import Condition  #12 (line in Coconut source)
from prelude.Database.Redis.Commands.Strings import SizeCondition  #12 (line in Coconut source)
from prelude.Database.Redis.Core import Returning  #13 (line in Coconut source)
from prelude.Database.Redis.Core import sendRequest  #13 (line in Coconut source)
from prelude.Database.Redis.Types import pair  #14 (line in Coconut source)
from prelude.Database.Redis.Types import ByteString  #14 (line in Coconut source)
from prelude.Database.Redis.Types import encode  #14 (line in Coconut source)
from prelude.Database.Redis.Types import flag  #14 (line in Coconut source)
from prelude.Database.Redis.Types import option  #14 (line in Coconut source)


@_coconut_tco  #17 (line in Coconut source)
def bzpopmax(  #17 (line in Coconut source)
    keys: _coconut.typing.Sequence[ByteString],  #18 (line in Coconut source)
    timeout: float  #19 (line in Coconut source)
    ) -> Returning[Maybe[(_coconut.typing.Tuple[bytes, bytes, float])]]:  #20 (line in Coconut source)
    """
    bzpopmax :: RedisCtx m f => NonEmpty ByteString -> Double -> m (f (Maybe (ByteString,
        ByteString, Double)))
    -- remove and return the member with the highest score from one or more sorted
    --  sets, or block until one is available
    """  #26 (line in Coconut source)
    _coconut_type_expr_0 = lambda: not TYPE_CHECKING and Maybe[(_coconut.typing.Tuple[bytes, bytes, float])]  #27 (line in Coconut source)
    return _coconut_tail_call_of(sendRequest)(_coconut.Annotated['Maybe[(_coconut.tuple[bytes, bytes, float])]', _coconut_type_expr_0], ["BZPOPMAX", *keys, timeout])  #27 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(bzpopmax)  #17 (line in Coconut source)


@_coconut_tco  #30 (line in Coconut source)
def bzpopmin(  #30 (line in Coconut source)
    keys: _coconut.typing.Sequence[ByteString],  #31 (line in Coconut source)
    timeout: float  #32 (line in Coconut source)
    ) -> Returning[Maybe[(_coconut.typing.Tuple[bytes, bytes, float])]]:  #33 (line in Coconut source)
    """
    bzpopmin :: RedisCtx m f => NonEmpty ByteString -> Double -> m (f (Maybe (ByteString,
        ByteString, Double)))
    -- remove and return the member with the lowest score from one or more sorted
    --  sets, or block until one is available
    """  #39 (line in Coconut source)
    _coconut_type_expr_1 = lambda: not TYPE_CHECKING and Maybe[(_coconut.typing.Tuple[bytes, bytes, float])]  #40 (line in Coconut source)
    return _coconut_tail_call_of(sendRequest)(_coconut.Annotated['Maybe[(_coconut.tuple[bytes, bytes, float])]', _coconut_type_expr_1], ["BZPOPMIN", *keys, timeout])  #40 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(bzpopmin)  #30 (line in Coconut source)


class ZaddOpts(_coconut.NamedTuple("ZaddOpts", [("zaddCondition", 'Maybe[Condition]'), ("zaddSizeCondition", 'Maybe[SizeCondition]'), ("zaddChange", 'bool'), ("zaddIncrement", 'bool')])):  #43 (line in Coconut source)
    """
    data ZaddOpts = ZaddOpts {..}
    -- add one or more members to a sorted set, or update its score if it already
    --  exists
    """  #53 (line in Coconut source)


    #: defaultZaddOpts :: ZaddOpts
    __slots__ = ()  #43 (line in Coconut source)
    _coconut_is_data = True  #43 (line in Coconut source)
    __match_args__ = ('zaddCondition', 'zaddSizeCondition', 'zaddChange', 'zaddIncrement')  #43 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #43 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #43 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #43 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #43 (line in Coconut source)
    def __eq__(self, other):  #43 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #43 (line in Coconut source)
    def __hash__(self):  #43 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #43 (line in Coconut source)
    if not TYPE_CHECKING:  #43 (line in Coconut source)
        zaddCondition: Maybe[Condition]  #43 (line in Coconut source)
        zaddSizeCondition: Maybe[SizeCondition]  #43 (line in Coconut source)
        zaddChange: bool  #43 (line in Coconut source)
        zaddIncrement: bool  #43 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #43 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #43 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #43 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #43 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #43 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (zaddCondition, zaddSizeCondition, zaddChange, zaddIncrement,) = _coconut.data_field_getters(4)  #43 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #43 (line in Coconut source)
    def __new__(cls,  #43 (line in Coconut source)
        zaddCondition: Maybe[Condition]=nothing,  #44 (line in Coconut source)
        zaddSizeCondition: Maybe[SizeCondition]=nothing,  #45 (line in Coconut source)
        zaddChange: bool=False,  #46 (line in Coconut source)
        zaddIncrement: bool=False):  #47 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (zaddCondition, zaddSizeCondition, zaddChange, zaddIncrement))  #43 (line in Coconut source)
    if not TYPE_CHECKING:  #43 (line in Coconut source)
        _coconut_data_defaults = {0: __new__.__defaults__[0], 1: __new__.__defaults__[1], 2: __new__.__defaults__[2], 3: __new__.__defaults__[3]}  #43 (line in Coconut source)
        _field_defaults = {"zaddCondition": __new__.__defaults__[0], "zaddSizeCondition": __new__.__defaults__[1], "zaddChange": __new__.__defaults__[2], "zaddIncrement": __new__.__defaults__[3]}  #43 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('zaddCondition', 'zaddSizeCondition', 'zaddChange', 'zaddIncrement'))  #43 (line in Coconut source)

defaultZaddOpts: ZaddOpts = ZaddOpts()  #57 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #57 (line in Coconut source)


@_coconut_tco  #60 (line in Coconut source)
def zadd(key: ByteString, scoreMembers: _coconut.typing.Sequence[(_coconut.typing.Tuple[float, ByteString])]) -> Returning[int]:  #60 (line in Coconut source)
    """
    zadd :: RedisCtx m f => ByteString -> [(Double, ByteString)] -> m (f Integer)
    -- add one or more members to a sorted set, or update its score if it already
    --  exists
    """  #65 (line in Coconut source)
    return _coconut_tail_call_of(zaddOpts)(key, scoreMembers, defaultZaddOpts)  #66 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(zadd)  #60 (line in Coconut source)


@_coconut_tco  #69 (line in Coconut source)
def zaddOpts(  #69 (line in Coconut source)
    key: ByteString,  #70 (line in Coconut source)
    scoreMembers: _coconut.typing.Sequence[(_coconut.typing.Tuple[float, ByteString])],  #71 (line in Coconut source)
    opts: ZaddOpts  #72 (line in Coconut source)
    ) -> Returning[int]:  #73 (line in Coconut source)
    """
    zaddOpts :: RedisCtx m f => ByteString -> [(Double, ByteString)] -> ZaddOpts -> m (f Integer)
    """  #76 (line in Coconut source)
    return _coconut_tail_call_of(sendRequest)(  #77 (line in Coconut source)
        int, [  #78 (line in Coconut source)
            "ZADD",  #80 (line in Coconut source)
            key,  #81 (line in Coconut source)
            *option(opts.zaddCondition),  #82 (line in Coconut source)
            *option(opts.zaddSizeCondition),  #83 (line in Coconut source)
            *flag(opts.zaddChange, "CH"),  #84 (line in Coconut source)
            *flag(opts.zaddIncrement, "INCR"),  #85 (line in Coconut source)
            *flatten(scoreMembers)])  #86 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(zaddOpts)  #69 (line in Coconut source)


@_coconut_tco  #91 (line in Coconut source)
def zcard(key: ByteString) -> Returning[int]:  #91 (line in Coconut source)
    """
    zcard :: RedisCtx m f => ByteString -> m (f Integer)
    -- get the number of members in a sorted set
    """  #95 (line in Coconut source)
    return _coconut_tail_call_of(sendRequest)(int, ["ZCARD", key])  #96 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(zcard)  #91 (line in Coconut source)


@_coconut_tco  #99 (line in Coconut source)
def zcount(key: ByteString, min_: float, max_: float) -> Returning[int]:  #99 (line in Coconut source)
    """
    zcount :: RedisCtx m f => ByteString -> Double -> Double -> m (f Integer)
    -- count the members in a sorted set with scores within the given values
    """  #103 (line in Coconut source)
    return _coconut_tail_call_of(sendRequest)(int, ["ZCOUNT", key, min_, max_])  #104 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(zcount)  #99 (line in Coconut source)


def _zAggregateKeysArgs(cmd: ByteString, keys: _coconut.typing.Sequence[ByteString]) -> T.List[T.Any]:  #107 (line in Coconut source)
    return [cmd, len(keys), *keys]  #108 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_zAggregateKeysArgs)  #107 (line in Coconut source)


@_coconut_tco  #111 (line in Coconut source)
def zdiff(keys: _coconut.typing.Sequence[ByteString]) -> Returning[_coconut.typing.Sequence[bytes]]:  #111 (line in Coconut source)
    """
    zdiff :: RedisCtx m f => NonEmpty ByteString -> m (f [ByteString])
    -- returns the difference between multiple sorted sets
    """  #115 (line in Coconut source)
    _coconut_type_expr_2 = lambda: not TYPE_CHECKING and _coconut.typing.Sequence[bytes]  #116 (line in Coconut source)
    return _coconut_tail_call_of(sendRequest)(_coconut.Annotated['_coconut.typing.Sequence[bytes]', _coconut_type_expr_2], _zAggregateKeysArgs("ZDIFF", keys))  #116 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(zdiff)  #111 (line in Coconut source)


@_coconut_tco  #119 (line in Coconut source)
def zdiffWithscores(keys: _coconut.typing.Sequence[ByteString]) -> Returning[_coconut.typing.Sequence[(_coconut.typing.Tuple[bytes, float])]]:  #119 (line in Coconut source)
    """
    zdiffWithscores :: RedisCtx m f => NonEmpty ByteString -> m (f [(ByteString, Double)])
    -- returns the difference between multiple sorted sets with scores
    """  #123 (line in Coconut source)
    _coconut_type_expr_3 = lambda: not TYPE_CHECKING and _coconut.typing.Sequence[(_coconut.typing.Tuple[bytes, float])]  #124 (line in Coconut source)
    return _coconut_tail_call_of(sendRequest)(_coconut.Annotated['_coconut.typing.Sequence[(_coconut.tuple[bytes, float])]', _coconut_type_expr_3]  #124 (line in Coconut source)
        , [*_zAggregateKeysArgs("ZDIFF", keys), "WITHSCORES"])  #125 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(zdiffWithscores)  #119 (line in Coconut source)


@_coconut_tco  #129 (line in Coconut source)
def zdiffstore(destination: ByteString, keys: _coconut.typing.Sequence[ByteString]) -> Returning[int]:  #129 (line in Coconut source)
    """
    zdiffstore :: RedisCtx m f => ByteString -> NonEmpty ByteString -> m (f Integer)
    -- stores the difference of multiple sorted sets in a key
    """  #133 (line in Coconut source)
    return _coconut_tail_call_of(sendRequest)(int, ["ZDIFFSTORE", destination, len(keys), *keys])  #134 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(zdiffstore)  #129 (line in Coconut source)


@_coconut_tco  #137 (line in Coconut source)
def zincrby(key: ByteString, increment: int, member: ByteString) -> Returning[float]:  #137 (line in Coconut source)
    """
    zincrby :: RedisCtx m f => ByteString -> Integer -> ByteString -> m (f Double)
    -- increment the score of a member in a sorted set
    """  #141 (line in Coconut source)
    return _coconut_tail_call_of(sendRequest)(float, ["ZINCRBY", key, increment, member])  #142 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(zincrby)  #137 (line in Coconut source)


class _coconut_union_Aggregate(_coconut.union_base):  #145 (line in Coconut source)
    """
    data Aggregate = Sum | Min | Max
    """  #148 (line in Coconut source)
    __slots__ = ()  #145 (line in Coconut source)
    if TYPE_CHECKING:  #145 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[Sum], _coconut.typing.Type[Min], _coconut.typing.Type[Max]], ...]]'  #145 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_Aggregate]]'  #145 (line in Coconut source)
    else:  #145 (line in Coconut source)
        _coconut_union_variants = ('Sum', 'Min', 'Max')  #145 (line in Coconut source)

    if TYPE_CHECKING:  #154 (line in Coconut source)
        def __encode__(self: Aggregate) -> bytes:  # pyright: ignore[reportGeneralTypeIssues]  #154 (line in Coconut source)

            def _coconut_case_def_exhaustiveness_check_0_0() -> None:  #154 (line in Coconut source)
                if _coconut.isinstance(self, Sum) or _coconut.isinstance(self, Min) or _coconut.isinstance(self, Max):  #154 (line in Coconut source)
                    pass  #154 (line in Coconut source)
                else:  #154 (line in Coconut source)
                    _coconut.match_must_be_total(self)  #154 (line in Coconut source)
            if _coconut.isinstance(self, Sum):  #156 (line in Coconut source)
                return b"SUM"  #156 (line in Coconut source)
            if _coconut.isinstance(self, Min):  #157 (line in Coconut source)
                return b"MIN"  #157 (line in Coconut source)
            if _coconut.isinstance(self, Max):  #158 (line in Coconut source)
                return b"MAX"  #158 (line in Coconut source)


            raise _coconut.NotImplementedError  #154 (line in Coconut source)
    else:  #154 (line in Coconut source)
        @_coconut_match_params('1 self', {"return": 'bytes'}, classdict=_coconut.locals())  #154 (line in Coconut source)
        def __encode__(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #154 (line in Coconut source)

            _coconut_match_check_0 = False  # type: _coconut.bool  #154 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #154 (line in Coconut source)
            if _coconut_match_first_arg is not _coconut_sentinel:  #154 (line in Coconut source)
                _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #154 (line in Coconut source)
            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #154 (line in Coconut source)
            if not _coconut_match_check_0:  #156 (line in Coconut source)
                if _coconut_match_args_len == 1:  #156 (line in Coconut source)
                    _coconut_match_temp_0 = _coconut_match_args[0]  #156 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_0, Sum):  #156 (line in Coconut source)
                        _coconut_match_temp_1 = _coconut_match_temp_0 if _coconut_type(_coconut_match_temp_0) is Sum and _coconut.len(_coconut_match_temp_0) == 0 else _coconut_match_data_fields(_coconut_match_temp_0, Sum, 'Sum', 0)  #156 (line in Coconut source)
                        if _coconut_match_temp_1 is not None:  #156 (line in Coconut source)
                            if not _coconut_match_kwargs:  #156 (line in Coconut source)
                                _coconut_match_check_0 = True  #156 (line in Coconut source)
                if _coconut_match_check_0:  #156 (line in Coconut source)

                    return b"SUM"  #156 (line in Coconut source)

            if not _coconut_match_check_0:  #157 (line in Coconut source)
                if _coconut_match_args_len == 1:  #157 (line in Coconut source)
                    _coconut_match_temp_2 = _coconut_match_args[0]  #157 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_2, Min):  #157 (line in Coconut source)
                        _coconut_match_temp_3 = _coconut_match_temp_2 if _coconut_type(_coconut_match_temp_2) is Min and _coconut.len(_coconut_match_temp_2) == 0 else _coconut_match_data_fields(_coconut_match_temp_2, Min, 'Min', 0)  #157 (line in Coconut source)
                        if _coconut_match_temp_3 is not None:  #157 (line in Coconut source)
                            if not _coconut_match_kwargs:  #157 (line in Coconut source)
                                _coconut_match_check_0 = True  #157 (line in Coconut source)
                if _coconut_match_check_0:  #157 (line in Coconut source)

                    return b"MIN"  #157 (line in Coconut source)

            if not _coconut_match_check_0:  #158 (line in Coconut source)
                if _coconut_match_args_len == 1:  #158 (line in Coconut source)
                    _coconut_match_temp_4 = _coconut_match_args[0]  #158 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_4, Max):  #158 (line in Coconut source)
                        _coconut_match_temp_5 = _coconut_match_temp_4 if _coconut_type(_coconut_match_temp_4) is Max and _coconut.len(_coconut_match_temp_4) == 0 else _coconut_match_data_fields(_coconut_match_temp_4, Max, 'Max', 0)  #158 (line in Coconut source)
                        if _coconut_match_temp_5 is not None:  #158 (line in Coconut source)
                            if not _coconut_match_kwargs:  #158 (line in Coconut source)
                                _coconut_match_check_0 = True  #158 (line in Coconut source)
                if _coconut_match_check_0:  #158 (line in Coconut source)

                    return b"MAX"  #158 (line in Coconut source)



            if _coconut_match_check_0 is False:  #154 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def __encode__', _coconut_match_args, _coconut_match_kwargs)  #154 (line in Coconut source)




    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #145 (line in Coconut source)
if not TYPE_CHECKING: _coconut_union_Aggregate = _coconut.class_named(_coconut_py_str('Aggregate'))(_coconut_union_Aggregate)  #145 (line in Coconut source)
class Sum(_coconut_union_Aggregate, _coconut.collections.namedtuple("Sum", ()), _coconut.union_variant):  #149 (line in Coconut source)
    __slots__ = ()  #149 (line in Coconut source)
    _coconut_is_data = True  #149 (line in Coconut source)
    __match_args__ = ()  #149 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #149 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #149 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #149 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #149 (line in Coconut source)
    def __eq__(self, other):  #149 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #149 (line in Coconut source)
    def __hash__(self):  #149 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #149 (line in Coconut source)
    if not TYPE_CHECKING:  #149 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #149 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #149 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #149 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #149 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #149 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #149 (line in Coconut source)

class Min(_coconut_union_Aggregate, _coconut.collections.namedtuple("Min", ()), _coconut.union_variant):  #150 (line in Coconut source)
    __slots__ = ()  #150 (line in Coconut source)
    _coconut_is_data = True  #150 (line in Coconut source)
    __match_args__ = ()  #150 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #150 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #150 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #150 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #150 (line in Coconut source)
    def __eq__(self, other):  #150 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #150 (line in Coconut source)
    def __hash__(self):  #150 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #150 (line in Coconut source)
    if not TYPE_CHECKING:  #150 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #150 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #150 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #150 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #150 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #150 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #150 (line in Coconut source)

class Max(_coconut_union_Aggregate, _coconut.collections.namedtuple("Max", ()), _coconut.union_variant):  #151 (line in Coconut source)
    __slots__ = ()  #151 (line in Coconut source)
    _coconut_is_data = True  #151 (line in Coconut source)
    __match_args__ = ()  #151 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #151 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #151 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #151 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #151 (line in Coconut source)
    def __eq__(self, other):  #151 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #151 (line in Coconut source)
    def __hash__(self):  #151 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #151 (line in Coconut source)
    if not TYPE_CHECKING:  #151 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #151 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #151 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #151 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #151 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #151 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #151 (line in Coconut source)


if TYPE_CHECKING:  #145 (line in Coconut source)
    Aggregate: _coconut.typing.TypeAlias = Sum | Min | Max  #145 (line in Coconut source)
else:  #145 (line in Coconut source)
    _coconut_union_Aggregate.__union_variants__ = (Sum, Min, Max)  #145 (line in Coconut source)
    _coconut_union_Aggregate.__union__ = _coconut_union_Aggregate  #145 (line in Coconut source)
    Aggregate = _coconut_union_Aggregate  #145 (line in Coconut source)

class _coconut_union_ZPopMinMax(_coconut.union_base):  #161 (line in Coconut source)
    """
    data ZPopMinMax = ZPopMin | ZPopMax
    """  #164 (line in Coconut source)
    __slots__ = ()  #161 (line in Coconut source)
    if TYPE_CHECKING:  #161 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[ZPopMin], _coconut.typing.Type[ZPopMax]], ...]]'  #161 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_ZPopMinMax]]'  #161 (line in Coconut source)
    else:  #161 (line in Coconut source)
        _coconut_union_variants = ('ZPopMin', 'ZPopMax')  #161 (line in Coconut source)

    if TYPE_CHECKING:  #169 (line in Coconut source)
        def __encode__(self: ZPopMinMax) -> bytes:  # pyright: ignore[reportGeneralTypeIssues]  #169 (line in Coconut source)

            def _coconut_case_def_exhaustiveness_check_0_1() -> None:  #169 (line in Coconut source)
                if _coconut.isinstance(self, ZPopMin) or _coconut.isinstance(self, ZPopMax):  #169 (line in Coconut source)
                    pass  #169 (line in Coconut source)
                else:  #169 (line in Coconut source)
                    _coconut.match_must_be_total(self)  #169 (line in Coconut source)
            if _coconut.isinstance(self, ZPopMin):  #171 (line in Coconut source)
                return b"MIN"  #171 (line in Coconut source)
            if _coconut.isinstance(self, ZPopMax):  #172 (line in Coconut source)
                return b"MAX"  #172 (line in Coconut source)


            raise _coconut.NotImplementedError  #169 (line in Coconut source)
    else:  #169 (line in Coconut source)
        @_coconut_match_params('1 self', {"return": 'bytes'}, classdict=_coconut.locals())  #169 (line in Coconut source)
        def __encode__(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #169 (line in Coconut source)

            _coconut_match_check_1 = False  # type: _coconut.bool  #169 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #169 (line in Coconut source)
            if _coconut_match_first_arg is not _coconut_sentinel:  #169 (line in Coconut source)
                _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #169 (line in Coconut source)
            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #169 (line in Coconut source)
            if not _coconut_match_check_1:  #171 (line in Coconut source)
                if _coconut_match_args_len == 1:  #171 (line in Coconut source)
                    _coconut_match_temp_6 = _coconut_match_args[0]  #171 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_6, ZPopMin):  #171 (line in Coconut source)
                        _coconut_match_temp_7 = _coconut_match_temp_6 if _coconut_type(_coconut_match_temp_6) is ZPopMin and _coconut.len(_coconut_match_temp_6) == 0 else _coconut_match_data_fields(_coconut_match_temp_6, ZPopMin, 'ZPopMin', 0)  #171 (line in Coconut source)
                        if _coconut_match_temp_7 is not None:  #171 (line in Coconut source)
                            if not _coconut_match_kwargs:  #171 (line in Coconut source)
                                _coconut_match_check_1 = True  #171 (line in Coconut source)
                if _coconut_match_check_1:  #171 (line in Coconut source)

                    return b"MIN"  #171 (line in Coconut source)

            if not _coconut_match_check_1:  #172 (line in Coconut source)
                if _coconut_match_args_len == 1:  #172 (line in Coconut source)
                    _coconut_match_temp_8 = _coconut_match_args[0]  #172 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_8, ZPopMax):  #172 (line in Coconut source)
                        _coconut_match_temp_9 = _coconut_match_temp_8 if _coconut_type(_coconut_match_temp_8) is ZPopMax and _coconut.len(_coconut_match_temp_8) == 0 else _coconut_match_data_fields(_coconut_match_temp_8, ZPopMax, 'ZPopMax', 0)  #172 (line in Coconut source)
                        if _coconut_match_temp_9 is not None:  #172 (line in Coconut source)
                            if not _coconut_match_kwargs:  #172 (line in Coconut source)
                                _coconut_match_check_1 = True  #172 (line in Coconut source)
                if _coconut_match_check_1:  #172 (line in Coconut source)

                    return b"MAX"  #172 (line in Coconut source)



            if _coconut_match_check_1 is False:  #169 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def __encode__', _coconut_match_args, _coconut_match_kwargs)  #169 (line in Coconut source)




    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #161 (line in Coconut source)
if not TYPE_CHECKING: _coconut_union_ZPopMinMax = _coconut.class_named(_coconut_py_str('ZPopMinMax'))(_coconut_union_ZPopMinMax)  #161 (line in Coconut source)
class ZPopMin(_coconut_union_ZPopMinMax, _coconut.collections.namedtuple("ZPopMin", ()), _coconut.union_variant):  #165 (line in Coconut source)
    __slots__ = ()  #165 (line in Coconut source)
    _coconut_is_data = True  #165 (line in Coconut source)
    __match_args__ = ()  #165 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #165 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #165 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #165 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #165 (line in Coconut source)
    def __eq__(self, other):  #165 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #165 (line in Coconut source)
    def __hash__(self):  #165 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #165 (line in Coconut source)
    if not TYPE_CHECKING:  #165 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #165 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #165 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #165 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #165 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #165 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #165 (line in Coconut source)

class ZPopMax(_coconut_union_ZPopMinMax, _coconut.collections.namedtuple("ZPopMax", ()), _coconut.union_variant):  #166 (line in Coconut source)
    __slots__ = ()  #166 (line in Coconut source)
    _coconut_is_data = True  #166 (line in Coconut source)
    __match_args__ = ()  #166 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #166 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #166 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #166 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #166 (line in Coconut source)
    def __eq__(self, other):  #166 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #166 (line in Coconut source)
    def __hash__(self):  #166 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #166 (line in Coconut source)
    if not TYPE_CHECKING:  #166 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #166 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #166 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #166 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #166 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #166 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #166 (line in Coconut source)


if TYPE_CHECKING:  #161 (line in Coconut source)
    ZPopMinMax: _coconut.typing.TypeAlias = ZPopMin | ZPopMax  #161 (line in Coconut source)
else:  #161 (line in Coconut source)
    _coconut_union_ZPopMinMax.__union_variants__ = (ZPopMin, ZPopMax)  #161 (line in Coconut source)
    _coconut_union_ZPopMinMax.__union__ = _coconut_union_ZPopMinMax  #161 (line in Coconut source)
    ZPopMinMax = _coconut_union_ZPopMinMax  #161 (line in Coconut source)

class ZPopResponse(_coconut.NamedTuple("ZPopResponse", [("zPopResponseKey", 'Maybe[bytes]'), ("zPopResponseValues", '_coconut.typing.Sequence[(_coconut.typing.Tuple[bytes, float])]')])):  #175 (line in Coconut source)
    """
    data ZPopResponse = ZPopResponse {..}
    """  #178 (line in Coconut source)


    __slots__ = ()  #175 (line in Coconut source)
    _coconut_is_data = True  #175 (line in Coconut source)
    __match_args__ = ('zPopResponseKey', 'zPopResponseValues')  #175 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #175 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #175 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #175 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #175 (line in Coconut source)
    def __eq__(self, other):  #175 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #175 (line in Coconut source)
    def __hash__(self):  #175 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #175 (line in Coconut source)
    if not TYPE_CHECKING:  #175 (line in Coconut source)
        zPopResponseKey: Maybe[bytes]  #175 (line in Coconut source)
        zPopResponseValues: _coconut.typing.Sequence[(_coconut.typing.Tuple[bytes, float])]  #175 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #175 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #175 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #175 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #175 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #175 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (zPopResponseKey, zPopResponseValues,) = _coconut.data_field_getters(2)  #175 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #175 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('zPopResponseKey', 'zPopResponseValues'))  #175 (line in Coconut source)

@_coconut_tco  #181 (line in Coconut source)
def zmpop(keys: _coconut.typing.Sequence[ByteString], where_: ZPopMinMax) -> Returning[Maybe[ZPopResponse]]:  #181 (line in Coconut source)
    """
    zmpop :: RedisCtx m f => NonEmpty ByteString -> ZPopMinMax -> m (f (Maybe ZPopResponse))
    -- removes and returns member-score pairs from the first non-empty sorted set
    --  from a list of keys
    """  #186 (line in Coconut source)
    return _coconut_tail_call_of(zmpopCount)(keys, where_, 1)  #187 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(zmpop)  #181 (line in Coconut source)


@_coconut_tco  #190 (line in Coconut source)
def zmpopCount(  #190 (line in Coconut source)
    keys: _coconut.typing.Sequence[ByteString],  #191 (line in Coconut source)
    where_: ZPopMinMax,  #192 (line in Coconut source)
    count: int  #193 (line in Coconut source)
    ) -> Returning[Maybe[ZPopResponse]]:  #194 (line in Coconut source)
    """
    zmpopCount :: RedisCtx m f => NonEmpty ByteString -> ZPopMinMax -> Integer -> m (f (Maybe ZPopResponse))
    -- removes and returns member-score pairs from the first non-empty sorted set
    --  from a list of keys
    """  #199 (line in Coconut source)
    return _coconut_tail_call_of(sendRequest)(Maybe[ZPopResponse], ["ZMPOP", len(keys), *keys, where_, "COUNT", count])  #200 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(zmpopCount)  #190 (line in Coconut source)


@_coconut_tco  #203 (line in Coconut source)
def bzmpop(  #203 (line in Coconut source)
    timeout: float,  #204 (line in Coconut source)
    keys: _coconut.typing.Sequence[ByteString],  #205 (line in Coconut source)
    where_: ZPopMinMax  #206 (line in Coconut source)
    ) -> Returning[Maybe[ZPopResponse]]:  #207 (line in Coconut source)
    """
    bzmpop :: RedisCtx m f => Double -> NonEmpty ByteString -> ZPopMinMax -> m (f (Maybe ZPopResponse))
    -- removes and returns member-score pairs from the first non-empty sorted set
    --  from a list of keys, or blocks until one is available
    """  #212 (line in Coconut source)
    return _coconut_tail_call_of(bzmpopCount)(timeout, keys, where_, 1)  #213 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(bzmpop)  #203 (line in Coconut source)


@_coconut_tco  #216 (line in Coconut source)
def bzmpopCount(  #216 (line in Coconut source)
    timeout: float,  #217 (line in Coconut source)
    keys: _coconut.typing.Sequence[ByteString],  #218 (line in Coconut source)
    where_: ZPopMinMax,  #219 (line in Coconut source)
    count: int  #220 (line in Coconut source)
    ) -> Returning[Maybe[ZPopResponse]]:  #221 (line in Coconut source)
    """
    bzmpopCount :: RedisCtx m f => Double -> NonEmpty ByteString -> ZPopMinMax -> Integer -> m (f
        (Maybe ZPopResponse))
    -- removes and returns member-score pairs from the first non-empty sorted set
    --  from a list of keys, or blocks until one is available
    """  #227 (line in Coconut source)
    return _coconut_tail_call_of(sendRequest)(  #228 (line in Coconut source)
        Maybe[ZPopResponse],  #229 (line in Coconut source)
        ["BZMPOP", timeout, len(keys), *keys, where_, "COUNT", count])  #230 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(bzmpopCount)  #216 (line in Coconut source)


class ZAggregateOpts(_coconut.NamedTuple("ZAggregateOpts", [("zAggregateWeights", '_coconut.typing.Sequence[float]'), ("zAggregateAggregate", 'Aggregate')])):  #234 (line in Coconut source)
    """
    data ZAggregateOpts = ZAggregateOpts {..}
    """  #240 (line in Coconut source)


    #: defaultZAggregateOpts :: ZAggregateOpts
    __slots__ = ()  #234 (line in Coconut source)
    _coconut_is_data = True  #234 (line in Coconut source)
    __match_args__ = ('zAggregateWeights', 'zAggregateAggregate')  #234 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #234 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #234 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #234 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #234 (line in Coconut source)
    def __eq__(self, other):  #234 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #234 (line in Coconut source)
    def __hash__(self):  #234 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #234 (line in Coconut source)
    if not TYPE_CHECKING:  #234 (line in Coconut source)
        zAggregateWeights: _coconut.typing.Sequence[float]  #234 (line in Coconut source)
        zAggregateAggregate: Aggregate  #234 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #234 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #234 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #234 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #234 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #234 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (zAggregateWeights, zAggregateAggregate,) = _coconut.data_field_getters(2)  #234 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #234 (line in Coconut source)
    def __new__(cls,  #234 (line in Coconut source)
        zAggregateWeights: _coconut.typing.Sequence[float]=[],  #235 (line in Coconut source)
        zAggregateAggregate: Aggregate=Sum()):  #236 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (zAggregateWeights, zAggregateAggregate))  #234 (line in Coconut source)
    if not TYPE_CHECKING:  #234 (line in Coconut source)
        _coconut_data_defaults = {0: __new__.__defaults__[0], 1: __new__.__defaults__[1]}  #234 (line in Coconut source)
        _field_defaults = {"zAggregateWeights": __new__.__defaults__[0], "zAggregateAggregate": __new__.__defaults__[1]}  #234 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('zAggregateWeights', 'zAggregateAggregate'))  #234 (line in Coconut source)

defaultZAggregateOpts: ZAggregateOpts = ZAggregateOpts()  #244 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #244 (line in Coconut source)


@_coconut_tco  #247 (line in Coconut source)
def zinter(keys: _coconut.typing.Sequence[ByteString]) -> Returning[_coconut.typing.Sequence[bytes]]:  #247 (line in Coconut source)
    """
    zinter :: RedisCtx m f => NonEmpty ByteString -> m (f [ByteString])
    -- returns the intersection of multiple sorted sets
    """  #251 (line in Coconut source)
    return _coconut_tail_call_of(zinterOpts)(keys, defaultZAggregateOpts)  #252 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(zinter)  #247 (line in Coconut source)


@_coconut_tco  #255 (line in Coconut source)
def zinterWithscores(keys: _coconut.typing.Sequence[ByteString]) -> Returning[_coconut.typing.Sequence[(_coconut.typing.Tuple[bytes, float])]]:  #255 (line in Coconut source)
    """
    zinterWithscores :: RedisCtx m f => NonEmpty ByteString -> m (f [(ByteString, Double)])
    -- returns the intersection of multiple sorted sets with scores
    """  #259 (line in Coconut source)
    return _coconut_tail_call_of(zinterWithscoresOpts)(keys, defaultZAggregateOpts)  #260 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(zinterWithscores)  #255 (line in Coconut source)


def _zAggregateInternalArgs(  #263 (line in Coconut source)
    cmd: ByteString,  #264 (line in Coconut source)
    keys: _coconut.typing.Sequence[ByteString],  #265 (line in Coconut source)
    opts: ZAggregateOpts,  #266 (line in Coconut source)
    withScores: bool  #267 (line in Coconut source)
    ) -> T.List[T.Any]:  #268 (line in Coconut source)
    return [  #269 (line in Coconut source)
        *_zAggregateKeysArgs(cmd, keys),  #270 (line in Coconut source)
        *flag(bool(opts.zAggregateWeights), "WEIGHTS"),  #271 (line in Coconut source)
        *opts.zAggregateWeights,  #272 (line in Coconut source)
        "AGGREGATE",  #273 (line in Coconut source)
        opts.zAggregateAggregate,  #274 (line in Coconut source)
        *flag(withScores, "WITHSCORES")]  #275 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_zAggregateInternalArgs)  #263 (line in Coconut source)


@_coconut_tco  #279 (line in Coconut source)
def zinterOpts(keys: _coconut.typing.Sequence[ByteString], opts: ZAggregateOpts) -> Returning[_coconut.typing.Sequence[bytes]]:  #279 (line in Coconut source)
    """
    zinterOpts :: RedisCtx m f => NonEmpty ByteString -> ZAggregateOpts -> m (f [ByteString])
    -- returns the intersection of multiple sorted sets
    """  #283 (line in Coconut source)
    _coconut_type_expr_4 = lambda: not TYPE_CHECKING and _coconut.typing.Sequence[bytes]  #284 (line in Coconut source)
    return _coconut_tail_call_of(sendRequest)(_coconut.Annotated['_coconut.typing.Sequence[bytes]', _coconut_type_expr_4], _zAggregateInternalArgs("ZINTER", keys, opts, False))  #284 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(zinterOpts)  #279 (line in Coconut source)


@_coconut_tco  #287 (line in Coconut source)
def zinterWithscoresOpts(  #287 (line in Coconut source)
    keys: _coconut.typing.Sequence[ByteString],  #288 (line in Coconut source)
    opts: ZAggregateOpts  #289 (line in Coconut source)
    ) -> Returning[_coconut.typing.Sequence[(_coconut.typing.Tuple[bytes, float])]]:  #290 (line in Coconut source)
    """
    zinterWithscoresOpts :: RedisCtx m f => NonEmpty ByteString -> ZAggregateOpts -> m (f
        [(ByteString, Double)])
    -- returns the intersection of multiple sorted sets with scores
    """  #295 (line in Coconut source)
    _coconut_type_expr_5 = lambda: not TYPE_CHECKING and _coconut.typing.Sequence[(_coconut.typing.Tuple[bytes, float])]  #296 (line in Coconut source)
    return _coconut_tail_call_of(sendRequest)(_coconut.Annotated['_coconut.typing.Sequence[(_coconut.tuple[bytes, float])]', _coconut_type_expr_5]  #296 (line in Coconut source)
        , _zAggregateInternalArgs("ZINTER", keys, opts, True))  #297 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(zinterWithscoresOpts)  #287 (line in Coconut source)


@_coconut_tco  #301 (line in Coconut source)
def _zstoreInternal(  #301 (line in Coconut source)
    cmd: ByteString,  #302 (line in Coconut source)
    dest: ByteString,  #303 (line in Coconut source)
    keys: _coconut.typing.Sequence[ByteString],  #304 (line in Coconut source)
    weights: _coconut.typing.Sequence[float],  #305 (line in Coconut source)
    aggregate: Aggregate  #306 (line in Coconut source)
    ) -> Returning[int]:  #307 (line in Coconut source)
    """
    zstoreInternal :: RedisCtx m f => ByteString -> ByteString -> [ByteString] -> [Double] ->
        Aggregate -> m (f Integer)
    """  #311 (line in Coconut source)
    return _coconut_tail_call_of(sendRequest)(  #312 (line in Coconut source)
        int, [  #313 (line in Coconut source)
            cmd,  #315 (line in Coconut source)
            dest,  #316 (line in Coconut source)
            len(keys),  #317 (line in Coconut source)
            *keys,  #318 (line in Coconut source)
            *(["WEIGHTS", *weights] if weights else []),  #319 (line in Coconut source)
            "AGGREGATE",  #320 (line in Coconut source)
            aggregate])  #321 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_zstoreInternal)  #301 (line in Coconut source)


@_coconut_tco  #326 (line in Coconut source)
def zinterstore(  #326 (line in Coconut source)
    dest: ByteString,  #327 (line in Coconut source)
    keys: _coconut.typing.Sequence[ByteString],  #328 (line in Coconut source)
    aggregate: Aggregate  #329 (line in Coconut source)
    ) -> Returning[int]:  #330 (line in Coconut source)
    """
    zinterstore :: RedisCtx m f => ByteString -> NonEmpty ByteString -> Aggregate -> m (f Integer)
    -- intersect multiple sorted sets and store the resulting sorted set in a new
    --  key
    """  #335 (line in Coconut source)
    return _coconut_tail_call_of(_zstoreInternal)("ZINTERSTORE", dest, [*keys,], [], aggregate)  #336 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(zinterstore)  #326 (line in Coconut source)


@_coconut_tco  #339 (line in Coconut source)
def zinterstoreWeights(  #339 (line in Coconut source)
    dest: ByteString,  #340 (line in Coconut source)
    weightedKeys: _coconut.typing.Sequence[(_coconut.typing.Tuple[ByteString, float])],  #341 (line in Coconut source)
    aggregate: Aggregate  #342 (line in Coconut source)
    ) -> Returning[int]:  #343 (line in Coconut source)
    """
    zinterstoreWeights :: RedisCtx m f => ByteString -> [(ByteString, Double)] -> Aggregate -> m (f Integer)
    -- zinterstore, with a weight for each of the sets
    """  #347 (line in Coconut source)
    return _coconut_tail_call_of(_zstoreInternal)(  #348 (line in Coconut source)
        "ZINTERSTORE",  #349 (line in Coconut source)
        dest,  #350 (line in Coconut source)
        [key for key, _ in weightedKeys],  #351 (line in Coconut source)
        [weight for _, weight in weightedKeys],  #352 (line in Coconut source)
        aggregate)  #353 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(zinterstoreWeights)  #339 (line in Coconut source)


@_coconut_tco  #357 (line in Coconut source)
def zlexcount(key: ByteString, min_: ByteString, max_: ByteString) -> Returning[int]:  #357 (line in Coconut source)
    """
    zlexcount :: RedisCtx m f => ByteString -> ByteString -> ByteString -> m (f Integer)
    -- count the number of members in a sorted set between a given lexicographical
    --  range
    """  #362 (line in Coconut source)
    return _coconut_tail_call_of(sendRequest)(int, ["ZLEXCOUNT", key, min_, max_])  #363 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(zlexcount)  #357 (line in Coconut source)


@_coconut_tco  #366 (line in Coconut source)
def zmscore(key: ByteString, members: _coconut.typing.Sequence[ByteString]) -> Returning[_coconut.typing.Sequence[Maybe[float]]]:  #366 (line in Coconut source)
    """
    zmscore :: RedisCtx m f => ByteString -> NonEmpty ByteString -> m (f [Maybe Double])
    -- returns the score of one or more members in a sorted set
    """  #370 (line in Coconut source)
    _coconut_type_expr_6 = lambda: not TYPE_CHECKING and _coconut.typing.Sequence[Maybe[float]]  #371 (line in Coconut source)
    return _coconut_tail_call_of(sendRequest)(_coconut.Annotated['_coconut.typing.Sequence[Maybe[float]]', _coconut_type_expr_6], ["ZMSCORE", key, *members])  #371 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(zmscore)  #366 (line in Coconut source)


@_coconut_tco  #374 (line in Coconut source)
def zpopmin(key: ByteString) -> Returning[Maybe[(_coconut.typing.Tuple[bytes, float])]]:  #374 (line in Coconut source)
    """
    zpopmin :: RedisCtx m f => ByteString -> m (f (Maybe (ByteString, Double)))
    -- remove and return the member with the lowest score in a sorted set
    """  #378 (line in Coconut source)
    _coconut_type_expr_7 = lambda: not TYPE_CHECKING and Maybe[(_coconut.typing.Tuple[bytes, float])]  #379 (line in Coconut source)
    return _coconut_tail_call_of(sendRequest)(_coconut.Annotated['Maybe[(_coconut.tuple[bytes, float])]', _coconut_type_expr_7], ["ZPOPMIN", key])  #379 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(zpopmin)  #374 (line in Coconut source)


@_coconut_tco  #382 (line in Coconut source)
def zpopmax(key: ByteString) -> Returning[Maybe[(_coconut.typing.Tuple[bytes, float])]]:  #382 (line in Coconut source)
    """
    zpopmax :: RedisCtx m f => ByteString -> m (f (Maybe (ByteString, Double)))
    -- remove and return the member with the highest score in a sorted set
    """  #386 (line in Coconut source)
    _coconut_type_expr_8 = lambda: not TYPE_CHECKING and Maybe[(_coconut.typing.Tuple[bytes, float])]  #387 (line in Coconut source)
    return _coconut_tail_call_of(sendRequest)(_coconut.Annotated['Maybe[(_coconut.tuple[bytes, float])]', _coconut_type_expr_8], ["ZPOPMAX", key])  #387 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(zpopmax)  #382 (line in Coconut source)


@_coconut_tco  #390 (line in Coconut source)
def zrandmember(key: ByteString) -> Returning[Maybe[bytes]]:  #390 (line in Coconut source)
    """
    zrandmember :: RedisCtx m f => ByteString -> m (f (Maybe ByteString))
    -- returns a random member from a sorted set
    """  #394 (line in Coconut source)
    return _coconut_tail_call_of(sendRequest)(Maybe[bytes], ["ZRANDMEMBER", key])  #395 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(zrandmember)  #390 (line in Coconut source)


@_coconut_tco  #398 (line in Coconut source)
def zrandmemberN(key: ByteString, count: int) -> Returning[_coconut.typing.Sequence[bytes]]:  #398 (line in Coconut source)
    """
    zrandmemberN :: RedisCtx m f => ByteString -> Integer -> m (f [ByteString])
    -- returns one or more random members from a sorted set
    """  #402 (line in Coconut source)
    _coconut_type_expr_9 = lambda: not TYPE_CHECKING and _coconut.typing.Sequence[bytes]  #403 (line in Coconut source)
    return _coconut_tail_call_of(sendRequest)(_coconut.Annotated['_coconut.typing.Sequence[bytes]', _coconut_type_expr_9], ["ZRANDMEMBER", key, count])  #403 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(zrandmemberN)  #398 (line in Coconut source)


@_coconut_tco  #406 (line in Coconut source)
def zrandmemberWithscores(key: ByteString, count: int) -> Returning[_coconut.typing.Sequence[(_coconut.typing.Tuple[bytes, float])]]:  #406 (line in Coconut source)
    """
    zrandmemberWithscores :: RedisCtx m f => ByteString -> Integer -> m (f [(ByteString, Double)])
    -- returns one or more random members and their scores from a sorted set
    """  #410 (line in Coconut source)
    _coconut_type_expr_10 = lambda: not TYPE_CHECKING and _coconut.typing.Sequence[(_coconut.typing.Tuple[bytes, float])]  #411 (line in Coconut source)
    return _coconut_tail_call_of(sendRequest)(_coconut.Annotated['_coconut.typing.Sequence[(_coconut.tuple[bytes, float])]', _coconut_type_expr_10], ["ZRANDMEMBER", key, count, "WITHSCORES"])  #411 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(zrandmemberWithscores)  #406 (line in Coconut source)


@_coconut_tco  #414 (line in Coconut source)
def zrange(key: ByteString, start: int, stop: int) -> Returning[_coconut.typing.Sequence[bytes]]:  #414 (line in Coconut source)
    """
    zrange :: RedisCtx m f => ByteString -> Integer -> Integer -> m (f [ByteString])
    -- return a range of members in a sorted set, by index
    """  #418 (line in Coconut source)
    _coconut_type_expr_11 = lambda: not TYPE_CHECKING and _coconut.typing.Sequence[bytes]  #419 (line in Coconut source)
    return _coconut_tail_call_of(sendRequest)(_coconut.Annotated['_coconut.typing.Sequence[bytes]', _coconut_type_expr_11], ["ZRANGE", key, start, stop])  #419 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(zrange)  #414 (line in Coconut source)


@_coconut_tco  #422 (line in Coconut source)
def zrangeWithscores(  #422 (line in Coconut source)
    key: ByteString,  #423 (line in Coconut source)
    start: int,  #424 (line in Coconut source)
    stop: int  #425 (line in Coconut source)
    ) -> Returning[_coconut.typing.Sequence[(_coconut.typing.Tuple[bytes, float])]]:  #426 (line in Coconut source)
    """
    zrangeWithscores :: RedisCtx m f => ByteString -> Integer -> Integer -> m (f [(ByteString, Double)])
    -- return a range of members in a sorted set, by index
    """  #430 (line in Coconut source)
    _coconut_type_expr_12 = lambda: not TYPE_CHECKING and _coconut.typing.Sequence[(_coconut.typing.Tuple[bytes, float])]  #431 (line in Coconut source)
    return _coconut_tail_call_of(sendRequest)(_coconut.Annotated['_coconut.typing.Sequence[(_coconut.tuple[bytes, float])]', _coconut_type_expr_12], ["ZRANGE", key, start, stop, "WITHSCORES"])  #431 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(zrangeWithscores)  #422 (line in Coconut source)


class _coconut_union_ZRangeStoreRange(_coconut.union_base):  #434 (line in Coconut source)
    """
    data ZRangeStoreRange = ZRangeStoreByIndex Integer Integer | ZRangeStoreByScore
        Double Double | ZRangeStoreByLex (RangeLex ByteString) (RangeLex
        ByteString)
    """  #439 (line in Coconut source)
    __slots__ = ()  #434 (line in Coconut source)
    if TYPE_CHECKING:  #434 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[ZRangeStoreByIndex], _coconut.typing.Type[ZRangeStoreByScore], _coconut.typing.Type[ZRangeStoreByLex]], ...]]'  #434 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_ZRangeStoreRange]]'  #434 (line in Coconut source)
    else:  #434 (line in Coconut source)
        _coconut_union_variants = ('ZRangeStoreByIndex', 'ZRangeStoreByScore', 'ZRangeStoreByLex')  #434 (line in Coconut source)
if not TYPE_CHECKING: _coconut_union_ZRangeStoreRange = _coconut.class_named(_coconut_py_str('ZRangeStoreRange'))(_coconut_union_ZRangeStoreRange)  #434 (line in Coconut source)
class ZRangeStoreByIndex(_coconut_union_ZRangeStoreRange, _coconut.NamedTuple("ZRangeStoreByIndex", [("start", 'int'), ("end", 'int')]), _coconut.union_variant):  #440 (line in Coconut source)
    __slots__ = ()  #440 (line in Coconut source)
    _coconut_is_data = True  #440 (line in Coconut source)
    __match_args__ = ('start', 'end')  #440 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #440 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #440 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #440 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #440 (line in Coconut source)
    def __eq__(self, other):  #440 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #440 (line in Coconut source)
    def __hash__(self):  #440 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #440 (line in Coconut source)
    if not TYPE_CHECKING:  #440 (line in Coconut source)
        start: int  #440 (line in Coconut source)
        end: int  #440 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #440 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #440 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #440 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #440 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #440 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (start, end,) = _coconut.data_field_getters(2)  #440 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #440 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('start', 'end'))  #440 (line in Coconut source)
class ZRangeStoreByScore(_coconut_union_ZRangeStoreRange, _coconut.NamedTuple("ZRangeStoreByScore", [("start", 'float'), ("end", 'float')]), _coconut.union_variant):  #441 (line in Coconut source)
    __slots__ = ()  #441 (line in Coconut source)
    _coconut_is_data = True  #441 (line in Coconut source)
    __match_args__ = ('start', 'end')  #441 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #441 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #441 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #441 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #441 (line in Coconut source)
    def __eq__(self, other):  #441 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #441 (line in Coconut source)
    def __hash__(self):  #441 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #441 (line in Coconut source)
    if not TYPE_CHECKING:  #441 (line in Coconut source)
        start: float  #441 (line in Coconut source)
        end: float  #441 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #441 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #441 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #441 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #441 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #441 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (start, end,) = _coconut.data_field_getters(2)  #441 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #441 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('start', 'end'))  #441 (line in Coconut source)
class ZRangeStoreByLex(_coconut_union_ZRangeStoreRange, _coconut.NamedTuple("ZRangeStoreByLex", [("start", 'RangeLex[ByteString]'), ("end", 'RangeLex[ByteString]')]), _coconut.union_variant):  #442 (line in Coconut source)
    __slots__ = ()  #442 (line in Coconut source)
    _coconut_is_data = True  #442 (line in Coconut source)
    __match_args__ = ('start', 'end')  #442 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #442 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #442 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #442 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #442 (line in Coconut source)
    def __eq__(self, other):  #442 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #442 (line in Coconut source)
    def __hash__(self):  #442 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #442 (line in Coconut source)
    if not TYPE_CHECKING:  #442 (line in Coconut source)
        start: RangeLex[ByteString]  #442 (line in Coconut source)
        end: RangeLex[ByteString]  #442 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #442 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #442 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #442 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #442 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #442 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (start, end,) = _coconut.data_field_getters(2)  #442 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #442 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('start', 'end'))  #442 (line in Coconut source)


if TYPE_CHECKING:  #434 (line in Coconut source)
    ZRangeStoreRange: _coconut.typing.TypeAlias = ZRangeStoreByIndex | ZRangeStoreByScore | ZRangeStoreByLex  #434 (line in Coconut source)
else:  #434 (line in Coconut source)
    _coconut_union_ZRangeStoreRange.__union_variants__ = (ZRangeStoreByIndex, ZRangeStoreByScore, ZRangeStoreByLex)  #434 (line in Coconut source)
    _coconut_union_ZRangeStoreRange.__union__ = _coconut_union_ZRangeStoreRange  #434 (line in Coconut source)
    ZRangeStoreRange = _coconut_union_ZRangeStoreRange  #434 (line in Coconut source)

class ZRangeStoreOpts(_coconut.NamedTuple("ZRangeStoreOpts", [("zRangeStoreRev", 'bool'), ("zRangeStoreLimit", 'Maybe[(_coconut.typing.Tuple[int, int])]')])):  #445 (line in Coconut source)
    """
    data ZRangeStoreOpts = ZRangeStoreOpts {..}
    """  #451 (line in Coconut source)


    #: defaultZRangeStoreOpts :: ZRangeStoreOpts
    __slots__ = ()  #445 (line in Coconut source)
    _coconut_is_data = True  #445 (line in Coconut source)
    __match_args__ = ('zRangeStoreRev', 'zRangeStoreLimit')  #445 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #445 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #445 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #445 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #445 (line in Coconut source)
    def __eq__(self, other):  #445 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #445 (line in Coconut source)
    def __hash__(self):  #445 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #445 (line in Coconut source)
    if not TYPE_CHECKING:  #445 (line in Coconut source)
        zRangeStoreRev: bool  #445 (line in Coconut source)
        zRangeStoreLimit: Maybe[(_coconut.typing.Tuple[int, int])]  #445 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #445 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #445 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #445 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #445 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #445 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (zRangeStoreRev, zRangeStoreLimit,) = _coconut.data_field_getters(2)  #445 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #445 (line in Coconut source)
    def __new__(cls,  #445 (line in Coconut source)
        zRangeStoreRev: bool=False,  #446 (line in Coconut source)
        zRangeStoreLimit: Maybe[(_coconut.typing.Tuple[int, int])]=nothing):  #447 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (zRangeStoreRev, zRangeStoreLimit))  #445 (line in Coconut source)
    if not TYPE_CHECKING:  #445 (line in Coconut source)
        _coconut_data_defaults = {0: __new__.__defaults__[0], 1: __new__.__defaults__[1]}  #445 (line in Coconut source)
        _field_defaults = {"zRangeStoreRev": __new__.__defaults__[0], "zRangeStoreLimit": __new__.__defaults__[1]}  #445 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('zRangeStoreRev', 'zRangeStoreLimit'))  #445 (line in Coconut source)

defaultZRangeStoreOpts: ZRangeStoreOpts = ZRangeStoreOpts()  #455 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #455 (line in Coconut source)


@_coconut_tco  #458 (line in Coconut source)
def zrangestore(  #458 (line in Coconut source)
    destination: ByteString,  #459 (line in Coconut source)
    source: ByteString,  #460 (line in Coconut source)
    start: int,  #461 (line in Coconut source)
    stop: int  #462 (line in Coconut source)
    ) -> Returning[int]:  #463 (line in Coconut source)
    """
    zrangestore :: RedisCtx m f => ByteString -> ByteString -> Integer -> Integer -> m (f Integer)
    -- stores a range of members from a sorted set in a destination key
    """  #467 (line in Coconut source)
    return _coconut_tail_call_of(zrangestoreOpts)(  #468 (line in Coconut source)
        destination, source, ZRangeStoreByIndex(start, stop), defaultZRangeStoreOpts)  #469 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(zrangestore)  #458 (line in Coconut source)


if TYPE_CHECKING:  #473 (line in Coconut source)
    def _zRangeStoreRangeArgs(range_: ZRangeStoreRange) -> T.List[T.Any]:  #473 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_2() -> None:  #473 (line in Coconut source)
            if _coconut.isinstance(range_, ZRangeStoreByIndex) or _coconut.isinstance(range_, ZRangeStoreByScore) or _coconut.isinstance(range_, ZRangeStoreByLex):  #473 (line in Coconut source)
                pass  #473 (line in Coconut source)
            else:  #473 (line in Coconut source)
                _coconut.match_must_be_total(range_)  #473 (line in Coconut source)
        if _coconut.isinstance(range_, ZRangeStoreByIndex):  #475 (line in Coconut source)
            start = range_.start  #475 (line in Coconut source)
            stop = range_.end  #475 (line in Coconut source)
            return [start, stop]  #475 (line in Coconut source)
        if _coconut.isinstance(range_, ZRangeStoreByScore):  #476 (line in Coconut source)
            minScore = range_.start  #476 (line in Coconut source)
            maxScore = range_.end  #476 (line in Coconut source)
            return [minScore, maxScore, "BYSCORE"]  #476 (line in Coconut source)
        if _coconut.isinstance(range_, ZRangeStoreByLex):  #477 (line in Coconut source)
            minMember = range_.start  #477 (line in Coconut source)
            maxMember = range_.end  #477 (line in Coconut source)
            return [minMember, maxMember, "BYLEX"]  #477 (line in Coconut source)


        raise _coconut.NotImplementedError  #473 (line in Coconut source)
else:  #473 (line in Coconut source)
    @_coconut_match_params('1 range_', {"range_": 'ZRangeStoreRange', "return": 'T.List[T.Any]'})  #473 (line in Coconut source)
    def _zRangeStoreRangeArgs(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #473 (line in Coconut source)

        _coconut_match_check_2 = False  # type: _coconut.bool  #473 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #473 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #473 (line in Coconut source)
        if not _coconut_match_check_2:  #475 (line in Coconut source)
            if _coconut_match_args_len == 1:  #475 (line in Coconut source)
                _coconut_match_temp_10 = _coconut_match_args[0]  #475 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_10, ZRangeStoreByIndex):  #475 (line in Coconut source)
                    _coconut_match_temp_11 = _coconut_match_temp_10 if _coconut_type(_coconut_match_temp_10) is ZRangeStoreByIndex and _coconut.len(_coconut_match_temp_10) == 2 else _coconut_match_data_fields(_coconut_match_temp_10, ZRangeStoreByIndex, 'ZRangeStoreByIndex', 2)  #475 (line in Coconut source)
                    if _coconut_match_temp_11 is not None:  #475 (line in Coconut source)
                        _coconut_match_set_name_start = _coconut_match_temp_11[0]  #475 (line in Coconut source)
                        _coconut_match_set_name_stop = _coconut_match_temp_11[1]  #475 (line in Coconut source)
                        if not _coconut_match_kwargs:  #475 (line in Coconut source)
                            _coconut_match_check_2 = True  #475 (line in Coconut source)
            if _coconut_match_check_2:  #475 (line in Coconut source)
                start = _coconut_match_set_name_start  #475 (line in Coconut source)
                stop = _coconut_match_set_name_stop  #475 (line in Coconut source)

                return [start, stop]  #475 (line in Coconut source)

        if not _coconut_match_check_2:  #476 (line in Coconut source)
            if _coconut_match_args_len == 1:  #476 (line in Coconut source)
                _coconut_match_temp_12 = _coconut_match_args[0]  #476 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_12, ZRangeStoreByScore):  #476 (line in Coconut source)
                    _coconut_match_temp_13 = _coconut_match_temp_12 if _coconut_type(_coconut_match_temp_12) is ZRangeStoreByScore and _coconut.len(_coconut_match_temp_12) == 2 else _coconut_match_data_fields(_coconut_match_temp_12, ZRangeStoreByScore, 'ZRangeStoreByScore', 2)  #476 (line in Coconut source)
                    if _coconut_match_temp_13 is not None:  #476 (line in Coconut source)
                        _coconut_match_set_name_minScore = _coconut_match_temp_13[0]  #476 (line in Coconut source)
                        _coconut_match_set_name_maxScore = _coconut_match_temp_13[1]  #476 (line in Coconut source)
                        if not _coconut_match_kwargs:  #476 (line in Coconut source)
                            _coconut_match_check_2 = True  #476 (line in Coconut source)
            if _coconut_match_check_2:  #476 (line in Coconut source)
                minScore = _coconut_match_set_name_minScore  #476 (line in Coconut source)
                maxScore = _coconut_match_set_name_maxScore  #476 (line in Coconut source)

                return [minScore, maxScore, "BYSCORE"]  #476 (line in Coconut source)

        if not _coconut_match_check_2:  #477 (line in Coconut source)
            if _coconut_match_args_len == 1:  #477 (line in Coconut source)
                _coconut_match_temp_14 = _coconut_match_args[0]  #477 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_14, ZRangeStoreByLex):  #477 (line in Coconut source)
                    _coconut_match_temp_15 = _coconut_match_temp_14 if _coconut_type(_coconut_match_temp_14) is ZRangeStoreByLex and _coconut.len(_coconut_match_temp_14) == 2 else _coconut_match_data_fields(_coconut_match_temp_14, ZRangeStoreByLex, 'ZRangeStoreByLex', 2)  #477 (line in Coconut source)
                    if _coconut_match_temp_15 is not None:  #477 (line in Coconut source)
                        _coconut_match_set_name_minMember = _coconut_match_temp_15[0]  #477 (line in Coconut source)
                        _coconut_match_set_name_maxMember = _coconut_match_temp_15[1]  #477 (line in Coconut source)
                        if not _coconut_match_kwargs:  #477 (line in Coconut source)
                            _coconut_match_check_2 = True  #477 (line in Coconut source)
            if _coconut_match_check_2:  #477 (line in Coconut source)
                minMember = _coconut_match_set_name_minMember  #477 (line in Coconut source)
                maxMember = _coconut_match_set_name_maxMember  #477 (line in Coconut source)

                return [minMember, maxMember, "BYLEX"]  #477 (line in Coconut source)



        if _coconut_match_check_2 is False:  #473 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _zRangeStoreRangeArgs', _coconut_match_args, _coconut_match_kwargs)  #473 (line in Coconut source)




def _zRangeStoreOptsArgs(opts: ZRangeStoreOpts) -> T.List[T.Any]:  #480 (line in Coconut source)
    return [  #481 (line in Coconut source)
        *flag(opts.zRangeStoreRev, "REV"),  #482 (line in Coconut source)
        *pair(opts.zRangeStoreLimit, "LIMIT")]  #483 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_zRangeStoreOptsArgs)  #480 (line in Coconut source)


@_coconut_tco  #487 (line in Coconut source)
def zrangestoreOpts(  #487 (line in Coconut source)
    destination: ByteString,  #488 (line in Coconut source)
    source: ByteString,  #489 (line in Coconut source)
    range_: ZRangeStoreRange,  #490 (line in Coconut source)
    opts: ZRangeStoreOpts  #491 (line in Coconut source)
    ) -> Returning[int]:  #492 (line in Coconut source)
    """
    zrangestoreOpts :: RedisCtx m f => ByteString -> ByteString -> ZRangeStoreRange ->
        ZRangeStoreOpts -> m (f Integer)
    -- stores a range of members from a sorted set in a destination key
    """  #497 (line in Coconut source)
    return _coconut_tail_call_of(sendRequest)(  #498 (line in Coconut source)
        int, [  #499 (line in Coconut source)
            "ZRANGESTORE",  #501 (line in Coconut source)
            destination,  #502 (line in Coconut source)
            source,  #503 (line in Coconut source)
            *_zRangeStoreRangeArgs(range_),  #504 (line in Coconut source)
            *_zRangeStoreOptsArgs(opts)])  #505 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(zrangestoreOpts)  #487 (line in Coconut source)


_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #510 (line in Coconut source)
if TYPE_CHECKING: _coconut_union_type_RangeLex: 'RangeLex[_coconut.typing.Any]'  #510 (line in Coconut source)
class _coconut_union_RangeLex(_coconut.union_base, _coconut.typing.Generic[_coconut_typevar_A_0]):  #510 (line in Coconut source)
    """
    data RangeLex a = Incl a | Excl a | Minr | Maxr
    -- an end of a range of members: including it, or not; or as far as they go
    """  #514 (line in Coconut source)
    __slots__ = ()  #510 (line in Coconut source)
    if TYPE_CHECKING:  #510 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Type[_coconut_union_RangeLex[_coconut.typing.Any]], ...]]'  #510 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_RangeLex[_coconut.typing.Any]]]'  #510 (line in Coconut source)
    else:  #510 (line in Coconut source)
        _coconut_union_variants = ('Incl', 'Excl', 'Minr', 'Maxr')  #510 (line in Coconut source)

    if TYPE_CHECKING:  #521 (line in Coconut source)
        def __encode__(self: _coconut.typing.Union[Incl[_coconut_typevar_A_0], Excl[_coconut_typevar_A_0], Minr[_coconut_typevar_A_0], Maxr[_coconut_typevar_A_0]]) -> bytes:  # pyright: ignore[reportGeneralTypeIssues]  #521 (line in Coconut source)

            def _coconut_case_def_exhaustiveness_check_0_3() -> None:  #521 (line in Coconut source)
                if _coconut.isinstance(self, Incl) or _coconut.isinstance(self, Excl) or _coconut.isinstance(self, Minr) or _coconut.isinstance(self, Maxr):  #521 (line in Coconut source)
                    pass  #521 (line in Coconut source)
                else:  #521 (line in Coconut source)
                    _coconut.match_must_be_total(self)  #521 (line in Coconut source)
            if _coconut.isinstance(self, Incl):  #523 (line in Coconut source)
                _coconut_case_x_0 = self.x  #523 (line in Coconut source)
                return b"[" + encode(_coconut_case_x_0)  #523 (line in Coconut source)
            if _coconut.isinstance(self, Excl):  #524 (line in Coconut source)
                _coconut_case_x_1 = self.x  #524 (line in Coconut source)
                return b"(" + encode(_coconut_case_x_1)  #524 (line in Coconut source)
            if _coconut.isinstance(self, Minr):  #525 (line in Coconut source)
                return b"-"  #525 (line in Coconut source)
            if _coconut.isinstance(self, Maxr):  #526 (line in Coconut source)
                return b"+"  #526 (line in Coconut source)


            raise _coconut.NotImplementedError  #521 (line in Coconut source)
    else:  #521 (line in Coconut source)
        @_coconut_match_params('1 self', {"return": 'bytes'}, classdict=_coconut.locals())  #521 (line in Coconut source)
        def __encode__(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #521 (line in Coconut source)

            _coconut_match_check_3 = False  # type: _coconut.bool  #521 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #521 (line in Coconut source)
            if _coconut_match_first_arg is not _coconut_sentinel:  #521 (line in Coconut source)
                _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #521 (line in Coconut source)
            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #521 (line in Coconut source)
            if not _coconut_match_check_3:  #523 (line in Coconut source)
                if _coconut_match_args_len == 1:  #523 (line in Coconut source)
                    _coconut_match_temp_16 = _coconut_match_args[0]  #523 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_16, Incl):  #523 (line in Coconut source)
                        _coconut_match_temp_17 = _coconut_match_temp_16 if _coconut_type(_coconut_match_temp_16) is Incl and _coconut.len(_coconut_match_temp_16) == 1 else _coconut_match_data_fields(_coconut_match_temp_16, Incl, 'Incl', 1)  #523 (line in Coconut source)
                        if _coconut_match_temp_17 is not None:  #523 (line in Coconut source)
                            _coconut_match_set_name_x = _coconut_match_temp_17[0]  #523 (line in Coconut source)
                            if not _coconut_match_kwargs:  #523 (line in Coconut source)
                                _coconut_match_check_3 = True  #523 (line in Coconut source)
                if _coconut_match_check_3:  #523 (line in Coconut source)
                    x = _coconut_match_set_name_x  #523 (line in Coconut source)

                    return b"[" + encode(x)  #523 (line in Coconut source)

            if not _coconut_match_check_3:  #524 (line in Coconut source)
                if _coconut_match_args_len == 1:  #524 (line in Coconut source)
                    _coconut_match_temp_18 = _coconut_match_args[0]  #524 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_18, Excl):  #524 (line in Coconut source)
                        _coconut_match_temp_19 = _coconut_match_temp_18 if _coconut_type(_coconut_match_temp_18) is Excl and _coconut.len(_coconut_match_temp_18) == 1 else _coconut_match_data_fields(_coconut_match_temp_18, Excl, 'Excl', 1)  #524 (line in Coconut source)
                        if _coconut_match_temp_19 is not None:  #524 (line in Coconut source)
                            _coconut_match_set_name_x = _coconut_match_temp_19[0]  #524 (line in Coconut source)
                            if not _coconut_match_kwargs:  #524 (line in Coconut source)
                                _coconut_match_check_3 = True  #524 (line in Coconut source)
                if _coconut_match_check_3:  #524 (line in Coconut source)
                    x = _coconut_match_set_name_x  #524 (line in Coconut source)

                    return b"(" + encode(x)  #524 (line in Coconut source)

            if not _coconut_match_check_3:  #525 (line in Coconut source)
                if _coconut_match_args_len == 1:  #525 (line in Coconut source)
                    _coconut_match_temp_20 = _coconut_match_args[0]  #525 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_20, Minr):  #525 (line in Coconut source)
                        _coconut_match_temp_21 = _coconut_match_temp_20 if _coconut_type(_coconut_match_temp_20) is Minr and _coconut.len(_coconut_match_temp_20) == 0 else _coconut_match_data_fields(_coconut_match_temp_20, Minr, 'Minr', 0)  #525 (line in Coconut source)
                        if _coconut_match_temp_21 is not None:  #525 (line in Coconut source)
                            if not _coconut_match_kwargs:  #525 (line in Coconut source)
                                _coconut_match_check_3 = True  #525 (line in Coconut source)
                if _coconut_match_check_3:  #525 (line in Coconut source)

                    return b"-"  #525 (line in Coconut source)

            if not _coconut_match_check_3:  #526 (line in Coconut source)
                if _coconut_match_args_len == 1:  #526 (line in Coconut source)
                    _coconut_match_temp_22 = _coconut_match_args[0]  #526 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_22, Maxr):  #526 (line in Coconut source)
                        _coconut_match_temp_23 = _coconut_match_temp_22 if _coconut_type(_coconut_match_temp_22) is Maxr and _coconut.len(_coconut_match_temp_22) == 0 else _coconut_match_data_fields(_coconut_match_temp_22, Maxr, 'Maxr', 0)  #526 (line in Coconut source)
                        if _coconut_match_temp_23 is not None:  #526 (line in Coconut source)
                            if not _coconut_match_kwargs:  #526 (line in Coconut source)
                                _coconut_match_check_3 = True  #526 (line in Coconut source)
                if _coconut_match_check_3:  #526 (line in Coconut source)

                    return b"+"  #526 (line in Coconut source)



            if _coconut_match_check_3 is False:  #521 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def __encode__', _coconut_match_args, _coconut_match_kwargs)  #521 (line in Coconut source)




    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #510 (line in Coconut source)
if not TYPE_CHECKING: _coconut_union_RangeLex = _coconut.class_named(_coconut_py_str('RangeLex'))(_coconut_union_RangeLex)  #510 (line in Coconut source)
if TYPE_CHECKING:  #515 (line in Coconut source)
    class _coconut_data_fields_Incl(_coconut.typing.Tuple['_coconut_typevar_A_0'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_0]):  #515 (line in Coconut source)
        __match_args__ = ('x',)  #515 (line in Coconut source)
        def __new__(cls, x: '_coconut_typevar_A_0'):  #515 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #515 (line in Coconut source)
        @_coconut.property  #515 (line in Coconut source)
        def x(self) -> '_coconut_typevar_A_0':  #515 (line in Coconut source)
            raise _coconut.NotImplementedError()  #515 (line in Coconut source)
else:  #515 (line in Coconut source)
    class _coconut_data_fields_Incl(_coconut.NamedTuple("Incl", [("x", '_coconut_typevar_A_0')]), _coconut.typing.Generic[_coconut_typevar_A_0]):  #515 (line in Coconut source)
        __slots__ = ()  #515 (line in Coconut source)
class Incl(_coconut_union_RangeLex[_coconut_typevar_A_0], _coconut_data_fields_Incl[_coconut_typevar_A_0], _coconut.union_variant):  #515 (line in Coconut source)
    __slots__ = ()  #515 (line in Coconut source)
    _coconut_is_data = True  #515 (line in Coconut source)
    __match_args__ = ('x',)  #515 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #515 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #515 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #515 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #515 (line in Coconut source)
    def __eq__(self, other):  #515 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #515 (line in Coconut source)
    def __hash__(self):  #515 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #515 (line in Coconut source)
    if not TYPE_CHECKING:  #515 (line in Coconut source)
        x: _coconut_typevar_A_0  #515 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #515 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #515 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #515 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #515 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #515 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #515 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (x,) = _coconut.data_field_getters(1)  #515 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #515 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('x',))  #515 (line in Coconut source)
if TYPE_CHECKING:  #516 (line in Coconut source)
    class _coconut_data_fields_Excl(_coconut.typing.Tuple['_coconut_typevar_A_0'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_0]):  #516 (line in Coconut source)
        __match_args__ = ('x',)  #516 (line in Coconut source)
        def __new__(cls, x: '_coconut_typevar_A_0'):  #516 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #516 (line in Coconut source)
        @_coconut.property  #516 (line in Coconut source)
        def x(self) -> '_coconut_typevar_A_0':  #516 (line in Coconut source)
            raise _coconut.NotImplementedError()  #516 (line in Coconut source)
else:  #516 (line in Coconut source)
    class _coconut_data_fields_Excl(_coconut.NamedTuple("Excl", [("x", '_coconut_typevar_A_0')]), _coconut.typing.Generic[_coconut_typevar_A_0]):  #516 (line in Coconut source)
        __slots__ = ()  #516 (line in Coconut source)
class Excl(_coconut_union_RangeLex[_coconut_typevar_A_0], _coconut_data_fields_Excl[_coconut_typevar_A_0], _coconut.union_variant):  #516 (line in Coconut source)
    __slots__ = ()  #516 (line in Coconut source)
    _coconut_is_data = True  #516 (line in Coconut source)
    __match_args__ = ('x',)  #516 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #516 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #516 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #516 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #516 (line in Coconut source)
    def __eq__(self, other):  #516 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #516 (line in Coconut source)
    def __hash__(self):  #516 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #516 (line in Coconut source)
    if not TYPE_CHECKING:  #516 (line in Coconut source)
        x: _coconut_typevar_A_0  #516 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #516 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #516 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #516 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #516 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #516 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #516 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (x,) = _coconut.data_field_getters(1)  #516 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #516 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('x',))  #516 (line in Coconut source)
class Minr(_coconut_union_RangeLex[_coconut_typevar_A_0], _coconut.collections.namedtuple("Minr", ()), _coconut.union_variant):  #517 (line in Coconut source)
    __slots__ = ()  #517 (line in Coconut source)
    _coconut_is_data = True  #517 (line in Coconut source)
    __match_args__ = ()  #517 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #517 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #517 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #517 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #517 (line in Coconut source)
    def __eq__(self, other):  #517 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #517 (line in Coconut source)
    def __hash__(self):  #517 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #517 (line in Coconut source)
    if not TYPE_CHECKING:  #517 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #517 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #517 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #517 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #517 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #517 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #517 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #517 (line in Coconut source)

class Maxr(_coconut_union_RangeLex[_coconut_typevar_A_0], _coconut.collections.namedtuple("Maxr", ()), _coconut.union_variant):  #518 (line in Coconut source)
    __slots__ = ()  #518 (line in Coconut source)
    _coconut_is_data = True  #518 (line in Coconut source)
    __match_args__ = ()  #518 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #518 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #518 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #518 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #518 (line in Coconut source)
    def __eq__(self, other):  #518 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #518 (line in Coconut source)
    def __hash__(self):  #518 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #518 (line in Coconut source)
    if not TYPE_CHECKING:  #518 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #518 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #518 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #518 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #518 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #518 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #518 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #518 (line in Coconut source)


if TYPE_CHECKING:  #510 (line in Coconut source)
    RangeLex: _coconut.typing.TypeAlias = _coconut.typing.Union[Incl[_coconut_typevar_A_0], Excl[_coconut_typevar_A_0], Minr[_coconut_typevar_A_0], Maxr[_coconut_typevar_A_0]]  #510 (line in Coconut source)
else:  #510 (line in Coconut source)
    _coconut_union_RangeLex.__union_variants__ = (Incl, Excl, Minr, Maxr)  #510 (line in Coconut source)
    _coconut_union_RangeLex.__union__ = _coconut_union_RangeLex  #510 (line in Coconut source)
    RangeLex = _coconut_union_RangeLex  #510 (line in Coconut source)

@_coconut_tco  #529 (line in Coconut source)
def zrangebylex(  #529 (line in Coconut source)
    key: ByteString,  #530 (line in Coconut source)
    min_: RangeLex[ByteString],  #531 (line in Coconut source)
    max_: RangeLex[ByteString]  #532 (line in Coconut source)
    ) -> Returning[_coconut.typing.Sequence[bytes]]:  #533 (line in Coconut source)
    """
    zrangebylex :: RedisCtx m f => ByteString -> RangeLex ByteString -> RangeLex ByteString -> m (f
        [ByteString])
    -- return a range of members in a sorted set, by lexicographical range
    """  #538 (line in Coconut source)
    _coconut_type_expr_13 = lambda: not TYPE_CHECKING and _coconut.typing.Sequence[bytes]  #539 (line in Coconut source)
    return _coconut_tail_call_of(sendRequest)(_coconut.Annotated['_coconut.typing.Sequence[bytes]', _coconut_type_expr_13], ["ZRANGEBYLEX", key, min_, max_])  #539 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(zrangebylex)  #529 (line in Coconut source)


@_coconut_tco  #542 (line in Coconut source)
def zrangebylexLimit(  #542 (line in Coconut source)
    key: ByteString,  #543 (line in Coconut source)
    min_: RangeLex[ByteString],  #544 (line in Coconut source)
    max_: RangeLex[ByteString],  #545 (line in Coconut source)
    offset: int,  #546 (line in Coconut source)
    count: int  #547 (line in Coconut source)
    ) -> Returning[_coconut.typing.Sequence[bytes]]:  #548 (line in Coconut source)
    """
    zrangebylexLimit :: RedisCtx m f => ByteString -> RangeLex ByteString -> RangeLex ByteString ->
        Integer -> Integer -> m (f [ByteString])
    """  #552 (line in Coconut source)
    _coconut_type_expr_14 = lambda: not TYPE_CHECKING and _coconut.typing.Sequence[bytes]  #553 (line in Coconut source)
    return _coconut_tail_call_of(sendRequest)(_coconut.Annotated['_coconut.typing.Sequence[bytes]', _coconut_type_expr_14], ["ZRANGEBYLEX", key, min_, max_, "LIMIT", offset, count])  #553 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(zrangebylexLimit)  #542 (line in Coconut source)


@_coconut_tco  #556 (line in Coconut source)
def zrangebyscore(key: ByteString, min_: float, max_: float) -> Returning[_coconut.typing.Sequence[bytes]]:  #556 (line in Coconut source)
    """
    zrangebyscore :: RedisCtx m f => ByteString -> Double -> Double -> m (f [ByteString])
    """  #559 (line in Coconut source)
    _coconut_type_expr_15 = lambda: not TYPE_CHECKING and _coconut.typing.Sequence[bytes]  #560 (line in Coconut source)
    return _coconut_tail_call_of(sendRequest)(_coconut.Annotated['_coconut.typing.Sequence[bytes]', _coconut_type_expr_15], ["ZRANGEBYSCORE", key, min_, max_])  #560 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(zrangebyscore)  #556 (line in Coconut source)


@_coconut_tco  #563 (line in Coconut source)
def zrangebyscoreWithscores(  #563 (line in Coconut source)
    key: ByteString,  #564 (line in Coconut source)
    min_: float,  #565 (line in Coconut source)
    max_: float  #566 (line in Coconut source)
    ) -> Returning[_coconut.typing.Sequence[(_coconut.typing.Tuple[bytes, float])]]:  #567 (line in Coconut source)
    """
    zrangebyscoreWithscores :: RedisCtx m f => ByteString -> Double -> Double -> m (f [(ByteString, Double)])
    """  #570 (line in Coconut source)
    _coconut_type_expr_16 = lambda: not TYPE_CHECKING and _coconut.typing.Sequence[(_coconut.typing.Tuple[bytes, float])]  #571 (line in Coconut source)
    return _coconut_tail_call_of(sendRequest)(_coconut.Annotated['_coconut.typing.Sequence[(_coconut.tuple[bytes, float])]', _coconut_type_expr_16], ["ZRANGEBYSCORE", key, min_, max_, "WITHSCORES"])  #571 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(zrangebyscoreWithscores)  #563 (line in Coconut source)


@_coconut_tco  #574 (line in Coconut source)
def zrangebyscoreLimit(  #574 (line in Coconut source)
    key: ByteString,  #575 (line in Coconut source)
    min_: float,  #576 (line in Coconut source)
    max_: float,  #577 (line in Coconut source)
    offset: int,  #578 (line in Coconut source)
    count: int  #579 (line in Coconut source)
    ) -> Returning[_coconut.typing.Sequence[bytes]]:  #580 (line in Coconut source)
    """
    zrangebyscoreLimit :: RedisCtx m f => ByteString -> Double -> Double -> Integer -> Integer -> m
        (f [ByteString])
    """  #584 (line in Coconut source)
    _coconut_type_expr_17 = lambda: not TYPE_CHECKING and _coconut.typing.Sequence[bytes]  #585 (line in Coconut source)
    return _coconut_tail_call_of(sendRequest)(_coconut.Annotated['_coconut.typing.Sequence[bytes]', _coconut_type_expr_17], ["ZRANGEBYSCORE", key, min_, max_, "LIMIT", offset, count])  #585 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(zrangebyscoreLimit)  #574 (line in Coconut source)


@_coconut_tco  #588 (line in Coconut source)
def zrangebyscoreWithscoresLimit(  #588 (line in Coconut source)
    key: ByteString,  #589 (line in Coconut source)
    min_: float,  #590 (line in Coconut source)
    max_: float,  #591 (line in Coconut source)
    offset: int,  #592 (line in Coconut source)
    count: int  #593 (line in Coconut source)
    ) -> Returning[_coconut.typing.Sequence[(_coconut.typing.Tuple[bytes, float])]]:  #594 (line in Coconut source)
    """
    zrangebyscoreWithscoresLimit :: RedisCtx m f => ByteString -> Double -> Double -> Integer ->
        Integer -> m (f [(ByteString, Double)])
    """  #598 (line in Coconut source)
    _coconut_type_expr_18 = lambda: not TYPE_CHECKING and _coconut.typing.Sequence[(_coconut.typing.Tuple[bytes, float])]  #599 (line in Coconut source)
    return _coconut_tail_call_of(sendRequest)(_coconut.Annotated['_coconut.typing.Sequence[(_coconut.tuple[bytes, float])]', _coconut_type_expr_18],  #599 (line in Coconut source)
        ["ZRANGEBYSCORE", key, min_, max_, "WITHSCORES", "LIMIT", offset, count])  #601 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(zrangebyscoreWithscoresLimit)  #588 (line in Coconut source)


@_coconut_tco  #605 (line in Coconut source)
def zrank(key: ByteString, member: ByteString) -> Returning[Maybe[int]]:  #605 (line in Coconut source)
    """
    zrank :: RedisCtx m f => ByteString -> ByteString -> m (f (Maybe Integer))
    -- determine the index of a member in a sorted set
    """  #609 (line in Coconut source)
    return _coconut_tail_call_of(sendRequest)(Maybe[int], ["ZRANK", key, member])  #610 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(zrank)  #605 (line in Coconut source)


@_coconut_tco  #613 (line in Coconut source)
def zrankWithScore(  #613 (line in Coconut source)
    key: ByteString,  #614 (line in Coconut source)
    member: ByteString  #615 (line in Coconut source)
    ) -> Returning[Maybe[(_coconut.typing.Tuple[int, float])]]:  #616 (line in Coconut source)
    """
    zrankWithScore :: RedisCtx m f => ByteString -> ByteString -> m (f (Maybe (Integer, Double)))
    -- since Redis 7.2.0
    """  #620 (line in Coconut source)
    _coconut_type_expr_19 = lambda: not TYPE_CHECKING and Maybe[(_coconut.typing.Tuple[int, float])]  #621 (line in Coconut source)
    return _coconut_tail_call_of(sendRequest)(_coconut.Annotated['Maybe[(_coconut.tuple[int, float])]', _coconut_type_expr_19], ["ZRANK", key, member, "WITHSCORE"])  #621 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(zrankWithScore)  #613 (line in Coconut source)


@_coconut_tco  #624 (line in Coconut source)
def zrem(key: ByteString, members: _coconut.typing.Sequence[ByteString]) -> Returning[int]:  #624 (line in Coconut source)
    """
    zrem :: RedisCtx m f => ByteString -> NonEmpty ByteString -> m (f Integer)
    -- with N number of elements in the sorted set, M number of elements to be
    --  removed
    """  #629 (line in Coconut source)
    return _coconut_tail_call_of(sendRequest)(int, ["ZREM", key, *members])  #630 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(zrem)  #624 (line in Coconut source)


@_coconut_tco  #633 (line in Coconut source)
def zremrangebylex(  #633 (line in Coconut source)
    key: ByteString,  #634 (line in Coconut source)
    min_: ByteString,  #635 (line in Coconut source)
    max_: ByteString  #636 (line in Coconut source)
    ) -> Returning[int]:  #637 (line in Coconut source)
    """
    zremrangebylex :: RedisCtx m f => ByteString -> ByteString -> ByteString -> m (f Integer)
    -- o(log(N)+M) with N being thee number of elements in thee sorted set and M
    --  the number of elements removed by the operation
    """  #642 (line in Coconut source)
    return _coconut_tail_call_of(sendRequest)(int, ["ZREMRANGEBYLEX", key, min_, max_])  #643 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(zremrangebylex)  #633 (line in Coconut source)


@_coconut_tco  #646 (line in Coconut source)
def zremrangebyrank(key: ByteString, start: int, stop: int) -> Returning[int]:  #646 (line in Coconut source)
    """
    zremrangebyrank :: RedisCtx m f => ByteString -> Integer -> Integer -> m (f Integer)
    -- /O(log(N)+M/ with N being the number of elements in the sorted set and M the
    --  number of elemnts removed by the operation
    """  #651 (line in Coconut source)
    return _coconut_tail_call_of(sendRequest)(int, ["ZREMRANGEBYRANK", key, start, stop])  #652 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(zremrangebyrank)  #646 (line in Coconut source)


@_coconut_tco  #655 (line in Coconut source)
def zremrangebyscore(key: ByteString, min_: float, max_: float) -> Returning[int]:  #655 (line in Coconut source)
    """
    zremrangebyscore :: RedisCtx m f => ByteString -> Double -> Double -> m (f Integer)
    -- with N number of elements in the set, M number of elements to be removed
    """  #659 (line in Coconut source)
    return _coconut_tail_call_of(sendRequest)(int, ["ZREMRANGEBYSCORE", key, min_, max_])  #660 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(zremrangebyscore)  #655 (line in Coconut source)


@_coconut_tco  #663 (line in Coconut source)
def zrevrange(key: ByteString, start: int, stop: int) -> Returning[_coconut.typing.Sequence[bytes]]:  #663 (line in Coconut source)
    """
    zrevrange :: RedisCtx m f => ByteString -> Integer -> Integer -> m (f [ByteString])
    """  #666 (line in Coconut source)
    _coconut_type_expr_20 = lambda: not TYPE_CHECKING and _coconut.typing.Sequence[bytes]  #667 (line in Coconut source)
    return _coconut_tail_call_of(sendRequest)(_coconut.Annotated['_coconut.typing.Sequence[bytes]', _coconut_type_expr_20], ["ZREVRANGE", key, start, stop])  #667 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(zrevrange)  #663 (line in Coconut source)


@_coconut_tco  #670 (line in Coconut source)
def zrevrangeWithscores(  #670 (line in Coconut source)
    key: ByteString,  #671 (line in Coconut source)
    start: int,  #672 (line in Coconut source)
    stop: int  #673 (line in Coconut source)
    ) -> Returning[_coconut.typing.Sequence[(_coconut.typing.Tuple[bytes, float])]]:  #674 (line in Coconut source)
    """
    zrevrangeWithscores :: RedisCtx m f => ByteString -> Integer -> Integer -> m (f [(ByteString, Double)])
    """  #677 (line in Coconut source)
    _coconut_type_expr_21 = lambda: not TYPE_CHECKING and _coconut.typing.Sequence[(_coconut.typing.Tuple[bytes, float])]  #678 (line in Coconut source)
    return _coconut_tail_call_of(sendRequest)(_coconut.Annotated['_coconut.typing.Sequence[(_coconut.tuple[bytes, float])]', _coconut_type_expr_21], ["ZREVRANGE", key, start, stop, "WITHSCORES"])  #678 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(zrevrangeWithscores)  #670 (line in Coconut source)


@_coconut_tco  #681 (line in Coconut source)
def zrevrangebyscore(key: ByteString, min_: float, max_: float) -> Returning[_coconut.typing.Sequence[bytes]]:  #681 (line in Coconut source)
    """
    zrevrangebyscore :: RedisCtx m f => ByteString -> Double -> Double -> m (f [ByteString])
    """  #684 (line in Coconut source)
    _coconut_type_expr_22 = lambda: not TYPE_CHECKING and _coconut.typing.Sequence[bytes]  #685 (line in Coconut source)
    return _coconut_tail_call_of(sendRequest)(_coconut.Annotated['_coconut.typing.Sequence[bytes]', _coconut_type_expr_22], ["ZREVRANGEBYSCORE", key, min_, max_])  #685 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(zrevrangebyscore)  #681 (line in Coconut source)


@_coconut_tco  #688 (line in Coconut source)
def zrevrangebyscoreWithscores(  #688 (line in Coconut source)
    key: ByteString,  #689 (line in Coconut source)
    min_: float,  #690 (line in Coconut source)
    max_: float  #691 (line in Coconut source)
    ) -> Returning[_coconut.typing.Sequence[(_coconut.typing.Tuple[bytes, float])]]:  #692 (line in Coconut source)
    """
    zrevrangebyscoreWithscores :: RedisCtx m f => ByteString -> Double -> Double -> m (f
        [(ByteString, Double)])
    """  #696 (line in Coconut source)
    _coconut_type_expr_23 = lambda: not TYPE_CHECKING and _coconut.typing.Sequence[(_coconut.typing.Tuple[bytes, float])]  #697 (line in Coconut source)
    return _coconut_tail_call_of(sendRequest)(_coconut.Annotated['_coconut.typing.Sequence[(_coconut.tuple[bytes, float])]', _coconut_type_expr_23]  #697 (line in Coconut source)
        , ["ZREVRANGEBYSCORE", key, min_, max_, "WITHSCORES"])  #698 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(zrevrangebyscoreWithscores)  #688 (line in Coconut source)


@_coconut_tco  #702 (line in Coconut source)
def zrevrangebyscoreLimit(  #702 (line in Coconut source)
    key: ByteString,  #703 (line in Coconut source)
    min_: float,  #704 (line in Coconut source)
    max_: float,  #705 (line in Coconut source)
    offset: int,  #706 (line in Coconut source)
    count: int  #707 (line in Coconut source)
    ) -> Returning[_coconut.typing.Sequence[bytes]]:  #708 (line in Coconut source)
    """
    zrevrangebyscoreLimit :: RedisCtx m f => ByteString -> Double -> Double -> Integer -> Integer
        -> m (f [ByteString])
    """  #712 (line in Coconut source)
    _coconut_type_expr_24 = lambda: not TYPE_CHECKING and _coconut.typing.Sequence[bytes]  #713 (line in Coconut source)
    return _coconut_tail_call_of(sendRequest)(_coconut.Annotated['_coconut.typing.Sequence[bytes]', _coconut_type_expr_24]  #713 (line in Coconut source)
        , ["ZREVRANGEBYSCORE", key, min_, max_, "LIMIT", offset, count])  #714 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(zrevrangebyscoreLimit)  #702 (line in Coconut source)


@_coconut_tco  #718 (line in Coconut source)
def zrevrangebyscoreWithscoresLimit(  #718 (line in Coconut source)
    key: ByteString,  #719 (line in Coconut source)
    min_: float,  #720 (line in Coconut source)
    max_: float,  #721 (line in Coconut source)
    offset: int,  #722 (line in Coconut source)
    count: int  #723 (line in Coconut source)
    ) -> Returning[_coconut.typing.Sequence[(_coconut.typing.Tuple[bytes, float])]]:  #724 (line in Coconut source)
    """
    zrevrangebyscoreWithscoresLimit :: RedisCtx m f => ByteString -> Double -> Double -> Integer ->
        Integer -> m (f [(ByteString, Double)])
    """  #728 (line in Coconut source)
    _coconut_type_expr_25 = lambda: not TYPE_CHECKING and _coconut.typing.Sequence[(_coconut.typing.Tuple[bytes, float])]  #729 (line in Coconut source)
    return _coconut_tail_call_of(sendRequest)(_coconut.Annotated['_coconut.typing.Sequence[(_coconut.tuple[bytes, float])]', _coconut_type_expr_25],  #729 (line in Coconut source)
        ["ZREVRANGEBYSCORE", key, min_, max_, "WITHSCORES", "LIMIT", offset, count])  #731 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(zrevrangebyscoreWithscoresLimit)  #718 (line in Coconut source)


@_coconut_tco  #735 (line in Coconut source)
def zrevrank(key: ByteString, member: ByteString) -> Returning[Maybe[int]]:  #735 (line in Coconut source)
    """
    zrevrank :: RedisCtx m f => ByteString -> ByteString -> m (f (Maybe Integer))
    -- determine the index of a member in a sorted set, with scores ordered from
    --  high to low
    """  #740 (line in Coconut source)
    return _coconut_tail_call_of(sendRequest)(Maybe[int], ["ZREVRANK", key, member])  #741 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(zrevrank)  #735 (line in Coconut source)


@_coconut_tco  #744 (line in Coconut source)
def zrevrankWithScore(  #744 (line in Coconut source)
    key: ByteString,  #745 (line in Coconut source)
    member: ByteString  #746 (line in Coconut source)
    ) -> Returning[Maybe[(_coconut.typing.Tuple[int, float])]]:  #747 (line in Coconut source)
    """
    zrevrankWithScore :: RedisCtx m f => ByteString -> ByteString -> m (f (Maybe (Integer, Double)))
    -- since Redis 7.2.0
    """  #751 (line in Coconut source)
    _coconut_type_expr_26 = lambda: not TYPE_CHECKING and Maybe[(_coconut.typing.Tuple[int, float])]  #752 (line in Coconut source)
    return _coconut_tail_call_of(sendRequest)(_coconut.Annotated['Maybe[(_coconut.tuple[int, float])]', _coconut_type_expr_26], ["ZREVRANK", key, member, "WITHSCORE"])  #752 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(zrevrankWithScore)  #744 (line in Coconut source)


@_coconut_tco  #755 (line in Coconut source)
def zscan(key: ByteString, cursor: Cursor) -> Returning[(_coconut.typing.Tuple[Cursor, _coconut.typing.Sequence[(_coconut.typing.Tuple[bytes, float])]])]:  #755 (line in Coconut source)
    """
    zscan :: RedisCtx m f => ByteString -> Cursor -> m (f (Cursor, [(ByteString, Double)]))
    """  #758 (line in Coconut source)
    return _coconut_tail_call_of(zscanOpts)(key, cursor, defaultScanOpts)  #759 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(zscan)  #755 (line in Coconut source)


@_coconut_tco  #762 (line in Coconut source)
def zscanOpts(  #762 (line in Coconut source)
    key: ByteString,  #763 (line in Coconut source)
    cursor: Cursor,  #764 (line in Coconut source)
    opts: ScanOpts  #765 (line in Coconut source)
    ) -> Returning[(_coconut.typing.Tuple[Cursor, _coconut.typing.Sequence[(_coconut.typing.Tuple[bytes, float])]])]:  #766 (line in Coconut source)
    """
    zscanOpts :: RedisCtx m f => ByteString -> Cursor -> ScanOpts -> m (f (Cursor, [(ByteString, Double)]))
    """  #769 (line in Coconut source)
    _coconut_type_expr_27 = lambda: not TYPE_CHECKING and (  #770 (line in Coconut source)
        _coconut.typing.Tuple[Cursor, _coconut.typing.Sequence[(_coconut.typing.Tuple[bytes, float])]])  #771 (line in Coconut source)
    return _coconut_tail_call_of(sendRequest)(_coconut.Annotated['(_coconut.tuple[Cursor, _coconut.typing.Sequence[(_coconut.tuple[bytes, float])]])', _coconut_type_expr_27]  #770 (line in Coconut source)
        , _addScanOpts(["ZSCAN", key, cursor], opts))  #771 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(zscanOpts)  #762 (line in Coconut source)


@_coconut_tco  #775 (line in Coconut source)
def zscore(key: ByteString, member: ByteString) -> Returning[Maybe[float]]:  #775 (line in Coconut source)
    """
    zscore :: RedisCtx m f => ByteString -> ByteString -> m (f (Maybe Double))
    -- get the score associated with the given member in a sorted set
    """  #779 (line in Coconut source)
    return _coconut_tail_call_of(sendRequest)(Maybe[float], ["ZSCORE", key, member])  #780 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(zscore)  #775 (line in Coconut source)


@_coconut_tco  #783 (line in Coconut source)
def zunion(keys: _coconut.typing.Sequence[ByteString]) -> Returning[_coconut.typing.Sequence[bytes]]:  #783 (line in Coconut source)
    """
    zunion :: RedisCtx m f => NonEmpty ByteString -> m (f [ByteString])
    -- returns the union of multiple sorted sets
    """  #787 (line in Coconut source)
    return _coconut_tail_call_of(zunionOpts)(keys, defaultZAggregateOpts)  #788 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(zunion)  #783 (line in Coconut source)


@_coconut_tco  #791 (line in Coconut source)
def zunionWithscores(keys: _coconut.typing.Sequence[ByteString]) -> Returning[_coconut.typing.Sequence[(_coconut.typing.Tuple[bytes, float])]]:  #791 (line in Coconut source)
    """
    zunionWithscores :: RedisCtx m f => NonEmpty ByteString -> m (f [(ByteString, Double)])
    -- returns the union of multiple sorted sets with scores
    """  #795 (line in Coconut source)
    return _coconut_tail_call_of(zunionWithscoresOpts)(keys, defaultZAggregateOpts)  #796 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(zunionWithscores)  #791 (line in Coconut source)


@_coconut_tco  #799 (line in Coconut source)
def zunionOpts(keys: _coconut.typing.Sequence[ByteString], opts: ZAggregateOpts) -> Returning[_coconut.typing.Sequence[bytes]]:  #799 (line in Coconut source)
    """
    zunionOpts :: RedisCtx m f => NonEmpty ByteString -> ZAggregateOpts -> m (f [ByteString])
    -- returns the union of multiple sorted sets
    """  #803 (line in Coconut source)
    _coconut_type_expr_28 = lambda: not TYPE_CHECKING and _coconut.typing.Sequence[bytes]  #804 (line in Coconut source)
    return _coconut_tail_call_of(sendRequest)(_coconut.Annotated['_coconut.typing.Sequence[bytes]', _coconut_type_expr_28], _zAggregateInternalArgs("ZUNION", keys, opts, False))  #804 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(zunionOpts)  #799 (line in Coconut source)


@_coconut_tco  #807 (line in Coconut source)
def zunionWithscoresOpts(  #807 (line in Coconut source)
    keys: _coconut.typing.Sequence[ByteString],  #808 (line in Coconut source)
    opts: ZAggregateOpts  #809 (line in Coconut source)
    ) -> Returning[_coconut.typing.Sequence[(_coconut.typing.Tuple[bytes, float])]]:  #810 (line in Coconut source)
    """
    zunionWithscoresOpts :: RedisCtx m f => NonEmpty ByteString -> ZAggregateOpts -> m (f
        [(ByteString, Double)])
    -- returns the union of multiple sorted sets with scores
    """  #815 (line in Coconut source)
    _coconut_type_expr_29 = lambda: not TYPE_CHECKING and _coconut.typing.Sequence[(_coconut.typing.Tuple[bytes, float])]  #816 (line in Coconut source)
    return _coconut_tail_call_of(sendRequest)(_coconut.Annotated['_coconut.typing.Sequence[(_coconut.tuple[bytes, float])]', _coconut_type_expr_29]  #816 (line in Coconut source)
        , _zAggregateInternalArgs("ZUNION", keys, opts, True))  #817 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(zunionWithscoresOpts)  #807 (line in Coconut source)


@_coconut_tco  #821 (line in Coconut source)
def zunionstore(  #821 (line in Coconut source)
    dest: ByteString,  #822 (line in Coconut source)
    keys: _coconut.typing.Sequence[ByteString],  #823 (line in Coconut source)
    aggregate: Aggregate  #824 (line in Coconut source)
    ) -> Returning[int]:  #825 (line in Coconut source)
    """
    zunionstore :: RedisCtx m f => ByteString -> [ByteString] -> Aggregate -> m (f Integer)
    """  #828 (line in Coconut source)
    return _coconut_tail_call_of(_zstoreInternal)("ZUNIONSTORE", dest, keys, [], aggregate)  #829 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(zunionstore)  #821 (line in Coconut source)


@_coconut_tco  #832 (line in Coconut source)
def zunionstoreWeights(  #832 (line in Coconut source)
    dest: ByteString,  #833 (line in Coconut source)
    weightedKeys: _coconut.typing.Sequence[(_coconut.typing.Tuple[ByteString, float])],  #834 (line in Coconut source)
    aggregate: Aggregate  #835 (line in Coconut source)
    ) -> Returning[int]:  #836 (line in Coconut source)
    """
    zunionstoreWeights :: RedisCtx m f => ByteString -> [(ByteString, Double)] -> Aggregate -> m (f Integer)
    -- zunionstore, with a weight for each of the sets
    """  #840 (line in Coconut source)
    return _coconut_tail_call_of(_zstoreInternal)(  #841 (line in Coconut source)
        "ZUNIONSTORE",  #842 (line in Coconut source)
        dest,  #843 (line in Coconut source)
        [key for key, _ in weightedKeys],  #844 (line in Coconut source)
        [weight for _, weight in weightedKeys],  #845 (line in Coconut source)
        aggregate)  #846 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(zunionstoreWeights)  #832 (line in Coconut source)


__all__ = [  #850 (line in Coconut source)
    "bzpopmax",  #851 (line in Coconut source)
    "bzpopmin",  #852 (line in Coconut source)
    "ZaddOpts",  #853 (line in Coconut source)
    "defaultZaddOpts",  #854 (line in Coconut source)
    "zadd",  #855 (line in Coconut source)
    "zaddOpts",  #856 (line in Coconut source)
    "zcard",  #857 (line in Coconut source)
    "zcount",  #858 (line in Coconut source)
    "zdiff",  #859 (line in Coconut source)
    "zdiffWithscores",  #860 (line in Coconut source)
    "zdiffstore",  #861 (line in Coconut source)
    "zincrby",  #862 (line in Coconut source)
    "Aggregate",  #863 (line in Coconut source)
    "Sum",  #864 (line in Coconut source)
    "Min",  #865 (line in Coconut source)
    "Max",  #866 (line in Coconut source)
    "ZPopMinMax",  #867 (line in Coconut source)
    "ZPopMin",  #868 (line in Coconut source)
    "ZPopMax",  #869 (line in Coconut source)
    "ZPopResponse",  #870 (line in Coconut source)
    "zmpop",  #871 (line in Coconut source)
    "zmpopCount",  #872 (line in Coconut source)
    "bzmpop",  #873 (line in Coconut source)
    "bzmpopCount",  #874 (line in Coconut source)
    "ZAggregateOpts",  #875 (line in Coconut source)
    "defaultZAggregateOpts",  #876 (line in Coconut source)
    "zinter",  #877 (line in Coconut source)
    "zinterWithscores",  #878 (line in Coconut source)
    "zinterOpts",  #879 (line in Coconut source)
    "zinterWithscoresOpts",  #880 (line in Coconut source)
    "zinterstore",  #881 (line in Coconut source)
    "zinterstoreWeights",  #882 (line in Coconut source)
    "zlexcount",  #883 (line in Coconut source)
    "zmscore",  #884 (line in Coconut source)
    "zpopmin",  #885 (line in Coconut source)
    "zpopmax",  #886 (line in Coconut source)
    "zrandmember",  #887 (line in Coconut source)
    "zrandmemberN",  #888 (line in Coconut source)
    "zrandmemberWithscores",  #889 (line in Coconut source)
    "zrange",  #890 (line in Coconut source)
    "zrangeWithscores",  #891 (line in Coconut source)
    "ZRangeStoreRange",  #892 (line in Coconut source)
    "ZRangeStoreByIndex",  #893 (line in Coconut source)
    "ZRangeStoreByScore",  #894 (line in Coconut source)
    "ZRangeStoreByLex",  #895 (line in Coconut source)
    "ZRangeStoreOpts",  #896 (line in Coconut source)
    "defaultZRangeStoreOpts",  #897 (line in Coconut source)
    "zrangestore",  #898 (line in Coconut source)
    "zrangestoreOpts",  #899 (line in Coconut source)
    "RangeLex",  #900 (line in Coconut source)
    "Incl",  #901 (line in Coconut source)
    "Excl",  #902 (line in Coconut source)
    "Minr",  #903 (line in Coconut source)
    "Maxr",  #904 (line in Coconut source)
    "zrangebylex",  #905 (line in Coconut source)
    "zrangebylexLimit",  #906 (line in Coconut source)
    "zrangebyscore",  #907 (line in Coconut source)
    "zrangebyscoreWithscores",  #908 (line in Coconut source)
    "zrangebyscoreLimit",  #909 (line in Coconut source)
    "zrangebyscoreWithscoresLimit",  #910 (line in Coconut source)
    "zrank",  #911 (line in Coconut source)
    "zrankWithScore",  #912 (line in Coconut source)
    "zrem",  #913 (line in Coconut source)
    "zremrangebylex",  #914 (line in Coconut source)
    "zremrangebyrank",  #915 (line in Coconut source)
    "zremrangebyscore",  #916 (line in Coconut source)
    "zrevrange",  #917 (line in Coconut source)
    "zrevrangeWithscores",  #918 (line in Coconut source)
    "zrevrangebyscore",  #919 (line in Coconut source)
    "zrevrangebyscoreWithscores",  #920 (line in Coconut source)
    "zrevrangebyscoreLimit",  #921 (line in Coconut source)
    "zrevrangebyscoreWithscoresLimit",  #922 (line in Coconut source)
    "zrevrank",  #923 (line in Coconut source)
    "zrevrankWithScore",  #924 (line in Coconut source)
    "zscan",  #925 (line in Coconut source)
    "zscanOpts",  #926 (line in Coconut source)
    "zscore",  #927 (line in Coconut source)
    "zunion",  #928 (line in Coconut source)
    "zunionWithscores",  #929 (line in Coconut source)
    "zunionOpts",  #930 (line in Coconut source)
    "zunionWithscoresOpts",  #931 (line in Coconut source)
    "zunionstore",  #932 (line in Coconut source)
    "zunionstoreWeights"]  #933 (line in Coconut source)
