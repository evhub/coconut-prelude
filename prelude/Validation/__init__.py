#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x21127e6c

# Compiled with Coconut version 3.4.0-post_dev144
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
if TYPE_CHECKING:
    from __coconut__ import TYPE_CHECKING, Expected, reduce, takewhile, dropwhile, tee, count, makedata, derive_data_methods, consume, process_map, thread_map, addpattern, recursive_generator, starmap, reiterable, scan, groupsof, memoize, zip_longest, override, flatten, ident, call, safe_call, flip, const, lift, lift_apart, all_equal, collectby, mapreduce, multi_enumerate, cartesian_product, multiset, frozendict, sentinel, cycle, iterate, unfold, windowsof, and_then, and_then_await, async_map, py_bytes, py_chr, py_dict, py_hex, py_input, py_int, py_map, py_object, py_oct, py_open, py_print, py_range, py_str, py_super, py_zip, py_filter, py_reversed, py_enumerate, py_repr, py_breakpoint, py_min, py_max, py_sum, py_pow, py_round, py_isinstance, py_issubclass, MatchError, CoconutWarning, MYPY, enumerate, filter, isinstance, issubclass, map, max, min, reversed, zip, concurrent_map, datamaker, of, parallel_map, prepattern, recursive_iterator  # pyright: ignore[reportAssignmentType, reportWildcardImportFromLibrary]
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



if TYPE_CHECKING:  #23 (line in Coconut source)
    import typing as T  #23 (line in Coconut source)
else:  #23 (line in Coconut source)
    try:  #23 (line in Coconut source)
        T = _coconut.typing  #23 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #23 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #23 (line in Coconut source)

from prelude.base.classes import fmap  #25 (line in Coconut source)
from prelude.base.classes import bind  #25 (line in Coconut source)
from prelude.base.classes import mappend  #25 (line in Coconut source)
from prelude.base.classes import mempty  #25 (line in Coconut source)
from prelude.base.classes import pure  #25 (line in Coconut source)
from prelude.base.deriving import deriving  #26 (line in Coconut source)
from prelude.base.deriving import Ord  #26 (line in Coconut source)
from prelude.base.deriving import Read  #26 (line in Coconut source)
from prelude.base.types import Either  #27 (line in Coconut source)
from prelude.base.types import Just  #27 (line in Coconut source)
from prelude.base.types import Left  #27 (line in Coconut source)
from prelude.base.types import Maybe  #27 (line in Coconut source)
from prelude.base.types import Nothing  #27 (line in Coconut source)
from prelude.base.types import Right  #27 (line in Coconut source)
from prelude.base.types import Unit  #27 (line in Coconut source)
from prelude.base.types import nothing  #27 (line in Coconut source)


_coconut_typevar_E_0 = _coconut.typing.TypeVar("_coconut_typevar_E_0", infer_variance=True)  #31 (line in Coconut source)
_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #31 (line in Coconut source)
_coconut_typevar_B_0 = _coconut.typing.TypeVar("_coconut_typevar_B_0", infer_variance=True)  #40 (line in Coconut source)
_coconut_typevar_B_1 = _coconut.typing.TypeVar("_coconut_typevar_B_1", infer_variance=True)  #42 (line in Coconut source)
_coconut_typevar_F_0 = _coconut.typing.TypeVar("_coconut_typevar_F_0", infer_variance=True)  #47 (line in Coconut source)
_coconut_typevar_F_1 = _coconut.typing.TypeVar("_coconut_typevar_F_1", infer_variance=True)  #54 (line in Coconut source)
_coconut_typevar_B_2 = _coconut.typing.TypeVar("_coconut_typevar_B_2", infer_variance=True)  #54 (line in Coconut source)
_coconut_typevar_F_2 = _coconut.typing.TypeVar("_coconut_typevar_F_2", infer_variance=True)  #63 (line in Coconut source)
_coconut_typevar_B_3 = _coconut.typing.TypeVar("_coconut_typevar_B_3", infer_variance=True)  #63 (line in Coconut source)
_coconut_typevar_E2_0 = _coconut.typing.TypeVar("_coconut_typevar_E2_0", infer_variance=True)  #73 (line in Coconut source)
_coconut_typevar_B_4 = _coconut.typing.TypeVar("_coconut_typevar_B_4", infer_variance=True)  #73 (line in Coconut source)
_coconut_typevar_F_3 = _coconut.typing.TypeVar("_coconut_typevar_F_3", infer_variance=True)  #98 (line in Coconut source)
if TYPE_CHECKING: _coconut_union_type_Validation: 'Validation[_coconut.typing.Any, _coconut.typing.Any]'  #31 (line in Coconut source)
@deriving(Ord, Read)  #30 (line in Coconut source)
@_coconut.class_named(_coconut_py_str('Validation'))  #31 (line in Coconut source)
class _coconut_union_Validation(_coconut.union_base, _coconut.typing.Generic[_coconut_typevar_E_0, _coconut_typevar_A_0]):  #31 (line in Coconut source)
    """
    data Validation e a = Failure e | Success a
    """  #34 (line in Coconut source)
    __slots__ = ()  #31 (line in Coconut source)
    if TYPE_CHECKING:  #31 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Type[_coconut_union_Validation[_coconut.typing.Any, _coconut.typing.Any]], ...]]'  #31 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_Validation[_coconut.typing.Any, _coconut.typing.Any]]]'  #31 (line in Coconut source)
    else:  #31 (line in Coconut source)
        _coconut_union_variants = ('Failure', 'Success')  #31 (line in Coconut source)

    @staticmethod  #39 (line in Coconut source)
    def __pure__(x: _coconut_typevar_B_0) -> Validation[T.Any, _coconut_typevar_B_0]:  #40 (line in Coconut source)
        return Success(x)  #40 (line in Coconut source)


    if TYPE_CHECKING:  #42 (line in Coconut source)
        def __fmap__(self: _coconut.typing.Union[Failure[_coconut_typevar_E_0, _coconut_typevar_A_0], Success[_coconut_typevar_E_0, _coconut_typevar_A_0]], func: _coconut.typing.Callable[[_coconut_typevar_A_0], _coconut_typevar_B_1]) -> Validation[_coconut_typevar_E_0, _coconut_typevar_B_1]:  # pyright: ignore[reportGeneralTypeIssues]  #42 (line in Coconut source)

            def _coconut_case_def_exhaustiveness_check_0_0() -> None:  #42 (line in Coconut source)
                if _coconut.isinstance(self, Success) or _coconut.isinstance(self, Failure):  #42 (line in Coconut source)
                    pass  #42 (line in Coconut source)
                else:  #42 (line in Coconut source)
                    _coconut.match_must_be_total(self)  #42 (line in Coconut source)
            if _coconut.isinstance(self, Success):  #44 (line in Coconut source)
                x = self.value  #44 (line in Coconut source)
                return Success(func(x))  #44 (line in Coconut source)
            if _coconut.isinstance(self, Failure):  #45 (line in Coconut source)
                e = self.error  #45 (line in Coconut source)
                return Failure(e)  #45 (line in Coconut source)

            raise _coconut.NotImplementedError  #42 (line in Coconut source)
    else:  #42 (line in Coconut source)
        @_coconut_match_params('1 self, func')  #42 (line in Coconut source)
        def __fmap__(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #42 (line in Coconut source)

            _coconut_match_check_0 = False  # type: _coconut.bool  #42 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #42 (line in Coconut source)
            if _coconut_match_first_arg is not _coconut_sentinel:  #42 (line in Coconut source)
                _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #42 (line in Coconut source)
            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #42 (line in Coconut source)
            _coconut_match_kwargs_store = _coconut_match_kwargs  #42 (line in Coconut source)
            if not _coconut_match_check_0:  #44 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #44 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("func" in _coconut_match_kwargs)):  #44 (line in Coconut source)
                    _coconut_match_temp_0 = _coconut_match_args[0]  #44 (line in Coconut source)
                    _coconut_match_temp_1 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("func")  #44 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_0, Success):  #44 (line in Coconut source)
                        _coconut_match_temp_2 = _coconut_match_data_fields(_coconut_match_temp_0, Success, 'Success', 1)  #44 (line in Coconut source)
                        _coconut_match_set_name_func = _coconut_match_temp_1  #44 (line in Coconut source)
                        if _coconut_match_temp_2 is not None:  #44 (line in Coconut source)
                            _coconut_match_set_name_x = _coconut_match_temp_2[0]  #44 (line in Coconut source)
                            if not _coconut_match_kwargs:  #44 (line in Coconut source)
                                _coconut_match_check_0 = True  #44 (line in Coconut source)
                if _coconut_match_check_0:  #44 (line in Coconut source)
                    x = _coconut_match_set_name_x  #44 (line in Coconut source)
                    func = _coconut_match_set_name_func  #44 (line in Coconut source)

                    return Success(func(x))  #44 (line in Coconut source)

            if not _coconut_match_check_0:  #45 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #45 (line in Coconut source)
                if _coconut_match_args_len == 2:  #45 (line in Coconut source)
                    _coconut_match_temp_3 = _coconut_match_args[0]  #45 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_3, Failure):  #45 (line in Coconut source)
                        _coconut_match_temp_4 = _coconut_match_data_fields(_coconut_match_temp_3, Failure, 'Failure', 1)  #45 (line in Coconut source)
                        if _coconut_match_temp_4 is not None:  #45 (line in Coconut source)
                            _coconut_match_set_name_e = _coconut_match_temp_4[0]  #45 (line in Coconut source)
                            if not _coconut_match_kwargs:  #45 (line in Coconut source)
                                _coconut_match_check_0 = True  #45 (line in Coconut source)
                if _coconut_match_check_0:  #45 (line in Coconut source)
                    e = _coconut_match_set_name_e  #45 (line in Coconut source)

                    return Failure(e)  #45 (line in Coconut source)


            if _coconut_match_check_0 is False:  #42 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def __fmap__[B]', _coconut_match_args, _coconut_match_kwargs)  #42 (line in Coconut source)




    if TYPE_CHECKING:  #47 (line in Coconut source)
        def __ap__(self: _coconut.typing.Union[Failure[_coconut_typevar_E_0, _coconut_typevar_A_0], Success[_coconut_typevar_E_0, _coconut_typevar_A_0]], other: Validation[_coconut_typevar_F_0, T.Any]) -> Validation[_coconut.Union[_coconut_typevar_E_0, _coconut_typevar_F_0], T.Any]:  # pyright: ignore[reportGeneralTypeIssues]  #47 (line in Coconut source)

            def _coconut_case_def_exhaustiveness_check_0_1() -> None:  #47 (line in Coconut source)
                if _coconut.isinstance(self, Failure):  #47 (line in Coconut source)
                    pass  #47 (line in Coconut source)
                elif _coconut.isinstance(self, Success):  #47 (line in Coconut source)
                    _coconut.match_unhandled(self)  #47 (line in Coconut source)
                    if _coconut.isinstance(other, Failure) or _coconut.isinstance(other, Success):  #47 (line in Coconut source)
                        pass  #47 (line in Coconut source)
                    else:  #47 (line in Coconut source)
                        _coconut.match_must_be_total(other)  #47 (line in Coconut source)
                else:  #47 (line in Coconut source)
                    _coconut.match_unhandled(self)  #47 (line in Coconut source)
                    if _coconut.isinstance(other, Failure):  #47 (line in Coconut source)
                        pass  #47 (line in Coconut source)
                    else:  #47 (line in Coconut source)
                        _coconut.match_must_be_total(other)  #47 (line in Coconut source)
            _coconut_case_item_0 = other  #49 (line in Coconut source)
            if _coconut.isinstance(self, Failure) and _coconut.bool():  #49 (line in Coconut source)
                assert _coconut.isinstance(_coconut_case_item_0, Failure)  #49 (line in Coconut source)
                e1 = self.error  #49 (line in Coconut source)
                e2 = _coconut_case_item_0.error  #49 (line in Coconut source)
                return Failure((mappend)(e1, e2))  #49 (line in Coconut source)
            if _coconut.isinstance(self, Failure):  #50 (line in Coconut source)
                _coconut_case_e_0 = self.error  #50 (line in Coconut source)
                return Failure(_coconut_case_e_0)  #50 (line in Coconut source)
            if _coconut.isinstance(other, Failure):  #51 (line in Coconut source)
                _coconut_case_e_1 = other.error  #51 (line in Coconut source)
                return Failure(_coconut_case_e_1)  #51 (line in Coconut source)
            _coconut_case_item_1 = other  #52 (line in Coconut source)
            if _coconut.isinstance(self, Success) and _coconut.bool():  #52 (line in Coconut source)
                assert _coconut.isinstance(_coconut_case_item_1, Success)  #52 (line in Coconut source)
                f = self.value  #52 (line in Coconut source)
                x = _coconut_case_item_1.value  #52 (line in Coconut source)
                return Success(T.cast(T.Any, f)(x))  #52 (line in Coconut source)

            raise _coconut.NotImplementedError  #47 (line in Coconut source)
    else:  #47 (line in Coconut source)
        @_coconut_match_params('2 self, other')  #47 (line in Coconut source)
        def __ap__(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #47 (line in Coconut source)

            _coconut_match_check_1 = False  # type: _coconut.bool  #47 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #47 (line in Coconut source)
            if _coconut_match_first_arg is not _coconut_sentinel:  #47 (line in Coconut source)
                _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #47 (line in Coconut source)
            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #47 (line in Coconut source)
            if not _coconut_match_check_1:  #49 (line in Coconut source)
                if not TYPE_CHECKING:  #49 (line in Coconut source)
                    _coconut_case_fact_0 = (_coconut.isinstance(_coconut_match_args[0], Failure)) if _coconut_match_args_len == 2 else False  #49 (line in Coconut source)
                if TYPE_CHECKING or _coconut_case_fact_0:  #49 (line in Coconut source)
                    if _coconut_match_args_len == 2:  #49 (line in Coconut source)
                        _coconut_match_temp_5 = _coconut_match_args[0]  #49 (line in Coconut source)
                        _coconut_match_temp_6 = _coconut_match_args[1]  #49 (line in Coconut source)
                        if ((not TYPE_CHECKING or _coconut.isinstance(_coconut_match_temp_5, Failure))) and (_coconut.isinstance(_coconut_match_temp_6, Failure)):  #49 (line in Coconut source)
                            _coconut_match_temp_7 = _coconut_match_data_fields(_coconut_match_temp_5, Failure, 'Failure', 1)  #49 (line in Coconut source)
                            _coconut_match_temp_8 = _coconut_match_data_fields(_coconut_match_temp_6, Failure, 'Failure', 1)  #49 (line in Coconut source)
                            if (_coconut_match_temp_7 is not None) and (_coconut_match_temp_8 is not None):  #49 (line in Coconut source)
                                _coconut_match_set_name_e1 = _coconut_match_temp_7[0]  #49 (line in Coconut source)
                                _coconut_match_set_name_e2 = _coconut_match_temp_8[0]  #49 (line in Coconut source)
                                if not _coconut_match_kwargs:  #49 (line in Coconut source)
                                    _coconut_match_check_1 = True  #49 (line in Coconut source)
                    if _coconut_match_check_1:  #49 (line in Coconut source)
                        e1 = _coconut_match_set_name_e1  #49 (line in Coconut source)
                        e2 = _coconut_match_set_name_e2  #49 (line in Coconut source)

                        return Failure((mappend)(e1, e2))  #49 (line in Coconut source)

            if not _coconut_match_check_1:  #50 (line in Coconut source)
                if TYPE_CHECKING or _coconut_case_fact_0:  #50 (line in Coconut source)
                    if _coconut_match_args_len == 2:  #50 (line in Coconut source)
                        _coconut_match_temp_9 = _coconut_match_args[0]  #50 (line in Coconut source)
                        if (not TYPE_CHECKING or _coconut.isinstance(_coconut_match_temp_9, Failure)):  #50 (line in Coconut source)
                            _coconut_match_temp_10 = _coconut_match_data_fields(_coconut_match_temp_9, Failure, 'Failure', 1)  #50 (line in Coconut source)
                            if _coconut_match_temp_10 is not None:  #50 (line in Coconut source)
                                _coconut_match_set_name_e = _coconut_match_temp_10[0]  #50 (line in Coconut source)
                                if not _coconut_match_kwargs:  #50 (line in Coconut source)
                                    _coconut_match_check_1 = True  #50 (line in Coconut source)
                    if _coconut_match_check_1:  #50 (line in Coconut source)
                        e = _coconut_match_set_name_e  #50 (line in Coconut source)

                        return Failure(e)  #50 (line in Coconut source)

            if not _coconut_match_check_1:  #51 (line in Coconut source)
                if _coconut_match_args_len == 2:  #51 (line in Coconut source)
                    _coconut_match_temp_11 = _coconut_match_args[1]  #51 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_11, Failure):  #51 (line in Coconut source)
                        _coconut_match_temp_12 = _coconut_match_data_fields(_coconut_match_temp_11, Failure, 'Failure', 1)  #51 (line in Coconut source)
                        if _coconut_match_temp_12 is not None:  #51 (line in Coconut source)
                            _coconut_match_set_name_e = _coconut_match_temp_12[0]  #51 (line in Coconut source)
                            if not _coconut_match_kwargs:  #51 (line in Coconut source)
                                _coconut_match_check_1 = True  #51 (line in Coconut source)
                if _coconut_match_check_1:  #51 (line in Coconut source)
                    e = _coconut_match_set_name_e  #51 (line in Coconut source)

                    return Failure(e)  #51 (line in Coconut source)

            if not _coconut_match_check_1:  #52 (line in Coconut source)
                if _coconut_match_args_len == 2:  #52 (line in Coconut source)
                    _coconut_match_temp_13 = _coconut_match_args[0]  #52 (line in Coconut source)
                    _coconut_match_temp_14 = _coconut_match_args[1]  #52 (line in Coconut source)
                    if (_coconut.isinstance(_coconut_match_temp_13, Success)) and (_coconut.isinstance(_coconut_match_temp_14, Success)):  #52 (line in Coconut source)
                        _coconut_match_temp_15 = _coconut_match_data_fields(_coconut_match_temp_13, Success, 'Success', 1)  #52 (line in Coconut source)
                        _coconut_match_temp_16 = _coconut_match_data_fields(_coconut_match_temp_14, Success, 'Success', 1)  #52 (line in Coconut source)
                        if (_coconut_match_temp_15 is not None) and (_coconut_match_temp_16 is not None):  #52 (line in Coconut source)
                            _coconut_match_set_name_f = _coconut_match_temp_15[0]  #52 (line in Coconut source)
                            _coconut_match_set_name_x = _coconut_match_temp_16[0]  #52 (line in Coconut source)
                            if not _coconut_match_kwargs:  #52 (line in Coconut source)
                                _coconut_match_check_1 = True  #52 (line in Coconut source)
                if _coconut_match_check_1:  #52 (line in Coconut source)
                    f = _coconut_match_set_name_f  #52 (line in Coconut source)
                    x = _coconut_match_set_name_x  #52 (line in Coconut source)

                    return Success(T.cast(T.Any, f)(x))  #52 (line in Coconut source)


            if _coconut_match_check_1 is False:  #47 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def __ap__[F]', _coconut_match_args, _coconut_match_kwargs)  #47 (line in Coconut source)




    if TYPE_CHECKING:  #54 (line in Coconut source)
        def __alt__(self: _coconut.typing.Union[Failure[_coconut_typevar_E_0, _coconut_typevar_A_0], Success[_coconut_typevar_E_0, _coconut_typevar_A_0]], other: Validation[_coconut_typevar_F_1, _coconut_typevar_B_2]) -> Validation[_coconut.Union[_coconut_typevar_E_0, _coconut_typevar_F_1], _coconut.Union[_coconut_typevar_A_0, _coconut_typevar_B_2]]:  # pyright: ignore[reportGeneralTypeIssues]  #54 (line in Coconut source)

            if _coconut.isinstance(self, Failure) and _coconut.isinstance(other, Failure):  #56 (line in Coconut source)
                e1 = self.error  #56 (line in Coconut source)
                e2 = other.error  #56 (line in Coconut source)
                return Failure((mappend)(e1, e2))  #56 (line in Coconut source)
            if _coconut.isinstance(self, Failure):  #57 (line in Coconut source)
                _coconut_case_other_0 = _coconut_sentinel  #57 (line in Coconut source)
                return _coconut_case_other_0  #57 (line in Coconut source)
            v = self  #58 (line in Coconut source)
            return v  #58 (line in Coconut source)

    else:  #54 (line in Coconut source)
        @_coconut_match_params('1 self, other')  #54 (line in Coconut source)
        def __alt__(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #54 (line in Coconut source)

            _coconut_match_check_2 = False  # type: _coconut.bool  #54 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #54 (line in Coconut source)
            if _coconut_match_first_arg is not _coconut_sentinel:  #54 (line in Coconut source)
                _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #54 (line in Coconut source)
            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #54 (line in Coconut source)
            _coconut_match_kwargs_store = _coconut_match_kwargs  #54 (line in Coconut source)
            if not _coconut_match_check_2:  #56 (line in Coconut source)
                if _coconut_match_args_len == 2:  #56 (line in Coconut source)
                    _coconut_match_temp_17 = _coconut_match_args[0]  #56 (line in Coconut source)
                    _coconut_match_temp_18 = _coconut_match_args[1]  #56 (line in Coconut source)
                    if (_coconut.isinstance(_coconut_match_temp_17, Failure)) and (_coconut.isinstance(_coconut_match_temp_18, Failure)):  #56 (line in Coconut source)
                        _coconut_match_temp_19 = _coconut_match_data_fields(_coconut_match_temp_17, Failure, 'Failure', 1)  #56 (line in Coconut source)
                        _coconut_match_temp_20 = _coconut_match_data_fields(_coconut_match_temp_18, Failure, 'Failure', 1)  #56 (line in Coconut source)
                        if (_coconut_match_temp_19 is not None) and (_coconut_match_temp_20 is not None):  #56 (line in Coconut source)
                            _coconut_match_set_name_e1 = _coconut_match_temp_19[0]  #56 (line in Coconut source)
                            _coconut_match_set_name_e2 = _coconut_match_temp_20[0]  #56 (line in Coconut source)
                            if not _coconut_match_kwargs:  #56 (line in Coconut source)
                                _coconut_match_check_2 = True  #56 (line in Coconut source)
                if _coconut_match_check_2:  #56 (line in Coconut source)
                    e1 = _coconut_match_set_name_e1  #56 (line in Coconut source)
                    e2 = _coconut_match_set_name_e2  #56 (line in Coconut source)

                    return Failure((mappend)(e1, e2))  #56 (line in Coconut source)

            if not _coconut_match_check_2:  #57 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #57 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("other" in _coconut_match_kwargs)):  #57 (line in Coconut source)
                    _coconut_match_temp_21 = _coconut_match_args[0]  #57 (line in Coconut source)
                    _coconut_match_temp_22 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("other")  #57 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_21, Failure):  #57 (line in Coconut source)
                        _coconut_match_temp_23 = _coconut_match_data_fields(_coconut_match_temp_21, Failure, 'Failure', 1)  #57 (line in Coconut source)
                        _coconut_match_set_name_other = _coconut_match_temp_22  #57 (line in Coconut source)
                        if _coconut_match_temp_23 is not None:  #57 (line in Coconut source)
                            if not _coconut_match_kwargs:  #57 (line in Coconut source)
                                _coconut_match_check_2 = True  #57 (line in Coconut source)
                if _coconut_match_check_2:  #57 (line in Coconut source)
                    other = _coconut_match_set_name_other  #57 (line in Coconut source)

                    return other  #57 (line in Coconut source)

            if not _coconut_match_check_2:  #58 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #58 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("v" not in _coconut_match_kwargs):  #58 (line in Coconut source)
                    _coconut_match_set_name_v = _coconut_match_args[0]  #58 (line in Coconut source)
                    if not _coconut_match_kwargs:  #58 (line in Coconut source)
                        _coconut_match_check_2 = True  #58 (line in Coconut source)
                if _coconut_match_check_2:  #58 (line in Coconut source)
                    v = _coconut_match_set_name_v  #58 (line in Coconut source)

                    return v  #58 (line in Coconut source)


            if _coconut_match_check_2 is False:  #54 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def __alt__[F, B]', _coconut_match_args, _coconut_match_kwargs)  #54 (line in Coconut source)




    @staticmethod  #60 (line in Coconut source)
    def __empty__() -> Validation[T.Any, T.Any]:  #61 (line in Coconut source)
        return Failure(mempty)  #61 (line in Coconut source)


    if TYPE_CHECKING:  #63 (line in Coconut source)
        def __mappend__(self: _coconut.typing.Union[Failure[_coconut_typevar_E_0, _coconut_typevar_A_0], Success[_coconut_typevar_E_0, _coconut_typevar_A_0]], other: Validation[_coconut_typevar_F_2, _coconut_typevar_B_3]) -> Validation[_coconut.Union[_coconut_typevar_E_0, _coconut_typevar_F_2], _coconut.Union[_coconut_typevar_A_0, _coconut_typevar_B_3]]:  # pyright: ignore[reportGeneralTypeIssues]  #63 (line in Coconut source)

            def _coconut_case_def_exhaustiveness_check_0_2() -> None:  #63 (line in Coconut source)
                if _coconut.isinstance(self, Failure):  #63 (line in Coconut source)
                    pass  #63 (line in Coconut source)
                elif _coconut.isinstance(self, Success):  #63 (line in Coconut source)
                    _coconut.match_unhandled(self)  #63 (line in Coconut source)
                    if _coconut.isinstance(other, Failure) or _coconut.isinstance(other, Success):  #63 (line in Coconut source)
                        pass  #63 (line in Coconut source)
                    else:  #63 (line in Coconut source)
                        _coconut.match_must_be_total(other)  #63 (line in Coconut source)
                else:  #63 (line in Coconut source)
                    _coconut.match_unhandled(self)  #63 (line in Coconut source)
                    if _coconut.isinstance(other, Failure):  #63 (line in Coconut source)
                        pass  #63 (line in Coconut source)
                    else:  #63 (line in Coconut source)
                        _coconut.match_must_be_total(other)  #63 (line in Coconut source)
            if _coconut.isinstance(self, Failure) and _coconut.isinstance(other, Failure):  #65 (line in Coconut source)
                e1 = self.error  #65 (line in Coconut source)
                e2 = other.error  #65 (line in Coconut source)
                return Failure((mappend)(e1, e2))  #65 (line in Coconut source)
            if _coconut.isinstance(self, Failure):  #66 (line in Coconut source)
                _coconut_case_e_2 = self.error  #66 (line in Coconut source)
                return Failure(_coconut_case_e_2)  #66 (line in Coconut source)
            if _coconut.isinstance(other, Failure):  #67 (line in Coconut source)
                _coconut_case_e_3 = other.error  #67 (line in Coconut source)
                return Failure(_coconut_case_e_3)  #67 (line in Coconut source)
            if _coconut.isinstance(self, Success) and _coconut.isinstance(other, Success):  #68 (line in Coconut source)
                x = self.value  #68 (line in Coconut source)
                y = other.value  #68 (line in Coconut source)
                return Success((mappend)(x, y))  #68 (line in Coconut source)

            raise _coconut.NotImplementedError  #63 (line in Coconut source)
    else:  #63 (line in Coconut source)
        @_coconut_match_params('2 self, other')  #63 (line in Coconut source)
        def __mappend__(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #63 (line in Coconut source)

            _coconut_match_check_3 = False  # type: _coconut.bool  #63 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #63 (line in Coconut source)
            if _coconut_match_first_arg is not _coconut_sentinel:  #63 (line in Coconut source)
                _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #63 (line in Coconut source)
            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #63 (line in Coconut source)
            if not _coconut_match_check_3:  #65 (line in Coconut source)
                if not TYPE_CHECKING:  #65 (line in Coconut source)
                    _coconut_case_fact_1 = (_coconut.isinstance(_coconut_match_args[0], Failure)) if _coconut_match_args_len == 2 else False  #65 (line in Coconut source)
                if TYPE_CHECKING or _coconut_case_fact_1:  #65 (line in Coconut source)
                    if _coconut_match_args_len == 2:  #65 (line in Coconut source)
                        _coconut_match_temp_24 = _coconut_match_args[0]  #65 (line in Coconut source)
                        _coconut_match_temp_25 = _coconut_match_args[1]  #65 (line in Coconut source)
                        if ((not TYPE_CHECKING or _coconut.isinstance(_coconut_match_temp_24, Failure))) and (_coconut.isinstance(_coconut_match_temp_25, Failure)):  #65 (line in Coconut source)
                            _coconut_match_temp_26 = _coconut_match_data_fields(_coconut_match_temp_24, Failure, 'Failure', 1)  #65 (line in Coconut source)
                            _coconut_match_temp_27 = _coconut_match_data_fields(_coconut_match_temp_25, Failure, 'Failure', 1)  #65 (line in Coconut source)
                            if (_coconut_match_temp_26 is not None) and (_coconut_match_temp_27 is not None):  #65 (line in Coconut source)
                                _coconut_match_set_name_e1 = _coconut_match_temp_26[0]  #65 (line in Coconut source)
                                _coconut_match_set_name_e2 = _coconut_match_temp_27[0]  #65 (line in Coconut source)
                                if not _coconut_match_kwargs:  #65 (line in Coconut source)
                                    _coconut_match_check_3 = True  #65 (line in Coconut source)
                    if _coconut_match_check_3:  #65 (line in Coconut source)
                        e1 = _coconut_match_set_name_e1  #65 (line in Coconut source)
                        e2 = _coconut_match_set_name_e2  #65 (line in Coconut source)

                        return Failure((mappend)(e1, e2))  #65 (line in Coconut source)

            if not _coconut_match_check_3:  #66 (line in Coconut source)
                if TYPE_CHECKING or _coconut_case_fact_1:  #66 (line in Coconut source)
                    if _coconut_match_args_len == 2:  #66 (line in Coconut source)
                        _coconut_match_temp_28 = _coconut_match_args[0]  #66 (line in Coconut source)
                        if (not TYPE_CHECKING or _coconut.isinstance(_coconut_match_temp_28, Failure)):  #66 (line in Coconut source)
                            _coconut_match_temp_29 = _coconut_match_data_fields(_coconut_match_temp_28, Failure, 'Failure', 1)  #66 (line in Coconut source)
                            if _coconut_match_temp_29 is not None:  #66 (line in Coconut source)
                                _coconut_match_set_name_e = _coconut_match_temp_29[0]  #66 (line in Coconut source)
                                if not _coconut_match_kwargs:  #66 (line in Coconut source)
                                    _coconut_match_check_3 = True  #66 (line in Coconut source)
                    if _coconut_match_check_3:  #66 (line in Coconut source)
                        e = _coconut_match_set_name_e  #66 (line in Coconut source)

                        return Failure(e)  #66 (line in Coconut source)

            if not _coconut_match_check_3:  #67 (line in Coconut source)
                if _coconut_match_args_len == 2:  #67 (line in Coconut source)
                    _coconut_match_temp_30 = _coconut_match_args[1]  #67 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_30, Failure):  #67 (line in Coconut source)
                        _coconut_match_temp_31 = _coconut_match_data_fields(_coconut_match_temp_30, Failure, 'Failure', 1)  #67 (line in Coconut source)
                        if _coconut_match_temp_31 is not None:  #67 (line in Coconut source)
                            _coconut_match_set_name_e = _coconut_match_temp_31[0]  #67 (line in Coconut source)
                            if not _coconut_match_kwargs:  #67 (line in Coconut source)
                                _coconut_match_check_3 = True  #67 (line in Coconut source)
                if _coconut_match_check_3:  #67 (line in Coconut source)
                    e = _coconut_match_set_name_e  #67 (line in Coconut source)

                    return Failure(e)  #67 (line in Coconut source)

            if not _coconut_match_check_3:  #68 (line in Coconut source)
                if _coconut_match_args_len == 2:  #68 (line in Coconut source)
                    _coconut_match_temp_32 = _coconut_match_args[0]  #68 (line in Coconut source)
                    _coconut_match_temp_33 = _coconut_match_args[1]  #68 (line in Coconut source)
                    if (_coconut.isinstance(_coconut_match_temp_32, Success)) and (_coconut.isinstance(_coconut_match_temp_33, Success)):  #68 (line in Coconut source)
                        _coconut_match_temp_34 = _coconut_match_data_fields(_coconut_match_temp_32, Success, 'Success', 1)  #68 (line in Coconut source)
                        _coconut_match_temp_35 = _coconut_match_data_fields(_coconut_match_temp_33, Success, 'Success', 1)  #68 (line in Coconut source)
                        if (_coconut_match_temp_34 is not None) and (_coconut_match_temp_35 is not None):  #68 (line in Coconut source)
                            _coconut_match_set_name_x = _coconut_match_temp_34[0]  #68 (line in Coconut source)
                            _coconut_match_set_name_y = _coconut_match_temp_35[0]  #68 (line in Coconut source)
                            if not _coconut_match_kwargs:  #68 (line in Coconut source)
                                _coconut_match_check_3 = True  #68 (line in Coconut source)
                if _coconut_match_check_3:  #68 (line in Coconut source)
                    x = _coconut_match_set_name_x  #68 (line in Coconut source)
                    y = _coconut_match_set_name_y  #68 (line in Coconut source)

                    return Success((mappend)(x, y))  #68 (line in Coconut source)


            if _coconut_match_check_3 is False:  #63 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def __mappend__[F, B]', _coconut_match_args, _coconut_match_kwargs)  #63 (line in Coconut source)




    @staticmethod  #70 (line in Coconut source)
    def __mempty__() -> Validation[T.Any, T.Any]:  #71 (line in Coconut source)
        return Success(mempty)  #71 (line in Coconut source)


    if TYPE_CHECKING:  #73 (line in Coconut source)
        def __bimap__(self: _coconut.typing.Union[Failure[_coconut_typevar_E_0, _coconut_typevar_A_0], Success[_coconut_typevar_E_0, _coconut_typevar_A_0]], f: _coconut.typing.Callable[[_coconut_typevar_E_0], _coconut_typevar_E2_0], g: _coconut.typing.Callable[[_coconut_typevar_A_0], _coconut_typevar_B_4]) -> Validation[_coconut_typevar_E2_0, _coconut_typevar_B_4]:  # pyright: ignore[reportGeneralTypeIssues]  #73 (line in Coconut source)

            def _coconut_case_def_exhaustiveness_check_0_3() -> None:  #73 (line in Coconut source)
                if _coconut.isinstance(self, Failure) or _coconut.isinstance(self, Success):  #73 (line in Coconut source)
                    pass  #73 (line in Coconut source)
                else:  #73 (line in Coconut source)
                    _coconut.match_must_be_total(self)  #73 (line in Coconut source)
            if _coconut.isinstance(self, Failure):  #75 (line in Coconut source)
                e = self.error  #75 (line in Coconut source)
                return Failure(f(e))  #75 (line in Coconut source)
            if _coconut.isinstance(self, Success):  #76 (line in Coconut source)
                x = self.value  #76 (line in Coconut source)
                return Success(g(x))  #76 (line in Coconut source)

            raise _coconut.NotImplementedError  #73 (line in Coconut source)
    else:  #73 (line in Coconut source)
        @_coconut_match_params('1 self, f, g')  #73 (line in Coconut source)
        def __bimap__(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #73 (line in Coconut source)

            _coconut_match_check_4 = False  # type: _coconut.bool  #73 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #73 (line in Coconut source)
            if _coconut_match_first_arg is not _coconut_sentinel:  #73 (line in Coconut source)
                _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #73 (line in Coconut source)
            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #73 (line in Coconut source)
            if not _coconut_match_check_4:  #75 (line in Coconut source)
                if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("f" not in _coconut_match_kwargs):  #75 (line in Coconut source)
                    _coconut_match_temp_36 = _coconut_match_args[0]  #75 (line in Coconut source)
                    _coconut_match_set_name_f = _coconut_match_args[1]  #75 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_36, Failure):  #75 (line in Coconut source)
                        _coconut_match_temp_37 = _coconut_match_data_fields(_coconut_match_temp_36, Failure, 'Failure', 1)  #75 (line in Coconut source)
                        if _coconut_match_temp_37 is not None:  #75 (line in Coconut source)
                            _coconut_match_set_name_e = _coconut_match_temp_37[0]  #75 (line in Coconut source)
                            if not _coconut_match_kwargs:  #75 (line in Coconut source)
                                _coconut_match_check_4 = True  #75 (line in Coconut source)
                if _coconut_match_check_4:  #75 (line in Coconut source)
                    e = _coconut_match_set_name_e  #75 (line in Coconut source)
                    f = _coconut_match_set_name_f  #75 (line in Coconut source)

                    return Failure(f(e))  #75 (line in Coconut source)

            if not _coconut_match_check_4:  #76 (line in Coconut source)
                if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 2) != ("g" in _coconut_match_kwargs)):  #76 (line in Coconut source)
                    _coconut_match_temp_38 = _coconut_match_args[0]  #76 (line in Coconut source)
                    _coconut_match_temp_39 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("g")  #76 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_38, Success):  #76 (line in Coconut source)
                        _coconut_match_temp_40 = _coconut_match_data_fields(_coconut_match_temp_38, Success, 'Success', 1)  #76 (line in Coconut source)
                        _coconut_match_set_name_g = _coconut_match_temp_39  #76 (line in Coconut source)
                        if _coconut_match_temp_40 is not None:  #76 (line in Coconut source)
                            _coconut_match_set_name_x = _coconut_match_temp_40[0]  #76 (line in Coconut source)
                            if not _coconut_match_kwargs:  #76 (line in Coconut source)
                                _coconut_match_check_4 = True  #76 (line in Coconut source)
                if _coconut_match_check_4:  #76 (line in Coconut source)
                    x = _coconut_match_set_name_x  #76 (line in Coconut source)
                    g = _coconut_match_set_name_g  #76 (line in Coconut source)

                    return Success(g(x))  #76 (line in Coconut source)


            if _coconut_match_check_4 is False:  #73 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def __bimap__[E2, B]', _coconut_match_args, _coconut_match_kwargs)  #73 (line in Coconut source)




    if TYPE_CHECKING:  #78 (line in Coconut source)
        def __bitoList__(self: _coconut.typing.Union[Failure[_coconut_typevar_E_0, _coconut_typevar_A_0], Success[_coconut_typevar_E_0, _coconut_typevar_A_0]]) -> _coconut.typing.Sequence[Either[_coconut_typevar_E_0, _coconut_typevar_A_0]]:  # pyright: ignore[reportGeneralTypeIssues]  #78 (line in Coconut source)

            def _coconut_case_def_exhaustiveness_check_0_4() -> None:  #78 (line in Coconut source)
                if _coconut.isinstance(self, Failure) or _coconut.isinstance(self, Success):  #78 (line in Coconut source)
                    pass  #78 (line in Coconut source)
                else:  #78 (line in Coconut source)
                    _coconut.match_must_be_total(self)  #78 (line in Coconut source)
            if _coconut.isinstance(self, Failure):  #80 (line in Coconut source)
                e = self.error  #80 (line in Coconut source)
                return [Left(e),]  #80 (line in Coconut source)
            if _coconut.isinstance(self, Success):  #81 (line in Coconut source)
                x = self.value  #81 (line in Coconut source)
                return [Right(x),]  #81 (line in Coconut source)

            raise _coconut.NotImplementedError  #78 (line in Coconut source)
    else:  #78 (line in Coconut source)
        @_coconut_match_params('1 self', {"return": '_coconut.typing.Sequence[Either[_coconut_typevar_E_0, _coconut_typevar_A_0]]'}, classdict=_coconut.locals())  #78 (line in Coconut source)
        def __bitoList__(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #78 (line in Coconut source)

            _coconut_match_check_5 = False  # type: _coconut.bool  #78 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #78 (line in Coconut source)
            if _coconut_match_first_arg is not _coconut_sentinel:  #78 (line in Coconut source)
                _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #78 (line in Coconut source)
            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #78 (line in Coconut source)
            if not _coconut_match_check_5:  #80 (line in Coconut source)
                if _coconut_match_args_len == 1:  #80 (line in Coconut source)
                    _coconut_match_temp_41 = _coconut_match_args[0]  #80 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_41, Failure):  #80 (line in Coconut source)
                        _coconut_match_temp_42 = _coconut_match_data_fields(_coconut_match_temp_41, Failure, 'Failure', 1)  #80 (line in Coconut source)
                        if _coconut_match_temp_42 is not None:  #80 (line in Coconut source)
                            _coconut_match_set_name_e = _coconut_match_temp_42[0]  #80 (line in Coconut source)
                            if not _coconut_match_kwargs:  #80 (line in Coconut source)
                                _coconut_match_check_5 = True  #80 (line in Coconut source)
                if _coconut_match_check_5:  #80 (line in Coconut source)
                    e = _coconut_match_set_name_e  #80 (line in Coconut source)

                    return [Left(e),]  #80 (line in Coconut source)

            if not _coconut_match_check_5:  #81 (line in Coconut source)
                if _coconut_match_args_len == 1:  #81 (line in Coconut source)
                    _coconut_match_temp_43 = _coconut_match_args[0]  #81 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_43, Success):  #81 (line in Coconut source)
                        _coconut_match_temp_44 = _coconut_match_data_fields(_coconut_match_temp_43, Success, 'Success', 1)  #81 (line in Coconut source)
                        if _coconut_match_temp_44 is not None:  #81 (line in Coconut source)
                            _coconut_match_set_name_x = _coconut_match_temp_44[0]  #81 (line in Coconut source)
                            if not _coconut_match_kwargs:  #81 (line in Coconut source)
                                _coconut_match_check_5 = True  #81 (line in Coconut source)
                if _coconut_match_check_5:  #81 (line in Coconut source)
                    x = _coconut_match_set_name_x  #81 (line in Coconut source)

                    return [Right(x),]  #81 (line in Coconut source)


            if _coconut_match_check_5 is False:  #78 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def __bitoList__', _coconut_match_args, _coconut_match_kwargs)  #78 (line in Coconut source)




    if TYPE_CHECKING:  #83 (line in Coconut source)
        @_coconut_tco  #83 (line in Coconut source)
        def __bitraverse__(self: _coconut.typing.Union[Failure[_coconut_typevar_E_0, _coconut_typevar_A_0], Success[_coconut_typevar_E_0, _coconut_typevar_A_0]], f: _coconut.typing.Callable[[_coconut_typevar_E_0], T.Any], g: _coconut.typing.Callable[[_coconut_typevar_A_0], T.Any]) -> T.Any:  # pyright: ignore[reportGeneralTypeIssues]  #83 (line in Coconut source)

            def _coconut_case_def_exhaustiveness_check_0_5() -> None:  #83 (line in Coconut source)
                if _coconut.isinstance(self, Failure) or _coconut.isinstance(self, Success):  #83 (line in Coconut source)
                    pass  #83 (line in Coconut source)
                else:  #83 (line in Coconut source)
                    _coconut.match_must_be_total(self)  #83 (line in Coconut source)
            if _coconut.isinstance(self, Failure):  #85 (line in Coconut source)
                e = self.error  #85 (line in Coconut source)
                return fmap(Failure, f(e))  #85 (line in Coconut source)
            if _coconut.isinstance(self, Success):  #86 (line in Coconut source)
                x = self.value  #86 (line in Coconut source)
                return fmap(Success, g(x))  #86 (line in Coconut source)

            raise _coconut.NotImplementedError  #83 (line in Coconut source)
    else:  #83 (line in Coconut source)
        @_coconut_tco  #83 (line in Coconut source)
        @_coconut_match_params('1 self, f, g', {"f": '_coconut.typing.Callable[[_coconut_typevar_E_0], T.Any]', "g": '_coconut.typing.Callable[[_coconut_typevar_A_0], T.Any]', "return": 'T.Any'}, classdict=_coconut.locals())  #83 (line in Coconut source)
        def __bitraverse__(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #83 (line in Coconut source)

            _coconut_match_check_6 = False  # type: _coconut.bool  #83 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #83 (line in Coconut source)
            if _coconut_match_first_arg is not _coconut_sentinel:  #83 (line in Coconut source)
                _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #83 (line in Coconut source)
            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #83 (line in Coconut source)
            if not _coconut_match_check_6:  #85 (line in Coconut source)
                if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("f" not in _coconut_match_kwargs):  #85 (line in Coconut source)
                    _coconut_match_temp_45 = _coconut_match_args[0]  #85 (line in Coconut source)
                    _coconut_match_set_name_f = _coconut_match_args[1]  #85 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_45, Failure):  #85 (line in Coconut source)
                        _coconut_match_temp_46 = _coconut_match_data_fields(_coconut_match_temp_45, Failure, 'Failure', 1)  #85 (line in Coconut source)
                        if _coconut_match_temp_46 is not None:  #85 (line in Coconut source)
                            _coconut_match_set_name_e = _coconut_match_temp_46[0]  #85 (line in Coconut source)
                            if not _coconut_match_kwargs:  #85 (line in Coconut source)
                                _coconut_match_check_6 = True  #85 (line in Coconut source)
                if _coconut_match_check_6:  #85 (line in Coconut source)
                    e = _coconut_match_set_name_e  #85 (line in Coconut source)
                    f = _coconut_match_set_name_f  #85 (line in Coconut source)

                    return _coconut_tail_call_of(fmap)(Failure, f(e))  #85 (line in Coconut source)

            if not _coconut_match_check_6:  #86 (line in Coconut source)
                if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 2) != ("g" in _coconut_match_kwargs)):  #86 (line in Coconut source)
                    _coconut_match_temp_47 = _coconut_match_args[0]  #86 (line in Coconut source)
                    _coconut_match_temp_48 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("g")  #86 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_47, Success):  #86 (line in Coconut source)
                        _coconut_match_temp_49 = _coconut_match_data_fields(_coconut_match_temp_47, Success, 'Success', 1)  #86 (line in Coconut source)
                        _coconut_match_set_name_g = _coconut_match_temp_48  #86 (line in Coconut source)
                        if _coconut_match_temp_49 is not None:  #86 (line in Coconut source)
                            _coconut_match_set_name_x = _coconut_match_temp_49[0]  #86 (line in Coconut source)
                            if not _coconut_match_kwargs:  #86 (line in Coconut source)
                                _coconut_match_check_6 = True  #86 (line in Coconut source)
                if _coconut_match_check_6:  #86 (line in Coconut source)
                    x = _coconut_match_set_name_x  #86 (line in Coconut source)
                    g = _coconut_match_set_name_g  #86 (line in Coconut source)

                    return _coconut_tail_call_of(fmap)(Success, g(x))  #86 (line in Coconut source)


            if _coconut_match_check_6 is False:  #83 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def __bitraverse__', _coconut_match_args, _coconut_match_kwargs)  #83 (line in Coconut source)




    if TYPE_CHECKING:  #88 (line in Coconut source)
        def __toList__(self: _coconut.typing.Union[Failure[_coconut_typevar_E_0, _coconut_typevar_A_0], Success[_coconut_typevar_E_0, _coconut_typevar_A_0]]) -> _coconut.typing.Sequence[_coconut_typevar_A_0]:  # pyright: ignore[reportGeneralTypeIssues]  #88 (line in Coconut source)

            def _coconut_case_def_exhaustiveness_check_0_6() -> None:  #88 (line in Coconut source)
                if _coconut.isinstance(self, Success) or _coconut.isinstance(self, Failure):  #88 (line in Coconut source)
                    pass  #88 (line in Coconut source)
                else:  #88 (line in Coconut source)
                    _coconut.match_must_be_total(self)  #88 (line in Coconut source)
            if _coconut.isinstance(self, Success):  #90 (line in Coconut source)
                x = self.value  #90 (line in Coconut source)
                return [x,]  #90 (line in Coconut source)
            if _coconut.isinstance(self, Failure):  #91 (line in Coconut source)
                return []  #91 (line in Coconut source)

            raise _coconut.NotImplementedError  #88 (line in Coconut source)
    else:  #88 (line in Coconut source)
        @_coconut_match_params('1 self', {"return": '_coconut.typing.Sequence[_coconut_typevar_A_0]'}, classdict=_coconut.locals())  #88 (line in Coconut source)
        def __toList__(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #88 (line in Coconut source)

            _coconut_match_check_7 = False  # type: _coconut.bool  #88 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #88 (line in Coconut source)
            if _coconut_match_first_arg is not _coconut_sentinel:  #88 (line in Coconut source)
                _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #88 (line in Coconut source)
            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #88 (line in Coconut source)
            if not _coconut_match_check_7:  #90 (line in Coconut source)
                if _coconut_match_args_len == 1:  #90 (line in Coconut source)
                    _coconut_match_temp_50 = _coconut_match_args[0]  #90 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_50, Success):  #90 (line in Coconut source)
                        _coconut_match_temp_51 = _coconut_match_data_fields(_coconut_match_temp_50, Success, 'Success', 1)  #90 (line in Coconut source)
                        if _coconut_match_temp_51 is not None:  #90 (line in Coconut source)
                            _coconut_match_set_name_x = _coconut_match_temp_51[0]  #90 (line in Coconut source)
                            if not _coconut_match_kwargs:  #90 (line in Coconut source)
                                _coconut_match_check_7 = True  #90 (line in Coconut source)
                if _coconut_match_check_7:  #90 (line in Coconut source)
                    x = _coconut_match_set_name_x  #90 (line in Coconut source)

                    return [x,]  #90 (line in Coconut source)

            if not _coconut_match_check_7:  #91 (line in Coconut source)
                if _coconut_match_args_len == 1:  #91 (line in Coconut source)
                    _coconut_match_temp_52 = _coconut_match_args[0]  #91 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_52, Failure):  #91 (line in Coconut source)
                        _coconut_match_temp_53 = _coconut_match_data_fields(_coconut_match_temp_52, Failure, 'Failure', 1)  #91 (line in Coconut source)
                        if _coconut_match_temp_53 is not None:  #91 (line in Coconut source)
                            if not _coconut_match_kwargs:  #91 (line in Coconut source)
                                _coconut_match_check_7 = True  #91 (line in Coconut source)
                if _coconut_match_check_7:  #91 (line in Coconut source)

                    return []  #91 (line in Coconut source)


            if _coconut_match_check_7 is False:  #88 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def __toList__', _coconut_match_args, _coconut_match_kwargs)  #88 (line in Coconut source)




    if TYPE_CHECKING:  #93 (line in Coconut source)
        @_coconut_tco  #93 (line in Coconut source)
        def __traverse__(self: _coconut.typing.Union[Failure[_coconut_typevar_E_0, _coconut_typevar_A_0], Success[_coconut_typevar_E_0, _coconut_typevar_A_0]], func: _coconut.typing.Callable[[T.Any], T.Any]) -> T.Any:  # pyright: ignore[reportGeneralTypeIssues]  #93 (line in Coconut source)

            if _coconut.isinstance(self, Success):  #95 (line in Coconut source)
                x = self.value  #95 (line in Coconut source)
                return (fmap)(Success, func(x))  #95 (line in Coconut source)
            v = self  #96 (line in Coconut source)
            return pure(v)  #96 (line in Coconut source)

    else:  #93 (line in Coconut source)
        @_coconut_tco  #93 (line in Coconut source)
        @_coconut_match_params('1 self, func', {"func": '_coconut.typing.Callable[[T.Any], T.Any]', "return": 'T.Any'}, classdict=_coconut.locals())  #93 (line in Coconut source)
        def __traverse__(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #93 (line in Coconut source)

            _coconut_match_check_8 = False  # type: _coconut.bool  #93 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #93 (line in Coconut source)
            if _coconut_match_first_arg is not _coconut_sentinel:  #93 (line in Coconut source)
                _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #93 (line in Coconut source)
            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #93 (line in Coconut source)
            _coconut_match_kwargs_store = _coconut_match_kwargs  #93 (line in Coconut source)
            if not _coconut_match_check_8:  #95 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #95 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("func" in _coconut_match_kwargs)):  #95 (line in Coconut source)
                    _coconut_match_temp_54 = _coconut_match_args[0]  #95 (line in Coconut source)
                    _coconut_match_temp_55 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("func")  #95 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_54, Success):  #95 (line in Coconut source)
                        _coconut_match_temp_56 = _coconut_match_data_fields(_coconut_match_temp_54, Success, 'Success', 1)  #95 (line in Coconut source)
                        _coconut_match_set_name_func = _coconut_match_temp_55  #95 (line in Coconut source)
                        if _coconut_match_temp_56 is not None:  #95 (line in Coconut source)
                            _coconut_match_set_name_x = _coconut_match_temp_56[0]  #95 (line in Coconut source)
                            if not _coconut_match_kwargs:  #95 (line in Coconut source)
                                _coconut_match_check_8 = True  #95 (line in Coconut source)
                if _coconut_match_check_8:  #95 (line in Coconut source)
                    x = _coconut_match_set_name_x  #95 (line in Coconut source)
                    func = _coconut_match_set_name_func  #95 (line in Coconut source)

                    return _coconut_tail_call_of((fmap))(Success, func(x))  #95 (line in Coconut source)

            if not _coconut_match_check_8:  #96 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #96 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("v" not in _coconut_match_kwargs):  #96 (line in Coconut source)
                    _coconut_match_set_name_v = _coconut_match_args[0]  #96 (line in Coconut source)
                    if not _coconut_match_kwargs:  #96 (line in Coconut source)
                        _coconut_match_check_8 = True  #96 (line in Coconut source)
                if _coconut_match_check_8:  #96 (line in Coconut source)
                    v = _coconut_match_set_name_v  #96 (line in Coconut source)

                    return _coconut_tail_call_of(pure)(v)  #96 (line in Coconut source)


            if _coconut_match_check_8 is False:  #93 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def __traverse__', _coconut_match_args, _coconut_match_kwargs)  #93 (line in Coconut source)




    if TYPE_CHECKING:  #98 (line in Coconut source)
        @_coconut_tco  #98 (line in Coconut source)
        def __select__(self: _coconut.typing.Union[Failure[_coconut_typevar_E_0, _coconut_typevar_A_0], Success[_coconut_typevar_E_0, _coconut_typevar_A_0]], other: Validation[_coconut_typevar_F_3, T.Any]) -> Validation[_coconut.Union[_coconut_typevar_E_0, _coconut_typevar_F_3], T.Any]:  # pyright: ignore[reportGeneralTypeIssues]  #98 (line in Coconut source)

            def _coconut_case_def_exhaustiveness_check_0_7() -> None:  #98 (line in Coconut source)
                if _coconut.isinstance(self, Failure) or _coconut.isinstance(self, Success):  #98 (line in Coconut source)
                    pass  #98 (line in Coconut source)
                else:  #98 (line in Coconut source)
                    _coconut.match_must_be_total(self)  #98 (line in Coconut source)
            _coconut_case_fields_0 = _coconut_match_fields(None, Left, 'Left', 1)  # type: _coconut_matched_fields  #101 (line in Coconut source)
            _coconut_case_fields_1 = _coconut_match_fields(None, Right, 'Right', 1)  # type: _coconut_matched_fields  #102 (line in Coconut source)
            if _coconut.isinstance(self, Failure):  #100 (line in Coconut source)
                e = self.error  #100 (line in Coconut source)
                return Failure(e)  #100 (line in Coconut source)
            if _coconut.isinstance(self, Success) and _coconut.isinstance(self.value, Left) and _coconut.bool():  #101 (line in Coconut source)
                _coconut_case_x_0 = _coconut.data_fields_tuple(_coconut.fields_of(Left)(self.value))[0]  #101 (line in Coconut source)
                return other.__fmap__(lambda f: f(_coconut_case_x_0))  #101 (line in Coconut source)
            if _coconut.isinstance(self, Success) and _coconut.isinstance(self.value, Right) and _coconut.bool():  #102 (line in Coconut source)
                _coconut_case_x_1 = _coconut.data_fields_tuple(_coconut.fields_of(Right)(self.value))[0]  #102 (line in Coconut source)
                return Success(_coconut_case_x_1)  #102 (line in Coconut source)
            if _coconut.isinstance(self, Success):  #103 (line in Coconut source)
                _coconut_case_x_2 = _coconut_sentinel  #103 (line in Coconut source)
                raise TypeError(f"select: expected an Either, but got {_coconut_case_x_2!r}")  #104 (line in Coconut source)


            # Interface functions:


            raise _coconut.NotImplementedError  #98 (line in Coconut source)
    else:  #98 (line in Coconut source)
        @_coconut_tco  #98 (line in Coconut source)
        @_coconut_match_params('1 self, other')  #98 (line in Coconut source)
        def __select__(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #98 (line in Coconut source)

            _coconut_match_check_9 = False  # type: _coconut.bool  #98 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #98 (line in Coconut source)
            if _coconut_match_first_arg is not _coconut_sentinel:  #98 (line in Coconut source)
                _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #98 (line in Coconut source)
            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #98 (line in Coconut source)
            _coconut_match_kwargs_store = _coconut_match_kwargs  #98 (line in Coconut source)
            if not _coconut_match_check_9:  #100 (line in Coconut source)
                if _coconut_match_args_len == 2:  #100 (line in Coconut source)
                    _coconut_match_temp_57 = _coconut_match_args[0]  #100 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_57, Failure):  #100 (line in Coconut source)
                        _coconut_match_temp_58 = _coconut_match_data_fields(_coconut_match_temp_57, Failure, 'Failure', 1)  #100 (line in Coconut source)
                        if _coconut_match_temp_58 is not None:  #100 (line in Coconut source)
                            _coconut_match_set_name_e = _coconut_match_temp_58[0]  #100 (line in Coconut source)
                            if not _coconut_match_kwargs:  #100 (line in Coconut source)
                                _coconut_match_check_9 = True  #100 (line in Coconut source)
                if _coconut_match_check_9:  #100 (line in Coconut source)
                    e = _coconut_match_set_name_e  #100 (line in Coconut source)

                    return Failure(e)  #100 (line in Coconut source)

            if not _coconut_match_check_9:  #101 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #101 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("other" in _coconut_match_kwargs)):  #101 (line in Coconut source)
                    _coconut_match_temp_59 = _coconut_match_args[0]  #101 (line in Coconut source)
                    _coconut_match_temp_60 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("other")  #101 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_59, Success):  #101 (line in Coconut source)
                        _coconut_match_temp_61 = _coconut_match_data_fields(_coconut_match_temp_59, Success, 'Success', 1)  #101 (line in Coconut source)
                        _coconut_match_set_name_other = _coconut_match_temp_60  #101 (line in Coconut source)
                        if _coconut_match_temp_61 is not None:  #101 (line in Coconut source)
                            _coconut_match_temp_62 = _coconut_match_temp_61[0]  #101 (line in Coconut source)
                            if _coconut.isinstance(_coconut_match_temp_62, Left if TYPE_CHECKING or _coconut_type(Left) is _coconut_type else _coconut_checkable(Left)):  #101 (line in Coconut source)
                                _coconut_match_temp_63 = _coconut_match_fields(_coconut_match_temp_62, Left, 'Left', 1)  # type: _coconut_matched_fields  #101 (line in Coconut source)
                                if _coconut_match_temp_63 is not None:  #101 (line in Coconut source)
                                    _coconut_match_set_name_x = _coconut_match_temp_63[0]  #101 (line in Coconut source)
                                    if not _coconut_match_kwargs:  #101 (line in Coconut source)
                                        _coconut_match_check_9 = True  #101 (line in Coconut source)
                                elif not TYPE_CHECKING and _coconut_match_temp_63 is None:  #101 (line in Coconut source)
                                    _coconut_match_check_9 = None  #101 (line in Coconut source)
                                    _coconut_match_left_out_0 = (_coconut_match_temp_62, Left, 'Left', 1, ())  #101 (line in Coconut source)
                if _coconut_match_check_9:  #101 (line in Coconut source)
                    x = _coconut_match_set_name_x  #101 (line in Coconut source)
                    other = _coconut_match_set_name_other  #101 (line in Coconut source)

                    return _coconut_tail_call_of(other.__fmap__)(lambda f: f(x))  #101 (line in Coconut source)

            if not _coconut_match_check_9:  #102 (line in Coconut source)
                if not TYPE_CHECKING:  #102 (line in Coconut source)
                    _coconut_case_fact_2 = (_coconut.isinstance(_coconut_match_args[0], Success)) if _coconut_match_args_len == 2 else False  #102 (line in Coconut source)
                if TYPE_CHECKING or _coconut_case_fact_2:  #102 (line in Coconut source)
                    _coconut_match_kwargs = _coconut_match_kwargs_store  #102 (line in Coconut source)
                    if _coconut_match_args_len == 2:  #102 (line in Coconut source)
                        _coconut_match_temp_64 = _coconut_match_args[0]  #102 (line in Coconut source)
                        if (not TYPE_CHECKING or _coconut.isinstance(_coconut_match_temp_64, Success)):  #102 (line in Coconut source)
                            _coconut_match_temp_65 = _coconut_match_data_fields(_coconut_match_temp_64, Success, 'Success', 1)  #102 (line in Coconut source)
                            if _coconut_match_temp_65 is not None:  #102 (line in Coconut source)
                                _coconut_match_temp_66 = _coconut_match_temp_65[0]  #102 (line in Coconut source)
                                if _coconut.isinstance(_coconut_match_temp_66, Right if TYPE_CHECKING or _coconut_type(Right) is _coconut_type else _coconut_checkable(Right)):  #102 (line in Coconut source)
                                    _coconut_match_temp_67 = _coconut_match_fields(_coconut_match_temp_66, Right, 'Right', 1)  # type: _coconut_matched_fields  #102 (line in Coconut source)
                                    if _coconut_match_temp_67 is not None:  #102 (line in Coconut source)
                                        _coconut_match_set_name_x = _coconut_match_temp_67[0]  #102 (line in Coconut source)
                                        if not _coconut_match_kwargs:  #102 (line in Coconut source)
                                            _coconut_match_check_9 = True  #102 (line in Coconut source)
                                    elif not TYPE_CHECKING and _coconut_match_temp_67 is None:  #102 (line in Coconut source)
                                        _coconut_match_check_9 = None  #102 (line in Coconut source)
                                        _coconut_match_left_out_0 = (_coconut_match_temp_66, Right, 'Right', 1, ())  #102 (line in Coconut source)
                    if _coconut_match_check_9:  #102 (line in Coconut source)
                        x = _coconut_match_set_name_x  #102 (line in Coconut source)

                        return Success(x)  #102 (line in Coconut source)

            if not _coconut_match_check_9:  #103 (line in Coconut source)
                if TYPE_CHECKING or _coconut_case_fact_2:  #103 (line in Coconut source)
                    _coconut_match_kwargs = _coconut_match_kwargs_store  #103 (line in Coconut source)
                    if _coconut_match_args_len == 2:  #103 (line in Coconut source)
                        _coconut_match_temp_68 = _coconut_match_args[0]  #103 (line in Coconut source)
                        if (not TYPE_CHECKING or _coconut.isinstance(_coconut_match_temp_68, Success)):  #103 (line in Coconut source)
                            _coconut_match_temp_69 = _coconut_match_data_fields(_coconut_match_temp_68, Success, 'Success', 1)  #103 (line in Coconut source)
                            if _coconut_match_temp_69 is not None:  #103 (line in Coconut source)
                                _coconut_match_set_name_x = _coconut_match_temp_69[0]  #103 (line in Coconut source)
                                if not _coconut_match_kwargs:  #103 (line in Coconut source)
                                    _coconut_match_check_9 = True  #103 (line in Coconut source)
                    if _coconut_match_check_9:  #103 (line in Coconut source)
                        x = _coconut_match_set_name_x  #103 (line in Coconut source)

                        raise TypeError(f"select: expected an Either, but got {x!r}")  #104 (line in Coconut source)






            if not _coconut_match_check_9:  #98 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def __select__[F]', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_9 is None and _coconut_match_left_out_0)  #98 (line in Coconut source)




    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #31 (line in Coconut source)
if TYPE_CHECKING:  #35 (line in Coconut source)
    class _coconut_data_fields_Failure(_coconut.typing.Tuple['_coconut_typevar_E_0'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_E_0, _coconut_typevar_A_0]):  #35 (line in Coconut source)
        __match_args__ = ('error',)  #35 (line in Coconut source)
        def __new__(cls, error: '_coconut_typevar_E_0') -> 'Failure[_coconut_typevar_E_0, _coconut.typing.Any]':  #35 (line in Coconut source)
            raise _coconut.NotImplementedError()  #35 (line in Coconut source)
        @_coconut.property  #35 (line in Coconut source)
        def error(self) -> '_coconut_typevar_E_0':  #35 (line in Coconut source)
            raise _coconut.NotImplementedError()  #35 (line in Coconut source)
else:  #35 (line in Coconut source)
    class _coconut_data_fields_Failure(_coconut.NamedTuple("Failure", [("error", '_coconut_typevar_E_0')]), _coconut.typing.Generic[_coconut_typevar_E_0, _coconut_typevar_A_0]):  #35 (line in Coconut source)
        __slots__ = ()  #35 (line in Coconut source)
class Failure(_coconut_union_Validation[_coconut_typevar_E_0, _coconut_typevar_A_0], _coconut_data_fields_Failure[_coconut_typevar_E_0, _coconut_typevar_A_0], _coconut.union_variant):  #35 (line in Coconut source)
    __slots__ = ()  #35 (line in Coconut source)
    _coconut_is_data = True  #35 (line in Coconut source)
    __match_args__ = ('error',)  #35 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #35 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #35 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #35 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #35 (line in Coconut source)
    def __eq__(self, other):  #35 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #35 (line in Coconut source)
    def __hash__(self):  #35 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #35 (line in Coconut source)
    if not TYPE_CHECKING:  #35 (line in Coconut source)
        error: _coconut_typevar_E_0  #35 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #35 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #35 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #35 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #35 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #35 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #35 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (error,) = _coconut.data_field_getters(1)  #35 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #35 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('error',))  #35 (line in Coconut source)
if TYPE_CHECKING:  #36 (line in Coconut source)
    class _coconut_data_fields_Success(_coconut.typing.Tuple['_coconut_typevar_A_0'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_E_0, _coconut_typevar_A_0]):  #36 (line in Coconut source)
        __match_args__ = ('value',)  #36 (line in Coconut source)
        def __new__(cls, value: '_coconut_typevar_A_0') -> 'Success[_coconut.typing.Any, _coconut_typevar_A_0]':  #36 (line in Coconut source)
            raise _coconut.NotImplementedError()  #36 (line in Coconut source)
        @_coconut.property  #36 (line in Coconut source)
        def value(self) -> '_coconut_typevar_A_0':  #36 (line in Coconut source)
            raise _coconut.NotImplementedError()  #36 (line in Coconut source)
else:  #36 (line in Coconut source)
    class _coconut_data_fields_Success(_coconut.NamedTuple("Success", [("value", '_coconut_typevar_A_0')]), _coconut.typing.Generic[_coconut_typevar_E_0, _coconut_typevar_A_0]):  #36 (line in Coconut source)
        __slots__ = ()  #36 (line in Coconut source)
class Success(_coconut_union_Validation[_coconut_typevar_E_0, _coconut_typevar_A_0], _coconut_data_fields_Success[_coconut_typevar_E_0, _coconut_typevar_A_0], _coconut.union_variant):  #36 (line in Coconut source)
    __slots__ = ()  #36 (line in Coconut source)
    _coconut_is_data = True  #36 (line in Coconut source)
    __match_args__ = ('value',)  #36 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #36 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #36 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #36 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #36 (line in Coconut source)
    def __eq__(self, other):  #36 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #36 (line in Coconut source)
    def __hash__(self):  #36 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #36 (line in Coconut source)
    if not TYPE_CHECKING:  #36 (line in Coconut source)
        value: _coconut_typevar_A_0  #36 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #36 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #36 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #36 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #36 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #36 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #36 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (value,) = _coconut.data_field_getters(1)  #36 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #36 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('value',))  #36 (line in Coconut source)

if TYPE_CHECKING:  #31 (line in Coconut source)
    Validation: _coconut.typing.TypeAlias = _coconut.typing.Union[Failure[_coconut_typevar_E_0, _coconut_typevar_A_0], Success[_coconut_typevar_E_0, _coconut_typevar_A_0]]  #31 (line in Coconut source)
else:  #31 (line in Coconut source)
    _coconut_union_Validation.__union_variants__ = (Failure, Success)  #31 (line in Coconut source)
    _coconut_union_Validation.__union__ = _coconut_union_Validation  #31 (line in Coconut source)
    Validation = _coconut_union_Validation  #31 (line in Coconut source)

def isFailure(v: Validation[T.Any, T.Any]) -> bool:  #110 (line in Coconut source)
    """
    isFailure :: Validation e a -> Bool
    """  #113 (line in Coconut source)
    return (_coconut.isinstance)(v, Failure)  #114 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(isFailure)  #110 (line in Coconut source)


def isSuccess(v: Validation[T.Any, T.Any]) -> bool:  #117 (line in Coconut source)
    """
    isSuccess :: Validation e a -> Bool
    """  #120 (line in Coconut source)
    return (_coconut.isinstance)(v, Success)  #121 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(isSuccess)  #117 (line in Coconut source)


if TYPE_CHECKING:  #124 (line in Coconut source)
    _coconut_typevar_E_1 = _coconut.typing.TypeVar("_coconut_typevar_E_1", infer_variance=True)  #124 (line in Coconut source)
    _coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #124 (line in Coconut source)
    _coconut_typevar_B_5 = _coconut.typing.TypeVar("_coconut_typevar_B_5", infer_variance=True)  #124 (line in Coconut source)
    @_coconut_tco  #124 (line in Coconut source)
    def validation(f: _coconut.typing.Callable[[_coconut_typevar_E_1], _coconut_typevar_B_5], g: _coconut.typing.Callable[[_coconut_typevar_A_1], _coconut_typevar_B_5], v: Validation[_coconut_typevar_E_1, _coconut_typevar_A_1]) -> _coconut_typevar_B_5:  #124 (line in Coconut source)
        """
    validation :: (e -> x) -> (a -> x) -> Validation e a -> x
    """  #124 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_8() -> None:  #124 (line in Coconut source)
            if _coconut.isinstance(v, Failure) or _coconut.isinstance(v, Success):  #124 (line in Coconut source)
                pass  #124 (line in Coconut source)
            else:  #124 (line in Coconut source)
                _coconut.match_must_be_total(v)  #124 (line in Coconut source)
        if _coconut.isinstance(v, Failure):  #129 (line in Coconut source)
            e = v.error  #129 (line in Coconut source)
            return f(e)  #129 (line in Coconut source)
        if _coconut.isinstance(v, Success):  #130 (line in Coconut source)
            x = v.value  #130 (line in Coconut source)
            return g(x)  #130 (line in Coconut source)


        raise _coconut.NotImplementedError  #124 (line in Coconut source)
else:  #124 (line in Coconut source)
    @_coconut_tco  #124 (line in Coconut source)
    @_coconut_match_params('3 f, g, v')  #124 (line in Coconut source)
    def validation(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #124 (line in Coconut source)
        """
    validation :: (e -> x) -> (a -> x) -> Validation e a -> x
    """  #124 (line in Coconut source)

        _coconut_match_check_10 = False  # type: _coconut.bool  #124 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #124 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #124 (line in Coconut source)
        if not _coconut_match_check_10:  #129 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("f" not in _coconut_match_kwargs):  #129 (line in Coconut source)
                _coconut_match_set_name_f = _coconut_match_args[0]  #129 (line in Coconut source)
                _coconut_match_temp_70 = _coconut_match_args[2]  #129 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_70, Failure):  #129 (line in Coconut source)
                    _coconut_match_temp_71 = _coconut_match_data_fields(_coconut_match_temp_70, Failure, 'Failure', 1)  #129 (line in Coconut source)
                    if _coconut_match_temp_71 is not None:  #129 (line in Coconut source)
                        _coconut_match_set_name_e = _coconut_match_temp_71[0]  #129 (line in Coconut source)
                        if not _coconut_match_kwargs:  #129 (line in Coconut source)
                            _coconut_match_check_10 = True  #129 (line in Coconut source)
            if _coconut_match_check_10:  #129 (line in Coconut source)
                f = _coconut_match_set_name_f  #129 (line in Coconut source)
                e = _coconut_match_set_name_e  #129 (line in Coconut source)

                return _coconut_tail_call_of(f)(e)  #129 (line in Coconut source)

        if not _coconut_match_check_10:  #130 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("g" not in _coconut_match_kwargs):  #130 (line in Coconut source)
                _coconut_match_set_name_g = _coconut_match_args[1]  #130 (line in Coconut source)
                _coconut_match_temp_72 = _coconut_match_args[2]  #130 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_72, Success):  #130 (line in Coconut source)
                    _coconut_match_temp_73 = _coconut_match_data_fields(_coconut_match_temp_72, Success, 'Success', 1)  #130 (line in Coconut source)
                    if _coconut_match_temp_73 is not None:  #130 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_73[0]  #130 (line in Coconut source)
                        if not _coconut_match_kwargs:  #130 (line in Coconut source)
                            _coconut_match_check_10 = True  #130 (line in Coconut source)
            if _coconut_match_check_10:  #130 (line in Coconut source)
                g = _coconut_match_set_name_g  #130 (line in Coconut source)
                x = _coconut_match_set_name_x  #130 (line in Coconut source)

                return _coconut_tail_call_of(g)(x)  #130 (line in Coconut source)



        if _coconut_match_check_10 is False:  #124 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def validation[E, A, B]', _coconut_match_args, _coconut_match_kwargs)  #124 (line in Coconut source)




_coconut_typevar_E_2 = _coconut.typing.TypeVar("_coconut_typevar_E_2", infer_variance=True)  #133 (line in Coconut source)
_coconut_typevar_A_2 = _coconut.typing.TypeVar("_coconut_typevar_A_2", infer_variance=True)  #133 (line in Coconut source)

def failures(vs: _coconut.typing.Iterable[Validation[_coconut_typevar_E_2, _coconut_typevar_A_2]]) -> T.List[_coconut_typevar_E_2]:  #133 (line in Coconut source)
    """
    failures :: [Validation e a] -> [e]
    """  #136 (line in Coconut source)
    return [v.error for v in vs if (_coconut.isinstance)(v, Failure)]  #137 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(failures)  #133 (line in Coconut source)


_coconut_typevar_E_3 = _coconut.typing.TypeVar("_coconut_typevar_E_3", infer_variance=True)  #140 (line in Coconut source)
_coconut_typevar_A_3 = _coconut.typing.TypeVar("_coconut_typevar_A_3", infer_variance=True)  #140 (line in Coconut source)

def successes(vs: _coconut.typing.Iterable[Validation[_coconut_typevar_E_3, _coconut_typevar_A_3]]) -> T.List[_coconut_typevar_A_3]:  #140 (line in Coconut source)
    """
    successes :: [Validation e a] -> [a]
    """  #143 (line in Coconut source)
    return [v.value for v in vs if (_coconut.isinstance)(v, Success)]  #144 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(successes)  #140 (line in Coconut source)


_coconut_typevar_E_4 = _coconut.typing.TypeVar("_coconut_typevar_E_4", infer_variance=True)  #147 (line in Coconut source)
_coconut_typevar_A_4 = _coconut.typing.TypeVar("_coconut_typevar_A_4", infer_variance=True)  #147 (line in Coconut source)

def partitionValidations(vs: _coconut.typing.Iterable[Validation[_coconut_typevar_E_4, _coconut_typevar_A_4]]) -> (_coconut.typing.Tuple[T.List[_coconut_typevar_E_4], T.List[_coconut_typevar_A_4]]):  #147 (line in Coconut source)
    """
    partitionValidations :: [Validation e a] -> ([e], [a])
    """  #150 (line in Coconut source)
    _coconut_where_items_0 = list(vs)  #152 (line in Coconut source)


    return (failures(_coconut_where_items_0), successes(_coconut_where_items_0))  #151 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(partitionValidations)  #147 (line in Coconut source)


_coconut_typevar_E_5 = _coconut.typing.TypeVar("_coconut_typevar_E_5", infer_variance=True)  #155 (line in Coconut source)
_coconut_typevar_A_5 = _coconut.typing.TypeVar("_coconut_typevar_A_5", infer_variance=True)  #155 (line in Coconut source)

def fromFailure(default: _coconut_typevar_E_5, v: Validation[_coconut_typevar_E_5, _coconut_typevar_A_5]) -> _coconut_typevar_E_5:  #155 (line in Coconut source)
    """
    fromFailure :: e -> Validation e a -> e
    """  #158 (line in Coconut source)
    return v.error if (_coconut.isinstance)(v, Failure) else default  #159 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fromFailure)  #155 (line in Coconut source)


_coconut_typevar_E_6 = _coconut.typing.TypeVar("_coconut_typevar_E_6", infer_variance=True)  #162 (line in Coconut source)
_coconut_typevar_A_6 = _coconut.typing.TypeVar("_coconut_typevar_A_6", infer_variance=True)  #162 (line in Coconut source)

def fromSuccess(default: _coconut_typevar_A_6, v: Validation[_coconut_typevar_E_6, _coconut_typevar_A_6]) -> _coconut_typevar_A_6:  #162 (line in Coconut source)
    """
    fromSuccess :: a -> Validation e a -> a
    """  #165 (line in Coconut source)
    return v.value if (_coconut.isinstance)(v, Success) else default  #166 (line in Coconut source)


# Failures in a list, so that they can be combined:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fromSuccess)  #162 (line in Coconut source)


_coconut_typevar_E_7 = _coconut.typing.TypeVar("_coconut_typevar_E_7", infer_variance=True)  #172 (line in Coconut source)

def failure(e: _coconut_typevar_E_7) -> Validation[T.List[_coconut_typevar_E_7], T.Any]:  #172 (line in Coconut source)
    """
    failure :: e -> Validation (NonEmpty e) a
    """  #175 (line in Coconut source)
    return Failure([e,])  #176 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(failure)  #172 (line in Coconut source)


_coconut_typevar_E_8 = _coconut.typing.TypeVar("_coconut_typevar_E_8", infer_variance=True)  #179 (line in Coconut source)

@_coconut_tco  #182 (line in Coconut source)
def failureIf(cond: bool, e: _coconut_typevar_E_8) -> Validation[T.List[_coconut_typevar_E_8], Unit]:  #179 (line in Coconut source)
    """
    failureIf :: Bool -> e -> Validation (NonEmpty e) ()
    """  #182 (line in Coconut source)
    if cond:  #183 (line in Coconut source)
        return _coconut_tail_call_of(failure)(e)  #183 (line in Coconut source)
    return Success(())  #183 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(failureIf)  #179 (line in Coconut source)


_coconut_typevar_E_9 = _coconut.typing.TypeVar("_coconut_typevar_E_9", infer_variance=True)  #186 (line in Coconut source)

@_coconut_tco  #189 (line in Coconut source)
def failureUnless(cond: bool, e: _coconut_typevar_E_9) -> Validation[T.List[_coconut_typevar_E_9], Unit]:  #186 (line in Coconut source)
    """
    failureUnless :: Bool -> e -> Validation (NonEmpty e) ()
    """  #189 (line in Coconut source)
    if cond:  #190 (line in Coconut source)
        return Success(())  #190 (line in Coconut source)
    return _coconut_tail_call_of(failure)(e)  #190 (line in Coconut source)


# Conversions:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(failureUnless)  #186 (line in Coconut source)


if TYPE_CHECKING:  #196 (line in Coconut source)
    _coconut_typevar_E_10 = _coconut.typing.TypeVar("_coconut_typevar_E_10", infer_variance=True)  #196 (line in Coconut source)
    _coconut_typevar_A_7 = _coconut.typing.TypeVar("_coconut_typevar_A_7", infer_variance=True)  #196 (line in Coconut source)
    @_coconut_tco  #196 (line in Coconut source)
    def validationToEither(v: Validation[_coconut_typevar_E_10, _coconut_typevar_A_7]) -> Either[_coconut_typevar_E_10, _coconut_typevar_A_7]:  #196 (line in Coconut source)
        """
    validationToEither :: Validation e a -> Either e a
    """  #196 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_9() -> None:  #196 (line in Coconut source)
            if _coconut.isinstance(v, Failure) or _coconut.isinstance(v, Success):  #196 (line in Coconut source)
                pass  #196 (line in Coconut source)
            else:  #196 (line in Coconut source)
                _coconut.match_must_be_total(v)  #196 (line in Coconut source)
        if _coconut.isinstance(v, Failure):  #201 (line in Coconut source)
            e = v.error  #201 (line in Coconut source)
            return Left(e)  #201 (line in Coconut source)
        if _coconut.isinstance(v, Success):  #202 (line in Coconut source)
            x = v.value  #202 (line in Coconut source)
            return Right(x)  #202 (line in Coconut source)


        raise _coconut.NotImplementedError  #196 (line in Coconut source)
else:  #196 (line in Coconut source)
    @_coconut_tco  #196 (line in Coconut source)
    @_coconut_match_params('1 v')  #196 (line in Coconut source)
    def validationToEither(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #196 (line in Coconut source)
        """
    validationToEither :: Validation e a -> Either e a
    """  #196 (line in Coconut source)

        _coconut_match_check_11 = False  # type: _coconut.bool  #196 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #196 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #196 (line in Coconut source)
        if not _coconut_match_check_11:  #201 (line in Coconut source)
            if _coconut_match_args_len == 1:  #201 (line in Coconut source)
                _coconut_match_temp_74 = _coconut_match_args[0]  #201 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_74, Failure):  #201 (line in Coconut source)
                    _coconut_match_temp_75 = _coconut_match_data_fields(_coconut_match_temp_74, Failure, 'Failure', 1)  #201 (line in Coconut source)
                    if _coconut_match_temp_75 is not None:  #201 (line in Coconut source)
                        _coconut_match_set_name_e = _coconut_match_temp_75[0]  #201 (line in Coconut source)
                        if not _coconut_match_kwargs:  #201 (line in Coconut source)
                            _coconut_match_check_11 = True  #201 (line in Coconut source)
            if _coconut_match_check_11:  #201 (line in Coconut source)
                e = _coconut_match_set_name_e  #201 (line in Coconut source)

                return _coconut_tail_call_of(Left)(e)  #201 (line in Coconut source)

        if not _coconut_match_check_11:  #202 (line in Coconut source)
            if _coconut_match_args_len == 1:  #202 (line in Coconut source)
                _coconut_match_temp_76 = _coconut_match_args[0]  #202 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_76, Success):  #202 (line in Coconut source)
                    _coconut_match_temp_77 = _coconut_match_data_fields(_coconut_match_temp_76, Success, 'Success', 1)  #202 (line in Coconut source)
                    if _coconut_match_temp_77 is not None:  #202 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_77[0]  #202 (line in Coconut source)
                        if not _coconut_match_kwargs:  #202 (line in Coconut source)
                            _coconut_match_check_11 = True  #202 (line in Coconut source)
            if _coconut_match_check_11:  #202 (line in Coconut source)
                x = _coconut_match_set_name_x  #202 (line in Coconut source)

                return _coconut_tail_call_of(Right)(x)  #202 (line in Coconut source)



        if _coconut_match_check_11 is False:  #196 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def validationToEither[E, A]', _coconut_match_args, _coconut_match_kwargs)  #196 (line in Coconut source)




if TYPE_CHECKING:  #205 (line in Coconut source)
    _coconut_typevar_E_11 = _coconut.typing.TypeVar("_coconut_typevar_E_11", infer_variance=True)  #205 (line in Coconut source)
    _coconut_typevar_A_8 = _coconut.typing.TypeVar("_coconut_typevar_A_8", infer_variance=True)  #205 (line in Coconut source)
    def eitherToValidation(e: Either[_coconut_typevar_E_11, _coconut_typevar_A_8]) -> Validation[_coconut_typevar_E_11, _coconut_typevar_A_8]:  #205 (line in Coconut source)
        """
    eitherToValidation :: Either e a -> Validation e a
    """  #205 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_10() -> None:  #205 (line in Coconut source)
            if _coconut.isinstance(e, _coconut.unhandled_data_type(Left, 1)[0] or Left) or _coconut.isinstance(e, _coconut.unhandled_data_type(Right, 1)[0] or Right):  #205 (line in Coconut source)
                pass  #205 (line in Coconut source)
            else:  #205 (line in Coconut source)
                _coconut.match_must_be_total(e)  #205 (line in Coconut source)
        _coconut_case_fields_2 = _coconut_match_fields(None, Left, 'Left', 1)  # type: _coconut_matched_fields  #210 (line in Coconut source)
        _coconut_case_fields_3 = _coconut_match_fields(None, Right, 'Right', 1)  # type: _coconut_matched_fields  #211 (line in Coconut source)
        if _coconut.isinstance(e, Left):  #210 (line in Coconut source)
            _coconut_case_e_4 = _coconut.data_fields_tuple(_coconut.fields_of(Left)(e))[0]  #210 (line in Coconut source)
            return Failure(_coconut_case_e_4)  #210 (line in Coconut source)
        if _coconut.isinstance(e, Right):  #211 (line in Coconut source)
            x = _coconut.data_fields_tuple(_coconut.fields_of(Right)(e))[0]  #211 (line in Coconut source)
            return Success(x)  #211 (line in Coconut source)


        # Combinators:


        raise _coconut.NotImplementedError  #205 (line in Coconut source)
else:  #205 (line in Coconut source)
    @_coconut_match_params('1 e')  #205 (line in Coconut source)
    def eitherToValidation(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #205 (line in Coconut source)
        """
    eitherToValidation :: Either e a -> Validation e a
    """  #205 (line in Coconut source)

        _coconut_match_check_12 = False  # type: _coconut.bool  #205 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #205 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #205 (line in Coconut source)
        if not _coconut_match_check_12:  #210 (line in Coconut source)
            if _coconut_match_args_len == 1:  #210 (line in Coconut source)
                _coconut_match_temp_78 = _coconut_match_args[0]  #210 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_78, Left if TYPE_CHECKING or _coconut_type(Left) is _coconut_type else _coconut_checkable(Left)):  #210 (line in Coconut source)
                    _coconut_match_temp_79 = _coconut_match_fields(_coconut_match_temp_78, Left, 'Left', 1)  # type: _coconut_matched_fields  #210 (line in Coconut source)
                    if _coconut_match_temp_79 is not None:  #210 (line in Coconut source)
                        _coconut_match_set_name_e = _coconut_match_temp_79[0]  #210 (line in Coconut source)
                        if not _coconut_match_kwargs:  #210 (line in Coconut source)
                            _coconut_match_check_12 = True  #210 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_79 is None:  #210 (line in Coconut source)
                        _coconut_match_check_12 = None  #210 (line in Coconut source)
                        _coconut_match_left_out_1 = (_coconut_match_temp_78, Left, 'Left', 1, ())  #210 (line in Coconut source)
            if _coconut_match_check_12:  #210 (line in Coconut source)
                e = _coconut_match_set_name_e  #210 (line in Coconut source)

                return Failure(e)  #210 (line in Coconut source)

        if not _coconut_match_check_12:  #211 (line in Coconut source)
            if _coconut_match_args_len == 1:  #211 (line in Coconut source)
                _coconut_match_temp_80 = _coconut_match_args[0]  #211 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_80, Right if TYPE_CHECKING or _coconut_type(Right) is _coconut_type else _coconut_checkable(Right)):  #211 (line in Coconut source)
                    _coconut_match_temp_81 = _coconut_match_fields(_coconut_match_temp_80, Right, 'Right', 1)  # type: _coconut_matched_fields  #211 (line in Coconut source)
                    if _coconut_match_temp_81 is not None:  #211 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_81[0]  #211 (line in Coconut source)
                        if not _coconut_match_kwargs:  #211 (line in Coconut source)
                            _coconut_match_check_12 = True  #211 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_81 is None:  #211 (line in Coconut source)
                        _coconut_match_check_12 = None  #211 (line in Coconut source)
                        _coconut_match_left_out_1 = (_coconut_match_temp_80, Right, 'Right', 1, ())  #211 (line in Coconut source)
            if _coconut_match_check_12:  #211 (line in Coconut source)
                x = _coconut_match_set_name_x  #211 (line in Coconut source)

                return Success(x)  #211 (line in Coconut source)






        if not _coconut_match_check_12:  #205 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def eitherToValidation[E, A]', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_12 is None and _coconut_match_left_out_1)  #205 (line in Coconut source)




_coconut_typevar_E_12 = _coconut.typing.TypeVar("_coconut_typevar_E_12", infer_variance=True)  #217 (line in Coconut source)
_coconut_typevar_A_9 = _coconut.typing.TypeVar("_coconut_typevar_A_9", infer_variance=True)  #217 (line in Coconut source)

def validateAll(checks: _coconut.typing.Iterable[(_coconut.typing.Callable[[_coconut_typevar_A_9], Validation[_coconut_typevar_E_12, T.Any]])], x: _coconut_typevar_A_9) -> Validation[_coconut_typevar_E_12, _coconut_typevar_A_9]:  #217 (line in Coconut source)
    """
    validateAll :: (Foldable f, Semigroup e) => f (a -> Validation e b) -> a -> Validation e a
    -- x if it passes every check, and what every one that it doesn't pass
    --  says if not
    """  #222 (line in Coconut source)
    _coconut_where_errors_0 = failures((check(x) for check in checks))  #224 (line in Coconut source)


    return (Failure)(reduce(mappend, _coconut_where_errors_0)) if _coconut_where_errors_0 else Success(x)  #223 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(validateAll)  #217 (line in Coconut source)


if TYPE_CHECKING:  #227 (line in Coconut source)
    @_coconut_tco  #227 (line in Coconut source)
    def whenSuccess(default: T.Any, v: Validation[T.Any, T.Any], func: _coconut.typing.Callable[[T.Any], T.Any]) -> T.Any:  #227 (line in Coconut source)
        """
    whenSuccess :: Applicative f => x -> Validation e a -> (a -> f x) -> f x
    """  #227 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_11() -> None:  #227 (line in Coconut source)
            if _coconut.isinstance(v, Success) or _coconut.isinstance(v, Failure):  #227 (line in Coconut source)
                pass  #227 (line in Coconut source)
            else:  #227 (line in Coconut source)
                _coconut.match_must_be_total(v)  #227 (line in Coconut source)
        if _coconut.isinstance(v, Success):  #232 (line in Coconut source)
            x = v.value  #232 (line in Coconut source)
            return func(x)  #232 (line in Coconut source)
        if _coconut.isinstance(v, Failure):  #233 (line in Coconut source)
            return pure(default)  #233 (line in Coconut source)


        raise _coconut.NotImplementedError  #227 (line in Coconut source)
else:  #227 (line in Coconut source)
    @_coconut_tco  #227 (line in Coconut source)
    @_coconut_match_params('2 default, v, func', {"default": 'T.Any', "v": 'Validation[T.Any, T.Any]', "func": '_coconut.typing.Callable[[T.Any], T.Any]', "return": 'T.Any'})  #227 (line in Coconut source)
    def whenSuccess(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #227 (line in Coconut source)
        """
    whenSuccess :: Applicative f => x -> Validation e a -> (a -> f x) -> f x
    """  #227 (line in Coconut source)

        _coconut_match_check_13 = False  # type: _coconut.bool  #227 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #227 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #227 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #227 (line in Coconut source)
        if not _coconut_match_check_13:  #232 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #232 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 2) != ("func" in _coconut_match_kwargs)):  #232 (line in Coconut source)
                _coconut_match_temp_82 = _coconut_match_args[1]  #232 (line in Coconut source)
                _coconut_match_temp_83 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("func")  #232 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_82, Success):  #232 (line in Coconut source)
                    _coconut_match_temp_84 = _coconut_match_data_fields(_coconut_match_temp_82, Success, 'Success', 1)  #232 (line in Coconut source)
                    _coconut_match_set_name_func = _coconut_match_temp_83  #232 (line in Coconut source)
                    if _coconut_match_temp_84 is not None:  #232 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_84[0]  #232 (line in Coconut source)
                        if not _coconut_match_kwargs:  #232 (line in Coconut source)
                            _coconut_match_check_13 = True  #232 (line in Coconut source)
            if _coconut_match_check_13:  #232 (line in Coconut source)
                x = _coconut_match_set_name_x  #232 (line in Coconut source)
                func = _coconut_match_set_name_func  #232 (line in Coconut source)

                return _coconut_tail_call_of(func)(x)  #232 (line in Coconut source)

        if not _coconut_match_check_13:  #233 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #233 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("default" not in _coconut_match_kwargs):  #233 (line in Coconut source)
                _coconut_match_set_name_default = _coconut_match_args[0]  #233 (line in Coconut source)
                _coconut_match_temp_85 = _coconut_match_args[1]  #233 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_85, Failure):  #233 (line in Coconut source)
                    _coconut_match_temp_86 = _coconut_match_data_fields(_coconut_match_temp_85, Failure, 'Failure', 1)  #233 (line in Coconut source)
                    if _coconut_match_temp_86 is not None:  #233 (line in Coconut source)
                        if not _coconut_match_kwargs:  #233 (line in Coconut source)
                            _coconut_match_check_13 = True  #233 (line in Coconut source)
            if _coconut_match_check_13:  #233 (line in Coconut source)
                default = _coconut_match_set_name_default  #233 (line in Coconut source)

                return _coconut_tail_call_of(pure)(default)  #233 (line in Coconut source)



        if _coconut_match_check_13 is False:  #227 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def whenSuccess', _coconut_match_args, _coconut_match_kwargs)  #227 (line in Coconut source)




if TYPE_CHECKING:  #236 (line in Coconut source)
    @_coconut_tco  #236 (line in Coconut source)
    def whenFailure(default: T.Any, v: Validation[T.Any, T.Any], func: _coconut.typing.Callable[[T.Any], T.Any]) -> T.Any:  #236 (line in Coconut source)
        """
    whenFailure :: Applicative f => x -> Validation e a -> (e -> f x) -> f x
    """  #236 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_12() -> None:  #236 (line in Coconut source)
            if _coconut.isinstance(v, Failure) or _coconut.isinstance(v, Success):  #236 (line in Coconut source)
                pass  #236 (line in Coconut source)
            else:  #236 (line in Coconut source)
                _coconut.match_must_be_total(v)  #236 (line in Coconut source)
        if _coconut.isinstance(v, Failure):  #241 (line in Coconut source)
            e = v.error  #241 (line in Coconut source)
            return func(e)  #241 (line in Coconut source)
        if _coconut.isinstance(v, Success):  #242 (line in Coconut source)
            return pure(default)  #242 (line in Coconut source)


        raise _coconut.NotImplementedError  #236 (line in Coconut source)
else:  #236 (line in Coconut source)
    @_coconut_tco  #236 (line in Coconut source)
    @_coconut_match_params('2 default, v, func', {"default": 'T.Any', "v": 'Validation[T.Any, T.Any]', "func": '_coconut.typing.Callable[[T.Any], T.Any]', "return": 'T.Any'})  #236 (line in Coconut source)
    def whenFailure(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #236 (line in Coconut source)
        """
    whenFailure :: Applicative f => x -> Validation e a -> (e -> f x) -> f x
    """  #236 (line in Coconut source)

        _coconut_match_check_14 = False  # type: _coconut.bool  #236 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #236 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #236 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #236 (line in Coconut source)
        if not _coconut_match_check_14:  #241 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #241 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 2) != ("func" in _coconut_match_kwargs)):  #241 (line in Coconut source)
                _coconut_match_temp_87 = _coconut_match_args[1]  #241 (line in Coconut source)
                _coconut_match_temp_88 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("func")  #241 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_87, Failure):  #241 (line in Coconut source)
                    _coconut_match_temp_89 = _coconut_match_data_fields(_coconut_match_temp_87, Failure, 'Failure', 1)  #241 (line in Coconut source)
                    _coconut_match_set_name_func = _coconut_match_temp_88  #241 (line in Coconut source)
                    if _coconut_match_temp_89 is not None:  #241 (line in Coconut source)
                        _coconut_match_set_name_e = _coconut_match_temp_89[0]  #241 (line in Coconut source)
                        if not _coconut_match_kwargs:  #241 (line in Coconut source)
                            _coconut_match_check_14 = True  #241 (line in Coconut source)
            if _coconut_match_check_14:  #241 (line in Coconut source)
                e = _coconut_match_set_name_e  #241 (line in Coconut source)
                func = _coconut_match_set_name_func  #241 (line in Coconut source)

                return _coconut_tail_call_of(func)(e)  #241 (line in Coconut source)

        if not _coconut_match_check_14:  #242 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #242 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("default" not in _coconut_match_kwargs):  #242 (line in Coconut source)
                _coconut_match_set_name_default = _coconut_match_args[0]  #242 (line in Coconut source)
                _coconut_match_temp_90 = _coconut_match_args[1]  #242 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_90, Success):  #242 (line in Coconut source)
                    _coconut_match_temp_91 = _coconut_match_data_fields(_coconut_match_temp_90, Success, 'Success', 1)  #242 (line in Coconut source)
                    if _coconut_match_temp_91 is not None:  #242 (line in Coconut source)
                        if not _coconut_match_kwargs:  #242 (line in Coconut source)
                            _coconut_match_check_14 = True  #242 (line in Coconut source)
            if _coconut_match_check_14:  #242 (line in Coconut source)
                default = _coconut_match_set_name_default  #242 (line in Coconut source)

                return _coconut_tail_call_of(pure)(default)  #242 (line in Coconut source)



        if _coconut_match_check_14 is False:  #236 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def whenFailure', _coconut_match_args, _coconut_match_kwargs)  #236 (line in Coconut source)




@_coconut_tco  #245 (line in Coconut source)
def whenSuccess_(v: Validation[T.Any, T.Any], func: _coconut.typing.Callable[[T.Any], T.Any]) -> T.Any:  #245 (line in Coconut source)
    """
    whenSuccess_ :: Applicative f => Validation e a -> (a -> f ()) -> f ()
    """  #248 (line in Coconut source)
    return _coconut_tail_call_of(whenSuccess)((), v, func)  #249 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(whenSuccess_)  #245 (line in Coconut source)


@_coconut_tco  #252 (line in Coconut source)
def whenFailure_(v: Validation[T.Any, T.Any], func: _coconut.typing.Callable[[T.Any], T.Any]) -> T.Any:  #252 (line in Coconut source)
    """
    whenFailure_ :: Applicative f => Validation e a -> (e -> f ()) -> f ()
    """  #255 (line in Coconut source)
    return _coconut_tail_call_of(whenFailure)((), v, func)  #256 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(whenFailure_)  #252 (line in Coconut source)


@_coconut_tco  #259 (line in Coconut source)
def whenSuccessM(default: T.Any, mv: T.Any, func: _coconut.typing.Callable[[T.Any], T.Any]) -> T.Any:  #259 (line in Coconut source)
    """
    whenSuccessM :: Monad m => x -> m (Validation e a) -> (a -> m x) -> m x
    """  #262 (line in Coconut source)
    return _coconut_tail_call_of((bind))(mv, _coconut_complex_partial(whenSuccess, {0: default, 2: func}, 3, ()))  #263 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(whenSuccessM)  #259 (line in Coconut source)


@_coconut_tco  #266 (line in Coconut source)
def whenFailureM(default: T.Any, mv: T.Any, func: _coconut.typing.Callable[[T.Any], T.Any]) -> T.Any:  #266 (line in Coconut source)
    """
    whenFailureM :: Monad m => x -> m (Validation e a) -> (e -> m x) -> m x
    """  #269 (line in Coconut source)
    return _coconut_tail_call_of((bind))(mv, _coconut_complex_partial(whenFailure, {0: default, 2: func}, 3, ()))  #270 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(whenFailureM)  #266 (line in Coconut source)


@_coconut_tco  #273 (line in Coconut source)
def whenSuccessM_(mv: T.Any, func: _coconut.typing.Callable[[T.Any], T.Any]) -> T.Any:  #273 (line in Coconut source)
    """
    whenSuccessM_ :: Monad m => m (Validation e a) -> (a -> m ()) -> m ()
    """  #276 (line in Coconut source)
    return _coconut_tail_call_of(whenSuccessM)((), mv, func)  #277 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(whenSuccessM_)  #273 (line in Coconut source)


@_coconut_tco  #280 (line in Coconut source)
def whenFailureM_(mv: T.Any, func: _coconut.typing.Callable[[T.Any], T.Any]) -> T.Any:  #280 (line in Coconut source)
    """
    whenFailureM_ :: Monad m => m (Validation e a) -> (e -> m ()) -> m ()
    """  #283 (line in Coconut source)
    return _coconut_tail_call_of(whenFailureM)((), mv, func)  #284 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(whenFailureM_)  #280 (line in Coconut source)


_coconut_typevar_E_13 = _coconut.typing.TypeVar("_coconut_typevar_E_13", infer_variance=True)  #287 (line in Coconut source)
_coconut_typevar_A_10 = _coconut.typing.TypeVar("_coconut_typevar_A_10", infer_variance=True)  #287 (line in Coconut source)

@_coconut_tco  #290 (line in Coconut source)
def failureToMaybe(v: Validation[_coconut_typevar_E_13, _coconut_typevar_A_10]) -> Maybe[_coconut_typevar_E_13]:  #287 (line in Coconut source)
    """
    failureToMaybe :: Validation e a -> Maybe e
    """  #290 (line in Coconut source)
    if (_coconut.isinstance)(v, Failure):  #291 (line in Coconut source)
        return _coconut_tail_call_of(Just)(v.error)  #291 (line in Coconut source)
    return nothing  #291 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(failureToMaybe)  #287 (line in Coconut source)


_coconut_typevar_E_14 = _coconut.typing.TypeVar("_coconut_typevar_E_14", infer_variance=True)  #294 (line in Coconut source)
_coconut_typevar_A_11 = _coconut.typing.TypeVar("_coconut_typevar_A_11", infer_variance=True)  #294 (line in Coconut source)

@_coconut_tco  #297 (line in Coconut source)
def successToMaybe(v: Validation[_coconut_typevar_E_14, _coconut_typevar_A_11]) -> Maybe[_coconut_typevar_A_11]:  #294 (line in Coconut source)
    """
    successToMaybe :: Validation e a -> Maybe a
    """  #297 (line in Coconut source)
    if (_coconut.isinstance)(v, Success):  #298 (line in Coconut source)
        return _coconut_tail_call_of(Just)(v.value)  #298 (line in Coconut source)
    return nothing  #298 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(successToMaybe)  #294 (line in Coconut source)


if TYPE_CHECKING:  #301 (line in Coconut source)
    _coconut_typevar_E_15 = _coconut.typing.TypeVar("_coconut_typevar_E_15", infer_variance=True)  #301 (line in Coconut source)
    _coconut_typevar_A_12 = _coconut.typing.TypeVar("_coconut_typevar_A_12", infer_variance=True)  #301 (line in Coconut source)
    def maybeToFailure(x: _coconut_typevar_A_12, m: Maybe[_coconut_typevar_E_15]) -> Validation[_coconut_typevar_E_15, _coconut_typevar_A_12]:  #301 (line in Coconut source)
        """
    maybeToFailure :: a -> Maybe e -> Validation e a
    """  #301 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_13() -> None:  #301 (line in Coconut source)
            if _coconut.isinstance(m, _coconut.unhandled_data_type(Just, 1)[0] or Just) or _coconut.isinstance(m, _coconut.unhandled_data_type(Nothing, 0)[0] or Nothing):  #301 (line in Coconut source)
                pass  #301 (line in Coconut source)
            else:  #301 (line in Coconut source)
                _coconut.match_must_be_total(m)  #301 (line in Coconut source)
        _coconut_case_fields_4 = _coconut_match_fields(None, Just, 'Just', 1)  # type: _coconut_matched_fields  #306 (line in Coconut source)
        _coconut_case_fields_5 = _coconut_match_fields(None, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #307 (line in Coconut source)
        if _coconut.isinstance(m, Just):  #306 (line in Coconut source)
            e = _coconut.data_fields_tuple(_coconut.fields_of(Just)(m))[0]  #306 (line in Coconut source)
            return Failure(e)  #306 (line in Coconut source)
        _coconut_case_instance_0 = _coconut.instance_of(Nothing, _coconut.typing.cast(Nothing, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #307 (line in Coconut source)
        if _coconut.is_instance(m, _coconut_case_instance_0):  #307 (line in Coconut source)
            return Success(x)  #307 (line in Coconut source)


        raise _coconut.NotImplementedError  #301 (line in Coconut source)
else:  #301 (line in Coconut source)
    @_coconut_match_params('2 x, m')  #301 (line in Coconut source)
    def maybeToFailure(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #301 (line in Coconut source)
        """
    maybeToFailure :: a -> Maybe e -> Validation e a
    """  #301 (line in Coconut source)

        _coconut_match_check_15 = False  # type: _coconut.bool  #301 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #301 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #301 (line in Coconut source)
        if not _coconut_match_check_15:  #306 (line in Coconut source)
            if _coconut_match_args_len == 2:  #306 (line in Coconut source)
                _coconut_match_temp_92 = _coconut_match_args[1]  #306 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_92, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just)):  #306 (line in Coconut source)
                    _coconut_match_temp_93 = _coconut_match_fields(_coconut_match_temp_92, Just, 'Just', 1)  # type: _coconut_matched_fields  #306 (line in Coconut source)
                    if _coconut_match_temp_93 is not None:  #306 (line in Coconut source)
                        _coconut_match_set_name_e = _coconut_match_temp_93[0]  #306 (line in Coconut source)
                        if not _coconut_match_kwargs:  #306 (line in Coconut source)
                            _coconut_match_check_15 = True  #306 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_93 is None:  #306 (line in Coconut source)
                        _coconut_match_check_15 = None  #306 (line in Coconut source)
                        _coconut_match_left_out_2 = (_coconut_match_temp_92, Just, 'Just', 1, ())  #306 (line in Coconut source)
            if _coconut_match_check_15:  #306 (line in Coconut source)
                e = _coconut_match_set_name_e  #306 (line in Coconut source)

                return Failure(e)  #306 (line in Coconut source)

        if not _coconut_match_check_15:  #307 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("x" not in _coconut_match_kwargs):  #307 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_args[0]  #307 (line in Coconut source)
                _coconut_match_temp_94 = _coconut_match_args[1]  #307 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_94, Nothing if TYPE_CHECKING or _coconut_type(Nothing) is _coconut_type else _coconut_checkable(Nothing)):  #307 (line in Coconut source)
                    _coconut_match_temp_95 = _coconut_match_fields(_coconut_match_temp_94, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #307 (line in Coconut source)
                    if _coconut_match_temp_95 is not None:  #307 (line in Coconut source)
                        if not _coconut_match_kwargs:  #307 (line in Coconut source)
                            _coconut_match_check_15 = True  #307 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_95 is None:  #307 (line in Coconut source)
                        _coconut_match_check_15 = None  #307 (line in Coconut source)
                        _coconut_match_left_out_2 = (_coconut_match_temp_94, Nothing, 'Nothing', 0, ())  #307 (line in Coconut source)
            if _coconut_match_check_15:  #307 (line in Coconut source)
                x = _coconut_match_set_name_x  #307 (line in Coconut source)

                return Success(x)  #307 (line in Coconut source)



        if not _coconut_match_check_15:  #301 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def maybeToFailure[E, A]', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_15 is None and _coconut_match_left_out_2)  #301 (line in Coconut source)




if TYPE_CHECKING:  #310 (line in Coconut source)
    _coconut_typevar_E_16 = _coconut.typing.TypeVar("_coconut_typevar_E_16", infer_variance=True)  #310 (line in Coconut source)
    _coconut_typevar_A_13 = _coconut.typing.TypeVar("_coconut_typevar_A_13", infer_variance=True)  #310 (line in Coconut source)
    def maybeToSuccess(e: _coconut_typevar_E_16, m: Maybe[_coconut_typevar_A_13]) -> Validation[_coconut_typevar_E_16, _coconut_typevar_A_13]:  #310 (line in Coconut source)
        """
    maybeToSuccess :: e -> Maybe a -> Validation e a
    """  #310 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_14() -> None:  #310 (line in Coconut source)
            if _coconut.isinstance(m, _coconut.unhandled_data_type(Just, 1)[0] or Just) or _coconut.isinstance(m, _coconut.unhandled_data_type(Nothing, 0)[0] or Nothing):  #310 (line in Coconut source)
                pass  #310 (line in Coconut source)
            else:  #310 (line in Coconut source)
                _coconut.match_must_be_total(m)  #310 (line in Coconut source)
        _coconut_case_fields_6 = _coconut_match_fields(None, Just, 'Just', 1)  # type: _coconut_matched_fields  #315 (line in Coconut source)
        _coconut_case_fields_7 = _coconut_match_fields(None, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #316 (line in Coconut source)
        if _coconut.isinstance(m, Just):  #315 (line in Coconut source)
            x = _coconut.data_fields_tuple(_coconut.fields_of(Just)(m))[0]  #315 (line in Coconut source)
            return Success(x)  #315 (line in Coconut source)
        _coconut_case_instance_1 = _coconut.instance_of(Nothing, _coconut.typing.cast(Nothing, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #316 (line in Coconut source)
        if _coconut.is_instance(m, _coconut_case_instance_1):  #316 (line in Coconut source)
            return Failure(e)  #316 (line in Coconut source)


        raise _coconut.NotImplementedError  #310 (line in Coconut source)
else:  #310 (line in Coconut source)
    @_coconut_match_params('2 e, m')  #310 (line in Coconut source)
    def maybeToSuccess(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #310 (line in Coconut source)
        """
    maybeToSuccess :: e -> Maybe a -> Validation e a
    """  #310 (line in Coconut source)

        _coconut_match_check_16 = False  # type: _coconut.bool  #310 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #310 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #310 (line in Coconut source)
        if not _coconut_match_check_16:  #315 (line in Coconut source)
            if _coconut_match_args_len == 2:  #315 (line in Coconut source)
                _coconut_match_temp_96 = _coconut_match_args[1]  #315 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_96, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just)):  #315 (line in Coconut source)
                    _coconut_match_temp_97 = _coconut_match_fields(_coconut_match_temp_96, Just, 'Just', 1)  # type: _coconut_matched_fields  #315 (line in Coconut source)
                    if _coconut_match_temp_97 is not None:  #315 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_97[0]  #315 (line in Coconut source)
                        if not _coconut_match_kwargs:  #315 (line in Coconut source)
                            _coconut_match_check_16 = True  #315 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_97 is None:  #315 (line in Coconut source)
                        _coconut_match_check_16 = None  #315 (line in Coconut source)
                        _coconut_match_left_out_3 = (_coconut_match_temp_96, Just, 'Just', 1, ())  #315 (line in Coconut source)
            if _coconut_match_check_16:  #315 (line in Coconut source)
                x = _coconut_match_set_name_x  #315 (line in Coconut source)

                return Success(x)  #315 (line in Coconut source)

        if not _coconut_match_check_16:  #316 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("e" not in _coconut_match_kwargs):  #316 (line in Coconut source)
                _coconut_match_set_name_e = _coconut_match_args[0]  #316 (line in Coconut source)
                _coconut_match_temp_98 = _coconut_match_args[1]  #316 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_98, Nothing if TYPE_CHECKING or _coconut_type(Nothing) is _coconut_type else _coconut_checkable(Nothing)):  #316 (line in Coconut source)
                    _coconut_match_temp_99 = _coconut_match_fields(_coconut_match_temp_98, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #316 (line in Coconut source)
                    if _coconut_match_temp_99 is not None:  #316 (line in Coconut source)
                        if not _coconut_match_kwargs:  #316 (line in Coconut source)
                            _coconut_match_check_16 = True  #316 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_99 is None:  #316 (line in Coconut source)
                        _coconut_match_check_16 = None  #316 (line in Coconut source)
                        _coconut_match_left_out_3 = (_coconut_match_temp_98, Nothing, 'Nothing', 0, ())  #316 (line in Coconut source)
            if _coconut_match_check_16:  #316 (line in Coconut source)
                e = _coconut_match_set_name_e  #316 (line in Coconut source)

                return Failure(e)  #316 (line in Coconut source)



        if not _coconut_match_check_16:  #310 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def maybeToSuccess[E, A]', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_16 is None and _coconut_match_left_out_3)  #310 (line in Coconut source)




__all__ = [  #319 (line in Coconut source)
    "Validation",  #320 (line in Coconut source)
    "isFailure",  #321 (line in Coconut source)
    "isSuccess",  #322 (line in Coconut source)
    "validation",  #323 (line in Coconut source)
    "failures",  #324 (line in Coconut source)
    "successes",  #325 (line in Coconut source)
    "partitionValidations",  #326 (line in Coconut source)
    "fromFailure",  #327 (line in Coconut source)
    "fromSuccess",  #328 (line in Coconut source)
    "failure",  #329 (line in Coconut source)
    "failureIf",  #330 (line in Coconut source)
    "failureUnless",  #331 (line in Coconut source)
    "validationToEither",  #332 (line in Coconut source)
    "eitherToValidation",  #333 (line in Coconut source)
    "validateAll",  #334 (line in Coconut source)
    "whenSuccess",  #335 (line in Coconut source)
    "whenFailure",  #336 (line in Coconut source)
    "whenSuccess_",  #337 (line in Coconut source)
    "whenFailure_",  #338 (line in Coconut source)
    "whenSuccessM",  #339 (line in Coconut source)
    "whenFailureM",  #340 (line in Coconut source)
    "whenSuccessM_",  #341 (line in Coconut source)
    "whenFailureM_",  #342 (line in Coconut source)
    "failureToMaybe",  #343 (line in Coconut source)
    "successToMaybe",  #344 (line in Coconut source)
    "maybeToFailure",  #345 (line in Coconut source)
    "maybeToSuccess",  #346 (line in Coconut source)
    "Failure",  #347 (line in Coconut source)
    "Success"]  #348 (line in Coconut source)
