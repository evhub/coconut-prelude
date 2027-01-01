#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xd366005a

# Compiled with Coconut version 3.4.0-post_dev142
# This file was compiled from ../../../prelude-source/Control/Applicative/Lift.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Control.Applicative.Lift: adds a pure case to an Applicative (the
transformers package), and Errors, the Applicative that collects every
error instead of stopping at the first (unlike Either):

    def check_age(n) = pure(n) if n >= 0 else failure(["negative age"])
    def check_name(s) = pure(s) if s else failure(["empty name"])
    person = liftA2(Person, check_name(""), check_age(-1))
    runErrors(person) == Left(["empty name", "negative age"])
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



if TYPE_CHECKING:  #12 (line in Coconut source)
    import typing as T  #12 (line in Coconut source)
else:  #12 (line in Coconut source)
    try:  #12 (line in Coconut source)
        T = _coconut.typing  #12 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #12 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #12 (line in Coconut source)

from prelude.base.classes import fmap  #14 (line in Coconut source)
from prelude.base.classes import pure  #14 (line in Coconut source)
from prelude.base.classes import ap  #14 (line in Coconut source)
from prelude.base.classes import asTypeOf  #14 (line in Coconut source)
from prelude.base.classes import Polymorphic  #14 (line in Coconut source)
from prelude.base.types import Left  #15 (line in Coconut source)
from prelude.base.types import Right  #15 (line in Coconut source)
from prelude.base.types import either  #15 (line in Coconut source)
from prelude.base.foldable import toList  #16 (line in Coconut source)
from prelude.base.foldable import traverse  #16 (line in Coconut source)
from prelude.Data.Functor.Const import Const  #17 (line in Coconut source)


class _coconut_union_Lift(_coconut.union_base):  #20 (line in Coconut source)
    """
    data Lift f a = Pure a | Other (f a)
    -- Pure values combine with anything without using f's effects
    """  #24 (line in Coconut source)
    __slots__ = ()  #20 (line in Coconut source)
    if TYPE_CHECKING:  #20 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[Pure], _coconut.typing.Type[Other]], ...]]'  #20 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_Lift]]'  #20 (line in Coconut source)
    else:  #20 (line in Coconut source)
        _coconut_union_variants = ('Pure', 'Other')  #20 (line in Coconut source)

    @staticmethod  #29 (line in Coconut source)
    def __pure__(x: T.Any) -> Lift:  #30 (line in Coconut source)
        return Pure(x)  #30 (line in Coconut source)


    if TYPE_CHECKING:  #32 (line in Coconut source)
        def __fmap__(self: Lift, func: _coconut.typing.Callable[[T.Any], T.Any]) -> Lift:  # pyright: ignore[reportGeneralTypeIssues]  #32 (line in Coconut source)

            def _coconut_case_def_exhaustiveness_check_0_0() -> None:  #32 (line in Coconut source)
                if _coconut.isinstance(self, Pure) or _coconut.isinstance(self, Other):  #32 (line in Coconut source)
                    pass  #32 (line in Coconut source)
                else:  #32 (line in Coconut source)
                    _coconut.match_must_be_total(self)  #32 (line in Coconut source)
            if _coconut.isinstance(self, Pure):  #34 (line in Coconut source)
                x = self.x  #34 (line in Coconut source)
                return Pure(func(x))  #34 (line in Coconut source)
            if _coconut.isinstance(self, Other):  #35 (line in Coconut source)
                fx = self.fx  #35 (line in Coconut source)
                return Other(fmap(func, fx))  #35 (line in Coconut source)

            raise _coconut.NotImplementedError  #32 (line in Coconut source)
    else:  #32 (line in Coconut source)
        @_coconut_match_params('1 self, func', {"func": '_coconut.typing.Callable[[T.Any], T.Any]', "return": 'Lift'}, classdict=_coconut.locals())  #32 (line in Coconut source)
        def __fmap__(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #32 (line in Coconut source)

            _coconut_match_check_0 = False  # type: _coconut.bool  #32 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #32 (line in Coconut source)
            if _coconut_match_first_arg is not _coconut_sentinel:  #32 (line in Coconut source)
                _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #32 (line in Coconut source)
            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #32 (line in Coconut source)
            _coconut_match_kwargs_store = _coconut_match_kwargs  #32 (line in Coconut source)
            if not _coconut_match_check_0:  #34 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #34 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("func" in _coconut_match_kwargs)):  #34 (line in Coconut source)
                    _coconut_match_temp_0 = _coconut_match_args[0]  #34 (line in Coconut source)
                    _coconut_match_temp_1 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("func")  #34 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_0, Pure):  #34 (line in Coconut source)
                        _coconut_match_temp_2 = _coconut_match_temp_0 if _coconut_type(_coconut_match_temp_0) is Pure and _coconut.len(_coconut_match_temp_0) == 1 else _coconut_match_data_fields(_coconut_match_temp_0, Pure, 'Pure', 1)  #34 (line in Coconut source)
                        _coconut_match_set_name_func = _coconut_match_temp_1  #34 (line in Coconut source)
                        if _coconut_match_temp_2 is not None:  #34 (line in Coconut source)
                            _coconut_match_set_name_x = _coconut_match_temp_2[0]  #34 (line in Coconut source)
                            if not _coconut_match_kwargs:  #34 (line in Coconut source)
                                _coconut_match_check_0 = True  #34 (line in Coconut source)
                if _coconut_match_check_0:  #34 (line in Coconut source)
                    x = _coconut_match_set_name_x  #34 (line in Coconut source)
                    func = _coconut_match_set_name_func  #34 (line in Coconut source)

                    return Pure(func(x))  #34 (line in Coconut source)

            if not _coconut_match_check_0:  #35 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #35 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("func" in _coconut_match_kwargs)):  #35 (line in Coconut source)
                    _coconut_match_temp_3 = _coconut_match_args[0]  #35 (line in Coconut source)
                    _coconut_match_temp_4 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("func")  #35 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_3, Other):  #35 (line in Coconut source)
                        _coconut_match_temp_5 = _coconut_match_temp_3 if _coconut_type(_coconut_match_temp_3) is Other and _coconut.len(_coconut_match_temp_3) == 1 else _coconut_match_data_fields(_coconut_match_temp_3, Other, 'Other', 1)  #35 (line in Coconut source)
                        _coconut_match_set_name_func = _coconut_match_temp_4  #35 (line in Coconut source)
                        if _coconut_match_temp_5 is not None:  #35 (line in Coconut source)
                            _coconut_match_set_name_fx = _coconut_match_temp_5[0]  #35 (line in Coconut source)
                            if not _coconut_match_kwargs:  #35 (line in Coconut source)
                                _coconut_match_check_0 = True  #35 (line in Coconut source)
                if _coconut_match_check_0:  #35 (line in Coconut source)
                    fx = _coconut_match_set_name_fx  #35 (line in Coconut source)
                    func = _coconut_match_set_name_func  #35 (line in Coconut source)

                    return Other(fmap(func, fx))  #35 (line in Coconut source)


            if _coconut_match_check_0 is False:  #32 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def __fmap__', _coconut_match_args, _coconut_match_kwargs)  #32 (line in Coconut source)




    if TYPE_CHECKING:  #37 (line in Coconut source)
        def __ap__(self: Lift, other: Lift) -> Lift:  # pyright: ignore[reportGeneralTypeIssues]  #37 (line in Coconut source)

            def _coconut_case_def_exhaustiveness_check_0_1() -> None:  #37 (line in Coconut source)
                if _coconut.isinstance(self, Pure):  #37 (line in Coconut source)
                    if _coconut.isinstance(other, Pure) or _coconut.isinstance(other, Other):  #37 (line in Coconut source)
                        pass  #37 (line in Coconut source)
                    else:  #37 (line in Coconut source)
                        _coconut.match_must_be_total(other)  #37 (line in Coconut source)
                elif _coconut.isinstance(self, Other):  #37 (line in Coconut source)
                    _coconut.match_unhandled(self)  #37 (line in Coconut source)
                    if _coconut.isinstance(other, Pure) or _coconut.isinstance(other, Other):  #37 (line in Coconut source)
                        pass  #37 (line in Coconut source)
                    else:  #37 (line in Coconut source)
                        _coconut.match_must_be_total(other)  #37 (line in Coconut source)
                else:  #37 (line in Coconut source)
                    _coconut.match_must_be_total(self)  #37 (line in Coconut source)
            if _coconut.isinstance(self, Pure) and _coconut.isinstance(other, Pure):  #39 (line in Coconut source)
                _coconut_case_f_0 = self.x  #39 (line in Coconut source)
                _coconut_case_x_0 = other.x  #39 (line in Coconut source)
                return Pure(_coconut_case_f_0(_coconut_case_x_0))  #39 (line in Coconut source)
            if _coconut.isinstance(self, Pure) and _coconut.isinstance(other, Other):  #40 (line in Coconut source)
                _coconut_case_f_1 = self.x  #40 (line in Coconut source)
                _coconut_case_fx_0 = other.fx  #40 (line in Coconut source)
                return Other(fmap(_coconut_case_f_1, _coconut_case_fx_0))  #40 (line in Coconut source)
            if _coconut.isinstance(self, Other) and _coconut.isinstance(other, Pure):  #41 (line in Coconut source)
                _coconut_case_ff_0 = self.fx  #41 (line in Coconut source)
                _coconut_case_x_1 = other.x  #41 (line in Coconut source)
                return Other(fmap(lambda f: f(_coconut_case_x_1), _coconut_case_ff_0))  #41 (line in Coconut source)
            if _coconut.isinstance(self, Other) and _coconut.isinstance(other, Other):  #42 (line in Coconut source)
                _coconut_case_ff_1 = self.fx  #42 (line in Coconut source)
                _coconut_case_fx_1 = other.fx  #42 (line in Coconut source)
                return Other(ap(_coconut_case_ff_1, _coconut_case_fx_1))  #42 (line in Coconut source)

            raise _coconut.NotImplementedError  #37 (line in Coconut source)
    else:  #37 (line in Coconut source)
        @_coconut_match_params('2 self, other', {"other": 'Lift', "return": 'Lift'}, classdict=_coconut.locals())  #37 (line in Coconut source)
        def __ap__(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #37 (line in Coconut source)

            _coconut_match_check_1 = False  # type: _coconut.bool  #37 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #37 (line in Coconut source)
            if _coconut_match_first_arg is not _coconut_sentinel:  #37 (line in Coconut source)
                _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #37 (line in Coconut source)
            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #37 (line in Coconut source)
            if not _coconut_match_check_1:  #39 (line in Coconut source)
                if not TYPE_CHECKING:  #39 (line in Coconut source)
                    _coconut_case_fact_0 = (_coconut.isinstance(_coconut_match_args[0], Pure)) if _coconut_match_args_len == 2 else False  #39 (line in Coconut source)
                if TYPE_CHECKING or _coconut_case_fact_0:  #39 (line in Coconut source)
                    if _coconut_match_args_len == 2:  #39 (line in Coconut source)
                        _coconut_match_temp_6 = _coconut_match_args[0]  #39 (line in Coconut source)
                        _coconut_match_temp_7 = _coconut_match_args[1]  #39 (line in Coconut source)
                        if ((not TYPE_CHECKING or _coconut.isinstance(_coconut_match_temp_6, Pure))) and (_coconut.isinstance(_coconut_match_temp_7, Pure)):  #39 (line in Coconut source)
                            _coconut_match_temp_8 = _coconut_match_temp_6 if _coconut_type(_coconut_match_temp_6) is Pure and _coconut.len(_coconut_match_temp_6) == 1 else _coconut_match_data_fields(_coconut_match_temp_6, Pure, 'Pure', 1)  #39 (line in Coconut source)
                            _coconut_match_temp_9 = _coconut_match_temp_7 if _coconut_type(_coconut_match_temp_7) is Pure and _coconut.len(_coconut_match_temp_7) == 1 else _coconut_match_data_fields(_coconut_match_temp_7, Pure, 'Pure', 1)  #39 (line in Coconut source)
                            if (_coconut_match_temp_8 is not None) and (_coconut_match_temp_9 is not None):  #39 (line in Coconut source)
                                _coconut_match_set_name_f = _coconut_match_temp_8[0]  #39 (line in Coconut source)
                                _coconut_match_set_name_x = _coconut_match_temp_9[0]  #39 (line in Coconut source)
                                if not _coconut_match_kwargs:  #39 (line in Coconut source)
                                    _coconut_match_check_1 = True  #39 (line in Coconut source)
                    if _coconut_match_check_1:  #39 (line in Coconut source)
                        f = _coconut_match_set_name_f  #39 (line in Coconut source)
                        x = _coconut_match_set_name_x  #39 (line in Coconut source)

                        return Pure(f(x))  #39 (line in Coconut source)

            if not _coconut_match_check_1:  #40 (line in Coconut source)
                if TYPE_CHECKING or _coconut_case_fact_0:  #40 (line in Coconut source)
                    if _coconut_match_args_len == 2:  #40 (line in Coconut source)
                        _coconut_match_temp_10 = _coconut_match_args[0]  #40 (line in Coconut source)
                        _coconut_match_temp_11 = _coconut_match_args[1]  #40 (line in Coconut source)
                        if ((not TYPE_CHECKING or _coconut.isinstance(_coconut_match_temp_10, Pure))) and (_coconut.isinstance(_coconut_match_temp_11, Other)):  #40 (line in Coconut source)
                            _coconut_match_temp_12 = _coconut_match_temp_10 if _coconut_type(_coconut_match_temp_10) is Pure and _coconut.len(_coconut_match_temp_10) == 1 else _coconut_match_data_fields(_coconut_match_temp_10, Pure, 'Pure', 1)  #40 (line in Coconut source)
                            _coconut_match_temp_13 = _coconut_match_temp_11 if _coconut_type(_coconut_match_temp_11) is Other and _coconut.len(_coconut_match_temp_11) == 1 else _coconut_match_data_fields(_coconut_match_temp_11, Other, 'Other', 1)  #40 (line in Coconut source)
                            if (_coconut_match_temp_12 is not None) and (_coconut_match_temp_13 is not None):  #40 (line in Coconut source)
                                _coconut_match_set_name_f = _coconut_match_temp_12[0]  #40 (line in Coconut source)
                                _coconut_match_set_name_fx = _coconut_match_temp_13[0]  #40 (line in Coconut source)
                                if not _coconut_match_kwargs:  #40 (line in Coconut source)
                                    _coconut_match_check_1 = True  #40 (line in Coconut source)
                    if _coconut_match_check_1:  #40 (line in Coconut source)
                        f = _coconut_match_set_name_f  #40 (line in Coconut source)
                        fx = _coconut_match_set_name_fx  #40 (line in Coconut source)

                        return Other(fmap(f, fx))  #40 (line in Coconut source)

            if not _coconut_match_check_1:  #41 (line in Coconut source)
                if not TYPE_CHECKING:  #41 (line in Coconut source)
                    _coconut_case_fact_1 = (_coconut.isinstance(_coconut_match_args[0], Other)) if _coconut_match_args_len == 2 else False  #41 (line in Coconut source)
                if TYPE_CHECKING or _coconut_case_fact_1:  #41 (line in Coconut source)
                    if _coconut_match_args_len == 2:  #41 (line in Coconut source)
                        _coconut_match_temp_14 = _coconut_match_args[0]  #41 (line in Coconut source)
                        _coconut_match_temp_15 = _coconut_match_args[1]  #41 (line in Coconut source)
                        if ((not TYPE_CHECKING or _coconut.isinstance(_coconut_match_temp_14, Other))) and (_coconut.isinstance(_coconut_match_temp_15, Pure)):  #41 (line in Coconut source)
                            _coconut_match_temp_16 = _coconut_match_temp_14 if _coconut_type(_coconut_match_temp_14) is Other and _coconut.len(_coconut_match_temp_14) == 1 else _coconut_match_data_fields(_coconut_match_temp_14, Other, 'Other', 1)  #41 (line in Coconut source)
                            _coconut_match_temp_17 = _coconut_match_temp_15 if _coconut_type(_coconut_match_temp_15) is Pure and _coconut.len(_coconut_match_temp_15) == 1 else _coconut_match_data_fields(_coconut_match_temp_15, Pure, 'Pure', 1)  #41 (line in Coconut source)
                            if (_coconut_match_temp_16 is not None) and (_coconut_match_temp_17 is not None):  #41 (line in Coconut source)
                                _coconut_match_set_name_ff = _coconut_match_temp_16[0]  #41 (line in Coconut source)
                                _coconut_match_set_name_x = _coconut_match_temp_17[0]  #41 (line in Coconut source)
                                if not _coconut_match_kwargs:  #41 (line in Coconut source)
                                    _coconut_match_check_1 = True  #41 (line in Coconut source)
                    if _coconut_match_check_1:  #41 (line in Coconut source)
                        ff = _coconut_match_set_name_ff  #41 (line in Coconut source)
                        x = _coconut_match_set_name_x  #41 (line in Coconut source)

                        return Other(fmap(lambda f: f(x), ff))  #41 (line in Coconut source)

            if not _coconut_match_check_1:  #42 (line in Coconut source)
                if TYPE_CHECKING or _coconut_case_fact_1:  #42 (line in Coconut source)
                    if _coconut_match_args_len == 2:  #42 (line in Coconut source)
                        _coconut_match_temp_18 = _coconut_match_args[0]  #42 (line in Coconut source)
                        _coconut_match_temp_19 = _coconut_match_args[1]  #42 (line in Coconut source)
                        if ((not TYPE_CHECKING or _coconut.isinstance(_coconut_match_temp_18, Other))) and (_coconut.isinstance(_coconut_match_temp_19, Other)):  #42 (line in Coconut source)
                            _coconut_match_temp_20 = _coconut_match_temp_18 if _coconut_type(_coconut_match_temp_18) is Other and _coconut.len(_coconut_match_temp_18) == 1 else _coconut_match_data_fields(_coconut_match_temp_18, Other, 'Other', 1)  #42 (line in Coconut source)
                            _coconut_match_temp_21 = _coconut_match_temp_19 if _coconut_type(_coconut_match_temp_19) is Other and _coconut.len(_coconut_match_temp_19) == 1 else _coconut_match_data_fields(_coconut_match_temp_19, Other, 'Other', 1)  #42 (line in Coconut source)
                            if (_coconut_match_temp_20 is not None) and (_coconut_match_temp_21 is not None):  #42 (line in Coconut source)
                                _coconut_match_set_name_ff = _coconut_match_temp_20[0]  #42 (line in Coconut source)
                                _coconut_match_set_name_fx = _coconut_match_temp_21[0]  #42 (line in Coconut source)
                                if not _coconut_match_kwargs:  #42 (line in Coconut source)
                                    _coconut_match_check_1 = True  #42 (line in Coconut source)
                    if _coconut_match_check_1:  #42 (line in Coconut source)
                        ff = _coconut_match_set_name_ff  #42 (line in Coconut source)
                        fx = _coconut_match_set_name_fx  #42 (line in Coconut source)

                        return Other(ap(ff, fx))  #42 (line in Coconut source)


            if _coconut_match_check_1 is False:  #37 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def __ap__', _coconut_match_args, _coconut_match_kwargs)  #37 (line in Coconut source)




    if TYPE_CHECKING:  #44 (line in Coconut source)
        @_coconut_tco  #44 (line in Coconut source)
        def __toList__(self: Lift) -> _coconut.typing.Iterable[T.Any]:  # pyright: ignore[reportGeneralTypeIssues]  #44 (line in Coconut source)

            def _coconut_case_def_exhaustiveness_check_0_2() -> None:  #44 (line in Coconut source)
                if _coconut.isinstance(self, Pure) or _coconut.isinstance(self, Other):  #44 (line in Coconut source)
                    pass  #44 (line in Coconut source)
                else:  #44 (line in Coconut source)
                    _coconut.match_must_be_total(self)  #44 (line in Coconut source)
            if _coconut.isinstance(self, Pure):  #46 (line in Coconut source)
                x = self.x  #46 (line in Coconut source)
                return (x,)  #46 (line in Coconut source)
            if _coconut.isinstance(self, Other):  #47 (line in Coconut source)
                fx = self.fx  #47 (line in Coconut source)
                return toList(fx)  #47 (line in Coconut source)

            raise _coconut.NotImplementedError  #44 (line in Coconut source)
    else:  #44 (line in Coconut source)
        @_coconut_tco  #44 (line in Coconut source)
        @_coconut_match_params('1 self', {"return": '_coconut.typing.Iterable[T.Any]'}, classdict=_coconut.locals())  #44 (line in Coconut source)
        def __toList__(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #44 (line in Coconut source)

            _coconut_match_check_2 = False  # type: _coconut.bool  #44 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #44 (line in Coconut source)
            if _coconut_match_first_arg is not _coconut_sentinel:  #44 (line in Coconut source)
                _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #44 (line in Coconut source)
            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #44 (line in Coconut source)
            if not _coconut_match_check_2:  #46 (line in Coconut source)
                if _coconut_match_args_len == 1:  #46 (line in Coconut source)
                    _coconut_match_temp_22 = _coconut_match_args[0]  #46 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_22, Pure):  #46 (line in Coconut source)
                        _coconut_match_temp_23 = _coconut_match_temp_22 if _coconut_type(_coconut_match_temp_22) is Pure and _coconut.len(_coconut_match_temp_22) == 1 else _coconut_match_data_fields(_coconut_match_temp_22, Pure, 'Pure', 1)  #46 (line in Coconut source)
                        if _coconut_match_temp_23 is not None:  #46 (line in Coconut source)
                            _coconut_match_set_name_x = _coconut_match_temp_23[0]  #46 (line in Coconut source)
                            if not _coconut_match_kwargs:  #46 (line in Coconut source)
                                _coconut_match_check_2 = True  #46 (line in Coconut source)
                if _coconut_match_check_2:  #46 (line in Coconut source)
                    x = _coconut_match_set_name_x  #46 (line in Coconut source)

                    return (x,)  #46 (line in Coconut source)

            if not _coconut_match_check_2:  #47 (line in Coconut source)
                if _coconut_match_args_len == 1:  #47 (line in Coconut source)
                    _coconut_match_temp_24 = _coconut_match_args[0]  #47 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_24, Other):  #47 (line in Coconut source)
                        _coconut_match_temp_25 = _coconut_match_temp_24 if _coconut_type(_coconut_match_temp_24) is Other and _coconut.len(_coconut_match_temp_24) == 1 else _coconut_match_data_fields(_coconut_match_temp_24, Other, 'Other', 1)  #47 (line in Coconut source)
                        if _coconut_match_temp_25 is not None:  #47 (line in Coconut source)
                            _coconut_match_set_name_fx = _coconut_match_temp_25[0]  #47 (line in Coconut source)
                            if not _coconut_match_kwargs:  #47 (line in Coconut source)
                                _coconut_match_check_2 = True  #47 (line in Coconut source)
                if _coconut_match_check_2:  #47 (line in Coconut source)
                    fx = _coconut_match_set_name_fx  #47 (line in Coconut source)

                    return _coconut_tail_call_of(toList)(fx)  #47 (line in Coconut source)


            if _coconut_match_check_2 is False:  #44 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def __toList__', _coconut_match_args, _coconut_match_kwargs)  #44 (line in Coconut source)




    if TYPE_CHECKING:  #49 (line in Coconut source)
        @_coconut_tco  #49 (line in Coconut source)
        def __traverse__(self: Lift, func: _coconut.typing.Callable[[T.Any], T.Any]) -> T.Any:  # pyright: ignore[reportGeneralTypeIssues]  #49 (line in Coconut source)

            def _coconut_case_def_exhaustiveness_check_0_3() -> None:  #49 (line in Coconut source)
                if _coconut.isinstance(self, Pure) or _coconut.isinstance(self, Other):  #49 (line in Coconut source)
                    pass  #49 (line in Coconut source)
                else:  #49 (line in Coconut source)
                    _coconut.match_must_be_total(self)  #49 (line in Coconut source)
            if _coconut.isinstance(self, Pure):  #51 (line in Coconut source)
                x = self.x  #51 (line in Coconut source)
                return fmap(Pure, func(x))  #51 (line in Coconut source)
            if _coconut.isinstance(self, Other):  #52 (line in Coconut source)
                fx = self.fx  #52 (line in Coconut source)
                return fmap(Other, traverse(func, fx))  #52 (line in Coconut source)


            raise _coconut.NotImplementedError  #49 (line in Coconut source)
    else:  #49 (line in Coconut source)
        @_coconut_tco  #49 (line in Coconut source)
        @_coconut_match_params('1 self, func', {"func": '_coconut.typing.Callable[[T.Any], T.Any]', "return": 'T.Any'}, classdict=_coconut.locals())  #49 (line in Coconut source)
        def __traverse__(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #49 (line in Coconut source)

            _coconut_match_check_3 = False  # type: _coconut.bool  #49 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #49 (line in Coconut source)
            if _coconut_match_first_arg is not _coconut_sentinel:  #49 (line in Coconut source)
                _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #49 (line in Coconut source)
            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #49 (line in Coconut source)
            _coconut_match_kwargs_store = _coconut_match_kwargs  #49 (line in Coconut source)
            if not _coconut_match_check_3:  #51 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #51 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("func" in _coconut_match_kwargs)):  #51 (line in Coconut source)
                    _coconut_match_temp_26 = _coconut_match_args[0]  #51 (line in Coconut source)
                    _coconut_match_temp_27 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("func")  #51 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_26, Pure):  #51 (line in Coconut source)
                        _coconut_match_temp_28 = _coconut_match_temp_26 if _coconut_type(_coconut_match_temp_26) is Pure and _coconut.len(_coconut_match_temp_26) == 1 else _coconut_match_data_fields(_coconut_match_temp_26, Pure, 'Pure', 1)  #51 (line in Coconut source)
                        _coconut_match_set_name_func = _coconut_match_temp_27  #51 (line in Coconut source)
                        if _coconut_match_temp_28 is not None:  #51 (line in Coconut source)
                            _coconut_match_set_name_x = _coconut_match_temp_28[0]  #51 (line in Coconut source)
                            if not _coconut_match_kwargs:  #51 (line in Coconut source)
                                _coconut_match_check_3 = True  #51 (line in Coconut source)
                if _coconut_match_check_3:  #51 (line in Coconut source)
                    x = _coconut_match_set_name_x  #51 (line in Coconut source)
                    func = _coconut_match_set_name_func  #51 (line in Coconut source)

                    return _coconut_tail_call_of(fmap)(Pure, func(x))  #51 (line in Coconut source)

            if not _coconut_match_check_3:  #52 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #52 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("func" in _coconut_match_kwargs)):  #52 (line in Coconut source)
                    _coconut_match_temp_29 = _coconut_match_args[0]  #52 (line in Coconut source)
                    _coconut_match_temp_30 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("func")  #52 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_29, Other):  #52 (line in Coconut source)
                        _coconut_match_temp_31 = _coconut_match_temp_29 if _coconut_type(_coconut_match_temp_29) is Other and _coconut.len(_coconut_match_temp_29) == 1 else _coconut_match_data_fields(_coconut_match_temp_29, Other, 'Other', 1)  #52 (line in Coconut source)
                        _coconut_match_set_name_func = _coconut_match_temp_30  #52 (line in Coconut source)
                        if _coconut_match_temp_31 is not None:  #52 (line in Coconut source)
                            _coconut_match_set_name_fx = _coconut_match_temp_31[0]  #52 (line in Coconut source)
                            if not _coconut_match_kwargs:  #52 (line in Coconut source)
                                _coconut_match_check_3 = True  #52 (line in Coconut source)
                if _coconut_match_check_3:  #52 (line in Coconut source)
                    fx = _coconut_match_set_name_fx  #52 (line in Coconut source)
                    func = _coconut_match_set_name_func  #52 (line in Coconut source)

                    return _coconut_tail_call_of(fmap)(Other, traverse(func, fx))  #52 (line in Coconut source)



            if _coconut_match_check_3 is False:  #49 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def __traverse__', _coconut_match_args, _coconut_match_kwargs)  #49 (line in Coconut source)




    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #20 (line in Coconut source)
if not TYPE_CHECKING: _coconut_union_Lift = _coconut.class_named(_coconut_py_str('Lift'))(_coconut_union_Lift)  #20 (line in Coconut source)
class Pure(_coconut_union_Lift, _coconut.NamedTuple("Pure", [("x", 'T.Any')]), _coconut.union_variant):  #25 (line in Coconut source)
    __slots__ = ()  #25 (line in Coconut source)
    _coconut_is_data = True  #25 (line in Coconut source)
    __match_args__ = ('x',)  #25 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #25 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #25 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #25 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #25 (line in Coconut source)
    def __eq__(self, other):  #25 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #25 (line in Coconut source)
    def __hash__(self):  #25 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #25 (line in Coconut source)
    if not TYPE_CHECKING:  #25 (line in Coconut source)
        x: T.Any  #25 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #25 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #25 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #25 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #25 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #25 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (x,) = _coconut.data_field_getters(1)  #25 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #25 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('x',))  #25 (line in Coconut source)
class Other(_coconut_union_Lift, _coconut.NamedTuple("Other", [("fx", 'T.Any')]), _coconut.union_variant):  #26 (line in Coconut source)
    __slots__ = ()  #26 (line in Coconut source)
    _coconut_is_data = True  #26 (line in Coconut source)
    __match_args__ = ('fx',)  #26 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #26 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #26 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #26 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #26 (line in Coconut source)
    def __eq__(self, other):  #26 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #26 (line in Coconut source)
    def __hash__(self):  #26 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #26 (line in Coconut source)
    if not TYPE_CHECKING:  #26 (line in Coconut source)
        fx: T.Any  #26 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #26 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #26 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #26 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #26 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #26 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (fx,) = _coconut.data_field_getters(1)  #26 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #26 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('fx',))  #26 (line in Coconut source)

if TYPE_CHECKING:  #20 (line in Coconut source)
    Lift: _coconut.typing.TypeAlias = Pure | Other  #20 (line in Coconut source)
else:  #20 (line in Coconut source)
    _coconut_union_Lift.__union_variants__ = (Pure, Other)  #20 (line in Coconut source)
    _coconut_union_Lift.__union__ = _coconut_union_Lift  #20 (line in Coconut source)
    Lift = _coconut_union_Lift  #20 (line in Coconut source)

if TYPE_CHECKING:  #55 (line in Coconut source)
    @_coconut_tco  #55 (line in Coconut source)
    def unLift(m: Lift) -> T.Any:  #55 (line in Coconut source)
        """
    unLift :: Applicative f => Lift f a -> f a
    -- the value in f (pure(x) for Pure(x))
    """  #55 (line in Coconut source)

        if _coconut.isinstance(m, Pure):  #61 (line in Coconut source)
            x = m.x  #61 (line in Coconut source)
            return pure(x)  #61 (line in Coconut source)
        if _coconut.isinstance(m, Other):  #62 (line in Coconut source)
            fx = m.fx  #62 (line in Coconut source)
            return fx  #62 (line in Coconut source)
        _coconut_case_instance_0 = _coconut.instance_of(Polymorphic, _coconut.typing.cast(Polymorphic, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #63 (line in Coconut source)
        if _coconut.is_instance(m, _coconut_case_instance_0):  #63 (line in Coconut source)
            _coconut_case_m_0 = m  #63 (line in Coconut source)
            return _coconut_case_m_0  #63 (line in Coconut source)


        raise _coconut.NotImplementedError  #55 (line in Coconut source)
else:  #55 (line in Coconut source)
    @_coconut_tco  #55 (line in Coconut source)
    @_coconut_match_params('0 m', {"m": 'Lift', "return": 'T.Any'})  #55 (line in Coconut source)
    def unLift(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #55 (line in Coconut source)
        """
    unLift :: Applicative f => Lift f a -> f a
    -- the value in f (pure(x) for Pure(x))
    """  #55 (line in Coconut source)

        _coconut_match_check_4 = False  # type: _coconut.bool  #55 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #55 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #55 (line in Coconut source)
        if not _coconut_match_check_4:  #61 (line in Coconut source)
            if _coconut_match_args_len == 1:  #61 (line in Coconut source)
                _coconut_match_temp_32 = _coconut_match_args[0]  #61 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_32, Pure):  #61 (line in Coconut source)
                    _coconut_match_temp_33 = _coconut_match_temp_32 if _coconut_type(_coconut_match_temp_32) is Pure and _coconut.len(_coconut_match_temp_32) == 1 else _coconut_match_data_fields(_coconut_match_temp_32, Pure, 'Pure', 1)  #61 (line in Coconut source)
                    if _coconut_match_temp_33 is not None:  #61 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_33[0]  #61 (line in Coconut source)
                        if not _coconut_match_kwargs:  #61 (line in Coconut source)
                            _coconut_match_check_4 = True  #61 (line in Coconut source)
            if _coconut_match_check_4:  #61 (line in Coconut source)
                x = _coconut_match_set_name_x  #61 (line in Coconut source)

                return _coconut_tail_call_of(pure)(x)  #61 (line in Coconut source)

        if not _coconut_match_check_4:  #62 (line in Coconut source)
            if _coconut_match_args_len == 1:  #62 (line in Coconut source)
                _coconut_match_temp_34 = _coconut_match_args[0]  #62 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_34, Other):  #62 (line in Coconut source)
                    _coconut_match_temp_35 = _coconut_match_temp_34 if _coconut_type(_coconut_match_temp_34) is Other and _coconut.len(_coconut_match_temp_34) == 1 else _coconut_match_data_fields(_coconut_match_temp_34, Other, 'Other', 1)  #62 (line in Coconut source)
                    if _coconut_match_temp_35 is not None:  #62 (line in Coconut source)
                        _coconut_match_set_name_fx = _coconut_match_temp_35[0]  #62 (line in Coconut source)
                        if not _coconut_match_kwargs:  #62 (line in Coconut source)
                            _coconut_match_check_4 = True  #62 (line in Coconut source)
            if _coconut_match_check_4:  #62 (line in Coconut source)
                fx = _coconut_match_set_name_fx  #62 (line in Coconut source)

                return fx  #62 (line in Coconut source)

        if not _coconut_match_check_4:  #63 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("m" in _coconut_match_kwargs)):  #63 (line in Coconut source)
                _coconut_match_temp_36 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("m")  #63 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_36, Polymorphic):  #63 (line in Coconut source)
                    _coconut_match_set_name_m = _coconut_match_temp_36  #63 (line in Coconut source)
                    if not _coconut_match_kwargs:  #63 (line in Coconut source)
                        _coconut_match_check_4 = True  #63 (line in Coconut source)
            if _coconut_match_check_4:  #63 (line in Coconut source)
                m = _coconut_match_set_name_m  #63 (line in Coconut source)

                return m  #63 (line in Coconut source)



        if _coconut_match_check_4 is False:  #55 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def unLift', _coconut_match_args, _coconut_match_kwargs)  #55 (line in Coconut source)




if TYPE_CHECKING:  #66 (line in Coconut source)
    def mapLift(func: _coconut.typing.Callable[[T.Any], T.Any], m: Lift) -> Lift:  #66 (line in Coconut source)
        """
    mapLift :: (f a -> g a) -> Lift f a -> Lift g a
    -- applies func to an Other's value
    """  #66 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_4() -> None:  #66 (line in Coconut source)
            if _coconut.isinstance(m, Pure) or _coconut.isinstance(m, Other):  #66 (line in Coconut source)
                pass  #66 (line in Coconut source)
            else:  #66 (line in Coconut source)
                _coconut.match_must_be_total(m)  #66 (line in Coconut source)
        if _coconut.isinstance(m, Pure):  #72 (line in Coconut source)
            x = m.x  #72 (line in Coconut source)
            return Pure(x)  #72 (line in Coconut source)
        if _coconut.isinstance(m, Other):  #73 (line in Coconut source)
            fx = m.fx  #73 (line in Coconut source)
            return Other(func(fx))  #73 (line in Coconut source)


        raise _coconut.NotImplementedError  #66 (line in Coconut source)
else:  #66 (line in Coconut source)
    @_coconut_match_params('2 func, m', {"func": '_coconut.typing.Callable[[T.Any], T.Any]', "m": 'Lift', "return": 'Lift'})  #66 (line in Coconut source)
    def mapLift(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #66 (line in Coconut source)
        """
    mapLift :: (f a -> g a) -> Lift f a -> Lift g a
    -- applies func to an Other's value
    """  #66 (line in Coconut source)

        _coconut_match_check_5 = False  # type: _coconut.bool  #66 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #66 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #66 (line in Coconut source)
        if not _coconut_match_check_5:  #72 (line in Coconut source)
            if _coconut_match_args_len == 2:  #72 (line in Coconut source)
                _coconut_match_temp_37 = _coconut_match_args[1]  #72 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_37, Pure):  #72 (line in Coconut source)
                    _coconut_match_temp_38 = _coconut_match_temp_37 if _coconut_type(_coconut_match_temp_37) is Pure and _coconut.len(_coconut_match_temp_37) == 1 else _coconut_match_data_fields(_coconut_match_temp_37, Pure, 'Pure', 1)  #72 (line in Coconut source)
                    if _coconut_match_temp_38 is not None:  #72 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_38[0]  #72 (line in Coconut source)
                        if not _coconut_match_kwargs:  #72 (line in Coconut source)
                            _coconut_match_check_5 = True  #72 (line in Coconut source)
            if _coconut_match_check_5:  #72 (line in Coconut source)
                x = _coconut_match_set_name_x  #72 (line in Coconut source)

                return Pure(x)  #72 (line in Coconut source)

        if not _coconut_match_check_5:  #73 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("func" not in _coconut_match_kwargs):  #73 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_match_args[0]  #73 (line in Coconut source)
                _coconut_match_temp_39 = _coconut_match_args[1]  #73 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_39, Other):  #73 (line in Coconut source)
                    _coconut_match_temp_40 = _coconut_match_temp_39 if _coconut_type(_coconut_match_temp_39) is Other and _coconut.len(_coconut_match_temp_39) == 1 else _coconut_match_data_fields(_coconut_match_temp_39, Other, 'Other', 1)  #73 (line in Coconut source)
                    if _coconut_match_temp_40 is not None:  #73 (line in Coconut source)
                        _coconut_match_set_name_fx = _coconut_match_temp_40[0]  #73 (line in Coconut source)
                        if not _coconut_match_kwargs:  #73 (line in Coconut source)
                            _coconut_match_check_5 = True  #73 (line in Coconut source)
            if _coconut_match_check_5:  #73 (line in Coconut source)
                func = _coconut_match_set_name_func  #73 (line in Coconut source)
                fx = _coconut_match_set_name_fx  #73 (line in Coconut source)

                return Other(func(fx))  #73 (line in Coconut source)



        if _coconut_match_check_5 is False:  #66 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def mapLift', _coconut_match_args, _coconut_match_kwargs)  #66 (line in Coconut source)




if TYPE_CHECKING:  #76 (line in Coconut source)
    @_coconut_tco  #76 (line in Coconut source)
    def elimLift(on_pure: _coconut.typing.Callable[[T.Any], T.Any], on_other: _coconut.typing.Callable[[T.Any], T.Any], m: Lift) -> T.Any:  #76 (line in Coconut source)
        """
    elimLift :: (a -> r) -> (f a -> r) -> Lift f a -> r
    """  #76 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_5() -> None:  #76 (line in Coconut source)
            if _coconut.isinstance(m, Pure) or _coconut.isinstance(m, Other):  #76 (line in Coconut source)
                pass  #76 (line in Coconut source)
            else:  #76 (line in Coconut source)
                _coconut.match_must_be_total(m)  #76 (line in Coconut source)
        if _coconut.isinstance(m, Pure):  #81 (line in Coconut source)
            x = m.x  #81 (line in Coconut source)
            return on_pure(x)  #81 (line in Coconut source)
        if _coconut.isinstance(m, Other):  #82 (line in Coconut source)
            fx = m.fx  #82 (line in Coconut source)
            return on_other(fx)  #82 (line in Coconut source)


        #: type Errors e = Lift (Constant e): the Applicative that mappends the
        #:  errors of every failure
        raise _coconut.NotImplementedError  #76 (line in Coconut source)
else:  #76 (line in Coconut source)
    @_coconut_tco  #76 (line in Coconut source)
    @_coconut_match_params('3 on_pure, on_other, m', {"on_pure": '_coconut.typing.Callable[[T.Any], T.Any]', "on_other": '_coconut.typing.Callable[[T.Any], T.Any]', "m": 'Lift', "return": 'T.Any'})  #76 (line in Coconut source)
    def elimLift(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #76 (line in Coconut source)
        """
    elimLift :: (a -> r) -> (f a -> r) -> Lift f a -> r
    """  #76 (line in Coconut source)

        _coconut_match_check_6 = False  # type: _coconut.bool  #76 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #76 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #76 (line in Coconut source)
        if not _coconut_match_check_6:  #81 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("on_pure" not in _coconut_match_kwargs):  #81 (line in Coconut source)
                _coconut_match_set_name_on_pure = _coconut_match_args[0]  #81 (line in Coconut source)
                _coconut_match_temp_41 = _coconut_match_args[2]  #81 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_41, Pure):  #81 (line in Coconut source)
                    _coconut_match_temp_42 = _coconut_match_temp_41 if _coconut_type(_coconut_match_temp_41) is Pure and _coconut.len(_coconut_match_temp_41) == 1 else _coconut_match_data_fields(_coconut_match_temp_41, Pure, 'Pure', 1)  #81 (line in Coconut source)
                    if _coconut_match_temp_42 is not None:  #81 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_42[0]  #81 (line in Coconut source)
                        if not _coconut_match_kwargs:  #81 (line in Coconut source)
                            _coconut_match_check_6 = True  #81 (line in Coconut source)
            if _coconut_match_check_6:  #81 (line in Coconut source)
                on_pure = _coconut_match_set_name_on_pure  #81 (line in Coconut source)
                x = _coconut_match_set_name_x  #81 (line in Coconut source)

                return _coconut_tail_call_of(on_pure)(x)  #81 (line in Coconut source)

        if not _coconut_match_check_6:  #82 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("on_other" not in _coconut_match_kwargs):  #82 (line in Coconut source)
                _coconut_match_set_name_on_other = _coconut_match_args[1]  #82 (line in Coconut source)
                _coconut_match_temp_43 = _coconut_match_args[2]  #82 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_43, Other):  #82 (line in Coconut source)
                    _coconut_match_temp_44 = _coconut_match_temp_43 if _coconut_type(_coconut_match_temp_43) is Other and _coconut.len(_coconut_match_temp_43) == 1 else _coconut_match_data_fields(_coconut_match_temp_43, Other, 'Other', 1)  #82 (line in Coconut source)
                    if _coconut_match_temp_44 is not None:  #82 (line in Coconut source)
                        _coconut_match_set_name_fx = _coconut_match_temp_44[0]  #82 (line in Coconut source)
                        if not _coconut_match_kwargs:  #82 (line in Coconut source)
                            _coconut_match_check_6 = True  #82 (line in Coconut source)
            if _coconut_match_check_6:  #82 (line in Coconut source)
                on_other = _coconut_match_set_name_on_other  #82 (line in Coconut source)
                fx = _coconut_match_set_name_fx  #82 (line in Coconut source)

                return _coconut_tail_call_of(on_other)(fx)  #82 (line in Coconut source)





        if _coconut_match_check_6 is False:  #76 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def elimLift', _coconut_match_args, _coconut_match_kwargs)  #76 (line in Coconut source)




if TYPE_CHECKING:  #87 (line in Coconut source)
    Errors = _coconut.TypeAliasType("Errors", 'Lift')  # type: _coconut.typing.TypeAlias  #87 (line in Coconut source)
else:  #87 (line in Coconut source)
    Errors = _coconut_type_alias('Errors', 'Lift', _coconut.globals())  #87 (line in Coconut source)



def failure(e: T.Any) -> Lift:  #90 (line in Coconut source)
    """
    failure :: e -> Errors e a
    -- an error (errors are combined with <>, so e is usually a list)
    """  #94 (line in Coconut source)
    return Other(Const(e))  #95 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(failure)  #90 (line in Coconut source)


if TYPE_CHECKING:  #98 (line in Coconut source)
    @_coconut_tco  #98 (line in Coconut source)
    def runErrors(m: Lift) -> T.Any:  #98 (line in Coconut source)
        """
    runErrors :: Errors e a -> Either e a
    -- Right(value), or Left of all the errors combined
    """  #98 (line in Coconut source)

        _coconut_case_fields_0 = _coconut_match_fields(None, Const, 'Const', 1)  # type: _coconut_matched_fields  #105 (line in Coconut source)
        if _coconut.isinstance(m, Pure):  #104 (line in Coconut source)
            x = m.x  #104 (line in Coconut source)
            return Right(x)  #104 (line in Coconut source)
        if _coconut.isinstance(m, Other) and _coconut.isinstance(m.fx, Const) and _coconut.bool():  #105 (line in Coconut source)
            e = _coconut.data_fields_tuple(_coconut.fields_of(Const)(m.fx))[0]  #105 (line in Coconut source)
            return Left(e)  #105 (line in Coconut source)
        _coconut_case_instance_1 = _coconut.instance_of(Polymorphic, _coconut.typing.cast(Polymorphic, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #106 (line in Coconut source)
        if _coconut.is_instance(m, _coconut_case_instance_1):  #106 (line in Coconut source)
            _coconut_case_m_1 = m  #106 (line in Coconut source)
            return runErrors((asTypeOf)(_coconut_case_m_1, Pure(None)))  #106 (line in Coconut source)


        raise _coconut.NotImplementedError  #98 (line in Coconut source)
else:  #98 (line in Coconut source)
    @_coconut_tco  #98 (line in Coconut source)
    @_coconut_match_params('0 m', {"m": 'Lift', "return": 'T.Any'})  #98 (line in Coconut source)
    def runErrors(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #98 (line in Coconut source)
        """
    runErrors :: Errors e a -> Either e a
    -- Right(value), or Left of all the errors combined
    """  #98 (line in Coconut source)
        while True:  #98 (line in Coconut source)

            _coconut_match_check_7 = False  # type: _coconut.bool  #98 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #98 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #98 (line in Coconut source)
            if not _coconut_match_check_7:  #104 (line in Coconut source)
                if _coconut_match_args_len == 1:  #104 (line in Coconut source)
                    _coconut_match_temp_45 = _coconut_match_args[0]  #104 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_45, Pure):  #104 (line in Coconut source)
                        _coconut_match_temp_46 = _coconut_match_temp_45 if _coconut_type(_coconut_match_temp_45) is Pure and _coconut.len(_coconut_match_temp_45) == 1 else _coconut_match_data_fields(_coconut_match_temp_45, Pure, 'Pure', 1)  #104 (line in Coconut source)
                        if _coconut_match_temp_46 is not None:  #104 (line in Coconut source)
                            _coconut_match_set_name_x = _coconut_match_temp_46[0]  #104 (line in Coconut source)
                            if not _coconut_match_kwargs:  #104 (line in Coconut source)
                                _coconut_match_check_7 = True  #104 (line in Coconut source)
                if _coconut_match_check_7:  #104 (line in Coconut source)
                    x = _coconut_match_set_name_x  #104 (line in Coconut source)

                    return _coconut_tail_call_of(Right)(x)  #104 (line in Coconut source)

            if not _coconut_match_check_7:  #105 (line in Coconut source)
                if _coconut_match_args_len == 1:  #105 (line in Coconut source)
                    _coconut_match_temp_47 = _coconut_match_args[0]  #105 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_47, Other):  #105 (line in Coconut source)
                        _coconut_match_temp_48 = _coconut_match_temp_47 if _coconut_type(_coconut_match_temp_47) is Other and _coconut.len(_coconut_match_temp_47) == 1 else _coconut_match_data_fields(_coconut_match_temp_47, Other, 'Other', 1)  #105 (line in Coconut source)
                        if _coconut_match_temp_48 is not None:  #105 (line in Coconut source)
                            _coconut_match_temp_49 = _coconut_match_temp_48[0]  #105 (line in Coconut source)
                            if _coconut.isinstance(_coconut_match_temp_49, Const if TYPE_CHECKING or _coconut_type(Const) is _coconut_type else _coconut_checkable(Const)):  #105 (line in Coconut source)
                                _coconut_match_temp_50 = _coconut_match_fields(_coconut_match_temp_49, Const, 'Const', 1)  # type: _coconut_matched_fields  #105 (line in Coconut source)
                                if _coconut_match_temp_50 is not None:  #105 (line in Coconut source)
                                    _coconut_match_set_name_e = _coconut_match_temp_50[0]  #105 (line in Coconut source)
                                    if not _coconut_match_kwargs:  #105 (line in Coconut source)
                                        _coconut_match_check_7 = True  #105 (line in Coconut source)
                                elif not TYPE_CHECKING and _coconut_match_temp_50 is None:  #105 (line in Coconut source)
                                    _coconut_match_check_7 = None  #105 (line in Coconut source)
                                    _coconut_match_left_out_0 = (_coconut_match_temp_49, Const, 'Const', 1, ())  #105 (line in Coconut source)
                if _coconut_match_check_7:  #105 (line in Coconut source)
                    e = _coconut_match_set_name_e  #105 (line in Coconut source)

                    return _coconut_tail_call_of(Left)(e)  #105 (line in Coconut source)

            if not _coconut_match_check_7:  #106 (line in Coconut source)
                if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("m" in _coconut_match_kwargs)):  #106 (line in Coconut source)
                    _coconut_match_temp_51 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("m")  #106 (line in Coconut source)
                    if (isinstance)(_coconut_match_temp_51, Polymorphic):  #106 (line in Coconut source)
                        _coconut_match_set_name_m = _coconut_match_temp_51  #106 (line in Coconut source)
                        if not _coconut_match_kwargs:  #106 (line in Coconut source)
                            _coconut_match_check_7 = True  #106 (line in Coconut source)
                if _coconut_match_check_7:  #106 (line in Coconut source)
                    m = _coconut_match_set_name_m  #106 (line in Coconut source)

                    try:  #106 (line in Coconut source)
                        _coconut_tre_check_0 = runErrors is _coconut_recursive_func_0  #106 (line in Coconut source)
                    except _coconut.NameError:  #106 (line in Coconut source)
                        _coconut_tre_check_0 = False  #106 (line in Coconut source)
                    if not TYPE_CHECKING and _coconut_tre_check_0:  #106 (line in Coconut source)
                        (_coconut_match_args, _coconut_match_kwargs,) = ((asTypeOf)(m, Pure(None)),), {}  #106 (line in Coconut source)
                        continue  #106 (line in Coconut source)
                    else:  #106 (line in Coconut source)
                        return _coconut_tail_call_of(runErrors)((asTypeOf)(m, Pure(None)))  #106 (line in Coconut source)




            if not _coconut_match_check_7:  #98 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def runErrors', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_7 is None and _coconut_match_left_out_0)  #98 (line in Coconut source)
            return None  #98 (line in Coconut source)

    _coconut_recursive_func_0 = runErrors  #98 (line in Coconut source)



@_coconut_tco  #109 (line in Coconut source)
def eitherToErrors(e: T.Any) -> Lift:  #109 (line in Coconut source)
    """
    eitherToErrors :: Either e a -> Errors e a
    """  #112 (line in Coconut source)
    return _coconut_tail_call_of(either)(failure, Pure, e)  #113 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(eitherToErrors)  #109 (line in Coconut source)


__all__ = [  #116 (line in Coconut source)
    "Lift",  #117 (line in Coconut source)
    "Pure",  #118 (line in Coconut source)
    "Other",  #119 (line in Coconut source)
    "unLift",  #120 (line in Coconut source)
    "mapLift",  #121 (line in Coconut source)
    "elimLift",  #122 (line in Coconut source)
    "Errors",  #123 (line in Coconut source)
    "failure",  #124 (line in Coconut source)
    "runErrors",  #125 (line in Coconut source)
    "eitherToErrors"]  #126 (line in Coconut source)
