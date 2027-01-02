#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x1f559834

# Compiled with Coconut version 3.4.0-post_dev144
# This file was compiled from ../../../prelude-source/Data/CaseInsensitive/__init__.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Data.CaseInsensitive (the case-insensitive package): text that compares,
sorts, and hashes without regard to case, but remembers how it was written.

    import prelude.Data.CaseInsensitive as CI

    CI.mk("Content-Type") == CI.mk("content-type")
    CI.original(CI.mk("Content-Type")) == "Content-Type"

    headers = frozendict({CI.mk("Content-Type"): "text/html"})
    headers[CI.mk("CONTENT-TYPE")] == "text/html"

A type can say how to fold its case with a __foldCase__ method.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev144', '39', True)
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
    from __coconut__ import TYPE_CHECKING, Expected, reduce, takewhile, dropwhile, tee, count, makedata, derive_data_methods, consume, process_map, thread_map, addpattern, recursive_generator, starmap, reiterable, scan, groupsof, memoize, zip_longest, override, flatten, ident, call, safe_call, flip, const, lift, lift_apart, all_equal, collectby, mapreduce, multi_enumerate, cartesian_product, multiset, frozendict, sentinel, cycle, iterate, unfold, windowsof, and_then, and_then_await, async_map, py_bytes, py_chr, py_dict, py_hex, py_input, py_int, py_map, py_object, py_oct, py_open, py_print, py_range, py_str, py_super, py_zip, py_filter, py_reversed, py_enumerate, py_repr, py_breakpoint, py_min, py_max, py_sum, py_pow, py_round, py_isinstance, py_issubclass, MatchError, CoconutWarning, MYPY, enumerate, filter, isinstance, issubclass, max, min, reversed, zip, concurrent_map, datamaker, of, parallel_map, prepattern, recursive_iterator  # pyright: ignore[reportAssignmentType, reportWildcardImportFromLibrary]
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



if TYPE_CHECKING:  #16 (line in Coconut source)
    import typing as T  #16 (line in Coconut source)
else:  #16 (line in Coconut source)
    try:  #16 (line in Coconut source)
        T = _coconut.typing  #16 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #16 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #16 (line in Coconut source)

from prelude.base.classes import mappend  #18 (line in Coconut source)
from prelude.base.classes import mempty  #18 (line in Coconut source)
from prelude.base.classes import fmap  #18 (line in Coconut source)
from prelude.base.classes import asTypeOf  #18 (line in Coconut source)
from prelude.base.instances import defines  #19 (line in Coconut source)
from prelude.base.instances import method  #19 (line in Coconut source)
from prelude.base.instances import noInstance  #19 (line in Coconut source)
from prelude.base.read import readsPrec  #20 (line in Coconut source)
from prelude.base.show import showsPrec  #21 (line in Coconut source)
from prelude.base.show import ShowS  #21 (line in Coconut source)


_coconut_typevar_S_0 = _coconut.typing.TypeVar("_coconut_typevar_S_0", infer_variance=True)  #25 (line in Coconut source)
_coconut_typevar_B_0 = _coconut.typing.TypeVar("_coconut_typevar_B_0", infer_variance=True)  #63 (line in Coconut source)
if TYPE_CHECKING:  #25 (line in Coconut source)
    class _coconut_data_fields_CI(_coconut.data_own.lt, _coconut.data_own.le, _coconut.data_own.gt, _coconut.data_own.ge, _coconut.typing.Tuple['_coconut_typevar_S_0', '_coconut_typevar_S_0'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_S_0]):  #25 (line in Coconut source)
        __match_args__ = ('original', 'foldedCase')  #25 (line in Coconut source)
        def __new__(cls, original: '_coconut_typevar_S_0', foldedCase: '_coconut_typevar_S_0'):  #25 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #25 (line in Coconut source)
        @_coconut.property  #25 (line in Coconut source)
        def original(self) -> '_coconut_typevar_S_0':  #25 (line in Coconut source)
            raise _coconut.NotImplementedError()  #25 (line in Coconut source)
        @_coconut.property  #25 (line in Coconut source)
        def foldedCase(self) -> '_coconut_typevar_S_0':  #25 (line in Coconut source)
            raise _coconut.NotImplementedError()  #25 (line in Coconut source)
else:  #25 (line in Coconut source)
    class _coconut_data_fields_CI(_coconut.NamedTuple("CI", [("original", '_coconut_typevar_S_0'), ("foldedCase", '_coconut_typevar_S_0')]), _coconut.typing.Generic[_coconut_typevar_S_0]):  #25 (line in Coconut source)
        __slots__ = ()  #25 (line in Coconut source)
@derive_data_methods  #24 (line in Coconut source)
class CI(_coconut_data_fields_CI[_coconut_typevar_S_0], _coconut.typing.Generic[_coconut_typevar_S_0]):  #25 (line in Coconut source)
    """
    data CI s
    -- make one with mk(s)
    """  #29 (line in Coconut source)

    __slots__ = ()  #25 (line in Coconut source)
    _coconut_is_data = True  #25 (line in Coconut source)
    __match_args__ = ('original', 'foldedCase')  #25 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #25 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #25 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #25 (line in Coconut source)
    if not TYPE_CHECKING:  #25 (line in Coconut source)
        original: _coconut_typevar_S_0  #25 (line in Coconut source)
        foldedCase: _coconut_typevar_S_0  #25 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #25 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #25 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #25 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #25 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #25 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (original, foldedCase,) = _coconut.data_field_getters(2)  #25 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #25 (line in Coconut source)

    def __eq__(self, other: T.Any) -> bool:  #31 (line in Coconut source)
        return ((isinstance)(other, CI) and self.foldedCase == other.foldedCase)  #32 (line in Coconut source)


    def __ne__(self, other: T.Any) -> bool:  #35 (line in Coconut source)
        return not self == other  #35 (line in Coconut source)


    def __lt__(self, other: T.Any) -> bool:  #37 (line in Coconut source)
        return (T.cast(T.Any, self.foldedCase) < other.foldedCase)  #38 (line in Coconut source)


    def __le__(self, other: T.Any) -> bool:  #41 (line in Coconut source)
        return (T.cast(T.Any, self.foldedCase) <= other.foldedCase)  #42 (line in Coconut source)


    def __gt__(self, other: T.Any) -> bool:  #45 (line in Coconut source)
        return (T.cast(T.Any, self.foldedCase) > other.foldedCase)  #46 (line in Coconut source)


    def __ge__(self, other: T.Any) -> bool:  #49 (line in Coconut source)
        return (T.cast(T.Any, self.foldedCase) >= other.foldedCase)  #50 (line in Coconut source)


    def __hash__(self) -> int:  #53 (line in Coconut source)
        return hash(self.foldedCase)  #53 (line in Coconut source)


    def __str__(self) -> str:  #55 (line in Coconut source)
        return str(self.original)  #55 (line in Coconut source)


    def __repr__(self) -> str:  #57 (line in Coconut source)
        return f"mk({self.original!r})"  #57 (line in Coconut source)


    @_coconut_tco  #59 (line in Coconut source)
    def __showsPrec__(self, d: int) -> ShowS:  #59 (line in Coconut source)
        return _coconut_tail_call_of(showsPrec)(d, self.original)  #59 (line in Coconut source)


    @_coconut_tco  #61 (line in Coconut source)
    def __foldCase__(self) -> CI[_coconut_typevar_S_0]:  #61 (line in Coconut source)
        return _coconut_tail_call_of(CI)(self.foldedCase, self.foldedCase)  #61 (line in Coconut source)


    @_coconut_tco  #63 (line in Coconut source)
    def __mappend__(self, other: CI[_coconut_typevar_B_0]) -> CI[_coconut.Union[_coconut_typevar_S_0, _coconut_typevar_B_0]]:  #63 (line in Coconut source)
        return _coconut_tail_call_of(CI)(  #64 (line in Coconut source)
            (mappend)  #65 (line in Coconut source)
            (  #64 (line in Coconut source)
            self.original, other.original),  #65 (line in Coconut source)
            (mappend)(self.foldedCase, other.foldedCase))  #66 (line in Coconut source)


    @_coconut_tco  #69 (line in Coconut source)
    def __mempty__(self) -> CI[_coconut_typevar_S_0]:  #69 (line in Coconut source)
        _coconut_where_nil_0: T.Any = (asTypeOf)(mempty, self.original)  #70 (line in Coconut source)

        return _coconut_tail_call_of(CI)(_coconut_where_nil_0, _coconut_where_nil_0)  #69 (line in Coconut source)


    @staticmethod  #72 (line in Coconut source)
    @_coconut_tco  #73 (line in Coconut source)
    def __fromString__(s: str) -> CI[str]:  #73 (line in Coconut source)
        return _coconut_tail_call_of(mk)(s)  #73 (line in Coconut source)


    @staticmethod  #75 (line in Coconut source)
    def __readsPrec__(d: int, s: str) -> _coconut.typing.Sequence[(_coconut.typing.Tuple[CI[T.Any], str])]:  #76 (line in Coconut source)
        return [(mk(x), rest) for x, rest in readsPrec(d, s)]  #77 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('original', 'foldedCase'))  #76 (line in Coconut source)

if TYPE_CHECKING:  #81 (line in Coconut source)
    _coconut_typevar_S_1 = _coconut.typing.TypeVar("_coconut_typevar_S_1", infer_variance=True)  #81 (line in Coconut source)
    @_coconut_tco  #81 (line in Coconut source)
    def foldCase(s: _coconut_typevar_S_1) -> _coconut_typevar_S_1:  #81 (line in Coconut source)
        """
    foldCase :: FoldCase s => s -> s
    -- s in the form that's the same for any way of writing it: a str's full
    --  case folding (so "Straße" and "STRASSE" are the same), or bytes read
    --  as ISO-8859-1 in lower case; the elements of a list are each folded
    """  #81 (line in Coconut source)

        if (defines)(s, "__foldCase__"):  #89 (line in Coconut source)
            return method(s, "__foldCase__")()  #89 (line in Coconut source)
        if _coconut.isinstance(s, str):  #90 (line in Coconut source)
            _coconut_case_s_0 = _coconut_sentinel  #90 (line in Coconut source)
            return _coconut_case_s_0.casefold()  #90 (line in Coconut source)
        if _coconut.isinstance(s, bytes):  #91 (line in Coconut source)
            _coconut_case_s_1 = _coconut_sentinel  #91 (line in Coconut source)
            return _coconut_case_s_1.decode("latin-1").lower().encode("latin-1")  #91 (line in Coconut source)
        if _coconut.bool():  #92 (line in Coconut source)
            _coconut_case_s_2 = _coconut_sentinel  #92 (line in Coconut source)
            return type(_coconut_case_s_2)([foldCase(x) for x in _coconut_case_s_2])  #92 (line in Coconut source)
        _coconut_case_s_3 = _coconut_sentinel  #93 (line in Coconut source)
        return noInstance("FoldCase", _coconut_case_s_3)  #93 (line in Coconut source)


else:  #81 (line in Coconut source)
    @_coconut_tco  #81 (line in Coconut source)
    @_coconut_match_params('0 s')  #81 (line in Coconut source)
    def foldCase(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #81 (line in Coconut source)
        """
    foldCase :: FoldCase s => s -> s
    -- s in the form that's the same for any way of writing it: a str's full
    --  case folding (so "Straße" and "STRASSE" are the same), or bytes read
    --  as ISO-8859-1 in lower case; the elements of a list are each folded
    """  #81 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #81 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #81 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #81 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #81 (line in Coconut source)
        if not _coconut_match_check_0:  #89 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #89 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("s" in _coconut_match_kwargs)):  #89 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("s")  #89 (line in Coconut source)
                _coconut_match_set_name_s = _coconut_match_temp_0  #89 (line in Coconut source)
                if not _coconut_match_kwargs:  #89 (line in Coconut source)
                    _coconut_match_check_0 = True  #89 (line in Coconut source)
            if _coconut_match_check_0:  #89 (line in Coconut source)
                s = _coconut_match_set_name_s  #89 (line in Coconut source)
                if (defines)(s, "__foldCase__"):  #89 (line in Coconut source)

                    return _coconut_tail_call_of(method(s, "__foldCase__"))()  #89 (line in Coconut source)
                else:  #89 (line in Coconut source)
                    _coconut_match_check_0 = False  #89 (line in Coconut source)

        if not _coconut_match_check_0:  #90 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #90 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("s" in _coconut_match_kwargs)):  #90 (line in Coconut source)
                _coconut_match_temp_1 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("s")  #90 (line in Coconut source)
                if (_coconut.isinstance)(_coconut_match_temp_1, str):  #90 (line in Coconut source)
                    _coconut_match_set_name_s = _coconut_match_temp_1  #90 (line in Coconut source)
                    if not _coconut_match_kwargs:  #90 (line in Coconut source)
                        _coconut_match_check_0 = True  #90 (line in Coconut source)
            if _coconut_match_check_0:  #90 (line in Coconut source)
                s = _coconut_match_set_name_s  #90 (line in Coconut source)

                return _coconut_tail_call_of(s.casefold)()  #90 (line in Coconut source)

        if not _coconut_match_check_0:  #91 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #91 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("s" in _coconut_match_kwargs)):  #91 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("s")  #91 (line in Coconut source)
                if (_coconut.isinstance)(_coconut_match_temp_2, bytes):  #91 (line in Coconut source)
                    _coconut_match_set_name_s = _coconut_match_temp_2  #91 (line in Coconut source)
                    if not _coconut_match_kwargs:  #91 (line in Coconut source)
                        _coconut_match_check_0 = True  #91 (line in Coconut source)
            if _coconut_match_check_0:  #91 (line in Coconut source)
                s = _coconut_match_set_name_s  #91 (line in Coconut source)

                return _coconut_tail_call_of(s.decode("latin-1").lower().encode)("latin-1")  #91 (line in Coconut source)

        if not _coconut_match_check_0:  #92 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #92 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("s" in _coconut_match_kwargs)):  #92 (line in Coconut source)
                _coconut_match_temp_3 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("s")  #92 (line in Coconut source)
                if (_coconut.isinstance)(_coconut_match_temp_3, (list, tuple)):  #92 (line in Coconut source)
                    _coconut_match_set_name_s = _coconut_match_temp_3  #92 (line in Coconut source)
                    if not _coconut_match_kwargs:  #92 (line in Coconut source)
                        _coconut_match_check_0 = True  #92 (line in Coconut source)
            if _coconut_match_check_0:  #92 (line in Coconut source)
                s = _coconut_match_set_name_s  #92 (line in Coconut source)

                return _coconut_tail_call_of(type(s))([foldCase(x) for x in s])  #92 (line in Coconut source)

        if not _coconut_match_check_0:  #93 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #93 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("s" in _coconut_match_kwargs)):  #93 (line in Coconut source)
                _coconut_match_temp_4 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("s")  #93 (line in Coconut source)
                _coconut_match_set_name_s = _coconut_match_temp_4  #93 (line in Coconut source)
                if not _coconut_match_kwargs:  #93 (line in Coconut source)
                    _coconut_match_check_0 = True  #93 (line in Coconut source)
            if _coconut_match_check_0:  #93 (line in Coconut source)
                s = _coconut_match_set_name_s  #93 (line in Coconut source)

                return _coconut_tail_call_of(noInstance)("FoldCase", s)  #93 (line in Coconut source)



        if _coconut_match_check_0 is False:  #81 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def foldCase[S]', _coconut_match_args, _coconut_match_kwargs)  #81 (line in Coconut source)




_coconut_typevar_S_2 = _coconut.typing.TypeVar("_coconut_typevar_S_2", infer_variance=True)  #96 (line in Coconut source)

@_coconut_tco  #99 (line in Coconut source)
def mk(s: _coconut_typevar_S_2) -> CI[_coconut_typevar_S_2]:  #96 (line in Coconut source)
    """
    mk :: FoldCase s => s -> CI s
    """  #99 (line in Coconut source)
    return _coconut_tail_call_of(CI)(s, foldCase(s))  #100 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(mk)  #96 (line in Coconut source)


_coconut_typevar_S_3 = _coconut.typing.TypeVar("_coconut_typevar_S_3", infer_variance=True)  #103 (line in Coconut source)

def original(x: CI[_coconut_typevar_S_3]) -> _coconut_typevar_S_3:  #103 (line in Coconut source)
    """
    original :: CI s -> s
    -- as it was written
    """  #107 (line in Coconut source)
    return x.original  #108 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(original)  #103 (line in Coconut source)


_coconut_typevar_S_4 = _coconut.typing.TypeVar("_coconut_typevar_S_4", infer_variance=True)  #111 (line in Coconut source)

def foldedCase(x: CI[_coconut_typevar_S_4]) -> _coconut_typevar_S_4:  #111 (line in Coconut source)
    """
    foldedCase :: CI s -> s
    -- the form that's compared
    """  #115 (line in Coconut source)
    return x.foldedCase  #116 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(foldedCase)  #111 (line in Coconut source)


_coconut_typevar_S_5 = _coconut.typing.TypeVar("_coconut_typevar_S_5", infer_variance=True)  #119 (line in Coconut source)
_coconut_typevar_R_0 = _coconut.typing.TypeVar("_coconut_typevar_R_0", infer_variance=True)  #119 (line in Coconut source)

@_coconut_tco  #123 (line in Coconut source)
def map(func: _coconut.typing.Callable[[_coconut_typevar_S_5], _coconut_typevar_R_0], x: CI[_coconut_typevar_S_5]) -> CI[_coconut_typevar_R_0]:  #119 (line in Coconut source)
    """
    map :: FoldCase s2 => (s1 -> s2) -> CI s1 -> CI s2
    -- (CI isn't a Functor: what func does to the case has to be undone)
    """  #123 (line in Coconut source)
    return _coconut_tail_call_of(mk)(func(x.original))  #124 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(map)  #119 (line in Coconut source)


@_coconut_tco  #127 (line in Coconut source)
def traverse(func: _coconut.typing.Callable[[T.Any], T.Any], x: CI[T.Any]) -> T.Any:  #127 (line in Coconut source)
    """
    traverse :: (FoldCase s2, Applicative f) => (s1 -> f s2) -> CI s1 -> f (CI s2)
    """  #130 (line in Coconut source)
    return _coconut_tail_call_of(fmap)(mk, func(x.original))  #131 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(traverse)  #127 (line in Coconut source)


__all__ = [  #134 (line in Coconut source)
    "CI",  #135 (line in Coconut source)
    "foldCase",  #136 (line in Coconut source)
    "mk",  #137 (line in Coconut source)
    "original",  #138 (line in Coconut source)
    "foldedCase",  #139 (line in Coconut source)
    "map",  #140 (line in Coconut source)
    "traverse"]  #141 (line in Coconut source)
