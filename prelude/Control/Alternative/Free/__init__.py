#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xbf956932

# Compiled with Coconut version 3.4.0-post_dev141
# This file was compiled from ../../../../prelude-source/Control/Alternative/Free/__init__.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Control.Alternative.Free (the free package): free Alternatives, for programs whose
instructions don't depend on each other's results, and that can choose between
several.

    data Flag(name)

    verbose = liftAlt(Flag("verbose")) `alt` liftAlt(Flag("v")) `alt` pure(None)

    runAlt(flag => lookup(flag.name, given), verbose)    # in Maybe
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



if TYPE_CHECKING:  #13 (line in Coconut source)
    import typing as T  #13 (line in Coconut source)
else:  #13 (line in Coconut source)
    try:  #13 (line in Coconut source)
        T = _coconut.typing  #13 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #13 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #13 (line in Coconut source)

from prelude.base.classes import fmap  #15 (line in Coconut source)
from prelude.base.classes import alt  #15 (line in Coconut source)
from prelude.base.classes import ap  #15 (line in Coconut source)
from prelude.base.classes import asTypeOf  #15 (line in Coconut source)
from prelude.base.classes import empty  #15 (line in Coconut source)
from prelude.base.classes import pure  #15 (line in Coconut source)


_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #18 (line in Coconut source)
if TYPE_CHECKING: _coconut_union_type_AltF: 'AltF[_coconut.typing.Any]'  #18 (line in Coconut source)
class _coconut_union_AltF(_coconut.union_base, _coconut.typing.Generic[_coconut_typevar_A_0]):  #18 (line in Coconut source)
    """
    data AltF f a = Ap (f x) (Alt f (x -> a)) | Pure a
    -- one alternative: an instruction and what to do after it, or a result
    """  #22 (line in Coconut source)
    __slots__ = ()  #18 (line in Coconut source)
    if TYPE_CHECKING:  #18 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Type[_coconut_union_AltF[_coconut.typing.Any]], ...]]'  #18 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_AltF[_coconut.typing.Any]]]'  #18 (line in Coconut source)
    else:  #18 (line in Coconut source)
        _coconut_union_variants = ('Pure', 'Ap')  #18 (line in Coconut source)

    if TYPE_CHECKING:  #27 (line in Coconut source)
        def __fmap__(self: _coconut.typing.Union[Pure[_coconut_typevar_A_0], Ap[_coconut_typevar_A_0]], func: _coconut.typing.Callable[[T.Any], T.Any]) -> AltF[T.Any]:  # pyright: ignore[reportGeneralTypeIssues]  #27 (line in Coconut source)

            def _coconut_case_def_exhaustiveness_check_0_0() -> None:  #27 (line in Coconut source)
                if _coconut.isinstance(self, Pure) or _coconut.isinstance(self, Ap):  #27 (line in Coconut source)
                    pass  #27 (line in Coconut source)
                else:  #27 (line in Coconut source)
                    _coconut.match_must_be_total(self)  #27 (line in Coconut source)
            if _coconut.isinstance(self, Pure):  #29 (line in Coconut source)
                x = self.x  #29 (line in Coconut source)
                return Pure(func(x))  #29 (line in Coconut source)
            if _coconut.isinstance(self, Ap):  #30 (line in Coconut source)
                fx = self.fx  #30 (line in Coconut source)
                rest = self.rest  #30 (line in Coconut source)
                return Ap(fx, fmap((lambda f: _coconut_base_compose(f, (func, 0, False))), rest))  #30 (line in Coconut source)


            raise _coconut.NotImplementedError  #27 (line in Coconut source)
    else:  #27 (line in Coconut source)
        @_coconut_match_params('1 self, func', {"func": '_coconut.typing.Callable[[T.Any], T.Any]', "return": 'AltF[T.Any]'}, classdict=_coconut.locals())  #27 (line in Coconut source)
        def __fmap__(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #27 (line in Coconut source)

            _coconut_match_check_0 = False  # type: _coconut.bool  #27 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #27 (line in Coconut source)
            if _coconut_match_first_arg is not _coconut_sentinel:  #27 (line in Coconut source)
                _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #27 (line in Coconut source)
            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #27 (line in Coconut source)
            _coconut_match_kwargs_store = _coconut_match_kwargs  #27 (line in Coconut source)
            if not _coconut_match_check_0:  #29 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #29 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("func" in _coconut_match_kwargs)):  #29 (line in Coconut source)
                    _coconut_match_temp_0 = _coconut_match_args[0]  #29 (line in Coconut source)
                    _coconut_match_temp_1 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("func")  #29 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_0, Pure):  #29 (line in Coconut source)
                        _coconut_match_temp_2 = _coconut_match_temp_0 if _coconut_type(_coconut_match_temp_0) is Pure and _coconut.len(_coconut_match_temp_0) == 1 else _coconut_match_data_fields(_coconut_match_temp_0, Pure, 'Pure', 1)  #29 (line in Coconut source)
                        _coconut_match_set_name_func = _coconut_match_temp_1  #29 (line in Coconut source)
                        if _coconut_match_temp_2 is not None:  #29 (line in Coconut source)
                            _coconut_match_set_name_x = _coconut_match_temp_2[0]  #29 (line in Coconut source)
                            if not _coconut_match_kwargs:  #29 (line in Coconut source)
                                _coconut_match_check_0 = True  #29 (line in Coconut source)
                if _coconut_match_check_0:  #29 (line in Coconut source)
                    x = _coconut_match_set_name_x  #29 (line in Coconut source)
                    func = _coconut_match_set_name_func  #29 (line in Coconut source)

                    return Pure(func(x))  #29 (line in Coconut source)

            if not _coconut_match_check_0:  #30 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #30 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("func" in _coconut_match_kwargs)):  #30 (line in Coconut source)
                    _coconut_match_temp_3 = _coconut_match_args[0]  #30 (line in Coconut source)
                    _coconut_match_temp_4 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("func")  #30 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_3, Ap):  #30 (line in Coconut source)
                        _coconut_match_temp_5 = _coconut_match_temp_3 if _coconut_type(_coconut_match_temp_3) is Ap and _coconut.len(_coconut_match_temp_3) == 2 else _coconut_match_data_fields(_coconut_match_temp_3, Ap, 'Ap', 2)  #30 (line in Coconut source)
                        _coconut_match_set_name_func = _coconut_match_temp_4  #30 (line in Coconut source)
                        if _coconut_match_temp_5 is not None:  #30 (line in Coconut source)
                            _coconut_match_set_name_fx = _coconut_match_temp_5[0]  #30 (line in Coconut source)
                            _coconut_match_set_name_rest = _coconut_match_temp_5[1]  #30 (line in Coconut source)
                            if not _coconut_match_kwargs:  #30 (line in Coconut source)
                                _coconut_match_check_0 = True  #30 (line in Coconut source)
                if _coconut_match_check_0:  #30 (line in Coconut source)
                    fx = _coconut_match_set_name_fx  #30 (line in Coconut source)
                    rest = _coconut_match_set_name_rest  #30 (line in Coconut source)
                    func = _coconut_match_set_name_func  #30 (line in Coconut source)

                    return Ap(fx, fmap((lambda f: _coconut_base_compose(f, (func, 0, False))), rest))  #30 (line in Coconut source)



            if _coconut_match_check_0 is False:  #27 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def __fmap__', _coconut_match_args, _coconut_match_kwargs)  #27 (line in Coconut source)




    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #18 (line in Coconut source)
if not TYPE_CHECKING: _coconut_union_AltF = _coconut.class_named(_coconut_py_str('AltF'))(_coconut_union_AltF)  #18 (line in Coconut source)
if TYPE_CHECKING:  #23 (line in Coconut source)
    class _coconut_data_fields_Pure(_coconut.typing.Tuple['_coconut_typevar_A_0'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_0]):  #23 (line in Coconut source)
        __match_args__ = ('x',)  #23 (line in Coconut source)
        def __new__(cls, x: '_coconut_typevar_A_0'):  #23 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #23 (line in Coconut source)
        @_coconut.property  #23 (line in Coconut source)
        def x(self) -> '_coconut_typevar_A_0':  #23 (line in Coconut source)
            raise _coconut.NotImplementedError()  #23 (line in Coconut source)
else:  #23 (line in Coconut source)
    class _coconut_data_fields_Pure(_coconut.NamedTuple("Pure", [("x", '_coconut_typevar_A_0')]), _coconut.typing.Generic[_coconut_typevar_A_0]):  #23 (line in Coconut source)
        __slots__ = ()  #23 (line in Coconut source)
class Pure(_coconut_union_AltF[_coconut_typevar_A_0], _coconut_data_fields_Pure[_coconut_typevar_A_0], _coconut.union_variant):  #23 (line in Coconut source)
    __slots__ = ()  #23 (line in Coconut source)
    _coconut_is_data = True  #23 (line in Coconut source)
    __match_args__ = ('x',)  #23 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #23 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #23 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #23 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #23 (line in Coconut source)
    def __eq__(self, other):  #23 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #23 (line in Coconut source)
    def __hash__(self):  #23 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #23 (line in Coconut source)
    if not TYPE_CHECKING:  #23 (line in Coconut source)
        x: _coconut_typevar_A_0  #23 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #23 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #23 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #23 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #23 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #23 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #23 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (x,) = _coconut.data_field_getters(1)  #23 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #23 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('x',))  #23 (line in Coconut source)
if TYPE_CHECKING:  #24 (line in Coconut source)
    class _coconut_data_fields_Ap(_coconut.typing.Tuple['T.Any', 'Alt[T.Any]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_0]):  #24 (line in Coconut source)
        __match_args__ = ('fx', 'rest')  #24 (line in Coconut source)
        def __new__(cls, fx: 'T.Any', rest: 'Alt[T.Any]') -> 'Ap[_coconut.typing.Any]':  #24 (line in Coconut source)
            raise _coconut.NotImplementedError()  #24 (line in Coconut source)
        @_coconut.property  #24 (line in Coconut source)
        def fx(self) -> 'T.Any':  #24 (line in Coconut source)
            raise _coconut.NotImplementedError()  #24 (line in Coconut source)
        @_coconut.property  #24 (line in Coconut source)
        def rest(self) -> 'Alt[T.Any]':  #24 (line in Coconut source)
            raise _coconut.NotImplementedError()  #24 (line in Coconut source)
else:  #24 (line in Coconut source)
    class _coconut_data_fields_Ap(_coconut.NamedTuple("Ap", [("fx", 'T.Any'), ("rest", 'Alt[T.Any]')]), _coconut.typing.Generic[_coconut_typevar_A_0]):  #24 (line in Coconut source)
        __slots__ = ()  #24 (line in Coconut source)
class Ap(_coconut_union_AltF[_coconut_typevar_A_0], _coconut_data_fields_Ap[_coconut_typevar_A_0], _coconut.union_variant):  #24 (line in Coconut source)
    __slots__ = ()  #24 (line in Coconut source)
    _coconut_is_data = True  #24 (line in Coconut source)
    __match_args__ = ('fx', 'rest')  #24 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #24 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #24 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #24 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #24 (line in Coconut source)
    def __eq__(self, other):  #24 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #24 (line in Coconut source)
    def __hash__(self):  #24 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #24 (line in Coconut source)
    if not TYPE_CHECKING:  #24 (line in Coconut source)
        fx: T.Any  #24 (line in Coconut source)
        rest: Alt[T.Any]  #24 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #24 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #24 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #24 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #24 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #24 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #24 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (fx, rest,) = _coconut.data_field_getters(2)  #24 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #24 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('fx', 'rest'))  #24 (line in Coconut source)

if TYPE_CHECKING:  #18 (line in Coconut source)
    AltF: _coconut.typing.TypeAlias = _coconut.typing.Union[Pure[_coconut_typevar_A_0], Ap[_coconut_typevar_A_0]]  #18 (line in Coconut source)
else:  #18 (line in Coconut source)
    _coconut_union_AltF.__union_variants__ = (Pure, Ap)  #18 (line in Coconut source)
    _coconut_union_AltF.__union__ = _coconut_union_AltF  #18 (line in Coconut source)
    AltF = _coconut_union_AltF  #18 (line in Coconut source)

_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #33 (line in Coconut source)
_coconut_typevar_B_0 = _coconut.typing.TypeVar("_coconut_typevar_B_0", infer_variance=True)  #39 (line in Coconut source)
_coconut_typevar_B_1 = _coconut.typing.TypeVar("_coconut_typevar_B_1", infer_variance=True)  #44 (line in Coconut source)
_coconut_typevar_B_2 = _coconut.typing.TypeVar("_coconut_typevar_B_2", infer_variance=True)  #54 (line in Coconut source)
_coconut_typevar_B_3 = _coconut.typing.TypeVar("_coconut_typevar_B_3", infer_variance=True)  #58 (line in Coconut source)
if TYPE_CHECKING:  #33 (line in Coconut source)
    class _coconut_data_fields_Alt(_coconut.typing.Tuple['T.Tuple[AltF[_coconut_typevar_A_1], ...]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_1]):  #33 (line in Coconut source)
        __match_args__ = ('alternatives',)  #33 (line in Coconut source)
        def __new__(cls, alternatives: 'T.Tuple[AltF[_coconut_typevar_A_1], ...]'):  #33 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #33 (line in Coconut source)
        @_coconut.property  #33 (line in Coconut source)
        def alternatives(self) -> 'T.Tuple[AltF[_coconut_typevar_A_1], ...]':  #33 (line in Coconut source)
            raise _coconut.NotImplementedError()  #33 (line in Coconut source)
else:  #33 (line in Coconut source)
    class _coconut_data_fields_Alt(_coconut.NamedTuple("Alt", [("alternatives", 'T.Tuple[AltF[_coconut_typevar_A_1], ...]')]), _coconut.typing.Generic[_coconut_typevar_A_1]):  #33 (line in Coconut source)
        __slots__ = ()  #33 (line in Coconut source)
class Alt(_coconut_data_fields_Alt[_coconut_typevar_A_1], _coconut.typing.Generic[_coconut_typevar_A_1]):  #33 (line in Coconut source)
    """
    newtype Alt f a = Alt {alternatives :: [AltF f a]}
    -- build one from liftAlt, pure, empty, fmap, ap, and alt
    """  #37 (line in Coconut source)
    __slots__ = ()  #33 (line in Coconut source)
    _coconut_is_data = True  #33 (line in Coconut source)
    __match_args__ = ('alternatives',)  #33 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #33 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #33 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #33 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #33 (line in Coconut source)
    def __eq__(self, other):  #33 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #33 (line in Coconut source)
    def __hash__(self):  #33 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #33 (line in Coconut source)
    if not TYPE_CHECKING:  #33 (line in Coconut source)
        alternatives: T.Tuple[AltF[_coconut_typevar_A_1], ...]  #33 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #33 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #33 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #33 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #33 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #33 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #33 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (alternatives,) = _coconut.data_field_getters(1)  #33 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #33 (line in Coconut source)

    @staticmethod  #38 (line in Coconut source)
    def __pure__(x: _coconut_typevar_B_0) -> Alt[_coconut_typevar_B_0]:  #39 (line in Coconut source)
        return Alt((Pure(x),))  #39 (line in Coconut source)


    @staticmethod  #41 (line in Coconut source)
    def __empty__() -> Alt[T.Any]:  #42 (line in Coconut source)
        return Alt(())  #42 (line in Coconut source)


    def __fmap__(self, func: _coconut.typing.Callable[[_coconut_typevar_A_1], _coconut_typevar_B_1]) -> Alt[_coconut_typevar_B_1]:  #44 (line in Coconut source)
        return Alt(  #44 (line in Coconut source)
            tuple((x.__fmap__(func) for x in self.alternatives)))  #45 (line in Coconut source)


    def __ap__(self, other: T.Any) -> Alt[T.Any]:  #48 (line in Coconut source)
        _coconut_where_xs_0 = (asTypeOf)(other, self)  #52 (line in Coconut source)

        return Alt(  #49 (line in Coconut source)
            tuple((x for func in self.alternatives for x in _apply(func, _coconut_where_xs_0).alternatives)))  #50 (line in Coconut source)


    def __alt__(  #54 (line in Coconut source)
        self, other:  #55 (line in Coconut source)
        Alt[_coconut_typevar_B_2]) -> Alt[_coconut.Union[_coconut_typevar_A_1, _coconut_typevar_B_2]]:  #54 (line in Coconut source)
        return Alt(  #54 (line in Coconut source)
            (*self.alternatives, *other.alternatives))  #55 (line in Coconut source)


    @_coconut_tco  #58 (line in Coconut source)
    def __mappend__(self, other: Alt[_coconut_typevar_B_3]) -> Alt[_coconut.Union[_coconut_typevar_A_1, _coconut_typevar_B_3]]:  #58 (line in Coconut source)
        return _coconut_tail_call_of(self.__alt__)(other)  #58 (line in Coconut source)


    @staticmethod  #60 (line in Coconut source)
    def __mempty__() -> Alt[T.Any]:  #61 (line in Coconut source)
        return Alt(())  #61 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('alternatives',))  #61 (line in Coconut source)

if TYPE_CHECKING:  #64 (line in Coconut source)
    @_coconut_tco  #64 (line in Coconut source)
    def _apply(func: AltF[T.Any], xs: Alt[T.Any]) -> Alt[T.Any]:  #64 (line in Coconut source)
        """One alternative's function, applied to all of the alternatives for its argument."""  #64 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_1() -> None:  #64 (line in Coconut source)
            if _coconut.isinstance(func, Pure) or _coconut.isinstance(func, Ap):  #64 (line in Coconut source)
                pass  #64 (line in Coconut source)
            else:  #64 (line in Coconut source)
                _coconut.match_must_be_total(func)  #64 (line in Coconut source)
        if _coconut.isinstance(func, Pure):  #67 (line in Coconut source)
            _coconut_case_func_0 = func.x  #67 (line in Coconut source)
            return xs.__fmap__(_coconut_case_func_0)  #67 (line in Coconut source)
        if _coconut.isinstance(func, Ap):  #68 (line in Coconut source)
            fx = func.fx  #68 (line in Coconut source)
            rest = func.rest  #68 (line in Coconut source)
            return Alt(  #68 (line in Coconut source)
                (Ap(fx, rest.__fmap__(lambda f: lambda x: lambda y: f(y)(x)).__ap__(xs)),))  #69 (line in Coconut source)


        raise _coconut.NotImplementedError  #64 (line in Coconut source)
else:  #64 (line in Coconut source)
    @_coconut_tco  #64 (line in Coconut source)
    @_coconut_match_params('1 func, xs', {"func": 'AltF[T.Any]', "xs": 'Alt[T.Any]', "return": 'Alt[T.Any]'})  #64 (line in Coconut source)
    def _apply(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #64 (line in Coconut source)
        """One alternative's function, applied to all of the alternatives for its argument."""  #64 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #64 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #64 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #64 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #64 (line in Coconut source)
        if not _coconut_match_check_1:  #67 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #67 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("xs" in _coconut_match_kwargs)):  #67 (line in Coconut source)
                _coconut_match_temp_6 = _coconut_match_args[0]  #67 (line in Coconut source)
                _coconut_match_temp_7 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("xs")  #67 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_6, Pure):  #67 (line in Coconut source)
                    _coconut_match_temp_8 = _coconut_match_temp_6 if _coconut_type(_coconut_match_temp_6) is Pure and _coconut.len(_coconut_match_temp_6) == 1 else _coconut_match_data_fields(_coconut_match_temp_6, Pure, 'Pure', 1)  #67 (line in Coconut source)
                    _coconut_match_set_name_xs = _coconut_match_temp_7  #67 (line in Coconut source)
                    if _coconut_match_temp_8 is not None:  #67 (line in Coconut source)
                        _coconut_match_set_name_func = _coconut_match_temp_8[0]  #67 (line in Coconut source)
                        if not _coconut_match_kwargs:  #67 (line in Coconut source)
                            _coconut_match_check_1 = True  #67 (line in Coconut source)
            if _coconut_match_check_1:  #67 (line in Coconut source)
                func = _coconut_match_set_name_func  #67 (line in Coconut source)
                xs = _coconut_match_set_name_xs  #67 (line in Coconut source)

                return _coconut_tail_call_of(xs.__fmap__)(func)  #67 (line in Coconut source)

        if not _coconut_match_check_1:  #68 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #68 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("xs" in _coconut_match_kwargs)):  #68 (line in Coconut source)
                _coconut_match_temp_9 = _coconut_match_args[0]  #68 (line in Coconut source)
                _coconut_match_temp_10 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("xs")  #68 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_9, Ap):  #68 (line in Coconut source)
                    _coconut_match_temp_11 = _coconut_match_temp_9 if _coconut_type(_coconut_match_temp_9) is Ap and _coconut.len(_coconut_match_temp_9) == 2 else _coconut_match_data_fields(_coconut_match_temp_9, Ap, 'Ap', 2)  #68 (line in Coconut source)
                    _coconut_match_set_name_xs = _coconut_match_temp_10  #68 (line in Coconut source)
                    if _coconut_match_temp_11 is not None:  #68 (line in Coconut source)
                        _coconut_match_set_name_fx = _coconut_match_temp_11[0]  #68 (line in Coconut source)
                        _coconut_match_set_name_rest = _coconut_match_temp_11[1]  #68 (line in Coconut source)
                        if not _coconut_match_kwargs:  #68 (line in Coconut source)
                            _coconut_match_check_1 = True  #68 (line in Coconut source)
            if _coconut_match_check_1:  #68 (line in Coconut source)
                fx = _coconut_match_set_name_fx  #68 (line in Coconut source)
                rest = _coconut_match_set_name_rest  #68 (line in Coconut source)
                xs = _coconut_match_set_name_xs  #68 (line in Coconut source)

                return Alt(  #68 (line in Coconut source)
                    (Ap(fx, rest.__fmap__(lambda f: lambda x: lambda y: f(y)(x)).__ap__(xs)),))  #69 (line in Coconut source)



        if _coconut_match_check_1 is False:  #64 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _apply', _coconut_match_args, _coconut_match_kwargs)  #64 (line in Coconut source)




def liftAlt(fx: T.Any) -> Alt[T.Any]:  #73 (line in Coconut source)
    """
    liftAlt :: f a -> Alt f a
    -- the program of the one instruction fx
    """  #77 (line in Coconut source)
    return Alt((Ap(fx, Alt.__pure__(ident)),))  #78 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(liftAlt)  #73 (line in Coconut source)


def runAlt(nat: _coconut.typing.Callable[[T.Any], T.Any], m: T.Any) -> T.Any:  #81 (line in Coconut source)
    """
    runAlt :: Alternative g => (forall x. f x -> g x) -> Alt f a -> g a
    -- interprets each instruction with nat, as an action of an Alternative g
    """  #85 (line in Coconut source)
    return reduce(  #86 (line in Coconut source)
        (lambda acc, x: (alt)(_run(nat, x), acc)),  #87 (line in Coconut source)
        reversed(((asTypeOf)(m, Alt(()))).alternatives),  #88 (line in Coconut source)
        empty)  #89 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(runAlt)  #81 (line in Coconut source)


if TYPE_CHECKING:  #93 (line in Coconut source)
    @_coconut_tco  #93 (line in Coconut source)
    def _run(nat: _coconut.typing.Callable[[T.Any], T.Any], x: AltF[T.Any]) -> T.Any:  #93 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_2() -> None:  #93 (line in Coconut source)
            if _coconut.isinstance(x, Pure) or _coconut.isinstance(x, Ap):  #93 (line in Coconut source)
                pass  #93 (line in Coconut source)
            else:  #93 (line in Coconut source)
                _coconut.match_must_be_total(x)  #93 (line in Coconut source)
        if _coconut.isinstance(x, Pure):  #95 (line in Coconut source)
            _coconut_case_x_0 = x.x  #95 (line in Coconut source)
            return pure(_coconut_case_x_0)  #95 (line in Coconut source)
        if _coconut.isinstance(x, Ap):  #96 (line in Coconut source)
            fx = x.fx  #96 (line in Coconut source)
            rest = x.rest  #96 (line in Coconut source)
            return (ap)(fmap((lambda x: lambda f: f(x)), nat(fx)), runAlt(nat, rest))  #96 (line in Coconut source)


        raise _coconut.NotImplementedError  #93 (line in Coconut source)
else:  #93 (line in Coconut source)
    @_coconut_tco  #93 (line in Coconut source)
    @_coconut_match_params('2 nat, x', {"nat": '_coconut.typing.Callable[[T.Any], T.Any]', "x": 'AltF[T.Any]', "return": 'T.Any'})  #93 (line in Coconut source)
    def _run(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #93 (line in Coconut source)

        _coconut_match_check_2 = False  # type: _coconut.bool  #93 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #93 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #93 (line in Coconut source)
        if not _coconut_match_check_2:  #95 (line in Coconut source)
            if _coconut_match_args_len == 2:  #95 (line in Coconut source)
                _coconut_match_temp_12 = _coconut_match_args[1]  #95 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_12, Pure):  #95 (line in Coconut source)
                    _coconut_match_temp_13 = _coconut_match_temp_12 if _coconut_type(_coconut_match_temp_12) is Pure and _coconut.len(_coconut_match_temp_12) == 1 else _coconut_match_data_fields(_coconut_match_temp_12, Pure, 'Pure', 1)  #95 (line in Coconut source)
                    if _coconut_match_temp_13 is not None:  #95 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_13[0]  #95 (line in Coconut source)
                        if not _coconut_match_kwargs:  #95 (line in Coconut source)
                            _coconut_match_check_2 = True  #95 (line in Coconut source)
            if _coconut_match_check_2:  #95 (line in Coconut source)
                x = _coconut_match_set_name_x  #95 (line in Coconut source)

                return _coconut_tail_call_of(pure)(x)  #95 (line in Coconut source)

        if not _coconut_match_check_2:  #96 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("nat" not in _coconut_match_kwargs):  #96 (line in Coconut source)
                _coconut_match_set_name_nat = _coconut_match_args[0]  #96 (line in Coconut source)
                _coconut_match_temp_14 = _coconut_match_args[1]  #96 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_14, Ap):  #96 (line in Coconut source)
                    _coconut_match_temp_15 = _coconut_match_temp_14 if _coconut_type(_coconut_match_temp_14) is Ap and _coconut.len(_coconut_match_temp_14) == 2 else _coconut_match_data_fields(_coconut_match_temp_14, Ap, 'Ap', 2)  #96 (line in Coconut source)
                    if _coconut_match_temp_15 is not None:  #96 (line in Coconut source)
                        _coconut_match_set_name_fx = _coconut_match_temp_15[0]  #96 (line in Coconut source)
                        _coconut_match_set_name_rest = _coconut_match_temp_15[1]  #96 (line in Coconut source)
                        if not _coconut_match_kwargs:  #96 (line in Coconut source)
                            _coconut_match_check_2 = True  #96 (line in Coconut source)
            if _coconut_match_check_2:  #96 (line in Coconut source)
                nat = _coconut_match_set_name_nat  #96 (line in Coconut source)
                fx = _coconut_match_set_name_fx  #96 (line in Coconut source)
                rest = _coconut_match_set_name_rest  #96 (line in Coconut source)

                return _coconut_tail_call_of((ap))(fmap((lambda x: lambda f: f(x)), nat(fx)), runAlt(nat, rest))  #96 (line in Coconut source)



        if _coconut_match_check_2 is False:  #93 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _run', _coconut_match_args, _coconut_match_kwargs)  #93 (line in Coconut source)




def hoistAlt(nat: _coconut.typing.Callable[[T.Any], T.Any], m: T.Any) -> Alt[T.Any]:  #99 (line in Coconut source)
    """
    hoistAlt :: (forall a. f a -> g a) -> Alt f b -> Alt g b
    -- translates every instruction with nat
    """  #103 (line in Coconut source)
    return Alt(tuple(  #104 (line in Coconut source)
        (Ap(nat(x.fx), hoistAlt(nat, x.rest)) if (_coconut.isinstance)(x, Ap) else x  #105 (line in Coconut source)
        for x in ((asTypeOf)(m, Alt(()))).alternatives)))  #106 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(hoistAlt)  #99 (line in Coconut source)


__all__ = ["Alt", "AltF", "Ap", "Pure", "liftAlt", "runAlt", "hoistAlt"]  #110 (line in Coconut source)
