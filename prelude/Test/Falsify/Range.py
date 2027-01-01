#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xa3efad4f

# Compiled with Coconut version 3.4.0-post_dev142
# This file was compiled from ../../../prelude-source/Test/Falsify/Range.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Test.Falsify.Range: what numbers a generator chooses from, and which of them
it shrinks towards.

    import prelude.Test.Falsify.Generator as Gen
    import prelude.Test.Falsify.Range as Range

    Gen.inRange(Range.inclusive((0, 100)))       # shrinks towards 0
    Gen.inRange(Range.inclusive((100, 0)))       # towards 100
    Gen.inRange(Range.withOrigin((0, 100), 50))  # towards 50
    Gen.inRange(Range.enum(("a", "z")))          # towards "a"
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

if not TYPE_CHECKING and _coconut_sys.version_info < (3, 11):
    BaseExceptionGroup, ExceptionGroup = _coconut.BaseExceptionGroup, _coconut.ExceptionGroup


if TYPE_CHECKING:  #14 (line in Coconut source)
    import typing as T  #14 (line in Coconut source)
else:  #14 (line in Coconut source)
    try:  #14 (line in Coconut source)
        T = _coconut.typing  #14 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #14 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #14 (line in Coconut source)
import math as _math  #15 (line in Coconut source)

from prelude.base.classes import Pure  #17 (line in Coconut source)
from prelude.base.classes import fmap  #17 (line in Coconut source)
from prelude.base.classes import liftA2  #17 (line in Coconut source)
from prelude.base.enum import fromEnum  #18 (line in Coconut source)
from prelude.base.enum import maxBound  #18 (line in Coconut source)
from prelude.base.enum import minBound  #18 (line in Coconut source)
from prelude.base.enum import toEnum  #18 (line in Coconut source)
from prelude.base.types import error  #19 (line in Coconut source)
from prelude.Data.Falsify.ProperFraction import ProperFraction  #20 (line in Coconut source)
from prelude.Data.Falsify.WordN import Precision  #21 (line in Coconut source)
from prelude.Data.Falsify.WordN import WordN  #21 (line in Coconut source)
from prelude.Data.Falsify.WordN import toProperFraction  #21 (line in Coconut source)
from prelude.Data.Falsify.WordN import zero  #21 (line in Coconut source)
from prelude.Data.Int import FixedInt  #22 (line in Coconut source)


_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #25 (line in Coconut source)
_coconut_typevar_B_0 = _coconut.typing.TypeVar("_coconut_typevar_B_0", infer_variance=True)  #33 (line in Coconut source)
if TYPE_CHECKING:  #25 (line in Coconut source)
    class _coconut_type_first_Range(_coconut.type_first['Range']): pass  # pyright: ignore[reportMissingTypeArgument]  #25 (line in Coconut source)
class _coconut_union_Range(_coconut.union_base, _coconut.typing.Generic[_coconut_typevar_A_0]):  #25 (line in Coconut source)
    """
    data Range a
    """  #28 (line in Coconut source)
    __slots__ = ()  #25 (line in Coconut source)
    if TYPE_CHECKING:  #25 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Type[_coconut_union_Range[_coconut.typing.Any]], ...]]'  #25 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_Range[_coconut.typing.Any]]]'  #25 (line in Coconut source)
    else:  #25 (line in Coconut source)
        _coconut_union_variants = ('_Constant', '_FromWordN', '_Smallest')  #25 (line in Coconut source)

    @_coconut_tco  #33 (line in Coconut source)
    def __fmap__(self: _coconut.typing.Union[_Constant[_coconut_typevar_A_0], _FromWordN[_coconut_typevar_A_0], _Smallest[_coconut_typevar_A_0]], func: _coconut.typing.Callable[[_coconut_typevar_A_0], _coconut_typevar_B_0]) -> Range[_coconut_typevar_B_0]:  # pyright: ignore[reportGeneralTypeIssues]  #33 (line in Coconut source)
        return _coconut_tail_call_of(_over)(func, self)  #33 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #25 (line in Coconut source)
if not TYPE_CHECKING: _coconut_union_Range = _coconut.class_named(_coconut_py_str('Range'))(_coconut_union_Range)  #25 (line in Coconut source)
if TYPE_CHECKING:  #29 (line in Coconut source)
    class _coconut_data_tuple__Constant(_coconut.typing.Tuple['_coconut_typevar_A_0'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_0]):  #29 (line in Coconut source)
        pass  #29 (line in Coconut source)
    class _coconut_data_fields__Constant(_coconut_type_first_Range, _coconut_data_tuple__Constant[_coconut_typevar_A_0], _coconut.typing.Generic[_coconut_typevar_A_0]):  #29 (line in Coconut source)
        __match_args__ = ('value',)  #29 (line in Coconut source)
        def __new__(cls, value: '_coconut_typevar_A_0'):  #29 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #29 (line in Coconut source)
        @_coconut.property  #29 (line in Coconut source)
        def value(self) -> '_coconut_typevar_A_0':  #29 (line in Coconut source)
            raise _coconut.NotImplementedError()  #29 (line in Coconut source)
else:  #29 (line in Coconut source)
    class _coconut_data_fields__Constant(_coconut.NamedTuple("_Constant", [("value", '_coconut_typevar_A_0')]), _coconut.typing.Generic[_coconut_typevar_A_0]):  #29 (line in Coconut source)
        __slots__ = ()  #29 (line in Coconut source)
class _Constant(_coconut_union_Range[_coconut_typevar_A_0], _coconut_data_fields__Constant[_coconut_typevar_A_0], _coconut.union_variant):  #29 (line in Coconut source)
    __slots__ = ()  #29 (line in Coconut source)
    _coconut_is_data = True  #29 (line in Coconut source)
    __match_args__ = ('value',)  #29 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #29 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #29 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #29 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #29 (line in Coconut source)
    def __eq__(self, other):  #29 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #29 (line in Coconut source)
    def __hash__(self):  #29 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #29 (line in Coconut source)
    if not TYPE_CHECKING:  #29 (line in Coconut source)
        value: _coconut_typevar_A_0  #29 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #29 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #29 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #29 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #29 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #29 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #29 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (value,) = _coconut.data_field_getters(1)  #29 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #29 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('value',))  #29 (line in Coconut source)
if TYPE_CHECKING:  #30 (line in Coconut source)
    class _coconut_data_tuple__FromWordN(_coconut.typing.Tuple['Precision', '_coconut.typing.Callable[[WordN], _coconut_typevar_A_0]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_0]):  #30 (line in Coconut source)
        pass  #30 (line in Coconut source)
    class _coconut_data_fields__FromWordN(_coconut_type_first_Range, _coconut_data_tuple__FromWordN[_coconut_typevar_A_0], _coconut.typing.Generic[_coconut_typevar_A_0]):  #30 (line in Coconut source)
        __match_args__ = ('precision', 'func')  #30 (line in Coconut source)
        def __new__(cls, precision: 'Precision', func: '_coconut.typing.Callable[[WordN], _coconut_typevar_A_0]'):  #30 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #30 (line in Coconut source)
        @_coconut.property  #30 (line in Coconut source)
        def precision(self) -> 'Precision':  #30 (line in Coconut source)
            raise _coconut.NotImplementedError()  #30 (line in Coconut source)
        @_coconut.property  #30 (line in Coconut source)
        def func(self) -> '_coconut.typing.Callable[[WordN], _coconut_typevar_A_0]':  #30 (line in Coconut source)
            raise _coconut.NotImplementedError()  #30 (line in Coconut source)
else:  #30 (line in Coconut source)
    class _coconut_data_fields__FromWordN(_coconut.NamedTuple("_FromWordN", [("precision", 'Precision'), ("func", '_coconut.typing.Callable[[WordN], _coconut_typevar_A_0]')]), _coconut.typing.Generic[_coconut_typevar_A_0]):  #30 (line in Coconut source)
        __slots__ = ()  #30 (line in Coconut source)
class _FromWordN(_coconut_union_Range[_coconut_typevar_A_0], _coconut_data_fields__FromWordN[_coconut_typevar_A_0], _coconut.union_variant):  #30 (line in Coconut source)
    __slots__ = ()  #30 (line in Coconut source)
    _coconut_is_data = True  #30 (line in Coconut source)
    __match_args__ = ('precision', 'func')  #30 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #30 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #30 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #30 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #30 (line in Coconut source)
    def __eq__(self, other):  #30 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #30 (line in Coconut source)
    def __hash__(self):  #30 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #30 (line in Coconut source)
    if not TYPE_CHECKING:  #30 (line in Coconut source)
        precision: Precision  #30 (line in Coconut source)
        func: _coconut.typing.Callable[[WordN], _coconut_typevar_A_0]  #30 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #30 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #30 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #30 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #30 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #30 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #30 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (precision, func,) = _coconut.data_field_getters(2)  #30 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #30 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('precision', 'func'))  #30 (line in Coconut source)
if TYPE_CHECKING:  #31 (line in Coconut source)
    class _coconut_data_tuple__Smallest(_coconut.typing.Tuple['_coconut.typing.Sequence[Range[(_coconut.typing.Tuple[_coconut_typevar_A_0, T.Any])]]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_0]):  #31 (line in Coconut source)
        pass  #31 (line in Coconut source)
    class _coconut_data_fields__Smallest(_coconut_type_first_Range, _coconut_data_tuple__Smallest[_coconut_typevar_A_0], _coconut.typing.Generic[_coconut_typevar_A_0]):  #31 (line in Coconut source)
        __match_args__ = ('ranges',)  #31 (line in Coconut source)
        def __new__(cls, ranges: '_coconut.typing.Sequence[Range[(_coconut.typing.Tuple[_coconut_typevar_A_0, T.Any])]]'):  #31 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #31 (line in Coconut source)
        @_coconut.property  #31 (line in Coconut source)
        def ranges(self) -> '_coconut.typing.Sequence[Range[(_coconut.typing.Tuple[_coconut_typevar_A_0, T.Any])]]':  #31 (line in Coconut source)
            raise _coconut.NotImplementedError()  #31 (line in Coconut source)
else:  #31 (line in Coconut source)
    class _coconut_data_fields__Smallest(_coconut.NamedTuple("_Smallest", [("ranges", '_coconut.typing.Sequence[Range[(_coconut.typing.Tuple[_coconut_typevar_A_0, T.Any])]]')]), _coconut.typing.Generic[_coconut_typevar_A_0]):  #31 (line in Coconut source)
        __slots__ = ()  #31 (line in Coconut source)
class _Smallest(_coconut_union_Range[_coconut_typevar_A_0], _coconut_data_fields__Smallest[_coconut_typevar_A_0], _coconut.union_variant):  #31 (line in Coconut source)
    __slots__ = ()  #31 (line in Coconut source)
    _coconut_is_data = True  #31 (line in Coconut source)
    __match_args__ = ('ranges',)  #31 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #31 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #31 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #31 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #31 (line in Coconut source)
    def __eq__(self, other):  #31 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #31 (line in Coconut source)
    def __hash__(self):  #31 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #31 (line in Coconut source)
    if not TYPE_CHECKING:  #31 (line in Coconut source)
        ranges: _coconut.typing.Sequence[Range[(_coconut.typing.Tuple[_coconut_typevar_A_0, T.Any])]]  #31 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #31 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #31 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #31 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #31 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #31 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #31 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (ranges,) = _coconut.data_field_getters(1)  #31 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #31 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('ranges',))  #31 (line in Coconut source)
if TYPE_CHECKING:  #25 (line in Coconut source)
    _coconut_never_type_Range: _coconut.typing.TypeAlias = _coconut.Annotated[_coconut.typing.NoReturn, _coconut.type_first['_coconut.typing.Tuple[_coconut_data_tuple__Constant[_coconut.typing.Any], _coconut_data_tuple__FromWordN[_coconut.typing.Any], _coconut_data_tuple__Smallest[_coconut.typing.Any]]']]  # pyright: ignore[reportMissingTypeArgument]  #25 (line in Coconut source)
    Range: _coconut.typing.TypeAlias = _coconut.typing.Union[_coconut_never_type_Range, _Constant[_coconut_typevar_A_0], _FromWordN[_coconut_typevar_A_0], _Smallest[_coconut_typevar_A_0]]  #25 (line in Coconut source)
else:  #25 (line in Coconut source)
    _coconut_union_Range.__union_variants__ = (_Constant, _FromWordN, _Smallest)  #25 (line in Coconut source)
    _coconut_union_Range.__union__ = _coconut_union_Range  #25 (line in Coconut source)
    Range = _coconut_union_Range  #25 (line in Coconut source)

if TYPE_CHECKING:  #36 (line in Coconut source)
    def _over(func: _coconut.typing.Callable[[T.Any], T.Any], r: Range[T.Any]) -> Range[T.Any]:  #36 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_0() -> None:  #36 (line in Coconut source)
            if _coconut.isinstance(r, _Constant) or _coconut.isinstance(r, _FromWordN) or _coconut.isinstance(r, _Smallest):  #36 (line in Coconut source)
                pass  #36 (line in Coconut source)
            else:  #36 (line in Coconut source)
                _coconut.match_must_be_total(r)  #36 (line in Coconut source)
        if _coconut.isinstance(r, _Constant):  #38 (line in Coconut source)
            _coconut_case_x_0 = r.value  #38 (line in Coconut source)
            return _Constant(func(_coconut_case_x_0))  #38 (line in Coconut source)
        if _coconut.isinstance(r, _FromWordN):  #39 (line in Coconut source)
            p = r.precision  #39 (line in Coconut source)
            from_word = r.func  #39 (line in Coconut source)
            return _FromWordN(p, _coconut_base_compose(from_word, (func, 0, False)))  #39 (line in Coconut source)
        if _coconut.isinstance(r, _Smallest):  #41 (line in Coconut source)
            ranges = r.ranges  #40 (line in Coconut source)
            def _coconut_lambda_builder_0(_coconut_lambda_locals_0, _coconut_lambda_refs_0):  #40 (line in Coconut source)
                if TYPE_CHECKING:  #40 (line in Coconut source)
                    r = _coconut.typing.cast(_coconut.typing.Any, None)  #41 (line in Coconut source)
                else:  #40 (line in Coconut source)
                    try: r = _coconut_lambda_locals_0['r'] if 'r' in _coconut_lambda_locals_0 else _coconut_lambda_refs_0()[0]()  #40 (line in Coconut source)
                    except _coconut.NameError: pass  #40 (line in Coconut source)
                if TYPE_CHECKING:  #40 (line in Coconut source)
                    _coconut_lambda_0 = (lambda _coconut_lambda_arg_0: ([((func(x), b)) for [x, b] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #41 (line in Coconut source)
                else:  #40 (line in Coconut source)
                    @_coconut_match_params('1 _coconut_match_arg_0')  #40 (line in Coconut source)
                    def _coconut_lambda_0(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #40 (line in Coconut source)
                        if TYPE_CHECKING:  #40 (line in Coconut source)
                            _coconut_match_set_name_x = _coconut.unmatched  #40 (line in Coconut source)
                            _coconut_match_set_name_b = _coconut.unmatched  #40 (line in Coconut source)
                            x = _coconut.unmatched  #41 (line in Coconut source)
                            b = _coconut.unmatched  #41 (line in Coconut source)
                        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #41 (line in Coconut source)

                        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #40 (line in Coconut source)
                        if not (_coconut_match_args_len == 1):  #40 (line in Coconut source)
                            raise _coconut_FunctionMatchError('def ((x, b))', _coconut_match_args, _coconut_match_kwargs)  #40 (line in Coconut source)
                        _coconut_match_temp_0 = _coconut_match_args[0]  #40 (line in Coconut source)
                        if not (((_coconut.isinstance(_coconut_match_temp_0, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_0, _coconut.list) or _coconut.isinstance(_coconut_match_temp_0, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_0, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_0) == 2)):  #40 (line in Coconut source)
                            raise _coconut_FunctionMatchError('def ((x, b))', _coconut_match_args, _coconut_match_kwargs)  #40 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_0[0]  #40 (line in Coconut source)
                        _coconut_match_set_name_b = _coconut_match_temp_0[1]  #40 (line in Coconut source)
                        if _coconut_match_kwargs:  #40 (line in Coconut source)
                            raise _coconut_FunctionMatchError('def ((x, b))', _coconut_match_args, _coconut_match_kwargs)  #40 (line in Coconut source)
                        x = _coconut_match_set_name_x  #40 (line in Coconut source)
                        b = _coconut_match_set_name_b  #40 (line in Coconut source)
                        if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_0, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_0, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_0, _coconut.str_like_types)):  #40 (line in Coconut source)
                            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def ((x, b))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #40 (line in Coconut source)
                        return (func(x), b)  #41 (line in Coconut source)

                return _coconut_lambda_0  #40 (line in Coconut source)
            return _Smallest(  #40 (line in Coconut source)
                [_over((((lambda _coconut_lambda_arg_0: ([((func(x), b)) for [x, b] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_builder_0(_coconut.locals(), TYPE_CHECKING or (lambda: (lambda: r, ))))), r) for r in ranges])  #41 (line in Coconut source)


        # Primitive constructors:


        raise _coconut.NotImplementedError  #36 (line in Coconut source)
else:  #36 (line in Coconut source)
    @_coconut_match_params('2 func, r', {"func": '_coconut.typing.Callable[[T.Any], T.Any]', "r": 'Range[T.Any]', "return": 'Range[T.Any]'})  #36 (line in Coconut source)
    def _over(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #36 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #36 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #36 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #36 (line in Coconut source)
        if not _coconut_match_check_0:  #38 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("func" not in _coconut_match_kwargs):  #38 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_match_args[0]  #38 (line in Coconut source)
                _coconut_match_temp_1 = _coconut_match_args[1]  #38 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_1, _Constant):  #38 (line in Coconut source)
                    _coconut_match_temp_2 = _coconut_match_temp_1 if _coconut_type(_coconut_match_temp_1) is _Constant and _coconut.len(_coconut_match_temp_1) == 1 else _coconut_match_data_fields(_coconut_match_temp_1, _Constant, '_Constant', 1)  #38 (line in Coconut source)
                    if _coconut_match_temp_2 is not None:  #38 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_2[0]  #38 (line in Coconut source)
                        if not _coconut_match_kwargs:  #38 (line in Coconut source)
                            _coconut_match_check_0 = True  #38 (line in Coconut source)
            if _coconut_match_check_0:  #38 (line in Coconut source)
                func = _coconut_match_set_name_func  #38 (line in Coconut source)
                x = _coconut_match_set_name_x  #38 (line in Coconut source)

                return _Constant(func(x))  #38 (line in Coconut source)

        if not _coconut_match_check_0:  #39 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("func" not in _coconut_match_kwargs):  #39 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_match_args[0]  #39 (line in Coconut source)
                _coconut_match_temp_3 = _coconut_match_args[1]  #39 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_3, _FromWordN):  #39 (line in Coconut source)
                    _coconut_match_temp_4 = _coconut_match_temp_3 if _coconut_type(_coconut_match_temp_3) is _FromWordN and _coconut.len(_coconut_match_temp_3) == 2 else _coconut_match_data_fields(_coconut_match_temp_3, _FromWordN, '_FromWordN', 2)  #39 (line in Coconut source)
                    if _coconut_match_temp_4 is not None:  #39 (line in Coconut source)
                        _coconut_match_set_name_p = _coconut_match_temp_4[0]  #39 (line in Coconut source)
                        _coconut_match_set_name_from_word = _coconut_match_temp_4[1]  #39 (line in Coconut source)
                        if not _coconut_match_kwargs:  #39 (line in Coconut source)
                            _coconut_match_check_0 = True  #39 (line in Coconut source)
            if _coconut_match_check_0:  #39 (line in Coconut source)
                func = _coconut_match_set_name_func  #39 (line in Coconut source)
                p = _coconut_match_set_name_p  #39 (line in Coconut source)
                from_word = _coconut_match_set_name_from_word  #39 (line in Coconut source)

                return _FromWordN(p, _coconut_base_compose(from_word, (func, 0, False)))  #39 (line in Coconut source)

        if not _coconut_match_check_0:  #40 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("func" not in _coconut_match_kwargs):  #40 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_match_args[0]  #40 (line in Coconut source)
                _coconut_match_temp_5 = _coconut_match_args[1]  #40 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_5, _Smallest):  #40 (line in Coconut source)
                    _coconut_match_temp_6 = _coconut_match_temp_5 if _coconut_type(_coconut_match_temp_5) is _Smallest and _coconut.len(_coconut_match_temp_5) == 1 else _coconut_match_data_fields(_coconut_match_temp_5, _Smallest, '_Smallest', 1)  #40 (line in Coconut source)
                    if _coconut_match_temp_6 is not None:  #40 (line in Coconut source)
                        _coconut_match_set_name_ranges = _coconut_match_temp_6[0]  #40 (line in Coconut source)
                        if not _coconut_match_kwargs:  #40 (line in Coconut source)
                            _coconut_match_check_0 = True  #40 (line in Coconut source)
            if _coconut_match_check_0:  #40 (line in Coconut source)
                func = _coconut_match_set_name_func  #40 (line in Coconut source)
                ranges = _coconut_match_set_name_ranges  #40 (line in Coconut source)

                def _coconut_lambda_builder_0(_coconut_lambda_locals_0, _coconut_lambda_refs_0):  #40 (line in Coconut source)
                    if TYPE_CHECKING:  #40 (line in Coconut source)
                        r = _coconut.typing.cast(_coconut.typing.Any, None)  #41 (line in Coconut source)
                    else:  #40 (line in Coconut source)
                        try: r = _coconut_lambda_locals_0['r'] if 'r' in _coconut_lambda_locals_0 else _coconut_lambda_refs_0()[0]()  #40 (line in Coconut source)
                        except _coconut.NameError: pass  #40 (line in Coconut source)
                    if TYPE_CHECKING:  #40 (line in Coconut source)
                        _coconut_lambda_0 = (lambda _coconut_lambda_arg_0: ([((func(x), b)) for [x, b] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #41 (line in Coconut source)
                    else:  #40 (line in Coconut source)
                        @_coconut_match_params('1 _coconut_match_arg_0')  #40 (line in Coconut source)
                        def _coconut_lambda_0(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #40 (line in Coconut source)
                            if TYPE_CHECKING:  #40 (line in Coconut source)
                                _coconut_match_set_name_x = _coconut.unmatched  #40 (line in Coconut source)
                                _coconut_match_set_name_b = _coconut.unmatched  #40 (line in Coconut source)
                                x = _coconut.unmatched  #41 (line in Coconut source)
                                b = _coconut.unmatched  #41 (line in Coconut source)
                            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #41 (line in Coconut source)

                            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #40 (line in Coconut source)
                            if not (_coconut_match_args_len == 1):  #40 (line in Coconut source)
                                raise _coconut_FunctionMatchError('def ((x, b))', _coconut_match_args, _coconut_match_kwargs)  #40 (line in Coconut source)
                            _coconut_match_temp_0 = _coconut_match_args[0]  #40 (line in Coconut source)
                            if not (((_coconut.isinstance(_coconut_match_temp_0, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_0, _coconut.list) or _coconut.isinstance(_coconut_match_temp_0, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_0, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_0) == 2)):  #40 (line in Coconut source)
                                raise _coconut_FunctionMatchError('def ((x, b))', _coconut_match_args, _coconut_match_kwargs)  #40 (line in Coconut source)
                            _coconut_match_set_name_x = _coconut_match_temp_0[0]  #40 (line in Coconut source)
                            _coconut_match_set_name_b = _coconut_match_temp_0[1]  #40 (line in Coconut source)
                            if _coconut_match_kwargs:  #40 (line in Coconut source)
                                raise _coconut_FunctionMatchError('def ((x, b))', _coconut_match_args, _coconut_match_kwargs)  #40 (line in Coconut source)
                            x = _coconut_match_set_name_x  #40 (line in Coconut source)
                            b = _coconut_match_set_name_b  #40 (line in Coconut source)
                            if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_0, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_0, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_0, _coconut.str_like_types)):  #40 (line in Coconut source)
                                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def ((x, b))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #40 (line in Coconut source)
                            return (func(x), b)  #41 (line in Coconut source)

                    return _coconut_lambda_0  #40 (line in Coconut source)
                return _Smallest(  #40 (line in Coconut source)
                    [_over((((lambda _coconut_lambda_arg_0: ([((func(x), b)) for [x, b] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_builder_0(_coconut.locals(), TYPE_CHECKING or (lambda: (lambda: r, ))))), r) for r in ranges])  #41 (line in Coconut source)






        if _coconut_match_check_0 is False:  #36 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _over', _coconut_match_args, _coconut_match_kwargs)  #36 (line in Coconut source)




_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #48 (line in Coconut source)

def constant(x: _coconut_typevar_A_1) -> Range[_coconut_typevar_A_1]:  #48 (line in Coconut source)
    """
    constant :: a -> Range a
    """  #51 (line in Coconut source)
    return _Constant(x)  #52 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(constant)  #48 (line in Coconut source)


_coconut_typevar_A_2 = _coconut.typing.TypeVar("_coconut_typevar_A_2", infer_variance=True)  #55 (line in Coconut source)

def fromProperFraction(p: Precision, func: _coconut.typing.Callable[[ProperFraction], _coconut_typevar_A_2]) -> Range[_coconut_typevar_A_2]:  #55 (line in Coconut source)
    """
    fromProperFraction :: Precision -> (ProperFraction -> a) -> Range a
    -- func has to only ever increase, or only ever decrease
    """  #59 (line in Coconut source)
    return _FromWordN(p, _coconut_base_compose(toProperFraction, (func, 0, False)))  #60 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fromProperFraction)  #55 (line in Coconut source)


if TYPE_CHECKING:  #63 (line in Coconut source)
    def towards(o: T.Any, ranges: _coconut.typing.Sequence[Range[T.Any]]) -> Range[T.Any]:  #63 (line in Coconut source)
        """
    towards :: (Ord a, Num a) => a -> [Range a] -> Range a
    -- a value from each of the ranges, all of which the origin o has to be in,
    --  of which the one nearest to o is chosen
    """  #63 (line in Coconut source)

        _coconut.must_not_be_text(_coconut.matched_text((ranges,)))  #70 (line in Coconut source)
        if _coconut.isinstance(ranges, _coconut.abc.Sequence) and not _coconut.isinstance(ranges, (_coconut.str, _coconut.bytes)) and _coconut.len(ranges) == 0:  #70 (line in Coconut source)
            return _Constant(o)  #70 (line in Coconut source)
        return _Smallest([_over(lambda x: (x, abs(x - o)), r) for r in ranges])  #71 (line in Coconut source)


# Constructing ranges:


else:  #63 (line in Coconut source)
    @_coconut_match_params('0 o, ranges', {"o": 'T.Any', "ranges": '_coconut.typing.Sequence[Range[T.Any]]', "return": 'Range[T.Any]'})  #63 (line in Coconut source)
    def towards(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #63 (line in Coconut source)
        """
    towards :: (Ord a, Num a) => a -> [Range a] -> Range a
    -- a value from each of the ranges, all of which the origin o has to be in,
    --  of which the one nearest to o is chosen
    """  #63 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #63 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #63 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #63 (line in Coconut source)
        if not _coconut_match_check_1:  #70 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("o" not in _coconut_match_kwargs):  #70 (line in Coconut source)
                _coconut_match_set_name_o = _coconut_match_args[0]  #70 (line in Coconut source)
                _coconut_match_temp_7 = _coconut_match_args[1]  #70 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_7, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_7, _coconut.list) or _coconut.isinstance(_coconut_match_temp_7, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_7, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_7) == 0):  #70 (line in Coconut source)
                    if not _coconut_match_kwargs:  #70 (line in Coconut source)
                        _coconut_match_check_1 = True  #70 (line in Coconut source)
            if _coconut_match_check_1:  #70 (line in Coconut source)
                o = _coconut_match_set_name_o  #70 (line in Coconut source)
                if _coconut_match_check_1 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_7, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_7, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_7, _coconut.str_like_types)):  #70 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case(o, [])\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #70 (line in Coconut source)

                return _Constant(o)  #70 (line in Coconut source)

        if not _coconut_match_check_1:  #71 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("o" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("ranges" in _coconut_match_kwargs)):  #71 (line in Coconut source)
                _coconut_match_temp_8 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("o")  #71 (line in Coconut source)
                _coconut_match_temp_9 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("ranges")  #71 (line in Coconut source)
                _coconut_match_set_name_o = _coconut_match_temp_8  #71 (line in Coconut source)
                _coconut_match_set_name_ranges = _coconut_match_temp_9  #71 (line in Coconut source)
                if not _coconut_match_kwargs:  #71 (line in Coconut source)
                    _coconut_match_check_1 = True  #71 (line in Coconut source)
            if _coconut_match_check_1:  #71 (line in Coconut source)
                o = _coconut_match_set_name_o  #71 (line in Coconut source)
                ranges = _coconut_match_set_name_ranges  #71 (line in Coconut source)

                return _Smallest([_over(lambda x: (x, abs(x - o)), r) for r in ranges])  #71 (line in Coconut source)






        if _coconut_match_check_1 is False:  #63 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def towards', _coconut_match_args, _coconut_match_kwargs)  #63 (line in Coconut source)




_coconut_typevar_A_3 = _coconut.typing.TypeVar("_coconut_typevar_A_3", bound='int', infer_variance=True)  #77 (line in Coconut source)

def uniform(tp: type[_coconut_typevar_A_3]) -> Range[_coconut_typevar_A_3]:  #77 (line in Coconut source)
    """
    uniform :: (Integral a, FiniteBits a, Bounded a) => Range a
    -- any number of a type from Data.Int or Data.Word (or for int, any of
    --  Haskell's Ints), shrinking towards 0
    """  #82 (line in Coconut source)
    _coconut_where_make_0: T.Any = tp  #87 (line in Coconut source)
    _coconut_where_lowest_0, _coconut_where_highest_0 = int(minBound(tp)), int(maxBound(tp))  #88 (line in Coconut source)


    return _FromWordN(  #83 (line in Coconut source)
        (_coconut_where_highest_0 - _coconut_where_lowest_0).bit_length(),  #84 (line in Coconut source)
        lambda x: _coconut_where_make_0(x.word if x.word <= _coconut_where_highest_0 else _coconut_where_highest_0 - x.word))  #85 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(uniform)  #77 (line in Coconut source)


def _maker(x: T.Any) -> _coconut.typing.Callable[[int], T.Any]:  #91 (line in Coconut source)
    """What makes a number the type that x has."""  #92 (line in Coconut source)
    return type(x) if (isinstance)(x, FixedInt) else ident  #93 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_maker)  #91 (line in Coconut source)


_coconut_typevar_A_4 = _coconut.typing.TypeVar("_coconut_typevar_A_4", bound='int', infer_variance=True)  #96 (line in Coconut source)

def inclusive(bounds: (_coconut.typing.Tuple[_coconut_typevar_A_4, _coconut_typevar_A_4])) -> Range[_coconut_typevar_A_4]:  #96 (line in Coconut source)
    """
    inclusive :: (Integral a, FiniteBits a) => (a, a) -> Range a
    -- any number from one of the bounds to the other, both included, which
    --  shrinks towards the first (which can be the larger one)
    """  #101 (line in Coconut source)
    _coconut_where_x_0, _coconut_where_y_0 = int(bounds[0]), int(bounds[1])  #105 (line in Coconut source)
    _coconut_where_gap_0 = abs(_coconut_where_y_0 - _coconut_where_x_0)  #106 (line in Coconut source)
    _coconut_where_sign_0 = 1 if _coconut_where_x_0 < _coconut_where_y_0 else -1  #107 (line in Coconut source)
    _coconut_where_p_0 = _precision(_coconut_where_gap_0)  #108 (line in Coconut source)
    _coconut_where_make_1: T.Any = _maker(bounds[0])  #109 (line in Coconut source)


    return _Constant(bounds[0]) if _coconut_where_gap_0 == 0 else _FromWordN(  #102 (line in Coconut source)
        _coconut_where_p_0, lambda w: _coconut_where_make_1(_coconut_where_x_0 + _coconut_where_sign_0 * (w.word * (_coconut_where_gap_0 + 1) >> _coconut_where_p_0)))  #103 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(inclusive)  #96 (line in Coconut source)


_coconut_typevar_A_5 = _coconut.typing.TypeVar("_coconut_typevar_A_5", infer_variance=True)  #112 (line in Coconut source)

@_coconut_tco  #116 (line in Coconut source)
def enum(bounds: (_coconut.typing.Tuple[_coconut_typevar_A_5, _coconut_typevar_A_5])) -> Range[_coconut_typevar_A_5]:  #112 (line in Coconut source)
    """
    enum :: Enum a => (a, a) -> Range a
    -- inclusive, for types of things that aren't numbers, such as characters
    """  #116 (line in Coconut source)
    _coconut_where_x_1, _coconut_where_y_1 = bounds  #118 (line in Coconut source)


    return _coconut_tail_call_of(inclusive((fromEnum(_coconut_where_x_1), fromEnum(_coconut_where_y_1))).__fmap__)(_coconut_complex_partial(toEnum, {1: type(_coconut_where_x_1)}, 2, ()))  #117 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(enum)  #112 (line in Coconut source)


_coconut_typevar_A_6 = _coconut.typing.TypeVar("_coconut_typevar_A_6", bound='int', infer_variance=True)  #121 (line in Coconut source)

@_coconut_tco  #127 (line in Coconut source)
def withOrigin(bounds: (_coconut.typing.Tuple[_coconut_typevar_A_6, _coconut_typevar_A_6]), o: _coconut_typevar_A_6) -> Range[_coconut_typevar_A_6]:  #121 (line in Coconut source)
    """
    withOrigin :: (Integral a, FiniteBits a) => (a, a) -> a -> Range a
    -- shrinks towards o, which has to be within the bounds. If it's between
    --  them, numbers near it are more likely, and if two are as near to it, the
    --  one on the side of the second bound.
    """  #127 (line in Coconut source)
    _coconut_where_x_2, _coconut_where_y_2 = bounds  #135 (line in Coconut source)


    if not (_coconut_where_x_2 <= o <= _coconut_where_y_2 or _coconut_where_y_2 <= o <= _coconut_where_x_2):  #129 (line in Coconut source)
        return _coconut_tail_call_of(error)("withOrigin: origin not within bounds")  #129 (line in Coconut source)
    if o == _coconut_where_x_2:  #133 (line in Coconut source)
        return _coconut_tail_call_of(inclusive)((_coconut_where_x_2, _coconut_where_y_2))  #133 (line in Coconut source)
    if o == _coconut_where_y_2:  #133 (line in Coconut source)
        return _coconut_tail_call_of(inclusive)((_coconut_where_y_2, _coconut_where_x_2))  #133 (line in Coconut source)
    return _coconut_tail_call_of(towards)(o, [inclusive((o, _coconut_where_y_2)), inclusive((o, _coconut_where_x_2))])  #133 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(withOrigin)  #121 (line in Coconut source)


_coconut_typevar_A_7 = _coconut.typing.TypeVar("_coconut_typevar_A_7", bound='int', infer_variance=True)  #138 (line in Coconut source)

@_coconut_tco  #145 (line in Coconut source)
def skewedBy(s: float, bounds: (_coconut.typing.Tuple[_coconut_typevar_A_7, _coconut_typevar_A_7])) -> Range[_coconut_typevar_A_7]:  #138 (line in Coconut source)
    """
    skewedBy :: (FiniteBits a, Integral a) => Double -> (a, a) -> Range a
    -- inclusive(bounds), where for s > 0, numbers nearer to the first bound
    --  are more likely (for s = 1, 60% are from the nearest 20% of the range),
    --  and for s < 0, those nearer to the second one. It shrinks towards the
    --  first either way. Not all of the numbers in a large range can be made.
    """  #145 (line in Coconut source)
    _coconut_where_x_3, _coconut_where_y_3 = int(bounds[0]), int(bounds[1])  #152 (line in Coconut source)
    _coconut_where_gap_1 = abs(_coconut_where_y_3 - _coconut_where_x_3)  #153 (line in Coconut source)
    _coconut_where_sign_1 = 1 if _coconut_where_x_3 < _coconut_where_y_3 else -1  #154 (line in Coconut source)
    _coconut_where_make_2: T.Any = _maker(bounds[0])  #155 (line in Coconut source)


    if s == 0 or _coconut_where_gap_1 == 0:  #146 (line in Coconut source)
        return _coconut_tail_call_of(inclusive)(bounds)  #146 (line in Coconut source)
    return _FromWordN(  #146 (line in Coconut source)
        _precision(_coconut_where_gap_1),  #147 (line in Coconut source)
        lambda w: _coconut_where_make_2(_coconut_where_x_3 + _coconut_where_sign_1 * min(  #148 (line in Coconut source)
            _coconut_where_gap_1, _math.floor(_skew(s, toProperFraction(w).getProperFraction) * (_coconut_where_gap_1 + 1)))))  #149 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(skewedBy)  #138 (line in Coconut source)


def _skew(s: float, f: float) -> float:  #158 (line in Coconut source)
    """A point on part of a circle, or of what it is for another exponent than 2."""  #159 (line in Coconut source)
    _coconut_where_n_0 = abs(s) + 1  #161 (line in Coconut source)


    return 1 - (1 - f**_coconut_where_n_0)**(1 / _coconut_where_n_0) if s > 0 else (1 - (1 - f)**_coconut_where_n_0)**(1 / _coconut_where_n_0)  #160 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_skew)  #158 (line in Coconut source)


def _precision(gap: int) -> Precision:  #164 (line in Coconut source)
    """
    How many bits it takes to choose a number in a range. At least 7, so that
    each number in a small one is about as likely.
    """  #168 (line in Coconut source)
    return min(64, max(7, gap.bit_length()))  #169 (line in Coconut source)


# Queries:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_precision)  #164 (line in Coconut source)


_coconut_typevar_A_8 = _coconut.typing.TypeVar("_coconut_typevar_A_8", infer_variance=True)  #175 (line in Coconut source)

@_coconut_tco  #179 (line in Coconut source)
def origin(r: Range[_coconut_typevar_A_8]) -> _coconut_typevar_A_8:  #175 (line in Coconut source)
    """
    origin :: Range a -> a
    -- what it shrinks towards
    """  #179 (line in Coconut source)
    _coconut_case_match_to_0 = r  #180 (line in Coconut source)
    _coconut_case_match_check_0 = False  # type: _coconut.bool  #181 (line in Coconut source)
    if TYPE_CHECKING:  #181 (line in Coconut source)
        _coconut_case_match_to_0_orig = _coconut_case_match_to_0  #181 (line in Coconut source)
        _coconut_match_set_name_x = _coconut.unmatched  #181 (line in Coconut source)
        x = _coconut.unmatched  #181 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_0, _Constant):  #181 (line in Coconut source)
        _coconut_match_temp_10 = _coconut_case_match_to_0 if _coconut_type(_coconut_case_match_to_0) is _Constant and _coconut.len(_coconut_case_match_to_0) == 1 else _coconut_match_data_fields(_coconut_case_match_to_0, _Constant, '_Constant', 1)  #181 (line in Coconut source)
        if _coconut_match_temp_10 is not None:  #181 (line in Coconut source)
            _coconut_match_set_name_x = _coconut_match_temp_10[0]  #181 (line in Coconut source)
            _coconut_case_match_check_0 = True  #181 (line in Coconut source)
    if _coconut_case_match_check_0:  #181 (line in Coconut source)
        x = _coconut_match_set_name_x  #181 (line in Coconut source)
    if _coconut_case_match_check_0 is True:  #181 (line in Coconut source)
        return x  #182 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #183 (line in Coconut source)
        if TYPE_CHECKING:  #183 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #183 (line in Coconut source)
            _coconut_match_set_name_p = _coconut.unmatched  #183 (line in Coconut source)
            _coconut_match_set_name_func = _coconut.unmatched  #183 (line in Coconut source)
            p = _coconut.unmatched  #183 (line in Coconut source)
            func = _coconut.unmatched  #183 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_0, _FromWordN):  #183 (line in Coconut source)
            _coconut_match_temp_11 = _coconut_case_match_to_0 if _coconut_type(_coconut_case_match_to_0) is _FromWordN and _coconut.len(_coconut_case_match_to_0) == 2 else _coconut_match_data_fields(_coconut_case_match_to_0, _FromWordN, '_FromWordN', 2)  #183 (line in Coconut source)
            if _coconut_match_temp_11 is not None:  #183 (line in Coconut source)
                _coconut_match_set_name_p = _coconut_match_temp_11[0]  #183 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_match_temp_11[1]  #183 (line in Coconut source)
                _coconut_case_match_check_0 = True  #183 (line in Coconut source)
        if _coconut_case_match_check_0:  #183 (line in Coconut source)
            p = _coconut_match_set_name_p  #183 (line in Coconut source)
            func = _coconut_match_set_name_func  #183 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #183 (line in Coconut source)
            return _coconut_tail_call_of(func)(zero(p))  #184 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #185 (line in Coconut source)
        if TYPE_CHECKING:  #185 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #185 (line in Coconut source)
            _coconut_match_set_name_ranges = _coconut.unmatched  #185 (line in Coconut source)
            ranges = _coconut.unmatched  #185 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_0, _Smallest):  #185 (line in Coconut source)
            _coconut_match_temp_12 = _coconut_case_match_to_0 if _coconut_type(_coconut_case_match_to_0) is _Smallest and _coconut.len(_coconut_case_match_to_0) == 1 else _coconut_match_data_fields(_coconut_case_match_to_0, _Smallest, '_Smallest', 1)  #185 (line in Coconut source)
            if _coconut_match_temp_12 is not None:  #185 (line in Coconut source)
                _coconut_match_set_name_ranges = _coconut_match_temp_12[0]  #185 (line in Coconut source)
                _coconut_case_match_check_0 = True  #185 (line in Coconut source)
        if _coconut_case_match_check_0:  #185 (line in Coconut source)
            ranges = _coconut_match_set_name_ranges  #185 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #185 (line in Coconut source)
            return _coconut_tail_call_of(_nearest)([origin(x) for x in ranges])  #186 (line in Coconut source)


    if _coconut_case_match_check_0 is False:  #180 (line in Coconut source)
        if TYPE_CHECKING:  #180 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #180 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_0, _Constant) or _coconut.isinstance(_coconut_case_match_to_0, _FromWordN) or _coconut.isinstance(_coconut_case_match_to_0, _Smallest):  #180 (line in Coconut source)
                _coconut.match_already_handled()  #180 (line in Coconut source)
            else:  #180 (line in Coconut source)
                _coconut.match_must_be_total(_coconut_case_match_to_0)  #180 (line in Coconut source)
                _coconut.match_unhandled(_coconut_case_match_to_0)  #180 (line in Coconut source)
            assert not _coconut.isinstance(r, (_Constant, _FromWordN, _Smallest))  #180 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(origin)  #175 (line in Coconut source)


def _nearest(xs: _coconut.typing.Iterable[(_coconut.typing.Tuple[T.Any, T.Any])]) -> T.Any:  #189 (line in Coconut source)
    return min(xs, key=_coconut.operator.itemgetter((1)))[0]  #189 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_nearest)  #189 (line in Coconut source)


_coconut_typevar_A_9 = _coconut.typing.TypeVar("_coconut_typevar_A_9", infer_variance=True)  #192 (line in Coconut source)

@_coconut_tco  #196 (line in Coconut source)
def eval(genWordN: _coconut.typing.Callable[[Precision], T.Any], r: Range[_coconut_typevar_A_9]) -> T.Any:  #192 (line in Coconut source)
    """
    eval :: Applicative f => (Precision -> f WordN) -> Range a -> f a
    -- a value from the range, given how to get a word of some number of bits
    """  #196 (line in Coconut source)
    _coconut_case_match_to_1 = r  #197 (line in Coconut source)
    _coconut_case_match_check_1 = False  # type: _coconut.bool  #198 (line in Coconut source)
    if TYPE_CHECKING:  #198 (line in Coconut source)
        _coconut_case_match_to_1_orig = _coconut_case_match_to_1  #198 (line in Coconut source)
        _coconut_match_set_name_x = _coconut.unmatched  #198 (line in Coconut source)
        x = _coconut.unmatched  #198 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_1, _Constant):  #198 (line in Coconut source)
        _coconut_match_temp_13 = _coconut_case_match_to_1 if _coconut_type(_coconut_case_match_to_1) is _Constant and _coconut.len(_coconut_case_match_to_1) == 1 else _coconut_match_data_fields(_coconut_case_match_to_1, _Constant, '_Constant', 1)  #198 (line in Coconut source)
        if _coconut_match_temp_13 is not None:  #198 (line in Coconut source)
            _coconut_match_set_name_x = _coconut_match_temp_13[0]  #198 (line in Coconut source)
            _coconut_case_match_check_1 = True  #198 (line in Coconut source)
    if _coconut_case_match_check_1:  #198 (line in Coconut source)
        x = _coconut_match_set_name_x  #198 (line in Coconut source)
    if _coconut_case_match_check_1 is True:  #198 (line in Coconut source)
        return _coconut_tail_call_of(Pure)(x)  #199 (line in Coconut source)
    if _coconut_case_match_check_1 is False:  #200 (line in Coconut source)
        if TYPE_CHECKING:  #200 (line in Coconut source)
            _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #200 (line in Coconut source)
            _coconut_match_set_name_p = _coconut.unmatched  #200 (line in Coconut source)
            _coconut_match_set_name_func = _coconut.unmatched  #200 (line in Coconut source)
            p = _coconut.unmatched  #200 (line in Coconut source)
            func = _coconut.unmatched  #200 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_1, _FromWordN):  #200 (line in Coconut source)
            _coconut_match_temp_14 = _coconut_case_match_to_1 if _coconut_type(_coconut_case_match_to_1) is _FromWordN and _coconut.len(_coconut_case_match_to_1) == 2 else _coconut_match_data_fields(_coconut_case_match_to_1, _FromWordN, '_FromWordN', 2)  #200 (line in Coconut source)
            if _coconut_match_temp_14 is not None:  #200 (line in Coconut source)
                _coconut_match_set_name_p = _coconut_match_temp_14[0]  #200 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_match_temp_14[1]  #200 (line in Coconut source)
                _coconut_case_match_check_1 = True  #200 (line in Coconut source)
        if _coconut_case_match_check_1:  #200 (line in Coconut source)
            p = _coconut_match_set_name_p  #200 (line in Coconut source)
            func = _coconut_match_set_name_func  #200 (line in Coconut source)
        if _coconut_case_match_check_1 is True:  #200 (line in Coconut source)
            return _coconut_tail_call_of((fmap))(func, genWordN(p))  #201 (line in Coconut source)
    if _coconut_case_match_check_1 is False:  #202 (line in Coconut source)
        if TYPE_CHECKING:  #202 (line in Coconut source)
            _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #202 (line in Coconut source)
            _coconut_match_set_name_ranges = _coconut.unmatched  #202 (line in Coconut source)
            ranges = _coconut.unmatched  #202 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_1, _Smallest):  #202 (line in Coconut source)
            _coconut_match_temp_15 = _coconut_case_match_to_1 if _coconut_type(_coconut_case_match_to_1) is _Smallest and _coconut.len(_coconut_case_match_to_1) == 1 else _coconut_match_data_fields(_coconut_case_match_to_1, _Smallest, '_Smallest', 1)  #202 (line in Coconut source)
            if _coconut_match_temp_15 is not None:  #202 (line in Coconut source)
                _coconut_match_set_name_ranges = _coconut_match_temp_15[0]  #202 (line in Coconut source)
                _coconut_case_match_check_1 = True  #202 (line in Coconut source)
        if _coconut_case_match_check_1:  #202 (line in Coconut source)
            ranges = _coconut_match_set_name_ranges  #202 (line in Coconut source)
        if _coconut_case_match_check_1 is True:  #202 (line in Coconut source)
            return _coconut_tail_call_of((fmap))(_nearest, reduce(_coconut_lambda_partial(liftA2, lambda x, y: x + y), [  #203 (line in Coconut source)
                (fmap)((_coconut_comma_op), eval(genWordN, each)) for each in ranges]))  #204 (line in Coconut source)


    if _coconut_case_match_check_1 is False:  #197 (line in Coconut source)
        if TYPE_CHECKING:  #197 (line in Coconut source)
            _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #197 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_1, _Constant) or _coconut.isinstance(_coconut_case_match_to_1, _FromWordN) or _coconut.isinstance(_coconut_case_match_to_1, _Smallest):  #197 (line in Coconut source)
                _coconut.match_already_handled()  #197 (line in Coconut source)
            else:  #197 (line in Coconut source)
                _coconut.match_must_be_total(_coconut_case_match_to_1)  #197 (line in Coconut source)
                _coconut.match_unhandled(_coconut_case_match_to_1)  #197 (line in Coconut source)
            assert not _coconut.isinstance(r, (_Constant, _FromWordN, _Smallest))  #197 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(eval)  #192 (line in Coconut source)


__all__ = [  #208 (line in Coconut source)
    "Range",  #209 (line in Coconut source)
    "uniform",  #210 (line in Coconut source)
    "inclusive",  #211 (line in Coconut source)
    "enum",  #212 (line in Coconut source)
    "withOrigin",  #213 (line in Coconut source)
    "skewedBy",  #214 (line in Coconut source)
    "origin",  #215 (line in Coconut source)
    "constant",  #216 (line in Coconut source)
    "fromProperFraction",  #217 (line in Coconut source)
    "towards",  #218 (line in Coconut source)
    "eval"]  #219 (line in Coconut source)
