#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xff52c31e

# Compiled with Coconut version 3.4.0-post_dev34
# This file was compiled from ../../prelude-source/Validation/__init__.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Validation (the validation-selective package): an Either that keeps every
error, rather than only the first.

    from prelude import operator <*
    from prelude.Validation import failureIf, failureUnless

    def validatePassword(password: str) -> Validation[T.List[str], str] =
        password |> validateAll$([
            p => failureIf(len(p) < 8, "too short"),
            p => failureUnless(any(map(str.isdigit, p)), "no digit"),
        ])

    validatePassword("abc") == Failure(["too short", "no digit"])

Unlike Data.Either.Validation's, two Successes are combined by <> into one, and
a Failure is what's combined with a Success (so mconcat gives everything, if
nothing failed). <|> gives the first Success. There's no Monad instance, since
one couldn't keep the errors of what comes after a Failure: use
Control.Selective's ifS for a check that depends on another.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
import os as _coconut_os
_coconut_header_info = ('3.4.0-post_dev34', '39', True)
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



if TYPE_CHECKING:  #23 (line in Coconut source)
    import typing as T  #23 (line in Coconut source)
else:  #23 (line in Coconut source)
    try:  #23 (line in Coconut source)
        T = _coconut.typing  #23 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #23 (line in Coconut source)
        raise _coconut.ImportError(_coconut.str(_coconut_imp_err))  #23 (line in Coconut source)

from prelude.base.classes import fmap  #25 (line in Coconut source)
from prelude.base.classes import bind  #25 (line in Coconut source)
from prelude.base.classes import mappend  #25 (line in Coconut source)
from prelude.base.classes import mempty  #25 (line in Coconut source)
from prelude.base.classes import pure  #25 (line in Coconut source)
from prelude.base.types import Either  #26 (line in Coconut source)
from prelude.base.types import Just  #26 (line in Coconut source)
from prelude.base.types import Left  #26 (line in Coconut source)
from prelude.base.types import Maybe  #26 (line in Coconut source)
from prelude.base.types import Nothing  #26 (line in Coconut source)
from prelude.base.types import Right  #26 (line in Coconut source)
from prelude.base.types import Unit  #26 (line in Coconut source)
from prelude.base.types import nothing  #26 (line in Coconut source)
from prelude.util import deriving  #27 (line in Coconut source)


_coconut_typevar_E_0 = _coconut.typing.TypeVar("_coconut_typevar_E_0", infer_variance=True)  #30 (line in Coconut source)
_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #30 (line in Coconut source)
_coconut_typevar_B_0 = _coconut.typing.TypeVar("_coconut_typevar_B_0", infer_variance=True)  #39 (line in Coconut source)
_coconut_typevar_B_1 = _coconut.typing.TypeVar("_coconut_typevar_B_1", infer_variance=True)  #41 (line in Coconut source)
_coconut_typevar_E2_0 = _coconut.typing.TypeVar("_coconut_typevar_E2_0", infer_variance=True)  #72 (line in Coconut source)
_coconut_typevar_B_2 = _coconut.typing.TypeVar("_coconut_typevar_B_2", infer_variance=True)  #72 (line in Coconut source)
if TYPE_CHECKING: _coconut_union_type_Validation: 'Validation[_coconut.typing.Any, _coconut.typing.Any]'  #30 (line in Coconut source)
class _coconut_union_Validation(_coconut.union_base, _coconut.typing.Generic[_coconut_typevar_E_0, _coconut_typevar_A_0]):  #30 (line in Coconut source)
    """
    data Validation e a = Failure e | Success a
    """  #33 (line in Coconut source)
    __slots__ = ()  #30 (line in Coconut source)
    if TYPE_CHECKING:  #30 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Type[_coconut_union_Validation[_coconut.typing.Any, _coconut.typing.Any]], ...]]'  #30 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_Validation[_coconut.typing.Any, _coconut.typing.Any]]]'  #30 (line in Coconut source)
    else:  #30 (line in Coconut source)
        _coconut_union_variants = ('Failure', 'Success')  #30 (line in Coconut source)

    @staticmethod  #38 (line in Coconut source)
    def __pure__(x: _coconut_typevar_B_0) -> Validation[T.Any, _coconut_typevar_B_0]:  #39 (line in Coconut source)
        return Success(x)  #39 (line in Coconut source)


    if TYPE_CHECKING:  #41 (line in Coconut source)
        def __fmap__(self: _coconut.typing.Union[Failure[_coconut_typevar_E_0, _coconut_typevar_A_0], Success[_coconut_typevar_E_0, _coconut_typevar_A_0]], func: _coconut.typing.Callable[[_coconut_typevar_A_0], _coconut_typevar_B_1]) -> Validation[_coconut_typevar_E_0, _coconut_typevar_B_1]:  # pyright: ignore[reportGeneralTypeIssues]  #41 (line in Coconut source)

            return _coconut.typing.cast(_coconut.typing.Any, ...)  #41 (line in Coconut source)
        def _coconut_case_def_exhaustiveness_check_0_0(self: _coconut.typing.Union[Failure[_coconut_typevar_E_0, _coconut_typevar_A_0], Success[_coconut_typevar_E_0, _coconut_typevar_A_0]], func: _coconut.typing.Callable[[_coconut_typevar_A_0], _coconut_typevar_B_1]) -> None:  # pyright: ignore[reportGeneralTypeIssues]  #41 (line in Coconut source)
            if _coconut.isinstance(self, Success) or _coconut.isinstance(self, Failure):  #41 (line in Coconut source)
                pass  #41 (line in Coconut source)
            else:  #41 (line in Coconut source)
                _coconut.match_must_be_total(self)  #41 (line in Coconut source)

    else:  #41 (line in Coconut source)
        @_coconut_match_params('1 self, func')  #41 (line in Coconut source)
        def __fmap__(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #41 (line in Coconut source)

            _coconut_match_check_0 = False  # type: _coconut.bool  #41 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #41 (line in Coconut source)
            if _coconut_match_first_arg is not _coconut_sentinel:  #41 (line in Coconut source)
                _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #41 (line in Coconut source)
            if TYPE_CHECKING:  #41 (line in Coconut source)
                _coconut_match_args_orig = _coconut_match_args  #41 (line in Coconut source)
            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #41 (line in Coconut source)
            _coconut_match_kwargs_store = _coconut_match_kwargs  #41 (line in Coconut source)
            if not _coconut_match_check_0:  #43 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #43 (line in Coconut source)
                if TYPE_CHECKING:  #43 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_sentinel  #43 (line in Coconut source)
                    _coconut_match_set_name_func = _coconut_sentinel  #43 (line in Coconut source)
                    x = _coconut_sentinel  #43 (line in Coconut source)
                    func = _coconut_sentinel  #43 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("func" in _coconut_match_kwargs)):  #43 (line in Coconut source)
                    _coconut_match_temp_0 = _coconut_match_args[0]  #43 (line in Coconut source)
                    _coconut_match_temp_1 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("func")  #43 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_0, Success):  #43 (line in Coconut source)
                        _coconut_match_temp_2 = _coconut_match_temp_0 if _coconut_type(_coconut_match_temp_0) is Success and _coconut.len(_coconut_match_temp_0) == 1 else _coconut_match_data_fields(_coconut_match_temp_0, Success, 'Success', 1)  #43 (line in Coconut source)
                        _coconut_match_set_name_func = _coconut_match_temp_1  #43 (line in Coconut source)
                        if _coconut_match_temp_2 is not None:  #43 (line in Coconut source)
                            _coconut_match_set_name_x = _coconut_match_temp_2[0]  #43 (line in Coconut source)
                            if not _coconut_match_kwargs:  #43 (line in Coconut source)
                                _coconut_match_check_0 = True  #43 (line in Coconut source)
                if _coconut_match_check_0:  #43 (line in Coconut source)
                    x = _coconut_match_set_name_x  #43 (line in Coconut source)
                    func = _coconut_match_set_name_func  #43 (line in Coconut source)

                    return Success(func(x))  #43 (line in Coconut source)

            if not _coconut_match_check_0:  #44 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #44 (line in Coconut source)
                if TYPE_CHECKING:  #44 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #44 (line in Coconut source)
                    _coconut_match_set_name_e = _coconut_sentinel  #44 (line in Coconut source)
                    e = _coconut_sentinel  #44 (line in Coconut source)
                if _coconut_match_args_len == 2:  #44 (line in Coconut source)
                    _coconut_match_temp_3 = _coconut_match_args[0]  #44 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_3, Failure):  #44 (line in Coconut source)
                        _coconut_match_temp_4 = _coconut_match_temp_3 if _coconut_type(_coconut_match_temp_3) is Failure and _coconut.len(_coconut_match_temp_3) == 1 else _coconut_match_data_fields(_coconut_match_temp_3, Failure, 'Failure', 1)  #44 (line in Coconut source)
                        if _coconut_match_temp_4 is not None:  #44 (line in Coconut source)
                            _coconut_match_set_name_e = _coconut_match_temp_4[0]  #44 (line in Coconut source)
                            if not _coconut_match_kwargs:  #44 (line in Coconut source)
                                _coconut_match_check_0 = True  #44 (line in Coconut source)
                if _coconut_match_check_0:  #44 (line in Coconut source)
                    e = _coconut_match_set_name_e  #44 (line in Coconut source)

                    return Failure(e)  #44 (line in Coconut source)


            if _coconut_match_check_0 is False:  #41 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def __fmap__[B]:', _coconut_match_args, _coconut_match_kwargs)  #41 (line in Coconut source)




    if TYPE_CHECKING:  #46 (line in Coconut source)
        def __ap__(self: _coconut.typing.Union[Failure[_coconut_typevar_E_0, _coconut_typevar_A_0], Success[_coconut_typevar_E_0, _coconut_typevar_A_0]], other: Validation[_coconut_typevar_E_0, T.Any]) -> Validation[_coconut_typevar_E_0, T.Any]:  # pyright: ignore[reportGeneralTypeIssues]  #46 (line in Coconut source)

            return _coconut.typing.cast(_coconut.typing.Any, ...)  #46 (line in Coconut source)
        def _coconut_case_def_exhaustiveness_check_0_1(self: _coconut.typing.Union[Failure[_coconut_typevar_E_0, _coconut_typevar_A_0], Success[_coconut_typevar_E_0, _coconut_typevar_A_0]], other: Validation[_coconut_typevar_E_0, T.Any]) -> None:  # pyright: ignore[reportGeneralTypeIssues]  #46 (line in Coconut source)
            if _coconut.isinstance(self, Failure):  #46 (line in Coconut source)
                pass  #46 (line in Coconut source)
            elif _coconut.isinstance(self, Success):  #46 (line in Coconut source)
                _coconut.match_unhandled(self)  #46 (line in Coconut source)
                if _coconut.isinstance(other, Failure) or _coconut.isinstance(other, Success):  #46 (line in Coconut source)
                    pass  #46 (line in Coconut source)
                else:  #46 (line in Coconut source)
                    _coconut.match_must_be_total(other)  #46 (line in Coconut source)
            else:  #46 (line in Coconut source)
                _coconut.match_unhandled(self)  #46 (line in Coconut source)
                if _coconut.isinstance(other, Failure):  #46 (line in Coconut source)
                    pass  #46 (line in Coconut source)
                else:  #46 (line in Coconut source)
                    _coconut.match_must_be_total(other)  #46 (line in Coconut source)

    else:  #46 (line in Coconut source)
        @_coconut_match_params('2 self, other', {"other": 'Validation[_coconut_typevar_E_0, T.Any]', "return": 'Validation[_coconut_typevar_E_0, T.Any]'}, classdict=_coconut.locals())  #46 (line in Coconut source)
        def __ap__(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #46 (line in Coconut source)

            _coconut_match_check_1 = False  # type: _coconut.bool  #46 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #46 (line in Coconut source)
            if _coconut_match_first_arg is not _coconut_sentinel:  #46 (line in Coconut source)
                _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #46 (line in Coconut source)
            if TYPE_CHECKING:  #46 (line in Coconut source)
                _coconut_match_args_orig = _coconut_match_args  #46 (line in Coconut source)
            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #46 (line in Coconut source)
            if not _coconut_match_check_1:  #48 (line in Coconut source)
                if TYPE_CHECKING:  #48 (line in Coconut source)
                    _coconut_match_set_name_e1 = _coconut_sentinel  #48 (line in Coconut source)
                    _coconut_match_set_name_e2 = _coconut_sentinel  #48 (line in Coconut source)
                    e1 = _coconut_sentinel  #48 (line in Coconut source)
                    e2 = _coconut_sentinel  #48 (line in Coconut source)
                if _coconut_match_args_len == 2:  #48 (line in Coconut source)
                    _coconut_match_temp_5 = _coconut_match_args[0]  #48 (line in Coconut source)
                    _coconut_match_temp_6 = _coconut_match_args[1]  #48 (line in Coconut source)
                    if (_coconut.isinstance(_coconut_match_temp_5, Failure)) and (_coconut.isinstance(_coconut_match_temp_6, Failure)):  #48 (line in Coconut source)
                        _coconut_match_temp_7 = _coconut_match_temp_5 if _coconut_type(_coconut_match_temp_5) is Failure and _coconut.len(_coconut_match_temp_5) == 1 else _coconut_match_data_fields(_coconut_match_temp_5, Failure, 'Failure', 1)  #48 (line in Coconut source)
                        _coconut_match_temp_8 = _coconut_match_temp_6 if _coconut_type(_coconut_match_temp_6) is Failure and _coconut.len(_coconut_match_temp_6) == 1 else _coconut_match_data_fields(_coconut_match_temp_6, Failure, 'Failure', 1)  #48 (line in Coconut source)
                        if (_coconut_match_temp_7 is not None) and (_coconut_match_temp_8 is not None):  #48 (line in Coconut source)
                            _coconut_match_set_name_e1 = _coconut_match_temp_7[0]  #48 (line in Coconut source)
                            _coconut_match_set_name_e2 = _coconut_match_temp_8[0]  #48 (line in Coconut source)
                            if not _coconut_match_kwargs:  #48 (line in Coconut source)
                                _coconut_match_check_1 = True  #48 (line in Coconut source)
                if _coconut_match_check_1:  #48 (line in Coconut source)
                    e1 = _coconut_match_set_name_e1  #48 (line in Coconut source)
                    e2 = _coconut_match_set_name_e2  #48 (line in Coconut source)

                    return Failure((mappend)(e1, e2))  #48 (line in Coconut source)

            if not _coconut_match_check_1:  #49 (line in Coconut source)
                if TYPE_CHECKING:  #49 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #49 (line in Coconut source)
                    _coconut_match_set_name_e = _coconut_sentinel  #49 (line in Coconut source)
                    e = _coconut_sentinel  #49 (line in Coconut source)
                if _coconut_match_args_len == 2:  #49 (line in Coconut source)
                    _coconut_match_temp_9 = _coconut_match_args[0]  #49 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_9, Failure):  #49 (line in Coconut source)
                        _coconut_match_temp_10 = _coconut_match_temp_9 if _coconut_type(_coconut_match_temp_9) is Failure and _coconut.len(_coconut_match_temp_9) == 1 else _coconut_match_data_fields(_coconut_match_temp_9, Failure, 'Failure', 1)  #49 (line in Coconut source)
                        if _coconut_match_temp_10 is not None:  #49 (line in Coconut source)
                            _coconut_match_set_name_e = _coconut_match_temp_10[0]  #49 (line in Coconut source)
                            if not _coconut_match_kwargs:  #49 (line in Coconut source)
                                _coconut_match_check_1 = True  #49 (line in Coconut source)
                if _coconut_match_check_1:  #49 (line in Coconut source)
                    e = _coconut_match_set_name_e  #49 (line in Coconut source)

                    return Failure(e)  #49 (line in Coconut source)

            if not _coconut_match_check_1:  #50 (line in Coconut source)
                if TYPE_CHECKING:  #50 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #50 (line in Coconut source)
                    _coconut_match_set_name_e = _coconut_sentinel  #50 (line in Coconut source)
                    e = _coconut_sentinel  #50 (line in Coconut source)
                if _coconut_match_args_len == 2:  #50 (line in Coconut source)
                    _coconut_match_temp_11 = _coconut_match_args[1]  #50 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_11, Failure):  #50 (line in Coconut source)
                        _coconut_match_temp_12 = _coconut_match_temp_11 if _coconut_type(_coconut_match_temp_11) is Failure and _coconut.len(_coconut_match_temp_11) == 1 else _coconut_match_data_fields(_coconut_match_temp_11, Failure, 'Failure', 1)  #50 (line in Coconut source)
                        if _coconut_match_temp_12 is not None:  #50 (line in Coconut source)
                            _coconut_match_set_name_e = _coconut_match_temp_12[0]  #50 (line in Coconut source)
                            if not _coconut_match_kwargs:  #50 (line in Coconut source)
                                _coconut_match_check_1 = True  #50 (line in Coconut source)
                if _coconut_match_check_1:  #50 (line in Coconut source)
                    e = _coconut_match_set_name_e  #50 (line in Coconut source)

                    return Failure(e)  #50 (line in Coconut source)

            if not _coconut_match_check_1:  #51 (line in Coconut source)
                if TYPE_CHECKING:  #51 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #51 (line in Coconut source)
                    _coconut_match_set_name_f = _coconut_sentinel  #51 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_sentinel  #51 (line in Coconut source)
                    f = _coconut_sentinel  #51 (line in Coconut source)
                    x = _coconut_sentinel  #51 (line in Coconut source)
                if _coconut_match_args_len == 2:  #51 (line in Coconut source)
                    _coconut_match_temp_13 = _coconut_match_args[0]  #51 (line in Coconut source)
                    _coconut_match_temp_14 = _coconut_match_args[1]  #51 (line in Coconut source)
                    if (_coconut.isinstance(_coconut_match_temp_13, Success)) and (_coconut.isinstance(_coconut_match_temp_14, Success)):  #51 (line in Coconut source)
                        _coconut_match_temp_15 = _coconut_match_temp_13 if _coconut_type(_coconut_match_temp_13) is Success and _coconut.len(_coconut_match_temp_13) == 1 else _coconut_match_data_fields(_coconut_match_temp_13, Success, 'Success', 1)  #51 (line in Coconut source)
                        _coconut_match_temp_16 = _coconut_match_temp_14 if _coconut_type(_coconut_match_temp_14) is Success and _coconut.len(_coconut_match_temp_14) == 1 else _coconut_match_data_fields(_coconut_match_temp_14, Success, 'Success', 1)  #51 (line in Coconut source)
                        if (_coconut_match_temp_15 is not None) and (_coconut_match_temp_16 is not None):  #51 (line in Coconut source)
                            _coconut_match_set_name_f = _coconut_match_temp_15[0]  #51 (line in Coconut source)
                            _coconut_match_set_name_x = _coconut_match_temp_16[0]  #51 (line in Coconut source)
                            if not _coconut_match_kwargs:  #51 (line in Coconut source)
                                _coconut_match_check_1 = True  #51 (line in Coconut source)
                if _coconut_match_check_1:  #51 (line in Coconut source)
                    f = _coconut_match_set_name_f  #51 (line in Coconut source)
                    x = _coconut_match_set_name_x  #51 (line in Coconut source)

                    return Success(T.cast(T.Any, f)(x))  #51 (line in Coconut source)


            if _coconut_match_check_1 is False:  #46 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def __ap__:', _coconut_match_args, _coconut_match_kwargs)  #46 (line in Coconut source)




    if TYPE_CHECKING:  #53 (line in Coconut source)
        def __alt__(self: _coconut.typing.Union[Failure[_coconut_typevar_E_0, _coconut_typevar_A_0], Success[_coconut_typevar_E_0, _coconut_typevar_A_0]], other: Validation[_coconut_typevar_E_0, _coconut_typevar_A_0]) -> Validation[_coconut_typevar_E_0, _coconut_typevar_A_0]:  # pyright: ignore[reportGeneralTypeIssues]  #53 (line in Coconut source)

            return _coconut.typing.cast(_coconut.typing.Any, ...)  #53 (line in Coconut source)
    else:  #53 (line in Coconut source)
        @_coconut_match_params('1 self, other', {"other": 'Validation[_coconut_typevar_E_0, _coconut_typevar_A_0]', "return": 'Validation[_coconut_typevar_E_0, _coconut_typevar_A_0]'}, classdict=_coconut.locals())  #53 (line in Coconut source)
        def __alt__(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #53 (line in Coconut source)

            _coconut_match_check_2 = False  # type: _coconut.bool  #53 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #53 (line in Coconut source)
            if _coconut_match_first_arg is not _coconut_sentinel:  #53 (line in Coconut source)
                _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #53 (line in Coconut source)
            if TYPE_CHECKING:  #53 (line in Coconut source)
                _coconut_match_args_orig = _coconut_match_args  #53 (line in Coconut source)
            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #53 (line in Coconut source)
            _coconut_match_kwargs_store = _coconut_match_kwargs  #53 (line in Coconut source)
            if not _coconut_match_check_2:  #55 (line in Coconut source)
                if TYPE_CHECKING:  #55 (line in Coconut source)
                    _coconut_match_set_name_e1 = _coconut_sentinel  #55 (line in Coconut source)
                    _coconut_match_set_name_e2 = _coconut_sentinel  #55 (line in Coconut source)
                    e1 = _coconut_sentinel  #55 (line in Coconut source)
                    e2 = _coconut_sentinel  #55 (line in Coconut source)
                if _coconut_match_args_len == 2:  #55 (line in Coconut source)
                    _coconut_match_temp_17 = _coconut_match_args[0]  #55 (line in Coconut source)
                    _coconut_match_temp_18 = _coconut_match_args[1]  #55 (line in Coconut source)
                    if (_coconut.isinstance(_coconut_match_temp_17, Failure)) and (_coconut.isinstance(_coconut_match_temp_18, Failure)):  #55 (line in Coconut source)
                        _coconut_match_temp_19 = _coconut_match_temp_17 if _coconut_type(_coconut_match_temp_17) is Failure and _coconut.len(_coconut_match_temp_17) == 1 else _coconut_match_data_fields(_coconut_match_temp_17, Failure, 'Failure', 1)  #55 (line in Coconut source)
                        _coconut_match_temp_20 = _coconut_match_temp_18 if _coconut_type(_coconut_match_temp_18) is Failure and _coconut.len(_coconut_match_temp_18) == 1 else _coconut_match_data_fields(_coconut_match_temp_18, Failure, 'Failure', 1)  #55 (line in Coconut source)
                        if (_coconut_match_temp_19 is not None) and (_coconut_match_temp_20 is not None):  #55 (line in Coconut source)
                            _coconut_match_set_name_e1 = _coconut_match_temp_19[0]  #55 (line in Coconut source)
                            _coconut_match_set_name_e2 = _coconut_match_temp_20[0]  #55 (line in Coconut source)
                            if not _coconut_match_kwargs:  #55 (line in Coconut source)
                                _coconut_match_check_2 = True  #55 (line in Coconut source)
                if _coconut_match_check_2:  #55 (line in Coconut source)
                    e1 = _coconut_match_set_name_e1  #55 (line in Coconut source)
                    e2 = _coconut_match_set_name_e2  #55 (line in Coconut source)

                    return Failure((mappend)(e1, e2))  #55 (line in Coconut source)

            if not _coconut_match_check_2:  #56 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #56 (line in Coconut source)
                if TYPE_CHECKING:  #56 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #56 (line in Coconut source)
                    _coconut_match_set_name_other = _coconut_sentinel  #56 (line in Coconut source)
                    other = _coconut_sentinel  #56 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("other" in _coconut_match_kwargs)):  #56 (line in Coconut source)
                    _coconut_match_temp_21 = _coconut_match_args[0]  #56 (line in Coconut source)
                    _coconut_match_temp_22 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("other")  #56 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_21, Failure):  #56 (line in Coconut source)
                        _coconut_match_temp_23 = _coconut_match_temp_21 if _coconut_type(_coconut_match_temp_21) is Failure and _coconut.len(_coconut_match_temp_21) == 1 else _coconut_match_data_fields(_coconut_match_temp_21, Failure, 'Failure', 1)  #56 (line in Coconut source)
                        _coconut_match_set_name_other = _coconut_match_temp_22  #56 (line in Coconut source)
                        if _coconut_match_temp_23 is not None:  #56 (line in Coconut source)
                            if not _coconut_match_kwargs:  #56 (line in Coconut source)
                                _coconut_match_check_2 = True  #56 (line in Coconut source)
                if _coconut_match_check_2:  #56 (line in Coconut source)
                    other = _coconut_match_set_name_other  #56 (line in Coconut source)

                    return other  #56 (line in Coconut source)

            if not _coconut_match_check_2:  #57 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #57 (line in Coconut source)
                if TYPE_CHECKING:  #57 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #57 (line in Coconut source)
                    _coconut_match_set_name_v = _coconut_sentinel  #57 (line in Coconut source)
                    v = _coconut_sentinel  #57 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("v" not in _coconut_match_kwargs):  #57 (line in Coconut source)
                    _coconut_match_set_name_v = _coconut_match_args[0]  #57 (line in Coconut source)
                    if not _coconut_match_kwargs:  #57 (line in Coconut source)
                        _coconut_match_check_2 = True  #57 (line in Coconut source)
                if _coconut_match_check_2:  #57 (line in Coconut source)
                    v = _coconut_match_set_name_v  #57 (line in Coconut source)

                    return v  #57 (line in Coconut source)


            if _coconut_match_check_2 is False:  #53 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def __alt__:', _coconut_match_args, _coconut_match_kwargs)  #53 (line in Coconut source)




    @staticmethod  #59 (line in Coconut source)
    def __empty__() -> Validation[T.Any, T.Any]:  #60 (line in Coconut source)
        return Failure(mempty)  #60 (line in Coconut source)


    if TYPE_CHECKING:  #62 (line in Coconut source)
        def __mappend__(self: _coconut.typing.Union[Failure[_coconut_typevar_E_0, _coconut_typevar_A_0], Success[_coconut_typevar_E_0, _coconut_typevar_A_0]], other: Validation[_coconut_typevar_E_0, _coconut_typevar_A_0]) -> Validation[_coconut_typevar_E_0, _coconut_typevar_A_0]:  # pyright: ignore[reportGeneralTypeIssues]  #62 (line in Coconut source)

            return _coconut.typing.cast(_coconut.typing.Any, ...)  #62 (line in Coconut source)
        def _coconut_case_def_exhaustiveness_check_0_2(self: _coconut.typing.Union[Failure[_coconut_typevar_E_0, _coconut_typevar_A_0], Success[_coconut_typevar_E_0, _coconut_typevar_A_0]], other: Validation[_coconut_typevar_E_0, _coconut_typevar_A_0]) -> None:  # pyright: ignore[reportGeneralTypeIssues]  #62 (line in Coconut source)
            if _coconut.isinstance(self, Failure):  #62 (line in Coconut source)
                pass  #62 (line in Coconut source)
            elif _coconut.isinstance(self, Success):  #62 (line in Coconut source)
                _coconut.match_unhandled(self)  #62 (line in Coconut source)
                if _coconut.isinstance(other, Failure) or _coconut.isinstance(other, Success):  #62 (line in Coconut source)
                    pass  #62 (line in Coconut source)
                else:  #62 (line in Coconut source)
                    _coconut.match_must_be_total(other)  #62 (line in Coconut source)
            else:  #62 (line in Coconut source)
                _coconut.match_unhandled(self)  #62 (line in Coconut source)
                if _coconut.isinstance(other, Failure):  #62 (line in Coconut source)
                    pass  #62 (line in Coconut source)
                else:  #62 (line in Coconut source)
                    _coconut.match_must_be_total(other)  #62 (line in Coconut source)

    else:  #62 (line in Coconut source)
        @_coconut_match_params('2 self, other', {"other": 'Validation[_coconut_typevar_E_0, _coconut_typevar_A_0]', "return": 'Validation[_coconut_typevar_E_0, _coconut_typevar_A_0]'}, classdict=_coconut.locals())  #62 (line in Coconut source)
        def __mappend__(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #62 (line in Coconut source)

            _coconut_match_check_3 = False  # type: _coconut.bool  #62 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #62 (line in Coconut source)
            if _coconut_match_first_arg is not _coconut_sentinel:  #62 (line in Coconut source)
                _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #62 (line in Coconut source)
            if TYPE_CHECKING:  #62 (line in Coconut source)
                _coconut_match_args_orig = _coconut_match_args  #62 (line in Coconut source)
            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #62 (line in Coconut source)
            if not _coconut_match_check_3:  #64 (line in Coconut source)
                if TYPE_CHECKING:  #64 (line in Coconut source)
                    _coconut_match_set_name_e1 = _coconut_sentinel  #64 (line in Coconut source)
                    _coconut_match_set_name_e2 = _coconut_sentinel  #64 (line in Coconut source)
                    e1 = _coconut_sentinel  #64 (line in Coconut source)
                    e2 = _coconut_sentinel  #64 (line in Coconut source)
                if _coconut_match_args_len == 2:  #64 (line in Coconut source)
                    _coconut_match_temp_24 = _coconut_match_args[0]  #64 (line in Coconut source)
                    _coconut_match_temp_25 = _coconut_match_args[1]  #64 (line in Coconut source)
                    if (_coconut.isinstance(_coconut_match_temp_24, Failure)) and (_coconut.isinstance(_coconut_match_temp_25, Failure)):  #64 (line in Coconut source)
                        _coconut_match_temp_26 = _coconut_match_temp_24 if _coconut_type(_coconut_match_temp_24) is Failure and _coconut.len(_coconut_match_temp_24) == 1 else _coconut_match_data_fields(_coconut_match_temp_24, Failure, 'Failure', 1)  #64 (line in Coconut source)
                        _coconut_match_temp_27 = _coconut_match_temp_25 if _coconut_type(_coconut_match_temp_25) is Failure and _coconut.len(_coconut_match_temp_25) == 1 else _coconut_match_data_fields(_coconut_match_temp_25, Failure, 'Failure', 1)  #64 (line in Coconut source)
                        if (_coconut_match_temp_26 is not None) and (_coconut_match_temp_27 is not None):  #64 (line in Coconut source)
                            _coconut_match_set_name_e1 = _coconut_match_temp_26[0]  #64 (line in Coconut source)
                            _coconut_match_set_name_e2 = _coconut_match_temp_27[0]  #64 (line in Coconut source)
                            if not _coconut_match_kwargs:  #64 (line in Coconut source)
                                _coconut_match_check_3 = True  #64 (line in Coconut source)
                if _coconut_match_check_3:  #64 (line in Coconut source)
                    e1 = _coconut_match_set_name_e1  #64 (line in Coconut source)
                    e2 = _coconut_match_set_name_e2  #64 (line in Coconut source)

                    return Failure((mappend)(e1, e2))  #64 (line in Coconut source)

            if not _coconut_match_check_3:  #65 (line in Coconut source)
                if TYPE_CHECKING:  #65 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #65 (line in Coconut source)
                    _coconut_match_set_name_e = _coconut_sentinel  #65 (line in Coconut source)
                    e = _coconut_sentinel  #65 (line in Coconut source)
                if _coconut_match_args_len == 2:  #65 (line in Coconut source)
                    _coconut_match_temp_28 = _coconut_match_args[0]  #65 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_28, Failure):  #65 (line in Coconut source)
                        _coconut_match_temp_29 = _coconut_match_temp_28 if _coconut_type(_coconut_match_temp_28) is Failure and _coconut.len(_coconut_match_temp_28) == 1 else _coconut_match_data_fields(_coconut_match_temp_28, Failure, 'Failure', 1)  #65 (line in Coconut source)
                        if _coconut_match_temp_29 is not None:  #65 (line in Coconut source)
                            _coconut_match_set_name_e = _coconut_match_temp_29[0]  #65 (line in Coconut source)
                            if not _coconut_match_kwargs:  #65 (line in Coconut source)
                                _coconut_match_check_3 = True  #65 (line in Coconut source)
                if _coconut_match_check_3:  #65 (line in Coconut source)
                    e = _coconut_match_set_name_e  #65 (line in Coconut source)

                    return Failure(e)  #65 (line in Coconut source)

            if not _coconut_match_check_3:  #66 (line in Coconut source)
                if TYPE_CHECKING:  #66 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #66 (line in Coconut source)
                    _coconut_match_set_name_e = _coconut_sentinel  #66 (line in Coconut source)
                    e = _coconut_sentinel  #66 (line in Coconut source)
                if _coconut_match_args_len == 2:  #66 (line in Coconut source)
                    _coconut_match_temp_30 = _coconut_match_args[1]  #66 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_30, Failure):  #66 (line in Coconut source)
                        _coconut_match_temp_31 = _coconut_match_temp_30 if _coconut_type(_coconut_match_temp_30) is Failure and _coconut.len(_coconut_match_temp_30) == 1 else _coconut_match_data_fields(_coconut_match_temp_30, Failure, 'Failure', 1)  #66 (line in Coconut source)
                        if _coconut_match_temp_31 is not None:  #66 (line in Coconut source)
                            _coconut_match_set_name_e = _coconut_match_temp_31[0]  #66 (line in Coconut source)
                            if not _coconut_match_kwargs:  #66 (line in Coconut source)
                                _coconut_match_check_3 = True  #66 (line in Coconut source)
                if _coconut_match_check_3:  #66 (line in Coconut source)
                    e = _coconut_match_set_name_e  #66 (line in Coconut source)

                    return Failure(e)  #66 (line in Coconut source)

            if not _coconut_match_check_3:  #67 (line in Coconut source)
                if TYPE_CHECKING:  #67 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #67 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_sentinel  #67 (line in Coconut source)
                    _coconut_match_set_name_y = _coconut_sentinel  #67 (line in Coconut source)
                    x = _coconut_sentinel  #67 (line in Coconut source)
                    y = _coconut_sentinel  #67 (line in Coconut source)
                if _coconut_match_args_len == 2:  #67 (line in Coconut source)
                    _coconut_match_temp_32 = _coconut_match_args[0]  #67 (line in Coconut source)
                    _coconut_match_temp_33 = _coconut_match_args[1]  #67 (line in Coconut source)
                    if (_coconut.isinstance(_coconut_match_temp_32, Success)) and (_coconut.isinstance(_coconut_match_temp_33, Success)):  #67 (line in Coconut source)
                        _coconut_match_temp_34 = _coconut_match_temp_32 if _coconut_type(_coconut_match_temp_32) is Success and _coconut.len(_coconut_match_temp_32) == 1 else _coconut_match_data_fields(_coconut_match_temp_32, Success, 'Success', 1)  #67 (line in Coconut source)
                        _coconut_match_temp_35 = _coconut_match_temp_33 if _coconut_type(_coconut_match_temp_33) is Success and _coconut.len(_coconut_match_temp_33) == 1 else _coconut_match_data_fields(_coconut_match_temp_33, Success, 'Success', 1)  #67 (line in Coconut source)
                        if (_coconut_match_temp_34 is not None) and (_coconut_match_temp_35 is not None):  #67 (line in Coconut source)
                            _coconut_match_set_name_x = _coconut_match_temp_34[0]  #67 (line in Coconut source)
                            _coconut_match_set_name_y = _coconut_match_temp_35[0]  #67 (line in Coconut source)
                            if not _coconut_match_kwargs:  #67 (line in Coconut source)
                                _coconut_match_check_3 = True  #67 (line in Coconut source)
                if _coconut_match_check_3:  #67 (line in Coconut source)
                    x = _coconut_match_set_name_x  #67 (line in Coconut source)
                    y = _coconut_match_set_name_y  #67 (line in Coconut source)

                    return Success((mappend)(x, y))  #67 (line in Coconut source)


            if _coconut_match_check_3 is False:  #62 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def __mappend__:', _coconut_match_args, _coconut_match_kwargs)  #62 (line in Coconut source)




    @staticmethod  #69 (line in Coconut source)
    def __mempty__() -> Validation[T.Any, T.Any]:  #70 (line in Coconut source)
        return Success(mempty)  #70 (line in Coconut source)


    if TYPE_CHECKING:  #72 (line in Coconut source)
        def __bimap__(self: _coconut.typing.Union[Failure[_coconut_typevar_E_0, _coconut_typevar_A_0], Success[_coconut_typevar_E_0, _coconut_typevar_A_0]], f: _coconut.typing.Callable[[_coconut_typevar_E_0], _coconut_typevar_E2_0], g: _coconut.typing.Callable[[_coconut_typevar_A_0], _coconut_typevar_B_2]) -> Validation[_coconut_typevar_E2_0, _coconut_typevar_B_2]:  # pyright: ignore[reportGeneralTypeIssues]  #72 (line in Coconut source)

            return _coconut.typing.cast(_coconut.typing.Any, ...)  #72 (line in Coconut source)
        def _coconut_case_def_exhaustiveness_check_0_3(self: _coconut.typing.Union[Failure[_coconut_typevar_E_0, _coconut_typevar_A_0], Success[_coconut_typevar_E_0, _coconut_typevar_A_0]], f: _coconut.typing.Callable[[_coconut_typevar_E_0], _coconut_typevar_E2_0], g: _coconut.typing.Callable[[_coconut_typevar_A_0], _coconut_typevar_B_2]) -> None:  # pyright: ignore[reportGeneralTypeIssues]  #72 (line in Coconut source)
            if _coconut.isinstance(self, Failure) or _coconut.isinstance(self, Success):  #72 (line in Coconut source)
                pass  #72 (line in Coconut source)
            else:  #72 (line in Coconut source)
                _coconut.match_must_be_total(self)  #72 (line in Coconut source)

    else:  #72 (line in Coconut source)
        @_coconut_match_params('1 self, f, g')  #72 (line in Coconut source)
        def __bimap__(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #72 (line in Coconut source)

            _coconut_match_check_4 = False  # type: _coconut.bool  #72 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #72 (line in Coconut source)
            if _coconut_match_first_arg is not _coconut_sentinel:  #72 (line in Coconut source)
                _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #72 (line in Coconut source)
            if TYPE_CHECKING:  #72 (line in Coconut source)
                _coconut_match_args_orig = _coconut_match_args  #72 (line in Coconut source)
            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #72 (line in Coconut source)
            if not _coconut_match_check_4:  #74 (line in Coconut source)
                if TYPE_CHECKING:  #74 (line in Coconut source)
                    _coconut_match_set_name_e = _coconut_sentinel  #74 (line in Coconut source)
                    _coconut_match_set_name_f = _coconut_sentinel  #74 (line in Coconut source)
                    e = _coconut_sentinel  #74 (line in Coconut source)
                    f = _coconut_sentinel  #74 (line in Coconut source)
                if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("f" not in _coconut_match_kwargs):  #74 (line in Coconut source)
                    _coconut_match_temp_36 = _coconut_match_args[0]  #74 (line in Coconut source)
                    _coconut_match_set_name_f = _coconut_match_args[1]  #74 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_36, Failure):  #74 (line in Coconut source)
                        _coconut_match_temp_37 = _coconut_match_temp_36 if _coconut_type(_coconut_match_temp_36) is Failure and _coconut.len(_coconut_match_temp_36) == 1 else _coconut_match_data_fields(_coconut_match_temp_36, Failure, 'Failure', 1)  #74 (line in Coconut source)
                        if _coconut_match_temp_37 is not None:  #74 (line in Coconut source)
                            _coconut_match_set_name_e = _coconut_match_temp_37[0]  #74 (line in Coconut source)
                            if not _coconut_match_kwargs:  #74 (line in Coconut source)
                                _coconut_match_check_4 = True  #74 (line in Coconut source)
                if _coconut_match_check_4:  #74 (line in Coconut source)
                    e = _coconut_match_set_name_e  #74 (line in Coconut source)
                    f = _coconut_match_set_name_f  #74 (line in Coconut source)

                    return Failure(f(e))  #74 (line in Coconut source)

            if not _coconut_match_check_4:  #75 (line in Coconut source)
                if TYPE_CHECKING:  #75 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #75 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_sentinel  #75 (line in Coconut source)
                    _coconut_match_set_name_g = _coconut_sentinel  #75 (line in Coconut source)
                    x = _coconut_sentinel  #75 (line in Coconut source)
                    g = _coconut_sentinel  #75 (line in Coconut source)
                if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 2) != ("g" in _coconut_match_kwargs)):  #75 (line in Coconut source)
                    _coconut_match_temp_38 = _coconut_match_args[0]  #75 (line in Coconut source)
                    _coconut_match_temp_39 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("g")  #75 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_38, Success):  #75 (line in Coconut source)
                        _coconut_match_temp_40 = _coconut_match_temp_38 if _coconut_type(_coconut_match_temp_38) is Success and _coconut.len(_coconut_match_temp_38) == 1 else _coconut_match_data_fields(_coconut_match_temp_38, Success, 'Success', 1)  #75 (line in Coconut source)
                        _coconut_match_set_name_g = _coconut_match_temp_39  #75 (line in Coconut source)
                        if _coconut_match_temp_40 is not None:  #75 (line in Coconut source)
                            _coconut_match_set_name_x = _coconut_match_temp_40[0]  #75 (line in Coconut source)
                            if not _coconut_match_kwargs:  #75 (line in Coconut source)
                                _coconut_match_check_4 = True  #75 (line in Coconut source)
                if _coconut_match_check_4:  #75 (line in Coconut source)
                    x = _coconut_match_set_name_x  #75 (line in Coconut source)
                    g = _coconut_match_set_name_g  #75 (line in Coconut source)

                    return Success(g(x))  #75 (line in Coconut source)


            if _coconut_match_check_4 is False:  #72 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def __bimap__[E2, B]:', _coconut_match_args, _coconut_match_kwargs)  #72 (line in Coconut source)




    if TYPE_CHECKING:  #77 (line in Coconut source)
        def __toList__(self: _coconut.typing.Union[Failure[_coconut_typevar_E_0, _coconut_typevar_A_0], Success[_coconut_typevar_E_0, _coconut_typevar_A_0]]) -> _coconut.typing.Sequence[_coconut_typevar_A_0]:  # pyright: ignore[reportGeneralTypeIssues]  #77 (line in Coconut source)

            return _coconut.typing.cast(_coconut.typing.Any, ...)  #77 (line in Coconut source)
        def _coconut_case_def_exhaustiveness_check_0_4(self: _coconut.typing.Union[Failure[_coconut_typevar_E_0, _coconut_typevar_A_0], Success[_coconut_typevar_E_0, _coconut_typevar_A_0]]) -> None:  # pyright: ignore[reportGeneralTypeIssues]  #77 (line in Coconut source)
            if _coconut.isinstance(self, Success) or _coconut.isinstance(self, Failure):  #77 (line in Coconut source)
                pass  #77 (line in Coconut source)
            else:  #77 (line in Coconut source)
                _coconut.match_must_be_total(self)  #77 (line in Coconut source)

    else:  #77 (line in Coconut source)
        @_coconut_match_params('1 self', {"return": '_coconut.typing.Sequence[_coconut_typevar_A_0]'}, classdict=_coconut.locals())  #77 (line in Coconut source)
        def __toList__(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #77 (line in Coconut source)

            _coconut_match_check_5 = False  # type: _coconut.bool  #77 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #77 (line in Coconut source)
            if _coconut_match_first_arg is not _coconut_sentinel:  #77 (line in Coconut source)
                _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #77 (line in Coconut source)
            if TYPE_CHECKING:  #77 (line in Coconut source)
                _coconut_match_args_orig = _coconut_match_args  #77 (line in Coconut source)
            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #77 (line in Coconut source)
            if not _coconut_match_check_5:  #79 (line in Coconut source)
                if TYPE_CHECKING:  #79 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_sentinel  #79 (line in Coconut source)
                    x = _coconut_sentinel  #79 (line in Coconut source)
                if _coconut_match_args_len == 1:  #79 (line in Coconut source)
                    _coconut_match_temp_41 = _coconut_match_args[0]  #79 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_41, Success):  #79 (line in Coconut source)
                        _coconut_match_temp_42 = _coconut_match_temp_41 if _coconut_type(_coconut_match_temp_41) is Success and _coconut.len(_coconut_match_temp_41) == 1 else _coconut_match_data_fields(_coconut_match_temp_41, Success, 'Success', 1)  #79 (line in Coconut source)
                        if _coconut_match_temp_42 is not None:  #79 (line in Coconut source)
                            _coconut_match_set_name_x = _coconut_match_temp_42[0]  #79 (line in Coconut source)
                            if not _coconut_match_kwargs:  #79 (line in Coconut source)
                                _coconut_match_check_5 = True  #79 (line in Coconut source)
                if _coconut_match_check_5:  #79 (line in Coconut source)
                    x = _coconut_match_set_name_x  #79 (line in Coconut source)

                    return [x,]  #79 (line in Coconut source)

            if not _coconut_match_check_5:  #80 (line in Coconut source)
                if TYPE_CHECKING:  #80 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #80 (line in Coconut source)
                if _coconut_match_args_len == 1:  #80 (line in Coconut source)
                    _coconut_match_temp_43 = _coconut_match_args[0]  #80 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_43, Failure):  #80 (line in Coconut source)
                        _coconut_match_temp_44 = _coconut_match_temp_43 if _coconut_type(_coconut_match_temp_43) is Failure and _coconut.len(_coconut_match_temp_43) == 1 else _coconut_match_data_fields(_coconut_match_temp_43, Failure, 'Failure', 1)  #80 (line in Coconut source)
                        if _coconut_match_temp_44 is not None:  #80 (line in Coconut source)
                            if not _coconut_match_kwargs:  #80 (line in Coconut source)
                                _coconut_match_check_5 = True  #80 (line in Coconut source)
                if _coconut_match_check_5:  #80 (line in Coconut source)

                    return []  #80 (line in Coconut source)


            if _coconut_match_check_5 is False:  #77 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def __toList__:', _coconut_match_args, _coconut_match_kwargs)  #77 (line in Coconut source)




    if TYPE_CHECKING:  #82 (line in Coconut source)
        @_coconut_tco  #82 (line in Coconut source)
        def __traverse__(self: _coconut.typing.Union[Failure[_coconut_typevar_E_0, _coconut_typevar_A_0], Success[_coconut_typevar_E_0, _coconut_typevar_A_0]], func: _coconut.typing.Callable[[T.Any], T.Any]) -> T.Any:  # pyright: ignore[reportGeneralTypeIssues]  #82 (line in Coconut source)

            return _coconut.typing.cast(_coconut.typing.Any, ...)  #82 (line in Coconut source)
    else:  #82 (line in Coconut source)
        @_coconut_tco  #82 (line in Coconut source)
        @_coconut_match_params('1 self, func', {"func": '_coconut.typing.Callable[[T.Any], T.Any]', "return": 'T.Any'}, classdict=_coconut.locals())  #83 (line in Coconut source)
        def __traverse__(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #82 (line in Coconut source)

            _coconut_match_check_6 = False  # type: _coconut.bool  #82 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #82 (line in Coconut source)
            if _coconut_match_first_arg is not _coconut_sentinel:  #82 (line in Coconut source)
                _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #82 (line in Coconut source)
            if TYPE_CHECKING:  #82 (line in Coconut source)
                _coconut_match_args_orig = _coconut_match_args  #82 (line in Coconut source)
            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #82 (line in Coconut source)
            _coconut_match_kwargs_store = _coconut_match_kwargs  #82 (line in Coconut source)
            if not _coconut_match_check_6:  #84 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #84 (line in Coconut source)
                if TYPE_CHECKING:  #84 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_sentinel  #84 (line in Coconut source)
                    _coconut_match_set_name_func = _coconut_sentinel  #84 (line in Coconut source)
                    x = _coconut_sentinel  #84 (line in Coconut source)
                    func = _coconut_sentinel  #84 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("func" in _coconut_match_kwargs)):  #84 (line in Coconut source)
                    _coconut_match_temp_45 = _coconut_match_args[0]  #84 (line in Coconut source)
                    _coconut_match_temp_46 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("func")  #84 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_45, Success):  #84 (line in Coconut source)
                        _coconut_match_temp_47 = _coconut_match_temp_45 if _coconut_type(_coconut_match_temp_45) is Success and _coconut.len(_coconut_match_temp_45) == 1 else _coconut_match_data_fields(_coconut_match_temp_45, Success, 'Success', 1)  #84 (line in Coconut source)
                        _coconut_match_set_name_func = _coconut_match_temp_46  #84 (line in Coconut source)
                        if _coconut_match_temp_47 is not None:  #84 (line in Coconut source)
                            _coconut_match_set_name_x = _coconut_match_temp_47[0]  #84 (line in Coconut source)
                            if not _coconut_match_kwargs:  #84 (line in Coconut source)
                                _coconut_match_check_6 = True  #84 (line in Coconut source)
                if _coconut_match_check_6:  #84 (line in Coconut source)
                    x = _coconut_match_set_name_x  #84 (line in Coconut source)
                    func = _coconut_match_set_name_func  #84 (line in Coconut source)

                    return _coconut_tail_call_of((fmap))(Success, func(x))  #84 (line in Coconut source)

            if not _coconut_match_check_6:  #85 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #85 (line in Coconut source)
                if TYPE_CHECKING:  #85 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #85 (line in Coconut source)
                    _coconut_match_set_name_v = _coconut_sentinel  #85 (line in Coconut source)
                    v = _coconut_sentinel  #85 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("v" not in _coconut_match_kwargs):  #85 (line in Coconut source)
                    _coconut_match_set_name_v = _coconut_match_args[0]  #85 (line in Coconut source)
                    if not _coconut_match_kwargs:  #85 (line in Coconut source)
                        _coconut_match_check_6 = True  #85 (line in Coconut source)
                if _coconut_match_check_6:  #85 (line in Coconut source)
                    v = _coconut_match_set_name_v  #85 (line in Coconut source)

                    return _coconut_tail_call_of(pure)(v)  #85 (line in Coconut source)


            if _coconut_match_check_6 is False:  #82 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def __traverse__:', _coconut_match_args, _coconut_match_kwargs)  #82 (line in Coconut source)




    if TYPE_CHECKING:  #87 (line in Coconut source)
        @_coconut_tco  #87 (line in Coconut source)
        def __select__(self: _coconut.typing.Union[Failure[_coconut_typevar_E_0, _coconut_typevar_A_0], Success[_coconut_typevar_E_0, _coconut_typevar_A_0]], other: Validation[_coconut_typevar_E_0, T.Any]) -> Validation[_coconut_typevar_E_0, T.Any]:  # pyright: ignore[reportGeneralTypeIssues]  #87 (line in Coconut source)

            return _coconut.typing.cast(_coconut.typing.Any, ...)  #87 (line in Coconut source)
        def _coconut_case_def_exhaustiveness_check_0_5(self: _coconut.typing.Union[Failure[_coconut_typevar_E_0, _coconut_typevar_A_0], Success[_coconut_typevar_E_0, _coconut_typevar_A_0]], other: Validation[_coconut_typevar_E_0, T.Any]) -> None:  # pyright: ignore[reportGeneralTypeIssues]  #87 (line in Coconut source)
            if _coconut.isinstance(self, Failure) or _coconut.isinstance(self, Success):  #87 (line in Coconut source)
                pass  #87 (line in Coconut source)
            else:  #87 (line in Coconut source)
                _coconut.match_must_be_total(self)  #87 (line in Coconut source)

    else:  #87 (line in Coconut source)
        @_coconut_tco  #87 (line in Coconut source)
        @_coconut_match_params('1 self, other', {"other": 'Validation[_coconut_typevar_E_0, T.Any]', "return": 'Validation[_coconut_typevar_E_0, T.Any]'}, classdict=_coconut.locals())  #88 (line in Coconut source)
        def __select__(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #87 (line in Coconut source)

            _coconut_match_check_7 = False  # type: _coconut.bool  #87 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #87 (line in Coconut source)
            if _coconut_match_first_arg is not _coconut_sentinel:  #87 (line in Coconut source)
                _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #87 (line in Coconut source)
            if TYPE_CHECKING:  #87 (line in Coconut source)
                _coconut_match_args_orig = _coconut_match_args  #87 (line in Coconut source)
            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #87 (line in Coconut source)
            _coconut_match_kwargs_store = _coconut_match_kwargs  #87 (line in Coconut source)
            if not _coconut_match_check_7:  #89 (line in Coconut source)
                if TYPE_CHECKING:  #89 (line in Coconut source)
                    _coconut_match_set_name_e = _coconut_sentinel  #89 (line in Coconut source)
                    e = _coconut_sentinel  #89 (line in Coconut source)
                if _coconut_match_args_len == 2:  #89 (line in Coconut source)
                    _coconut_match_temp_48 = _coconut_match_args[0]  #89 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_48, Failure):  #89 (line in Coconut source)
                        _coconut_match_temp_49 = _coconut_match_temp_48 if _coconut_type(_coconut_match_temp_48) is Failure and _coconut.len(_coconut_match_temp_48) == 1 else _coconut_match_data_fields(_coconut_match_temp_48, Failure, 'Failure', 1)  #89 (line in Coconut source)
                        if _coconut_match_temp_49 is not None:  #89 (line in Coconut source)
                            _coconut_match_set_name_e = _coconut_match_temp_49[0]  #89 (line in Coconut source)
                            if not _coconut_match_kwargs:  #89 (line in Coconut source)
                                _coconut_match_check_7 = True  #89 (line in Coconut source)
                if _coconut_match_check_7:  #89 (line in Coconut source)
                    e = _coconut_match_set_name_e  #89 (line in Coconut source)

                    return Failure(e)  #89 (line in Coconut source)

            if not _coconut_match_check_7:  #90 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #90 (line in Coconut source)
                if TYPE_CHECKING:  #90 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #90 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_sentinel  #90 (line in Coconut source)
                    _coconut_match_set_name_other = _coconut_sentinel  #90 (line in Coconut source)
                    x = _coconut_sentinel  #90 (line in Coconut source)
                    other = _coconut_sentinel  #90 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("other" in _coconut_match_kwargs)):  #90 (line in Coconut source)
                    _coconut_match_temp_50 = _coconut_match_args[0]  #90 (line in Coconut source)
                    _coconut_match_temp_51 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("other")  #90 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_50, Success):  #90 (line in Coconut source)
                        _coconut_match_temp_52 = _coconut_match_temp_50 if _coconut_type(_coconut_match_temp_50) is Success and _coconut.len(_coconut_match_temp_50) == 1 else _coconut_match_data_fields(_coconut_match_temp_50, Success, 'Success', 1)  #90 (line in Coconut source)
                        _coconut_match_set_name_other = _coconut_match_temp_51  #90 (line in Coconut source)
                        if _coconut_match_temp_52 is not None:  #90 (line in Coconut source)
                            _coconut_match_temp_53 = _coconut_match_temp_52[0]  #90 (line in Coconut source)
                            if _coconut.isinstance(_coconut_match_temp_53, Left):  #90 (line in Coconut source)
                                _coconut_match_temp_54 = _coconut_match_fields(_coconut_match_temp_53, Left, 'Left', 1)  # type: _coconut_matched_fields  #90 (line in Coconut source)
                                if _coconut_match_temp_54 is not None:  #90 (line in Coconut source)
                                    _coconut_match_set_name_x = _coconut_match_temp_54[0]  #90 (line in Coconut source)
                                    if not _coconut_match_kwargs:  #90 (line in Coconut source)
                                        _coconut_match_check_7 = True  #90 (line in Coconut source)
                if _coconut_match_check_7:  #90 (line in Coconut source)
                    x = _coconut_match_set_name_x  #90 (line in Coconut source)
                    other = _coconut_match_set_name_other  #90 (line in Coconut source)

                    return _coconut_tail_call_of(other.__fmap__)(lambda f: f(x))  #90 (line in Coconut source)

            if not _coconut_match_check_7:  #91 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #91 (line in Coconut source)
                if TYPE_CHECKING:  #91 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #91 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_sentinel  #91 (line in Coconut source)
                    x = _coconut_sentinel  #91 (line in Coconut source)
                if _coconut_match_args_len == 2:  #91 (line in Coconut source)
                    _coconut_match_temp_55 = _coconut_match_args[0]  #91 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_55, Success):  #91 (line in Coconut source)
                        _coconut_match_temp_56 = _coconut_match_temp_55 if _coconut_type(_coconut_match_temp_55) is Success and _coconut.len(_coconut_match_temp_55) == 1 else _coconut_match_data_fields(_coconut_match_temp_55, Success, 'Success', 1)  #91 (line in Coconut source)
                        if _coconut_match_temp_56 is not None:  #91 (line in Coconut source)
                            _coconut_match_temp_57 = _coconut_match_temp_56[0]  #91 (line in Coconut source)
                            if _coconut.isinstance(_coconut_match_temp_57, Right):  #91 (line in Coconut source)
                                _coconut_match_temp_58 = _coconut_match_fields(_coconut_match_temp_57, Right, 'Right', 1)  # type: _coconut_matched_fields  #91 (line in Coconut source)
                                if _coconut_match_temp_58 is not None:  #91 (line in Coconut source)
                                    _coconut_match_set_name_x = _coconut_match_temp_58[0]  #91 (line in Coconut source)
                                    if not _coconut_match_kwargs:  #91 (line in Coconut source)
                                        _coconut_match_check_7 = True  #91 (line in Coconut source)
                if _coconut_match_check_7:  #91 (line in Coconut source)
                    x = _coconut_match_set_name_x  #91 (line in Coconut source)

                    return Success(x)  #91 (line in Coconut source)

            if not _coconut_match_check_7:  #92 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #92 (line in Coconut source)
                if TYPE_CHECKING:  #92 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #92 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_sentinel  #92 (line in Coconut source)
                    x = _coconut_sentinel  #92 (line in Coconut source)
                if _coconut_match_args_len == 2:  #92 (line in Coconut source)
                    _coconut_match_temp_59 = _coconut_match_args[0]  #92 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_59, Success):  #92 (line in Coconut source)
                        _coconut_match_temp_60 = _coconut_match_temp_59 if _coconut_type(_coconut_match_temp_59) is Success and _coconut.len(_coconut_match_temp_59) == 1 else _coconut_match_data_fields(_coconut_match_temp_59, Success, 'Success', 1)  #92 (line in Coconut source)
                        if _coconut_match_temp_60 is not None:  #92 (line in Coconut source)
                            _coconut_match_set_name_x = _coconut_match_temp_60[0]  #92 (line in Coconut source)
                            if not _coconut_match_kwargs:  #92 (line in Coconut source)
                                _coconut_match_check_7 = True  #92 (line in Coconut source)
                if _coconut_match_check_7:  #92 (line in Coconut source)
                    x = _coconut_match_set_name_x  #92 (line in Coconut source)

                    raise TypeError(f"select: expected an Either, but got {x!r}")  #93 (line in Coconut source)



            if _coconut_match_check_7 is False:  #87 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def __select__:', _coconut_match_args, _coconut_match_kwargs)  #87 (line in Coconut source)




    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #30 (line in Coconut source)
_coconut.class_named(_coconut_py_str('Validation'))(_coconut_union_Validation)  #30 (line in Coconut source)
if TYPE_CHECKING:  #34 (line in Coconut source)
    class _coconut_data_fields_Failure(_coconut.typing.Tuple['_coconut_typevar_E_0'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_E_0, _coconut_typevar_A_0]):  #34 (line in Coconut source)
        __match_args__ = ('error',)  #34 (line in Coconut source)
        def __new__(cls, error: '_coconut_typevar_E_0') -> 'Failure[_coconut_typevar_E_0, _coconut.typing.Any]':  #34 (line in Coconut source)
            raise _coconut.NotImplementedError()  #34 (line in Coconut source)
        @_coconut.property  #34 (line in Coconut source)
        def error(self) -> '_coconut_typevar_E_0':  #34 (line in Coconut source)
            raise _coconut.NotImplementedError()  #34 (line in Coconut source)
else:  #34 (line in Coconut source)
    class _coconut_data_fields_Failure(_coconut.typing.NamedTuple("Failure", [("error", '_coconut_typevar_E_0')]), _coconut.typing.Generic[_coconut_typevar_E_0, _coconut_typevar_A_0]):  #34 (line in Coconut source)
        __slots__ = ()  #34 (line in Coconut source)
class Failure(_coconut_union_Validation[_coconut_typevar_E_0, _coconut_typevar_A_0], _coconut_data_fields_Failure[_coconut_typevar_E_0, _coconut_typevar_A_0], _coconut.union_variant):  #34 (line in Coconut source)
    __slots__ = ()  #34 (line in Coconut source)
    _coconut_is_data = True  #34 (line in Coconut source)
    __match_args__ = ('error',)  #34 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #34 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #34 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #34 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #34 (line in Coconut source)
    def __eq__(self, other):  #34 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #34 (line in Coconut source)
    def __hash__(self):  #34 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #34 (line in Coconut source)
    if not TYPE_CHECKING:  #34 (line in Coconut source)
        error: _coconut_typevar_E_0  #34 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #34 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #34 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #34 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #34 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #34 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (error,) = _coconut.data_field_getters(1)  #34 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #34 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('error',))  #34 (line in Coconut source)
if TYPE_CHECKING:  #35 (line in Coconut source)
    class _coconut_data_fields_Success(_coconut.typing.Tuple['_coconut_typevar_A_0'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_E_0, _coconut_typevar_A_0]):  #35 (line in Coconut source)
        __match_args__ = ('value',)  #35 (line in Coconut source)
        def __new__(cls, value: '_coconut_typevar_A_0') -> 'Success[_coconut.typing.Any, _coconut_typevar_A_0]':  #35 (line in Coconut source)
            raise _coconut.NotImplementedError()  #35 (line in Coconut source)
        @_coconut.property  #35 (line in Coconut source)
        def value(self) -> '_coconut_typevar_A_0':  #35 (line in Coconut source)
            raise _coconut.NotImplementedError()  #35 (line in Coconut source)
else:  #35 (line in Coconut source)
    class _coconut_data_fields_Success(_coconut.typing.NamedTuple("Success", [("value", '_coconut_typevar_A_0')]), _coconut.typing.Generic[_coconut_typevar_E_0, _coconut_typevar_A_0]):  #35 (line in Coconut source)
        __slots__ = ()  #35 (line in Coconut source)
class Success(_coconut_union_Validation[_coconut_typevar_E_0, _coconut_typevar_A_0], _coconut_data_fields_Success[_coconut_typevar_E_0, _coconut_typevar_A_0], _coconut.union_variant):  #35 (line in Coconut source)
    __slots__ = ()  #35 (line in Coconut source)
    _coconut_is_data = True  #35 (line in Coconut source)
    __match_args__ = ('value',)  #35 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #35 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #35 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #35 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #35 (line in Coconut source)
    def __eq__(self, other):  #35 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #35 (line in Coconut source)
    def __hash__(self):  #35 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #35 (line in Coconut source)
    if not TYPE_CHECKING:  #35 (line in Coconut source)
        value: _coconut_typevar_A_0  #35 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #35 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #35 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #35 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #35 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #35 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (value,) = _coconut.data_field_getters(1)  #35 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #35 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('value',))  #35 (line in Coconut source)

if TYPE_CHECKING:  #30 (line in Coconut source)
    Validation = _coconut.typing.Union[Failure[_coconut_typevar_E_0, _coconut_typevar_A_0], Success[_coconut_typevar_E_0, _coconut_typevar_A_0]]  #30 (line in Coconut source)
else:  #30 (line in Coconut source)
    _coconut_union_Validation.__union_variants__ = (Failure, Success)  #30 (line in Coconut source)
    _coconut_union_Validation.__union__ = _coconut_union_Validation  #30 (line in Coconut source)
    Validation = _coconut_union_Validation  #30 (line in Coconut source)

deriving("Ord", "Read")(Validation)  #96 (line in Coconut source)


# Interface functions:


def isFailure(v: Validation[T.Any, T.Any]) -> bool:  #102 (line in Coconut source)
    """
    isFailure :: Validation e a -> Bool
    """  #105 (line in Coconut source)
    return (isinstance)(v, Failure)  #106 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(isFailure)  #102 (line in Coconut source)


def isSuccess(v: Validation[T.Any, T.Any]) -> bool:  #109 (line in Coconut source)
    """
    isSuccess :: Validation e a -> Bool
    """  #112 (line in Coconut source)
    return (isinstance)(v, Success)  #113 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(isSuccess)  #109 (line in Coconut source)


if TYPE_CHECKING:  #116 (line in Coconut source)
    _coconut_typevar_E_1 = _coconut.typing.TypeVar("_coconut_typevar_E_1", infer_variance=True)  #116 (line in Coconut source)
    _coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #116 (line in Coconut source)
    _coconut_typevar_B_3 = _coconut.typing.TypeVar("_coconut_typevar_B_3", infer_variance=True)  #116 (line in Coconut source)
    @_coconut_tco  #116 (line in Coconut source)
    def validation(f: _coconut.typing.Callable[[_coconut_typevar_E_1], _coconut_typevar_B_3], g: _coconut.typing.Callable[[_coconut_typevar_A_1], _coconut_typevar_B_3], v: Validation[_coconut_typevar_E_1, _coconut_typevar_A_1]) -> _coconut_typevar_B_3:  #116 (line in Coconut source)
        """
    validation :: (e -> x) -> (a -> x) -> Validation e a -> x
    """  #116 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #116 (line in Coconut source)
    def _coconut_case_def_exhaustiveness_check_0_6(f: _coconut.typing.Callable[[_coconut_typevar_E_1], _coconut_typevar_B_3], g: _coconut.typing.Callable[[_coconut_typevar_A_1], _coconut_typevar_B_3], v: Validation[_coconut_typevar_E_1, _coconut_typevar_A_1]) -> None:  #116 (line in Coconut source)
        if _coconut.isinstance(v, Failure) or _coconut.isinstance(v, Success):  #116 (line in Coconut source)
            pass  #116 (line in Coconut source)
        else:  #116 (line in Coconut source)
            _coconut.match_must_be_total(v)  #116 (line in Coconut source)

else:  #116 (line in Coconut source)
    @_coconut_tco  #116 (line in Coconut source)
    @_coconut_match_params('3 f, g, v')  #119 (line in Coconut source)
    def validation(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #116 (line in Coconut source)
        """
    validation :: (e -> x) -> (a -> x) -> Validation e a -> x
    """  #116 (line in Coconut source)

        _coconut_match_check_8 = False  # type: _coconut.bool  #116 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #116 (line in Coconut source)

        if TYPE_CHECKING:  #116 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #116 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #116 (line in Coconut source)
        if not _coconut_match_check_8:  #121 (line in Coconut source)
            if TYPE_CHECKING:  #121 (line in Coconut source)
                _coconut_match_set_name_f = _coconut_sentinel  #121 (line in Coconut source)
                _coconut_match_set_name_e = _coconut_sentinel  #121 (line in Coconut source)
                f = _coconut_sentinel  #121 (line in Coconut source)
                e = _coconut_sentinel  #121 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("f" not in _coconut_match_kwargs):  #121 (line in Coconut source)
                _coconut_match_set_name_f = _coconut_match_args[0]  #121 (line in Coconut source)
                _coconut_match_temp_61 = _coconut_match_args[2]  #121 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_61, Failure):  #121 (line in Coconut source)
                    _coconut_match_temp_62 = _coconut_match_temp_61 if _coconut_type(_coconut_match_temp_61) is Failure and _coconut.len(_coconut_match_temp_61) == 1 else _coconut_match_data_fields(_coconut_match_temp_61, Failure, 'Failure', 1)  #121 (line in Coconut source)
                    if _coconut_match_temp_62 is not None:  #121 (line in Coconut source)
                        _coconut_match_set_name_e = _coconut_match_temp_62[0]  #121 (line in Coconut source)
                        if not _coconut_match_kwargs:  #121 (line in Coconut source)
                            _coconut_match_check_8 = True  #121 (line in Coconut source)
            if _coconut_match_check_8:  #121 (line in Coconut source)
                f = _coconut_match_set_name_f  #121 (line in Coconut source)
                e = _coconut_match_set_name_e  #121 (line in Coconut source)

                return _coconut_tail_call_of(f)(e)  #121 (line in Coconut source)

        if not _coconut_match_check_8:  #122 (line in Coconut source)
            if TYPE_CHECKING:  #122 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #122 (line in Coconut source)
                _coconut_match_set_name_g = _coconut_sentinel  #122 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  #122 (line in Coconut source)
                g = _coconut_sentinel  #122 (line in Coconut source)
                x = _coconut_sentinel  #122 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("g" not in _coconut_match_kwargs):  #122 (line in Coconut source)
                _coconut_match_set_name_g = _coconut_match_args[1]  #122 (line in Coconut source)
                _coconut_match_temp_63 = _coconut_match_args[2]  #122 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_63, Success):  #122 (line in Coconut source)
                    _coconut_match_temp_64 = _coconut_match_temp_63 if _coconut_type(_coconut_match_temp_63) is Success and _coconut.len(_coconut_match_temp_63) == 1 else _coconut_match_data_fields(_coconut_match_temp_63, Success, 'Success', 1)  #122 (line in Coconut source)
                    if _coconut_match_temp_64 is not None:  #122 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_64[0]  #122 (line in Coconut source)
                        if not _coconut_match_kwargs:  #122 (line in Coconut source)
                            _coconut_match_check_8 = True  #122 (line in Coconut source)
            if _coconut_match_check_8:  #122 (line in Coconut source)
                g = _coconut_match_set_name_g  #122 (line in Coconut source)
                x = _coconut_match_set_name_x  #122 (line in Coconut source)

                return _coconut_tail_call_of(g)(x)  #122 (line in Coconut source)



        if _coconut_match_check_8 is False:  #116 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def validation[E, A, B]:', _coconut_match_args, _coconut_match_kwargs)  #116 (line in Coconut source)




_coconut_typevar_E_2 = _coconut.typing.TypeVar("_coconut_typevar_E_2", infer_variance=True)  #125 (line in Coconut source)
_coconut_typevar_A_2 = _coconut.typing.TypeVar("_coconut_typevar_A_2", infer_variance=True)  #125 (line in Coconut source)

def failures(vs: _coconut.typing.Iterable[Validation[_coconut_typevar_E_2, _coconut_typevar_A_2]]) -> T.List[_coconut_typevar_E_2]:  #125 (line in Coconut source)
    """
    failures :: [Validation e a] -> [e]
    """  #128 (line in Coconut source)
    return [v.error for v in vs if (isinstance)(v, Failure)]  #129 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(failures)  #125 (line in Coconut source)


_coconut_typevar_E_3 = _coconut.typing.TypeVar("_coconut_typevar_E_3", infer_variance=True)  #132 (line in Coconut source)
_coconut_typevar_A_3 = _coconut.typing.TypeVar("_coconut_typevar_A_3", infer_variance=True)  #132 (line in Coconut source)

def successes(vs: _coconut.typing.Iterable[Validation[_coconut_typevar_E_3, _coconut_typevar_A_3]]) -> T.List[_coconut_typevar_A_3]:  #132 (line in Coconut source)
    """
    successes :: [Validation e a] -> [a]
    """  #135 (line in Coconut source)
    return [v.value for v in vs if (isinstance)(v, Success)]  #136 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(successes)  #132 (line in Coconut source)


_coconut_typevar_E_4 = _coconut.typing.TypeVar("_coconut_typevar_E_4", infer_variance=True)  #139 (line in Coconut source)
_coconut_typevar_A_4 = _coconut.typing.TypeVar("_coconut_typevar_A_4", infer_variance=True)  #139 (line in Coconut source)

def partitionValidations(vs: _coconut.typing.Iterable[Validation[_coconut_typevar_E_4, _coconut_typevar_A_4]]) -> (_coconut.typing.Tuple[T.List[_coconut_typevar_E_4], T.List[_coconut_typevar_A_4]]):  #139 (line in Coconut source)
    """
    partitionValidations :: [Validation e a] -> ([e], [a])
    """  #142 (line in Coconut source)
    _coconut_where_items_0 = list(vs)  #144 (line in Coconut source)


    return (failures(_coconut_where_items_0), successes(_coconut_where_items_0))  #143 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(partitionValidations)  #139 (line in Coconut source)


_coconut_typevar_E_5 = _coconut.typing.TypeVar("_coconut_typevar_E_5", infer_variance=True)  #147 (line in Coconut source)
_coconut_typevar_A_5 = _coconut.typing.TypeVar("_coconut_typevar_A_5", infer_variance=True)  #147 (line in Coconut source)

def fromFailure(default: _coconut_typevar_E_5, v: Validation[_coconut_typevar_E_5, _coconut_typevar_A_5]) -> _coconut_typevar_E_5:  #147 (line in Coconut source)
    """
    fromFailure :: e -> Validation e a -> e
    """  #150 (line in Coconut source)
    return v.error if (isinstance)(v, Failure) else default  #151 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fromFailure)  #147 (line in Coconut source)


_coconut_typevar_E_6 = _coconut.typing.TypeVar("_coconut_typevar_E_6", infer_variance=True)  #154 (line in Coconut source)
_coconut_typevar_A_6 = _coconut.typing.TypeVar("_coconut_typevar_A_6", infer_variance=True)  #154 (line in Coconut source)

def fromSuccess(default: _coconut_typevar_A_6, v: Validation[_coconut_typevar_E_6, _coconut_typevar_A_6]) -> _coconut_typevar_A_6:  #154 (line in Coconut source)
    """
    fromSuccess :: a -> Validation e a -> a
    """  #157 (line in Coconut source)
    return v.value if (isinstance)(v, Success) else default  #158 (line in Coconut source)


# Failures in a list, so that they can be combined:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fromSuccess)  #154 (line in Coconut source)


_coconut_typevar_E_7 = _coconut.typing.TypeVar("_coconut_typevar_E_7", infer_variance=True)  #164 (line in Coconut source)

def failure(e: _coconut_typevar_E_7) -> Validation[T.List[_coconut_typevar_E_7], T.Any]:  #164 (line in Coconut source)
    """
    failure :: e -> Validation (NonEmpty e) a
    """  #167 (line in Coconut source)
    return Failure([e,])  #168 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(failure)  #164 (line in Coconut source)


_coconut_typevar_E_8 = _coconut.typing.TypeVar("_coconut_typevar_E_8", infer_variance=True)  #171 (line in Coconut source)

@_coconut_tco  #171 (line in Coconut source)
def failureIf(cond: bool, e: _coconut_typevar_E_8) -> Validation[T.List[_coconut_typevar_E_8], Unit]:  #171 (line in Coconut source)
    """
    failureIf :: Bool -> e -> Validation (NonEmpty e) ()
    """  #174 (line in Coconut source)
    if cond:  #175 (line in Coconut source)
        return _coconut_tail_call_of(failure)(e)  #175 (line in Coconut source)
    return Success(())  #175 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(failureIf)  #171 (line in Coconut source)


_coconut_typevar_E_9 = _coconut.typing.TypeVar("_coconut_typevar_E_9", infer_variance=True)  #178 (line in Coconut source)

@_coconut_tco  #178 (line in Coconut source)
def failureUnless(cond: bool, e: _coconut_typevar_E_9) -> Validation[T.List[_coconut_typevar_E_9], Unit]:  #178 (line in Coconut source)
    """
    failureUnless :: Bool -> e -> Validation (NonEmpty e) ()
    """  #181 (line in Coconut source)
    if cond:  #182 (line in Coconut source)
        return Success(())  #182 (line in Coconut source)
    return _coconut_tail_call_of(failure)(e)  #182 (line in Coconut source)


# Conversions:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(failureUnless)  #178 (line in Coconut source)


if TYPE_CHECKING:  #188 (line in Coconut source)
    _coconut_typevar_E_10 = _coconut.typing.TypeVar("_coconut_typevar_E_10", infer_variance=True)  #188 (line in Coconut source)
    _coconut_typevar_A_7 = _coconut.typing.TypeVar("_coconut_typevar_A_7", infer_variance=True)  #188 (line in Coconut source)
    @_coconut_tco  #188 (line in Coconut source)
    def validationToEither(v: Validation[_coconut_typevar_E_10, _coconut_typevar_A_7]) -> Either[_coconut_typevar_E_10, _coconut_typevar_A_7]:  #188 (line in Coconut source)
        """
    validationToEither :: Validation e a -> Either e a
    """  #188 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #188 (line in Coconut source)
    def _coconut_case_def_exhaustiveness_check_0_7(v: Validation[_coconut_typevar_E_10, _coconut_typevar_A_7]) -> None:  #188 (line in Coconut source)
        if _coconut.isinstance(v, Failure) or _coconut.isinstance(v, Success):  #188 (line in Coconut source)
            pass  #188 (line in Coconut source)
        else:  #188 (line in Coconut source)
            _coconut.match_must_be_total(v)  #188 (line in Coconut source)

else:  #188 (line in Coconut source)
    @_coconut_tco  #188 (line in Coconut source)
    @_coconut_match_params('1 v')  #191 (line in Coconut source)
    def validationToEither(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #188 (line in Coconut source)
        """
    validationToEither :: Validation e a -> Either e a
    """  #188 (line in Coconut source)

        _coconut_match_check_9 = False  # type: _coconut.bool  #188 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #188 (line in Coconut source)

        if TYPE_CHECKING:  #188 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #188 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #188 (line in Coconut source)
        if not _coconut_match_check_9:  #193 (line in Coconut source)
            if TYPE_CHECKING:  #193 (line in Coconut source)
                _coconut_match_set_name_e = _coconut_sentinel  #193 (line in Coconut source)
                e = _coconut_sentinel  #193 (line in Coconut source)
            if _coconut_match_args_len == 1:  #193 (line in Coconut source)
                _coconut_match_temp_65 = _coconut_match_args[0]  #193 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_65, Failure):  #193 (line in Coconut source)
                    _coconut_match_temp_66 = _coconut_match_temp_65 if _coconut_type(_coconut_match_temp_65) is Failure and _coconut.len(_coconut_match_temp_65) == 1 else _coconut_match_data_fields(_coconut_match_temp_65, Failure, 'Failure', 1)  #193 (line in Coconut source)
                    if _coconut_match_temp_66 is not None:  #193 (line in Coconut source)
                        _coconut_match_set_name_e = _coconut_match_temp_66[0]  #193 (line in Coconut source)
                        if not _coconut_match_kwargs:  #193 (line in Coconut source)
                            _coconut_match_check_9 = True  #193 (line in Coconut source)
            if _coconut_match_check_9:  #193 (line in Coconut source)
                e = _coconut_match_set_name_e  #193 (line in Coconut source)

                return _coconut_tail_call_of(Left)(e)  #193 (line in Coconut source)

        if not _coconut_match_check_9:  #194 (line in Coconut source)
            if TYPE_CHECKING:  #194 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #194 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  #194 (line in Coconut source)
                x = _coconut_sentinel  #194 (line in Coconut source)
            if _coconut_match_args_len == 1:  #194 (line in Coconut source)
                _coconut_match_temp_67 = _coconut_match_args[0]  #194 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_67, Success):  #194 (line in Coconut source)
                    _coconut_match_temp_68 = _coconut_match_temp_67 if _coconut_type(_coconut_match_temp_67) is Success and _coconut.len(_coconut_match_temp_67) == 1 else _coconut_match_data_fields(_coconut_match_temp_67, Success, 'Success', 1)  #194 (line in Coconut source)
                    if _coconut_match_temp_68 is not None:  #194 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_68[0]  #194 (line in Coconut source)
                        if not _coconut_match_kwargs:  #194 (line in Coconut source)
                            _coconut_match_check_9 = True  #194 (line in Coconut source)
            if _coconut_match_check_9:  #194 (line in Coconut source)
                x = _coconut_match_set_name_x  #194 (line in Coconut source)

                return _coconut_tail_call_of(Right)(x)  #194 (line in Coconut source)



        if _coconut_match_check_9 is False:  #188 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def validationToEither[E, A]:', _coconut_match_args, _coconut_match_kwargs)  #188 (line in Coconut source)




if TYPE_CHECKING:  #197 (line in Coconut source)
    _coconut_typevar_E_11 = _coconut.typing.TypeVar("_coconut_typevar_E_11", infer_variance=True)  #197 (line in Coconut source)
    _coconut_typevar_A_8 = _coconut.typing.TypeVar("_coconut_typevar_A_8", infer_variance=True)  #197 (line in Coconut source)
    def eitherToValidation(e: Either[_coconut_typevar_E_11, _coconut_typevar_A_8]) -> Validation[_coconut_typevar_E_11, _coconut_typevar_A_8]:  #197 (line in Coconut source)
        """
    eitherToValidation :: Either e a -> Validation e a
    """  #197 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #197 (line in Coconut source)
    def _coconut_case_def_exhaustiveness_check_0_8(e: Either[_coconut_typevar_E_11, _coconut_typevar_A_8]) -> None:  #197 (line in Coconut source)
        if _coconut.isinstance(e, _coconut.unhandled_data_type(Left, 1)[0] or Left) or _coconut.isinstance(e, _coconut.unhandled_data_type(Right, 1)[0] or Right):  #197 (line in Coconut source)
            pass  #197 (line in Coconut source)
        else:  #197 (line in Coconut source)
            _coconut.match_must_be_total(e)  #197 (line in Coconut source)

else:  #197 (line in Coconut source)
    @_coconut_match_params('1 e')  #197 (line in Coconut source)
    def eitherToValidation(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #197 (line in Coconut source)
        """
    eitherToValidation :: Either e a -> Validation e a
    """  #197 (line in Coconut source)

        _coconut_match_check_10 = False  # type: _coconut.bool  #197 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #197 (line in Coconut source)

        if TYPE_CHECKING:  #197 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #197 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #197 (line in Coconut source)
        if not _coconut_match_check_10:  #202 (line in Coconut source)
            if TYPE_CHECKING:  #202 (line in Coconut source)
                _coconut_match_set_name_e = _coconut_sentinel  #202 (line in Coconut source)
                e = _coconut_sentinel  #202 (line in Coconut source)
            if _coconut_match_args_len == 1:  #202 (line in Coconut source)
                _coconut_match_temp_69 = _coconut_match_args[0]  #202 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_69, Left):  #202 (line in Coconut source)
                    _coconut_match_temp_70 = _coconut_match_fields(_coconut_match_temp_69, Left, 'Left', 1)  # type: _coconut_matched_fields  #202 (line in Coconut source)
                    if _coconut_match_temp_70 is not None:  #202 (line in Coconut source)
                        _coconut_match_set_name_e = _coconut_match_temp_70[0]  #202 (line in Coconut source)
                        if not _coconut_match_kwargs:  #202 (line in Coconut source)
                            _coconut_match_check_10 = True  #202 (line in Coconut source)
            if _coconut_match_check_10:  #202 (line in Coconut source)
                e = _coconut_match_set_name_e  #202 (line in Coconut source)

                return Failure(e)  #202 (line in Coconut source)

        if not _coconut_match_check_10:  #203 (line in Coconut source)
            if TYPE_CHECKING:  #203 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #203 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  #203 (line in Coconut source)
                x = _coconut_sentinel  #203 (line in Coconut source)
            if _coconut_match_args_len == 1:  #203 (line in Coconut source)
                _coconut_match_temp_71 = _coconut_match_args[0]  #203 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_71, Right):  #203 (line in Coconut source)
                    _coconut_match_temp_72 = _coconut_match_fields(_coconut_match_temp_71, Right, 'Right', 1)  # type: _coconut_matched_fields  #203 (line in Coconut source)
                    if _coconut_match_temp_72 is not None:  #203 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_72[0]  #203 (line in Coconut source)
                        if not _coconut_match_kwargs:  #203 (line in Coconut source)
                            _coconut_match_check_10 = True  #203 (line in Coconut source)
            if _coconut_match_check_10:  #203 (line in Coconut source)
                x = _coconut_match_set_name_x  #203 (line in Coconut source)

                return Success(x)  #203 (line in Coconut source)


# Combinators:



        if _coconut_match_check_10 is False:  #197 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def eitherToValidation[E, A]:', _coconut_match_args, _coconut_match_kwargs)  #197 (line in Coconut source)




_coconut_typevar_E_12 = _coconut.typing.TypeVar("_coconut_typevar_E_12", infer_variance=True)  #209 (line in Coconut source)
_coconut_typevar_A_9 = _coconut.typing.TypeVar("_coconut_typevar_A_9", infer_variance=True)  #209 (line in Coconut source)

def validateAll(checks: _coconut.typing.Iterable[(_coconut.typing.Callable[[_coconut_typevar_A_9], Validation[_coconut_typevar_E_12, T.Any]])], x: _coconut_typevar_A_9) -> Validation[_coconut_typevar_E_12, _coconut_typevar_A_9]:  #209 (line in Coconut source)
    """
    validateAll :: (Foldable f, Semigroup e) => f (a -> Validation e b) -> a -> Validation e a
    -- x if it passes every check, and what every one that it doesn't pass
    --  says if not
    """  #214 (line in Coconut source)
    _coconut_where_errors_0 = failures((check(x) for check in checks))  #216 (line in Coconut source)


    return (Failure)(reduce(mappend, _coconut_where_errors_0)) if _coconut_where_errors_0 else Success(x)  #215 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(validateAll)  #209 (line in Coconut source)


if TYPE_CHECKING:  #219 (line in Coconut source)
    @_coconut_tco  #219 (line in Coconut source)
    def whenSuccess(default: T.Any, v: Validation[T.Any, T.Any], func: _coconut.typing.Callable[[T.Any], T.Any]) -> T.Any:  #219 (line in Coconut source)
        """
    whenSuccess :: Applicative f => x -> Validation e a -> (a -> f x) -> f x
    """  #219 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #219 (line in Coconut source)
    def _coconut_case_def_exhaustiveness_check_0_9(default: T.Any, v: Validation[T.Any, T.Any], func: _coconut.typing.Callable[[T.Any], T.Any]) -> None:  #219 (line in Coconut source)
        if _coconut.isinstance(v, Success) or _coconut.isinstance(v, Failure):  #219 (line in Coconut source)
            pass  #219 (line in Coconut source)
        else:  #219 (line in Coconut source)
            _coconut.match_must_be_total(v)  #219 (line in Coconut source)

else:  #219 (line in Coconut source)
    @_coconut_tco  #219 (line in Coconut source)
    @_coconut_match_params('2 default, v, func', {"default": 'T.Any', "v": 'Validation[T.Any, T.Any]', "func": '_coconut.typing.Callable[[T.Any], T.Any]', "return": 'T.Any'})  #222 (line in Coconut source)
    def whenSuccess(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #219 (line in Coconut source)
        """
    whenSuccess :: Applicative f => x -> Validation e a -> (a -> f x) -> f x
    """  #219 (line in Coconut source)

        _coconut_match_check_11 = False  # type: _coconut.bool  #219 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #219 (line in Coconut source)

        if TYPE_CHECKING:  #219 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #219 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #219 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #219 (line in Coconut source)
        if not _coconut_match_check_11:  #224 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #224 (line in Coconut source)
            if TYPE_CHECKING:  #224 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  #224 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_sentinel  #224 (line in Coconut source)
                x = _coconut_sentinel  #224 (line in Coconut source)
                func = _coconut_sentinel  #224 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 2) != ("func" in _coconut_match_kwargs)):  #224 (line in Coconut source)
                _coconut_match_temp_73 = _coconut_match_args[1]  #224 (line in Coconut source)
                _coconut_match_temp_74 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("func")  #224 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_73, Success):  #224 (line in Coconut source)
                    _coconut_match_temp_75 = _coconut_match_temp_73 if _coconut_type(_coconut_match_temp_73) is Success and _coconut.len(_coconut_match_temp_73) == 1 else _coconut_match_data_fields(_coconut_match_temp_73, Success, 'Success', 1)  #224 (line in Coconut source)
                    _coconut_match_set_name_func = _coconut_match_temp_74  #224 (line in Coconut source)
                    if _coconut_match_temp_75 is not None:  #224 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_75[0]  #224 (line in Coconut source)
                        if not _coconut_match_kwargs:  #224 (line in Coconut source)
                            _coconut_match_check_11 = True  #224 (line in Coconut source)
            if _coconut_match_check_11:  #224 (line in Coconut source)
                x = _coconut_match_set_name_x  #224 (line in Coconut source)
                func = _coconut_match_set_name_func  #224 (line in Coconut source)

                return _coconut_tail_call_of(func)(x)  #224 (line in Coconut source)

        if not _coconut_match_check_11:  #225 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #225 (line in Coconut source)
            if TYPE_CHECKING:  #225 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #225 (line in Coconut source)
                _coconut_match_set_name_default = _coconut_sentinel  #225 (line in Coconut source)
                default = _coconut_sentinel  #225 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("default" not in _coconut_match_kwargs):  #225 (line in Coconut source)
                _coconut_match_set_name_default = _coconut_match_args[0]  #225 (line in Coconut source)
                _coconut_match_temp_76 = _coconut_match_args[1]  #225 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_76, Failure):  #225 (line in Coconut source)
                    _coconut_match_temp_77 = _coconut_match_temp_76 if _coconut_type(_coconut_match_temp_76) is Failure and _coconut.len(_coconut_match_temp_76) == 1 else _coconut_match_data_fields(_coconut_match_temp_76, Failure, 'Failure', 1)  #225 (line in Coconut source)
                    if _coconut_match_temp_77 is not None:  #225 (line in Coconut source)
                        if not _coconut_match_kwargs:  #225 (line in Coconut source)
                            _coconut_match_check_11 = True  #225 (line in Coconut source)
            if _coconut_match_check_11:  #225 (line in Coconut source)
                default = _coconut_match_set_name_default  #225 (line in Coconut source)

                return _coconut_tail_call_of(pure)(default)  #225 (line in Coconut source)



        if _coconut_match_check_11 is False:  #219 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def whenSuccess:', _coconut_match_args, _coconut_match_kwargs)  #219 (line in Coconut source)




if TYPE_CHECKING:  #228 (line in Coconut source)
    @_coconut_tco  #228 (line in Coconut source)
    def whenFailure(default: T.Any, v: Validation[T.Any, T.Any], func: _coconut.typing.Callable[[T.Any], T.Any]) -> T.Any:  #228 (line in Coconut source)
        """
    whenFailure :: Applicative f => x -> Validation e a -> (e -> f x) -> f x
    """  #228 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #228 (line in Coconut source)
    def _coconut_case_def_exhaustiveness_check_0_10(default: T.Any, v: Validation[T.Any, T.Any], func: _coconut.typing.Callable[[T.Any], T.Any]) -> None:  #228 (line in Coconut source)
        if _coconut.isinstance(v, Failure) or _coconut.isinstance(v, Success):  #228 (line in Coconut source)
            pass  #228 (line in Coconut source)
        else:  #228 (line in Coconut source)
            _coconut.match_must_be_total(v)  #228 (line in Coconut source)

else:  #228 (line in Coconut source)
    @_coconut_tco  #228 (line in Coconut source)
    @_coconut_match_params('2 default, v, func', {"default": 'T.Any', "v": 'Validation[T.Any, T.Any]', "func": '_coconut.typing.Callable[[T.Any], T.Any]', "return": 'T.Any'})  #231 (line in Coconut source)
    def whenFailure(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #228 (line in Coconut source)
        """
    whenFailure :: Applicative f => x -> Validation e a -> (e -> f x) -> f x
    """  #228 (line in Coconut source)

        _coconut_match_check_12 = False  # type: _coconut.bool  #228 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #228 (line in Coconut source)

        if TYPE_CHECKING:  #228 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #228 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #228 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #228 (line in Coconut source)
        if not _coconut_match_check_12:  #233 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #233 (line in Coconut source)
            if TYPE_CHECKING:  #233 (line in Coconut source)
                _coconut_match_set_name_e = _coconut_sentinel  #233 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_sentinel  #233 (line in Coconut source)
                e = _coconut_sentinel  #233 (line in Coconut source)
                func = _coconut_sentinel  #233 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 2) != ("func" in _coconut_match_kwargs)):  #233 (line in Coconut source)
                _coconut_match_temp_78 = _coconut_match_args[1]  #233 (line in Coconut source)
                _coconut_match_temp_79 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("func")  #233 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_78, Failure):  #233 (line in Coconut source)
                    _coconut_match_temp_80 = _coconut_match_temp_78 if _coconut_type(_coconut_match_temp_78) is Failure and _coconut.len(_coconut_match_temp_78) == 1 else _coconut_match_data_fields(_coconut_match_temp_78, Failure, 'Failure', 1)  #233 (line in Coconut source)
                    _coconut_match_set_name_func = _coconut_match_temp_79  #233 (line in Coconut source)
                    if _coconut_match_temp_80 is not None:  #233 (line in Coconut source)
                        _coconut_match_set_name_e = _coconut_match_temp_80[0]  #233 (line in Coconut source)
                        if not _coconut_match_kwargs:  #233 (line in Coconut source)
                            _coconut_match_check_12 = True  #233 (line in Coconut source)
            if _coconut_match_check_12:  #233 (line in Coconut source)
                e = _coconut_match_set_name_e  #233 (line in Coconut source)
                func = _coconut_match_set_name_func  #233 (line in Coconut source)

                return _coconut_tail_call_of(func)(e)  #233 (line in Coconut source)

        if not _coconut_match_check_12:  #234 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #234 (line in Coconut source)
            if TYPE_CHECKING:  #234 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #234 (line in Coconut source)
                _coconut_match_set_name_default = _coconut_sentinel  #234 (line in Coconut source)
                default = _coconut_sentinel  #234 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("default" not in _coconut_match_kwargs):  #234 (line in Coconut source)
                _coconut_match_set_name_default = _coconut_match_args[0]  #234 (line in Coconut source)
                _coconut_match_temp_81 = _coconut_match_args[1]  #234 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_81, Success):  #234 (line in Coconut source)
                    _coconut_match_temp_82 = _coconut_match_temp_81 if _coconut_type(_coconut_match_temp_81) is Success and _coconut.len(_coconut_match_temp_81) == 1 else _coconut_match_data_fields(_coconut_match_temp_81, Success, 'Success', 1)  #234 (line in Coconut source)
                    if _coconut_match_temp_82 is not None:  #234 (line in Coconut source)
                        if not _coconut_match_kwargs:  #234 (line in Coconut source)
                            _coconut_match_check_12 = True  #234 (line in Coconut source)
            if _coconut_match_check_12:  #234 (line in Coconut source)
                default = _coconut_match_set_name_default  #234 (line in Coconut source)

                return _coconut_tail_call_of(pure)(default)  #234 (line in Coconut source)



        if _coconut_match_check_12 is False:  #228 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def whenFailure:', _coconut_match_args, _coconut_match_kwargs)  #228 (line in Coconut source)




@_coconut_tco  #237 (line in Coconut source)
def whenSuccess_(v: Validation[T.Any, T.Any], func: _coconut.typing.Callable[[T.Any], T.Any]) -> T.Any:  #237 (line in Coconut source)
    """
    whenSuccess_ :: Applicative f => Validation e a -> (a -> f ()) -> f ()
    """  #240 (line in Coconut source)
    return _coconut_tail_call_of(whenSuccess)((), v, func)  #241 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(whenSuccess_)  #237 (line in Coconut source)


@_coconut_tco  #244 (line in Coconut source)
def whenFailure_(v: Validation[T.Any, T.Any], func: _coconut.typing.Callable[[T.Any], T.Any]) -> T.Any:  #244 (line in Coconut source)
    """
    whenFailure_ :: Applicative f => Validation e a -> (e -> f ()) -> f ()
    """  #247 (line in Coconut source)
    return _coconut_tail_call_of(whenFailure)((), v, func)  #248 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(whenFailure_)  #244 (line in Coconut source)


@_coconut_tco  #251 (line in Coconut source)
def whenSuccessM(default: T.Any, mv: T.Any, func: _coconut.typing.Callable[[T.Any], T.Any]) -> T.Any:  #251 (line in Coconut source)
    """
    whenSuccessM :: Monad m => x -> m (Validation e a) -> (a -> m x) -> m x
    """  #254 (line in Coconut source)
    return _coconut_tail_call_of((bind))(mv, _coconut_complex_partial(whenSuccess, {0: default, 2: func}, 3, ()))  #255 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(whenSuccessM)  #251 (line in Coconut source)


@_coconut_tco  #258 (line in Coconut source)
def whenFailureM(default: T.Any, mv: T.Any, func: _coconut.typing.Callable[[T.Any], T.Any]) -> T.Any:  #258 (line in Coconut source)
    """
    whenFailureM :: Monad m => x -> m (Validation e a) -> (e -> m x) -> m x
    """  #261 (line in Coconut source)
    return _coconut_tail_call_of((bind))(mv, _coconut_complex_partial(whenFailure, {0: default, 2: func}, 3, ()))  #262 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(whenFailureM)  #258 (line in Coconut source)


@_coconut_tco  #265 (line in Coconut source)
def whenSuccessM_(mv: T.Any, func: _coconut.typing.Callable[[T.Any], T.Any]) -> T.Any:  #265 (line in Coconut source)
    """
    whenSuccessM_ :: Monad m => m (Validation e a) -> (a -> m ()) -> m ()
    """  #268 (line in Coconut source)
    return _coconut_tail_call_of(whenSuccessM)((), mv, func)  #269 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(whenSuccessM_)  #265 (line in Coconut source)


@_coconut_tco  #272 (line in Coconut source)
def whenFailureM_(mv: T.Any, func: _coconut.typing.Callable[[T.Any], T.Any]) -> T.Any:  #272 (line in Coconut source)
    """
    whenFailureM_ :: Monad m => m (Validation e a) -> (e -> m ()) -> m ()
    """  #275 (line in Coconut source)
    return _coconut_tail_call_of(whenFailureM)((), mv, func)  #276 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(whenFailureM_)  #272 (line in Coconut source)


_coconut_typevar_E_13 = _coconut.typing.TypeVar("_coconut_typevar_E_13", infer_variance=True)  #279 (line in Coconut source)
_coconut_typevar_A_10 = _coconut.typing.TypeVar("_coconut_typevar_A_10", infer_variance=True)  #279 (line in Coconut source)

@_coconut_tco  #279 (line in Coconut source)
def failureToMaybe(v: Validation[_coconut_typevar_E_13, _coconut_typevar_A_10]) -> Maybe[_coconut_typevar_E_13]:  #279 (line in Coconut source)
    """
    failureToMaybe :: Validation e a -> Maybe e
    """  #282 (line in Coconut source)
    if (isinstance)(v, Failure):  #283 (line in Coconut source)
        return _coconut_tail_call_of(Just)(v.error)  #283 (line in Coconut source)
    return nothing  #283 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(failureToMaybe)  #279 (line in Coconut source)


_coconut_typevar_E_14 = _coconut.typing.TypeVar("_coconut_typevar_E_14", infer_variance=True)  #286 (line in Coconut source)
_coconut_typevar_A_11 = _coconut.typing.TypeVar("_coconut_typevar_A_11", infer_variance=True)  #286 (line in Coconut source)

@_coconut_tco  #286 (line in Coconut source)
def successToMaybe(v: Validation[_coconut_typevar_E_14, _coconut_typevar_A_11]) -> Maybe[_coconut_typevar_A_11]:  #286 (line in Coconut source)
    """
    successToMaybe :: Validation e a -> Maybe a
    """  #289 (line in Coconut source)
    if (isinstance)(v, Success):  #290 (line in Coconut source)
        return _coconut_tail_call_of(Just)(v.value)  #290 (line in Coconut source)
    return nothing  #290 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(successToMaybe)  #286 (line in Coconut source)


if TYPE_CHECKING:  #293 (line in Coconut source)
    _coconut_typevar_E_15 = _coconut.typing.TypeVar("_coconut_typevar_E_15", infer_variance=True)  #293 (line in Coconut source)
    _coconut_typevar_A_12 = _coconut.typing.TypeVar("_coconut_typevar_A_12", infer_variance=True)  #293 (line in Coconut source)
    def maybeToFailure(x: _coconut_typevar_A_12, m: Maybe[_coconut_typevar_E_15]) -> Validation[_coconut_typevar_E_15, _coconut_typevar_A_12]:  #293 (line in Coconut source)
        """
    maybeToFailure :: a -> Maybe e -> Validation e a
    """  #293 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #293 (line in Coconut source)
    def _coconut_case_def_exhaustiveness_check_0_11(x: _coconut_typevar_A_12, m: Maybe[_coconut_typevar_E_15]) -> None:  #293 (line in Coconut source)
        if _coconut.isinstance(m, _coconut.unhandled_data_type(Just, 1)[0] or Just) or _coconut.isinstance(m, _coconut.unhandled_data_type(Nothing, 0)[0] or Nothing):  #293 (line in Coconut source)
            pass  #293 (line in Coconut source)
        else:  #293 (line in Coconut source)
            _coconut.match_must_be_total(m)  #293 (line in Coconut source)

else:  #293 (line in Coconut source)
    @_coconut_match_params('2 x, m')  #293 (line in Coconut source)
    def maybeToFailure(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #293 (line in Coconut source)
        """
    maybeToFailure :: a -> Maybe e -> Validation e a
    """  #293 (line in Coconut source)

        _coconut_match_check_13 = False  # type: _coconut.bool  #293 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #293 (line in Coconut source)

        if TYPE_CHECKING:  #293 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #293 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #293 (line in Coconut source)
        if not _coconut_match_check_13:  #298 (line in Coconut source)
            if TYPE_CHECKING:  #298 (line in Coconut source)
                _coconut_match_set_name_e = _coconut_sentinel  #298 (line in Coconut source)
                e = _coconut_sentinel  #298 (line in Coconut source)
            if _coconut_match_args_len == 2:  #298 (line in Coconut source)
                _coconut_match_temp_83 = _coconut_match_args[1]  #298 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_83, Just):  #298 (line in Coconut source)
                    _coconut_match_temp_84 = _coconut_match_fields(_coconut_match_temp_83, Just, 'Just', 1)  # type: _coconut_matched_fields  #298 (line in Coconut source)
                    if _coconut_match_temp_84 is not None:  #298 (line in Coconut source)
                        _coconut_match_set_name_e = _coconut_match_temp_84[0]  #298 (line in Coconut source)
                        if not _coconut_match_kwargs:  #298 (line in Coconut source)
                            _coconut_match_check_13 = True  #298 (line in Coconut source)
            if _coconut_match_check_13:  #298 (line in Coconut source)
                e = _coconut_match_set_name_e  #298 (line in Coconut source)

                return Failure(e)  #298 (line in Coconut source)

        if not _coconut_match_check_13:  #299 (line in Coconut source)
            if TYPE_CHECKING:  #299 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #299 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  #299 (line in Coconut source)
                x = _coconut_sentinel  #299 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("x" not in _coconut_match_kwargs):  #299 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_args[0]  #299 (line in Coconut source)
                _coconut_match_temp_85 = _coconut_match_args[1]  #299 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_85, Nothing):  #299 (line in Coconut source)
                    _coconut_match_temp_86 = _coconut_match_fields(_coconut_match_temp_85, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #299 (line in Coconut source)
                    if _coconut_match_temp_86 is not None:  #299 (line in Coconut source)
                        if not _coconut_match_kwargs:  #299 (line in Coconut source)
                            _coconut_match_check_13 = True  #299 (line in Coconut source)
            if _coconut_match_check_13:  #299 (line in Coconut source)
                x = _coconut_match_set_name_x  #299 (line in Coconut source)

                return Success(x)  #299 (line in Coconut source)



        if _coconut_match_check_13 is False:  #293 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def maybeToFailure[E, A]:', _coconut_match_args, _coconut_match_kwargs)  #293 (line in Coconut source)




if TYPE_CHECKING:  #302 (line in Coconut source)
    _coconut_typevar_E_16 = _coconut.typing.TypeVar("_coconut_typevar_E_16", infer_variance=True)  #302 (line in Coconut source)
    _coconut_typevar_A_13 = _coconut.typing.TypeVar("_coconut_typevar_A_13", infer_variance=True)  #302 (line in Coconut source)
    def maybeToSuccess(e: _coconut_typevar_E_16, m: Maybe[_coconut_typevar_A_13]) -> Validation[_coconut_typevar_E_16, _coconut_typevar_A_13]:  #302 (line in Coconut source)
        """
    maybeToSuccess :: e -> Maybe a -> Validation e a
    """  #302 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #302 (line in Coconut source)
    def _coconut_case_def_exhaustiveness_check_0_12(e: _coconut_typevar_E_16, m: Maybe[_coconut_typevar_A_13]) -> None:  #302 (line in Coconut source)
        if _coconut.isinstance(m, _coconut.unhandled_data_type(Just, 1)[0] or Just) or _coconut.isinstance(m, _coconut.unhandled_data_type(Nothing, 0)[0] or Nothing):  #302 (line in Coconut source)
            pass  #302 (line in Coconut source)
        else:  #302 (line in Coconut source)
            _coconut.match_must_be_total(m)  #302 (line in Coconut source)

else:  #302 (line in Coconut source)
    @_coconut_match_params('2 e, m')  #302 (line in Coconut source)
    def maybeToSuccess(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #302 (line in Coconut source)
        """
    maybeToSuccess :: e -> Maybe a -> Validation e a
    """  #302 (line in Coconut source)

        _coconut_match_check_14 = False  # type: _coconut.bool  #302 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #302 (line in Coconut source)

        if TYPE_CHECKING:  #302 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #302 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #302 (line in Coconut source)
        if not _coconut_match_check_14:  #307 (line in Coconut source)
            if TYPE_CHECKING:  #307 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  #307 (line in Coconut source)
                x = _coconut_sentinel  #307 (line in Coconut source)
            if _coconut_match_args_len == 2:  #307 (line in Coconut source)
                _coconut_match_temp_87 = _coconut_match_args[1]  #307 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_87, Just):  #307 (line in Coconut source)
                    _coconut_match_temp_88 = _coconut_match_fields(_coconut_match_temp_87, Just, 'Just', 1)  # type: _coconut_matched_fields  #307 (line in Coconut source)
                    if _coconut_match_temp_88 is not None:  #307 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_88[0]  #307 (line in Coconut source)
                        if not _coconut_match_kwargs:  #307 (line in Coconut source)
                            _coconut_match_check_14 = True  #307 (line in Coconut source)
            if _coconut_match_check_14:  #307 (line in Coconut source)
                x = _coconut_match_set_name_x  #307 (line in Coconut source)

                return Success(x)  #307 (line in Coconut source)

        if not _coconut_match_check_14:  #308 (line in Coconut source)
            if TYPE_CHECKING:  #308 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #308 (line in Coconut source)
                _coconut_match_set_name_e = _coconut_sentinel  #308 (line in Coconut source)
                e = _coconut_sentinel  #308 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("e" not in _coconut_match_kwargs):  #308 (line in Coconut source)
                _coconut_match_set_name_e = _coconut_match_args[0]  #308 (line in Coconut source)
                _coconut_match_temp_89 = _coconut_match_args[1]  #308 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_89, Nothing):  #308 (line in Coconut source)
                    _coconut_match_temp_90 = _coconut_match_fields(_coconut_match_temp_89, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #308 (line in Coconut source)
                    if _coconut_match_temp_90 is not None:  #308 (line in Coconut source)
                        if not _coconut_match_kwargs:  #308 (line in Coconut source)
                            _coconut_match_check_14 = True  #308 (line in Coconut source)
            if _coconut_match_check_14:  #308 (line in Coconut source)
                e = _coconut_match_set_name_e  #308 (line in Coconut source)

                return Failure(e)  #308 (line in Coconut source)



        if _coconut_match_check_14 is False:  #302 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def maybeToSuccess[E, A]:', _coconut_match_args, _coconut_match_kwargs)  #302 (line in Coconut source)




__all__ = [  #311 (line in Coconut source)
    "Validation",  #312 (line in Coconut source)
    "isFailure",  #313 (line in Coconut source)
    "isSuccess",  #314 (line in Coconut source)
    "validation",  #315 (line in Coconut source)
    "failures",  #316 (line in Coconut source)
    "successes",  #317 (line in Coconut source)
    "partitionValidations",  #318 (line in Coconut source)
    "fromFailure",  #319 (line in Coconut source)
    "fromSuccess",  #320 (line in Coconut source)
    "failure",  #321 (line in Coconut source)
    "failureIf",  #322 (line in Coconut source)
    "failureUnless",  #323 (line in Coconut source)
    "validationToEither",  #324 (line in Coconut source)
    "eitherToValidation",  #325 (line in Coconut source)
    "validateAll",  #326 (line in Coconut source)
    "whenSuccess",  #327 (line in Coconut source)
    "whenFailure",  #328 (line in Coconut source)
    "whenSuccess_",  #329 (line in Coconut source)
    "whenFailure_",  #330 (line in Coconut source)
    "whenSuccessM",  #331 (line in Coconut source)
    "whenFailureM",  #332 (line in Coconut source)
    "whenSuccessM_",  #333 (line in Coconut source)
    "whenFailureM_",  #334 (line in Coconut source)
    "failureToMaybe",  #335 (line in Coconut source)
    "successToMaybe",  #336 (line in Coconut source)
    "maybeToFailure",  #337 (line in Coconut source)
    "maybeToSuccess",  #338 (line in Coconut source)
    "Failure",  #339 (line in Coconut source)
    "Success"]  #340 (line in Coconut source)
