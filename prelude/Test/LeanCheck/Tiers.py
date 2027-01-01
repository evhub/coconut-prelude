#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xed23652a

# Compiled with Coconut version 3.4.0-post_dev142
# This file was compiled from ../../../prelude-source/Test/LeanCheck/Tiers.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Test.LeanCheck.Tiers: more ways to make tiers, for a type's __tiers__.

    data Bag[A](items: A[]):
        @staticmethod
        def __tiers__(tp: T.Any = int) -> Tiered[Bag] = bagCons(Bag, tp)
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev142', '39', True)
    _coconut_cached__coconut__ = _coconut_sys.modules.get('__coconut__')
    _coconut_file_dir = _coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.abspath(__file__))))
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
            _coconut_module_name = ".".join((__name__ if "__path__" in globals() else __name__.rpartition(".")[0]).split(".")[:-2])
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



if TYPE_CHECKING:  #9 (line in Coconut source)
    import typing as T  #9 (line in Coconut source)
else:  #9 (line in Coconut source)
    try:  #9 (line in Coconut source)
        T = _coconut.typing  #9 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #9 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #9 (line in Coconut source)

from prelude.base.io import IO  #11 (line in Coconut source)
from prelude.base.io import putStrLn  #11 (line in Coconut source)
from prelude.base.show import show  #12 (line in Coconut source)
from prelude.base.types import Just  #13 (line in Coconut source)
from prelude.base.types import Maybe  #13 (line in Coconut source)
from prelude.base.types import Unit  #13 (line in Coconut source)
from prelude.Test.LeanCheck.Core import Tiered  #14 (line in Coconut source)
from prelude.Test.LeanCheck.Core import asTiers  #14 (line in Coconut source)
from prelude.Test.LeanCheck.Core import bagChoicesWith  #14 (line in Coconut source)
from prelude.Test.LeanCheck.Core import bagsOf  #14 (line in Coconut source)
from prelude.Test.LeanCheck.Core import choicesWith  #14 (line in Coconut source)
from prelude.Test.LeanCheck.Core import concatT  #14 (line in Coconut source)
from prelude.Test.LeanCheck.Core import cons0  #14 (line in Coconut source)
from prelude.Test.LeanCheck.Core import delay  #14 (line in Coconut source)
from prelude.Test.LeanCheck.Core import filterT  #14 (line in Coconut source)
from prelude.Test.LeanCheck.Core import listsOf  #14 (line in Coconut source)
from prelude.Test.LeanCheck.Core import mapT  #14 (line in Coconut source)
from prelude.Test.LeanCheck.Core import maps  #14 (line in Coconut source)
from prelude.Test.LeanCheck.Core import noDupListsOf  #14 (line in Coconut source)
from prelude.Test.LeanCheck.Core import normalizeT  #14 (line in Coconut source)
from prelude.Test.LeanCheck.Core import productWith  #14 (line in Coconut source)
from prelude.Test.LeanCheck.Core import products  #14 (line in Coconut source)
from prelude.Test.LeanCheck.Core import setChoicesWith  #14 (line in Coconut source)
from prelude.Test.LeanCheck.Core import setsOf  #14 (line in Coconut source)
from prelude.Test.LeanCheck.Core import tiers  #14 (line in Coconut source)
from prelude.Test.LeanCheck.Core import tiersFrom  #14 (line in Coconut source)
from prelude.Test.LeanCheck.Function import finite  #36 (line in Coconut source)


@_coconut_tco  #39 (line in Coconut source)
def listCons(func: _coconut.typing.Callable[[T.Any], T.Any], tp: T.Any) -> Tiered[T.Any]:  #39 (line in Coconut source)
    """
    listCons :: Listable a => ([a] -> b) -> [[b]]
    """  #42 (line in Coconut source)
    return _coconut_tail_call_of(mapT)(func, listsOf(tiers(tp)))  #43 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(listCons)  #39 (line in Coconut source)


@_coconut_tco  #46 (line in Coconut source)
def bagCons(func: _coconut.typing.Callable[[T.Any], T.Any], tp: T.Any) -> Tiered[T.Any]:  #46 (line in Coconut source)
    """
    bagCons :: Listable a => ([a] -> b) -> [[b]]
    -- for a constructor that takes a list whose order doesn't matter
    """  #50 (line in Coconut source)
    return _coconut_tail_call_of(mapT)(func, bagsOf(tiers(tp)))  #51 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(bagCons)  #46 (line in Coconut source)


@_coconut_tco  #54 (line in Coconut source)
def setCons(func: _coconut.typing.Callable[[T.Any], T.Any], tp: T.Any) -> Tiered[T.Any]:  #54 (line in Coconut source)
    """
    setCons :: Listable a => ([a] -> b) -> [[b]]
    -- for a constructor that takes a list that's a set
    """  #58 (line in Coconut source)
    return _coconut_tail_call_of(mapT)(func, setsOf(tiers(tp)))  #59 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(setCons)  #54 (line in Coconut source)


@_coconut_tco  #62 (line in Coconut source)
def noDupListCons(func: _coconut.typing.Callable[[T.Any], T.Any], tp: T.Any) -> Tiered[T.Any]:  #62 (line in Coconut source)
    """
    noDupListCons :: Listable a => ([a] -> b) -> [[b]]
    -- for a constructor that takes a list without repetitions
    """  #66 (line in Coconut source)
    return _coconut_tail_call_of(mapT)(func, noDupListsOf(tiers(tp)))  #67 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(noDupListCons)  #62 (line in Coconut source)


@_coconut_tco  #70 (line in Coconut source)
def mapCons(func: _coconut.typing.Callable[[T.Any], T.Any], key: T.Any, value: T.Any) -> Tiered[T.Any]:  #70 (line in Coconut source)
    """
    mapCons :: (Listable a, Listable b) => ([(a,b)] -> c) -> [[c]]
    -- for a constructor that takes a list of pairs whose keys are different
    """  #74 (line in Coconut source)
    return _coconut_tail_call_of(mapT)(func, maps(tiers(key), tiers(value)))  #75 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(mapCons)  #70 (line in Coconut source)


if TYPE_CHECKING:  #78 (line in Coconut source)
    _coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #78 (line in Coconut source)
    @_coconut_tco  #78 (line in Coconut source)
    def maybeCons0(mx: Maybe[_coconut_typevar_A_0]) -> Tiered[_coconut_typevar_A_0]:  #78 (line in Coconut source)
        """
    maybeCons0 :: Maybe b -> [[b]]
    """  #78 (line in Coconut source)

        _coconut_case_fields_0 = _coconut_match_fields(None, Just, 'Just', 1)  # type: _coconut_matched_fields  #83 (line in Coconut source)
        if _coconut.isinstance(mx, Just):  #83 (line in Coconut source)
            x = _coconut.data_fields_tuple(_coconut.fields_of(Just)(mx))[0]  #83 (line in Coconut source)
            return cons0(x)  #83 (line in Coconut source)
        return Tiered.__empty__()  #84 (line in Coconut source)


else:  #78 (line in Coconut source)
    @_coconut_tco  #78 (line in Coconut source)
    @_coconut_match_params('1 mx')  #78 (line in Coconut source)
    def maybeCons0(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #78 (line in Coconut source)
        """
    maybeCons0 :: Maybe b -> [[b]]
    """  #78 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #78 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #78 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #78 (line in Coconut source)
        if not _coconut_match_check_0:  #83 (line in Coconut source)
            if _coconut_match_args_len == 1:  #83 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[0]  #83 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_0, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just)):  #83 (line in Coconut source)
                    _coconut_match_temp_1 = _coconut_match_fields(_coconut_match_temp_0, Just, 'Just', 1)  # type: _coconut_matched_fields  #83 (line in Coconut source)
                    if _coconut_match_temp_1 is not None:  #83 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_1[0]  #83 (line in Coconut source)
                        if not _coconut_match_kwargs:  #83 (line in Coconut source)
                            _coconut_match_check_0 = True  #83 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_1 is None:  #83 (line in Coconut source)
                        _coconut_match_check_0 = None  #83 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_0, Just, 'Just', 1, ())  #83 (line in Coconut source)
            if _coconut_match_check_0:  #83 (line in Coconut source)
                x = _coconut_match_set_name_x  #83 (line in Coconut source)

                return _coconut_tail_call_of(cons0)(x)  #83 (line in Coconut source)

        if not _coconut_match_check_0:  #84 (line in Coconut source)
            if _coconut_match_args_len == 1:  #84 (line in Coconut source)
                if not _coconut_match_kwargs:  #84 (line in Coconut source)
                    _coconut_match_check_0 = True  #84 (line in Coconut source)
            if _coconut_match_check_0:  #84 (line in Coconut source)

                return _coconut_tail_call_of(Tiered.__empty__)()  #84 (line in Coconut source)



        if not _coconut_match_check_0:  #78 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def maybeCons0[A]', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_0 is None and _coconut_match_left_out_0)  #78 (line in Coconut source)




@_coconut_tco  #87 (line in Coconut source)
def maybeCons1(func: _coconut.typing.Callable[[T.Any], Maybe[T.Any]], tp: T.Any) -> Tiered[T.Any]:  #87 (line in Coconut source)
    """
    maybeCons1 :: Listable a => (a -> Maybe b) -> [[b]]
    -- cons1, without the values for which func gives Nothing
    """  #91 (line in Coconut source)
    return _coconut_tail_call_of(delay)(mapMaybeT(func, tiers(tp)))  #92 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(maybeCons1)  #87 (line in Coconut source)


@_coconut_tco  #95 (line in Coconut source)
def maybeCons2(  #95 (line in Coconut source)
    func: _coconut.typing.Callable[[T.Any, T.Any], Maybe[T.Any]],  #96 (line in Coconut source)
    tp: T.Any,  #97 (line in Coconut source)
    tp2: T.Any  #98 (line in Coconut source)
    ) -> Tiered[T.Any]:  #99 (line in Coconut source)
    """
    maybeCons2 :: (Listable a, Listable b) => (a -> b -> Maybe c) -> [[c]]
    """  #102 (line in Coconut source)
    return _coconut_tail_call_of(delay)(productMaybeWith(func, tiers(tp), tiers(tp2)))  #103 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(maybeCons2)  #95 (line in Coconut source)


_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #106 (line in Coconut source)
_coconut_typevar_B_0 = _coconut.typing.TypeVar("_coconut_typevar_B_0", infer_variance=True)  #106 (line in Coconut source)
_coconut_typevar_C_0 = _coconut.typing.TypeVar("_coconut_typevar_C_0", infer_variance=True)  #106 (line in Coconut source)

@_coconut_tco  #109 (line in Coconut source)
def product3(xss: _coconut.typing.Iterable[_coconut.typing.Iterable[_coconut_typevar_A_1]], yss: _coconut.typing.Iterable[_coconut.typing.Iterable[_coconut_typevar_B_0]], zss: _coconut.typing.Iterable[_coconut.typing.Iterable[_coconut_typevar_C_0]]) -> Tiered[(_coconut.typing.Tuple[_coconut_typevar_A_1, _coconut_typevar_B_0, _coconut_typevar_C_0])]:  #106 (line in Coconut source)
    """
    product3 :: [[a]] -> [[b]]-> [[c]] -> [[(a,b,c)]]
    """  #109 (line in Coconut source)
    return _coconut_tail_call_of(product3With)((lambda x, y, z: (x, y, z)), xss, yss, zss)  #110 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(product3)  #106 (line in Coconut source)


_coconut_typevar_A_2 = _coconut.typing.TypeVar("_coconut_typevar_A_2", infer_variance=True)  #113 (line in Coconut source)
_coconut_typevar_B_1 = _coconut.typing.TypeVar("_coconut_typevar_B_1", infer_variance=True)  #113 (line in Coconut source)
_coconut_typevar_C_1 = _coconut.typing.TypeVar("_coconut_typevar_C_1", infer_variance=True)  #113 (line in Coconut source)
_coconut_typevar_D_0 = _coconut.typing.TypeVar("_coconut_typevar_D_0", infer_variance=True)  #113 (line in Coconut source)

@_coconut_tco  #121 (line in Coconut source)
def product3With(  #113 (line in Coconut source)
    func: _coconut.typing.Callable[[_coconut_typevar_A_2, _coconut_typevar_B_1, _coconut_typevar_C_1], _coconut_typevar_D_0],  #114 (line in Coconut source)
    xss: _coconut.typing.Iterable[_coconut.typing.Iterable[_coconut_typevar_A_2]],  #115 (line in Coconut source)
    yss: _coconut.typing.Iterable[_coconut.typing.Iterable[_coconut_typevar_B_1]],  #116 (line in Coconut source)
    zss: _coconut.typing.Iterable[_coconut.typing.Iterable[_coconut_typevar_C_1]]  #117 (line in Coconut source)
    ) -> Tiered[_coconut_typevar_D_0]:  #118 (line in Coconut source)
    """
    product3With :: (a->b->c->d) -> [[a]] -> [[b]] -> [[c]] -> [[d]]
    """  #121 (line in Coconut source)
    if TYPE_CHECKING:  #122 (line in Coconut source)
        _coconut_lambda_0 = (lambda _coconut_lambda_arg_0, z: ([(func(x, y, z)) for [x, y] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #122 (line in Coconut source)
    else:  #122 (line in Coconut source)
        @_coconut_tco  #122 (line in Coconut source)
        @_coconut_match_params('1 _coconut_match_arg_0, z')  #122 (line in Coconut source)
        def _coconut_lambda_0(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #122 (line in Coconut source)
            if TYPE_CHECKING:  #122 (line in Coconut source)
                _coconut_match_set_name_x = _coconut.unmatched  #122 (line in Coconut source)
                _coconut_match_set_name_y = _coconut.unmatched  #122 (line in Coconut source)
                _coconut_match_set_name_z = _coconut.unmatched  #122 (line in Coconut source)
                x = _coconut.unmatched  #122 (line in Coconut source)
                y = _coconut.unmatched  #122 (line in Coconut source)
                z = _coconut.unmatched  #122 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #122 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #122 (line in Coconut source)
            if not (_coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("z" in _coconut_match_kwargs))):  #122 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((x, y), z)', _coconut_match_args, _coconut_match_kwargs)  #122 (line in Coconut source)
            _coconut_match_temp_2 = _coconut_match_args[0]  #122 (line in Coconut source)
            _coconut_match_temp_3 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("z")  #122 (line in Coconut source)
            if not (((_coconut.isinstance(_coconut_match_temp_2, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_2, _coconut.list) or _coconut.isinstance(_coconut_match_temp_2, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_2, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_2) == 2)):  #122 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((x, y), z)', _coconut_match_args, _coconut_match_kwargs)  #122 (line in Coconut source)
            _coconut_match_set_name_x = _coconut_match_temp_2[0]  #122 (line in Coconut source)
            _coconut_match_set_name_y = _coconut_match_temp_2[1]  #122 (line in Coconut source)
            _coconut_match_set_name_z = _coconut_match_temp_3  #122 (line in Coconut source)
            if _coconut_match_kwargs:  #122 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((x, y), z)', _coconut_match_args, _coconut_match_kwargs)  #122 (line in Coconut source)
            x = _coconut_match_set_name_x  #122 (line in Coconut source)
            y = _coconut_match_set_name_y  #122 (line in Coconut source)
            z = _coconut_match_set_name_z  #122 (line in Coconut source)
            if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_2, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_2, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_2, _coconut.str_like_types)):  #122 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def ((x, y), z)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #122 (line in Coconut source)
            return _coconut_tail_call_of(func)(x, y, z)  #122 (line in Coconut source)

    return _coconut_tail_call_of(productWith)((((lambda _coconut_lambda_arg_0, z: ([(func(x, y, z)) for [x, y] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_0)), productWith((_coconut_comma_op), xss, yss), zss)  #122 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(product3With)  #113 (line in Coconut source)


_coconut_typevar_A_3 = _coconut.typing.TypeVar("_coconut_typevar_A_3", infer_variance=True)  #125 (line in Coconut source)
_coconut_typevar_B_2 = _coconut.typing.TypeVar("_coconut_typevar_B_2", infer_variance=True)  #125 (line in Coconut source)
_coconut_typevar_C_2 = _coconut.typing.TypeVar("_coconut_typevar_C_2", infer_variance=True)  #125 (line in Coconut source)

@_coconut_tco  #132 (line in Coconut source)
def productMaybeWith(  #125 (line in Coconut source)
    func: _coconut.typing.Callable[[_coconut_typevar_A_3, _coconut_typevar_B_2], Maybe[_coconut_typevar_C_2]],  #126 (line in Coconut source)
    xss: _coconut.typing.Iterable[_coconut.typing.Iterable[_coconut_typevar_A_3]],  #127 (line in Coconut source)
    yss: _coconut.typing.Iterable[_coconut.typing.Iterable[_coconut_typevar_B_2]]  #128 (line in Coconut source)
    ) -> Tiered[_coconut_typevar_C_2]:  #129 (line in Coconut source)
    """
    productMaybeWith :: (a->b->Maybe c) -> [[a]] -> [[b]] -> [[c]]
    """  #132 (line in Coconut source)
    return _coconut_tail_call_of(catMaybesT)(productWith(func, xss, yss))  #133 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(productMaybeWith)  #125 (line in Coconut source)


_coconut_typevar_A_4 = _coconut.typing.TypeVar("_coconut_typevar_A_4", infer_variance=True)  #136 (line in Coconut source)
_coconut_typevar_B_3 = _coconut.typing.TypeVar("_coconut_typevar_B_3", infer_variance=True)  #136 (line in Coconut source)

@_coconut_tco  #139 (line in Coconut source)
def distinctPairsWith(func: _coconut.typing.Callable[[_coconut_typevar_A_4, _coconut_typevar_A_4], _coconut_typevar_B_3], xss: _coconut.typing.Iterable[_coconut.typing.Iterable[_coconut_typevar_A_4]]) -> Tiered[_coconut_typevar_B_3]:  #136 (line in Coconut source)
    """
    distinctPairsWith :: (a -> a -> b) -> [[a]] -> [[b]]
    """  #139 (line in Coconut source)
    return _coconut_tail_call_of(concatT)(choicesWith(lambda x, rest: mapT((lambda y: func(x, y)), rest), xss))  #140 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(distinctPairsWith)  #136 (line in Coconut source)


_coconut_typevar_A_5 = _coconut.typing.TypeVar("_coconut_typevar_A_5", infer_variance=True)  #143 (line in Coconut source)

@_coconut_tco  #147 (line in Coconut source)
def distinctPairs(xss: _coconut.typing.Iterable[_coconut.typing.Iterable[_coconut_typevar_A_5]]) -> Tiered[(_coconut.typing.Tuple[_coconut_typevar_A_5, _coconut_typevar_A_5])]:  #143 (line in Coconut source)
    """
    distinctPairs :: [[a]] -> [[(a,a)]]
    -- pairs of two different values
    """  #147 (line in Coconut source)
    return _coconut_tail_call_of(distinctPairsWith)((_coconut_comma_op), xss)  #148 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(distinctPairs)  #143 (line in Coconut source)


_coconut_typevar_A_6 = _coconut.typing.TypeVar("_coconut_typevar_A_6", infer_variance=True)  #151 (line in Coconut source)
_coconut_typevar_B_4 = _coconut.typing.TypeVar("_coconut_typevar_B_4", infer_variance=True)  #151 (line in Coconut source)

@_coconut_tco  #154 (line in Coconut source)
def unorderedPairsWith(func: _coconut.typing.Callable[[_coconut_typevar_A_6, _coconut_typevar_A_6], _coconut_typevar_B_4], xss: _coconut.typing.Iterable[_coconut.typing.Iterable[_coconut_typevar_A_6]]) -> Tiered[_coconut_typevar_B_4]:  #151 (line in Coconut source)
    """
    unorderedPairsWith :: (a -> a -> b) -> [[a]] -> [[b]]
    """  #154 (line in Coconut source)
    return _coconut_tail_call_of(concatT)(bagChoicesWith(lambda x, rest: mapT((lambda y: func(x, y)), rest), xss))  #155 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(unorderedPairsWith)  #151 (line in Coconut source)


_coconut_typevar_A_7 = _coconut.typing.TypeVar("_coconut_typevar_A_7", infer_variance=True)  #158 (line in Coconut source)

@_coconut_tco  #162 (line in Coconut source)
def unorderedPairs(xss: _coconut.typing.Iterable[_coconut.typing.Iterable[_coconut_typevar_A_7]]) -> Tiered[(_coconut.typing.Tuple[_coconut_typevar_A_7, _coconut_typevar_A_7])]:  #158 (line in Coconut source)
    """
    unorderedPairs :: [[a]] -> [[(a,a)]]
    -- each pair in only one order
    """  #162 (line in Coconut source)
    return _coconut_tail_call_of(unorderedPairsWith)((_coconut_comma_op), xss)  #163 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(unorderedPairs)  #158 (line in Coconut source)


_coconut_typevar_A_8 = _coconut.typing.TypeVar("_coconut_typevar_A_8", infer_variance=True)  #166 (line in Coconut source)
_coconut_typevar_B_5 = _coconut.typing.TypeVar("_coconut_typevar_B_5", infer_variance=True)  #166 (line in Coconut source)

@_coconut_tco  #169 (line in Coconut source)
def unorderedDistinctPairsWith(func: _coconut.typing.Callable[[_coconut_typevar_A_8, _coconut_typevar_A_8], _coconut_typevar_B_5], xss: _coconut.typing.Iterable[_coconut.typing.Iterable[_coconut_typevar_A_8]]) -> Tiered[_coconut_typevar_B_5]:  #166 (line in Coconut source)
    """
    unorderedDistinctPairsWith :: (a -> a -> b) -> [[a]] -> [[b]]
    """  #169 (line in Coconut source)
    return _coconut_tail_call_of(concatT)(setChoicesWith(lambda x, rest: mapT((lambda y: func(x, y)), rest), xss))  #170 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(unorderedDistinctPairsWith)  #166 (line in Coconut source)


_coconut_typevar_A_9 = _coconut.typing.TypeVar("_coconut_typevar_A_9", infer_variance=True)  #173 (line in Coconut source)

@_coconut_tco  #177 (line in Coconut source)
def unorderedDistinctPairs(xss: _coconut.typing.Iterable[_coconut.typing.Iterable[_coconut_typevar_A_9]]) -> Tiered[(_coconut.typing.Tuple[_coconut_typevar_A_9, _coconut_typevar_A_9])]:  #173 (line in Coconut source)
    """
    unorderedDistinctPairs :: [[a]] -> [[(a,a)]]
    -- pairs of two different values, each in only one order
    """  #177 (line in Coconut source)
    return _coconut_tail_call_of(unorderedDistinctPairsWith)((_coconut_comma_op), xss)  #178 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(unorderedDistinctPairs)  #173 (line in Coconut source)


_coconut_typevar_A_10 = _coconut.typing.TypeVar("_coconut_typevar_A_10", infer_variance=True)  #181 (line in Coconut source)

@_coconut_tco  #184 (line in Coconut source)
def listsOfLength(n: int, xss: _coconut.typing.Iterable[_coconut.typing.Iterable[_coconut_typevar_A_10]]) -> Tiered[_coconut.typing.Sequence[_coconut_typevar_A_10]]:  #181 (line in Coconut source)
    """
    listsOfLength :: Int -> [[a]] -> [[[a]]]
    """  #184 (line in Coconut source)
    return _coconut_tail_call_of(products)((xss for _ in range(n)))  #185 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(listsOfLength)  #181 (line in Coconut source)


_coconut_typevar_A_11 = _coconut.typing.TypeVar("_coconut_typevar_A_11", infer_variance=True)  #188 (line in Coconut source)

@_coconut_tco  #192 (line in Coconut source)
def deleteT(x: _coconut_typevar_A_11, xss: _coconut.typing.Iterable[_coconut.typing.Iterable[_coconut_typevar_A_11]]) -> Tiered[_coconut_typevar_A_11]:  #188 (line in Coconut source)
    """
    deleteT :: Eq a => a -> [[a]] -> [[a]]
    -- without the first value that's x
    """  #192 (line in Coconut source)
    _coconut_where_found_0 = asTiers(xss)  #196 (line in Coconut source)
    _coconut_where_first_0 = memoize(  #197 (line in Coconut source)
        lambda: next((  #198 (line in Coconut source)
                (n, i)  #200 (line in Coconut source)
                for n, tier in enumerate(_coconut_where_found_0)  #201 (line in Coconut source)
                for i, y in enumerate(tier)  #202 (line in Coconut source)
                if y == x),  #203 (line in Coconut source)
            (-1, -1)))  #205 (line in Coconut source)


    return _coconut_tail_call_of(normalizeT)(tiersFrom(lambda n: (((None if  #193 (line in Coconut source)
        (__coconut_none_coalesce_0__ := _coconut_where_found_0.at(n)) is None else (_without)(x, _coconut_where_first_0()[1], __coconut_none_coalesce_0__)) if TYPE_CHECKING else None if (__coconut_none_coalesce_0__ := _coconut_where_found_0.at(n)) is None else (_without)(x, _coconut_where_first_0()[1], __coconut_none_coalesce_0__)) if n == _coconut_where_first_0()[0] else _coconut_where_found_0.at(n))))  #194 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(deleteT)  #188 (line in Coconut source)


def _without(x: T.Any, i: int, tier: _coconut.typing.Sequence[T.Any]) -> _coconut.typing.Sequence[T.Any]:  #210 (line in Coconut source)
    return [*tier[:i], *tier[i + 1:]]  #210 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_without)  #210 (line in Coconut source)


_coconut_typevar_A_12 = _coconut.typing.TypeVar("_coconut_typevar_A_12", infer_variance=True)  #213 (line in Coconut source)

@_coconut_tco  #216 (line in Coconut source)
def discardT(pred: _coconut.typing.Callable[[_coconut_typevar_A_12], bool], xss: _coconut.typing.Iterable[_coconut.typing.Iterable[_coconut_typevar_A_12]]) -> Tiered[_coconut_typevar_A_12]:  #213 (line in Coconut source)
    """
    discardT :: (a -> Bool) -> [[a]] -> [[a]]
    """  #216 (line in Coconut source)
    return _coconut_tail_call_of(filterT)((lambda x: not pred(x)), xss)  #217 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(discardT)  #213 (line in Coconut source)


_coconut_typevar_A_13 = _coconut.typing.TypeVar("_coconut_typevar_A_13", infer_variance=True)  #220 (line in Coconut source)

@_coconut_tco  #225 (line in Coconut source)
def discardLaterT(pred: _coconut.typing.Callable[[_coconut_typevar_A_13, _coconut_typevar_A_13], bool], xss: _coconut.typing.Iterable[_coconut.typing.Iterable[_coconut_typevar_A_13]]) -> Tiered[_coconut_typevar_A_13]:  #220 (line in Coconut source)
    """
    discardLaterT :: (a -> a -> Bool) -> [[a]] -> [[a]]
    -- without any value y for which pred(y, x) is True for a value x that's
    --  kept before it
    """  #225 (line in Coconut source)
    _coconut_where_found_1 = asTiers(xss)  #227 (line in Coconut source)
    _coconut_where_kept_0: _coconut.typing.Callable[[int], T.Any] = memoize(lambda n: (None if (__coconut_none_coalesce_1__ := _coconut_where_found_1.at(n)) is None else (_keeping)(  #228 (line in Coconut source)
        pred, () if n == 0 else ((lambda earlier: earlier[0] + earlier[1]))(_coconut_where_kept_0(n - 1)), __coconut_none_coalesce_1__)))  #229 (line in Coconut source)


    return _coconut_tail_call_of(tiersFrom)(lambda n: (None if (__coconut_none_coalesce_2__ := (None if (__coconut_none_coalesce_3__ := _coconut_where_kept_0(n)) is None else (__coconut_none_coalesce_3__)[1])) is None else (list)(__coconut_none_coalesce_2__)))  #226 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(discardLaterT)  #220 (line in Coconut source)


def _keeping(pred: T.Any, before: T.Tuple[T.Any, ...], tier: _coconut.typing.Sequence[T.Any]) -> T.Any:  #233 (line in Coconut source)
    """What was kept before a tier, and what's kept of it."""  #234 (line in Coconut source)
    return (before, reduce(  #235 (line in Coconut source)
        lambda kept, y: kept if any((pred(y, x) for x in (*before, *kept))) else (*kept, y),  #236 (line in Coconut source)
        tier, ()))  #237 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_keeping)  #233 (line in Coconut source)


_coconut_typevar_A_14 = _coconut.typing.TypeVar("_coconut_typevar_A_14", infer_variance=True)  #242 (line in Coconut source)

@_coconut_tco  #246 (line in Coconut source)
def nubT(xss: _coconut.typing.Iterable[_coconut.typing.Iterable[_coconut_typevar_A_14]]) -> Tiered[_coconut_typevar_A_14]:  #242 (line in Coconut source)
    """
    nubT :: Ord a => [[a]] -> [[a]]
    -- without repetitions
    """  #246 (line in Coconut source)
    return _coconut_tail_call_of(discardLaterT)((_coconut.operator.eq), xss)  #247 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(nubT)  #242 (line in Coconut source)


_coconut_typevar_A_15 = _coconut.typing.TypeVar("_coconut_typevar_A_15", infer_variance=True)  #250 (line in Coconut source)

@_coconut_tco  #253 (line in Coconut source)
def catMaybesT(xss: Tiered[Maybe[_coconut_typevar_A_15]]) -> Tiered[_coconut_typevar_A_15]:  #250 (line in Coconut source)
    """
    catMaybesT :: [[Maybe a]] -> [[a]]
    """  #253 (line in Coconut source)
    return _coconut_tail_call_of(mapT)(((lambda _coconut_obj: _coconut_obj.x) if TYPE_CHECKING else _coconut.operator.attrgetter("x")), filterT((lambda mx: (isinstance)(mx, Just)), T.cast(T.Any, xss)))  #254 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(catMaybesT)  #250 (line in Coconut source)


_coconut_typevar_A_16 = _coconut.typing.TypeVar("_coconut_typevar_A_16", infer_variance=True)  #257 (line in Coconut source)
_coconut_typevar_B_6 = _coconut.typing.TypeVar("_coconut_typevar_B_6", infer_variance=True)  #257 (line in Coconut source)

@_coconut_tco  #260 (line in Coconut source)
def mapMaybeT(func: _coconut.typing.Callable[[_coconut_typevar_A_16], Maybe[_coconut_typevar_B_6]], xss: _coconut.typing.Iterable[_coconut.typing.Iterable[_coconut_typevar_A_16]]) -> Tiered[_coconut_typevar_B_6]:  #257 (line in Coconut source)
    """
    mapMaybeT :: (a -> Maybe b) -> [[a]] -> [[b]]
    """  #260 (line in Coconut source)
    return _coconut_tail_call_of(catMaybesT)(mapT(func, xss))  #261 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(mapMaybeT)  #257 (line in Coconut source)


_coconut_typevar_A_17 = _coconut.typing.TypeVar("_coconut_typevar_A_17", infer_variance=True)  #264 (line in Coconut source)

@_coconut_tco  #268 (line in Coconut source)
def choices(xss: _coconut.typing.Iterable[_coconut.typing.Iterable[_coconut_typevar_A_17]]) -> Tiered[(_coconut.typing.Tuple[_coconut_typevar_A_17, Tiered[_coconut_typevar_A_17]])]:  #264 (line in Coconut source)
    """
    choices :: [[a]] -> [[(a,[[a]])]]
    -- each value, with the tiers without it
    """  #268 (line in Coconut source)
    return _coconut_tail_call_of(choicesWith)((_coconut_comma_op), xss)  #269 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(choices)  #264 (line in Coconut source)


_coconut_typevar_A_18 = _coconut.typing.TypeVar("_coconut_typevar_A_18", infer_variance=True)  #272 (line in Coconut source)

@_coconut_tco  #276 (line in Coconut source)
def bagChoices(xss: _coconut.typing.Iterable[_coconut.typing.Iterable[_coconut_typevar_A_18]]) -> Tiered[(_coconut.typing.Tuple[_coconut_typevar_A_18, Tiered[_coconut_typevar_A_18]])]:  #272 (line in Coconut source)
    """
    bagChoices :: [[a]] -> [[(a,[[a]])]]
    -- each value, with the tiers from it on
    """  #276 (line in Coconut source)
    return _coconut_tail_call_of(bagChoicesWith)((_coconut_comma_op), xss)  #277 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(bagChoices)  #272 (line in Coconut source)


_coconut_typevar_A_19 = _coconut.typing.TypeVar("_coconut_typevar_A_19", infer_variance=True)  #280 (line in Coconut source)

@_coconut_tco  #284 (line in Coconut source)
def setChoices(xss: _coconut.typing.Iterable[_coconut.typing.Iterable[_coconut_typevar_A_19]]) -> Tiered[(_coconut.typing.Tuple[_coconut_typevar_A_19, Tiered[_coconut_typevar_A_19]])]:  #280 (line in Coconut source)
    """
    setChoices :: [[a]] -> [[(a,[[a]])]]
    -- each value, with the tiers after it
    """  #284 (line in Coconut source)
    return _coconut_tail_call_of(setChoicesWith)((_coconut_comma_op), xss)  #285 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(setChoices)  #280 (line in Coconut source)


@_coconut_tco  #288 (line in Coconut source)
def showTiers(n: int, xss: _coconut.typing.Iterable[_coconut.typing.Iterable[T.Any]]) -> str:  #288 (line in Coconut source)
    """
    showTiers :: Show a => Int -> [[a]] -> String
    -- the first n tiers, each on a line, or on one for each value if any of
    --  those is longer than a line
    """  #293 (line in Coconut source)
    _coconut_where_shown_0 = [  #295 (line in Coconut source)
        _lines([show(x) for x in tier]) for tier in _coconut_iter_getitem(iter(asTiers(xss)), _coconut.slice(None, n + 1))]  #296 (line in Coconut source)


    return _coconut_tail_call_of(_lines)(_coconut_where_shown_0[:n] + (["...",] if len(_coconut_where_shown_0) > n else []))  #294 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(showTiers)  #288 (line in Coconut source)


if TYPE_CHECKING:  #300 (line in Coconut source)
    def _lines(shown: T.List[str]) -> str:  #300 (line in Coconut source)

        _coconut.must_not_be_text(_coconut.matched_text((shown,)))  #302 (line in Coconut source)
        if _coconut.isinstance(shown, _coconut.abc.Sequence) and _coconut.len(shown) == 0:  #302 (line in Coconut source)
            return "[]"  #302 (line in Coconut source)
        _coconut.must_not_be_text(_coconut.matched_text((shown,)))  #303 (line in Coconut source)
        _coconut_case_item_0 = shown  #303 (line in Coconut source)
        if _coconut.bool():  #303 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_0, _coconut.abc.Sequence)  #303 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_0) == 1  #303 (line in Coconut source)
            one = _coconut_case_item_0[0]  # pyright: ignore[reportGeneralTypeIssues]  #303 (line in Coconut source)
            if "\n" not in one:  #303 (line in Coconut source)
                return f"[{one}]"  #303 (line in Coconut source)
        return "".join(  #304 (line in Coconut source)
            [start + text.replace("\n", "\n  ") + "\n"  #305 (line in Coconut source)
            for start, text in zip(_coconut_chain(_coconut_lazy_list(_coconut_func() for _coconut_func in (lambda: ["[ ",], lambda: cycle([", ",])))), shown)]  #306 (line in Coconut source)
            ) + "]"  #307 (line in Coconut source)


else:  #300 (line in Coconut source)
    @_coconut_match_params('0 shown', {"shown": 'T.List[str]', "return": 'str'})  #300 (line in Coconut source)
    def _lines(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #300 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #300 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #300 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #300 (line in Coconut source)
        if not _coconut_match_check_1:  #302 (line in Coconut source)
            if not TYPE_CHECKING:  #302 (line in Coconut source)
                _coconut_case_fact_0 = (_coconut.len(_coconut_match_args[0]) if (_coconut.isinstance(_coconut_match_args[0], _coconut.tuple) or _coconut.isinstance(_coconut_match_args[0], _coconut.list) or _coconut.isinstance(_coconut_match_args[0], _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_args[0], "ndim", 1) != 0)) else -1) if _coconut_match_args_len == 1 else -1  #302 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_0 == 0:  #302 (line in Coconut source)
                if _coconut_match_args_len == 1:  #302 (line in Coconut source)
                    _coconut_match_temp_4 = _coconut_match_args[0]  #302 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_4, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_4, _coconut.list) or _coconut.isinstance(_coconut_match_temp_4, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_4, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_4) == 0):  #302 (line in Coconut source)
                        if not _coconut_match_kwargs:  #302 (line in Coconut source)
                            _coconut_match_check_1 = True  #302 (line in Coconut source)
                if _coconut_match_check_1:  #302 (line in Coconut source)
                    if _coconut_match_check_1 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_4, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_4, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_4, _coconut.str_like_types)):  #302 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case([])\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #302 (line in Coconut source)

                    return "[]"  #302 (line in Coconut source)

        if not _coconut_match_check_1:  #303 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_0 == 1:  #303 (line in Coconut source)
                if _coconut_match_args_len == 1:  #303 (line in Coconut source)
                    _coconut_match_temp_5 = _coconut_match_args[0]  #303 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_5, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_5, _coconut.list) or _coconut.isinstance(_coconut_match_temp_5, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_5, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_5) == 1):  #303 (line in Coconut source)
                        _coconut_match_set_name_one = _coconut_match_temp_5[0]  #303 (line in Coconut source)
                        if not _coconut_match_kwargs:  #303 (line in Coconut source)
                            _coconut_match_check_1 = True  #303 (line in Coconut source)
                if _coconut_match_check_1:  #303 (line in Coconut source)
                    one = _coconut_match_set_name_one  #303 (line in Coconut source)
                    if "\n" not in one:  #303 (line in Coconut source)
                        if _coconut_match_check_1 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_5, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_5, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_5, _coconut.str_like_types)):  #303 (line in Coconut source)
                            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case([one] if "\\n" not in one)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #303 (line in Coconut source)

                        return f"[{one}]"  #303 (line in Coconut source)
                    else:  #303 (line in Coconut source)
                        _coconut_match_check_1 = False  #303 (line in Coconut source)

        if not _coconut_match_check_1:  #304 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("shown" in _coconut_match_kwargs)):  #304 (line in Coconut source)
                _coconut_match_temp_6 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("shown")  #304 (line in Coconut source)
                _coconut_match_set_name_shown = _coconut_match_temp_6  #304 (line in Coconut source)
                if not _coconut_match_kwargs:  #304 (line in Coconut source)
                    _coconut_match_check_1 = True  #304 (line in Coconut source)
            if _coconut_match_check_1:  #304 (line in Coconut source)
                shown = _coconut_match_set_name_shown  #304 (line in Coconut source)

                return "".join(  #304 (line in Coconut source)
                    [start + text.replace("\n", "\n  ") + "\n"  #305 (line in Coconut source)
                    for start, text in zip(_coconut_chain(_coconut_lazy_list(_coconut_func() for _coconut_func in (lambda: ["[ ",], lambda: cycle([", ",])))), shown)]  #306 (line in Coconut source)
                    ) + "]"  #307 (line in Coconut source)



        if _coconut_match_check_1 is False:  #300 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _lines', _coconut_match_args, _coconut_match_kwargs)  #300 (line in Coconut source)




@_coconut_tco  #310 (line in Coconut source)
def printTiers(n: int, xss: _coconut.typing.Iterable[_coconut.typing.Iterable[T.Any]]) -> IO[Unit]:  #310 (line in Coconut source)
    """
    printTiers :: Show a => Int -> [[a]] -> IO ()
    """  #313 (line in Coconut source)
    return _coconut_tail_call_of(putStrLn)(showTiers(n, xss))  #314 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(printTiers)  #310 (line in Coconut source)


__all__ = [  #317 (line in Coconut source)
    "bagChoices",  #318 (line in Coconut source)
    "bagCons",  #319 (line in Coconut source)
    "catMaybesT",  #320 (line in Coconut source)
    "choices",  #321 (line in Coconut source)
    "deleteT",  #322 (line in Coconut source)
    "discardLaterT",  #323 (line in Coconut source)
    "discardT",  #324 (line in Coconut source)
    "distinctPairs",  #325 (line in Coconut source)
    "distinctPairsWith",  #326 (line in Coconut source)
    "finite",  #327 (line in Coconut source)
    "listCons",  #328 (line in Coconut source)
    "listsOfLength",  #329 (line in Coconut source)
    "mapCons",  #330 (line in Coconut source)
    "mapMaybeT",  #331 (line in Coconut source)
    "maybeCons0",  #332 (line in Coconut source)
    "maybeCons1",  #333 (line in Coconut source)
    "maybeCons2",  #334 (line in Coconut source)
    "noDupListCons",  #335 (line in Coconut source)
    "nubT",  #336 (line in Coconut source)
    "printTiers",  #337 (line in Coconut source)
    "product3",  #338 (line in Coconut source)
    "product3With",  #339 (line in Coconut source)
    "productMaybeWith",  #340 (line in Coconut source)
    "setChoices",  #341 (line in Coconut source)
    "setCons",  #342 (line in Coconut source)
    "showTiers",  #343 (line in Coconut source)
    "unorderedDistinctPairs",  #344 (line in Coconut source)
    "unorderedDistinctPairsWith",  #345 (line in Coconut source)
    "unorderedPairs",  #346 (line in Coconut source)
    "unorderedPairsWith"]  #347 (line in Coconut source)
