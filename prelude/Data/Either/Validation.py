#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xd7fcfa69

# Compiled with Coconut version 3.4.0-post_dev142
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



if TYPE_CHECKING:  #15 (line in Coconut source)
    import typing as T  #15 (line in Coconut source)
else:  #15 (line in Coconut source)
    try:  #15 (line in Coconut source)
        T = _coconut.typing  #15 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #15 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #15 (line in Coconut source)

from prelude.base.classes import fmap  #17 (line in Coconut source)
from prelude.base.classes import mappend  #17 (line in Coconut source)
from prelude.base.classes import mempty  #17 (line in Coconut source)
from prelude.base.classes import pure  #17 (line in Coconut source)
from prelude.base.deriving import deriving  #18 (line in Coconut source)
from prelude.base.deriving import Ord  #18 (line in Coconut source)
from prelude.base.deriving import Read  #18 (line in Coconut source)
from prelude.base.types import Either  #19 (line in Coconut source)
from prelude.base.types import Left  #19 (line in Coconut source)
from prelude.base.types import Right  #19 (line in Coconut source)
from prelude.Control.Lens.Iso import iso  #20 (line in Coconut source)
from prelude.Control.Lens.Prism import prism  #21 (line in Coconut source)
from prelude.Control.Lens.Type import Iso  #22 (line in Coconut source)
from prelude.Control.Lens.Type import Prism  #22 (line in Coconut source)


_coconut_typevar_E_0 = _coconut.typing.TypeVar("_coconut_typevar_E_0", infer_variance=True)  #26 (line in Coconut source)
_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #26 (line in Coconut source)
_coconut_typevar_B_0 = _coconut.typing.TypeVar("_coconut_typevar_B_0", infer_variance=True)  #35 (line in Coconut source)
_coconut_typevar_B_1 = _coconut.typing.TypeVar("_coconut_typevar_B_1", infer_variance=True)  #37 (line in Coconut source)
_coconut_typevar_E2_0 = _coconut.typing.TypeVar("_coconut_typevar_E2_0", infer_variance=True)  #66 (line in Coconut source)
_coconut_typevar_B_2 = _coconut.typing.TypeVar("_coconut_typevar_B_2", infer_variance=True)  #66 (line in Coconut source)
if TYPE_CHECKING: _coconut_union_type_Validation: 'Validation[_coconut.typing.Any, _coconut.typing.Any]'  #26 (line in Coconut source)
@deriving(Ord, Read)  #25 (line in Coconut source)
@_coconut.class_named(_coconut_py_str('Validation'))  #26 (line in Coconut source)
class _coconut_union_Validation(_coconut.union_base, _coconut.typing.Generic[_coconut_typevar_E_0, _coconut_typevar_A_0]):  #26 (line in Coconut source)
    """
    data Validation e a = Failure e | Success a
    """  #29 (line in Coconut source)
    __slots__ = ()  #26 (line in Coconut source)
    if TYPE_CHECKING:  #26 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Type[_coconut_union_Validation[_coconut.typing.Any, _coconut.typing.Any]], ...]]'  #26 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_Validation[_coconut.typing.Any, _coconut.typing.Any]]]'  #26 (line in Coconut source)
    else:  #26 (line in Coconut source)
        _coconut_union_variants = ('Failure', 'Success')  #26 (line in Coconut source)

    @staticmethod  #34 (line in Coconut source)
    def __pure__(x: _coconut_typevar_B_0) -> Validation[T.Any, _coconut_typevar_B_0]:  #35 (line in Coconut source)
        return Success(x)  #35 (line in Coconut source)


    if TYPE_CHECKING:  #37 (line in Coconut source)
        def __fmap__(self: _coconut.typing.Union[Failure[_coconut_typevar_E_0, _coconut_typevar_A_0], Success[_coconut_typevar_E_0, _coconut_typevar_A_0]], func: _coconut.typing.Callable[[_coconut_typevar_A_0], _coconut_typevar_B_1]) -> Validation[_coconut_typevar_E_0, _coconut_typevar_B_1]:  # pyright: ignore[reportGeneralTypeIssues]  #37 (line in Coconut source)

            def _coconut_case_def_exhaustiveness_check_0_0() -> None:  #37 (line in Coconut source)
                if _coconut.isinstance(self, Success) or _coconut.isinstance(self, Failure):  #37 (line in Coconut source)
                    pass  #37 (line in Coconut source)
                else:  #37 (line in Coconut source)
                    _coconut.match_must_be_total(self)  #37 (line in Coconut source)
            if _coconut.isinstance(self, Success):  #39 (line in Coconut source)
                x = self.a  #39 (line in Coconut source)
                return Success(func(x))  #39 (line in Coconut source)
            if _coconut.isinstance(self, Failure):  #40 (line in Coconut source)
                e = self.e  #40 (line in Coconut source)
                return Failure(e)  #40 (line in Coconut source)

            raise _coconut.NotImplementedError  #37 (line in Coconut source)
    else:  #37 (line in Coconut source)
        @_coconut_match_params('1 self, func')  #37 (line in Coconut source)
        def __fmap__(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #37 (line in Coconut source)

            _coconut_match_check_0 = False  # type: _coconut.bool  #37 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #37 (line in Coconut source)
            if _coconut_match_first_arg is not _coconut_sentinel:  #37 (line in Coconut source)
                _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #37 (line in Coconut source)
            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #37 (line in Coconut source)
            _coconut_match_kwargs_store = _coconut_match_kwargs  #37 (line in Coconut source)
            if not _coconut_match_check_0:  #39 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #39 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("func" in _coconut_match_kwargs)):  #39 (line in Coconut source)
                    _coconut_match_temp_0 = _coconut_match_args[0]  #39 (line in Coconut source)
                    _coconut_match_temp_1 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("func")  #39 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_0, Success):  #39 (line in Coconut source)
                        _coconut_match_temp_2 = _coconut_match_data_fields(_coconut_match_temp_0, Success, 'Success', 1)  #39 (line in Coconut source)
                        _coconut_match_set_name_func = _coconut_match_temp_1  #39 (line in Coconut source)
                        if _coconut_match_temp_2 is not None:  #39 (line in Coconut source)
                            _coconut_match_set_name_x = _coconut_match_temp_2[0]  #39 (line in Coconut source)
                            if not _coconut_match_kwargs:  #39 (line in Coconut source)
                                _coconut_match_check_0 = True  #39 (line in Coconut source)
                if _coconut_match_check_0:  #39 (line in Coconut source)
                    x = _coconut_match_set_name_x  #39 (line in Coconut source)
                    func = _coconut_match_set_name_func  #39 (line in Coconut source)

                    return Success(func(x))  #39 (line in Coconut source)

            if not _coconut_match_check_0:  #40 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #40 (line in Coconut source)
                if _coconut_match_args_len == 2:  #40 (line in Coconut source)
                    _coconut_match_temp_3 = _coconut_match_args[0]  #40 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_3, Failure):  #40 (line in Coconut source)
                        _coconut_match_temp_4 = _coconut_match_data_fields(_coconut_match_temp_3, Failure, 'Failure', 1)  #40 (line in Coconut source)
                        if _coconut_match_temp_4 is not None:  #40 (line in Coconut source)
                            _coconut_match_set_name_e = _coconut_match_temp_4[0]  #40 (line in Coconut source)
                            if not _coconut_match_kwargs:  #40 (line in Coconut source)
                                _coconut_match_check_0 = True  #40 (line in Coconut source)
                if _coconut_match_check_0:  #40 (line in Coconut source)
                    e = _coconut_match_set_name_e  #40 (line in Coconut source)

                    return Failure(e)  #40 (line in Coconut source)


            if _coconut_match_check_0 is False:  #37 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def __fmap__[B]', _coconut_match_args, _coconut_match_kwargs)  #37 (line in Coconut source)




    if TYPE_CHECKING:  #42 (line in Coconut source)
        def __ap__(self: _coconut.typing.Union[Failure[_coconut_typevar_E_0, _coconut_typevar_A_0], Success[_coconut_typevar_E_0, _coconut_typevar_A_0]], other: Validation[_coconut_typevar_E_0, T.Any]) -> Validation[_coconut_typevar_E_0, T.Any]:  # pyright: ignore[reportGeneralTypeIssues]  #42 (line in Coconut source)

            def _coconut_case_def_exhaustiveness_check_0_1() -> None:  #42 (line in Coconut source)
                if _coconut.isinstance(self, Failure):  #42 (line in Coconut source)
                    pass  #42 (line in Coconut source)
                elif _coconut.isinstance(self, Success):  #42 (line in Coconut source)
                    _coconut.match_unhandled(self)  #42 (line in Coconut source)
                    if _coconut.isinstance(other, Failure) or _coconut.isinstance(other, Success):  #42 (line in Coconut source)
                        pass  #42 (line in Coconut source)
                    else:  #42 (line in Coconut source)
                        _coconut.match_must_be_total(other)  #42 (line in Coconut source)
                else:  #42 (line in Coconut source)
                    _coconut.match_unhandled(self)  #42 (line in Coconut source)
                    if _coconut.isinstance(other, Failure):  #42 (line in Coconut source)
                        pass  #42 (line in Coconut source)
                    else:  #42 (line in Coconut source)
                        _coconut.match_must_be_total(other)  #42 (line in Coconut source)
            _coconut_case_item_0 = other  #44 (line in Coconut source)
            if _coconut.isinstance(self, Failure) and _coconut.bool():  #44 (line in Coconut source)
                assert _coconut.isinstance(_coconut_case_item_0, Failure)  #44 (line in Coconut source)
                e1 = self.e  #44 (line in Coconut source)
                e2 = _coconut_case_item_0.e  #44 (line in Coconut source)
                return Failure((mappend)(e1, e2))  #44 (line in Coconut source)
            if _coconut.isinstance(self, Failure):  #45 (line in Coconut source)
                _coconut_case_e_0 = self.e  #45 (line in Coconut source)
                return Failure(_coconut_case_e_0)  #45 (line in Coconut source)
            if _coconut.isinstance(other, Failure):  #46 (line in Coconut source)
                _coconut_case_e_1 = other.e  #46 (line in Coconut source)
                return Failure(_coconut_case_e_1)  #46 (line in Coconut source)
            _coconut_case_item_1 = other  #47 (line in Coconut source)
            if _coconut.isinstance(self, Success) and _coconut.bool():  #47 (line in Coconut source)
                assert _coconut.isinstance(_coconut_case_item_1, Success)  #47 (line in Coconut source)
                f = self.a  #47 (line in Coconut source)
                x = _coconut_case_item_1.a  #47 (line in Coconut source)
                return Success(T.cast(T.Any, f)(x))  #47 (line in Coconut source)

            raise _coconut.NotImplementedError  #42 (line in Coconut source)
    else:  #42 (line in Coconut source)
        @_coconut_match_params('2 self, other', {"other": 'Validation[_coconut_typevar_E_0, T.Any]', "return": 'Validation[_coconut_typevar_E_0, T.Any]'}, classdict=_coconut.locals())  #42 (line in Coconut source)
        def __ap__(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #42 (line in Coconut source)

            _coconut_match_check_1 = False  # type: _coconut.bool  #42 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #42 (line in Coconut source)
            if _coconut_match_first_arg is not _coconut_sentinel:  #42 (line in Coconut source)
                _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #42 (line in Coconut source)
            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #42 (line in Coconut source)
            if not _coconut_match_check_1:  #44 (line in Coconut source)
                if not TYPE_CHECKING:  #44 (line in Coconut source)
                    _coconut_case_fact_0 = (_coconut.isinstance(_coconut_match_args[0], Failure)) if _coconut_match_args_len == 2 else False  #44 (line in Coconut source)
                if TYPE_CHECKING or _coconut_case_fact_0:  #44 (line in Coconut source)
                    if _coconut_match_args_len == 2:  #44 (line in Coconut source)
                        _coconut_match_temp_5 = _coconut_match_args[0]  #44 (line in Coconut source)
                        _coconut_match_temp_6 = _coconut_match_args[1]  #44 (line in Coconut source)
                        if ((not TYPE_CHECKING or _coconut.isinstance(_coconut_match_temp_5, Failure))) and (_coconut.isinstance(_coconut_match_temp_6, Failure)):  #44 (line in Coconut source)
                            _coconut_match_temp_7 = _coconut_match_data_fields(_coconut_match_temp_5, Failure, 'Failure', 1)  #44 (line in Coconut source)
                            _coconut_match_temp_8 = _coconut_match_data_fields(_coconut_match_temp_6, Failure, 'Failure', 1)  #44 (line in Coconut source)
                            if (_coconut_match_temp_7 is not None) and (_coconut_match_temp_8 is not None):  #44 (line in Coconut source)
                                _coconut_match_set_name_e1 = _coconut_match_temp_7[0]  #44 (line in Coconut source)
                                _coconut_match_set_name_e2 = _coconut_match_temp_8[0]  #44 (line in Coconut source)
                                if not _coconut_match_kwargs:  #44 (line in Coconut source)
                                    _coconut_match_check_1 = True  #44 (line in Coconut source)
                    if _coconut_match_check_1:  #44 (line in Coconut source)
                        e1 = _coconut_match_set_name_e1  #44 (line in Coconut source)
                        e2 = _coconut_match_set_name_e2  #44 (line in Coconut source)

                        return Failure((mappend)(e1, e2))  #44 (line in Coconut source)

            if not _coconut_match_check_1:  #45 (line in Coconut source)
                if TYPE_CHECKING or _coconut_case_fact_0:  #45 (line in Coconut source)
                    if _coconut_match_args_len == 2:  #45 (line in Coconut source)
                        _coconut_match_temp_9 = _coconut_match_args[0]  #45 (line in Coconut source)
                        if (not TYPE_CHECKING or _coconut.isinstance(_coconut_match_temp_9, Failure)):  #45 (line in Coconut source)
                            _coconut_match_temp_10 = _coconut_match_data_fields(_coconut_match_temp_9, Failure, 'Failure', 1)  #45 (line in Coconut source)
                            if _coconut_match_temp_10 is not None:  #45 (line in Coconut source)
                                _coconut_match_set_name_e = _coconut_match_temp_10[0]  #45 (line in Coconut source)
                                if not _coconut_match_kwargs:  #45 (line in Coconut source)
                                    _coconut_match_check_1 = True  #45 (line in Coconut source)
                    if _coconut_match_check_1:  #45 (line in Coconut source)
                        e = _coconut_match_set_name_e  #45 (line in Coconut source)

                        return Failure(e)  #45 (line in Coconut source)

            if not _coconut_match_check_1:  #46 (line in Coconut source)
                if _coconut_match_args_len == 2:  #46 (line in Coconut source)
                    _coconut_match_temp_11 = _coconut_match_args[1]  #46 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_11, Failure):  #46 (line in Coconut source)
                        _coconut_match_temp_12 = _coconut_match_data_fields(_coconut_match_temp_11, Failure, 'Failure', 1)  #46 (line in Coconut source)
                        if _coconut_match_temp_12 is not None:  #46 (line in Coconut source)
                            _coconut_match_set_name_e = _coconut_match_temp_12[0]  #46 (line in Coconut source)
                            if not _coconut_match_kwargs:  #46 (line in Coconut source)
                                _coconut_match_check_1 = True  #46 (line in Coconut source)
                if _coconut_match_check_1:  #46 (line in Coconut source)
                    e = _coconut_match_set_name_e  #46 (line in Coconut source)

                    return Failure(e)  #46 (line in Coconut source)

            if not _coconut_match_check_1:  #47 (line in Coconut source)
                if _coconut_match_args_len == 2:  #47 (line in Coconut source)
                    _coconut_match_temp_13 = _coconut_match_args[0]  #47 (line in Coconut source)
                    _coconut_match_temp_14 = _coconut_match_args[1]  #47 (line in Coconut source)
                    if (_coconut.isinstance(_coconut_match_temp_13, Success)) and (_coconut.isinstance(_coconut_match_temp_14, Success)):  #47 (line in Coconut source)
                        _coconut_match_temp_15 = _coconut_match_data_fields(_coconut_match_temp_13, Success, 'Success', 1)  #47 (line in Coconut source)
                        _coconut_match_temp_16 = _coconut_match_data_fields(_coconut_match_temp_14, Success, 'Success', 1)  #47 (line in Coconut source)
                        if (_coconut_match_temp_15 is not None) and (_coconut_match_temp_16 is not None):  #47 (line in Coconut source)
                            _coconut_match_set_name_f = _coconut_match_temp_15[0]  #47 (line in Coconut source)
                            _coconut_match_set_name_x = _coconut_match_temp_16[0]  #47 (line in Coconut source)
                            if not _coconut_match_kwargs:  #47 (line in Coconut source)
                                _coconut_match_check_1 = True  #47 (line in Coconut source)
                if _coconut_match_check_1:  #47 (line in Coconut source)
                    f = _coconut_match_set_name_f  #47 (line in Coconut source)
                    x = _coconut_match_set_name_x  #47 (line in Coconut source)

                    return Success(T.cast(T.Any, f)(x))  #47 (line in Coconut source)


            if _coconut_match_check_1 is False:  #42 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def __ap__', _coconut_match_args, _coconut_match_kwargs)  #42 (line in Coconut source)




    @staticmethod  #49 (line in Coconut source)
    def __empty__() -> Validation[T.Any, T.Any]:  #50 (line in Coconut source)
        return Failure(mempty)  #50 (line in Coconut source)


    if TYPE_CHECKING:  #52 (line in Coconut source)
        def __alt__(self: _coconut.typing.Union[Failure[_coconut_typevar_E_0, _coconut_typevar_A_0], Success[_coconut_typevar_E_0, _coconut_typevar_A_0]], other: Validation[_coconut_typevar_E_0, _coconut_typevar_A_0]) -> Validation[_coconut_typevar_E_0, _coconut_typevar_A_0]:  # pyright: ignore[reportGeneralTypeIssues]  #52 (line in Coconut source)

            if _coconut.isinstance(self, Failure) and _coconut.isinstance(other, Failure):  #54 (line in Coconut source)
                e1 = self.e  #54 (line in Coconut source)
                e2 = other.e  #54 (line in Coconut source)
                return Failure((mappend)(e1, e2))  #54 (line in Coconut source)
            if _coconut.isinstance(self, Failure):  #55 (line in Coconut source)
                _coconut_case_other_0 = _coconut_sentinel  #55 (line in Coconut source)
                return _coconut_case_other_0  #55 (line in Coconut source)
            v = self  #56 (line in Coconut source)
            return v  #56 (line in Coconut source)

    else:  #52 (line in Coconut source)
        @_coconut_match_params('1 self, other', {"other": 'Validation[_coconut_typevar_E_0, _coconut_typevar_A_0]', "return": 'Validation[_coconut_typevar_E_0, _coconut_typevar_A_0]'}, classdict=_coconut.locals())  #52 (line in Coconut source)
        def __alt__(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #52 (line in Coconut source)

            _coconut_match_check_2 = False  # type: _coconut.bool  #52 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #52 (line in Coconut source)
            if _coconut_match_first_arg is not _coconut_sentinel:  #52 (line in Coconut source)
                _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #52 (line in Coconut source)
            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #52 (line in Coconut source)
            _coconut_match_kwargs_store = _coconut_match_kwargs  #52 (line in Coconut source)
            if not _coconut_match_check_2:  #54 (line in Coconut source)
                if _coconut_match_args_len == 2:  #54 (line in Coconut source)
                    _coconut_match_temp_17 = _coconut_match_args[0]  #54 (line in Coconut source)
                    _coconut_match_temp_18 = _coconut_match_args[1]  #54 (line in Coconut source)
                    if (_coconut.isinstance(_coconut_match_temp_17, Failure)) and (_coconut.isinstance(_coconut_match_temp_18, Failure)):  #54 (line in Coconut source)
                        _coconut_match_temp_19 = _coconut_match_data_fields(_coconut_match_temp_17, Failure, 'Failure', 1)  #54 (line in Coconut source)
                        _coconut_match_temp_20 = _coconut_match_data_fields(_coconut_match_temp_18, Failure, 'Failure', 1)  #54 (line in Coconut source)
                        if (_coconut_match_temp_19 is not None) and (_coconut_match_temp_20 is not None):  #54 (line in Coconut source)
                            _coconut_match_set_name_e1 = _coconut_match_temp_19[0]  #54 (line in Coconut source)
                            _coconut_match_set_name_e2 = _coconut_match_temp_20[0]  #54 (line in Coconut source)
                            if not _coconut_match_kwargs:  #54 (line in Coconut source)
                                _coconut_match_check_2 = True  #54 (line in Coconut source)
                if _coconut_match_check_2:  #54 (line in Coconut source)
                    e1 = _coconut_match_set_name_e1  #54 (line in Coconut source)
                    e2 = _coconut_match_set_name_e2  #54 (line in Coconut source)

                    return Failure((mappend)(e1, e2))  #54 (line in Coconut source)

            if not _coconut_match_check_2:  #55 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #55 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("other" in _coconut_match_kwargs)):  #55 (line in Coconut source)
                    _coconut_match_temp_21 = _coconut_match_args[0]  #55 (line in Coconut source)
                    _coconut_match_temp_22 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("other")  #55 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_21, Failure):  #55 (line in Coconut source)
                        _coconut_match_temp_23 = _coconut_match_data_fields(_coconut_match_temp_21, Failure, 'Failure', 1)  #55 (line in Coconut source)
                        _coconut_match_set_name_other = _coconut_match_temp_22  #55 (line in Coconut source)
                        if _coconut_match_temp_23 is not None:  #55 (line in Coconut source)
                            if not _coconut_match_kwargs:  #55 (line in Coconut source)
                                _coconut_match_check_2 = True  #55 (line in Coconut source)
                if _coconut_match_check_2:  #55 (line in Coconut source)
                    other = _coconut_match_set_name_other  #55 (line in Coconut source)

                    return other  #55 (line in Coconut source)

            if not _coconut_match_check_2:  #56 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #56 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("v" not in _coconut_match_kwargs):  #56 (line in Coconut source)
                    _coconut_match_set_name_v = _coconut_match_args[0]  #56 (line in Coconut source)
                    if not _coconut_match_kwargs:  #56 (line in Coconut source)
                        _coconut_match_check_2 = True  #56 (line in Coconut source)
                if _coconut_match_check_2:  #56 (line in Coconut source)
                    v = _coconut_match_set_name_v  #56 (line in Coconut source)

                    return v  #56 (line in Coconut source)


            if _coconut_match_check_2 is False:  #52 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def __alt__', _coconut_match_args, _coconut_match_kwargs)  #52 (line in Coconut source)




    @_coconut_tco  #58 (line in Coconut source)
    def __mappend__(self: _coconut.typing.Union[Failure[_coconut_typevar_E_0, _coconut_typevar_A_0], Success[_coconut_typevar_E_0, _coconut_typevar_A_0]], other: Validation[_coconut_typevar_E_0, _coconut_typevar_A_0]) -> Validation[_coconut_typevar_E_0, _coconut_typevar_A_0]:  # pyright: ignore[reportGeneralTypeIssues]  #58 (line in Coconut source)
        return _coconut_tail_call_of(self.__alt__)(other)  #61 (line in Coconut source)


    @staticmethod  #63 (line in Coconut source)
    def __mempty__() -> Validation[T.Any, T.Any]:  #64 (line in Coconut source)
        return Failure(mempty)  #64 (line in Coconut source)


    if TYPE_CHECKING:  #66 (line in Coconut source)
        def __bimap__(self: _coconut.typing.Union[Failure[_coconut_typevar_E_0, _coconut_typevar_A_0], Success[_coconut_typevar_E_0, _coconut_typevar_A_0]], f: _coconut.typing.Callable[[_coconut_typevar_E_0], _coconut_typevar_E2_0], g: _coconut.typing.Callable[[_coconut_typevar_A_0], _coconut_typevar_B_2]) -> Validation[_coconut_typevar_E2_0, _coconut_typevar_B_2]:  # pyright: ignore[reportGeneralTypeIssues]  #66 (line in Coconut source)

            def _coconut_case_def_exhaustiveness_check_0_2() -> None:  #66 (line in Coconut source)
                if _coconut.isinstance(self, Failure) or _coconut.isinstance(self, Success):  #66 (line in Coconut source)
                    pass  #66 (line in Coconut source)
                else:  #66 (line in Coconut source)
                    _coconut.match_must_be_total(self)  #66 (line in Coconut source)
            if _coconut.isinstance(self, Failure):  #68 (line in Coconut source)
                e = self.e  #68 (line in Coconut source)
                return Failure(f(e))  #68 (line in Coconut source)
            if _coconut.isinstance(self, Success):  #69 (line in Coconut source)
                x = self.a  #69 (line in Coconut source)
                return Success(g(x))  #69 (line in Coconut source)

            raise _coconut.NotImplementedError  #66 (line in Coconut source)
    else:  #66 (line in Coconut source)
        @_coconut_match_params('1 self, f, g')  #66 (line in Coconut source)
        def __bimap__(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #66 (line in Coconut source)

            _coconut_match_check_3 = False  # type: _coconut.bool  #66 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #66 (line in Coconut source)
            if _coconut_match_first_arg is not _coconut_sentinel:  #66 (line in Coconut source)
                _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #66 (line in Coconut source)
            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #66 (line in Coconut source)
            if not _coconut_match_check_3:  #68 (line in Coconut source)
                if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("f" not in _coconut_match_kwargs):  #68 (line in Coconut source)
                    _coconut_match_temp_24 = _coconut_match_args[0]  #68 (line in Coconut source)
                    _coconut_match_set_name_f = _coconut_match_args[1]  #68 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_24, Failure):  #68 (line in Coconut source)
                        _coconut_match_temp_25 = _coconut_match_data_fields(_coconut_match_temp_24, Failure, 'Failure', 1)  #68 (line in Coconut source)
                        if _coconut_match_temp_25 is not None:  #68 (line in Coconut source)
                            _coconut_match_set_name_e = _coconut_match_temp_25[0]  #68 (line in Coconut source)
                            if not _coconut_match_kwargs:  #68 (line in Coconut source)
                                _coconut_match_check_3 = True  #68 (line in Coconut source)
                if _coconut_match_check_3:  #68 (line in Coconut source)
                    e = _coconut_match_set_name_e  #68 (line in Coconut source)
                    f = _coconut_match_set_name_f  #68 (line in Coconut source)

                    return Failure(f(e))  #68 (line in Coconut source)

            if not _coconut_match_check_3:  #69 (line in Coconut source)
                if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 2) != ("g" in _coconut_match_kwargs)):  #69 (line in Coconut source)
                    _coconut_match_temp_26 = _coconut_match_args[0]  #69 (line in Coconut source)
                    _coconut_match_temp_27 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("g")  #69 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_26, Success):  #69 (line in Coconut source)
                        _coconut_match_temp_28 = _coconut_match_data_fields(_coconut_match_temp_26, Success, 'Success', 1)  #69 (line in Coconut source)
                        _coconut_match_set_name_g = _coconut_match_temp_27  #69 (line in Coconut source)
                        if _coconut_match_temp_28 is not None:  #69 (line in Coconut source)
                            _coconut_match_set_name_x = _coconut_match_temp_28[0]  #69 (line in Coconut source)
                            if not _coconut_match_kwargs:  #69 (line in Coconut source)
                                _coconut_match_check_3 = True  #69 (line in Coconut source)
                if _coconut_match_check_3:  #69 (line in Coconut source)
                    x = _coconut_match_set_name_x  #69 (line in Coconut source)
                    g = _coconut_match_set_name_g  #69 (line in Coconut source)

                    return Success(g(x))  #69 (line in Coconut source)


            if _coconut_match_check_3 is False:  #66 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def __bimap__[E2, B]', _coconut_match_args, _coconut_match_kwargs)  #66 (line in Coconut source)




    if TYPE_CHECKING:  #71 (line in Coconut source)
        def __toList__(self: _coconut.typing.Union[Failure[_coconut_typevar_E_0, _coconut_typevar_A_0], Success[_coconut_typevar_E_0, _coconut_typevar_A_0]]) -> _coconut.typing.Sequence[_coconut_typevar_A_0]:  # pyright: ignore[reportGeneralTypeIssues]  #71 (line in Coconut source)

            def _coconut_case_def_exhaustiveness_check_0_3() -> None:  #71 (line in Coconut source)
                if _coconut.isinstance(self, Success) or _coconut.isinstance(self, Failure):  #71 (line in Coconut source)
                    pass  #71 (line in Coconut source)
                else:  #71 (line in Coconut source)
                    _coconut.match_must_be_total(self)  #71 (line in Coconut source)
            if _coconut.isinstance(self, Success):  #73 (line in Coconut source)
                x = self.a  #73 (line in Coconut source)
                return [x,]  #73 (line in Coconut source)
            if _coconut.isinstance(self, Failure):  #74 (line in Coconut source)
                return []  #74 (line in Coconut source)

            raise _coconut.NotImplementedError  #71 (line in Coconut source)
    else:  #71 (line in Coconut source)
        @_coconut_match_params('1 self', {"return": '_coconut.typing.Sequence[_coconut_typevar_A_0]'}, classdict=_coconut.locals())  #71 (line in Coconut source)
        def __toList__(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #71 (line in Coconut source)

            _coconut_match_check_4 = False  # type: _coconut.bool  #71 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #71 (line in Coconut source)
            if _coconut_match_first_arg is not _coconut_sentinel:  #71 (line in Coconut source)
                _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #71 (line in Coconut source)
            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #71 (line in Coconut source)
            if not _coconut_match_check_4:  #73 (line in Coconut source)
                if _coconut_match_args_len == 1:  #73 (line in Coconut source)
                    _coconut_match_temp_29 = _coconut_match_args[0]  #73 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_29, Success):  #73 (line in Coconut source)
                        _coconut_match_temp_30 = _coconut_match_data_fields(_coconut_match_temp_29, Success, 'Success', 1)  #73 (line in Coconut source)
                        if _coconut_match_temp_30 is not None:  #73 (line in Coconut source)
                            _coconut_match_set_name_x = _coconut_match_temp_30[0]  #73 (line in Coconut source)
                            if not _coconut_match_kwargs:  #73 (line in Coconut source)
                                _coconut_match_check_4 = True  #73 (line in Coconut source)
                if _coconut_match_check_4:  #73 (line in Coconut source)
                    x = _coconut_match_set_name_x  #73 (line in Coconut source)

                    return [x,]  #73 (line in Coconut source)

            if not _coconut_match_check_4:  #74 (line in Coconut source)
                if _coconut_match_args_len == 1:  #74 (line in Coconut source)
                    _coconut_match_temp_31 = _coconut_match_args[0]  #74 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_31, Failure):  #74 (line in Coconut source)
                        _coconut_match_temp_32 = _coconut_match_data_fields(_coconut_match_temp_31, Failure, 'Failure', 1)  #74 (line in Coconut source)
                        if _coconut_match_temp_32 is not None:  #74 (line in Coconut source)
                            if not _coconut_match_kwargs:  #74 (line in Coconut source)
                                _coconut_match_check_4 = True  #74 (line in Coconut source)
                if _coconut_match_check_4:  #74 (line in Coconut source)

                    return []  #74 (line in Coconut source)


            if _coconut_match_check_4 is False:  #71 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def __toList__', _coconut_match_args, _coconut_match_kwargs)  #71 (line in Coconut source)




    if TYPE_CHECKING:  #76 (line in Coconut source)
        @_coconut_tco  #76 (line in Coconut source)
        def __traverse__(self: _coconut.typing.Union[Failure[_coconut_typevar_E_0, _coconut_typevar_A_0], Success[_coconut_typevar_E_0, _coconut_typevar_A_0]], func: _coconut.typing.Callable[[T.Any], T.Any]) -> T.Any:  # pyright: ignore[reportGeneralTypeIssues]  #76 (line in Coconut source)

            if _coconut.isinstance(self, Success):  #78 (line in Coconut source)
                x = self.a  #78 (line in Coconut source)
                return (fmap)(Success, func(x))  #78 (line in Coconut source)
            v = self  #79 (line in Coconut source)
            return pure(v)  #79 (line in Coconut source)

    else:  #76 (line in Coconut source)
        @_coconut_tco  #76 (line in Coconut source)
        @_coconut_match_params('1 self, func', {"func": '_coconut.typing.Callable[[T.Any], T.Any]', "return": 'T.Any'}, classdict=_coconut.locals())  #76 (line in Coconut source)
        def __traverse__(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #76 (line in Coconut source)

            _coconut_match_check_5 = False  # type: _coconut.bool  #76 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #76 (line in Coconut source)
            if _coconut_match_first_arg is not _coconut_sentinel:  #76 (line in Coconut source)
                _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #76 (line in Coconut source)
            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #76 (line in Coconut source)
            _coconut_match_kwargs_store = _coconut_match_kwargs  #76 (line in Coconut source)
            if not _coconut_match_check_5:  #78 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #78 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("func" in _coconut_match_kwargs)):  #78 (line in Coconut source)
                    _coconut_match_temp_33 = _coconut_match_args[0]  #78 (line in Coconut source)
                    _coconut_match_temp_34 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("func")  #78 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_33, Success):  #78 (line in Coconut source)
                        _coconut_match_temp_35 = _coconut_match_data_fields(_coconut_match_temp_33, Success, 'Success', 1)  #78 (line in Coconut source)
                        _coconut_match_set_name_func = _coconut_match_temp_34  #78 (line in Coconut source)
                        if _coconut_match_temp_35 is not None:  #78 (line in Coconut source)
                            _coconut_match_set_name_x = _coconut_match_temp_35[0]  #78 (line in Coconut source)
                            if not _coconut_match_kwargs:  #78 (line in Coconut source)
                                _coconut_match_check_5 = True  #78 (line in Coconut source)
                if _coconut_match_check_5:  #78 (line in Coconut source)
                    x = _coconut_match_set_name_x  #78 (line in Coconut source)
                    func = _coconut_match_set_name_func  #78 (line in Coconut source)

                    return _coconut_tail_call_of((fmap))(Success, func(x))  #78 (line in Coconut source)

            if not _coconut_match_check_5:  #79 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #79 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("v" not in _coconut_match_kwargs):  #79 (line in Coconut source)
                    _coconut_match_set_name_v = _coconut_match_args[0]  #79 (line in Coconut source)
                    if not _coconut_match_kwargs:  #79 (line in Coconut source)
                        _coconut_match_check_5 = True  #79 (line in Coconut source)
                if _coconut_match_check_5:  #79 (line in Coconut source)
                    v = _coconut_match_set_name_v  #79 (line in Coconut source)

                    return _coconut_tail_call_of(pure)(v)  #79 (line in Coconut source)


            if _coconut_match_check_5 is False:  #76 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def __traverse__', _coconut_match_args, _coconut_match_kwargs)  #76 (line in Coconut source)




    if TYPE_CHECKING:  #81 (line in Coconut source)
        @_coconut_tco  #81 (line in Coconut source)
        def __select__(self: _coconut.typing.Union[Failure[_coconut_typevar_E_0, _coconut_typevar_A_0], Success[_coconut_typevar_E_0, _coconut_typevar_A_0]], other: Validation[_coconut_typevar_E_0, T.Any]) -> Validation[_coconut_typevar_E_0, T.Any]:  # pyright: ignore[reportGeneralTypeIssues]  #81 (line in Coconut source)

            def _coconut_case_def_exhaustiveness_check_0_4() -> None:  #81 (line in Coconut source)
                if _coconut.isinstance(self, Failure) or _coconut.isinstance(self, Success):  #81 (line in Coconut source)
                    pass  #81 (line in Coconut source)
                else:  #81 (line in Coconut source)
                    _coconut.match_must_be_total(self)  #81 (line in Coconut source)
            _coconut_case_fields_0 = _coconut_match_fields(None, Left, 'Left', 1)  # type: _coconut_matched_fields  #84 (line in Coconut source)
            _coconut_case_fields_1 = _coconut_match_fields(None, Right, 'Right', 1)  # type: _coconut_matched_fields  #85 (line in Coconut source)
            if _coconut.isinstance(self, Failure):  #83 (line in Coconut source)
                e = self.e  #83 (line in Coconut source)
                return Failure(e)  #83 (line in Coconut source)
            if _coconut.isinstance(self, Success) and _coconut.isinstance(self.a, Left) and _coconut.bool():  #84 (line in Coconut source)
                _coconut_case_x_0 = _coconut.data_fields_tuple(_coconut.fields_of(Left)(self.a))[0]  #84 (line in Coconut source)
                return other.__fmap__(lambda f: f(_coconut_case_x_0))  #84 (line in Coconut source)
            if _coconut.isinstance(self, Success) and _coconut.isinstance(self.a, Right) and _coconut.bool():  #85 (line in Coconut source)
                _coconut_case_x_1 = _coconut.data_fields_tuple(_coconut.fields_of(Right)(self.a))[0]  #85 (line in Coconut source)
                return Success(_coconut_case_x_1)  #85 (line in Coconut source)
            if _coconut.isinstance(self, Success):  #86 (line in Coconut source)
                _coconut_case_x_2 = _coconut_sentinel  #86 (line in Coconut source)
                raise TypeError(f"select: expected an Either, but got {_coconut_case_x_2!r}")  #87 (line in Coconut source)


            raise _coconut.NotImplementedError  #81 (line in Coconut source)
    else:  #81 (line in Coconut source)
        @_coconut_tco  #81 (line in Coconut source)
        @_coconut_match_params('1 self, other', {"other": 'Validation[_coconut_typevar_E_0, T.Any]', "return": 'Validation[_coconut_typevar_E_0, T.Any]'}, classdict=_coconut.locals())  #81 (line in Coconut source)
        def __select__(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #81 (line in Coconut source)

            _coconut_match_check_6 = False  # type: _coconut.bool  #81 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #81 (line in Coconut source)
            if _coconut_match_first_arg is not _coconut_sentinel:  #81 (line in Coconut source)
                _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #81 (line in Coconut source)
            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #81 (line in Coconut source)
            _coconut_match_kwargs_store = _coconut_match_kwargs  #81 (line in Coconut source)
            if not _coconut_match_check_6:  #83 (line in Coconut source)
                if _coconut_match_args_len == 2:  #83 (line in Coconut source)
                    _coconut_match_temp_36 = _coconut_match_args[0]  #83 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_36, Failure):  #83 (line in Coconut source)
                        _coconut_match_temp_37 = _coconut_match_data_fields(_coconut_match_temp_36, Failure, 'Failure', 1)  #83 (line in Coconut source)
                        if _coconut_match_temp_37 is not None:  #83 (line in Coconut source)
                            _coconut_match_set_name_e = _coconut_match_temp_37[0]  #83 (line in Coconut source)
                            if not _coconut_match_kwargs:  #83 (line in Coconut source)
                                _coconut_match_check_6 = True  #83 (line in Coconut source)
                if _coconut_match_check_6:  #83 (line in Coconut source)
                    e = _coconut_match_set_name_e  #83 (line in Coconut source)

                    return Failure(e)  #83 (line in Coconut source)

            if not _coconut_match_check_6:  #84 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #84 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("other" in _coconut_match_kwargs)):  #84 (line in Coconut source)
                    _coconut_match_temp_38 = _coconut_match_args[0]  #84 (line in Coconut source)
                    _coconut_match_temp_39 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("other")  #84 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_38, Success):  #84 (line in Coconut source)
                        _coconut_match_temp_40 = _coconut_match_data_fields(_coconut_match_temp_38, Success, 'Success', 1)  #84 (line in Coconut source)
                        _coconut_match_set_name_other = _coconut_match_temp_39  #84 (line in Coconut source)
                        if _coconut_match_temp_40 is not None:  #84 (line in Coconut source)
                            _coconut_match_temp_41 = _coconut_match_temp_40[0]  #84 (line in Coconut source)
                            if _coconut.isinstance(_coconut_match_temp_41, Left if TYPE_CHECKING or _coconut_type(Left) is _coconut_type else _coconut_checkable(Left)):  #84 (line in Coconut source)
                                _coconut_match_temp_42 = _coconut_match_fields(_coconut_match_temp_41, Left, 'Left', 1)  # type: _coconut_matched_fields  #84 (line in Coconut source)
                                if _coconut_match_temp_42 is not None:  #84 (line in Coconut source)
                                    _coconut_match_set_name_x = _coconut_match_temp_42[0]  #84 (line in Coconut source)
                                    if not _coconut_match_kwargs:  #84 (line in Coconut source)
                                        _coconut_match_check_6 = True  #84 (line in Coconut source)
                                elif not TYPE_CHECKING and _coconut_match_temp_42 is None:  #84 (line in Coconut source)
                                    _coconut_match_check_6 = None  #84 (line in Coconut source)
                                    _coconut_match_left_out_0 = (_coconut_match_temp_41, Left, 'Left', 1, ())  #84 (line in Coconut source)
                if _coconut_match_check_6:  #84 (line in Coconut source)
                    x = _coconut_match_set_name_x  #84 (line in Coconut source)
                    other = _coconut_match_set_name_other  #84 (line in Coconut source)

                    return _coconut_tail_call_of(other.__fmap__)(lambda f: f(x))  #84 (line in Coconut source)

            if not _coconut_match_check_6:  #85 (line in Coconut source)
                if not TYPE_CHECKING:  #85 (line in Coconut source)
                    _coconut_case_fact_1 = (_coconut.isinstance(_coconut_match_args[0], Success)) if _coconut_match_args_len == 2 else False  #85 (line in Coconut source)
                if TYPE_CHECKING or _coconut_case_fact_1:  #85 (line in Coconut source)
                    _coconut_match_kwargs = _coconut_match_kwargs_store  #85 (line in Coconut source)
                    if _coconut_match_args_len == 2:  #85 (line in Coconut source)
                        _coconut_match_temp_43 = _coconut_match_args[0]  #85 (line in Coconut source)
                        if (not TYPE_CHECKING or _coconut.isinstance(_coconut_match_temp_43, Success)):  #85 (line in Coconut source)
                            _coconut_match_temp_44 = _coconut_match_data_fields(_coconut_match_temp_43, Success, 'Success', 1)  #85 (line in Coconut source)
                            if _coconut_match_temp_44 is not None:  #85 (line in Coconut source)
                                _coconut_match_temp_45 = _coconut_match_temp_44[0]  #85 (line in Coconut source)
                                if _coconut.isinstance(_coconut_match_temp_45, Right if TYPE_CHECKING or _coconut_type(Right) is _coconut_type else _coconut_checkable(Right)):  #85 (line in Coconut source)
                                    _coconut_match_temp_46 = _coconut_match_fields(_coconut_match_temp_45, Right, 'Right', 1)  # type: _coconut_matched_fields  #85 (line in Coconut source)
                                    if _coconut_match_temp_46 is not None:  #85 (line in Coconut source)
                                        _coconut_match_set_name_x = _coconut_match_temp_46[0]  #85 (line in Coconut source)
                                        if not _coconut_match_kwargs:  #85 (line in Coconut source)
                                            _coconut_match_check_6 = True  #85 (line in Coconut source)
                                    elif not TYPE_CHECKING and _coconut_match_temp_46 is None:  #85 (line in Coconut source)
                                        _coconut_match_check_6 = None  #85 (line in Coconut source)
                                        _coconut_match_left_out_0 = (_coconut_match_temp_45, Right, 'Right', 1, ())  #85 (line in Coconut source)
                    if _coconut_match_check_6:  #85 (line in Coconut source)
                        x = _coconut_match_set_name_x  #85 (line in Coconut source)

                        return Success(x)  #85 (line in Coconut source)

            if not _coconut_match_check_6:  #86 (line in Coconut source)
                if TYPE_CHECKING or _coconut_case_fact_1:  #86 (line in Coconut source)
                    _coconut_match_kwargs = _coconut_match_kwargs_store  #86 (line in Coconut source)
                    if _coconut_match_args_len == 2:  #86 (line in Coconut source)
                        _coconut_match_temp_47 = _coconut_match_args[0]  #86 (line in Coconut source)
                        if (not TYPE_CHECKING or _coconut.isinstance(_coconut_match_temp_47, Success)):  #86 (line in Coconut source)
                            _coconut_match_temp_48 = _coconut_match_data_fields(_coconut_match_temp_47, Success, 'Success', 1)  #86 (line in Coconut source)
                            if _coconut_match_temp_48 is not None:  #86 (line in Coconut source)
                                _coconut_match_set_name_x = _coconut_match_temp_48[0]  #86 (line in Coconut source)
                                if not _coconut_match_kwargs:  #86 (line in Coconut source)
                                    _coconut_match_check_6 = True  #86 (line in Coconut source)
                    if _coconut_match_check_6:  #86 (line in Coconut source)
                        x = _coconut_match_set_name_x  #86 (line in Coconut source)

                        raise TypeError(f"select: expected an Either, but got {x!r}")  #87 (line in Coconut source)



            if not _coconut_match_check_6:  #81 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def __select__', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_6 is None and _coconut_match_left_out_0)  #81 (line in Coconut source)




    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #26 (line in Coconut source)
if TYPE_CHECKING:  #30 (line in Coconut source)
    class _coconut_data_fields_Failure(_coconut.typing.Tuple['_coconut_typevar_E_0'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_E_0, _coconut_typevar_A_0]):  #30 (line in Coconut source)
        __match_args__ = ('e',)  #30 (line in Coconut source)
        def __new__(cls, e: '_coconut_typevar_E_0') -> 'Failure[_coconut_typevar_E_0, _coconut.typing.Any]':  #30 (line in Coconut source)
            raise _coconut.NotImplementedError()  #30 (line in Coconut source)
        @_coconut.property  #30 (line in Coconut source)
        def e(self) -> '_coconut_typevar_E_0':  #30 (line in Coconut source)
            raise _coconut.NotImplementedError()  #30 (line in Coconut source)
else:  #30 (line in Coconut source)
    class _coconut_data_fields_Failure(_coconut.NamedTuple("Failure", [("e", '_coconut_typevar_E_0')]), _coconut.typing.Generic[_coconut_typevar_E_0, _coconut_typevar_A_0]):  #30 (line in Coconut source)
        __slots__ = ()  #30 (line in Coconut source)
class Failure(_coconut_union_Validation[_coconut_typevar_E_0, _coconut_typevar_A_0], _coconut_data_fields_Failure[_coconut_typevar_E_0, _coconut_typevar_A_0], _coconut.union_variant):  #30 (line in Coconut source)
    __slots__ = ()  #30 (line in Coconut source)
    _coconut_is_data = True  #30 (line in Coconut source)
    __match_args__ = ('e',)  #30 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #30 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #30 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #30 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #30 (line in Coconut source)
    def __eq__(self, other):  #30 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #30 (line in Coconut source)
    def __hash__(self):  #30 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #30 (line in Coconut source)
    if not TYPE_CHECKING:  #30 (line in Coconut source)
        e: _coconut_typevar_E_0  #30 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #30 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #30 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #30 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #30 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #30 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #30 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (e,) = _coconut.data_field_getters(1)  #30 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #30 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('e',))  #30 (line in Coconut source)
if TYPE_CHECKING:  #31 (line in Coconut source)
    class _coconut_data_fields_Success(_coconut.typing.Tuple['_coconut_typevar_A_0'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_E_0, _coconut_typevar_A_0]):  #31 (line in Coconut source)
        __match_args__ = ('a',)  #31 (line in Coconut source)
        def __new__(cls, a: '_coconut_typevar_A_0') -> 'Success[_coconut.typing.Any, _coconut_typevar_A_0]':  #31 (line in Coconut source)
            raise _coconut.NotImplementedError()  #31 (line in Coconut source)
        @_coconut.property  #31 (line in Coconut source)
        def a(self) -> '_coconut_typevar_A_0':  #31 (line in Coconut source)
            raise _coconut.NotImplementedError()  #31 (line in Coconut source)
else:  #31 (line in Coconut source)
    class _coconut_data_fields_Success(_coconut.NamedTuple("Success", [("a", '_coconut_typevar_A_0')]), _coconut.typing.Generic[_coconut_typevar_E_0, _coconut_typevar_A_0]):  #31 (line in Coconut source)
        __slots__ = ()  #31 (line in Coconut source)
class Success(_coconut_union_Validation[_coconut_typevar_E_0, _coconut_typevar_A_0], _coconut_data_fields_Success[_coconut_typevar_E_0, _coconut_typevar_A_0], _coconut.union_variant):  #31 (line in Coconut source)
    __slots__ = ()  #31 (line in Coconut source)
    _coconut_is_data = True  #31 (line in Coconut source)
    __match_args__ = ('a',)  #31 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #31 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #31 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #31 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #31 (line in Coconut source)
    def __eq__(self, other):  #31 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #31 (line in Coconut source)
    def __hash__(self):  #31 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #31 (line in Coconut source)
    if not TYPE_CHECKING:  #31 (line in Coconut source)
        a: _coconut_typevar_A_0  #31 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #31 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #31 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #31 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #31 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #31 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #31 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (a,) = _coconut.data_field_getters(1)  #31 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #31 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('a',))  #31 (line in Coconut source)

if TYPE_CHECKING:  #26 (line in Coconut source)
    Validation: _coconut.typing.TypeAlias = _coconut.typing.Union[Failure[_coconut_typevar_E_0, _coconut_typevar_A_0], Success[_coconut_typevar_E_0, _coconut_typevar_A_0]]  #26 (line in Coconut source)
else:  #26 (line in Coconut source)
    _coconut_union_Validation.__union_variants__ = (Failure, Success)  #26 (line in Coconut source)
    _coconut_union_Validation.__union__ = _coconut_union_Validation  #26 (line in Coconut source)
    Validation = _coconut_union_Validation  #26 (line in Coconut source)

if TYPE_CHECKING:  #90 (line in Coconut source)
    _coconut_typevar_E_1 = _coconut.typing.TypeVar("_coconut_typevar_E_1", infer_variance=True)  #90 (line in Coconut source)
    _coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #90 (line in Coconut source)
    _coconut_typevar_B_3 = _coconut.typing.TypeVar("_coconut_typevar_B_3", infer_variance=True)  #90 (line in Coconut source)
    @_coconut_tco  #90 (line in Coconut source)
    def validation(f: _coconut.typing.Callable[[_coconut_typevar_E_1], _coconut_typevar_B_3], g: _coconut.typing.Callable[[_coconut_typevar_A_1], _coconut_typevar_B_3], v: Validation[_coconut_typevar_E_1, _coconut_typevar_A_1]) -> _coconut_typevar_B_3:  #90 (line in Coconut source)
        """
    validation :: (e -> b) -> (a -> b) -> Validation e a -> b
    """  #90 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_5() -> None:  #90 (line in Coconut source)
            if _coconut.isinstance(v, Failure) or _coconut.isinstance(v, Success):  #90 (line in Coconut source)
                pass  #90 (line in Coconut source)
            else:  #90 (line in Coconut source)
                _coconut.match_must_be_total(v)  #90 (line in Coconut source)
        if _coconut.isinstance(v, Failure):  #95 (line in Coconut source)
            e = v.e  #95 (line in Coconut source)
            return f(e)  #95 (line in Coconut source)
        if _coconut.isinstance(v, Success):  #96 (line in Coconut source)
            x = v.a  #96 (line in Coconut source)
            return g(x)  #96 (line in Coconut source)


        raise _coconut.NotImplementedError  #90 (line in Coconut source)
else:  #90 (line in Coconut source)
    @_coconut_tco  #90 (line in Coconut source)
    @_coconut_match_params('3 f, g, v')  #90 (line in Coconut source)
    def validation(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #90 (line in Coconut source)
        """
    validation :: (e -> b) -> (a -> b) -> Validation e a -> b
    """  #90 (line in Coconut source)

        _coconut_match_check_7 = False  # type: _coconut.bool  #90 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #90 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #90 (line in Coconut source)
        if not _coconut_match_check_7:  #95 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("f" not in _coconut_match_kwargs):  #95 (line in Coconut source)
                _coconut_match_set_name_f = _coconut_match_args[0]  #95 (line in Coconut source)
                _coconut_match_temp_49 = _coconut_match_args[2]  #95 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_49, Failure):  #95 (line in Coconut source)
                    _coconut_match_temp_50 = _coconut_match_data_fields(_coconut_match_temp_49, Failure, 'Failure', 1)  #95 (line in Coconut source)
                    if _coconut_match_temp_50 is not None:  #95 (line in Coconut source)
                        _coconut_match_set_name_e = _coconut_match_temp_50[0]  #95 (line in Coconut source)
                        if not _coconut_match_kwargs:  #95 (line in Coconut source)
                            _coconut_match_check_7 = True  #95 (line in Coconut source)
            if _coconut_match_check_7:  #95 (line in Coconut source)
                f = _coconut_match_set_name_f  #95 (line in Coconut source)
                e = _coconut_match_set_name_e  #95 (line in Coconut source)

                return _coconut_tail_call_of(f)(e)  #95 (line in Coconut source)

        if not _coconut_match_check_7:  #96 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("g" not in _coconut_match_kwargs):  #96 (line in Coconut source)
                _coconut_match_set_name_g = _coconut_match_args[1]  #96 (line in Coconut source)
                _coconut_match_temp_51 = _coconut_match_args[2]  #96 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_51, Success):  #96 (line in Coconut source)
                    _coconut_match_temp_52 = _coconut_match_data_fields(_coconut_match_temp_51, Success, 'Success', 1)  #96 (line in Coconut source)
                    if _coconut_match_temp_52 is not None:  #96 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_52[0]  #96 (line in Coconut source)
                        if not _coconut_match_kwargs:  #96 (line in Coconut source)
                            _coconut_match_check_7 = True  #96 (line in Coconut source)
            if _coconut_match_check_7:  #96 (line in Coconut source)
                g = _coconut_match_set_name_g  #96 (line in Coconut source)
                x = _coconut_match_set_name_x  #96 (line in Coconut source)

                return _coconut_tail_call_of(g)(x)  #96 (line in Coconut source)



        if _coconut_match_check_7 is False:  #90 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def validation[E, A, B]', _coconut_match_args, _coconut_match_kwargs)  #90 (line in Coconut source)




_coconut_typevar_E_2 = _coconut.typing.TypeVar("_coconut_typevar_E_2", infer_variance=True)  #99 (line in Coconut source)
_coconut_typevar_A_2 = _coconut.typing.TypeVar("_coconut_typevar_A_2", infer_variance=True)  #99 (line in Coconut source)

def validate(err: _coconut_typevar_E_2, pred: _coconut.typing.Callable[[_coconut_typevar_A_2], bool], x: _coconut_typevar_A_2) -> Validation[_coconut_typevar_E_2, _coconut_typevar_A_2]:  #99 (line in Coconut source)
    """
    validate :: e -> (a -> Bool) -> a -> Validation e a
    -- x if it satisfies pred, and otherwise err (from the validation package)
    """  #103 (line in Coconut source)
    return Success(x) if pred(x) else Failure(err)  #104 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(validate)  #99 (line in Coconut source)


if TYPE_CHECKING:  #107 (line in Coconut source)
    _coconut_typevar_E_3 = _coconut.typing.TypeVar("_coconut_typevar_E_3", infer_variance=True)  #107 (line in Coconut source)
    _coconut_typevar_A_3 = _coconut.typing.TypeVar("_coconut_typevar_A_3", infer_variance=True)  #107 (line in Coconut source)
    _coconut_typevar_B_4 = _coconut.typing.TypeVar("_coconut_typevar_B_4", infer_variance=True)  #107 (line in Coconut source)
    @_coconut_tco  #107 (line in Coconut source)
    def andThen(v: Validation[_coconut_typevar_E_3, _coconut_typevar_A_3], func: _coconut.typing.Callable[[_coconut_typevar_A_3], Validation[_coconut_typevar_E_3, _coconut_typevar_B_4]]) -> Validation[_coconut_typevar_E_3, _coconut_typevar_B_4]:  #107 (line in Coconut source)
        """
    andThen :: Validation e a -> (a -> Validation e b) -> Validation e b
    -- like bind for Either: func is only called for a Success, so its errors
    --  aren't combined with the ones before it
    """  #107 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_6() -> None:  #107 (line in Coconut source)
            if _coconut.isinstance(v, Success) or _coconut.isinstance(v, Failure):  #107 (line in Coconut source)
                pass  #107 (line in Coconut source)
            else:  #107 (line in Coconut source)
                _coconut.match_must_be_total(v)  #107 (line in Coconut source)
        if _coconut.isinstance(v, Success):  #114 (line in Coconut source)
            x = v.a  #114 (line in Coconut source)
            return func(x)  #114 (line in Coconut source)
        if _coconut.isinstance(v, Failure):  #115 (line in Coconut source)
            e = v.e  #115 (line in Coconut source)
            return Failure(e)  #115 (line in Coconut source)


        raise _coconut.NotImplementedError  #107 (line in Coconut source)
else:  #107 (line in Coconut source)
    @_coconut_tco  #107 (line in Coconut source)
    @_coconut_match_params('1 v, func')  #107 (line in Coconut source)
    def andThen(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #107 (line in Coconut source)
        """
    andThen :: Validation e a -> (a -> Validation e b) -> Validation e b
    -- like bind for Either: func is only called for a Success, so its errors
    --  aren't combined with the ones before it
    """  #107 (line in Coconut source)

        _coconut_match_check_8 = False  # type: _coconut.bool  #107 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #107 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #107 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #107 (line in Coconut source)
        if not _coconut_match_check_8:  #114 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #114 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("func" in _coconut_match_kwargs)):  #114 (line in Coconut source)
                _coconut_match_temp_53 = _coconut_match_args[0]  #114 (line in Coconut source)
                _coconut_match_temp_54 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("func")  #114 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_53, Success):  #114 (line in Coconut source)
                    _coconut_match_temp_55 = _coconut_match_data_fields(_coconut_match_temp_53, Success, 'Success', 1)  #114 (line in Coconut source)
                    _coconut_match_set_name_func = _coconut_match_temp_54  #114 (line in Coconut source)
                    if _coconut_match_temp_55 is not None:  #114 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_55[0]  #114 (line in Coconut source)
                        if not _coconut_match_kwargs:  #114 (line in Coconut source)
                            _coconut_match_check_8 = True  #114 (line in Coconut source)
            if _coconut_match_check_8:  #114 (line in Coconut source)
                x = _coconut_match_set_name_x  #114 (line in Coconut source)
                func = _coconut_match_set_name_func  #114 (line in Coconut source)

                return _coconut_tail_call_of(func)(x)  #114 (line in Coconut source)

        if not _coconut_match_check_8:  #115 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #115 (line in Coconut source)
            if _coconut_match_args_len == 2:  #115 (line in Coconut source)
                _coconut_match_temp_56 = _coconut_match_args[0]  #115 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_56, Failure):  #115 (line in Coconut source)
                    _coconut_match_temp_57 = _coconut_match_data_fields(_coconut_match_temp_56, Failure, 'Failure', 1)  #115 (line in Coconut source)
                    if _coconut_match_temp_57 is not None:  #115 (line in Coconut source)
                        _coconut_match_set_name_e = _coconut_match_temp_57[0]  #115 (line in Coconut source)
                        if not _coconut_match_kwargs:  #115 (line in Coconut source)
                            _coconut_match_check_8 = True  #115 (line in Coconut source)
            if _coconut_match_check_8:  #115 (line in Coconut source)
                e = _coconut_match_set_name_e  #115 (line in Coconut source)

                return Failure(e)  #115 (line in Coconut source)



        if _coconut_match_check_8 is False:  #107 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def andThen[E, A, B]', _coconut_match_args, _coconut_match_kwargs)  #107 (line in Coconut source)




if TYPE_CHECKING:  #118 (line in Coconut source)
    _coconut_typevar_E_4 = _coconut.typing.TypeVar("_coconut_typevar_E_4", infer_variance=True)  #118 (line in Coconut source)
    _coconut_typevar_A_4 = _coconut.typing.TypeVar("_coconut_typevar_A_4", infer_variance=True)  #118 (line in Coconut source)
    def eitherToValidation(e: Either[_coconut_typevar_E_4, _coconut_typevar_A_4]) -> Validation[_coconut_typevar_E_4, _coconut_typevar_A_4]:  #118 (line in Coconut source)
        """
    eitherToValidation :: Either e a -> Validation e a
    """  #118 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_7() -> None:  #118 (line in Coconut source)
            if _coconut.isinstance(e, _coconut.unhandled_data_type(Left, 1)[0] or Left) or _coconut.isinstance(e, _coconut.unhandled_data_type(Right, 1)[0] or Right):  #118 (line in Coconut source)
                pass  #118 (line in Coconut source)
            else:  #118 (line in Coconut source)
                _coconut.match_must_be_total(e)  #118 (line in Coconut source)
        _coconut_case_fields_2 = _coconut_match_fields(None, Left, 'Left', 1)  # type: _coconut_matched_fields  #123 (line in Coconut source)
        _coconut_case_fields_3 = _coconut_match_fields(None, Right, 'Right', 1)  # type: _coconut_matched_fields  #124 (line in Coconut source)
        if _coconut.isinstance(e, Left):  #123 (line in Coconut source)
            _coconut_case_e_2 = _coconut.data_fields_tuple(_coconut.fields_of(Left)(e))[0]  #123 (line in Coconut source)
            return Failure(_coconut_case_e_2)  #123 (line in Coconut source)
        if _coconut.isinstance(e, Right):  #124 (line in Coconut source)
            x = _coconut.data_fields_tuple(_coconut.fields_of(Right)(e))[0]  #124 (line in Coconut source)
            return Success(x)  #124 (line in Coconut source)


        raise _coconut.NotImplementedError  #118 (line in Coconut source)
else:  #118 (line in Coconut source)
    @_coconut_match_params('1 e')  #118 (line in Coconut source)
    def eitherToValidation(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #118 (line in Coconut source)
        """
    eitherToValidation :: Either e a -> Validation e a
    """  #118 (line in Coconut source)

        _coconut_match_check_9 = False  # type: _coconut.bool  #118 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #118 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #118 (line in Coconut source)
        if not _coconut_match_check_9:  #123 (line in Coconut source)
            if _coconut_match_args_len == 1:  #123 (line in Coconut source)
                _coconut_match_temp_58 = _coconut_match_args[0]  #123 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_58, Left if TYPE_CHECKING or _coconut_type(Left) is _coconut_type else _coconut_checkable(Left)):  #123 (line in Coconut source)
                    _coconut_match_temp_59 = _coconut_match_fields(_coconut_match_temp_58, Left, 'Left', 1)  # type: _coconut_matched_fields  #123 (line in Coconut source)
                    if _coconut_match_temp_59 is not None:  #123 (line in Coconut source)
                        _coconut_match_set_name_e = _coconut_match_temp_59[0]  #123 (line in Coconut source)
                        if not _coconut_match_kwargs:  #123 (line in Coconut source)
                            _coconut_match_check_9 = True  #123 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_59 is None:  #123 (line in Coconut source)
                        _coconut_match_check_9 = None  #123 (line in Coconut source)
                        _coconut_match_left_out_1 = (_coconut_match_temp_58, Left, 'Left', 1, ())  #123 (line in Coconut source)
            if _coconut_match_check_9:  #123 (line in Coconut source)
                e = _coconut_match_set_name_e  #123 (line in Coconut source)

                return Failure(e)  #123 (line in Coconut source)

        if not _coconut_match_check_9:  #124 (line in Coconut source)
            if _coconut_match_args_len == 1:  #124 (line in Coconut source)
                _coconut_match_temp_60 = _coconut_match_args[0]  #124 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_60, Right if TYPE_CHECKING or _coconut_type(Right) is _coconut_type else _coconut_checkable(Right)):  #124 (line in Coconut source)
                    _coconut_match_temp_61 = _coconut_match_fields(_coconut_match_temp_60, Right, 'Right', 1)  # type: _coconut_matched_fields  #124 (line in Coconut source)
                    if _coconut_match_temp_61 is not None:  #124 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_61[0]  #124 (line in Coconut source)
                        if not _coconut_match_kwargs:  #124 (line in Coconut source)
                            _coconut_match_check_9 = True  #124 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_61 is None:  #124 (line in Coconut source)
                        _coconut_match_check_9 = None  #124 (line in Coconut source)
                        _coconut_match_left_out_1 = (_coconut_match_temp_60, Right, 'Right', 1, ())  #124 (line in Coconut source)
            if _coconut_match_check_9:  #124 (line in Coconut source)
                x = _coconut_match_set_name_x  #124 (line in Coconut source)

                return Success(x)  #124 (line in Coconut source)



        if not _coconut_match_check_9:  #118 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def eitherToValidation[E, A]', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_9 is None and _coconut_match_left_out_1)  #118 (line in Coconut source)




if TYPE_CHECKING:  #127 (line in Coconut source)
    _coconut_typevar_E_5 = _coconut.typing.TypeVar("_coconut_typevar_E_5", infer_variance=True)  #127 (line in Coconut source)
    _coconut_typevar_A_5 = _coconut.typing.TypeVar("_coconut_typevar_A_5", infer_variance=True)  #127 (line in Coconut source)
    @_coconut_tco  #127 (line in Coconut source)
    def validationToEither(v: Validation[_coconut_typevar_E_5, _coconut_typevar_A_5]) -> Either[_coconut_typevar_E_5, _coconut_typevar_A_5]:  #127 (line in Coconut source)
        """
    validationToEither :: Validation e a -> Either e a
    """  #127 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_8() -> None:  #127 (line in Coconut source)
            if _coconut.isinstance(v, Failure) or _coconut.isinstance(v, Success):  #127 (line in Coconut source)
                pass  #127 (line in Coconut source)
            else:  #127 (line in Coconut source)
                _coconut.match_must_be_total(v)  #127 (line in Coconut source)
        if _coconut.isinstance(v, Failure):  #132 (line in Coconut source)
            e = v.e  #132 (line in Coconut source)
            return Left(e)  #132 (line in Coconut source)
        if _coconut.isinstance(v, Success):  #133 (line in Coconut source)
            x = v.a  #133 (line in Coconut source)
            return Right(x)  #133 (line in Coconut source)


        #: _Success :: Prism (Validation c a) (Validation c b) a b
        raise _coconut.NotImplementedError  #127 (line in Coconut source)
else:  #127 (line in Coconut source)
    @_coconut_tco  #127 (line in Coconut source)
    @_coconut_match_params('1 v')  #127 (line in Coconut source)
    def validationToEither(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #127 (line in Coconut source)
        """
    validationToEither :: Validation e a -> Either e a
    """  #127 (line in Coconut source)

        _coconut_match_check_10 = False  # type: _coconut.bool  #127 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #127 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #127 (line in Coconut source)
        if not _coconut_match_check_10:  #132 (line in Coconut source)
            if _coconut_match_args_len == 1:  #132 (line in Coconut source)
                _coconut_match_temp_62 = _coconut_match_args[0]  #132 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_62, Failure):  #132 (line in Coconut source)
                    _coconut_match_temp_63 = _coconut_match_data_fields(_coconut_match_temp_62, Failure, 'Failure', 1)  #132 (line in Coconut source)
                    if _coconut_match_temp_63 is not None:  #132 (line in Coconut source)
                        _coconut_match_set_name_e = _coconut_match_temp_63[0]  #132 (line in Coconut source)
                        if not _coconut_match_kwargs:  #132 (line in Coconut source)
                            _coconut_match_check_10 = True  #132 (line in Coconut source)
            if _coconut_match_check_10:  #132 (line in Coconut source)
                e = _coconut_match_set_name_e  #132 (line in Coconut source)

                return _coconut_tail_call_of(Left)(e)  #132 (line in Coconut source)

        if not _coconut_match_check_10:  #133 (line in Coconut source)
            if _coconut_match_args_len == 1:  #133 (line in Coconut source)
                _coconut_match_temp_64 = _coconut_match_args[0]  #133 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_64, Success):  #133 (line in Coconut source)
                    _coconut_match_temp_65 = _coconut_match_data_fields(_coconut_match_temp_64, Success, 'Success', 1)  #133 (line in Coconut source)
                    if _coconut_match_temp_65 is not None:  #133 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_65[0]  #133 (line in Coconut source)
                        if not _coconut_match_kwargs:  #133 (line in Coconut source)
                            _coconut_match_check_10 = True  #133 (line in Coconut source)
            if _coconut_match_check_10:  #133 (line in Coconut source)
                x = _coconut_match_set_name_x  #133 (line in Coconut source)

                return _coconut_tail_call_of(Right)(x)  #133 (line in Coconut source)




        if _coconut_match_check_10 is False:  #127 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def validationToEither[E, A]', _coconut_match_args, _coconut_match_kwargs)  #127 (line in Coconut source)




_Success: Prism = prism(Success, lambda v: Right(v.a) if (_coconut.isinstance)(v, Success) else Left(v))  #137 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #137 (line in Coconut source)

#: _Failure :: Prism (Validation a c) (Validation b c) a b
_Failure: Prism = prism(Failure, lambda v: Right(v.e) if (_coconut.isinstance)(v, Failure) else Left(v))  #140 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #140 (line in Coconut source)

#: _Validation :: Iso (Validation e a) (Validation g b) (Either e a) (Either g b)
_Validation: Iso = iso(validationToEither, eitherToValidation)  #143 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #143 (line in Coconut source)


@_coconut_tco  #146 (line in Coconut source)
def _with_either(func: _coconut.typing.Callable[[T.Any, T.Any], T.Any], x: T.Any, y: T.Any) -> T.Any:  #146 (line in Coconut source)
    return _coconut_tail_call_of(validationToEither)(func(eitherToValidation(x), eitherToValidation(y)))  #147 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_with_either)  #146 (line in Coconut source)


@_coconut_tco  #150 (line in Coconut source)
def vap(ef: Either, ex: Either) -> Either:  #150 (line in Coconut source)
    """
    vap :: Semigroup m => Either m (a -> b) -> Either m a -> Either m b
    -- <*> for Eithers, but combining the errors
    """  #154 (line in Coconut source)
    return _coconut_tail_call_of(_with_either)(lambda f, x: f.__ap__(x), ef, ex)  #155 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(vap)  #150 (line in Coconut source)


_coconut_typevar_E_6 = _coconut.typing.TypeVar("_coconut_typevar_E_6", infer_variance=True)  #158 (line in Coconut source)
_coconut_typevar_A_6 = _coconut.typing.TypeVar("_coconut_typevar_A_6", infer_variance=True)  #158 (line in Coconut source)

@_coconut_tco  #161 (line in Coconut source)
def ealt(v1: Validation[_coconut_typevar_E_6, _coconut_typevar_A_6], v2: Validation[_coconut_typevar_E_6, _coconut_typevar_A_6]) -> Validation[_coconut_typevar_E_6, _coconut_typevar_A_6]:  #158 (line in Coconut source)
    """
    ealt :: Validation e a -> Validation e a -> Validation e a
    """  #161 (line in Coconut source)
    return _coconut_tail_call_of(v1.__alt__)(v2)  #162 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(ealt)  #158 (line in Coconut source)


__all__ = [  #165 (line in Coconut source)
    "Failure",  #166 (line in Coconut source)
    "Success",  #167 (line in Coconut source)
    "Validation",  #168 (line in Coconut source)
    "validation",  #169 (line in Coconut source)
    "validate",  #170 (line in Coconut source)
    "andThen",  #171 (line in Coconut source)
    "eitherToValidation",  #172 (line in Coconut source)
    "validationToEither",  #173 (line in Coconut source)
    "_Success",  #174 (line in Coconut source)
    "_Failure",  #175 (line in Coconut source)
    "_Validation",  #176 (line in Coconut source)
    "vap",  #177 (line in Coconut source)
    "ealt"]  #178 (line in Coconut source)
