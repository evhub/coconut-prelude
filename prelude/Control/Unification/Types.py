#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x61c7d0e2

# Compiled with Coconut version 3.4.0-post_dev142
# This file was compiled from ../../../prelude-source/Control/Unification/Types.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Control.Unification.Types (the unification-fd package): terms with variables, and the
classes of what's needed to unify them.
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



import collections.abc as _abc  #6 (line in Coconut source)
if TYPE_CHECKING:  #7 (line in Coconut source)
    import typing as T  #7 (line in Coconut source)
else:  #7 (line in Coconut source)
    try:  #7 (line in Coconut source)
        T = _coconut.typing  #7 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #7 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #7 (line in Coconut source)

from prelude.base.classes import asTypeOf  #9 (line in Coconut source)
from prelude.base.classes import ByType  #9 (line in Coconut source)
from prelude.base.classes import fmap  #9 (line in Coconut source)
from prelude.base.classes import Monadic  #9 (line in Coconut source)
from prelude.base.classes import pure  #9 (line in Coconut source)
from prelude.base.do_notation import do  #10 (line in Coconut source)
from prelude.base.foldable import toList  #11 (line in Coconut source)
from prelude.base.foldable import traverse  #11 (line in Coconut source)
from prelude.base.instances import defines  #12 (line in Coconut source)
from prelude.base.instances import method  #12 (line in Coconut source)
from prelude.base.instances import noInstance  #12 (line in Coconut source)
from prelude.base.show import showsPrec  #13 (line in Coconut source)
from prelude.base.types import Just  #14 (line in Coconut source)
from prelude.base.types import Maybe  #14 (line in Coconut source)
from prelude.base.types import nothing  #14 (line in Coconut source)
from prelude.base.types import Right  #14 (line in Coconut source)
from prelude.Data.Fix import Fix  #15 (line in Coconut source)
from prelude.Data.Traversable import mapAccumL  #16 (line in Coconut source)


_coconut_typevar_V_0 = _coconut.typing.TypeVar("_coconut_typevar_V_0", infer_variance=True)  #19 (line in Coconut source)
_coconut_typevar_B_0 = _coconut.typing.TypeVar("_coconut_typevar_B_0", infer_variance=True)  #36 (line in Coconut source)
_coconut_typevar_B_1 = _coconut.typing.TypeVar("_coconut_typevar_B_1", infer_variance=True)  #41 (line in Coconut source)
if TYPE_CHECKING: _coconut_union_type_Term: 'Term[_coconut.typing.Any]'  #19 (line in Coconut source)
class _coconut_union_Term(_coconut.union_base, Monadic[_coconut_typevar_V_0], _coconut.typing.Generic[_coconut_typevar_V_0]):  #19 (line in Coconut source)
    """
    data UTerm t v = UVar v | UTerm (t (UTerm t v))
    -- a variable, or a structure t of terms. (The type is called Term here, since a
    -- constructor can't have its type's name.) It's a monad, whose bind replaces variables
    """  #24 (line in Coconut source)
    __slots__ = ()  #19 (line in Coconut source)
    if TYPE_CHECKING:  #19 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Type[_coconut_union_Term[_coconut.typing.Any]], ...]]'  #19 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_Term[_coconut.typing.Any]]]'  #19 (line in Coconut source)
    else:  #19 (line in Coconut source)
        _coconut_union_variants = ('UVar', 'UTerm')  #19 (line in Coconut source)

    @_coconut_tco  #29 (line in Coconut source)
    def __showsPrec__(self: _coconut.typing.Union[UVar[_coconut_typevar_V_0], UTerm[_coconut_typevar_V_0]], d: int) -> _coconut.typing.Callable[[str], str]:  # pyright: ignore[reportGeneralTypeIssues]  #29 (line in Coconut source)
        return _coconut_tail_call_of(showsPrec)(  #29 (line in Coconut source)
            d, tuple.__getitem__(self, 0))  #30 (line in Coconut source)


    @staticmethod  #33 (line in Coconut source)
    def __pure__(x: T.Any) -> Term[T.Any]:  #34 (line in Coconut source)
        return UVar(x)  #34 (line in Coconut source)


    if TYPE_CHECKING:  #36 (line in Coconut source)
        def __fmap__(self: _coconut.typing.Union[UVar[_coconut_typevar_V_0], UTerm[_coconut_typevar_V_0]], func: _coconut.typing.Callable[[_coconut_typevar_V_0], _coconut_typevar_B_0]) -> Term[_coconut_typevar_B_0]:  # pyright: ignore[reportGeneralTypeIssues]  #36 (line in Coconut source)

            def _coconut_case_def_exhaustiveness_check_0_0() -> None:  #36 (line in Coconut source)
                if _coconut.isinstance(self, UVar) or _coconut.isinstance(self, UTerm):  #36 (line in Coconut source)
                    pass  #36 (line in Coconut source)
                else:  #36 (line in Coconut source)
                    _coconut.match_must_be_total(self)  #36 (line in Coconut source)
            if _coconut.isinstance(self, UVar):  #38 (line in Coconut source)
                v = self.var  #38 (line in Coconut source)
                return UVar(func(v))  #38 (line in Coconut source)
            if _coconut.isinstance(self, UTerm):  #39 (line in Coconut source)
                t = self.term  #39 (line in Coconut source)
                return UTerm(fmap(_coconut.operator.methodcaller("__fmap__", func), t))  #39 (line in Coconut source)

            raise _coconut.NotImplementedError  #36 (line in Coconut source)
    else:  #36 (line in Coconut source)
        @_coconut_match_params('1 self, func')  #36 (line in Coconut source)
        def __fmap__(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #36 (line in Coconut source)

            _coconut_match_check_0 = False  # type: _coconut.bool  #36 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #36 (line in Coconut source)
            if _coconut_match_first_arg is not _coconut_sentinel:  #36 (line in Coconut source)
                _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #36 (line in Coconut source)
            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #36 (line in Coconut source)
            _coconut_match_kwargs_store = _coconut_match_kwargs  #36 (line in Coconut source)
            if not _coconut_match_check_0:  #38 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #38 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("func" in _coconut_match_kwargs)):  #38 (line in Coconut source)
                    _coconut_match_temp_0 = _coconut_match_args[0]  #38 (line in Coconut source)
                    _coconut_match_temp_1 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("func")  #38 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_0, UVar):  #38 (line in Coconut source)
                        _coconut_match_temp_2 = _coconut_match_data_fields(_coconut_match_temp_0, UVar, 'UVar', 1)  #38 (line in Coconut source)
                        _coconut_match_set_name_func = _coconut_match_temp_1  #38 (line in Coconut source)
                        if _coconut_match_temp_2 is not None:  #38 (line in Coconut source)
                            _coconut_match_set_name_v = _coconut_match_temp_2[0]  #38 (line in Coconut source)
                            if not _coconut_match_kwargs:  #38 (line in Coconut source)
                                _coconut_match_check_0 = True  #38 (line in Coconut source)
                if _coconut_match_check_0:  #38 (line in Coconut source)
                    v = _coconut_match_set_name_v  #38 (line in Coconut source)
                    func = _coconut_match_set_name_func  #38 (line in Coconut source)

                    return UVar(func(v))  #38 (line in Coconut source)

            if not _coconut_match_check_0:  #39 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #39 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("func" in _coconut_match_kwargs)):  #39 (line in Coconut source)
                    _coconut_match_temp_3 = _coconut_match_args[0]  #39 (line in Coconut source)
                    _coconut_match_temp_4 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("func")  #39 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_3, UTerm):  #39 (line in Coconut source)
                        _coconut_match_temp_5 = _coconut_match_data_fields(_coconut_match_temp_3, UTerm, 'UTerm', 1)  #39 (line in Coconut source)
                        _coconut_match_set_name_func = _coconut_match_temp_4  #39 (line in Coconut source)
                        if _coconut_match_temp_5 is not None:  #39 (line in Coconut source)
                            _coconut_match_set_name_t = _coconut_match_temp_5[0]  #39 (line in Coconut source)
                            if not _coconut_match_kwargs:  #39 (line in Coconut source)
                                _coconut_match_check_0 = True  #39 (line in Coconut source)
                if _coconut_match_check_0:  #39 (line in Coconut source)
                    t = _coconut_match_set_name_t  #39 (line in Coconut source)
                    func = _coconut_match_set_name_func  #39 (line in Coconut source)

                    return UTerm(fmap(_coconut.operator.methodcaller("__fmap__", func), t))  #39 (line in Coconut source)


            if _coconut_match_check_0 is False:  #36 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def __fmap__[B]', _coconut_match_args, _coconut_match_kwargs)  #36 (line in Coconut source)




    if TYPE_CHECKING:  #41 (line in Coconut source)
        @_coconut_tco  #41 (line in Coconut source)
        def __bind__(self: _coconut.typing.Union[UVar[_coconut_typevar_V_0], UTerm[_coconut_typevar_V_0]], func: _coconut.typing.Callable[[_coconut_typevar_V_0], Term[_coconut_typevar_B_1]]) -> Term[_coconut_typevar_B_1]:  # pyright: ignore[reportGeneralTypeIssues]  #41 (line in Coconut source)

            def _coconut_case_def_exhaustiveness_check_0_1() -> None:  #41 (line in Coconut source)
                if _coconut.isinstance(self, UVar) or _coconut.isinstance(self, UTerm):  #41 (line in Coconut source)
                    pass  #41 (line in Coconut source)
                else:  #41 (line in Coconut source)
                    _coconut.match_must_be_total(self)  #41 (line in Coconut source)
            if _coconut.isinstance(self, UVar):  #43 (line in Coconut source)
                v = self.var  #43 (line in Coconut source)
                return func(v)  #43 (line in Coconut source)
            if _coconut.isinstance(self, UTerm):  #44 (line in Coconut source)
                t = self.term  #44 (line in Coconut source)
                return UTerm(fmap(_coconut.operator.methodcaller("__bind__", func), t))  #44 (line in Coconut source)

            raise _coconut.NotImplementedError  #41 (line in Coconut source)
    else:  #41 (line in Coconut source)
        @_coconut_tco  #41 (line in Coconut source)
        @_coconut_match_params('1 self, func')  #41 (line in Coconut source)
        def __bind__(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #41 (line in Coconut source)

            _coconut_match_check_1 = False  # type: _coconut.bool  #41 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #41 (line in Coconut source)
            if _coconut_match_first_arg is not _coconut_sentinel:  #41 (line in Coconut source)
                _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #41 (line in Coconut source)
            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #41 (line in Coconut source)
            _coconut_match_kwargs_store = _coconut_match_kwargs  #41 (line in Coconut source)
            if not _coconut_match_check_1:  #43 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #43 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("func" in _coconut_match_kwargs)):  #43 (line in Coconut source)
                    _coconut_match_temp_6 = _coconut_match_args[0]  #43 (line in Coconut source)
                    _coconut_match_temp_7 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("func")  #43 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_6, UVar):  #43 (line in Coconut source)
                        _coconut_match_temp_8 = _coconut_match_data_fields(_coconut_match_temp_6, UVar, 'UVar', 1)  #43 (line in Coconut source)
                        _coconut_match_set_name_func = _coconut_match_temp_7  #43 (line in Coconut source)
                        if _coconut_match_temp_8 is not None:  #43 (line in Coconut source)
                            _coconut_match_set_name_v = _coconut_match_temp_8[0]  #43 (line in Coconut source)
                            if not _coconut_match_kwargs:  #43 (line in Coconut source)
                                _coconut_match_check_1 = True  #43 (line in Coconut source)
                if _coconut_match_check_1:  #43 (line in Coconut source)
                    v = _coconut_match_set_name_v  #43 (line in Coconut source)
                    func = _coconut_match_set_name_func  #43 (line in Coconut source)

                    return _coconut_tail_call_of(func)(v)  #43 (line in Coconut source)

            if not _coconut_match_check_1:  #44 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #44 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("func" in _coconut_match_kwargs)):  #44 (line in Coconut source)
                    _coconut_match_temp_9 = _coconut_match_args[0]  #44 (line in Coconut source)
                    _coconut_match_temp_10 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("func")  #44 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_9, UTerm):  #44 (line in Coconut source)
                        _coconut_match_temp_11 = _coconut_match_data_fields(_coconut_match_temp_9, UTerm, 'UTerm', 1)  #44 (line in Coconut source)
                        _coconut_match_set_name_func = _coconut_match_temp_10  #44 (line in Coconut source)
                        if _coconut_match_temp_11 is not None:  #44 (line in Coconut source)
                            _coconut_match_set_name_t = _coconut_match_temp_11[0]  #44 (line in Coconut source)
                            if not _coconut_match_kwargs:  #44 (line in Coconut source)
                                _coconut_match_check_1 = True  #44 (line in Coconut source)
                if _coconut_match_check_1:  #44 (line in Coconut source)
                    t = _coconut_match_set_name_t  #44 (line in Coconut source)
                    func = _coconut_match_set_name_func  #44 (line in Coconut source)

                    return UTerm(fmap(_coconut.operator.methodcaller("__bind__", func), t))  #44 (line in Coconut source)


            if _coconut_match_check_1 is False:  #41 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def __bind__[B]', _coconut_match_args, _coconut_match_kwargs)  #41 (line in Coconut source)




    if TYPE_CHECKING:  #46 (line in Coconut source)
        def __toList__(self: _coconut.typing.Union[UVar[_coconut_typevar_V_0], UTerm[_coconut_typevar_V_0]]) -> _coconut.typing.Sequence[_coconut_typevar_V_0]:  # pyright: ignore[reportGeneralTypeIssues]  #46 (line in Coconut source)

            def _coconut_case_def_exhaustiveness_check_0_2() -> None:  #46 (line in Coconut source)
                if _coconut.isinstance(self, UVar) or _coconut.isinstance(self, UTerm):  #46 (line in Coconut source)
                    pass  #46 (line in Coconut source)
                else:  #46 (line in Coconut source)
                    _coconut.match_must_be_total(self)  #46 (line in Coconut source)
            if _coconut.isinstance(self, UVar):  #48 (line in Coconut source)
                _coconut_case_v_0 = self.var  #48 (line in Coconut source)
                return [_coconut_case_v_0,]  #48 (line in Coconut source)
            if _coconut.isinstance(self, UTerm):  #49 (line in Coconut source)
                t = self.term  #49 (line in Coconut source)
                return [v for x in toList(t) for v in x.__toList__()]  #49 (line in Coconut source)

            raise _coconut.NotImplementedError  #46 (line in Coconut source)
    else:  #46 (line in Coconut source)
        @_coconut_match_params('1 self', {"return": '_coconut.typing.Sequence[_coconut_typevar_V_0]'}, classdict=_coconut.locals())  #46 (line in Coconut source)
        def __toList__(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #46 (line in Coconut source)

            _coconut_match_check_2 = False  # type: _coconut.bool  #46 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #46 (line in Coconut source)
            if _coconut_match_first_arg is not _coconut_sentinel:  #46 (line in Coconut source)
                _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #46 (line in Coconut source)
            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #46 (line in Coconut source)
            if not _coconut_match_check_2:  #48 (line in Coconut source)
                if _coconut_match_args_len == 1:  #48 (line in Coconut source)
                    _coconut_match_temp_12 = _coconut_match_args[0]  #48 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_12, UVar):  #48 (line in Coconut source)
                        _coconut_match_temp_13 = _coconut_match_data_fields(_coconut_match_temp_12, UVar, 'UVar', 1)  #48 (line in Coconut source)
                        if _coconut_match_temp_13 is not None:  #48 (line in Coconut source)
                            _coconut_match_set_name_v = _coconut_match_temp_13[0]  #48 (line in Coconut source)
                            if not _coconut_match_kwargs:  #48 (line in Coconut source)
                                _coconut_match_check_2 = True  #48 (line in Coconut source)
                if _coconut_match_check_2:  #48 (line in Coconut source)
                    v = _coconut_match_set_name_v  #48 (line in Coconut source)

                    return [v,]  #48 (line in Coconut source)

            if not _coconut_match_check_2:  #49 (line in Coconut source)
                if _coconut_match_args_len == 1:  #49 (line in Coconut source)
                    _coconut_match_temp_14 = _coconut_match_args[0]  #49 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_14, UTerm):  #49 (line in Coconut source)
                        _coconut_match_temp_15 = _coconut_match_data_fields(_coconut_match_temp_14, UTerm, 'UTerm', 1)  #49 (line in Coconut source)
                        if _coconut_match_temp_15 is not None:  #49 (line in Coconut source)
                            _coconut_match_set_name_t = _coconut_match_temp_15[0]  #49 (line in Coconut source)
                            if not _coconut_match_kwargs:  #49 (line in Coconut source)
                                _coconut_match_check_2 = True  #49 (line in Coconut source)
                if _coconut_match_check_2:  #49 (line in Coconut source)
                    t = _coconut_match_set_name_t  #49 (line in Coconut source)

                    return [v for x in toList(t) for v in x.__toList__()]  #49 (line in Coconut source)


            if _coconut_match_check_2 is False:  #46 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def __toList__', _coconut_match_args, _coconut_match_kwargs)  #46 (line in Coconut source)




    if TYPE_CHECKING:  #51 (line in Coconut source)
        @_coconut_tco  #51 (line in Coconut source)
        def __traverse__(self: _coconut.typing.Union[UVar[_coconut_typevar_V_0], UTerm[_coconut_typevar_V_0]], func: T.Any) -> T.Any:  # pyright: ignore[reportGeneralTypeIssues]  #51 (line in Coconut source)

            def _coconut_case_def_exhaustiveness_check_0_3() -> None:  #51 (line in Coconut source)
                if _coconut.isinstance(self, UVar) or _coconut.isinstance(self, UTerm):  #51 (line in Coconut source)
                    pass  #51 (line in Coconut source)
                else:  #51 (line in Coconut source)
                    _coconut.match_must_be_total(self)  #51 (line in Coconut source)
            if _coconut.isinstance(self, UVar):  #53 (line in Coconut source)
                v = self.var  #53 (line in Coconut source)
                return fmap(UVar, func(v))  #53 (line in Coconut source)
            if _coconut.isinstance(self, UTerm):  #54 (line in Coconut source)
                t = self.term  #54 (line in Coconut source)
                return fmap(UTerm, traverse(_coconut.operator.methodcaller("__traverse__", func), t))  #54 (line in Coconut source)


            raise _coconut.NotImplementedError  #51 (line in Coconut source)
    else:  #51 (line in Coconut source)
        @_coconut_tco  #51 (line in Coconut source)
        @_coconut_match_params('1 self, func', {"func": 'T.Any', "return": 'T.Any'}, classdict=_coconut.locals())  #51 (line in Coconut source)
        def __traverse__(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #51 (line in Coconut source)

            _coconut_match_check_3 = False  # type: _coconut.bool  #51 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #51 (line in Coconut source)
            if _coconut_match_first_arg is not _coconut_sentinel:  #51 (line in Coconut source)
                _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #51 (line in Coconut source)
            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #51 (line in Coconut source)
            _coconut_match_kwargs_store = _coconut_match_kwargs  #51 (line in Coconut source)
            if not _coconut_match_check_3:  #53 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #53 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("func" in _coconut_match_kwargs)):  #53 (line in Coconut source)
                    _coconut_match_temp_16 = _coconut_match_args[0]  #53 (line in Coconut source)
                    _coconut_match_temp_17 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("func")  #53 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_16, UVar):  #53 (line in Coconut source)
                        _coconut_match_temp_18 = _coconut_match_data_fields(_coconut_match_temp_16, UVar, 'UVar', 1)  #53 (line in Coconut source)
                        _coconut_match_set_name_func = _coconut_match_temp_17  #53 (line in Coconut source)
                        if _coconut_match_temp_18 is not None:  #53 (line in Coconut source)
                            _coconut_match_set_name_v = _coconut_match_temp_18[0]  #53 (line in Coconut source)
                            if not _coconut_match_kwargs:  #53 (line in Coconut source)
                                _coconut_match_check_3 = True  #53 (line in Coconut source)
                if _coconut_match_check_3:  #53 (line in Coconut source)
                    v = _coconut_match_set_name_v  #53 (line in Coconut source)
                    func = _coconut_match_set_name_func  #53 (line in Coconut source)

                    return _coconut_tail_call_of(fmap)(UVar, func(v))  #53 (line in Coconut source)

            if not _coconut_match_check_3:  #54 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #54 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("func" in _coconut_match_kwargs)):  #54 (line in Coconut source)
                    _coconut_match_temp_19 = _coconut_match_args[0]  #54 (line in Coconut source)
                    _coconut_match_temp_20 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("func")  #54 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_19, UTerm):  #54 (line in Coconut source)
                        _coconut_match_temp_21 = _coconut_match_data_fields(_coconut_match_temp_19, UTerm, 'UTerm', 1)  #54 (line in Coconut source)
                        _coconut_match_set_name_func = _coconut_match_temp_20  #54 (line in Coconut source)
                        if _coconut_match_temp_21 is not None:  #54 (line in Coconut source)
                            _coconut_match_set_name_t = _coconut_match_temp_21[0]  #54 (line in Coconut source)
                            if not _coconut_match_kwargs:  #54 (line in Coconut source)
                                _coconut_match_check_3 = True  #54 (line in Coconut source)
                if _coconut_match_check_3:  #54 (line in Coconut source)
                    t = _coconut_match_set_name_t  #54 (line in Coconut source)
                    func = _coconut_match_set_name_func  #54 (line in Coconut source)

                    return _coconut_tail_call_of(fmap)(UTerm, traverse(_coconut.operator.methodcaller("__traverse__", func), t))  #54 (line in Coconut source)



            if _coconut_match_check_3 is False:  #51 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def __traverse__', _coconut_match_args, _coconut_match_kwargs)  #51 (line in Coconut source)




    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #19 (line in Coconut source)
if not TYPE_CHECKING: _coconut_union_Term = _coconut.class_named(_coconut_py_str('Term'))(_coconut_union_Term)  #19 (line in Coconut source)
if TYPE_CHECKING:  #25 (line in Coconut source)
    class _coconut_data_fields_UVar(_coconut.typing.Tuple['_coconut_typevar_V_0'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_V_0]):  #25 (line in Coconut source)
        __match_args__ = ('var',)  #25 (line in Coconut source)
        def __new__(cls, var: '_coconut_typevar_V_0'):  #25 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #25 (line in Coconut source)
        @_coconut.property  #25 (line in Coconut source)
        def var(self) -> '_coconut_typevar_V_0':  #25 (line in Coconut source)
            raise _coconut.NotImplementedError()  #25 (line in Coconut source)
else:  #25 (line in Coconut source)
    class _coconut_data_fields_UVar(_coconut.NamedTuple("UVar", [("var", '_coconut_typevar_V_0')]), _coconut.typing.Generic[_coconut_typevar_V_0]):  #25 (line in Coconut source)
        __slots__ = ()  #25 (line in Coconut source)
class UVar(_coconut_union_Term[_coconut_typevar_V_0], _coconut_data_fields_UVar[_coconut_typevar_V_0], _coconut.union_variant, Monadic[_coconut_typevar_V_0]):  #25 (line in Coconut source)
    __slots__ = ()  #25 (line in Coconut source)
    _coconut_is_data = True  #25 (line in Coconut source)
    __match_args__ = ('var',)  #25 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #25 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #25 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #25 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #25 (line in Coconut source)
    def __eq__(self, other):  #25 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #25 (line in Coconut source)
    def __hash__(self):  #25 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #25 (line in Coconut source)
    if not TYPE_CHECKING:  #25 (line in Coconut source)
        var: _coconut_typevar_V_0  #25 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #25 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #25 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #25 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #25 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #25 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #25 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (var,) = _coconut.data_field_getters(1)  #25 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #25 (line in Coconut source)
        __reduce_ex__ = _coconut.object.__reduce_ex__  #25 (line in Coconut source)
        __reversed__ = _coconut.data_reversed  #25 (line in Coconut source)
        __iter_getitem__ = None  #25 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('var',))  #25 (line in Coconut source)
if TYPE_CHECKING:  #26 (line in Coconut source)
    class _coconut_data_fields_UTerm(_coconut.typing.Tuple['T.Any'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_V_0]):  #26 (line in Coconut source)
        __match_args__ = ('term',)  #26 (line in Coconut source)
        def __new__(cls, term: 'T.Any') -> 'UTerm[_coconut.typing.Any]':  #26 (line in Coconut source)
            raise _coconut.NotImplementedError()  #26 (line in Coconut source)
        @_coconut.property  #26 (line in Coconut source)
        def term(self) -> 'T.Any':  #26 (line in Coconut source)
            raise _coconut.NotImplementedError()  #26 (line in Coconut source)
else:  #26 (line in Coconut source)
    class _coconut_data_fields_UTerm(_coconut.NamedTuple("UTerm", [("term", 'T.Any')]), _coconut.typing.Generic[_coconut_typevar_V_0]):  #26 (line in Coconut source)
        __slots__ = ()  #26 (line in Coconut source)
class UTerm(_coconut_union_Term[_coconut_typevar_V_0], _coconut_data_fields_UTerm[_coconut_typevar_V_0], _coconut.union_variant, Monadic[_coconut_typevar_V_0]):  #26 (line in Coconut source)
    __slots__ = ()  #26 (line in Coconut source)
    _coconut_is_data = True  #26 (line in Coconut source)
    __match_args__ = ('term',)  #26 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #26 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #26 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #26 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #26 (line in Coconut source)
    def __eq__(self, other):  #26 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #26 (line in Coconut source)
    def __hash__(self):  #26 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #26 (line in Coconut source)
    if not TYPE_CHECKING:  #26 (line in Coconut source)
        term: T.Any  #26 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #26 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #26 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #26 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #26 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #26 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #26 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (term,) = _coconut.data_field_getters(1)  #26 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #26 (line in Coconut source)
        __reduce_ex__ = _coconut.object.__reduce_ex__  #26 (line in Coconut source)
        __reversed__ = _coconut.data_reversed  #26 (line in Coconut source)
        __iter_getitem__ = None  #26 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('term',))  #26 (line in Coconut source)

if TYPE_CHECKING:  #19 (line in Coconut source)
    Term: _coconut.typing.TypeAlias = _coconut.typing.Union[UVar[_coconut_typevar_V_0], UTerm[_coconut_typevar_V_0]]  #19 (line in Coconut source)
else:  #19 (line in Coconut source)
    _coconut_union_Term.__union_variants__ = (UVar, UTerm)  #19 (line in Coconut source)
    _coconut_union_Term.__union__ = _coconut_union_Term  #19 (line in Coconut source)
    Term = _coconut_union_Term  #19 (line in Coconut source)

def unfreeze(term: Fix) -> Term[T.Any]:  #57 (line in Coconut source)
    """
    unfreeze :: Functor t => Fix t -> UTerm t v
    -- a term without variables, from one that can't have any
    """  #61 (line in Coconut source)
    return UTerm(fmap(unfreeze, term.unFix))  #62 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(unfreeze)  #57 (line in Coconut source)


if TYPE_CHECKING:  #65 (line in Coconut source)
    def freeze(term: Term[T.Any]) -> Maybe[Fix]:  #65 (line in Coconut source)
        """
    freeze :: Traversable t => UTerm t v -> Maybe (Fix t)
    -- Nothing if there are variables in it
    """  #65 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_4() -> None:  #65 (line in Coconut source)
            if _coconut.isinstance(term, UVar) or _coconut.isinstance(term, UTerm):  #65 (line in Coconut source)
                pass  #65 (line in Coconut source)
            else:  #65 (line in Coconut source)
                _coconut.match_must_be_total(term)  #65 (line in Coconut source)
        if _coconut.isinstance(term, UVar):  #71 (line in Coconut source)
            return nothing  #71 (line in Coconut source)
        if _coconut.isinstance(term, UTerm):  #72 (line in Coconut source)
            t = term.term  #72 (line in Coconut source)
            return T.cast(Maybe[T.Any], (asTypeOf)(traverse(freeze, t), nothing)).__fmap__(Fix)  #73 (line in Coconut source)


        raise _coconut.NotImplementedError  #65 (line in Coconut source)
else:  #65 (line in Coconut source)
    @_coconut_match_params('1 term', {"term": 'Term[T.Any]', "return": 'Maybe[Fix]'})  #65 (line in Coconut source)
    def freeze(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #65 (line in Coconut source)
        """
    freeze :: Traversable t => UTerm t v -> Maybe (Fix t)
    -- Nothing if there are variables in it
    """  #65 (line in Coconut source)

        _coconut_match_check_4 = False  # type: _coconut.bool  #65 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #65 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #65 (line in Coconut source)
        if not _coconut_match_check_4:  #71 (line in Coconut source)
            if _coconut_match_args_len == 1:  #71 (line in Coconut source)
                _coconut_match_temp_22 = _coconut_match_args[0]  #71 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_22, UVar):  #71 (line in Coconut source)
                    _coconut_match_temp_23 = _coconut_match_data_fields(_coconut_match_temp_22, UVar, 'UVar', 1)  #71 (line in Coconut source)
                    if _coconut_match_temp_23 is not None:  #71 (line in Coconut source)
                        if not _coconut_match_kwargs:  #71 (line in Coconut source)
                            _coconut_match_check_4 = True  #71 (line in Coconut source)
            if _coconut_match_check_4:  #71 (line in Coconut source)

                return nothing  #71 (line in Coconut source)

        if not _coconut_match_check_4:  #72 (line in Coconut source)
            if _coconut_match_args_len == 1:  #72 (line in Coconut source)
                _coconut_match_temp_24 = _coconut_match_args[0]  #72 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_24, UTerm):  #72 (line in Coconut source)
                    _coconut_match_temp_25 = _coconut_match_data_fields(_coconut_match_temp_24, UTerm, 'UTerm', 1)  #72 (line in Coconut source)
                    if _coconut_match_temp_25 is not None:  #72 (line in Coconut source)
                        _coconut_match_set_name_t = _coconut_match_temp_25[0]  #72 (line in Coconut source)
                        if not _coconut_match_kwargs:  #72 (line in Coconut source)
                            _coconut_match_check_4 = True  #72 (line in Coconut source)
            if _coconut_match_check_4:  #72 (line in Coconut source)
                t = _coconut_match_set_name_t  #72 (line in Coconut source)

                return T.cast(Maybe[T.Any], (asTypeOf)(traverse(freeze, t), nothing)).__fmap__(Fix)  #73 (line in Coconut source)



        if _coconut_match_check_4 is False:  #65 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def freeze', _coconut_match_args, _coconut_match_kwargs)  #65 (line in Coconut source)




_coconut_typevar_V_1 = _coconut.typing.TypeVar("_coconut_typevar_V_1", infer_variance=True)  #76 (line in Coconut source)
if TYPE_CHECKING:  #76 (line in Coconut source)
    class _coconut_type_first_UFailure(_coconut.type_first['UFailure']): pass  # pyright: ignore[reportMissingTypeArgument]  #76 (line in Coconut source)
class _coconut_union_UFailure(_coconut.union_base, _coconut.typing.Generic[_coconut_typevar_V_1]):  #76 (line in Coconut source)
    """
    data UFailure t v = OccursFailure v (UTerm t v) | MismatchFailure (t (UTerm t v)) (t (UTerm t v))
    -- why terms can't be unified: a variable would have to be inside of itself, or two
    -- structures are different. (For Haskell's class Fallible, whose errors are of any type,
    -- change these with withExceptT)
    """  #82 (line in Coconut source)
    __slots__ = ()  #76 (line in Coconut source)
    if TYPE_CHECKING:  #76 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Type[_coconut_union_UFailure[_coconut.typing.Any]], ...]]'  #76 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_UFailure[_coconut.typing.Any]]]'  #76 (line in Coconut source)
    else:  #76 (line in Coconut source)
        _coconut_union_variants = ('OccursFailure', 'MismatchFailure')  #76 (line in Coconut source)
if not TYPE_CHECKING: _coconut_union_UFailure = _coconut.class_named(_coconut_py_str('UFailure'))(_coconut_union_UFailure)  #76 (line in Coconut source)
if TYPE_CHECKING:  #83 (line in Coconut source)
    class _coconut_data_tuple_OccursFailure(_coconut.typing.Tuple['_coconut_typevar_V_1', 'Term[_coconut_typevar_V_1]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_V_1]):  #83 (line in Coconut source)
        pass  #83 (line in Coconut source)
    class _coconut_data_fields_OccursFailure(_coconut_type_first_UFailure, _coconut_data_tuple_OccursFailure[_coconut_typevar_V_1], _coconut.typing.Generic[_coconut_typevar_V_1]):  #83 (line in Coconut source)
        __match_args__ = ('var', 'term')  #83 (line in Coconut source)
        def __new__(cls, var: '_coconut_typevar_V_1', term: 'Term[_coconut_typevar_V_1]'):  #83 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #83 (line in Coconut source)
        @_coconut.property  #83 (line in Coconut source)
        def var(self) -> '_coconut_typevar_V_1':  #83 (line in Coconut source)
            raise _coconut.NotImplementedError()  #83 (line in Coconut source)
        @_coconut.property  #83 (line in Coconut source)
        def term(self) -> 'Term[_coconut_typevar_V_1]':  #83 (line in Coconut source)
            raise _coconut.NotImplementedError()  #83 (line in Coconut source)
else:  #83 (line in Coconut source)
    class _coconut_data_fields_OccursFailure(_coconut.NamedTuple("OccursFailure", [("var", '_coconut_typevar_V_1'), ("term", 'Term[_coconut_typevar_V_1]')]), _coconut.typing.Generic[_coconut_typevar_V_1]):  #83 (line in Coconut source)
        __slots__ = ()  #83 (line in Coconut source)
class OccursFailure(_coconut_union_UFailure[_coconut_typevar_V_1], _coconut_data_fields_OccursFailure[_coconut_typevar_V_1], _coconut.union_variant):  #83 (line in Coconut source)
    __slots__ = ()  #83 (line in Coconut source)
    _coconut_is_data = True  #83 (line in Coconut source)
    __match_args__ = ('var', 'term')  #83 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #83 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #83 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #83 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #83 (line in Coconut source)
    def __eq__(self, other):  #83 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #83 (line in Coconut source)
    def __hash__(self):  #83 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #83 (line in Coconut source)
    if not TYPE_CHECKING:  #83 (line in Coconut source)
        var: _coconut_typevar_V_1  #83 (line in Coconut source)
        term: Term[_coconut_typevar_V_1]  #83 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #83 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #83 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #83 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #83 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #83 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #83 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (var, term,) = _coconut.data_field_getters(2)  #83 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #83 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('var', 'term'))  #83 (line in Coconut source)
if TYPE_CHECKING:  #84 (line in Coconut source)
    class _coconut_data_tuple_MismatchFailure(_coconut.typing.Tuple['T.Any', 'T.Any'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_V_1]):  #84 (line in Coconut source)
        pass  #84 (line in Coconut source)
    class _coconut_data_fields_MismatchFailure(_coconut_type_first_UFailure, _coconut_data_tuple_MismatchFailure[_coconut_typevar_V_1], _coconut.typing.Generic[_coconut_typevar_V_1]):  #84 (line in Coconut source)
        __match_args__ = ('left', 'right')  #84 (line in Coconut source)
        def __new__(cls, left: 'T.Any', right: 'T.Any') -> 'MismatchFailure[_coconut.typing.Any]':  #84 (line in Coconut source)
            raise _coconut.NotImplementedError()  #84 (line in Coconut source)
        @_coconut.property  #84 (line in Coconut source)
        def left(self) -> 'T.Any':  #84 (line in Coconut source)
            raise _coconut.NotImplementedError()  #84 (line in Coconut source)
        @_coconut.property  #84 (line in Coconut source)
        def right(self) -> 'T.Any':  #84 (line in Coconut source)
            raise _coconut.NotImplementedError()  #84 (line in Coconut source)
else:  #84 (line in Coconut source)
    class _coconut_data_fields_MismatchFailure(_coconut.NamedTuple("MismatchFailure", [("left", 'T.Any'), ("right", 'T.Any')]), _coconut.typing.Generic[_coconut_typevar_V_1]):  #84 (line in Coconut source)
        __slots__ = ()  #84 (line in Coconut source)
class MismatchFailure(_coconut_union_UFailure[_coconut_typevar_V_1], _coconut_data_fields_MismatchFailure[_coconut_typevar_V_1], _coconut.union_variant):  #84 (line in Coconut source)
    __slots__ = ()  #84 (line in Coconut source)
    _coconut_is_data = True  #84 (line in Coconut source)
    __match_args__ = ('left', 'right')  #84 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #84 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #84 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #84 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #84 (line in Coconut source)
    def __eq__(self, other):  #84 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #84 (line in Coconut source)
    def __hash__(self):  #84 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #84 (line in Coconut source)
    if not TYPE_CHECKING:  #84 (line in Coconut source)
        left: T.Any  #84 (line in Coconut source)
        right: T.Any  #84 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #84 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #84 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #84 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #84 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #84 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #84 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (left, right,) = _coconut.data_field_getters(2)  #84 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #84 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('left', 'right'))  #84 (line in Coconut source)


if TYPE_CHECKING:  #76 (line in Coconut source)
    _coconut_never_type_UFailure: _coconut.typing.TypeAlias = _coconut.Annotated[_coconut.typing.NoReturn, _coconut.type_first['_coconut.typing.Tuple[_coconut_data_tuple_OccursFailure[_coconut.typing.Any], _coconut_data_tuple_MismatchFailure[_coconut.typing.Any]]']]  # pyright: ignore[reportMissingTypeArgument]  #76 (line in Coconut source)
    UFailure: _coconut.typing.TypeAlias = _coconut.typing.Union[_coconut_never_type_UFailure, OccursFailure[_coconut_typevar_V_1], MismatchFailure[_coconut_typevar_V_1]]  #76 (line in Coconut source)
else:  #76 (line in Coconut source)
    _coconut_union_UFailure.__union_variants__ = (OccursFailure, MismatchFailure)  #76 (line in Coconut source)
    _coconut_union_UFailure.__union__ = _coconut_union_UFailure  #76 (line in Coconut source)
    UFailure = _coconut_union_UFailure  #76 (line in Coconut source)

class Unifiable(T.Protocol):  #87 (line in Coconut source)
    """
    class Traversable t => Unifiable t where
      zipMatch :: t a -> t a -> Maybe (t (Either a (a, a)))
    -- for a type to match in its own way (all Traversable types have one anyway)
    """  #92 (line in Coconut source)
    def __zipMatch__(self, other: T.Any, /) -> Maybe[T.Any]:  #93 (line in Coconut source)
        ...  #93 (line in Coconut source)



    if not TYPE_CHECKING:  # type: ignore[misc, unused-ignore]  #93 (line in Coconut source)
        _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #93 (line in Coconut source)

if TYPE_CHECKING:  #96 (line in Coconut source)
    @_coconut_tco  #96 (line in Coconut source)
    def zipMatch(x: T.Any, y: T.Any) -> Maybe[T.Any]:  #96 (line in Coconut source)
        """
    zipMatch :: Unifiable t => t a -> t a -> Maybe (t (Either a (a, a)))
    -- one layer of a structure from two, if they're the same except for their elements. Each
    -- element is Right of two to unify, or Left of one that needs nothing more
    """  #96 (line in Coconut source)

        _coconut_case_x_0 = x  #103 (line in Coconut source)
        _coconut_case_y_0 = y  #103 (line in Coconut source)
        if (defines)(_coconut_case_x_0, "__zipMatch__"):  #103 (line in Coconut source)
            return method(_coconut_case_x_0, "__zipMatch__")(_coconut_case_y_0)  #103 (line in Coconut source)
        _coconut_case_instance_0 = _coconut.instance_of(_abc.Mapping, _coconut.typing.cast(_abc.Mapping, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #104 (line in Coconut source)
        if _coconut.is_instance(x, _coconut_case_instance_0):  #104 (line in Coconut source)
            _coconut_case_x_1 = _coconut_sentinel  #104 (line in Coconut source)
            return Just({k: Right((v, y[k])) for k, v in _coconut_case_x_1.items()}) if (  #105 (line in Coconut source)
                (isinstance)(y, _abc.Mapping) and _coconut_case_x_1.keys() == y.keys()  #106 (line in Coconut source)
                ) else nothing  #107 (line in Coconut source)
        _coconut_case_x_2 = _coconut_sentinel  #108 (line in Coconut source)
        _coconut_where_ys_0 = list(toList(y)) if type(_coconut_case_x_2) is type(y) else []  #114 (line in Coconut source)


        return Just(mapAccumL(lambda i, a: (i + 1, Right((a, _coconut_where_ys_0[i]))), 0, _coconut_case_x_2)[1]) if (  #109 (line in Coconut source)
            type(_coconut_case_x_2) is type(y)  #110 (line in Coconut source)
            and len(list(toList(_coconut_case_x_2))) == len(_coconut_where_ys_0) and  #111 (line in Coconut source)
            _shape(_coconut_case_x_2) == _shape(y)  #112 (line in Coconut source)
            ) else nothing  #113 (line in Coconut source)

else:  #96 (line in Coconut source)
    @_coconut_tco  #96 (line in Coconut source)
    @_coconut_match_params('0 x, y', {"x": 'T.Any', "y": 'T.Any', "return": 'Maybe[T.Any]'})  #96 (line in Coconut source)
    def zipMatch(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #96 (line in Coconut source)
        """
    zipMatch :: Unifiable t => t a -> t a -> Maybe (t (Either a (a, a)))
    -- one layer of a structure from two, if they're the same except for their elements. Each
    -- element is Right of two to unify, or Left of one that needs nothing more
    """  #96 (line in Coconut source)

        _coconut_match_check_5 = False  # type: _coconut.bool  #96 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #96 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #96 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #96 (line in Coconut source)
        if not _coconut_match_check_5:  #103 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #103 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("y" in _coconut_match_kwargs)):  #103 (line in Coconut source)
                _coconut_match_temp_26 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #103 (line in Coconut source)
                _coconut_match_temp_27 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("y")  #103 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_26  #103 (line in Coconut source)
                _coconut_match_set_name_y = _coconut_match_temp_27  #103 (line in Coconut source)
                if not _coconut_match_kwargs:  #103 (line in Coconut source)
                    _coconut_match_check_5 = True  #103 (line in Coconut source)
            if _coconut_match_check_5:  #103 (line in Coconut source)
                x = _coconut_match_set_name_x  #103 (line in Coconut source)
                y = _coconut_match_set_name_y  #103 (line in Coconut source)
                if (defines)(x, "__zipMatch__"):  #103 (line in Coconut source)

                    return _coconut_tail_call_of(method(x, "__zipMatch__"))(y)  #103 (line in Coconut source)
                else:  #103 (line in Coconut source)
                    _coconut_match_check_5 = False  #103 (line in Coconut source)

        if not _coconut_match_check_5:  #104 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #104 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("y" in _coconut_match_kwargs)):  #104 (line in Coconut source)
                _coconut_match_temp_28 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #104 (line in Coconut source)
                _coconut_match_temp_29 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("y")  #104 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_28, _abc.Mapping):  #104 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_28  #104 (line in Coconut source)
                    _coconut_match_set_name_y = _coconut_match_temp_29  #104 (line in Coconut source)
                    if not _coconut_match_kwargs:  #104 (line in Coconut source)
                        _coconut_match_check_5 = True  #104 (line in Coconut source)
            if _coconut_match_check_5:  #104 (line in Coconut source)
                x = _coconut_match_set_name_x  #104 (line in Coconut source)
                y = _coconut_match_set_name_y  #104 (line in Coconut source)

                if ((isinstance)(y, _abc.Mapping) and x.keys() == y.keys()):  #106 (line in Coconut source)
                    return _coconut_tail_call_of(Just)({k: Right((v, y[k])) for k, v in x.items()})  #105 (line in Coconut source)
                return nothing  #107 (line in Coconut source)

        if not _coconut_match_check_5:  #108 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #108 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("y" in _coconut_match_kwargs)):  #108 (line in Coconut source)
                _coconut_match_temp_30 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #108 (line in Coconut source)
                _coconut_match_temp_31 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("y")  #108 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_30  #108 (line in Coconut source)
                _coconut_match_set_name_y = _coconut_match_temp_31  #108 (line in Coconut source)
                if not _coconut_match_kwargs:  #108 (line in Coconut source)
                    _coconut_match_check_5 = True  #108 (line in Coconut source)
            if _coconut_match_check_5:  #108 (line in Coconut source)
                x = _coconut_match_set_name_x  #108 (line in Coconut source)
                y = _coconut_match_set_name_y  #108 (line in Coconut source)

                _coconut_where_ys_0 = list(toList(y)) if type(x) is type(y) else []  #114 (line in Coconut source)


                if (type(x) is type(y)  #110 (line in Coconut source)
                    and len(list(toList(x))) == len(_coconut_where_ys_0)  #111 (line in Coconut source)
                    and _shape(x) == _shape(y)):  #112 (line in Coconut source)
                    return _coconut_tail_call_of(Just)(mapAccumL(lambda i, a: (i + 1, Right((a, _coconut_where_ys_0[i]))), 0, x)[1])  #109 (line in Coconut source)
                return nothing  #113 (line in Coconut source)


        if _coconut_match_check_5 is False:  #96 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def zipMatch', _coconut_match_args, _coconut_match_kwargs)  #96 (line in Coconut source)




@_coconut_tco  #117 (line in Coconut source)
def _shape(x: T.Any) -> T.Any:  #117 (line in Coconut source)
    return _coconut_tail_call_of(fmap)(const(()), x)  #117 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_shape)  #117 (line in Coconut source)


class Variable(T.Protocol):  #120 (line in Coconut source)
    """
    class Eq v => Variable v where getVarID :: v -> Int
    -- a different number for each variable
    """  #124 (line in Coconut source)
    def __getVarID__(self) -> int:  #125 (line in Coconut source)
        ...  #125 (line in Coconut source)



    if not TYPE_CHECKING:  # type: ignore[misc, unused-ignore]  #125 (line in Coconut source)
        _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #125 (line in Coconut source)

@_coconut_tco  #128 (line in Coconut source)
def getVarID(var: Variable) -> int:  #128 (line in Coconut source)
    """
    getVarID :: Variable v => v -> Int
    """  #131 (line in Coconut source)
    return _coconut_tail_call_of(method(var, "__getVarID__"))()  #132 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(getVarID)  #128 (line in Coconut source)


class BindingMonad(T.Protocol):  #135 (line in Coconut source)
    """
    class (Unifiable t, Variable v, Monad m) => BindingMonad t v m where
      lookupVar :: v -> m (Maybe (UTerm t v))
      freeVar :: m v
      newVar :: UTerm t v -> m v
      bindVar :: v -> UTerm t v -> m ()
    -- a monad that knows what variables stand for. Transformers over one are too
    """  #143 (line in Coconut source)
    @staticmethod  #144 (line in Coconut source)
    def __lookupVar__(var: T.Any, /) -> T.Any:  #145 (line in Coconut source)
        ...  #145 (line in Coconut source)

    @staticmethod  #146 (line in Coconut source)
    def __freeVar__() -> T.Any:  #147 (line in Coconut source)
        ...  #147 (line in Coconut source)

    @staticmethod  #148 (line in Coconut source)
    def __bindVar__(var: T.Any, term: T.Any, /) -> T.Any:  #149 (line in Coconut source)
        ...  #149 (line in Coconut source)



    if not TYPE_CHECKING:  # type: ignore[misc, unused-ignore]  #149 (line in Coconut source)
        _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #149 (line in Coconut source)

if TYPE_CHECKING:  #152 (line in Coconut source)
    @_coconut_tco  #152 (line in Coconut source)
    def _binding_at(name: str, args: _coconut.typing.Sequence[T.Any], example: T.Any) -> T.Any:  #152 (line in Coconut source)

        _coconut_case_example_0 = example  #154 (line in Coconut source)
        if (defines)(_coconut_case_example_0, name):  #154 (line in Coconut source)
            return method(_coconut_case_example_0, name)(*args)  #154 (line in Coconut source)
        _coconut_case_example_1 = example  #155 (line in Coconut source)
        if (defines)(_coconut_case_example_1, "__lift__"):  #155 (line in Coconut source)
            return method(_coconut_case_example_1, "__lift__")(_binding(name, *args))  #156 (line in Coconut source)
        _coconut_case_example_2 = _coconut_sentinel  #157 (line in Coconut source)
        return noInstance("BindingMonad", _coconut_case_example_2)  #157 (line in Coconut source)


else:  #152 (line in Coconut source)
    @_coconut_tco  #152 (line in Coconut source)
    @_coconut_match_params('0 name, args, example', {"name": 'str', "args": '_coconut.typing.Sequence[T.Any]', "example": 'T.Any', "return": 'T.Any'})  #152 (line in Coconut source)
    def _binding_at(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #152 (line in Coconut source)

        _coconut_match_check_6 = False  # type: _coconut.bool  #152 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #152 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #152 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #152 (line in Coconut source)
        if not _coconut_match_check_6:  #154 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #154 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("name" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("args" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("example" in _coconut_match_kwargs)):  #154 (line in Coconut source)
                _coconut_match_temp_32 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("name")  #154 (line in Coconut source)
                _coconut_match_temp_33 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("args")  #154 (line in Coconut source)
                _coconut_match_temp_34 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("example")  #154 (line in Coconut source)
                _coconut_match_set_name_name = _coconut_match_temp_32  #154 (line in Coconut source)
                _coconut_match_set_name_args = _coconut_match_temp_33  #154 (line in Coconut source)
                _coconut_match_set_name_example = _coconut_match_temp_34  #154 (line in Coconut source)
                if not _coconut_match_kwargs:  #154 (line in Coconut source)
                    _coconut_match_check_6 = True  #154 (line in Coconut source)
            if _coconut_match_check_6:  #154 (line in Coconut source)
                name = _coconut_match_set_name_name  #154 (line in Coconut source)
                args = _coconut_match_set_name_args  #154 (line in Coconut source)
                example = _coconut_match_set_name_example  #154 (line in Coconut source)
                if (defines)(example, name):  #154 (line in Coconut source)

                    return _coconut_tail_call_of(method(example, name))(*args)  #154 (line in Coconut source)
                else:  #154 (line in Coconut source)
                    _coconut_match_check_6 = False  #154 (line in Coconut source)

        if not _coconut_match_check_6:  #155 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #155 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("name" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("args" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("example" in _coconut_match_kwargs)):  #155 (line in Coconut source)
                _coconut_match_temp_35 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("name")  #155 (line in Coconut source)
                _coconut_match_temp_36 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("args")  #155 (line in Coconut source)
                _coconut_match_temp_37 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("example")  #155 (line in Coconut source)
                _coconut_match_set_name_name = _coconut_match_temp_35  #155 (line in Coconut source)
                _coconut_match_set_name_args = _coconut_match_temp_36  #155 (line in Coconut source)
                _coconut_match_set_name_example = _coconut_match_temp_37  #155 (line in Coconut source)
                if not _coconut_match_kwargs:  #155 (line in Coconut source)
                    _coconut_match_check_6 = True  #155 (line in Coconut source)
            if _coconut_match_check_6:  #155 (line in Coconut source)
                name = _coconut_match_set_name_name  #155 (line in Coconut source)
                args = _coconut_match_set_name_args  #155 (line in Coconut source)
                example = _coconut_match_set_name_example  #155 (line in Coconut source)
                if (defines)(example, "__lift__"):  #155 (line in Coconut source)

                    return _coconut_tail_call_of(method(example, "__lift__"))(_binding(name, *args))  #156 (line in Coconut source)
                else:  #155 (line in Coconut source)
                    _coconut_match_check_6 = False  #155 (line in Coconut source)

        if not _coconut_match_check_6:  #157 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #157 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 2) != ("example" in _coconut_match_kwargs)):  #157 (line in Coconut source)
                _coconut_match_temp_38 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("example")  #157 (line in Coconut source)
                _coconut_match_set_name_example = _coconut_match_temp_38  #157 (line in Coconut source)
                if not _coconut_match_kwargs:  #157 (line in Coconut source)
                    _coconut_match_check_6 = True  #157 (line in Coconut source)
            if _coconut_match_check_6:  #157 (line in Coconut source)
                example = _coconut_match_set_name_example  #157 (line in Coconut source)

                return _coconut_tail_call_of(noInstance)("BindingMonad", example)  #157 (line in Coconut source)



        if _coconut_match_check_6 is False:  #152 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _binding_at', _coconut_match_args, _coconut_match_kwargs)  #152 (line in Coconut source)




@_coconut_tco  #160 (line in Coconut source)
def _binding(name: str, *args: T.Any) -> T.Any:  #160 (line in Coconut source)
    return _coconut_tail_call_of(ByType)(name, _coconut_partial(_binding_at, name, args))  #160 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_binding)  #160 (line in Coconut source)


@_coconut_tco  #163 (line in Coconut source)
def lookupVar(var: T.Any) -> T.Any:  #163 (line in Coconut source)
    """
    lookupVar :: BindingMonad t v m => v -> m (Maybe (UTerm t v))
    -- what a variable stands for, or Nothing if it's free
    """  #167 (line in Coconut source)
    return _coconut_tail_call_of(_binding)("__lookupVar__", var)  #168 (line in Coconut source)


#: freeVar :: BindingMonad t v m => m v -- a new variable
if not TYPE_CHECKING: _coconut_lazy_annotate_def(lookupVar)  #163 (line in Coconut source)


freeVar: T.Any = _binding("__freeVar__")  #172 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #172 (line in Coconut source)


@do  #175 (line in Coconut source)
@_coconut_lazy_annotated  #176 (line in Coconut source)
async def newVar(term: Term[T.Any]) -> T.Any:  #176 (line in Coconut source)
    """
    newVar :: BindingMonad t v m => UTerm t v -> m v
    -- a new variable that stands for a term
    """  #180 (line in Coconut source)
    var = await freeVar  #181 (line in Coconut source)
    await bindVar(var, term)  #182 (line in Coconut source)
    return pure(var)  #183 (line in Coconut source)



@_coconut_tco  #186 (line in Coconut source)
def bindVar(var: T.Any, term: Term[T.Any]) -> T.Any:  #186 (line in Coconut source)
    """
    bindVar :: BindingMonad t v m => v -> UTerm t v -> m ()
    -- makes a variable stand for a term, whatever it was for before
    """  #190 (line in Coconut source)
    return _coconut_tail_call_of(_binding)("__bindVar__", var, term)  #191 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(bindVar)  #186 (line in Coconut source)


__all__ = [  #194 (line in Coconut source)
    "Term", "UVar", "UTerm", "freeze", "unfreeze", "UFailure", "OccursFailure",  #195 (line in Coconut source)
    "MismatchFailure", "Unifiable", "zipMatch", "Variable", "getVarID", "BindingMonad",  #196 (line in Coconut source)
    "lookupVar", "freeVar", "newVar", "bindVar"]  #197 (line in Coconut source)
