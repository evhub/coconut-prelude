#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x806bec6c

# Compiled with Coconut version 3.4.0-post_dev142
# This file was compiled from ../../../prelude-source/Data/Discrimination/Class.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Data.Discrimination.Class: joining two tables on what their rows have in common,
with either kind of discriminator.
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



if TYPE_CHECKING:  #6 (line in Coconut source)
    import typing as T  #6 (line in Coconut source)
else:  #6 (line in Coconut source)
    try:  #6 (line in Coconut source)
        T = _coconut.typing  #6 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #6 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #6 (line in Coconut source)

from prelude.Data.Discrimination.Grouping import Group  #8 (line in Coconut source)
from prelude.Data.Discrimination.Grouping import runGroup  #8 (line in Coconut source)
from prelude.Data.Discrimination.Sorting import Sort  #9 (line in Coconut source)


if TYPE_CHECKING:  #12 (line in Coconut source)
    @_coconut_tco  #12 (line in Coconut source)
    def disc(by: _coconut.typing.Union[Sort[T.Any], Group[T.Any]], xs: _coconut.typing.Iterable[(_coconut.typing.Tuple[T.Any, T.Any])]) -> T.List[T.List[T.Any]]:  #12 (line in Coconut source)
        """
    class Decidable f => Discriminating f where
        disc :: f a -> [(a, b)] -> [[b]]
    -- the second elements for each different first one: sorted, for a Sort,
    --  and in the order that they're found in, for a Group
    """  #12 (line in Coconut source)

        _coconut_case_fields_0 = _coconut_match_fields(None, Sort, 'Sort', 1)  # type: _coconut_matched_fields  #20 (line in Coconut source)
        if _coconut.isinstance(by, Sort):  #20 (line in Coconut source)
            run = _coconut.data_fields_tuple(_coconut.fields_of(Sort)(by))[0]  #20 (line in Coconut source)
            return run(xs)  #20 (line in Coconut source)
        _coconut_case_instance_0 = _coconut.instance_of(Group, _coconut.typing.cast(Group, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #21 (line in Coconut source)
        if _coconut.is_instance(by, _coconut_case_instance_0):  #21 (line in Coconut source)
            _coconut_case_by_0 = by  #21 (line in Coconut source)
            return runGroup(_coconut_case_by_0, xs)  #21 (line in Coconut source)


        raise _coconut.NotImplementedError  #12 (line in Coconut source)
else:  #12 (line in Coconut source)
    @_coconut_tco  #12 (line in Coconut source)
    @_coconut_match_params('0 by, xs', {"by": '_coconut.typing.Union[Sort[T.Any], Group[T.Any]]', "xs": '_coconut.typing.Iterable[(_coconut.typing.Tuple[T.Any, T.Any])]', "return": 'T.List[T.List[T.Any]]'})  #12 (line in Coconut source)
    def disc(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #12 (line in Coconut source)
        """
    class Decidable f => Discriminating f where
        disc :: f a -> [(a, b)] -> [[b]]
    -- the second elements for each different first one: sorted, for a Sort,
    --  and in the order that they're found in, for a Group
    """  #12 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #12 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #12 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #12 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #12 (line in Coconut source)
        if not _coconut_match_check_0:  #20 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #20 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("xs" in _coconut_match_kwargs)):  #20 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[0]  #20 (line in Coconut source)
                _coconut_match_temp_1 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("xs")  #20 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_0, Sort if TYPE_CHECKING or _coconut_type(Sort) is _coconut_type else _coconut_checkable(Sort)):  #20 (line in Coconut source)
                    _coconut_match_temp_2 = _coconut_match_fields(_coconut_match_temp_0, Sort, 'Sort', 1)  # type: _coconut_matched_fields  #20 (line in Coconut source)
                    _coconut_match_set_name_xs = _coconut_match_temp_1  #20 (line in Coconut source)
                    if _coconut_match_temp_2 is not None:  #20 (line in Coconut source)
                        _coconut_match_set_name_run = _coconut_match_temp_2[0]  #20 (line in Coconut source)
                        if not _coconut_match_kwargs:  #20 (line in Coconut source)
                            _coconut_match_check_0 = True  #20 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_2 is None:  #20 (line in Coconut source)
                        _coconut_match_check_0 = None  #20 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_0, Sort, 'Sort', 1, ())  #20 (line in Coconut source)
            if _coconut_match_check_0:  #20 (line in Coconut source)
                run = _coconut_match_set_name_run  #20 (line in Coconut source)
                xs = _coconut_match_set_name_xs  #20 (line in Coconut source)

                return _coconut_tail_call_of(run)(xs)  #20 (line in Coconut source)

        if not _coconut_match_check_0:  #21 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #21 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("by" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("xs" in _coconut_match_kwargs)):  #21 (line in Coconut source)
                _coconut_match_temp_3 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("by")  #21 (line in Coconut source)
                _coconut_match_temp_4 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("xs")  #21 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_3, Group):  #21 (line in Coconut source)
                    _coconut_match_set_name_by = _coconut_match_temp_3  #21 (line in Coconut source)
                    _coconut_match_set_name_xs = _coconut_match_temp_4  #21 (line in Coconut source)
                    if not _coconut_match_kwargs:  #21 (line in Coconut source)
                        _coconut_match_check_0 = True  #21 (line in Coconut source)
            if _coconut_match_check_0:  #21 (line in Coconut source)
                by = _coconut_match_set_name_by  #21 (line in Coconut source)
                xs = _coconut_match_set_name_xs  #21 (line in Coconut source)

                return _coconut_tail_call_of(runGroup)(by, xs)  #21 (line in Coconut source)



        if not _coconut_match_check_0:  #12 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def disc', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_0 is None and _coconut_match_left_out_0)  #12 (line in Coconut source)




if TYPE_CHECKING:  #24 (line in Coconut source)
    _By = _coconut.TypeAliasType("_By", '_coconut.typing.Union[Sort[T.Any], Group[T.Any]]')  # type: _coconut.typing.TypeAlias  #24 (line in Coconut source)
else:  #24 (line in Coconut source)
    _By = _coconut_type_alias('_By', '_coconut.typing.Union[Sort[T.Any], Group[T.Any]]', _coconut.globals())  #24 (line in Coconut source)



_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #27 (line in Coconut source)
_coconut_typevar_B_0 = _coconut.typing.TypeVar("_coconut_typevar_B_0", infer_variance=True)  #27 (line in Coconut source)
_coconut_typevar_C_0 = _coconut.typing.TypeVar("_coconut_typevar_C_0", infer_variance=True)  #27 (line in Coconut source)

def joining(  #27 (line in Coconut source)
    by: _By,  #28 (line in Coconut source)
    func: _coconut.typing.Callable[[T.List[_coconut_typevar_A_0], T.List[_coconut_typevar_B_0]], _coconut_typevar_C_0],  #29 (line in Coconut source)
    left: _coconut.typing.Callable[[_coconut_typevar_A_0], T.Any],  #30 (line in Coconut source)
    right: _coconut.typing.Callable[[_coconut_typevar_B_0], T.Any],  #31 (line in Coconut source)
    xs: _coconut.typing.Iterable[_coconut_typevar_A_0],  #32 (line in Coconut source)
    ys: _coconut.typing.Iterable[_coconut_typevar_B_0]  #33 (line in Coconut source)
    ) -> T.List[_coconut_typevar_C_0]:  #34 (line in Coconut source)
    """
    joining :: Discriminating f => f d -> ([a] -> [b] -> c) -> (a -> d) -> (b -> d) -> [a] -> [b] -> [c]
    -- func(the left table's rows, the right one's) for each different key
    """  #38 (line in Coconut source)
    return [  #39 (line in Coconut source)
        func(  #40 (line in Coconut source)
            [x for is_left, x in rows if is_left],  #41 (line in Coconut source)
            [y for is_left, y in rows if not is_left])  #42 (line in Coconut source)
        for rows in disc(  #44 (line in Coconut source)
            by, [(left(x), (True, x)) for x in xs] + [(right(y), (False, y)) for y in ys])]  #45 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(joining)  #27 (line in Coconut source)


_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #50 (line in Coconut source)
_coconut_typevar_B_1 = _coconut.typing.TypeVar("_coconut_typevar_B_1", infer_variance=True)  #50 (line in Coconut source)
_coconut_typevar_C_1 = _coconut.typing.TypeVar("_coconut_typevar_C_1", infer_variance=True)  #50 (line in Coconut source)

@_coconut_tco  #61 (line in Coconut source)
def inner(  #50 (line in Coconut source)
    by: _By,  #51 (line in Coconut source)
    func: _coconut.typing.Callable[[_coconut_typevar_A_1, _coconut_typevar_B_1], _coconut_typevar_C_1],  #52 (line in Coconut source)
    left: _coconut.typing.Callable[[_coconut_typevar_A_1], T.Any],  #53 (line in Coconut source)
    right: _coconut.typing.Callable[[_coconut_typevar_B_1], T.Any],  #54 (line in Coconut source)
    xs: _coconut.typing.Iterable[_coconut_typevar_A_1],  #55 (line in Coconut source)
    ys: _coconut.typing.Iterable[_coconut_typevar_B_1]  #56 (line in Coconut source)
    ) -> T.List[T.List[_coconut_typevar_C_1]]:  #57 (line in Coconut source)
    """
    inner :: Discriminating f => f d -> (a -> b -> c) -> (a -> d) -> (b -> d) -> [a] -> [b] -> [[c]]
    -- each row on the left with each one on the right that has the same key
    """  #61 (line in Coconut source)
    return _coconut_tail_call_of(_present)(joining(by, _coconut_partial(_pairs, func), left, right, xs, ys))  #62 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(inner)  #50 (line in Coconut source)


_coconut_typevar_A_2 = _coconut.typing.TypeVar("_coconut_typevar_A_2", infer_variance=True)  #65 (line in Coconut source)
_coconut_typevar_B_2 = _coconut.typing.TypeVar("_coconut_typevar_B_2", infer_variance=True)  #65 (line in Coconut source)
_coconut_typevar_C_2 = _coconut.typing.TypeVar("_coconut_typevar_C_2", infer_variance=True)  #65 (line in Coconut source)

@_coconut_tco  #78 (line in Coconut source)
def outer(  #65 (line in Coconut source)
    by: _By,  #66 (line in Coconut source)
    func: _coconut.typing.Callable[[_coconut_typevar_A_2, _coconut_typevar_B_2], _coconut_typevar_C_2],  #67 (line in Coconut source)
    only_left: _coconut.typing.Callable[[_coconut_typevar_A_2], _coconut_typevar_C_2],  #68 (line in Coconut source)
    only_right: _coconut.typing.Callable[[_coconut_typevar_B_2], _coconut_typevar_C_2],  #69 (line in Coconut source)
    left: _coconut.typing.Callable[[_coconut_typevar_A_2], T.Any],  #70 (line in Coconut source)
    right: _coconut.typing.Callable[[_coconut_typevar_B_2], T.Any],  #71 (line in Coconut source)
    xs: _coconut.typing.Iterable[_coconut_typevar_A_2],  #72 (line in Coconut source)
    ys: _coconut.typing.Iterable[_coconut_typevar_B_2]  #73 (line in Coconut source)
    ) -> T.List[T.List[_coconut_typevar_C_2]]:  #74 (line in Coconut source)
    """
    outer :: Discriminating f => f d -> (a -> b -> c) -> (a -> c) -> (b -> c) -> (a -> d) -> (b -> d) -> [a] -> [b] -> [[c]]
    -- also rows that are only on the left, or only on the right
    """  #78 (line in Coconut source)
    return _coconut_tail_call_of(_present)(joining(  #79 (line in Coconut source)
        by,  #80 (line in Coconut source)
        lambda some, others: (  #81 (line in Coconut source)
            _pairs(func, some, others)  #82 (line in Coconut source)
            or [only_left(x) for x in some] + [only_right(y) for y in others]),  #83 (line in Coconut source)
        left,  #85 (line in Coconut source)
        right,  #86 (line in Coconut source)
        xs,  #87 (line in Coconut source)
        ys))  #88 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(outer)  #65 (line in Coconut source)


_coconut_typevar_A_3 = _coconut.typing.TypeVar("_coconut_typevar_A_3", infer_variance=True)  #92 (line in Coconut source)
_coconut_typevar_B_3 = _coconut.typing.TypeVar("_coconut_typevar_B_3", infer_variance=True)  #92 (line in Coconut source)
_coconut_typevar_C_3 = _coconut.typing.TypeVar("_coconut_typevar_C_3", infer_variance=True)  #92 (line in Coconut source)

@_coconut_tco  #103 (line in Coconut source)
def leftOuter(  #92 (line in Coconut source)
    by: _By,  #93 (line in Coconut source)
    func: _coconut.typing.Callable[[_coconut_typevar_A_3, _coconut_typevar_B_3], _coconut_typevar_C_3],  #94 (line in Coconut source)
    only_left: _coconut.typing.Callable[[_coconut_typevar_A_3], _coconut_typevar_C_3],  #95 (line in Coconut source)
    left: _coconut.typing.Callable[[_coconut_typevar_A_3], T.Any],  #96 (line in Coconut source)
    right: _coconut.typing.Callable[[_coconut_typevar_B_3], T.Any],  #97 (line in Coconut source)
    xs: _coconut.typing.Iterable[_coconut_typevar_A_3],  #98 (line in Coconut source)
    ys: _coconut.typing.Iterable[_coconut_typevar_B_3]  #99 (line in Coconut source)
    ) -> T.List[T.List[_coconut_typevar_C_3]]:  #100 (line in Coconut source)
    """
    leftOuter :: Discriminating f => f d -> (a -> b -> c) -> (a -> c) -> (a -> d) -> (b -> d) -> [a] -> [b] -> [[c]]
    """  #103 (line in Coconut source)
    return _coconut_tail_call_of(_present)(joining(  #104 (line in Coconut source)
        by,  #105 (line in Coconut source)
        lambda some, others: _pairs(func, some, others) or [only_left(x) for x in some],  #106 (line in Coconut source)
        left,  #107 (line in Coconut source)
        right,  #108 (line in Coconut source)
        xs,  #109 (line in Coconut source)
        ys))  #110 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(leftOuter)  #92 (line in Coconut source)


_coconut_typevar_A_4 = _coconut.typing.TypeVar("_coconut_typevar_A_4", infer_variance=True)  #114 (line in Coconut source)
_coconut_typevar_B_4 = _coconut.typing.TypeVar("_coconut_typevar_B_4", infer_variance=True)  #114 (line in Coconut source)
_coconut_typevar_C_4 = _coconut.typing.TypeVar("_coconut_typevar_C_4", infer_variance=True)  #114 (line in Coconut source)

@_coconut_tco  #125 (line in Coconut source)
def rightOuter(  #114 (line in Coconut source)
    by: _By,  #115 (line in Coconut source)
    func: _coconut.typing.Callable[[_coconut_typevar_A_4, _coconut_typevar_B_4], _coconut_typevar_C_4],  #116 (line in Coconut source)
    only_right: _coconut.typing.Callable[[_coconut_typevar_B_4], _coconut_typevar_C_4],  #117 (line in Coconut source)
    left: _coconut.typing.Callable[[_coconut_typevar_A_4], T.Any],  #118 (line in Coconut source)
    right: _coconut.typing.Callable[[_coconut_typevar_B_4], T.Any],  #119 (line in Coconut source)
    xs: _coconut.typing.Iterable[_coconut_typevar_A_4],  #120 (line in Coconut source)
    ys: _coconut.typing.Iterable[_coconut_typevar_B_4]  #121 (line in Coconut source)
    ) -> T.List[T.List[_coconut_typevar_C_4]]:  #122 (line in Coconut source)
    """
    rightOuter :: Discriminating f => f d -> (a -> b -> c) -> (b -> c) -> (a -> d) -> (b -> d) -> [a] -> [b] -> [[c]]
    """  #125 (line in Coconut source)
    return _coconut_tail_call_of(_present)(joining(  #126 (line in Coconut source)
        by,  #127 (line in Coconut source)
        lambda some, others: _pairs(func, some, others) or [only_right(y) for y in others],  #128 (line in Coconut source)
        left,  #129 (line in Coconut source)
        right,  #130 (line in Coconut source)
        xs,  #131 (line in Coconut source)
        ys))  #132 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(rightOuter)  #114 (line in Coconut source)


_coconut_typevar_A_5 = _coconut.typing.TypeVar("_coconut_typevar_A_5", infer_variance=True)  #136 (line in Coconut source)
_coconut_typevar_B_5 = _coconut.typing.TypeVar("_coconut_typevar_B_5", infer_variance=True)  #136 (line in Coconut source)
_coconut_typevar_C_5 = _coconut.typing.TypeVar("_coconut_typevar_C_5", infer_variance=True)  #136 (line in Coconut source)

def _pairs(func: _coconut.typing.Callable[[_coconut_typevar_A_5, _coconut_typevar_B_5], _coconut_typevar_C_5], xs: _coconut.typing.Sequence[_coconut_typevar_A_5], ys: _coconut.typing.Sequence[_coconut_typevar_B_5]) -> T.List[_coconut_typevar_C_5]:  #136 (line in Coconut source)
    return [func(x, y) for x in xs for y in ys]  #137 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_pairs)  #136 (line in Coconut source)


_coconut_typevar_A_6 = _coconut.typing.TypeVar("_coconut_typevar_A_6", infer_variance=True)  #140 (line in Coconut source)

def _present(blocks: T.List[T.List[_coconut_typevar_A_6]]) -> T.List[T.List[_coconut_typevar_A_6]]:  #140 (line in Coconut source)
    return [block for block in blocks if block]  #141 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_present)  #140 (line in Coconut source)


__all__ = [  #144 (line in Coconut source)
    "disc",  #145 (line in Coconut source)
    "joining",  #146 (line in Coconut source)
    "inner",  #147 (line in Coconut source)
    "outer",  #148 (line in Coconut source)
    "leftOuter",  #149 (line in Coconut source)
    "rightOuter"]  #150 (line in Coconut source)
