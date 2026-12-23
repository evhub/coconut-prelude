#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xd655feb9

# Compiled with Coconut version 3.4.0-post_dev35
# This file was compiled from ../../../prelude-source/Data/Either/Validation.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Data.Either.Validation (the either package): an Either that keeps every error.

    def check(name, age) = liftA2(
        Person,
        validate(["no name"], bool, name),
        validate(["too young"], (.>=18), age),
    )
    check("", 5) == Failure(["no name", "too young"])

It's an Applicative that combines errors with mappend, so it can't also be
a Monad: use andThen for a check that needs the result of another.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
import os as _coconut_os
_coconut_header_info = ('3.4.0-post_dev35', '39', True)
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
from __coconut__ import _coconut_tail_call_of, _coconut_tco, _coconut_async_yield_from, _coconut_async_gen_return, _coconut_returning_async_gen, _namedtuple_of, _coconut, _coconut_Expected, _coconut_MatchError, _coconut_SupportsAdd, _coconut_SupportsMinus, _coconut_SupportsMul, _coconut_SupportsPow, _coconut_SupportsTruediv, _coconut_SupportsFloordiv, _coconut_SupportsMod, _coconut_SupportsAnd, _coconut_SupportsXor, _coconut_SupportsOr, _coconut_SupportsLshift, _coconut_SupportsRshift, _coconut_SupportsMatmul, _coconut_SupportsInv, _coconut_SupportsLt, _coconut_SupportsLe, _coconut_SupportsGt, _coconut_SupportsGe, _coconut_iter_getitem, _coconut_base_compose, _coconut_forward_compose, _coconut_back_compose, _coconut_forward_star_compose, _coconut_back_star_compose, _coconut_forward_dubstar_compose, _coconut_back_dubstar_compose, _coconut_pipe, _coconut_star_pipe, _coconut_dubstar_pipe, _coconut_back_pipe, _coconut_back_star_pipe, _coconut_back_dubstar_pipe, _coconut_none_pipe, _coconut_none_star_pipe, _coconut_none_dubstar_pipe, _coconut_bool_and, _coconut_bool_or, _coconut_none_coalesce, _coconut_minus, _coconut_map, _coconut_partial, _coconut_lambda_partial, _coconut_builtin_partial, _coconut_left_section, _coconut_complex_partial, _coconut_get_function_match_error, _coconut_pattern_calls, _coconut_base_pattern_func, _coconut_addpattern, _coconut_sentinel, _coconut_assert, _coconut_raise, _coconut_mark_as_match, _coconut_mark_new_as_match, _coconut_match_params, _coconut_new_match_params, _coconut_gen_return, _coconut_returning_gen, _coconut_reiterable, _coconut_self_match_types, _coconut_self_match, _coconut_caught, _coconut_except_if, _coconut_is_data_type, _coconut_match_fields, _coconut_match_data_fields, _coconut_matched_fields, _coconut_tuple_getitem, _coconut_tuple_len, _coconut_all_fields, _coconut_dict_merge, _coconut_exec, _coconut_comma_op, _coconut_chain_op, _coconut_data_reduce, _coconut_arr_concat_op, _coconut_mk_anon_namedtuple, _coconut_mk_dict, _coconut_matmul, _coconut_py_str, _coconut_flatten, _coconut_multiset, _coconut_frozendict, _coconut_back_none_pipe, _coconut_back_none_star_pipe, _coconut_back_none_dubstar_pipe, _coconut_forward_none_compose, _coconut_back_none_compose, _coconut_forward_none_star_compose, _coconut_back_none_star_compose, _coconut_forward_none_dubstar_compose, _coconut_back_none_dubstar_compose, _coconut_call_or_coefficient, _coconut_in, _coconut_not_in, _coconut_attritemgetter, _coconut_if_op, _coconut_CoconutWarning, _coconut_lazy_module, _coconut_lazy_get, _coconut_type, _coconut_assert_msg, _coconut_eager_thunk, _coconut_update, _coconut_updater, _coconut_update_target, _coconut_match_signature, _coconut_implicit_lambda, _coconut_lazy_annotate_def, _coconut_lazy_annotate_namespace, _coconut_type_alias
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



if TYPE_CHECKING:  #15 (line in Coconut source)
    import typing as T  #15 (line in Coconut source)
else:  #15 (line in Coconut source)
    try:  #15 (line in Coconut source)
        T = _coconut.typing  #15 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #15 (line in Coconut source)
        raise _coconut.ImportError(_coconut.str(_coconut_imp_err))  #15 (line in Coconut source)

from prelude.base.classes import fmap  #17 (line in Coconut source)
from prelude.base.classes import mappend  #17 (line in Coconut source)
from prelude.base.classes import mempty  #17 (line in Coconut source)
from prelude.base.classes import pure  #17 (line in Coconut source)
from prelude.base.types import Either  #18 (line in Coconut source)
from prelude.base.types import Left  #18 (line in Coconut source)
from prelude.base.types import Right  #18 (line in Coconut source)
from prelude.Control.Lens.Iso import iso  #19 (line in Coconut source)
from prelude.Control.Lens.Prism import prism  #20 (line in Coconut source)
from prelude.Control.Lens.Type import Iso  #21 (line in Coconut source)
from prelude.Control.Lens.Type import Prism  #21 (line in Coconut source)
from prelude.util import deriving  #22 (line in Coconut source)


_coconut_typevar_E_0 = _coconut.typing.TypeVar("_coconut_typevar_E_0", infer_variance=True)  #25 (line in Coconut source)
_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #25 (line in Coconut source)
_coconut_typevar_B_0 = _coconut.typing.TypeVar("_coconut_typevar_B_0", infer_variance=True)  #34 (line in Coconut source)
_coconut_typevar_B_1 = _coconut.typing.TypeVar("_coconut_typevar_B_1", infer_variance=True)  #36 (line in Coconut source)
_coconut_typevar_E2_0 = _coconut.typing.TypeVar("_coconut_typevar_E2_0", infer_variance=True)  #59 (line in Coconut source)
_coconut_typevar_B_2 = _coconut.typing.TypeVar("_coconut_typevar_B_2", infer_variance=True)  #59 (line in Coconut source)
if TYPE_CHECKING: _coconut_union_type_Validation: 'Validation[_coconut.typing.Any, _coconut.typing.Any]'  #25 (line in Coconut source)
class _coconut_union_Validation(_coconut.union_base, _coconut.typing.Generic[_coconut_typevar_E_0, _coconut_typevar_A_0]):  #25 (line in Coconut source)
    """
    data Validation e a = Failure e | Success a
    """  #28 (line in Coconut source)
    __slots__ = ()  #25 (line in Coconut source)
    if TYPE_CHECKING:  #25 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Type[_coconut_union_Validation[_coconut.typing.Any, _coconut.typing.Any]], ...]]'  #25 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_Validation[_coconut.typing.Any, _coconut.typing.Any]]]'  #25 (line in Coconut source)
    else:  #25 (line in Coconut source)
        _coconut_union_variants = ('Failure', 'Success')  #25 (line in Coconut source)

    @staticmethod  #33 (line in Coconut source)
    def __pure__(x: _coconut_typevar_B_0) -> Validation[T.Any, _coconut_typevar_B_0]:  #34 (line in Coconut source)
        return Success(x)  #34 (line in Coconut source)


    if TYPE_CHECKING:  #36 (line in Coconut source)
        def __fmap__(self: _coconut.typing.Union[Failure[_coconut_typevar_E_0, _coconut_typevar_A_0], Success[_coconut_typevar_E_0, _coconut_typevar_A_0]], func: _coconut.typing.Callable[[_coconut_typevar_A_0], _coconut_typevar_B_1]) -> Validation[_coconut_typevar_E_0, _coconut_typevar_B_1]:  # pyright: ignore[reportGeneralTypeIssues]  #36 (line in Coconut source)

            return _coconut.typing.cast(_coconut.typing.Any, ...)  #36 (line in Coconut source)
        def _coconut_case_def_exhaustiveness_check_0_0(self: _coconut.typing.Union[Failure[_coconut_typevar_E_0, _coconut_typevar_A_0], Success[_coconut_typevar_E_0, _coconut_typevar_A_0]], func: _coconut.typing.Callable[[_coconut_typevar_A_0], _coconut_typevar_B_1]) -> None:  # pyright: ignore[reportGeneralTypeIssues]  #36 (line in Coconut source)
            if _coconut.isinstance(self, Success) or _coconut.isinstance(self, Failure):  #36 (line in Coconut source)
                pass  #36 (line in Coconut source)
            else:  #36 (line in Coconut source)
                _coconut.match_must_be_total(self)  #36 (line in Coconut source)

    else:  #36 (line in Coconut source)
        @_coconut_match_params('1 self, func')  #36 (line in Coconut source)
        def __fmap__(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #36 (line in Coconut source)

            _coconut_match_check_0 = False  # type: _coconut.bool  #36 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #36 (line in Coconut source)
            if _coconut_match_first_arg is not _coconut_sentinel:  #36 (line in Coconut source)
                _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #36 (line in Coconut source)
            if TYPE_CHECKING:  #36 (line in Coconut source)
                _coconut_match_args_orig = _coconut_match_args  #36 (line in Coconut source)
            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #36 (line in Coconut source)
            _coconut_match_kwargs_store = _coconut_match_kwargs  #36 (line in Coconut source)
            if not _coconut_match_check_0:  #38 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #38 (line in Coconut source)
                if TYPE_CHECKING:  #38 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_sentinel  #38 (line in Coconut source)
                    _coconut_match_set_name_func = _coconut_sentinel  #38 (line in Coconut source)
                    x = _coconut_sentinel  #38 (line in Coconut source)
                    func = _coconut_sentinel  #38 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("func" in _coconut_match_kwargs)):  #38 (line in Coconut source)
                    _coconut_match_temp_0 = _coconut_match_args[0]  #38 (line in Coconut source)
                    _coconut_match_temp_1 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("func")  #38 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_0, Success):  #38 (line in Coconut source)
                        _coconut_match_temp_2 = _coconut_match_temp_0 if _coconut_type(_coconut_match_temp_0) is Success and _coconut.len(_coconut_match_temp_0) == 1 else _coconut_match_data_fields(_coconut_match_temp_0, Success, 'Success', 1)  #38 (line in Coconut source)
                        _coconut_match_set_name_func = _coconut_match_temp_1  #38 (line in Coconut source)
                        if _coconut_match_temp_2 is not None:  #38 (line in Coconut source)
                            _coconut_match_set_name_x = _coconut_match_temp_2[0]  #38 (line in Coconut source)
                            if not _coconut_match_kwargs:  #38 (line in Coconut source)
                                _coconut_match_check_0 = True  #38 (line in Coconut source)
                if _coconut_match_check_0:  #38 (line in Coconut source)
                    x = _coconut_match_set_name_x  #38 (line in Coconut source)
                    func = _coconut_match_set_name_func  #38 (line in Coconut source)

                    return Success(func(x))  #38 (line in Coconut source)

            if not _coconut_match_check_0:  #39 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #39 (line in Coconut source)
                if TYPE_CHECKING:  #39 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #39 (line in Coconut source)
                    _coconut_match_set_name_e = _coconut_sentinel  #39 (line in Coconut source)
                    e = _coconut_sentinel  #39 (line in Coconut source)
                if _coconut_match_args_len == 2:  #39 (line in Coconut source)
                    _coconut_match_temp_3 = _coconut_match_args[0]  #39 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_3, Failure):  #39 (line in Coconut source)
                        _coconut_match_temp_4 = _coconut_match_temp_3 if _coconut_type(_coconut_match_temp_3) is Failure and _coconut.len(_coconut_match_temp_3) == 1 else _coconut_match_data_fields(_coconut_match_temp_3, Failure, 'Failure', 1)  #39 (line in Coconut source)
                        if _coconut_match_temp_4 is not None:  #39 (line in Coconut source)
                            _coconut_match_set_name_e = _coconut_match_temp_4[0]  #39 (line in Coconut source)
                            if not _coconut_match_kwargs:  #39 (line in Coconut source)
                                _coconut_match_check_0 = True  #39 (line in Coconut source)
                if _coconut_match_check_0:  #39 (line in Coconut source)
                    e = _coconut_match_set_name_e  #39 (line in Coconut source)

                    return Failure(e)  #39 (line in Coconut source)


            if _coconut_match_check_0 is False:  #36 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def __fmap__[B]:', _coconut_match_args, _coconut_match_kwargs)  #36 (line in Coconut source)




    if TYPE_CHECKING:  #41 (line in Coconut source)
        def __ap__(self: _coconut.typing.Union[Failure[_coconut_typevar_E_0, _coconut_typevar_A_0], Success[_coconut_typevar_E_0, _coconut_typevar_A_0]], other: Validation[_coconut_typevar_E_0, T.Any]) -> Validation[_coconut_typevar_E_0, T.Any]:  # pyright: ignore[reportGeneralTypeIssues]  #41 (line in Coconut source)

            return _coconut.typing.cast(_coconut.typing.Any, ...)  #41 (line in Coconut source)
        def _coconut_case_def_exhaustiveness_check_0_1(self: _coconut.typing.Union[Failure[_coconut_typevar_E_0, _coconut_typevar_A_0], Success[_coconut_typevar_E_0, _coconut_typevar_A_0]], other: Validation[_coconut_typevar_E_0, T.Any]) -> None:  # pyright: ignore[reportGeneralTypeIssues]  #41 (line in Coconut source)
            if _coconut.isinstance(self, Failure):  #41 (line in Coconut source)
                pass  #41 (line in Coconut source)
            elif _coconut.isinstance(self, Success):  #41 (line in Coconut source)
                _coconut.match_unhandled(self)  #41 (line in Coconut source)
                if _coconut.isinstance(other, Failure) or _coconut.isinstance(other, Success):  #41 (line in Coconut source)
                    pass  #41 (line in Coconut source)
                else:  #41 (line in Coconut source)
                    _coconut.match_must_be_total(other)  #41 (line in Coconut source)
            else:  #41 (line in Coconut source)
                _coconut.match_unhandled(self)  #41 (line in Coconut source)
                if _coconut.isinstance(other, Failure):  #41 (line in Coconut source)
                    pass  #41 (line in Coconut source)
                else:  #41 (line in Coconut source)
                    _coconut.match_must_be_total(other)  #41 (line in Coconut source)

    else:  #41 (line in Coconut source)
        @_coconut_match_params('2 self, other', {"other": 'Validation[_coconut_typevar_E_0, T.Any]', "return": 'Validation[_coconut_typevar_E_0, T.Any]'}, classdict=_coconut.locals())  #41 (line in Coconut source)
        def __ap__(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #41 (line in Coconut source)

            _coconut_match_check_1 = False  # type: _coconut.bool  #41 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #41 (line in Coconut source)
            if _coconut_match_first_arg is not _coconut_sentinel:  #41 (line in Coconut source)
                _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #41 (line in Coconut source)
            if TYPE_CHECKING:  #41 (line in Coconut source)
                _coconut_match_args_orig = _coconut_match_args  #41 (line in Coconut source)
            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #41 (line in Coconut source)
            if not _coconut_match_check_1:  #43 (line in Coconut source)
                if TYPE_CHECKING:  #43 (line in Coconut source)
                    _coconut_match_set_name_e1 = _coconut_sentinel  #43 (line in Coconut source)
                    _coconut_match_set_name_e2 = _coconut_sentinel  #43 (line in Coconut source)
                    e1 = _coconut_sentinel  #43 (line in Coconut source)
                    e2 = _coconut_sentinel  #43 (line in Coconut source)
                if _coconut_match_args_len == 2:  #43 (line in Coconut source)
                    _coconut_match_temp_5 = _coconut_match_args[0]  #43 (line in Coconut source)
                    _coconut_match_temp_6 = _coconut_match_args[1]  #43 (line in Coconut source)
                    if (_coconut.isinstance(_coconut_match_temp_5, Failure)) and (_coconut.isinstance(_coconut_match_temp_6, Failure)):  #43 (line in Coconut source)
                        _coconut_match_temp_7 = _coconut_match_temp_5 if _coconut_type(_coconut_match_temp_5) is Failure and _coconut.len(_coconut_match_temp_5) == 1 else _coconut_match_data_fields(_coconut_match_temp_5, Failure, 'Failure', 1)  #43 (line in Coconut source)
                        _coconut_match_temp_8 = _coconut_match_temp_6 if _coconut_type(_coconut_match_temp_6) is Failure and _coconut.len(_coconut_match_temp_6) == 1 else _coconut_match_data_fields(_coconut_match_temp_6, Failure, 'Failure', 1)  #43 (line in Coconut source)
                        if (_coconut_match_temp_7 is not None) and (_coconut_match_temp_8 is not None):  #43 (line in Coconut source)
                            _coconut_match_set_name_e1 = _coconut_match_temp_7[0]  #43 (line in Coconut source)
                            _coconut_match_set_name_e2 = _coconut_match_temp_8[0]  #43 (line in Coconut source)
                            if not _coconut_match_kwargs:  #43 (line in Coconut source)
                                _coconut_match_check_1 = True  #43 (line in Coconut source)
                if _coconut_match_check_1:  #43 (line in Coconut source)
                    e1 = _coconut_match_set_name_e1  #43 (line in Coconut source)
                    e2 = _coconut_match_set_name_e2  #43 (line in Coconut source)

                    return Failure((mappend)(e1, e2))  #43 (line in Coconut source)

            if not _coconut_match_check_1:  #44 (line in Coconut source)
                if TYPE_CHECKING:  #44 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #44 (line in Coconut source)
                    _coconut_match_set_name_e = _coconut_sentinel  #44 (line in Coconut source)
                    e = _coconut_sentinel  #44 (line in Coconut source)
                if _coconut_match_args_len == 2:  #44 (line in Coconut source)
                    _coconut_match_temp_9 = _coconut_match_args[0]  #44 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_9, Failure):  #44 (line in Coconut source)
                        _coconut_match_temp_10 = _coconut_match_temp_9 if _coconut_type(_coconut_match_temp_9) is Failure and _coconut.len(_coconut_match_temp_9) == 1 else _coconut_match_data_fields(_coconut_match_temp_9, Failure, 'Failure', 1)  #44 (line in Coconut source)
                        if _coconut_match_temp_10 is not None:  #44 (line in Coconut source)
                            _coconut_match_set_name_e = _coconut_match_temp_10[0]  #44 (line in Coconut source)
                            if not _coconut_match_kwargs:  #44 (line in Coconut source)
                                _coconut_match_check_1 = True  #44 (line in Coconut source)
                if _coconut_match_check_1:  #44 (line in Coconut source)
                    e = _coconut_match_set_name_e  #44 (line in Coconut source)

                    return Failure(e)  #44 (line in Coconut source)

            if not _coconut_match_check_1:  #45 (line in Coconut source)
                if TYPE_CHECKING:  #45 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #45 (line in Coconut source)
                    _coconut_match_set_name_e = _coconut_sentinel  #45 (line in Coconut source)
                    e = _coconut_sentinel  #45 (line in Coconut source)
                if _coconut_match_args_len == 2:  #45 (line in Coconut source)
                    _coconut_match_temp_11 = _coconut_match_args[1]  #45 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_11, Failure):  #45 (line in Coconut source)
                        _coconut_match_temp_12 = _coconut_match_temp_11 if _coconut_type(_coconut_match_temp_11) is Failure and _coconut.len(_coconut_match_temp_11) == 1 else _coconut_match_data_fields(_coconut_match_temp_11, Failure, 'Failure', 1)  #45 (line in Coconut source)
                        if _coconut_match_temp_12 is not None:  #45 (line in Coconut source)
                            _coconut_match_set_name_e = _coconut_match_temp_12[0]  #45 (line in Coconut source)
                            if not _coconut_match_kwargs:  #45 (line in Coconut source)
                                _coconut_match_check_1 = True  #45 (line in Coconut source)
                if _coconut_match_check_1:  #45 (line in Coconut source)
                    e = _coconut_match_set_name_e  #45 (line in Coconut source)

                    return Failure(e)  #45 (line in Coconut source)

            if not _coconut_match_check_1:  #46 (line in Coconut source)
                if TYPE_CHECKING:  #46 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #46 (line in Coconut source)
                    _coconut_match_set_name_f = _coconut_sentinel  #46 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_sentinel  #46 (line in Coconut source)
                    f = _coconut_sentinel  #46 (line in Coconut source)
                    x = _coconut_sentinel  #46 (line in Coconut source)
                if _coconut_match_args_len == 2:  #46 (line in Coconut source)
                    _coconut_match_temp_13 = _coconut_match_args[0]  #46 (line in Coconut source)
                    _coconut_match_temp_14 = _coconut_match_args[1]  #46 (line in Coconut source)
                    if (_coconut.isinstance(_coconut_match_temp_13, Success)) and (_coconut.isinstance(_coconut_match_temp_14, Success)):  #46 (line in Coconut source)
                        _coconut_match_temp_15 = _coconut_match_temp_13 if _coconut_type(_coconut_match_temp_13) is Success and _coconut.len(_coconut_match_temp_13) == 1 else _coconut_match_data_fields(_coconut_match_temp_13, Success, 'Success', 1)  #46 (line in Coconut source)
                        _coconut_match_temp_16 = _coconut_match_temp_14 if _coconut_type(_coconut_match_temp_14) is Success and _coconut.len(_coconut_match_temp_14) == 1 else _coconut_match_data_fields(_coconut_match_temp_14, Success, 'Success', 1)  #46 (line in Coconut source)
                        if (_coconut_match_temp_15 is not None) and (_coconut_match_temp_16 is not None):  #46 (line in Coconut source)
                            _coconut_match_set_name_f = _coconut_match_temp_15[0]  #46 (line in Coconut source)
                            _coconut_match_set_name_x = _coconut_match_temp_16[0]  #46 (line in Coconut source)
                            if not _coconut_match_kwargs:  #46 (line in Coconut source)
                                _coconut_match_check_1 = True  #46 (line in Coconut source)
                if _coconut_match_check_1:  #46 (line in Coconut source)
                    f = _coconut_match_set_name_f  #46 (line in Coconut source)
                    x = _coconut_match_set_name_x  #46 (line in Coconut source)

                    return Success(T.cast(T.Any, f)(x))  #46 (line in Coconut source)


            if _coconut_match_check_1 is False:  #41 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def __ap__:', _coconut_match_args, _coconut_match_kwargs)  #41 (line in Coconut source)




    if TYPE_CHECKING:  #48 (line in Coconut source)
        def __alt__(self: _coconut.typing.Union[Failure[_coconut_typevar_E_0, _coconut_typevar_A_0], Success[_coconut_typevar_E_0, _coconut_typevar_A_0]], other: Validation[_coconut_typevar_E_0, _coconut_typevar_A_0]) -> Validation[_coconut_typevar_E_0, _coconut_typevar_A_0]:  # pyright: ignore[reportGeneralTypeIssues]  #48 (line in Coconut source)

            return _coconut.typing.cast(_coconut.typing.Any, ...)  #48 (line in Coconut source)
    else:  #48 (line in Coconut source)
        @_coconut_match_params('1 self, other', {"other": 'Validation[_coconut_typevar_E_0, _coconut_typevar_A_0]', "return": 'Validation[_coconut_typevar_E_0, _coconut_typevar_A_0]'}, classdict=_coconut.locals())  #48 (line in Coconut source)
        def __alt__(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #48 (line in Coconut source)

            _coconut_match_check_2 = False  # type: _coconut.bool  #48 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #48 (line in Coconut source)
            if _coconut_match_first_arg is not _coconut_sentinel:  #48 (line in Coconut source)
                _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #48 (line in Coconut source)
            if TYPE_CHECKING:  #48 (line in Coconut source)
                _coconut_match_args_orig = _coconut_match_args  #48 (line in Coconut source)
            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #48 (line in Coconut source)
            _coconut_match_kwargs_store = _coconut_match_kwargs  #48 (line in Coconut source)
            if not _coconut_match_check_2:  #50 (line in Coconut source)
                if TYPE_CHECKING:  #50 (line in Coconut source)
                    _coconut_match_set_name_e1 = _coconut_sentinel  #50 (line in Coconut source)
                    _coconut_match_set_name_e2 = _coconut_sentinel  #50 (line in Coconut source)
                    e1 = _coconut_sentinel  #50 (line in Coconut source)
                    e2 = _coconut_sentinel  #50 (line in Coconut source)
                if _coconut_match_args_len == 2:  #50 (line in Coconut source)
                    _coconut_match_temp_17 = _coconut_match_args[0]  #50 (line in Coconut source)
                    _coconut_match_temp_18 = _coconut_match_args[1]  #50 (line in Coconut source)
                    if (_coconut.isinstance(_coconut_match_temp_17, Failure)) and (_coconut.isinstance(_coconut_match_temp_18, Failure)):  #50 (line in Coconut source)
                        _coconut_match_temp_19 = _coconut_match_temp_17 if _coconut_type(_coconut_match_temp_17) is Failure and _coconut.len(_coconut_match_temp_17) == 1 else _coconut_match_data_fields(_coconut_match_temp_17, Failure, 'Failure', 1)  #50 (line in Coconut source)
                        _coconut_match_temp_20 = _coconut_match_temp_18 if _coconut_type(_coconut_match_temp_18) is Failure and _coconut.len(_coconut_match_temp_18) == 1 else _coconut_match_data_fields(_coconut_match_temp_18, Failure, 'Failure', 1)  #50 (line in Coconut source)
                        if (_coconut_match_temp_19 is not None) and (_coconut_match_temp_20 is not None):  #50 (line in Coconut source)
                            _coconut_match_set_name_e1 = _coconut_match_temp_19[0]  #50 (line in Coconut source)
                            _coconut_match_set_name_e2 = _coconut_match_temp_20[0]  #50 (line in Coconut source)
                            if not _coconut_match_kwargs:  #50 (line in Coconut source)
                                _coconut_match_check_2 = True  #50 (line in Coconut source)
                if _coconut_match_check_2:  #50 (line in Coconut source)
                    e1 = _coconut_match_set_name_e1  #50 (line in Coconut source)
                    e2 = _coconut_match_set_name_e2  #50 (line in Coconut source)

                    return Failure((mappend)(e1, e2))  #50 (line in Coconut source)

            if not _coconut_match_check_2:  #51 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #51 (line in Coconut source)
                if TYPE_CHECKING:  #51 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #51 (line in Coconut source)
                    _coconut_match_set_name_other = _coconut_sentinel  #51 (line in Coconut source)
                    other = _coconut_sentinel  #51 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("other" in _coconut_match_kwargs)):  #51 (line in Coconut source)
                    _coconut_match_temp_21 = _coconut_match_args[0]  #51 (line in Coconut source)
                    _coconut_match_temp_22 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("other")  #51 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_21, Failure):  #51 (line in Coconut source)
                        _coconut_match_temp_23 = _coconut_match_temp_21 if _coconut_type(_coconut_match_temp_21) is Failure and _coconut.len(_coconut_match_temp_21) == 1 else _coconut_match_data_fields(_coconut_match_temp_21, Failure, 'Failure', 1)  #51 (line in Coconut source)
                        _coconut_match_set_name_other = _coconut_match_temp_22  #51 (line in Coconut source)
                        if _coconut_match_temp_23 is not None:  #51 (line in Coconut source)
                            if not _coconut_match_kwargs:  #51 (line in Coconut source)
                                _coconut_match_check_2 = True  #51 (line in Coconut source)
                if _coconut_match_check_2:  #51 (line in Coconut source)
                    other = _coconut_match_set_name_other  #51 (line in Coconut source)

                    return other  #51 (line in Coconut source)

            if not _coconut_match_check_2:  #52 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #52 (line in Coconut source)
                if TYPE_CHECKING:  #52 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #52 (line in Coconut source)
                    _coconut_match_set_name_v = _coconut_sentinel  #52 (line in Coconut source)
                    v = _coconut_sentinel  #52 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("v" not in _coconut_match_kwargs):  #52 (line in Coconut source)
                    _coconut_match_set_name_v = _coconut_match_args[0]  #52 (line in Coconut source)
                    if not _coconut_match_kwargs:  #52 (line in Coconut source)
                        _coconut_match_check_2 = True  #52 (line in Coconut source)
                if _coconut_match_check_2:  #52 (line in Coconut source)
                    v = _coconut_match_set_name_v  #52 (line in Coconut source)

                    return v  #52 (line in Coconut source)


            if _coconut_match_check_2 is False:  #48 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def __alt__:', _coconut_match_args, _coconut_match_kwargs)  #48 (line in Coconut source)




    @_coconut_tco  #54 (line in Coconut source)
    def __mappend__(self: _coconut.typing.Union[Failure[_coconut_typevar_E_0, _coconut_typevar_A_0], Success[_coconut_typevar_E_0, _coconut_typevar_A_0]], other: Validation[_coconut_typevar_E_0, _coconut_typevar_A_0]) -> Validation[_coconut_typevar_E_0, _coconut_typevar_A_0]:  # pyright: ignore[reportGeneralTypeIssues]  #54 (line in Coconut source)
        return _coconut_tail_call_of(self.__alt__)(other)  #54 (line in Coconut source)


    @staticmethod  #56 (line in Coconut source)
    def __mempty__() -> Validation[T.Any, T.Any]:  #57 (line in Coconut source)
        return Failure(mempty)  #57 (line in Coconut source)


    if TYPE_CHECKING:  #59 (line in Coconut source)
        def __bimap__(self: _coconut.typing.Union[Failure[_coconut_typevar_E_0, _coconut_typevar_A_0], Success[_coconut_typevar_E_0, _coconut_typevar_A_0]], f: _coconut.typing.Callable[[_coconut_typevar_E_0], _coconut_typevar_E2_0], g: _coconut.typing.Callable[[_coconut_typevar_A_0], _coconut_typevar_B_2]) -> Validation[_coconut_typevar_E2_0, _coconut_typevar_B_2]:  # pyright: ignore[reportGeneralTypeIssues]  #59 (line in Coconut source)

            return _coconut.typing.cast(_coconut.typing.Any, ...)  #59 (line in Coconut source)
        def _coconut_case_def_exhaustiveness_check_0_2(self: _coconut.typing.Union[Failure[_coconut_typevar_E_0, _coconut_typevar_A_0], Success[_coconut_typevar_E_0, _coconut_typevar_A_0]], f: _coconut.typing.Callable[[_coconut_typevar_E_0], _coconut_typevar_E2_0], g: _coconut.typing.Callable[[_coconut_typevar_A_0], _coconut_typevar_B_2]) -> None:  # pyright: ignore[reportGeneralTypeIssues]  #59 (line in Coconut source)
            if _coconut.isinstance(self, Failure) or _coconut.isinstance(self, Success):  #59 (line in Coconut source)
                pass  #59 (line in Coconut source)
            else:  #59 (line in Coconut source)
                _coconut.match_must_be_total(self)  #59 (line in Coconut source)

    else:  #59 (line in Coconut source)
        @_coconut_match_params('1 self, f, g')  #59 (line in Coconut source)
        def __bimap__(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #59 (line in Coconut source)

            _coconut_match_check_3 = False  # type: _coconut.bool  #59 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #59 (line in Coconut source)
            if _coconut_match_first_arg is not _coconut_sentinel:  #59 (line in Coconut source)
                _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #59 (line in Coconut source)
            if TYPE_CHECKING:  #59 (line in Coconut source)
                _coconut_match_args_orig = _coconut_match_args  #59 (line in Coconut source)
            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #59 (line in Coconut source)
            if not _coconut_match_check_3:  #61 (line in Coconut source)
                if TYPE_CHECKING:  #61 (line in Coconut source)
                    _coconut_match_set_name_e = _coconut_sentinel  #61 (line in Coconut source)
                    _coconut_match_set_name_f = _coconut_sentinel  #61 (line in Coconut source)
                    e = _coconut_sentinel  #61 (line in Coconut source)
                    f = _coconut_sentinel  #61 (line in Coconut source)
                if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("f" not in _coconut_match_kwargs):  #61 (line in Coconut source)
                    _coconut_match_temp_24 = _coconut_match_args[0]  #61 (line in Coconut source)
                    _coconut_match_set_name_f = _coconut_match_args[1]  #61 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_24, Failure):  #61 (line in Coconut source)
                        _coconut_match_temp_25 = _coconut_match_temp_24 if _coconut_type(_coconut_match_temp_24) is Failure and _coconut.len(_coconut_match_temp_24) == 1 else _coconut_match_data_fields(_coconut_match_temp_24, Failure, 'Failure', 1)  #61 (line in Coconut source)
                        if _coconut_match_temp_25 is not None:  #61 (line in Coconut source)
                            _coconut_match_set_name_e = _coconut_match_temp_25[0]  #61 (line in Coconut source)
                            if not _coconut_match_kwargs:  #61 (line in Coconut source)
                                _coconut_match_check_3 = True  #61 (line in Coconut source)
                if _coconut_match_check_3:  #61 (line in Coconut source)
                    e = _coconut_match_set_name_e  #61 (line in Coconut source)
                    f = _coconut_match_set_name_f  #61 (line in Coconut source)

                    return Failure(f(e))  #61 (line in Coconut source)

            if not _coconut_match_check_3:  #62 (line in Coconut source)
                if TYPE_CHECKING:  #62 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #62 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_sentinel  #62 (line in Coconut source)
                    _coconut_match_set_name_g = _coconut_sentinel  #62 (line in Coconut source)
                    x = _coconut_sentinel  #62 (line in Coconut source)
                    g = _coconut_sentinel  #62 (line in Coconut source)
                if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 2) != ("g" in _coconut_match_kwargs)):  #62 (line in Coconut source)
                    _coconut_match_temp_26 = _coconut_match_args[0]  #62 (line in Coconut source)
                    _coconut_match_temp_27 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("g")  #62 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_26, Success):  #62 (line in Coconut source)
                        _coconut_match_temp_28 = _coconut_match_temp_26 if _coconut_type(_coconut_match_temp_26) is Success and _coconut.len(_coconut_match_temp_26) == 1 else _coconut_match_data_fields(_coconut_match_temp_26, Success, 'Success', 1)  #62 (line in Coconut source)
                        _coconut_match_set_name_g = _coconut_match_temp_27  #62 (line in Coconut source)
                        if _coconut_match_temp_28 is not None:  #62 (line in Coconut source)
                            _coconut_match_set_name_x = _coconut_match_temp_28[0]  #62 (line in Coconut source)
                            if not _coconut_match_kwargs:  #62 (line in Coconut source)
                                _coconut_match_check_3 = True  #62 (line in Coconut source)
                if _coconut_match_check_3:  #62 (line in Coconut source)
                    x = _coconut_match_set_name_x  #62 (line in Coconut source)
                    g = _coconut_match_set_name_g  #62 (line in Coconut source)

                    return Success(g(x))  #62 (line in Coconut source)


            if _coconut_match_check_3 is False:  #59 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def __bimap__[E2, B]:', _coconut_match_args, _coconut_match_kwargs)  #59 (line in Coconut source)




    if TYPE_CHECKING:  #64 (line in Coconut source)
        def __toList__(self: _coconut.typing.Union[Failure[_coconut_typevar_E_0, _coconut_typevar_A_0], Success[_coconut_typevar_E_0, _coconut_typevar_A_0]]) -> _coconut.typing.Sequence[_coconut_typevar_A_0]:  # pyright: ignore[reportGeneralTypeIssues]  #64 (line in Coconut source)

            return _coconut.typing.cast(_coconut.typing.Any, ...)  #64 (line in Coconut source)
        def _coconut_case_def_exhaustiveness_check_0_3(self: _coconut.typing.Union[Failure[_coconut_typevar_E_0, _coconut_typevar_A_0], Success[_coconut_typevar_E_0, _coconut_typevar_A_0]]) -> None:  # pyright: ignore[reportGeneralTypeIssues]  #64 (line in Coconut source)
            if _coconut.isinstance(self, Success) or _coconut.isinstance(self, Failure):  #64 (line in Coconut source)
                pass  #64 (line in Coconut source)
            else:  #64 (line in Coconut source)
                _coconut.match_must_be_total(self)  #64 (line in Coconut source)

    else:  #64 (line in Coconut source)
        @_coconut_match_params('1 self', {"return": '_coconut.typing.Sequence[_coconut_typevar_A_0]'}, classdict=_coconut.locals())  #64 (line in Coconut source)
        def __toList__(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #64 (line in Coconut source)

            _coconut_match_check_4 = False  # type: _coconut.bool  #64 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #64 (line in Coconut source)
            if _coconut_match_first_arg is not _coconut_sentinel:  #64 (line in Coconut source)
                _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #64 (line in Coconut source)
            if TYPE_CHECKING:  #64 (line in Coconut source)
                _coconut_match_args_orig = _coconut_match_args  #64 (line in Coconut source)
            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #64 (line in Coconut source)
            if not _coconut_match_check_4:  #66 (line in Coconut source)
                if TYPE_CHECKING:  #66 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_sentinel  #66 (line in Coconut source)
                    x = _coconut_sentinel  #66 (line in Coconut source)
                if _coconut_match_args_len == 1:  #66 (line in Coconut source)
                    _coconut_match_temp_29 = _coconut_match_args[0]  #66 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_29, Success):  #66 (line in Coconut source)
                        _coconut_match_temp_30 = _coconut_match_temp_29 if _coconut_type(_coconut_match_temp_29) is Success and _coconut.len(_coconut_match_temp_29) == 1 else _coconut_match_data_fields(_coconut_match_temp_29, Success, 'Success', 1)  #66 (line in Coconut source)
                        if _coconut_match_temp_30 is not None:  #66 (line in Coconut source)
                            _coconut_match_set_name_x = _coconut_match_temp_30[0]  #66 (line in Coconut source)
                            if not _coconut_match_kwargs:  #66 (line in Coconut source)
                                _coconut_match_check_4 = True  #66 (line in Coconut source)
                if _coconut_match_check_4:  #66 (line in Coconut source)
                    x = _coconut_match_set_name_x  #66 (line in Coconut source)

                    return [x,]  #66 (line in Coconut source)

            if not _coconut_match_check_4:  #67 (line in Coconut source)
                if TYPE_CHECKING:  #67 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #67 (line in Coconut source)
                if _coconut_match_args_len == 1:  #67 (line in Coconut source)
                    _coconut_match_temp_31 = _coconut_match_args[0]  #67 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_31, Failure):  #67 (line in Coconut source)
                        _coconut_match_temp_32 = _coconut_match_temp_31 if _coconut_type(_coconut_match_temp_31) is Failure and _coconut.len(_coconut_match_temp_31) == 1 else _coconut_match_data_fields(_coconut_match_temp_31, Failure, 'Failure', 1)  #67 (line in Coconut source)
                        if _coconut_match_temp_32 is not None:  #67 (line in Coconut source)
                            if not _coconut_match_kwargs:  #67 (line in Coconut source)
                                _coconut_match_check_4 = True  #67 (line in Coconut source)
                if _coconut_match_check_4:  #67 (line in Coconut source)

                    return []  #67 (line in Coconut source)


            if _coconut_match_check_4 is False:  #64 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def __toList__:', _coconut_match_args, _coconut_match_kwargs)  #64 (line in Coconut source)




    if TYPE_CHECKING:  #69 (line in Coconut source)
        @_coconut_tco  #69 (line in Coconut source)
        def __traverse__(self: _coconut.typing.Union[Failure[_coconut_typevar_E_0, _coconut_typevar_A_0], Success[_coconut_typevar_E_0, _coconut_typevar_A_0]], func: _coconut.typing.Callable[[T.Any], T.Any]) -> T.Any:  # pyright: ignore[reportGeneralTypeIssues]  #69 (line in Coconut source)

            return _coconut.typing.cast(_coconut.typing.Any, ...)  #69 (line in Coconut source)
    else:  #69 (line in Coconut source)
        @_coconut_tco  #69 (line in Coconut source)
        @_coconut_match_params('1 self, func', {"func": '_coconut.typing.Callable[[T.Any], T.Any]', "return": 'T.Any'}, classdict=_coconut.locals())  #70 (line in Coconut source)
        def __traverse__(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #69 (line in Coconut source)

            _coconut_match_check_5 = False  # type: _coconut.bool  #69 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #69 (line in Coconut source)
            if _coconut_match_first_arg is not _coconut_sentinel:  #69 (line in Coconut source)
                _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #69 (line in Coconut source)
            if TYPE_CHECKING:  #69 (line in Coconut source)
                _coconut_match_args_orig = _coconut_match_args  #69 (line in Coconut source)
            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #69 (line in Coconut source)
            _coconut_match_kwargs_store = _coconut_match_kwargs  #69 (line in Coconut source)
            if not _coconut_match_check_5:  #71 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #71 (line in Coconut source)
                if TYPE_CHECKING:  #71 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_sentinel  #71 (line in Coconut source)
                    _coconut_match_set_name_func = _coconut_sentinel  #71 (line in Coconut source)
                    x = _coconut_sentinel  #71 (line in Coconut source)
                    func = _coconut_sentinel  #71 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("func" in _coconut_match_kwargs)):  #71 (line in Coconut source)
                    _coconut_match_temp_33 = _coconut_match_args[0]  #71 (line in Coconut source)
                    _coconut_match_temp_34 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("func")  #71 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_33, Success):  #71 (line in Coconut source)
                        _coconut_match_temp_35 = _coconut_match_temp_33 if _coconut_type(_coconut_match_temp_33) is Success and _coconut.len(_coconut_match_temp_33) == 1 else _coconut_match_data_fields(_coconut_match_temp_33, Success, 'Success', 1)  #71 (line in Coconut source)
                        _coconut_match_set_name_func = _coconut_match_temp_34  #71 (line in Coconut source)
                        if _coconut_match_temp_35 is not None:  #71 (line in Coconut source)
                            _coconut_match_set_name_x = _coconut_match_temp_35[0]  #71 (line in Coconut source)
                            if not _coconut_match_kwargs:  #71 (line in Coconut source)
                                _coconut_match_check_5 = True  #71 (line in Coconut source)
                if _coconut_match_check_5:  #71 (line in Coconut source)
                    x = _coconut_match_set_name_x  #71 (line in Coconut source)
                    func = _coconut_match_set_name_func  #71 (line in Coconut source)

                    return _coconut_tail_call_of((fmap))(Success, func(x))  #71 (line in Coconut source)

            if not _coconut_match_check_5:  #72 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #72 (line in Coconut source)
                if TYPE_CHECKING:  #72 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #72 (line in Coconut source)
                    _coconut_match_set_name_v = _coconut_sentinel  #72 (line in Coconut source)
                    v = _coconut_sentinel  #72 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("v" not in _coconut_match_kwargs):  #72 (line in Coconut source)
                    _coconut_match_set_name_v = _coconut_match_args[0]  #72 (line in Coconut source)
                    if not _coconut_match_kwargs:  #72 (line in Coconut source)
                        _coconut_match_check_5 = True  #72 (line in Coconut source)
                if _coconut_match_check_5:  #72 (line in Coconut source)
                    v = _coconut_match_set_name_v  #72 (line in Coconut source)

                    return _coconut_tail_call_of(pure)(v)  #72 (line in Coconut source)


            if _coconut_match_check_5 is False:  #69 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def __traverse__:', _coconut_match_args, _coconut_match_kwargs)  #69 (line in Coconut source)




    if TYPE_CHECKING:  #74 (line in Coconut source)
        @_coconut_tco  #74 (line in Coconut source)
        def __select__(self: _coconut.typing.Union[Failure[_coconut_typevar_E_0, _coconut_typevar_A_0], Success[_coconut_typevar_E_0, _coconut_typevar_A_0]], other: Validation[_coconut_typevar_E_0, T.Any]) -> Validation[_coconut_typevar_E_0, T.Any]:  # pyright: ignore[reportGeneralTypeIssues]  #74 (line in Coconut source)

            return _coconut.typing.cast(_coconut.typing.Any, ...)  #74 (line in Coconut source)
        def _coconut_case_def_exhaustiveness_check_0_4(self: _coconut.typing.Union[Failure[_coconut_typevar_E_0, _coconut_typevar_A_0], Success[_coconut_typevar_E_0, _coconut_typevar_A_0]], other: Validation[_coconut_typevar_E_0, T.Any]) -> None:  # pyright: ignore[reportGeneralTypeIssues]  #74 (line in Coconut source)
            if _coconut.isinstance(self, Failure) or _coconut.isinstance(self, Success):  #74 (line in Coconut source)
                pass  #74 (line in Coconut source)
            else:  #74 (line in Coconut source)
                _coconut.match_must_be_total(self)  #74 (line in Coconut source)

    else:  #74 (line in Coconut source)
        @_coconut_tco  #74 (line in Coconut source)
        @_coconut_match_params('1 self, other', {"other": 'Validation[_coconut_typevar_E_0, T.Any]', "return": 'Validation[_coconut_typevar_E_0, T.Any]'}, classdict=_coconut.locals())  #75 (line in Coconut source)
        def __select__(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #74 (line in Coconut source)

            _coconut_match_check_6 = False  # type: _coconut.bool  #74 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #74 (line in Coconut source)
            if _coconut_match_first_arg is not _coconut_sentinel:  #74 (line in Coconut source)
                _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #74 (line in Coconut source)
            if TYPE_CHECKING:  #74 (line in Coconut source)
                _coconut_match_args_orig = _coconut_match_args  #74 (line in Coconut source)
            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #74 (line in Coconut source)
            _coconut_match_kwargs_store = _coconut_match_kwargs  #74 (line in Coconut source)
            if not _coconut_match_check_6:  #76 (line in Coconut source)
                if TYPE_CHECKING:  #76 (line in Coconut source)
                    _coconut_match_set_name_e = _coconut_sentinel  #76 (line in Coconut source)
                    e = _coconut_sentinel  #76 (line in Coconut source)
                if _coconut_match_args_len == 2:  #76 (line in Coconut source)
                    _coconut_match_temp_36 = _coconut_match_args[0]  #76 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_36, Failure):  #76 (line in Coconut source)
                        _coconut_match_temp_37 = _coconut_match_temp_36 if _coconut_type(_coconut_match_temp_36) is Failure and _coconut.len(_coconut_match_temp_36) == 1 else _coconut_match_data_fields(_coconut_match_temp_36, Failure, 'Failure', 1)  #76 (line in Coconut source)
                        if _coconut_match_temp_37 is not None:  #76 (line in Coconut source)
                            _coconut_match_set_name_e = _coconut_match_temp_37[0]  #76 (line in Coconut source)
                            if not _coconut_match_kwargs:  #76 (line in Coconut source)
                                _coconut_match_check_6 = True  #76 (line in Coconut source)
                if _coconut_match_check_6:  #76 (line in Coconut source)
                    e = _coconut_match_set_name_e  #76 (line in Coconut source)

                    return Failure(e)  #76 (line in Coconut source)

            if not _coconut_match_check_6:  #77 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #77 (line in Coconut source)
                if TYPE_CHECKING:  #77 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #77 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_sentinel  #77 (line in Coconut source)
                    _coconut_match_set_name_other = _coconut_sentinel  #77 (line in Coconut source)
                    x = _coconut_sentinel  #77 (line in Coconut source)
                    other = _coconut_sentinel  #77 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("other" in _coconut_match_kwargs)):  #77 (line in Coconut source)
                    _coconut_match_temp_38 = _coconut_match_args[0]  #77 (line in Coconut source)
                    _coconut_match_temp_39 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("other")  #77 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_38, Success):  #77 (line in Coconut source)
                        _coconut_match_temp_40 = _coconut_match_temp_38 if _coconut_type(_coconut_match_temp_38) is Success and _coconut.len(_coconut_match_temp_38) == 1 else _coconut_match_data_fields(_coconut_match_temp_38, Success, 'Success', 1)  #77 (line in Coconut source)
                        _coconut_match_set_name_other = _coconut_match_temp_39  #77 (line in Coconut source)
                        if _coconut_match_temp_40 is not None:  #77 (line in Coconut source)
                            _coconut_match_temp_41 = _coconut_match_temp_40[0]  #77 (line in Coconut source)
                            if _coconut.isinstance(_coconut_match_temp_41, Left):  #77 (line in Coconut source)
                                _coconut_match_temp_42 = _coconut_match_fields(_coconut_match_temp_41, Left, 'Left', 1)  # type: _coconut_matched_fields  #77 (line in Coconut source)
                                if _coconut_match_temp_42 is not None:  #77 (line in Coconut source)
                                    _coconut_match_set_name_x = _coconut_match_temp_42[0]  #77 (line in Coconut source)
                                    if not _coconut_match_kwargs:  #77 (line in Coconut source)
                                        _coconut_match_check_6 = True  #77 (line in Coconut source)
                if _coconut_match_check_6:  #77 (line in Coconut source)
                    x = _coconut_match_set_name_x  #77 (line in Coconut source)
                    other = _coconut_match_set_name_other  #77 (line in Coconut source)

                    return _coconut_tail_call_of(other.__fmap__)(lambda f: f(x))  #77 (line in Coconut source)

            if not _coconut_match_check_6:  #78 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #78 (line in Coconut source)
                if TYPE_CHECKING:  #78 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #78 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_sentinel  #78 (line in Coconut source)
                    x = _coconut_sentinel  #78 (line in Coconut source)
                if _coconut_match_args_len == 2:  #78 (line in Coconut source)
                    _coconut_match_temp_43 = _coconut_match_args[0]  #78 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_43, Success):  #78 (line in Coconut source)
                        _coconut_match_temp_44 = _coconut_match_temp_43 if _coconut_type(_coconut_match_temp_43) is Success and _coconut.len(_coconut_match_temp_43) == 1 else _coconut_match_data_fields(_coconut_match_temp_43, Success, 'Success', 1)  #78 (line in Coconut source)
                        if _coconut_match_temp_44 is not None:  #78 (line in Coconut source)
                            _coconut_match_temp_45 = _coconut_match_temp_44[0]  #78 (line in Coconut source)
                            if _coconut.isinstance(_coconut_match_temp_45, Right):  #78 (line in Coconut source)
                                _coconut_match_temp_46 = _coconut_match_fields(_coconut_match_temp_45, Right, 'Right', 1)  # type: _coconut_matched_fields  #78 (line in Coconut source)
                                if _coconut_match_temp_46 is not None:  #78 (line in Coconut source)
                                    _coconut_match_set_name_x = _coconut_match_temp_46[0]  #78 (line in Coconut source)
                                    if not _coconut_match_kwargs:  #78 (line in Coconut source)
                                        _coconut_match_check_6 = True  #78 (line in Coconut source)
                if _coconut_match_check_6:  #78 (line in Coconut source)
                    x = _coconut_match_set_name_x  #78 (line in Coconut source)

                    return Success(x)  #78 (line in Coconut source)

            if not _coconut_match_check_6:  #79 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #79 (line in Coconut source)
                if TYPE_CHECKING:  #79 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #79 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_sentinel  #79 (line in Coconut source)
                    x = _coconut_sentinel  #79 (line in Coconut source)
                if _coconut_match_args_len == 2:  #79 (line in Coconut source)
                    _coconut_match_temp_47 = _coconut_match_args[0]  #79 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_47, Success):  #79 (line in Coconut source)
                        _coconut_match_temp_48 = _coconut_match_temp_47 if _coconut_type(_coconut_match_temp_47) is Success and _coconut.len(_coconut_match_temp_47) == 1 else _coconut_match_data_fields(_coconut_match_temp_47, Success, 'Success', 1)  #79 (line in Coconut source)
                        if _coconut_match_temp_48 is not None:  #79 (line in Coconut source)
                            _coconut_match_set_name_x = _coconut_match_temp_48[0]  #79 (line in Coconut source)
                            if not _coconut_match_kwargs:  #79 (line in Coconut source)
                                _coconut_match_check_6 = True  #79 (line in Coconut source)
                if _coconut_match_check_6:  #79 (line in Coconut source)
                    x = _coconut_match_set_name_x  #79 (line in Coconut source)

                    raise TypeError(f"select: expected an Either, but got {x!r}")  #80 (line in Coconut source)



            if _coconut_match_check_6 is False:  #74 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def __select__:', _coconut_match_args, _coconut_match_kwargs)  #74 (line in Coconut source)




    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #25 (line in Coconut source)
_coconut.class_named(_coconut_py_str('Validation'))(_coconut_union_Validation)  #25 (line in Coconut source)
if TYPE_CHECKING:  #29 (line in Coconut source)
    class _coconut_data_fields_Failure(_coconut.typing.Tuple['_coconut_typevar_E_0'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_E_0, _coconut_typevar_A_0]):  #29 (line in Coconut source)
        __match_args__ = ('e',)  #29 (line in Coconut source)
        def __new__(cls, e: '_coconut_typevar_E_0') -> 'Failure[_coconut_typevar_E_0, _coconut.typing.Any]':  #29 (line in Coconut source)
            raise _coconut.NotImplementedError()  #29 (line in Coconut source)
        @_coconut.property  #29 (line in Coconut source)
        def e(self) -> '_coconut_typevar_E_0':  #29 (line in Coconut source)
            raise _coconut.NotImplementedError()  #29 (line in Coconut source)
else:  #29 (line in Coconut source)
    class _coconut_data_fields_Failure(_coconut.typing.NamedTuple("Failure", [("e", '_coconut_typevar_E_0')]), _coconut.typing.Generic[_coconut_typevar_E_0, _coconut_typevar_A_0]):  #29 (line in Coconut source)
        __slots__ = ()  #29 (line in Coconut source)
class Failure(_coconut_union_Validation[_coconut_typevar_E_0, _coconut_typevar_A_0], _coconut_data_fields_Failure[_coconut_typevar_E_0, _coconut_typevar_A_0], _coconut.union_variant):  #29 (line in Coconut source)
    __slots__ = ()  #29 (line in Coconut source)
    _coconut_is_data = True  #29 (line in Coconut source)
    __match_args__ = ('e',)  #29 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #29 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #29 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #29 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #29 (line in Coconut source)
    def __eq__(self, other):  #29 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #29 (line in Coconut source)
    def __hash__(self):  #29 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #29 (line in Coconut source)
    if not TYPE_CHECKING:  #29 (line in Coconut source)
        e: _coconut_typevar_E_0  #29 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #29 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #29 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #29 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #29 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #29 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (e,) = _coconut.data_field_getters(1)  #29 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #29 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('e',))  #29 (line in Coconut source)
if TYPE_CHECKING:  #30 (line in Coconut source)
    class _coconut_data_fields_Success(_coconut.typing.Tuple['_coconut_typevar_A_0'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_E_0, _coconut_typevar_A_0]):  #30 (line in Coconut source)
        __match_args__ = ('a',)  #30 (line in Coconut source)
        def __new__(cls, a: '_coconut_typevar_A_0') -> 'Success[_coconut.typing.Any, _coconut_typevar_A_0]':  #30 (line in Coconut source)
            raise _coconut.NotImplementedError()  #30 (line in Coconut source)
        @_coconut.property  #30 (line in Coconut source)
        def a(self) -> '_coconut_typevar_A_0':  #30 (line in Coconut source)
            raise _coconut.NotImplementedError()  #30 (line in Coconut source)
else:  #30 (line in Coconut source)
    class _coconut_data_fields_Success(_coconut.typing.NamedTuple("Success", [("a", '_coconut_typevar_A_0')]), _coconut.typing.Generic[_coconut_typevar_E_0, _coconut_typevar_A_0]):  #30 (line in Coconut source)
        __slots__ = ()  #30 (line in Coconut source)
class Success(_coconut_union_Validation[_coconut_typevar_E_0, _coconut_typevar_A_0], _coconut_data_fields_Success[_coconut_typevar_E_0, _coconut_typevar_A_0], _coconut.union_variant):  #30 (line in Coconut source)
    __slots__ = ()  #30 (line in Coconut source)
    _coconut_is_data = True  #30 (line in Coconut source)
    __match_args__ = ('a',)  #30 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #30 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #30 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #30 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #30 (line in Coconut source)
    def __eq__(self, other):  #30 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #30 (line in Coconut source)
    def __hash__(self):  #30 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #30 (line in Coconut source)
    if not TYPE_CHECKING:  #30 (line in Coconut source)
        a: _coconut_typevar_A_0  #30 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #30 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #30 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #30 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #30 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #30 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (a,) = _coconut.data_field_getters(1)  #30 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #30 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('a',))  #30 (line in Coconut source)

if TYPE_CHECKING:  #25 (line in Coconut source)
    Validation = _coconut.typing.Union[Failure[_coconut_typevar_E_0, _coconut_typevar_A_0], Success[_coconut_typevar_E_0, _coconut_typevar_A_0]]  #25 (line in Coconut source)
else:  #25 (line in Coconut source)
    _coconut_union_Validation.__union_variants__ = (Failure, Success)  #25 (line in Coconut source)
    _coconut_union_Validation.__union__ = _coconut_union_Validation  #25 (line in Coconut source)
    Validation = _coconut_union_Validation  #25 (line in Coconut source)

deriving("Ord", "Read")(Validation)  #83 (line in Coconut source)


if TYPE_CHECKING:  #86 (line in Coconut source)
    _coconut_typevar_E_1 = _coconut.typing.TypeVar("_coconut_typevar_E_1", infer_variance=True)  #86 (line in Coconut source)
    _coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #86 (line in Coconut source)
    _coconut_typevar_B_3 = _coconut.typing.TypeVar("_coconut_typevar_B_3", infer_variance=True)  #86 (line in Coconut source)
    @_coconut_tco  #86 (line in Coconut source)
    def validation(f: _coconut.typing.Callable[[_coconut_typevar_E_1], _coconut_typevar_B_3], g: _coconut.typing.Callable[[_coconut_typevar_A_1], _coconut_typevar_B_3], v: Validation[_coconut_typevar_E_1, _coconut_typevar_A_1]) -> _coconut_typevar_B_3:  #86 (line in Coconut source)
        """
    validation :: (e -> b) -> (a -> b) -> Validation e a -> b
    """  #86 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #86 (line in Coconut source)
    def _coconut_case_def_exhaustiveness_check_0_5(f: _coconut.typing.Callable[[_coconut_typevar_E_1], _coconut_typevar_B_3], g: _coconut.typing.Callable[[_coconut_typevar_A_1], _coconut_typevar_B_3], v: Validation[_coconut_typevar_E_1, _coconut_typevar_A_1]) -> None:  #86 (line in Coconut source)
        if _coconut.isinstance(v, Failure) or _coconut.isinstance(v, Success):  #86 (line in Coconut source)
            pass  #86 (line in Coconut source)
        else:  #86 (line in Coconut source)
            _coconut.match_must_be_total(v)  #86 (line in Coconut source)

else:  #86 (line in Coconut source)
    @_coconut_tco  #86 (line in Coconut source)
    @_coconut_match_params('3 f, g, v')  #89 (line in Coconut source)
    def validation(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #86 (line in Coconut source)
        """
    validation :: (e -> b) -> (a -> b) -> Validation e a -> b
    """  #86 (line in Coconut source)

        _coconut_match_check_7 = False  # type: _coconut.bool  #86 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #86 (line in Coconut source)

        if TYPE_CHECKING:  #86 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #86 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #86 (line in Coconut source)
        if not _coconut_match_check_7:  #91 (line in Coconut source)
            if TYPE_CHECKING:  #91 (line in Coconut source)
                _coconut_match_set_name_f = _coconut_sentinel  #91 (line in Coconut source)
                _coconut_match_set_name_e = _coconut_sentinel  #91 (line in Coconut source)
                f = _coconut_sentinel  #91 (line in Coconut source)
                e = _coconut_sentinel  #91 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("f" not in _coconut_match_kwargs):  #91 (line in Coconut source)
                _coconut_match_set_name_f = _coconut_match_args[0]  #91 (line in Coconut source)
                _coconut_match_temp_49 = _coconut_match_args[2]  #91 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_49, Failure):  #91 (line in Coconut source)
                    _coconut_match_temp_50 = _coconut_match_temp_49 if _coconut_type(_coconut_match_temp_49) is Failure and _coconut.len(_coconut_match_temp_49) == 1 else _coconut_match_data_fields(_coconut_match_temp_49, Failure, 'Failure', 1)  #91 (line in Coconut source)
                    if _coconut_match_temp_50 is not None:  #91 (line in Coconut source)
                        _coconut_match_set_name_e = _coconut_match_temp_50[0]  #91 (line in Coconut source)
                        if not _coconut_match_kwargs:  #91 (line in Coconut source)
                            _coconut_match_check_7 = True  #91 (line in Coconut source)
            if _coconut_match_check_7:  #91 (line in Coconut source)
                f = _coconut_match_set_name_f  #91 (line in Coconut source)
                e = _coconut_match_set_name_e  #91 (line in Coconut source)

                return _coconut_tail_call_of(f)(e)  #91 (line in Coconut source)

        if not _coconut_match_check_7:  #92 (line in Coconut source)
            if TYPE_CHECKING:  #92 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #92 (line in Coconut source)
                _coconut_match_set_name_g = _coconut_sentinel  #92 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  #92 (line in Coconut source)
                g = _coconut_sentinel  #92 (line in Coconut source)
                x = _coconut_sentinel  #92 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("g" not in _coconut_match_kwargs):  #92 (line in Coconut source)
                _coconut_match_set_name_g = _coconut_match_args[1]  #92 (line in Coconut source)
                _coconut_match_temp_51 = _coconut_match_args[2]  #92 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_51, Success):  #92 (line in Coconut source)
                    _coconut_match_temp_52 = _coconut_match_temp_51 if _coconut_type(_coconut_match_temp_51) is Success and _coconut.len(_coconut_match_temp_51) == 1 else _coconut_match_data_fields(_coconut_match_temp_51, Success, 'Success', 1)  #92 (line in Coconut source)
                    if _coconut_match_temp_52 is not None:  #92 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_52[0]  #92 (line in Coconut source)
                        if not _coconut_match_kwargs:  #92 (line in Coconut source)
                            _coconut_match_check_7 = True  #92 (line in Coconut source)
            if _coconut_match_check_7:  #92 (line in Coconut source)
                g = _coconut_match_set_name_g  #92 (line in Coconut source)
                x = _coconut_match_set_name_x  #92 (line in Coconut source)

                return _coconut_tail_call_of(g)(x)  #92 (line in Coconut source)



        if _coconut_match_check_7 is False:  #86 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def validation[E, A, B]:', _coconut_match_args, _coconut_match_kwargs)  #86 (line in Coconut source)




_coconut_typevar_E_2 = _coconut.typing.TypeVar("_coconut_typevar_E_2", infer_variance=True)  #95 (line in Coconut source)
_coconut_typevar_A_2 = _coconut.typing.TypeVar("_coconut_typevar_A_2", infer_variance=True)  #95 (line in Coconut source)

def validate(err: _coconut_typevar_E_2, pred: _coconut.typing.Callable[[_coconut_typevar_A_2], bool], x: _coconut_typevar_A_2) -> Validation[_coconut_typevar_E_2, _coconut_typevar_A_2]:  #95 (line in Coconut source)
    """
    validate :: e -> (a -> Bool) -> a -> Validation e a
    -- x if it satisfies pred, and otherwise err (from the validation package)
    """  #99 (line in Coconut source)
    return Success(x) if pred(x) else Failure(err)  #100 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(validate)  #95 (line in Coconut source)


if TYPE_CHECKING:  #103 (line in Coconut source)
    _coconut_typevar_E_3 = _coconut.typing.TypeVar("_coconut_typevar_E_3", infer_variance=True)  #103 (line in Coconut source)
    _coconut_typevar_A_3 = _coconut.typing.TypeVar("_coconut_typevar_A_3", infer_variance=True)  #103 (line in Coconut source)
    _coconut_typevar_B_4 = _coconut.typing.TypeVar("_coconut_typevar_B_4", infer_variance=True)  #103 (line in Coconut source)
    @_coconut_tco  #103 (line in Coconut source)
    def andThen(v: Validation[_coconut_typevar_E_3, _coconut_typevar_A_3], func: _coconut.typing.Callable[[_coconut_typevar_A_3], Validation[_coconut_typevar_E_3, _coconut_typevar_B_4]]) -> Validation[_coconut_typevar_E_3, _coconut_typevar_B_4]:  #103 (line in Coconut source)
        """
    andThen :: Validation e a -> (a -> Validation e b) -> Validation e b
    -- like bind for Either: func is only called for a Success, so its errors
    --  aren't combined with the ones before it
    """  #103 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #103 (line in Coconut source)
    def _coconut_case_def_exhaustiveness_check_0_6(v: Validation[_coconut_typevar_E_3, _coconut_typevar_A_3], func: _coconut.typing.Callable[[_coconut_typevar_A_3], Validation[_coconut_typevar_E_3, _coconut_typevar_B_4]]) -> None:  #103 (line in Coconut source)
        if _coconut.isinstance(v, Success) or _coconut.isinstance(v, Failure):  #103 (line in Coconut source)
            pass  #103 (line in Coconut source)
        else:  #103 (line in Coconut source)
            _coconut.match_must_be_total(v)  #103 (line in Coconut source)

else:  #103 (line in Coconut source)
    @_coconut_tco  #103 (line in Coconut source)
    @_coconut_match_params('1 v, func')  #108 (line in Coconut source)
    def andThen(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #103 (line in Coconut source)
        """
    andThen :: Validation e a -> (a -> Validation e b) -> Validation e b
    -- like bind for Either: func is only called for a Success, so its errors
    --  aren't combined with the ones before it
    """  #103 (line in Coconut source)

        _coconut_match_check_8 = False  # type: _coconut.bool  #103 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #103 (line in Coconut source)

        if TYPE_CHECKING:  #103 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #103 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #103 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #103 (line in Coconut source)
        if not _coconut_match_check_8:  #110 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #110 (line in Coconut source)
            if TYPE_CHECKING:  #110 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  #110 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_sentinel  #110 (line in Coconut source)
                x = _coconut_sentinel  #110 (line in Coconut source)
                func = _coconut_sentinel  #110 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("func" in _coconut_match_kwargs)):  #110 (line in Coconut source)
                _coconut_match_temp_53 = _coconut_match_args[0]  #110 (line in Coconut source)
                _coconut_match_temp_54 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("func")  #110 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_53, Success):  #110 (line in Coconut source)
                    _coconut_match_temp_55 = _coconut_match_temp_53 if _coconut_type(_coconut_match_temp_53) is Success and _coconut.len(_coconut_match_temp_53) == 1 else _coconut_match_data_fields(_coconut_match_temp_53, Success, 'Success', 1)  #110 (line in Coconut source)
                    _coconut_match_set_name_func = _coconut_match_temp_54  #110 (line in Coconut source)
                    if _coconut_match_temp_55 is not None:  #110 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_55[0]  #110 (line in Coconut source)
                        if not _coconut_match_kwargs:  #110 (line in Coconut source)
                            _coconut_match_check_8 = True  #110 (line in Coconut source)
            if _coconut_match_check_8:  #110 (line in Coconut source)
                x = _coconut_match_set_name_x  #110 (line in Coconut source)
                func = _coconut_match_set_name_func  #110 (line in Coconut source)

                return _coconut_tail_call_of(func)(x)  #110 (line in Coconut source)

        if not _coconut_match_check_8:  #111 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #111 (line in Coconut source)
            if TYPE_CHECKING:  #111 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #111 (line in Coconut source)
                _coconut_match_set_name_e = _coconut_sentinel  #111 (line in Coconut source)
                e = _coconut_sentinel  #111 (line in Coconut source)
            if _coconut_match_args_len == 2:  #111 (line in Coconut source)
                _coconut_match_temp_56 = _coconut_match_args[0]  #111 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_56, Failure):  #111 (line in Coconut source)
                    _coconut_match_temp_57 = _coconut_match_temp_56 if _coconut_type(_coconut_match_temp_56) is Failure and _coconut.len(_coconut_match_temp_56) == 1 else _coconut_match_data_fields(_coconut_match_temp_56, Failure, 'Failure', 1)  #111 (line in Coconut source)
                    if _coconut_match_temp_57 is not None:  #111 (line in Coconut source)
                        _coconut_match_set_name_e = _coconut_match_temp_57[0]  #111 (line in Coconut source)
                        if not _coconut_match_kwargs:  #111 (line in Coconut source)
                            _coconut_match_check_8 = True  #111 (line in Coconut source)
            if _coconut_match_check_8:  #111 (line in Coconut source)
                e = _coconut_match_set_name_e  #111 (line in Coconut source)

                return Failure(e)  #111 (line in Coconut source)



        if _coconut_match_check_8 is False:  #103 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def andThen[E, A, B]:', _coconut_match_args, _coconut_match_kwargs)  #103 (line in Coconut source)




if TYPE_CHECKING:  #114 (line in Coconut source)
    _coconut_typevar_E_4 = _coconut.typing.TypeVar("_coconut_typevar_E_4", infer_variance=True)  #114 (line in Coconut source)
    _coconut_typevar_A_4 = _coconut.typing.TypeVar("_coconut_typevar_A_4", infer_variance=True)  #114 (line in Coconut source)
    def eitherToValidation(e: Either[_coconut_typevar_E_4, _coconut_typevar_A_4]) -> Validation[_coconut_typevar_E_4, _coconut_typevar_A_4]:  #114 (line in Coconut source)
        """
    eitherToValidation :: Either e a -> Validation e a
    """  #114 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #114 (line in Coconut source)
    def _coconut_case_def_exhaustiveness_check_0_7(e: Either[_coconut_typevar_E_4, _coconut_typevar_A_4]) -> None:  #114 (line in Coconut source)
        if _coconut.isinstance(e, _coconut.unhandled_data_type(Left, 1)[0] or Left) or _coconut.isinstance(e, _coconut.unhandled_data_type(Right, 1)[0] or Right):  #114 (line in Coconut source)
            pass  #114 (line in Coconut source)
        else:  #114 (line in Coconut source)
            _coconut.match_must_be_total(e)  #114 (line in Coconut source)

else:  #114 (line in Coconut source)
    @_coconut_match_params('1 e')  #114 (line in Coconut source)
    def eitherToValidation(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #114 (line in Coconut source)
        """
    eitherToValidation :: Either e a -> Validation e a
    """  #114 (line in Coconut source)

        _coconut_match_check_9 = False  # type: _coconut.bool  #114 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #114 (line in Coconut source)

        if TYPE_CHECKING:  #114 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #114 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #114 (line in Coconut source)
        if not _coconut_match_check_9:  #119 (line in Coconut source)
            if TYPE_CHECKING:  #119 (line in Coconut source)
                _coconut_match_set_name_e = _coconut_sentinel  #119 (line in Coconut source)
                e = _coconut_sentinel  #119 (line in Coconut source)
            if _coconut_match_args_len == 1:  #119 (line in Coconut source)
                _coconut_match_temp_58 = _coconut_match_args[0]  #119 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_58, Left):  #119 (line in Coconut source)
                    _coconut_match_temp_59 = _coconut_match_fields(_coconut_match_temp_58, Left, 'Left', 1)  # type: _coconut_matched_fields  #119 (line in Coconut source)
                    if _coconut_match_temp_59 is not None:  #119 (line in Coconut source)
                        _coconut_match_set_name_e = _coconut_match_temp_59[0]  #119 (line in Coconut source)
                        if not _coconut_match_kwargs:  #119 (line in Coconut source)
                            _coconut_match_check_9 = True  #119 (line in Coconut source)
            if _coconut_match_check_9:  #119 (line in Coconut source)
                e = _coconut_match_set_name_e  #119 (line in Coconut source)

                return Failure(e)  #119 (line in Coconut source)

        if not _coconut_match_check_9:  #120 (line in Coconut source)
            if TYPE_CHECKING:  #120 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #120 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  #120 (line in Coconut source)
                x = _coconut_sentinel  #120 (line in Coconut source)
            if _coconut_match_args_len == 1:  #120 (line in Coconut source)
                _coconut_match_temp_60 = _coconut_match_args[0]  #120 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_60, Right):  #120 (line in Coconut source)
                    _coconut_match_temp_61 = _coconut_match_fields(_coconut_match_temp_60, Right, 'Right', 1)  # type: _coconut_matched_fields  #120 (line in Coconut source)
                    if _coconut_match_temp_61 is not None:  #120 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_61[0]  #120 (line in Coconut source)
                        if not _coconut_match_kwargs:  #120 (line in Coconut source)
                            _coconut_match_check_9 = True  #120 (line in Coconut source)
            if _coconut_match_check_9:  #120 (line in Coconut source)
                x = _coconut_match_set_name_x  #120 (line in Coconut source)

                return Success(x)  #120 (line in Coconut source)



        if _coconut_match_check_9 is False:  #114 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def eitherToValidation[E, A]:', _coconut_match_args, _coconut_match_kwargs)  #114 (line in Coconut source)




if TYPE_CHECKING:  #123 (line in Coconut source)
    _coconut_typevar_E_5 = _coconut.typing.TypeVar("_coconut_typevar_E_5", infer_variance=True)  #123 (line in Coconut source)
    _coconut_typevar_A_5 = _coconut.typing.TypeVar("_coconut_typevar_A_5", infer_variance=True)  #123 (line in Coconut source)
    @_coconut_tco  #123 (line in Coconut source)
    def validationToEither(v: Validation[_coconut_typevar_E_5, _coconut_typevar_A_5]) -> Either[_coconut_typevar_E_5, _coconut_typevar_A_5]:  #123 (line in Coconut source)
        """
    validationToEither :: Validation e a -> Either e a
    """  #123 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #123 (line in Coconut source)
    def _coconut_case_def_exhaustiveness_check_0_8(v: Validation[_coconut_typevar_E_5, _coconut_typevar_A_5]) -> None:  #123 (line in Coconut source)
        if _coconut.isinstance(v, Failure) or _coconut.isinstance(v, Success):  #123 (line in Coconut source)
            pass  #123 (line in Coconut source)
        else:  #123 (line in Coconut source)
            _coconut.match_must_be_total(v)  #123 (line in Coconut source)

else:  #123 (line in Coconut source)
    @_coconut_tco  #123 (line in Coconut source)
    @_coconut_match_params('1 v')  #126 (line in Coconut source)
    def validationToEither(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #123 (line in Coconut source)
        """
    validationToEither :: Validation e a -> Either e a
    """  #123 (line in Coconut source)

        _coconut_match_check_10 = False  # type: _coconut.bool  #123 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #123 (line in Coconut source)

        if TYPE_CHECKING:  #123 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #123 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #123 (line in Coconut source)
        if not _coconut_match_check_10:  #128 (line in Coconut source)
            if TYPE_CHECKING:  #128 (line in Coconut source)
                _coconut_match_set_name_e = _coconut_sentinel  #128 (line in Coconut source)
                e = _coconut_sentinel  #128 (line in Coconut source)
            if _coconut_match_args_len == 1:  #128 (line in Coconut source)
                _coconut_match_temp_62 = _coconut_match_args[0]  #128 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_62, Failure):  #128 (line in Coconut source)
                    _coconut_match_temp_63 = _coconut_match_temp_62 if _coconut_type(_coconut_match_temp_62) is Failure and _coconut.len(_coconut_match_temp_62) == 1 else _coconut_match_data_fields(_coconut_match_temp_62, Failure, 'Failure', 1)  #128 (line in Coconut source)
                    if _coconut_match_temp_63 is not None:  #128 (line in Coconut source)
                        _coconut_match_set_name_e = _coconut_match_temp_63[0]  #128 (line in Coconut source)
                        if not _coconut_match_kwargs:  #128 (line in Coconut source)
                            _coconut_match_check_10 = True  #128 (line in Coconut source)
            if _coconut_match_check_10:  #128 (line in Coconut source)
                e = _coconut_match_set_name_e  #128 (line in Coconut source)

                return _coconut_tail_call_of(Left)(e)  #128 (line in Coconut source)

        if not _coconut_match_check_10:  #129 (line in Coconut source)
            if TYPE_CHECKING:  #129 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #129 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  #129 (line in Coconut source)
                x = _coconut_sentinel  #129 (line in Coconut source)
            if _coconut_match_args_len == 1:  #129 (line in Coconut source)
                _coconut_match_temp_64 = _coconut_match_args[0]  #129 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_64, Success):  #129 (line in Coconut source)
                    _coconut_match_temp_65 = _coconut_match_temp_64 if _coconut_type(_coconut_match_temp_64) is Success and _coconut.len(_coconut_match_temp_64) == 1 else _coconut_match_data_fields(_coconut_match_temp_64, Success, 'Success', 1)  #129 (line in Coconut source)
                    if _coconut_match_temp_65 is not None:  #129 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_65[0]  #129 (line in Coconut source)
                        if not _coconut_match_kwargs:  #129 (line in Coconut source)
                            _coconut_match_check_10 = True  #129 (line in Coconut source)
            if _coconut_match_check_10:  #129 (line in Coconut source)
                x = _coconut_match_set_name_x  #129 (line in Coconut source)

                return _coconut_tail_call_of(Right)(x)  #129 (line in Coconut source)


#: _Success :: Prism (Validation c a) (Validation c b) a b

        if _coconut_match_check_10 is False:  #123 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def validationToEither[E, A]:', _coconut_match_args, _coconut_match_kwargs)  #123 (line in Coconut source)




_Success: Prism = prism(Success, lambda v: Right(v.a) if (isinstance)(v, Success) else Left(v))  #133 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #133 (line in Coconut source)

#: _Failure :: Prism (Validation a c) (Validation b c) a b
_Failure: Prism = prism(Failure, lambda v: Right(v.e) if (isinstance)(v, Failure) else Left(v))  #136 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #136 (line in Coconut source)

#: _Validation :: Iso (Validation e a) (Validation g b) (Either e a) (Either g b)
_Validation: Iso = iso(validationToEither, eitherToValidation)  #139 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #139 (line in Coconut source)


@_coconut_tco  #142 (line in Coconut source)
def _with_either(func: _coconut.typing.Callable[[T.Any, T.Any], T.Any], x: T.Any, y: T.Any) -> T.Any:  #142 (line in Coconut source)
    return _coconut_tail_call_of(validationToEither)(func(eitherToValidation(x), eitherToValidation(y)))  #143 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_with_either)  #142 (line in Coconut source)


@_coconut_tco  #146 (line in Coconut source)
def vap(ef: Either, ex: Either) -> Either:  #146 (line in Coconut source)
    """
    vap :: Semigroup m => Either m (a -> b) -> Either m a -> Either m b
    -- <*> for Eithers, but combining the errors
    """  #150 (line in Coconut source)
    return _coconut_tail_call_of(_with_either)(lambda f, x: f.__ap__(x), ef, ex)  #151 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(vap)  #146 (line in Coconut source)


_coconut_typevar_E_6 = _coconut.typing.TypeVar("_coconut_typevar_E_6", infer_variance=True)  #154 (line in Coconut source)
_coconut_typevar_A_6 = _coconut.typing.TypeVar("_coconut_typevar_A_6", infer_variance=True)  #154 (line in Coconut source)

@_coconut_tco  #154 (line in Coconut source)
def ealt(v1: Validation[_coconut_typevar_E_6, _coconut_typevar_A_6], v2: Validation[_coconut_typevar_E_6, _coconut_typevar_A_6]) -> Validation[_coconut_typevar_E_6, _coconut_typevar_A_6]:  #154 (line in Coconut source)
    """
    ealt :: Validation e a -> Validation e a -> Validation e a
    """  #157 (line in Coconut source)
    return _coconut_tail_call_of(v1.__alt__)(v2)  #158 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(ealt)  #154 (line in Coconut source)


__all__ = [  #161 (line in Coconut source)
    "Failure",  #162 (line in Coconut source)
    "Success",  #163 (line in Coconut source)
    "Validation",  #164 (line in Coconut source)
    "validation",  #165 (line in Coconut source)
    "validate",  #166 (line in Coconut source)
    "andThen",  #167 (line in Coconut source)
    "eitherToValidation",  #168 (line in Coconut source)
    "validationToEither",  #169 (line in Coconut source)
    "_Success",  #170 (line in Coconut source)
    "_Failure",  #171 (line in Coconut source)
    "_Validation",  #172 (line in Coconut source)
    "vap",  #173 (line in Coconut source)
    "ealt"]  #174 (line in Coconut source)
