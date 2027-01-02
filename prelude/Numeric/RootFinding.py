#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x294dbfd1

# Compiled with Coconut version 3.4.0-post_dev144
# This file was compiled from ../../prelude-source/Numeric/RootFinding.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Numeric.RootFinding (the math-functions package): where a function of a float
is 0.

    ridders(RiddersParam(), (0, 2), x => x * x - 2)               # Root(1.414...)
    newtonRaphson(NewtonParam(), (0, 1, 2), x => (x * x - 2, 2 * x))
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev144', '39', True)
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



import math as _math  #9 (line in Coconut source)
if TYPE_CHECKING:  #10 (line in Coconut source)
    import typing as T  #10 (line in Coconut source)
else:  #10 (line in Coconut source)
    try:  #10 (line in Coconut source)
        T = _coconut.typing  #10 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #10 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #10 (line in Coconut source)

from prelude.base.types import Just  #12 (line in Coconut source)
from prelude.base.types import Maybe  #12 (line in Coconut source)
from prelude.base.types import nothing  #12 (line in Coconut source)
from prelude.base.classes import Monadic  #13 (line in Coconut source)
from prelude.base.deriving import deriving  #14 (line in Coconut source)
from prelude.base.deriving import Read  #14 (line in Coconut source)
from prelude.Numeric.MathFunctions.Comparison import eqRelErr  #15 (line in Coconut source)
from prelude.Numeric.MathFunctions.Comparison import within  #15 (line in Coconut source)
from prelude.Numeric.MathFunctions.Constants import m_epsilon  #16 (line in Coconut source)


_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #20 (line in Coconut source)
_coconut_typevar_B_0 = _coconut.typing.TypeVar("_coconut_typevar_B_0", infer_variance=True)  #32 (line in Coconut source)
_coconut_typevar_B_1 = _coconut.typing.TypeVar("_coconut_typevar_B_1", infer_variance=True)  #34 (line in Coconut source)
_coconut_typevar_B_2 = _coconut.typing.TypeVar("_coconut_typevar_B_2", infer_variance=True)  #39 (line in Coconut source)
if TYPE_CHECKING: _coconut_union_type_Root: 'Root[_coconut.typing.Any]'  #20 (line in Coconut source)
@deriving(Read)  #19 (line in Coconut source)
@_coconut.class_named(_coconut_py_str('Root'))  #20 (line in Coconut source)
class _coconut_union_Root(_coconut.union_base, Monadic[_coconut_typevar_A_0], _coconut.typing.Generic[_coconut_typevar_A_0]):  #20 (line in Coconut source)
    """
    data Root a = NotBracketed | SearchFailed | Root a
    -- the function has the same sign at both ends, it took too many steps, or
    --  it's this. (Found is Haskell's Root, whose name is the type's here.)
    """  #25 (line in Coconut source)
    __slots__ = ()  #20 (line in Coconut source)
    if TYPE_CHECKING:  #20 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Type[_coconut_union_Root[_coconut.typing.Any]], ...]]'  #20 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_Root[_coconut.typing.Any]]]'  #20 (line in Coconut source)
    else:  #20 (line in Coconut source)
        _coconut_union_variants = ('NotBracketed', 'SearchFailed', 'Found')  #20 (line in Coconut source)

    @staticmethod  #31 (line in Coconut source)
    def __pure__(x: _coconut_typevar_B_0) -> Root[_coconut_typevar_B_0]:  #32 (line in Coconut source)
        return Found(x)  #32 (line in Coconut source)


    if TYPE_CHECKING:  #34 (line in Coconut source)
        def __fmap__(self: _coconut.typing.Union[NotBracketed[_coconut_typevar_A_0], SearchFailed[_coconut_typevar_A_0], Found[_coconut_typevar_A_0]], func: _coconut.typing.Callable[[_coconut_typevar_A_0], _coconut_typevar_B_1]) -> Root[_coconut_typevar_B_1]:  # pyright: ignore[reportGeneralTypeIssues]  #34 (line in Coconut source)

            if _coconut.isinstance(self, Found):  #36 (line in Coconut source)
                x = self.x  #36 (line in Coconut source)
                return Found(func(x))  #36 (line in Coconut source)
            r = self  # type: ignore  #37 (line in Coconut source)
            return r  # type: ignore  #37 (line in Coconut source)

    else:  #34 (line in Coconut source)
        @_coconut_match_params('1 self, func')  #34 (line in Coconut source)
        def __fmap__(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #34 (line in Coconut source)

            _coconut_match_check_0 = False  # type: _coconut.bool  #34 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #34 (line in Coconut source)
            if _coconut_match_first_arg is not _coconut_sentinel:  #34 (line in Coconut source)
                _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #34 (line in Coconut source)
            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #34 (line in Coconut source)
            _coconut_match_kwargs_store = _coconut_match_kwargs  #34 (line in Coconut source)
            if not _coconut_match_check_0:  #36 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #36 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("func" in _coconut_match_kwargs)):  #36 (line in Coconut source)
                    _coconut_match_temp_0 = _coconut_match_args[0]  #36 (line in Coconut source)
                    _coconut_match_temp_1 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("func")  #36 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_0, Found):  #36 (line in Coconut source)
                        _coconut_match_temp_2 = _coconut_match_data_fields(_coconut_match_temp_0, Found, 'Found', 1)  #36 (line in Coconut source)
                        _coconut_match_set_name_func = _coconut_match_temp_1  #36 (line in Coconut source)
                        if _coconut_match_temp_2 is not None:  #36 (line in Coconut source)
                            _coconut_match_set_name_x = _coconut_match_temp_2[0]  #36 (line in Coconut source)
                            if not _coconut_match_kwargs:  #36 (line in Coconut source)
                                _coconut_match_check_0 = True  #36 (line in Coconut source)
                if _coconut_match_check_0:  #36 (line in Coconut source)
                    x = _coconut_match_set_name_x  #36 (line in Coconut source)
                    func = _coconut_match_set_name_func  #36 (line in Coconut source)

                    return Found(func(x))  #36 (line in Coconut source)

            if not _coconut_match_check_0:  # type: ignore  #37 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  # type: ignore  #37 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("r" not in _coconut_match_kwargs):  # type: ignore  #37 (line in Coconut source)
                    _coconut_match_set_name_r = _coconut_match_args[0]  # type: ignore  #37 (line in Coconut source)
                    if not _coconut_match_kwargs:  # type: ignore  #37 (line in Coconut source)
                        _coconut_match_check_0 = True  # type: ignore  #37 (line in Coconut source)
                if _coconut_match_check_0:  # type: ignore  #37 (line in Coconut source)
                    r = _coconut_match_set_name_r  # type: ignore  #37 (line in Coconut source)

                    return r  # type: ignore  #37 (line in Coconut source)


            if _coconut_match_check_0 is False:  #34 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def __fmap__[B]', _coconut_match_args, _coconut_match_kwargs)  #34 (line in Coconut source)




    if TYPE_CHECKING:  #39 (line in Coconut source)
        @_coconut_tco  #39 (line in Coconut source)
        def __bind__(self: _coconut.typing.Union[NotBracketed[_coconut_typevar_A_0], SearchFailed[_coconut_typevar_A_0], Found[_coconut_typevar_A_0]], func: _coconut.typing.Callable[[_coconut_typevar_A_0], Root[_coconut_typevar_B_2]]) -> Root[_coconut_typevar_B_2]:  # pyright: ignore[reportGeneralTypeIssues]  #39 (line in Coconut source)

            if _coconut.isinstance(self, Found):  #41 (line in Coconut source)
                x = self.x  #41 (line in Coconut source)
                return func(x)  #41 (line in Coconut source)
            r = self  # type: ignore  #42 (line in Coconut source)
            return r  # type: ignore  #42 (line in Coconut source)

    else:  #39 (line in Coconut source)
        @_coconut_tco  #39 (line in Coconut source)
        @_coconut_match_params('1 self, func')  #39 (line in Coconut source)
        def __bind__(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #39 (line in Coconut source)

            _coconut_match_check_1 = False  # type: _coconut.bool  #39 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #39 (line in Coconut source)
            if _coconut_match_first_arg is not _coconut_sentinel:  #39 (line in Coconut source)
                _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #39 (line in Coconut source)
            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #39 (line in Coconut source)
            _coconut_match_kwargs_store = _coconut_match_kwargs  #39 (line in Coconut source)
            if not _coconut_match_check_1:  #41 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #41 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("func" in _coconut_match_kwargs)):  #41 (line in Coconut source)
                    _coconut_match_temp_3 = _coconut_match_args[0]  #41 (line in Coconut source)
                    _coconut_match_temp_4 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("func")  #41 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_3, Found):  #41 (line in Coconut source)
                        _coconut_match_temp_5 = _coconut_match_data_fields(_coconut_match_temp_3, Found, 'Found', 1)  #41 (line in Coconut source)
                        _coconut_match_set_name_func = _coconut_match_temp_4  #41 (line in Coconut source)
                        if _coconut_match_temp_5 is not None:  #41 (line in Coconut source)
                            _coconut_match_set_name_x = _coconut_match_temp_5[0]  #41 (line in Coconut source)
                            if not _coconut_match_kwargs:  #41 (line in Coconut source)
                                _coconut_match_check_1 = True  #41 (line in Coconut source)
                if _coconut_match_check_1:  #41 (line in Coconut source)
                    x = _coconut_match_set_name_x  #41 (line in Coconut source)
                    func = _coconut_match_set_name_func  #41 (line in Coconut source)

                    return _coconut_tail_call_of(func)(x)  #41 (line in Coconut source)

            if not _coconut_match_check_1:  # type: ignore  #42 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  # type: ignore  #42 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("r" not in _coconut_match_kwargs):  # type: ignore  #42 (line in Coconut source)
                    _coconut_match_set_name_r = _coconut_match_args[0]  # type: ignore  #42 (line in Coconut source)
                    if not _coconut_match_kwargs:  # type: ignore  #42 (line in Coconut source)
                        _coconut_match_check_1 = True  # type: ignore  #42 (line in Coconut source)
                if _coconut_match_check_1:  # type: ignore  #42 (line in Coconut source)
                    r = _coconut_match_set_name_r  # type: ignore  #42 (line in Coconut source)

                    return r  # type: ignore  #42 (line in Coconut source)


            if _coconut_match_check_1 is False:  #39 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def __bind__[B]', _coconut_match_args, _coconut_match_kwargs)  #39 (line in Coconut source)




    @staticmethod  #44 (line in Coconut source)
    def __empty__() -> Root[T.Any]:  #45 (line in Coconut source)
        return NotBracketed()  #45 (line in Coconut source)


    if TYPE_CHECKING:  #47 (line in Coconut source)
        def __alt__(self: _coconut.typing.Union[NotBracketed[_coconut_typevar_A_0], SearchFailed[_coconut_typevar_A_0], Found[_coconut_typevar_A_0]], other: Root[_coconut_typevar_A_0]) -> Root[_coconut_typevar_A_0]:  # pyright: ignore[reportGeneralTypeIssues]  #47 (line in Coconut source)

            if _coconut.isinstance(self, Found):  #49 (line in Coconut source)
                _coconut_case_r_0 = self  #49 (line in Coconut source)
                return _coconut_case_r_0  #49 (line in Coconut source)
            if _coconut.isinstance(other, Found):  #50 (line in Coconut source)
                _coconut_case_r_1 = other  #50 (line in Coconut source)
                return _coconut_case_r_1  #50 (line in Coconut source)
            if _coconut.isinstance(self, NotBracketed):  #51 (line in Coconut source)
                _coconut_case_r_2 = other  #51 (line in Coconut source)
                return _coconut_case_r_2  #51 (line in Coconut source)
            _coconut_case_r_3 = self  #52 (line in Coconut source)
            return _coconut_case_r_3  #52 (line in Coconut source)

    else:  #47 (line in Coconut source)
        @_coconut_match_params('2 self, other', {"other": 'Root[_coconut_typevar_A_0]', "return": 'Root[_coconut_typevar_A_0]'}, classdict=_coconut.locals())  #47 (line in Coconut source)
        def __alt__(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #47 (line in Coconut source)

            _coconut_match_check_2 = False  # type: _coconut.bool  #47 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #47 (line in Coconut source)
            if _coconut_match_first_arg is not _coconut_sentinel:  #47 (line in Coconut source)
                _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #47 (line in Coconut source)
            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #47 (line in Coconut source)
            _coconut_match_kwargs_store = _coconut_match_kwargs  #47 (line in Coconut source)
            if not _coconut_match_check_2:  #49 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("r" not in _coconut_match_kwargs):  #49 (line in Coconut source)
                    if (_coconut.isinstance)(_coconut_match_args[0], Found):  #49 (line in Coconut source)
                        _coconut_match_set_name_r = _coconut_match_args[0]  #49 (line in Coconut source)
                        if not _coconut_match_kwargs:  #49 (line in Coconut source)
                            _coconut_match_check_2 = True  #49 (line in Coconut source)
                if _coconut_match_check_2:  #49 (line in Coconut source)
                    r = _coconut_match_set_name_r  #49 (line in Coconut source)

                    return r  #49 (line in Coconut source)

            if not _coconut_match_check_2:  #50 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #50 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("r" in _coconut_match_kwargs)):  #50 (line in Coconut source)
                    _coconut_match_temp_6 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("r")  #50 (line in Coconut source)
                    if (_coconut.isinstance)(_coconut_match_temp_6, Found):  #50 (line in Coconut source)
                        _coconut_match_set_name_r = _coconut_match_temp_6  #50 (line in Coconut source)
                        if not _coconut_match_kwargs:  #50 (line in Coconut source)
                            _coconut_match_check_2 = True  #50 (line in Coconut source)
                if _coconut_match_check_2:  #50 (line in Coconut source)
                    r = _coconut_match_set_name_r  #50 (line in Coconut source)

                    return r  #50 (line in Coconut source)

            if not _coconut_match_check_2:  #51 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #51 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("r" in _coconut_match_kwargs)):  #51 (line in Coconut source)
                    _coconut_match_temp_7 = _coconut_match_args[0]  #51 (line in Coconut source)
                    _coconut_match_temp_8 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("r")  #51 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_7, NotBracketed):  #51 (line in Coconut source)
                        _coconut_match_temp_9 = _coconut_match_data_fields(_coconut_match_temp_7, NotBracketed, 'NotBracketed', 0)  #51 (line in Coconut source)
                        _coconut_match_set_name_r = _coconut_match_temp_8  #51 (line in Coconut source)
                        if _coconut_match_temp_9 is not None:  #51 (line in Coconut source)
                            if not _coconut_match_kwargs:  #51 (line in Coconut source)
                                _coconut_match_check_2 = True  #51 (line in Coconut source)
                if _coconut_match_check_2:  #51 (line in Coconut source)
                    r = _coconut_match_set_name_r  #51 (line in Coconut source)

                    return r  #51 (line in Coconut source)

            if not _coconut_match_check_2:  #52 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #52 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("r" not in _coconut_match_kwargs):  #52 (line in Coconut source)
                    _coconut_match_set_name_r = _coconut_match_args[0]  #52 (line in Coconut source)
                    if not _coconut_match_kwargs:  #52 (line in Coconut source)
                        _coconut_match_check_2 = True  #52 (line in Coconut source)
                if _coconut_match_check_2:  #52 (line in Coconut source)
                    r = _coconut_match_set_name_r  #52 (line in Coconut source)

                    return r  #52 (line in Coconut source)


            if _coconut_match_check_2 is False:  #47 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def __alt__', _coconut_match_args, _coconut_match_kwargs)  #47 (line in Coconut source)




    def __toList__(self: _coconut.typing.Union[NotBracketed[_coconut_typevar_A_0], SearchFailed[_coconut_typevar_A_0], Found[_coconut_typevar_A_0]]) -> _coconut.typing.Sequence[_coconut_typevar_A_0]:  # pyright: ignore[reportGeneralTypeIssues]  #54 (line in Coconut source)
        return [self.x,] if (_coconut.isinstance)(self, Found) else []  #54 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #20 (line in Coconut source)
class NotBracketed(_coconut_union_Root[_coconut_typevar_A_0], _coconut.collections.namedtuple("NotBracketed", ()), _coconut.union_variant, Monadic[_coconut_typevar_A_0]):  #26 (line in Coconut source)
    __slots__ = ()  #26 (line in Coconut source)
    _coconut_is_data = True  #26 (line in Coconut source)
    __match_args__ = ()  #26 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #26 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #26 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #26 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #26 (line in Coconut source)
    def __eq__(self, other):  #26 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #26 (line in Coconut source)
    def __hash__(self):  #26 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #26 (line in Coconut source)
    if not TYPE_CHECKING:  #26 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #26 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #26 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #26 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #26 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #26 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #26 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #26 (line in Coconut source)
        __reduce_ex__ = _coconut.object.__reduce_ex__  #26 (line in Coconut source)
        __reversed__ = _coconut.data_reversed  #26 (line in Coconut source)
        __iter_getitem__ = None  #26 (line in Coconut source)

class SearchFailed(_coconut_union_Root[_coconut_typevar_A_0], _coconut.collections.namedtuple("SearchFailed", ()), _coconut.union_variant, Monadic[_coconut_typevar_A_0]):  #27 (line in Coconut source)
    __slots__ = ()  #27 (line in Coconut source)
    _coconut_is_data = True  #27 (line in Coconut source)
    __match_args__ = ()  #27 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #27 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #27 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #27 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #27 (line in Coconut source)
    def __eq__(self, other):  #27 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #27 (line in Coconut source)
    def __hash__(self):  #27 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #27 (line in Coconut source)
    if not TYPE_CHECKING:  #27 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #27 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #27 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #27 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #27 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #27 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #27 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #27 (line in Coconut source)
        __reduce_ex__ = _coconut.object.__reduce_ex__  #27 (line in Coconut source)
        __reversed__ = _coconut.data_reversed  #27 (line in Coconut source)
        __iter_getitem__ = None  #27 (line in Coconut source)

if TYPE_CHECKING:  #28 (line in Coconut source)
    class _coconut_data_fields_Found(_coconut.typing.Tuple['_coconut_typevar_A_0'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_0]):  #28 (line in Coconut source)
        __match_args__ = ('x',)  #28 (line in Coconut source)
        def __new__(cls, x: '_coconut_typevar_A_0'):  #28 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #28 (line in Coconut source)
        @_coconut.property  #28 (line in Coconut source)
        def x(self) -> '_coconut_typevar_A_0':  #28 (line in Coconut source)
            raise _coconut.NotImplementedError()  #28 (line in Coconut source)
else:  #28 (line in Coconut source)
    class _coconut_data_fields_Found(_coconut.NamedTuple("Found", [("x", '_coconut_typevar_A_0')]), _coconut.typing.Generic[_coconut_typevar_A_0]):  #28 (line in Coconut source)
        __slots__ = ()  #28 (line in Coconut source)
class Found(_coconut_union_Root[_coconut_typevar_A_0], _coconut_data_fields_Found[_coconut_typevar_A_0], _coconut.union_variant, Monadic[_coconut_typevar_A_0]):  #28 (line in Coconut source)
    __slots__ = ()  #28 (line in Coconut source)
    _coconut_is_data = True  #28 (line in Coconut source)
    __match_args__ = ('x',)  #28 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #28 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #28 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #28 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #28 (line in Coconut source)
    def __eq__(self, other):  #28 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #28 (line in Coconut source)
    def __hash__(self):  #28 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #28 (line in Coconut source)
    if not TYPE_CHECKING:  #28 (line in Coconut source)
        x: _coconut_typevar_A_0  #28 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #28 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #28 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #28 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #28 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #28 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #28 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (x,) = _coconut.data_field_getters(1)  #28 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #28 (line in Coconut source)
        __reduce_ex__ = _coconut.object.__reduce_ex__  #28 (line in Coconut source)
        __reversed__ = _coconut.data_reversed  #28 (line in Coconut source)
        __iter_getitem__ = None  #28 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('x',))  #28 (line in Coconut source)

if TYPE_CHECKING:  #20 (line in Coconut source)
    Root: _coconut.typing.TypeAlias = _coconut.typing.Union[NotBracketed[_coconut_typevar_A_0], SearchFailed[_coconut_typevar_A_0], Found[_coconut_typevar_A_0]]  #20 (line in Coconut source)
else:  #20 (line in Coconut source)
    _coconut_union_Root.__union_variants__ = (NotBracketed, SearchFailed, Found)  #20 (line in Coconut source)
    _coconut_union_Root.__union__ = _coconut_union_Root  #20 (line in Coconut source)
    Root = _coconut_union_Root  #20 (line in Coconut source)

_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #57 (line in Coconut source)

def fromRoot(default: _coconut_typevar_A_1, r: Root[_coconut_typevar_A_1]) -> _coconut_typevar_A_1:  #57 (line in Coconut source)
    """
    fromRoot :: a -> Root a -> a
    """  #60 (line in Coconut source)
    return r.x if (_coconut.isinstance)(r, Found) else default  #61 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fromRoot)  #57 (line in Coconut source)


class _coconut_union_Tolerance(_coconut.union_base):  #64 (line in Coconut source)
    """
    data Tolerance = RelTol Double | AbsTol Double
    -- how far apart two values can be, relatively or not
    """  #68 (line in Coconut source)
    __slots__ = ()  #64 (line in Coconut source)
    if TYPE_CHECKING:  #64 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[RelTol], _coconut.typing.Type[AbsTol]], ...]]'  #64 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_Tolerance]]'  #64 (line in Coconut source)
    else:  #64 (line in Coconut source)
        _coconut_union_variants = ('RelTol', 'AbsTol')  #64 (line in Coconut source)
if not TYPE_CHECKING: _coconut_union_Tolerance = _coconut.class_named(_coconut_py_str('Tolerance'))(_coconut_union_Tolerance)  #64 (line in Coconut source)
class RelTol(_coconut_union_Tolerance, _coconut.NamedTuple("RelTol", [("eps", 'float')]), _coconut.union_variant):  #69 (line in Coconut source)
    __slots__ = ()  #69 (line in Coconut source)
    _coconut_is_data = True  #69 (line in Coconut source)
    __match_args__ = ('eps',)  #69 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #69 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #69 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #69 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #69 (line in Coconut source)
    def __eq__(self, other):  #69 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #69 (line in Coconut source)
    def __hash__(self):  #69 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #69 (line in Coconut source)
    if not TYPE_CHECKING:  #69 (line in Coconut source)
        eps: float  #69 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #69 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #69 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #69 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #69 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #69 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (eps,) = _coconut.data_field_getters(1)  #69 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #69 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('eps',))  #69 (line in Coconut source)
class AbsTol(_coconut_union_Tolerance, _coconut.NamedTuple("AbsTol", [("tol", 'float')]), _coconut.union_variant):  #70 (line in Coconut source)
    __slots__ = ()  #70 (line in Coconut source)
    _coconut_is_data = True  #70 (line in Coconut source)
    __match_args__ = ('tol',)  #70 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #70 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #70 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #70 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #70 (line in Coconut source)
    def __eq__(self, other):  #70 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #70 (line in Coconut source)
    def __hash__(self):  #70 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #70 (line in Coconut source)
    if not TYPE_CHECKING:  #70 (line in Coconut source)
        tol: float  #70 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #70 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #70 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #70 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #70 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #70 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (tol,) = _coconut.data_field_getters(1)  #70 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #70 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('tol',))  #70 (line in Coconut source)


if TYPE_CHECKING:  #64 (line in Coconut source)
    Tolerance: _coconut.typing.TypeAlias = RelTol | AbsTol  #64 (line in Coconut source)
else:  #64 (line in Coconut source)
    _coconut_union_Tolerance.__union_variants__ = (RelTol, AbsTol)  #64 (line in Coconut source)
    _coconut_union_Tolerance.__union__ = _coconut_union_Tolerance  #64 (line in Coconut source)
    Tolerance = _coconut_union_Tolerance  #64 (line in Coconut source)

if TYPE_CHECKING:  #73 (line in Coconut source)
    @_coconut_tco  #73 (line in Coconut source)
    def withinTolerance(tolerance: Tolerance, a: float, b: float) -> bool:  #73 (line in Coconut source)
        """
    withinTolerance :: Tolerance -> Double -> Double -> Bool
    -- a ulp apart always is
    """  #73 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_0() -> None:  #73 (line in Coconut source)
            if _coconut.isinstance(tolerance, RelTol) or _coconut.isinstance(tolerance, AbsTol):  #73 (line in Coconut source)
                pass  #73 (line in Coconut source)
            else:  #73 (line in Coconut source)
                _coconut.match_must_be_total(tolerance)  #73 (line in Coconut source)
        if within(1, a, b):  #79 (line in Coconut source)
            return True  #79 (line in Coconut source)
        if _coconut.isinstance(tolerance, RelTol):  #80 (line in Coconut source)
            eps = tolerance.eps  #80 (line in Coconut source)
            return eqRelErr(eps, a, b)  #80 (line in Coconut source)
        if _coconut.isinstance(tolerance, AbsTol):  #81 (line in Coconut source)
            tol = tolerance.tol  #81 (line in Coconut source)
            return abs(a - b) < tol  #81 (line in Coconut source)


        raise _coconut.NotImplementedError  #73 (line in Coconut source)
else:  #73 (line in Coconut source)
    @_coconut_tco  #73 (line in Coconut source)
    @_coconut_match_params('1 tolerance, a, b', {"tolerance": 'Tolerance', "a": 'float', "b": 'float', "return": 'bool'})  #73 (line in Coconut source)
    def withinTolerance(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #73 (line in Coconut source)
        """
    withinTolerance :: Tolerance -> Double -> Double -> Bool
    -- a ulp apart always is
    """  #73 (line in Coconut source)

        _coconut_match_check_3 = False  # type: _coconut.bool  #73 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #73 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #73 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #73 (line in Coconut source)
        if not _coconut_match_check_3:  #79 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #79 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 1) != ("a" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("b" in _coconut_match_kwargs)):  #79 (line in Coconut source)
                _coconut_match_temp_10 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("a")  #79 (line in Coconut source)
                _coconut_match_temp_11 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("b")  #79 (line in Coconut source)
                _coconut_match_set_name_a = _coconut_match_temp_10  #79 (line in Coconut source)
                _coconut_match_set_name_b = _coconut_match_temp_11  #79 (line in Coconut source)
                if not _coconut_match_kwargs:  #79 (line in Coconut source)
                    _coconut_match_check_3 = True  #79 (line in Coconut source)
            if _coconut_match_check_3:  #79 (line in Coconut source)
                a = _coconut_match_set_name_a  #79 (line in Coconut source)
                b = _coconut_match_set_name_b  #79 (line in Coconut source)
                if within(1, a, b):  #79 (line in Coconut source)

                    return True  #79 (line in Coconut source)
                else:  #79 (line in Coconut source)
                    _coconut_match_check_3 = False  #79 (line in Coconut source)

        if not _coconut_match_check_3:  #80 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #80 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 1) != ("a" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("b" in _coconut_match_kwargs)):  #80 (line in Coconut source)
                _coconut_match_temp_12 = _coconut_match_args[0]  #80 (line in Coconut source)
                _coconut_match_temp_13 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("a")  #80 (line in Coconut source)
                _coconut_match_temp_14 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("b")  #80 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_12, RelTol):  #80 (line in Coconut source)
                    _coconut_match_temp_15 = _coconut_match_temp_12 if _coconut_type(_coconut_match_temp_12) is RelTol and _coconut.len(_coconut_match_temp_12) == 1 else _coconut_match_data_fields(_coconut_match_temp_12, RelTol, 'RelTol', 1)  #80 (line in Coconut source)
                    _coconut_match_set_name_a = _coconut_match_temp_13  #80 (line in Coconut source)
                    _coconut_match_set_name_b = _coconut_match_temp_14  #80 (line in Coconut source)
                    if _coconut_match_temp_15 is not None:  #80 (line in Coconut source)
                        _coconut_match_set_name_eps = _coconut_match_temp_15[0]  #80 (line in Coconut source)
                        if not _coconut_match_kwargs:  #80 (line in Coconut source)
                            _coconut_match_check_3 = True  #80 (line in Coconut source)
            if _coconut_match_check_3:  #80 (line in Coconut source)
                eps = _coconut_match_set_name_eps  #80 (line in Coconut source)
                a = _coconut_match_set_name_a  #80 (line in Coconut source)
                b = _coconut_match_set_name_b  #80 (line in Coconut source)

                return _coconut_tail_call_of(eqRelErr)(eps, a, b)  #80 (line in Coconut source)

        if not _coconut_match_check_3:  #81 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #81 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 1) != ("a" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("b" in _coconut_match_kwargs)):  #81 (line in Coconut source)
                _coconut_match_temp_16 = _coconut_match_args[0]  #81 (line in Coconut source)
                _coconut_match_temp_17 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("a")  #81 (line in Coconut source)
                _coconut_match_temp_18 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("b")  #81 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_16, AbsTol):  #81 (line in Coconut source)
                    _coconut_match_temp_19 = _coconut_match_temp_16 if _coconut_type(_coconut_match_temp_16) is AbsTol and _coconut.len(_coconut_match_temp_16) == 1 else _coconut_match_data_fields(_coconut_match_temp_16, AbsTol, 'AbsTol', 1)  #81 (line in Coconut source)
                    _coconut_match_set_name_a = _coconut_match_temp_17  #81 (line in Coconut source)
                    _coconut_match_set_name_b = _coconut_match_temp_18  #81 (line in Coconut source)
                    if _coconut_match_temp_19 is not None:  #81 (line in Coconut source)
                        _coconut_match_set_name_tol = _coconut_match_temp_19[0]  #81 (line in Coconut source)
                        if not _coconut_match_kwargs:  #81 (line in Coconut source)
                            _coconut_match_check_3 = True  #81 (line in Coconut source)
            if _coconut_match_check_3:  #81 (line in Coconut source)
                tol = _coconut_match_set_name_tol  #81 (line in Coconut source)
                a = _coconut_match_set_name_a  #81 (line in Coconut source)
                b = _coconut_match_set_name_b  #81 (line in Coconut source)

                return abs(a - b) < tol  #81 (line in Coconut source)



        if _coconut_match_check_3 is False:  #73 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def withinTolerance', _coconut_match_args, _coconut_match_kwargs)  #73 (line in Coconut source)




@_coconut_tco  #84 (line in Coconut source)
def matchRoot(tolerance: Tolerance, step: T.Any) -> Maybe[Root[float]]:  #84 (line in Coconut source)
    """
    matchRoot :: IterationStep a => Tolerance -> a -> Maybe (Root Double)
    -- whether a step is the last one, overridden by the __matchRoot__ method
    """  #88 (line in Coconut source)
    return _coconut_tail_call_of(step.__matchRoot__)(tolerance)  #89 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(matchRoot)  #84 (line in Coconut source)


def findRoot(maxSteps: int, tolerance: Tolerance, steps: _coconut.typing.Iterable[T.Any]) -> Root[float]:  #92 (line in Coconut source)
    """
    findRoot :: IterationStep a => Int -> Tolerance -> [a] -> Root Double
    """  #95 (line in Coconut source)
    return next((  #96 (line in Coconut source)
            r.x  #98 (line in Coconut source)
            for r in map(_coconut_partial(matchRoot, tolerance), _coconut_iter_getitem((steps), (_coconut.slice(None, maxSteps)))) if  #99 (line in Coconut source)
            (isinstance)(r, Just)),  #100 (line in Coconut source)
        SearchFailed())  #102 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(findRoot)  #92 (line in Coconut source)


@_coconut_tco  #106 (line in Coconut source)
def _halfway(tolerance: Tolerance, a: float, b: float) -> Maybe[Root[float]]:  #106 (line in Coconut source)
    if withinTolerance(tolerance, a, b):  #107 (line in Coconut source)
        return _coconut_tail_call_of(Just)(Found((a + b) / 2))  #107 (line in Coconut source)
    return nothing  #107 (line in Coconut source)


# Ridders' method:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_halfway)  #106 (line in Coconut source)


class RiddersParam(_coconut.NamedTuple("RiddersParam", [("riddersMaxIter", 'int'), ("riddersTol", 'Tolerance')])):  #113 (line in Coconut source)
    """
    data RiddersParam = RiddersParam {riddersMaxIter :: Int, riddersTol :: Tolerance}
    """  #119 (line in Coconut source)
    __slots__ = ()  #113 (line in Coconut source)
    _coconut_is_data = True  #113 (line in Coconut source)
    __match_args__ = ('riddersMaxIter', 'riddersTol')  #113 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #113 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #113 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #113 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #113 (line in Coconut source)
    def __eq__(self, other):  #113 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #113 (line in Coconut source)
    def __hash__(self):  #113 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #113 (line in Coconut source)
    if not TYPE_CHECKING:  #113 (line in Coconut source)
        riddersMaxIter: int  #113 (line in Coconut source)
        riddersTol: Tolerance  #113 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #113 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #113 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #113 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #113 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #113 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (riddersMaxIter, riddersTol,) = _coconut.data_field_getters(2)  #113 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #113 (line in Coconut source)
    def __new__(cls,  #113 (line in Coconut source)
        riddersMaxIter: int=100,  #114 (line in Coconut source)
        riddersTol: Tolerance=RelTol(4 * m_epsilon)):  #115 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (riddersMaxIter, riddersTol))  #113 (line in Coconut source)
    if not TYPE_CHECKING:  #113 (line in Coconut source)
        _coconut_data_defaults = {0: __new__.__defaults__[0], 1: __new__.__defaults__[1]}  #113 (line in Coconut source)
        _field_defaults = {"riddersMaxIter": __new__.__defaults__[0], "riddersTol": __new__.__defaults__[1]}  #113 (line in Coconut source)

    @staticmethod  #120 (line in Coconut source)
    def __def__() -> RiddersParam:  #121 (line in Coconut source)
        return RiddersParam()  #121 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('riddersMaxIter', 'riddersTol'))  #121 (line in Coconut source)

class _coconut_union_RiddersStep(_coconut.union_base):  #124 (line in Coconut source)
    """
    data RiddersStep = RiddersStep Double Double | RiddersBisect Double Double | RiddersRoot Double | RiddersNoBracket
    -- where the root is between after a step, or the root. (RiddersInterval is
    --  Haskell's constructor RiddersStep.)
    """  #129 (line in Coconut source)
    __slots__ = ()  #124 (line in Coconut source)
    if TYPE_CHECKING:  #124 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[RiddersInterval], _coconut.typing.Type[RiddersBisect], _coconut.typing.Type[RiddersRoot], _coconut.typing.Type[RiddersNoBracket]], ...]]'  #124 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_RiddersStep]]'  #124 (line in Coconut source)
    else:  #124 (line in Coconut source)
        _coconut_union_variants = ('RiddersInterval', 'RiddersBisect', 'RiddersRoot', 'RiddersNoBracket')  #124 (line in Coconut source)

    if TYPE_CHECKING:  #136 (line in Coconut source)
        @_coconut_tco  #136 (line in Coconut source)
        def __matchRoot__(self: RiddersStep, tolerance: Tolerance) -> Maybe[Root[float]]:  # pyright: ignore[reportGeneralTypeIssues]  #136 (line in Coconut source)

            def _coconut_case_def_exhaustiveness_check_0_1() -> None:  #136 (line in Coconut source)
                if _coconut.isinstance(self, RiddersRoot) or _coconut.isinstance(self, RiddersNoBracket) or _coconut.isinstance(self, RiddersInterval) or _coconut.isinstance(self, RiddersBisect):  #136 (line in Coconut source)
                    pass  #136 (line in Coconut source)
                else:  #136 (line in Coconut source)
                    _coconut.match_must_be_total(self)  #136 (line in Coconut source)
            if _coconut.isinstance(self, RiddersRoot):  #138 (line in Coconut source)
                x = self.x  #138 (line in Coconut source)
                return Just(Found(x))  #138 (line in Coconut source)
            if _coconut.isinstance(self, RiddersNoBracket):  #139 (line in Coconut source)
                return Just(NotBracketed())  #139 (line in Coconut source)
            if _coconut.isinstance(self, RiddersInterval):  #140 (line in Coconut source)
                _coconut_case_a_0 = self.low  #140 (line in Coconut source)
                _coconut_case_b_0 = self.high  #140 (line in Coconut source)
                return _halfway(tolerance, _coconut_case_a_0, _coconut_case_b_0)  #140 (line in Coconut source)
            if _coconut.isinstance(self, RiddersBisect):  #141 (line in Coconut source)
                _coconut_case_a_1 = self.low  #141 (line in Coconut source)
                _coconut_case_b_1 = self.high  #141 (line in Coconut source)
                return _halfway(tolerance, _coconut_case_a_1, _coconut_case_b_1)  #141 (line in Coconut source)


            raise _coconut.NotImplementedError  #136 (line in Coconut source)
    else:  #136 (line in Coconut source)
        @_coconut_tco  #136 (line in Coconut source)
        @_coconut_match_params('1 self, tolerance', {"tolerance": 'Tolerance', "return": 'Maybe[Root[float]]'}, classdict=_coconut.locals())  #136 (line in Coconut source)
        def __matchRoot__(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #136 (line in Coconut source)

            _coconut_match_check_4 = False  # type: _coconut.bool  #136 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #136 (line in Coconut source)
            if _coconut_match_first_arg is not _coconut_sentinel:  #136 (line in Coconut source)
                _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #136 (line in Coconut source)
            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #136 (line in Coconut source)
            _coconut_match_kwargs_store = _coconut_match_kwargs  #136 (line in Coconut source)
            if not _coconut_match_check_4:  #138 (line in Coconut source)
                if _coconut_match_args_len == 2:  #138 (line in Coconut source)
                    _coconut_match_temp_20 = _coconut_match_args[0]  #138 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_20, RiddersRoot):  #138 (line in Coconut source)
                        _coconut_match_temp_21 = _coconut_match_temp_20 if _coconut_type(_coconut_match_temp_20) is RiddersRoot and _coconut.len(_coconut_match_temp_20) == 1 else _coconut_match_data_fields(_coconut_match_temp_20, RiddersRoot, 'RiddersRoot', 1)  #138 (line in Coconut source)
                        if _coconut_match_temp_21 is not None:  #138 (line in Coconut source)
                            _coconut_match_set_name_x = _coconut_match_temp_21[0]  #138 (line in Coconut source)
                            if not _coconut_match_kwargs:  #138 (line in Coconut source)
                                _coconut_match_check_4 = True  #138 (line in Coconut source)
                if _coconut_match_check_4:  #138 (line in Coconut source)
                    x = _coconut_match_set_name_x  #138 (line in Coconut source)

                    return _coconut_tail_call_of(Just)(Found(x))  #138 (line in Coconut source)

            if not _coconut_match_check_4:  #139 (line in Coconut source)
                if _coconut_match_args_len == 2:  #139 (line in Coconut source)
                    _coconut_match_temp_22 = _coconut_match_args[0]  #139 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_22, RiddersNoBracket):  #139 (line in Coconut source)
                        _coconut_match_temp_23 = _coconut_match_temp_22 if _coconut_type(_coconut_match_temp_22) is RiddersNoBracket and _coconut.len(_coconut_match_temp_22) == 0 else _coconut_match_data_fields(_coconut_match_temp_22, RiddersNoBracket, 'RiddersNoBracket', 0)  #139 (line in Coconut source)
                        if _coconut_match_temp_23 is not None:  #139 (line in Coconut source)
                            if not _coconut_match_kwargs:  #139 (line in Coconut source)
                                _coconut_match_check_4 = True  #139 (line in Coconut source)
                if _coconut_match_check_4:  #139 (line in Coconut source)

                    return _coconut_tail_call_of(Just)(NotBracketed())  #139 (line in Coconut source)

            if not _coconut_match_check_4:  #140 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #140 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("tolerance" in _coconut_match_kwargs)):  #140 (line in Coconut source)
                    _coconut_match_temp_24 = _coconut_match_args[0]  #140 (line in Coconut source)
                    _coconut_match_temp_25 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("tolerance")  #140 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_24, RiddersInterval):  #140 (line in Coconut source)
                        _coconut_match_temp_26 = _coconut_match_temp_24 if _coconut_type(_coconut_match_temp_24) is RiddersInterval and _coconut.len(_coconut_match_temp_24) == 2 else _coconut_match_data_fields(_coconut_match_temp_24, RiddersInterval, 'RiddersInterval', 2)  #140 (line in Coconut source)
                        _coconut_match_set_name_tolerance = _coconut_match_temp_25  #140 (line in Coconut source)
                        if _coconut_match_temp_26 is not None:  #140 (line in Coconut source)
                            _coconut_match_set_name_a = _coconut_match_temp_26[0]  #140 (line in Coconut source)
                            _coconut_match_set_name_b = _coconut_match_temp_26[1]  #140 (line in Coconut source)
                            if not _coconut_match_kwargs:  #140 (line in Coconut source)
                                _coconut_match_check_4 = True  #140 (line in Coconut source)
                if _coconut_match_check_4:  #140 (line in Coconut source)
                    a = _coconut_match_set_name_a  #140 (line in Coconut source)
                    b = _coconut_match_set_name_b  #140 (line in Coconut source)
                    tolerance = _coconut_match_set_name_tolerance  #140 (line in Coconut source)

                    return _coconut_tail_call_of(_halfway)(tolerance, a, b)  #140 (line in Coconut source)

            if not _coconut_match_check_4:  #141 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #141 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("tolerance" in _coconut_match_kwargs)):  #141 (line in Coconut source)
                    _coconut_match_temp_27 = _coconut_match_args[0]  #141 (line in Coconut source)
                    _coconut_match_temp_28 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("tolerance")  #141 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_27, RiddersBisect):  #141 (line in Coconut source)
                        _coconut_match_temp_29 = _coconut_match_temp_27 if _coconut_type(_coconut_match_temp_27) is RiddersBisect and _coconut.len(_coconut_match_temp_27) == 2 else _coconut_match_data_fields(_coconut_match_temp_27, RiddersBisect, 'RiddersBisect', 2)  #141 (line in Coconut source)
                        _coconut_match_set_name_tolerance = _coconut_match_temp_28  #141 (line in Coconut source)
                        if _coconut_match_temp_29 is not None:  #141 (line in Coconut source)
                            _coconut_match_set_name_a = _coconut_match_temp_29[0]  #141 (line in Coconut source)
                            _coconut_match_set_name_b = _coconut_match_temp_29[1]  #141 (line in Coconut source)
                            if not _coconut_match_kwargs:  #141 (line in Coconut source)
                                _coconut_match_check_4 = True  #141 (line in Coconut source)
                if _coconut_match_check_4:  #141 (line in Coconut source)
                    a = _coconut_match_set_name_a  #141 (line in Coconut source)
                    b = _coconut_match_set_name_b  #141 (line in Coconut source)
                    tolerance = _coconut_match_set_name_tolerance  #141 (line in Coconut source)

                    return _coconut_tail_call_of(_halfway)(tolerance, a, b)  #141 (line in Coconut source)



            if _coconut_match_check_4 is False:  #136 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def __matchRoot__', _coconut_match_args, _coconut_match_kwargs)  #136 (line in Coconut source)




    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #124 (line in Coconut source)
if not TYPE_CHECKING: _coconut_union_RiddersStep = _coconut.class_named(_coconut_py_str('RiddersStep'))(_coconut_union_RiddersStep)  #124 (line in Coconut source)
class RiddersInterval(_coconut_union_RiddersStep, _coconut.NamedTuple("RiddersInterval", [("low", 'float'), ("high", 'float')]), _coconut.union_variant):  #130 (line in Coconut source)
    __slots__ = ()  #130 (line in Coconut source)
    _coconut_is_data = True  #130 (line in Coconut source)
    __match_args__ = ('low', 'high')  #130 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #130 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #130 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #130 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #130 (line in Coconut source)
    def __eq__(self, other):  #130 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #130 (line in Coconut source)
    def __hash__(self):  #130 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #130 (line in Coconut source)
    if not TYPE_CHECKING:  #130 (line in Coconut source)
        low: float  #130 (line in Coconut source)
        high: float  #130 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #130 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #130 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #130 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #130 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #130 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (low, high,) = _coconut.data_field_getters(2)  #130 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #130 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('low', 'high'))  #130 (line in Coconut source)
class RiddersBisect(_coconut_union_RiddersStep, _coconut.NamedTuple("RiddersBisect", [("low", 'float'), ("high", 'float')]), _coconut.union_variant):  #131 (line in Coconut source)
    __slots__ = ()  #131 (line in Coconut source)
    _coconut_is_data = True  #131 (line in Coconut source)
    __match_args__ = ('low', 'high')  #131 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #131 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #131 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #131 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #131 (line in Coconut source)
    def __eq__(self, other):  #131 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #131 (line in Coconut source)
    def __hash__(self):  #131 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #131 (line in Coconut source)
    if not TYPE_CHECKING:  #131 (line in Coconut source)
        low: float  #131 (line in Coconut source)
        high: float  #131 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #131 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #131 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #131 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #131 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #131 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (low, high,) = _coconut.data_field_getters(2)  #131 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #131 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('low', 'high'))  #131 (line in Coconut source)
class RiddersRoot(_coconut_union_RiddersStep, _coconut.NamedTuple("RiddersRoot", [("x", 'float')]), _coconut.union_variant):  #132 (line in Coconut source)
    __slots__ = ()  #132 (line in Coconut source)
    _coconut_is_data = True  #132 (line in Coconut source)
    __match_args__ = ('x',)  #132 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #132 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #132 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #132 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #132 (line in Coconut source)
    def __eq__(self, other):  #132 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #132 (line in Coconut source)
    def __hash__(self):  #132 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #132 (line in Coconut source)
    if not TYPE_CHECKING:  #132 (line in Coconut source)
        x: float  #132 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #132 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #132 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #132 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #132 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #132 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (x,) = _coconut.data_field_getters(1)  #132 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #132 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('x',))  #132 (line in Coconut source)
class RiddersNoBracket(_coconut_union_RiddersStep, _coconut.collections.namedtuple("RiddersNoBracket", ()), _coconut.union_variant):  #133 (line in Coconut source)
    __slots__ = ()  #133 (line in Coconut source)
    _coconut_is_data = True  #133 (line in Coconut source)
    __match_args__ = ()  #133 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #133 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #133 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #133 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #133 (line in Coconut source)
    def __eq__(self, other):  #133 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #133 (line in Coconut source)
    def __hash__(self):  #133 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #133 (line in Coconut source)
    if not TYPE_CHECKING:  #133 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #133 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #133 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #133 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #133 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #133 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #133 (line in Coconut source)


if TYPE_CHECKING:  #124 (line in Coconut source)
    RiddersStep: _coconut.typing.TypeAlias = RiddersInterval | RiddersBisect | RiddersRoot | RiddersNoBracket  #124 (line in Coconut source)
else:  #124 (line in Coconut source)
    _coconut_union_RiddersStep.__union_variants__ = (RiddersInterval, RiddersBisect, RiddersRoot, RiddersNoBracket)  #124 (line in Coconut source)
    _coconut_union_RiddersStep.__union__ = _coconut_union_RiddersStep  #124 (line in Coconut source)
    RiddersStep = _coconut_union_RiddersStep  #124 (line in Coconut source)

@_coconut_tco  #144 (line in Coconut source)
def ridders(  #144 (line in Coconut source)
    p: RiddersParam,  #145 (line in Coconut source)
    bracket: (_coconut.typing.Tuple[float, float]),  #146 (line in Coconut source)
    func: _coconut.typing.Callable[[float], float]  #147 (line in Coconut source)
    ) -> Root[float]:  #148 (line in Coconut source)
    """
    ridders :: RiddersParam -> (Double, Double) -> (Double -> Double) -> Root Double
    -- a root between two numbers, where func has different signs
    """  #152 (line in Coconut source)
    return _coconut_tail_call_of(findRoot)(p.riddersMaxIter, p.riddersTol, riddersIterations(bracket, func))  #153 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(ridders)  #144 (line in Coconut source)


def riddersIterations(bracket: (_coconut.typing.Tuple[float, float]), func: _coconut.typing.Callable[[float], float]) -> _coconut.typing.Iterable[RiddersStep]:  #156 (line in Coconut source)
    """
    riddersIterations :: (Double, Double) -> (Double -> Double) -> [RiddersStep]
    """  #159 (line in Coconut source)
    low, high = sorted(bracket)  #160 (line in Coconut source)
    f_low, f_high = func(low), func(high)  #161 (line in Coconut source)
    if f_low == 0:  #162 (line in Coconut source)
        return _coconut_lazy_list(_coconut_func() for _coconut_func in (lambda: RiddersRoot(low),))  #163 (line in Coconut source)
    elif f_high == 0:  #164 (line in Coconut source)
        return _coconut_lazy_list(_coconut_func() for _coconut_func in (lambda: RiddersRoot(high),))  #165 (line in Coconut source)
    elif f_low * f_high > 0:  #166 (line in Coconut source)
        return _coconut_lazy_list(_coconut_func() for _coconut_func in (lambda: RiddersNoBracket(),))  #167 (line in Coconut source)
    return _coconut_chain(_coconut_lazy_list(_coconut_func() for _coconut_func in (lambda: _coconut_lazy_list(_coconut_func() for _coconut_func in (lambda: RiddersInterval(low, high),)), lambda: _ridders_from(  #168 (line in Coconut source)
        func, low, f_low, high, f_high))))  #169 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(riddersIterations)  #156 (line in Coconut source)


def _ridders_from(  #173 (line in Coconut source)
    func: _coconut.typing.Callable[[float], float],  #174 (line in Coconut source)
    a: float,  #175 (line in Coconut source)
    fa: float,  #176 (line in Coconut source)
    b: float,  #177 (line in Coconut source)
    fb: float) -> _coconut.typing.Iterable[RiddersStep]:  #178 (line in Coconut source)
    m = (a + b) / 2  #180 (line in Coconut source)
    fm = func(m)  #181 (line in Coconut source)
    if fm == 0:  #182 (line in Coconut source)
        return _coconut_lazy_list(_coconut_func() for _coconut_func in (lambda: RiddersRoot(m),))  #183 (line in Coconut source)
    n = m - _math.copysign(1.0, fb - fa) * (b - a) * 0.5 * fm / _math.sqrt(  #184 (line in Coconut source)
        fm * fm - fa * fb)  #185 (line in Coconut source)
    fn = func(n)  #187 (line in Coconut source)
    if fn == 0:  #188 (line in Coconut source)
        return _coconut_lazy_list(_coconut_func() for _coconut_func in (lambda: RiddersRoot(n),))  #189 (line in Coconut source)
    inside = a < n < b  #190 (line in Coconut source)
    x, fx, y, fy = (  #191 (line in Coconut source)
        ((a, fa, m, fm) if fm * fa < 0 else (m, fm, b, fb)) if not inside  #192 (line in Coconut source)
        else (  #193 (line in Coconut source)
            *sorted([(n, fn), (m, fm)])[0], *sorted([(n, fn), (m, fm)])[1]  #194 (line in Coconut source)
        ) if fn * fm < 0  #195 (line in Coconut source)
        else (a, fa, n, fn) if fn * fa < 0  #196 (line in Coconut source)
        else (n, fn, b, fb))  #197 (line in Coconut source)
    return _coconut_chain(_coconut_lazy_list(_coconut_func() for _coconut_func in (lambda: _coconut_lazy_list(_coconut_func() for _coconut_func in (lambda: (RiddersInterval if inside else RiddersBisect)(x, y),)), lambda: _ridders_from(  #199 (line in Coconut source)
        func, x, fx, y, fy))))  #200 (line in Coconut source)


# Newton's method:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_ridders_from)  #173 (line in Coconut source)


class NewtonParam(_coconut.NamedTuple("NewtonParam", [("newtonMaxIter", 'int'), ("newtonTol", 'Tolerance')])):  #207 (line in Coconut source)
    """
    data NewtonParam = NewtonParam {newtonMaxIter :: Int, newtonTol :: Tolerance}
    """  #210 (line in Coconut source)
    __slots__ = ()  #207 (line in Coconut source)
    _coconut_is_data = True  #207 (line in Coconut source)
    __match_args__ = ('newtonMaxIter', 'newtonTol')  #207 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #207 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #207 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #207 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #207 (line in Coconut source)
    def __eq__(self, other):  #207 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #207 (line in Coconut source)
    def __hash__(self):  #207 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #207 (line in Coconut source)
    if not TYPE_CHECKING:  #207 (line in Coconut source)
        newtonMaxIter: int  #207 (line in Coconut source)
        newtonTol: Tolerance  #207 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #207 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #207 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #207 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #207 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #207 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (newtonMaxIter, newtonTol,) = _coconut.data_field_getters(2)  #207 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #207 (line in Coconut source)
    def __new__(cls, newtonMaxIter: int=50, newtonTol: Tolerance=RelTol(4 * m_epsilon)):  #207 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (newtonMaxIter, newtonTol))  #207 (line in Coconut source)
    if not TYPE_CHECKING:  #207 (line in Coconut source)
        _coconut_data_defaults = {0: __new__.__defaults__[0], 1: __new__.__defaults__[1]}  #207 (line in Coconut source)
        _field_defaults = {"newtonMaxIter": __new__.__defaults__[0], "newtonTol": __new__.__defaults__[1]}  #207 (line in Coconut source)

    @staticmethod  #211 (line in Coconut source)
    def __def__() -> NewtonParam:  #212 (line in Coconut source)
        return NewtonParam()  #212 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('newtonMaxIter', 'newtonTol'))  #212 (line in Coconut source)

class _coconut_union_NewtonStep(_coconut.union_base):  #215 (line in Coconut source)
    """
    data NewtonStep = NewtonStep Double Double | NewtonBisection Double Double | NewtonRoot Double | NewtonNoBracket
    -- where a step went from and to, or what the root is between after a
    --  bisection, or the root. (NewtonMove is Haskell's constructor NewtonStep.)
    """  #220 (line in Coconut source)
    __slots__ = ()  #215 (line in Coconut source)
    if TYPE_CHECKING:  #215 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[NewtonMove], _coconut.typing.Type[NewtonBisection], _coconut.typing.Type[NewtonRoot], _coconut.typing.Type[NewtonNoBracket]], ...]]'  #215 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_NewtonStep]]'  #215 (line in Coconut source)
    else:  #215 (line in Coconut source)
        _coconut_union_variants = ('NewtonMove', 'NewtonBisection', 'NewtonRoot', 'NewtonNoBracket')  #215 (line in Coconut source)

    if TYPE_CHECKING:  #227 (line in Coconut source)
        @_coconut_tco  #227 (line in Coconut source)
        def __matchRoot__(self: NewtonStep, tolerance: Tolerance) -> Maybe[Root[float]]:  # pyright: ignore[reportGeneralTypeIssues]  #227 (line in Coconut source)

            def _coconut_case_def_exhaustiveness_check_0_2() -> None:  #227 (line in Coconut source)
                if _coconut.isinstance(self, NewtonRoot) or _coconut.isinstance(self, NewtonNoBracket) or _coconut.isinstance(self, NewtonMove) or _coconut.isinstance(self, NewtonBisection):  #227 (line in Coconut source)
                    pass  #227 (line in Coconut source)
                else:  #227 (line in Coconut source)
                    _coconut.match_must_be_total(self)  #227 (line in Coconut source)
            if _coconut.isinstance(self, NewtonRoot):  #229 (line in Coconut source)
                _coconut_case_x_0 = self.x  #229 (line in Coconut source)
                return Just(Found(_coconut_case_x_0))  #229 (line in Coconut source)
            if _coconut.isinstance(self, NewtonNoBracket):  #230 (line in Coconut source)
                return Just(NotBracketed())  #230 (line in Coconut source)
            if _coconut.isinstance(self, NewtonMove):  #231 (line in Coconut source)
                _coconut_case_x_1 = self.start  #232 (line in Coconut source)
                y = self.end  #232 (line in Coconut source)
                return (Just(Found(y)) if withinTolerance(tolerance, _coconut_case_x_1, y) else nothing)  #232 (line in Coconut source)
            if _coconut.isinstance(self, NewtonBisection):  #234 (line in Coconut source)
                a = self.low  #234 (line in Coconut source)
                b = self.high  #234 (line in Coconut source)
                return _halfway(tolerance, a, b)  #234 (line in Coconut source)


            raise _coconut.NotImplementedError  #227 (line in Coconut source)
    else:  #227 (line in Coconut source)
        @_coconut_tco  #227 (line in Coconut source)
        @_coconut_match_params('1 self, tolerance', {"tolerance": 'Tolerance', "return": 'Maybe[Root[float]]'}, classdict=_coconut.locals())  #227 (line in Coconut source)
        def __matchRoot__(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #227 (line in Coconut source)

            _coconut_match_check_5 = False  # type: _coconut.bool  #227 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #227 (line in Coconut source)
            if _coconut_match_first_arg is not _coconut_sentinel:  #227 (line in Coconut source)
                _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #227 (line in Coconut source)
            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #227 (line in Coconut source)
            _coconut_match_kwargs_store = _coconut_match_kwargs  #227 (line in Coconut source)
            if not _coconut_match_check_5:  #229 (line in Coconut source)
                if _coconut_match_args_len == 2:  #229 (line in Coconut source)
                    _coconut_match_temp_30 = _coconut_match_args[0]  #229 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_30, NewtonRoot):  #229 (line in Coconut source)
                        _coconut_match_temp_31 = _coconut_match_temp_30 if _coconut_type(_coconut_match_temp_30) is NewtonRoot and _coconut.len(_coconut_match_temp_30) == 1 else _coconut_match_data_fields(_coconut_match_temp_30, NewtonRoot, 'NewtonRoot', 1)  #229 (line in Coconut source)
                        if _coconut_match_temp_31 is not None:  #229 (line in Coconut source)
                            _coconut_match_set_name_x = _coconut_match_temp_31[0]  #229 (line in Coconut source)
                            if not _coconut_match_kwargs:  #229 (line in Coconut source)
                                _coconut_match_check_5 = True  #229 (line in Coconut source)
                if _coconut_match_check_5:  #229 (line in Coconut source)
                    x = _coconut_match_set_name_x  #229 (line in Coconut source)

                    return _coconut_tail_call_of(Just)(Found(x))  #229 (line in Coconut source)

            if not _coconut_match_check_5:  #230 (line in Coconut source)
                if _coconut_match_args_len == 2:  #230 (line in Coconut source)
                    _coconut_match_temp_32 = _coconut_match_args[0]  #230 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_32, NewtonNoBracket):  #230 (line in Coconut source)
                        _coconut_match_temp_33 = _coconut_match_temp_32 if _coconut_type(_coconut_match_temp_32) is NewtonNoBracket and _coconut.len(_coconut_match_temp_32) == 0 else _coconut_match_data_fields(_coconut_match_temp_32, NewtonNoBracket, 'NewtonNoBracket', 0)  #230 (line in Coconut source)
                        if _coconut_match_temp_33 is not None:  #230 (line in Coconut source)
                            if not _coconut_match_kwargs:  #230 (line in Coconut source)
                                _coconut_match_check_5 = True  #230 (line in Coconut source)
                if _coconut_match_check_5:  #230 (line in Coconut source)

                    return _coconut_tail_call_of(Just)(NotBracketed())  #230 (line in Coconut source)

            if not _coconut_match_check_5:  #231 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #231 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("tolerance" in _coconut_match_kwargs)):  #231 (line in Coconut source)
                    _coconut_match_temp_34 = _coconut_match_args[0]  #231 (line in Coconut source)
                    _coconut_match_temp_35 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("tolerance")  #231 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_34, NewtonMove):  #231 (line in Coconut source)
                        _coconut_match_temp_36 = _coconut_match_temp_34 if _coconut_type(_coconut_match_temp_34) is NewtonMove and _coconut.len(_coconut_match_temp_34) == 2 else _coconut_match_data_fields(_coconut_match_temp_34, NewtonMove, 'NewtonMove', 2)  #231 (line in Coconut source)
                        _coconut_match_set_name_tolerance = _coconut_match_temp_35  #231 (line in Coconut source)
                        if _coconut_match_temp_36 is not None:  #231 (line in Coconut source)
                            _coconut_match_set_name_x = _coconut_match_temp_36[0]  #231 (line in Coconut source)
                            _coconut_match_set_name_y = _coconut_match_temp_36[1]  #231 (line in Coconut source)
                            if not _coconut_match_kwargs:  #231 (line in Coconut source)
                                _coconut_match_check_5 = True  #231 (line in Coconut source)
                if _coconut_match_check_5:  #231 (line in Coconut source)
                    x = _coconut_match_set_name_x  #231 (line in Coconut source)
                    y = _coconut_match_set_name_y  #231 (line in Coconut source)
                    tolerance = _coconut_match_set_name_tolerance  #231 (line in Coconut source)

                    if withinTolerance(tolerance, x, y):  #232 (line in Coconut source)
                        return _coconut_tail_call_of(Just)(Found(y))  #232 (line in Coconut source)
                    return nothing  #232 (line in Coconut source)

            if not _coconut_match_check_5:  #234 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #234 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("tolerance" in _coconut_match_kwargs)):  #234 (line in Coconut source)
                    _coconut_match_temp_37 = _coconut_match_args[0]  #234 (line in Coconut source)
                    _coconut_match_temp_38 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("tolerance")  #234 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_37, NewtonBisection):  #234 (line in Coconut source)
                        _coconut_match_temp_39 = _coconut_match_temp_37 if _coconut_type(_coconut_match_temp_37) is NewtonBisection and _coconut.len(_coconut_match_temp_37) == 2 else _coconut_match_data_fields(_coconut_match_temp_37, NewtonBisection, 'NewtonBisection', 2)  #234 (line in Coconut source)
                        _coconut_match_set_name_tolerance = _coconut_match_temp_38  #234 (line in Coconut source)
                        if _coconut_match_temp_39 is not None:  #234 (line in Coconut source)
                            _coconut_match_set_name_a = _coconut_match_temp_39[0]  #234 (line in Coconut source)
                            _coconut_match_set_name_b = _coconut_match_temp_39[1]  #234 (line in Coconut source)
                            if not _coconut_match_kwargs:  #234 (line in Coconut source)
                                _coconut_match_check_5 = True  #234 (line in Coconut source)
                if _coconut_match_check_5:  #234 (line in Coconut source)
                    a = _coconut_match_set_name_a  #234 (line in Coconut source)
                    b = _coconut_match_set_name_b  #234 (line in Coconut source)
                    tolerance = _coconut_match_set_name_tolerance  #234 (line in Coconut source)

                    return _coconut_tail_call_of(_halfway)(tolerance, a, b)  #234 (line in Coconut source)



            if _coconut_match_check_5 is False:  #227 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def __matchRoot__', _coconut_match_args, _coconut_match_kwargs)  #227 (line in Coconut source)




    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #215 (line in Coconut source)
if not TYPE_CHECKING: _coconut_union_NewtonStep = _coconut.class_named(_coconut_py_str('NewtonStep'))(_coconut_union_NewtonStep)  #215 (line in Coconut source)
class NewtonMove(_coconut_union_NewtonStep, _coconut.NamedTuple("NewtonMove", [("start", 'float'), ("end", 'float')]), _coconut.union_variant):  #221 (line in Coconut source)
    __slots__ = ()  #221 (line in Coconut source)
    _coconut_is_data = True  #221 (line in Coconut source)
    __match_args__ = ('start', 'end')  #221 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #221 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #221 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #221 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #221 (line in Coconut source)
    def __eq__(self, other):  #221 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #221 (line in Coconut source)
    def __hash__(self):  #221 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #221 (line in Coconut source)
    if not TYPE_CHECKING:  #221 (line in Coconut source)
        start: float  #221 (line in Coconut source)
        end: float  #221 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #221 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #221 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #221 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #221 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #221 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (start, end,) = _coconut.data_field_getters(2)  #221 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #221 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('start', 'end'))  #221 (line in Coconut source)
class NewtonBisection(_coconut_union_NewtonStep, _coconut.NamedTuple("NewtonBisection", [("low", 'float'), ("high", 'float')]), _coconut.union_variant):  #222 (line in Coconut source)
    __slots__ = ()  #222 (line in Coconut source)
    _coconut_is_data = True  #222 (line in Coconut source)
    __match_args__ = ('low', 'high')  #222 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #222 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #222 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #222 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #222 (line in Coconut source)
    def __eq__(self, other):  #222 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #222 (line in Coconut source)
    def __hash__(self):  #222 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #222 (line in Coconut source)
    if not TYPE_CHECKING:  #222 (line in Coconut source)
        low: float  #222 (line in Coconut source)
        high: float  #222 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #222 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #222 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #222 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #222 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #222 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (low, high,) = _coconut.data_field_getters(2)  #222 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #222 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('low', 'high'))  #222 (line in Coconut source)
class NewtonRoot(_coconut_union_NewtonStep, _coconut.NamedTuple("NewtonRoot", [("x", 'float')]), _coconut.union_variant):  #223 (line in Coconut source)
    __slots__ = ()  #223 (line in Coconut source)
    _coconut_is_data = True  #223 (line in Coconut source)
    __match_args__ = ('x',)  #223 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #223 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #223 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #223 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #223 (line in Coconut source)
    def __eq__(self, other):  #223 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #223 (line in Coconut source)
    def __hash__(self):  #223 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #223 (line in Coconut source)
    if not TYPE_CHECKING:  #223 (line in Coconut source)
        x: float  #223 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #223 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #223 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #223 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #223 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #223 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (x,) = _coconut.data_field_getters(1)  #223 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #223 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('x',))  #223 (line in Coconut source)
class NewtonNoBracket(_coconut_union_NewtonStep, _coconut.collections.namedtuple("NewtonNoBracket", ()), _coconut.union_variant):  #224 (line in Coconut source)
    __slots__ = ()  #224 (line in Coconut source)
    _coconut_is_data = True  #224 (line in Coconut source)
    __match_args__ = ()  #224 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #224 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #224 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #224 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #224 (line in Coconut source)
    def __eq__(self, other):  #224 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #224 (line in Coconut source)
    def __hash__(self):  #224 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #224 (line in Coconut source)
    if not TYPE_CHECKING:  #224 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #224 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #224 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #224 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #224 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #224 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #224 (line in Coconut source)


if TYPE_CHECKING:  #215 (line in Coconut source)
    NewtonStep: _coconut.typing.TypeAlias = NewtonMove | NewtonBisection | NewtonRoot | NewtonNoBracket  #215 (line in Coconut source)
else:  #215 (line in Coconut source)
    _coconut_union_NewtonStep.__union_variants__ = (NewtonMove, NewtonBisection, NewtonRoot, NewtonNoBracket)  #215 (line in Coconut source)
    _coconut_union_NewtonStep.__union__ = _coconut_union_NewtonStep  #215 (line in Coconut source)
    NewtonStep = _coconut_union_NewtonStep  #215 (line in Coconut source)

@_coconut_tco  #237 (line in Coconut source)
def newtonRaphson(  #237 (line in Coconut source)
    p: NewtonParam,  #238 (line in Coconut source)
    guess: (_coconut.typing.Tuple[float, float, float]),  #239 (line in Coconut source)
    func: _coconut.typing.Callable[[float], (_coconut.typing.Tuple[float, float])]  #240 (line in Coconut source)
    ) -> Root[float]:  #241 (line in Coconut source)
    """
    newtonRaphson :: NewtonParam -> (Double, Double, Double) -> (Double -> (Double, Double)) -> Root Double
    -- a root between the first and last of three numbers, starting from the
    --  second, given a function and its derivative. It bisects where a step
    --  would go too far.
    """  #247 (line in Coconut source)
    return _coconut_tail_call_of(findRoot)(p.newtonMaxIter, p.newtonTol, newtonRaphsonIterations(guess, func))  #248 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(newtonRaphson)  #237 (line in Coconut source)


@_coconut_tco  #251 (line in Coconut source)
def newtonRaphsonIterations(  #251 (line in Coconut source)
    bracket: (_coconut.typing.Tuple[float, float, float]),  #252 (line in Coconut source)
    func: _coconut.typing.Callable[[float], (_coconut.typing.Tuple[float, float])]) -> _coconut.typing.Iterable[NewtonStep]:  #253 (line in Coconut source)
    """
    newtonRaphsonIterations :: (Double, Double, Double) -> (Double -> (Double, Double)) -> [NewtonStep]
    """  #257 (line in Coconut source)
    low, guess, high = bracket  #258 (line in Coconut source)
    f_low, f_high = func(low)[0], func(high)[0]  #259 (line in Coconut source)
    start = guess if low <= guess <= high or high <= guess <= low else (low + high) / 2  #260 (line in Coconut source)
    if f_low == 0:  #261 (line in Coconut source)
        return _coconut_lazy_list(_coconut_func() for _coconut_func in (lambda: NewtonRoot(low),))  #262 (line in Coconut source)
    elif f_high == 0:  #263 (line in Coconut source)
        return _coconut_lazy_list(_coconut_func() for _coconut_func in (lambda: NewtonRoot(high),))  #264 (line in Coconut source)
    elif f_low * f_high > 0:  #265 (line in Coconut source)
        return _coconut_lazy_list(_coconut_func() for _coconut_func in (lambda: NewtonNoBracket(),))  #266 (line in Coconut source)
    if f_low > 0:  #269 (line in Coconut source)
        return _coconut_tail_call_of(_newton_from)(func, high, start, low)  #268 (line in Coconut source)
    return _coconut_tail_call_of(_newton_from)(func, low, start, high)  #270 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(newtonRaphsonIterations)  #251 (line in Coconut source)


def _newton_from(  #274 (line in Coconut source)
    func: _coconut.typing.Callable[[float], (_coconut.typing.Tuple[float, float])],  #275 (line in Coconut source)
    a: float,  #276 (line in Coconut source)
    x: float,  #277 (line in Coconut source)
    b: float) -> _coconut.typing.Iterable[NewtonStep]:  #278 (line in Coconut source)
    """Steps from x, where func is negative at a, and positive at b."""  #280 (line in Coconut source)
    f, slope = func(x)  #281 (line in Coconut source)
    if f == 0:  #282 (line in Coconut source)
        return _coconut_lazy_list(_coconut_func() for _coconut_func in (lambda: NewtonRoot(x),))  #283 (line in Coconut source)
    new_a, new_b = (a, x) if f > 0 else (x, b)  #284 (line in Coconut source)
    y = x - f / slope if slope != 0 else _math.nan  #285 (line in Coconut source)
    if (y - a) * (y - b) < 0:  #286 (line in Coconut source)
        return _coconut_chain(_coconut_lazy_list(_coconut_func() for _coconut_func in (lambda: _coconut_lazy_list(_coconut_func() for _coconut_func in (lambda: NewtonMove(x, y),)), lambda: _newton_from(func, new_a, y, new_b))))  #287 (line in Coconut source)
    return _coconut_chain(_coconut_lazy_list(_coconut_func() for _coconut_func in (lambda: _coconut_lazy_list(_coconut_func() for _coconut_func in (lambda: NewtonBisection(new_a, new_b),)), lambda: _newton_from(  #288 (line in Coconut source)
        func, new_a, (new_a + new_b) / 2, new_b))))  #289 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_newton_from)  #274 (line in Coconut source)


__all__ = [  #293 (line in Coconut source)
    "Root",  #294 (line in Coconut source)
    "fromRoot",  #295 (line in Coconut source)
    "Tolerance",  #296 (line in Coconut source)
    "withinTolerance",  #297 (line in Coconut source)
    "matchRoot",  #298 (line in Coconut source)
    "findRoot",  #299 (line in Coconut source)
    "RiddersParam",  #300 (line in Coconut source)
    "RiddersStep",  #301 (line in Coconut source)
    "ridders",  #302 (line in Coconut source)
    "riddersIterations",  #303 (line in Coconut source)
    "NewtonParam",  #304 (line in Coconut source)
    "NewtonStep",  #305 (line in Coconut source)
    "newtonRaphson",  #306 (line in Coconut source)
    "newtonRaphsonIterations",  #307 (line in Coconut source)
    "NotBracketed",  #308 (line in Coconut source)
    "SearchFailed",  #309 (line in Coconut source)
    "Found",  #310 (line in Coconut source)
    "RelTol",  #311 (line in Coconut source)
    "AbsTol",  #312 (line in Coconut source)
    "RiddersInterval",  #313 (line in Coconut source)
    "RiddersBisect",  #314 (line in Coconut source)
    "RiddersRoot",  #315 (line in Coconut source)
    "RiddersNoBracket",  #316 (line in Coconut source)
    "NewtonMove",  #317 (line in Coconut source)
    "NewtonBisection",  #318 (line in Coconut source)
    "NewtonRoot",  #319 (line in Coconut source)
    "NewtonNoBracket"]  #320 (line in Coconut source)
