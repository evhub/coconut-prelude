#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xff128780

# Compiled with Coconut version 3.4.0-post_dev141
# This file was compiled from ../../../../prelude-source/System/Random/MWC/CondensedTable.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
System.Random.MWC.CondensedTable (the mwc-random package): discrete
distributions that are looked up in tables, for generating many numbers from
the same one.

    table = tableFromWeights([("heads", 3), ("tails", 1)])
    genFromTable(table, gen)

The probabilities are rounded to multiples of 2^-32.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev141', '39', True)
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



if TYPE_CHECKING:  #12 (line in Coconut source)
    import typing as T  #12 (line in Coconut source)
else:  #12 (line in Coconut source)
    try:  #12 (line in Coconut source)
        T = _coconut.typing  #12 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #12 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #12 (line in Coconut source)

from bisect import bisect_right as _bisect_right  #14 (line in Coconut source)

from prelude.base.types import error  #16 (line in Coconut source)
from prelude.Data.Vector import Vector  #17 (line in Coconut source)
from prelude.Statistics.Distribution import probability  #18 (line in Coconut source)
from prelude.Statistics.Distribution.Binomial import binomial  #19 (line in Coconut source)
from prelude.Statistics.Distribution.Poisson import poisson  #20 (line in Coconut source)
from prelude.System.Random import genWord32  #21 (line in Coconut source)
from prelude.System.Random.Stateful import modifyGen  #22 (line in Coconut source)


_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #25 (line in Coconut source)
if TYPE_CHECKING:  #25 (line in Coconut source)
    class _coconut_data_fields_CondensedTable(_coconut.typing.Tuple['Vector[_coconut_typevar_A_0]', 'Vector[int]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_0]):  #25 (line in Coconut source)
        __match_args__ = ('outcomes', 'limits')  #25 (line in Coconut source)
        def __new__(cls, outcomes: 'Vector[_coconut_typevar_A_0]', limits: 'Vector[int]'):  #25 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #25 (line in Coconut source)
        @_coconut.property  #25 (line in Coconut source)
        def outcomes(self) -> 'Vector[_coconut_typevar_A_0]':  #25 (line in Coconut source)
            raise _coconut.NotImplementedError()  #25 (line in Coconut source)
        @_coconut.property  #25 (line in Coconut source)
        def limits(self) -> 'Vector[int]':  #25 (line in Coconut source)
            raise _coconut.NotImplementedError()  #25 (line in Coconut source)
else:  #25 (line in Coconut source)
    class _coconut_data_fields_CondensedTable(_coconut.NamedTuple("CondensedTable", [("outcomes", 'Vector[_coconut_typevar_A_0]'), ("limits", 'Vector[int]')]), _coconut.typing.Generic[_coconut_typevar_A_0]):  #25 (line in Coconut source)
        __slots__ = ()  #25 (line in Coconut source)
class CondensedTable(_coconut_data_fields_CondensedTable[_coconut_typevar_A_0], _coconut.typing.Generic[_coconut_typevar_A_0]):  #25 (line in Coconut source)
    """
    data CondensedTable v a
    -- each outcome, and the first 32-bit word that's past it (Haskell's are
    --  four arrays, by the bytes of a word, but a binary search is faster
    --  here)
    """  #31 (line in Coconut source)


    __slots__ = ()  #25 (line in Coconut source)
    _coconut_is_data = True  #25 (line in Coconut source)
    __match_args__ = ('outcomes', 'limits')  #25 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #25 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #25 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #25 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #25 (line in Coconut source)
    def __eq__(self, other):  #25 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #25 (line in Coconut source)
    def __hash__(self):  #25 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #25 (line in Coconut source)
    if not TYPE_CHECKING:  #25 (line in Coconut source)
        outcomes: Vector[_coconut_typevar_A_0]  #25 (line in Coconut source)
        limits: Vector[int]  #25 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #25 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #25 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #25 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #25 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #25 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #25 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (outcomes, limits,) = _coconut.data_field_getters(2)  #25 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #25 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('outcomes', 'limits'))  #25 (line in Coconut source)

_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #34 (line in Coconut source)
if TYPE_CHECKING:  #34 (line in Coconut source)
    CondensedTableV = _coconut.TypeAliasType("CondensedTableV", 'CondensedTable[_coconut_typevar_A_1]', type_params=(_coconut_typevar_A_1,))  # type: _coconut.typing.TypeAlias  #34 (line in Coconut source)
else:  #34 (line in Coconut source)
    CondensedTableV = _coconut_type_alias('CondensedTableV', 'CondensedTable[_coconut_typevar_A_1]', _coconut.globals(), None, None, (_coconut_typevar_A_1,))  #34 (line in Coconut source)

_coconut_typevar_A_2 = _coconut.typing.TypeVar("_coconut_typevar_A_2", infer_variance=True)  #35 (line in Coconut source)
if TYPE_CHECKING:  #35 (line in Coconut source)
    CondensedTableU = _coconut.TypeAliasType("CondensedTableU", 'CondensedTable[_coconut_typevar_A_2]', type_params=(_coconut_typevar_A_2,))  # type: _coconut.typing.TypeAlias  #35 (line in Coconut source)
else:  #35 (line in Coconut source)
    CondensedTableU = _coconut_type_alias('CondensedTableU', 'CondensedTable[_coconut_typevar_A_2]', _coconut.globals(), None, None, (_coconut_typevar_A_2,))  #35 (line in Coconut source)



@_coconut_tco  #38 (line in Coconut source)
def genFromTable(table: CondensedTable[T.Any], gen: T.Any) -> T.Any:  #38 (line in Coconut source)
    """
    genFromTable :: (StatefulGen g m, Vector v a) => CondensedTable v a -> g -> m a
    """  #41 (line in Coconut source)
    @_coconut_match_params('1 _coconut_match_arg_0')  #42 (line in Coconut source)
    def _coconut_lambda_0(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #42 (line in Coconut source)
        if TYPE_CHECKING:  #42 (line in Coconut source)
            _coconut_match_set_name_w = _coconut.unmatched  #42 (line in Coconut source)
            _coconut_match_set_name_g = _coconut.unmatched  #42 (line in Coconut source)
            w = _coconut.unmatched  #44 (line in Coconut source)
            g = _coconut.unmatched  #44 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #44 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #42 (line in Coconut source)
        if not (_coconut_match_args_len == 1):  #42 (line in Coconut source)
            raise _coconut_FunctionMatchError('def ((w, g))', _coconut_match_args, _coconut_match_kwargs)  #42 (line in Coconut source)
        _coconut_match_temp_0 = _coconut_match_args[0]  #42 (line in Coconut source)
        if not (((_coconut.isinstance(_coconut_match_temp_0, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_0, _coconut.list) or _coconut.isinstance(_coconut_match_temp_0, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_0, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_0) == 2)):  #42 (line in Coconut source)
            raise _coconut_FunctionMatchError('def ((w, g))', _coconut_match_args, _coconut_match_kwargs)  #42 (line in Coconut source)
        _coconut_match_set_name_w = _coconut_match_temp_0[0]  #42 (line in Coconut source)
        _coconut_match_set_name_g = _coconut_match_temp_0[1]  #42 (line in Coconut source)
        if _coconut_match_kwargs:  #42 (line in Coconut source)
            raise _coconut_FunctionMatchError('def ((w, g))', _coconut_match_args, _coconut_match_kwargs)  #42 (line in Coconut source)
        w = _coconut_match_set_name_w  #42 (line in Coconut source)
        g = _coconut_match_set_name_g  #42 (line in Coconut source)
        if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_0, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_0, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_0, _coconut.str_like_types)):  #42 (line in Coconut source)
            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def ((w, g))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #42 (line in Coconut source)
        return (table.outcomes[_bisect_right(table.limits, w)], g)  #44 (line in Coconut source)

    return _coconut_tail_call_of(modifyGen)(  #42 (line in Coconut source)
        gen,  #43 (line in Coconut source)
        _coconut_base_compose(genWord32, (_coconut_lambda_0, 0, False)))  #44 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(genFromTable)  #38 (line in Coconut source)


_coconut_typevar_A_3 = _coconut.typing.TypeVar("_coconut_typevar_A_3", infer_variance=True)  #48 (line in Coconut source)

@_coconut_tco  #52 (line in Coconut source)
def tableFromProbabilities(xs: _coconut.typing.Iterable[(_coconut.typing.Tuple[_coconut_typevar_A_3, float])]) -> CondensedTable[_coconut_typevar_A_3]:  #48 (line in Coconut source)
    """
    tableFromProbabilities :: Vector v (a, Double) => v (a, Double) -> CondensedTable v a
    -- given each outcome's probability, which must add up to 1
    """  #52 (line in Coconut source)
    return _coconut_tail_call_of(tableFromIntWeights)([(x, min(2**32 - 1, round(p * 2**32))) for x, p in xs if p > 0])  #53 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(tableFromProbabilities)  #48 (line in Coconut source)


_coconut_typevar_A_4 = _coconut.typing.TypeVar("_coconut_typevar_A_4", infer_variance=True)  #56 (line in Coconut source)

@_coconut_tco  #60 (line in Coconut source)
def tableFromWeights(xs: _coconut.typing.Iterable[(_coconut.typing.Tuple[_coconut_typevar_A_4, float])]) -> CondensedTable[_coconut_typevar_A_4]:  #56 (line in Coconut source)
    """
    tableFromWeights :: Vector v (a, Double) => v (a, Double) -> CondensedTable v a
    -- given weights that can add up to anything
    """  #60 (line in Coconut source)
    _coconut_where_positive_0 = [(x, w) for x, w in xs if w > 0]  #65 (line in Coconut source)
    _coconut_where_total_0 = sum((w for _, w in _coconut_where_positive_0))  #66 (line in Coconut source)


    if _coconut_where_positive_0:  #62 (line in Coconut source)
        return _coconut_tail_call_of(tableFromProbabilities)(((x, w / _coconut_where_total_0) for x, w in _coconut_where_positive_0))  #62 (line in Coconut source)
    return _coconut_tail_call_of(error)("tableFromWeights: no positive weights")  #63 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(tableFromWeights)  #56 (line in Coconut source)


_coconut_typevar_A_5 = _coconut.typing.TypeVar("_coconut_typevar_A_5", infer_variance=True)  #69 (line in Coconut source)

@_coconut_tco  #73 (line in Coconut source)
def tableFromIntWeights(xs: _coconut.typing.Iterable[(_coconut.typing.Tuple[_coconut_typevar_A_5, int])]) -> CondensedTable[_coconut_typevar_A_5]:  #69 (line in Coconut source)
    """
    tableFromIntWeights :: Vector v (a, Word32) => v (a, Word32) -> CondensedTable v a
    -- given weights that add up to 2^32, or almost do
    """  #73 (line in Coconut source)
    _coconut_where_positive_1 = [(x, w) for x, w in xs if w != 0]  #78 (line in Coconut source)
    _coconut_where_total_1 = sum((w for _, w in _coconut_where_positive_1))  #79 (line in Coconut source)
    # (rounded so that they do)
    _coconut_where_sums_0 = [s * 2**32 // _coconut_where_total_1 for s in scan((_coconut.operator.add), [w for _, w in _coconut_where_positive_1])]  #81 (line in Coconut source)


    if _coconut_where_positive_1:  #75 (line in Coconut source)
        return CondensedTable(tuple((x for x, _ in _coconut_where_positive_1)), tuple(_coconut_where_sums_0[:-1]))  #75 (line in Coconut source)
    return _coconut_tail_call_of(error)("tableFromIntWeights: empty table")  #76 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(tableFromIntWeights)  #69 (line in Coconut source)


_negligible = 2.0**-33  #84 (line in Coconut source)


@_coconut_tco  #87 (line in Coconut source)
def tablePoisson(rate: float) -> CondensedTable[int]:  #87 (line in Coconut source)
    """
    tablePoisson :: Double -> CondensedTableU Int
    """  #90 (line in Coconut source)
    _coconut_where_d_0 = poisson(max(rate, 0))  #95 (line in Coconut source)
    _coconut_where_mode_0 = int(rate)  #96 (line in Coconut source)
    def _coconut_lambda_builder_0(_coconut_lambda_locals_0, _coconut_lambda_refs_0):  #97 (line in Coconut source)
        if TYPE_CHECKING:  #97 (line in Coconut source)
            start = step = _coconut.typing.cast(_coconut.typing.Any, None)  #97 (line in Coconut source)
        else:  #97 (line in Coconut source)
            try: start = _coconut_lambda_locals_0['start'] if 'start' in _coconut_lambda_locals_0 else _coconut_lambda_refs_0()[0]()  #97 (line in Coconut source)
            except _coconut.NameError: pass  #97 (line in Coconut source)
            try: step = _coconut_lambda_locals_0['step'] if 'step' in _coconut_lambda_locals_0 else _coconut_lambda_refs_0()[1]()  #97 (line in Coconut source)
            except _coconut.NameError: pass  #97 (line in Coconut source)
        if TYPE_CHECKING:  #97 (line in Coconut source)
            _coconut_lambda_1 = (lambda _coconut_lambda_arg_0: ([(p >= _negligible) for [_coconut_wildcard, p] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #100 (line in Coconut source)
        else:  #97 (line in Coconut source)
            @_coconut_match_params('1 _coconut_match_arg_0')  #97 (line in Coconut source)
            def _coconut_lambda_1(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #97 (line in Coconut source)
                if TYPE_CHECKING:  #97 (line in Coconut source)
                    _coconut_match_set_name_p = _coconut.unmatched  #97 (line in Coconut source)
                    p = _coconut.unmatched  #100 (line in Coconut source)
                _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #100 (line in Coconut source)

                _coconut_match_args_len = _coconut.len(_coconut_match_args)  #97 (line in Coconut source)
                if not (_coconut_match_args_len == 1):  #97 (line in Coconut source)
                    raise _coconut_FunctionMatchError('def ((_, p))', _coconut_match_args, _coconut_match_kwargs)  #97 (line in Coconut source)
                _coconut_match_temp_1 = _coconut_match_args[0]  #97 (line in Coconut source)
                if not (((_coconut.isinstance(_coconut_match_temp_1, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_1, _coconut.list) or _coconut.isinstance(_coconut_match_temp_1, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_1, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_1) == 2)):  #97 (line in Coconut source)
                    raise _coconut_FunctionMatchError('def ((_, p))', _coconut_match_args, _coconut_match_kwargs)  #97 (line in Coconut source)
                _coconut_match_set_name_p = _coconut_match_temp_1[1]  #97 (line in Coconut source)
                if _coconut_match_kwargs:  #97 (line in Coconut source)
                    raise _coconut_FunctionMatchError('def ((_, p))', _coconut_match_args, _coconut_match_kwargs)  #97 (line in Coconut source)
                p = _coconut_match_set_name_p  #97 (line in Coconut source)
                if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_1, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_1, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_1, _coconut.str_like_types)):  #97 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def ((_, p))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #97 (line in Coconut source)
                return p >= _negligible  #100 (line in Coconut source)

        return _coconut_lambda_1  #97 (line in Coconut source)
    _coconut_where_from__0 = lambda start, step: (  #97 (line in Coconut source)
        (takewhile)(((lambda _coconut_lambda_arg_0: ([(p >= _negligible) for [_coconut_wildcard, p] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_builder_0(_coconut.locals(), TYPE_CHECKING or (lambda: (lambda: start, lambda: step, )))),  #100 (line in Coconut source)
        (map)(lambda k: (k, probability(_coconut_where_d_0, k)),  #99 (line in Coconut source)
        count(start, step))))  #98 (line in Coconut source)


    if rate < 0:  #92 (line in Coconut source)
        return _coconut_tail_call_of(error)("tablePoisson: negative lambda")  #92 (line in Coconut source)
    return _coconut_tail_call_of(tableFromWeights)(_coconut_chain(_coconut_lazy_list(_coconut_func() for _coconut_func in (lambda: _coconut_where_from__0(_coconut_where_mode_0, 1), lambda: _coconut_where_from__0(_coconut_where_mode_0 - 1, -1)))))  #93 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(tablePoisson)  #87 (line in Coconut source)


@_coconut_tco  #104 (line in Coconut source)
def tableBinomial(n: int, p: float) -> CondensedTable[int]:  #104 (line in Coconut source)
    """
    tableBinomial :: Int -> Double -> CondensedTableU Int
    """  #107 (line in Coconut source)
    _coconut_where_d_1 = binomial(max(n, 0), p)  #112 (line in Coconut source)


    if n <= 0:  #109 (line in Coconut source)
        return _coconut_tail_call_of(error)("tableBinomial: non-positive number of tries")  #109 (line in Coconut source)
    return _coconut_tail_call_of(tableFromWeights)(((k, probability(_coconut_where_d_1, k)) for k in range(n + 1)))  #110 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(tableBinomial)  #104 (line in Coconut source)


__all__ = [  #115 (line in Coconut source)
    "CondensedTable",  #116 (line in Coconut source)
    "genFromTable",  #117 (line in Coconut source)
    "tableFromProbabilities",  #118 (line in Coconut source)
    "tableFromWeights",  #119 (line in Coconut source)
    "tableFromIntWeights",  #120 (line in Coconut source)
    "tablePoisson",  #121 (line in Coconut source)
    "tableBinomial",  #122 (line in Coconut source)
    "CondensedTableV",  #123 (line in Coconut source)
    "CondensedTableU"]  #124 (line in Coconut source)
