#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xcef9c643

# Compiled with Coconut version 3.4.0-post_dev17
# This file was compiled from ../../../prelude-source/Hedgehog/Internal/Report.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Hedgehog.Internal.Report: what a run of a property found, and how it's shown.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
import os as _coconut_os
_coconut_header_info = ('3.4.0-post_dev17', '39', True)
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
from __coconut__ import _coconut_tail_call_of, _coconut_tco, _coconut_async_yield_from, _coconut_async_gen_return, _coconut_returning_async_gen, _namedtuple_of, _coconut, _coconut_Expected, _coconut_MatchError, _coconut_SupportsAdd, _coconut_SupportsMinus, _coconut_SupportsMul, _coconut_SupportsPow, _coconut_SupportsTruediv, _coconut_SupportsFloordiv, _coconut_SupportsMod, _coconut_SupportsAnd, _coconut_SupportsXor, _coconut_SupportsOr, _coconut_SupportsLshift, _coconut_SupportsRshift, _coconut_SupportsMatmul, _coconut_SupportsInv, _coconut_iter_getitem, _coconut_base_compose, _coconut_forward_compose, _coconut_back_compose, _coconut_forward_star_compose, _coconut_back_star_compose, _coconut_forward_dubstar_compose, _coconut_back_dubstar_compose, _coconut_pipe, _coconut_star_pipe, _coconut_dubstar_pipe, _coconut_back_pipe, _coconut_back_star_pipe, _coconut_back_dubstar_pipe, _coconut_none_pipe, _coconut_none_star_pipe, _coconut_none_dubstar_pipe, _coconut_bool_and, _coconut_bool_or, _coconut_none_coalesce, _coconut_minus, _coconut_map, _coconut_partial, _coconut_lambda_partial, _coconut_builtin_partial, _coconut_left_section, _coconut_complex_partial, _coconut_get_function_match_error, _coconut_pattern_calls, _coconut_base_pattern_func, _coconut_addpattern, _coconut_sentinel, _coconut_assert, _coconut_raise, _coconut_mark_as_match, _coconut_mark_new_as_match, _coconut_match_params, _coconut_new_match_params, _coconut_gen_return, _coconut_returning_gen, _coconut_reiterable, _coconut_self_match_types, _coconut_self_match, _coconut_caught, _coconut_except_if, _coconut_is_data_type, _coconut_match_fields, _coconut_match_data_fields, _coconut_tuple_getitem, _coconut_tuple_len, _coconut_all_fields, _coconut_dict_merge, _coconut_exec, _coconut_comma_op, _coconut_chain_op, _coconut_data_reduce, _coconut_arr_concat_op, _coconut_mk_anon_namedtuple, _coconut_mk_dict, _coconut_matmul, _coconut_py_str, _coconut_flatten, _coconut_multiset, _coconut_frozendict, _coconut_back_none_pipe, _coconut_back_none_star_pipe, _coconut_back_none_dubstar_pipe, _coconut_forward_none_compose, _coconut_back_none_compose, _coconut_forward_none_star_compose, _coconut_back_none_star_compose, _coconut_forward_none_dubstar_compose, _coconut_back_none_dubstar_compose, _coconut_call_or_coefficient, _coconut_in, _coconut_not_in, _coconut_attritemgetter, _coconut_if_op, _coconut_CoconutWarning, _coconut_lazy_module, _coconut_lazy_get, _coconut_type, _coconut_assert_msg, _coconut_eager_thunk, _coconut_update, _coconut_updater, _coconut_update_target, _coconut_match_signature, _coconut_implicit_lambda, _coconut_lazy_annotate_def, _coconut_lazy_annotate_namespace, _coconut_type_alias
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



if TYPE_CHECKING:  #5 (line in Coconut source)
    import typing as T  #5 (line in Coconut source)
else:  #5 (line in Coconut source)
    try:  #5 (line in Coconut source)
        T = _coconut.typing  #5 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #5 (line in Coconut source)
        raise _coconut.ImportError(_coconut.str(_coconut_imp_err))  #5 (line in Coconut source)

from prelude.Hedgehog.Internal.Program import Journal  #7 (line in Coconut source)
from prelude.Hedgehog.Internal.Property import Annotation  #8 (line in Coconut source)
from prelude.Hedgehog.Internal.Property import Coverage  #8 (line in Coconut source)
from prelude.Hedgehog.Internal.Property import CoverPercentage  #8 (line in Coconut source)
from prelude.Hedgehog.Internal.Property import Diff  #8 (line in Coconut source)
from prelude.Hedgehog.Internal.Property import Failure  #8 (line in Coconut source)
from prelude.Hedgehog.Internal.Property import Footnote  #8 (line in Coconut source)
from prelude.Hedgehog.Internal.Property import Label  #8 (line in Coconut source)
from prelude.Hedgehog.Internal.Property import PropertyName  #8 (line in Coconut source)
from prelude.Hedgehog.Internal.Property import SkipToShrink  #8 (line in Coconut source)
from prelude.Hedgehog.Internal.Property import coverPercentage  #8 (line in Coconut source)
from prelude.Hedgehog.Internal.Property import coverageFailures  #8 (line in Coconut source)
from prelude.Hedgehog.Internal.Property import labelCovered  #8 (line in Coconut source)
from prelude.Hedgehog.Internal.Property import skipCompress  #8 (line in Coconut source)
from prelude.Hedgehog.Internal.Seed import Seed  #12 (line in Coconut source)
from prelude.Hedgehog.Internal.Show import LineAdded  #13 (line in Coconut source)
from prelude.Hedgehog.Internal.Show import LineDiff  #13 (line in Coconut source)
from prelude.Hedgehog.Internal.Show import LineRemoved  #13 (line in Coconut source)
from prelude.Hedgehog.Internal.Show import LineSame  #13 (line in Coconut source)
from prelude.Hedgehog.Internal.Show import toLineDiff  #13 (line in Coconut source)
from prelude.Hedgehog.Internal.Source import Declaration  #14 (line in Coconut source)
from prelude.Hedgehog.Internal.Source import Span  #14 (line in Coconut source)
from prelude.Hedgehog.Internal.Source import readDeclaration  #14 (line in Coconut source)


# What was found:


class FailureReport(_coconut.typing.NamedTuple("FailureReport", [("failureShrinks", 'int'), ("failureShrinkPath", 'T.Tuple[int, ...]'), ("failureCoverage", '_coconut.typing.Optional[Coverage[int]]'), ("failureAnnotations", 'T.List[Annotation]'), ("failureLocation", '_coconut.typing.Optional[Span]'), ("failureMessage", 'str'), ("failureDiff", '_coconut.typing.Optional[Diff]'), ("failureFootnotes", 'T.List[str]')])):  #20 (line in Coconut source)
    """
    data FailureReport
    -- a failure, after how many shrinks, and what was logged on the way
    """  #33 (line in Coconut source)


    __slots__ = ()  #20 (line in Coconut source)
    _coconut_is_data = True  #20 (line in Coconut source)
    __match_args__ = ('failureShrinks', 'failureShrinkPath', 'failureCoverage', 'failureAnnotations', 'failureLocation', 'failureMessage', 'failureDiff', 'failureFootnotes')  #20 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #20 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #20 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #20 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #20 (line in Coconut source)
    def __eq__(self, other):  #20 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #20 (line in Coconut source)
    def __hash__(self):  #20 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #20 (line in Coconut source)
    if not TYPE_CHECKING:  #20 (line in Coconut source)
        failureShrinks: int  #20 (line in Coconut source)
        failureShrinkPath: T.Tuple[int, ...]  #20 (line in Coconut source)
        failureCoverage: _coconut.typing.Optional[Coverage[int]]  #20 (line in Coconut source)
        failureAnnotations: T.List[Annotation]  #20 (line in Coconut source)
        failureLocation: _coconut.typing.Optional[Span]  #20 (line in Coconut source)
        failureMessage: str  #20 (line in Coconut source)
        failureDiff: _coconut.typing.Optional[Diff]  #20 (line in Coconut source)
        failureFootnotes: T.List[str]  #20 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #20 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #20 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #20 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #20 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #20 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (failureShrinks, failureShrinkPath, failureCoverage, failureAnnotations, failureLocation, failureMessage, failureDiff, failureFootnotes,) = _coconut.data_field_getters(8)  #20 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #20 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('failureShrinks', 'failureShrinkPath', 'failureCoverage', 'failureAnnotations', 'failureLocation', 'failureMessage', 'failureDiff', 'failureFootnotes'))  #20 (line in Coconut source)

class _coconut_union_Progress(_coconut.union_base):  #36 (line in Coconut source)
    """
    data Progress = Running | Shrinking FailureReport
    """  #39 (line in Coconut source)
    __slots__ = ()  #36 (line in Coconut source)
    if TYPE_CHECKING:  #36 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[Running], _coconut.typing.Type[Shrinking]], ...]]'  #36 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_Progress]]'  #36 (line in Coconut source)
    else:  #36 (line in Coconut source)
        _coconut_union_variants = ('Running', 'Shrinking')  #36 (line in Coconut source)
_coconut.class_named(_coconut_py_str('Progress'))(_coconut_union_Progress)  #36 (line in Coconut source)
class Running(_coconut_union_Progress, _coconut.collections.namedtuple("Running", ()), _coconut.union_variant):  #40 (line in Coconut source)
    __slots__ = ()  #40 (line in Coconut source)
    _coconut_is_data = True  #40 (line in Coconut source)
    __match_args__ = ()  #40 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #40 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #40 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #40 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #40 (line in Coconut source)
    def __eq__(self, other):  #40 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #40 (line in Coconut source)
    def __hash__(self):  #40 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #40 (line in Coconut source)
    if not TYPE_CHECKING:  #40 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #40 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #40 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #40 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #40 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #40 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #40 (line in Coconut source)

class Shrinking(_coconut_union_Progress, _coconut.typing.NamedTuple("Shrinking", [("failure", 'FailureReport')]), _coconut.union_variant):  #41 (line in Coconut source)
    __slots__ = ()  #41 (line in Coconut source)
    _coconut_is_data = True  #41 (line in Coconut source)
    __match_args__ = ('failure',)  #41 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #41 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #41 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #41 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #41 (line in Coconut source)
    def __eq__(self, other):  #41 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #41 (line in Coconut source)
    def __hash__(self):  #41 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #41 (line in Coconut source)
    if not TYPE_CHECKING:  #41 (line in Coconut source)
        failure: FailureReport  #41 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #41 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #41 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #41 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #41 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #41 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (failure,) = _coconut.data_field_getters(1)  #41 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #41 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('failure',))  #41 (line in Coconut source)


if TYPE_CHECKING:  #36 (line in Coconut source)
    Progress = Running | Shrinking  #36 (line in Coconut source)
else:  #36 (line in Coconut source)
    _coconut_union_Progress.__union_variants__ = (Running, Shrinking)  #36 (line in Coconut source)
    _coconut_union_Progress.__union__ = _coconut_union_Progress  #36 (line in Coconut source)
    Progress = _coconut_union_Progress  #36 (line in Coconut source)

class _coconut_union_Result(_coconut.union_base):  #44 (line in Coconut source)
    """
    data Result = Failed FailureReport | GaveUp | OK
    """  #47 (line in Coconut source)
    __slots__ = ()  #44 (line in Coconut source)
    if TYPE_CHECKING:  #44 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[Failed], _coconut.typing.Type[GaveUp], _coconut.typing.Type[OK]], ...]]'  #44 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_Result]]'  #44 (line in Coconut source)
    else:  #44 (line in Coconut source)
        _coconut_union_variants = ('Failed', 'GaveUp', 'OK')  #44 (line in Coconut source)
_coconut.class_named(_coconut_py_str('Result'))(_coconut_union_Result)  #44 (line in Coconut source)
class Failed(_coconut_union_Result, _coconut.typing.NamedTuple("Failed", [("failure", 'FailureReport')]), _coconut.union_variant):  #48 (line in Coconut source)
    __slots__ = ()  #48 (line in Coconut source)
    _coconut_is_data = True  #48 (line in Coconut source)
    __match_args__ = ('failure',)  #48 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #48 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #48 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #48 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #48 (line in Coconut source)
    def __eq__(self, other):  #48 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #48 (line in Coconut source)
    def __hash__(self):  #48 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #48 (line in Coconut source)
    if not TYPE_CHECKING:  #48 (line in Coconut source)
        failure: FailureReport  #48 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #48 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #48 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #48 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #48 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #48 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (failure,) = _coconut.data_field_getters(1)  #48 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #48 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('failure',))  #48 (line in Coconut source)
class GaveUp(_coconut_union_Result, _coconut.collections.namedtuple("GaveUp", ()), _coconut.union_variant):  #49 (line in Coconut source)
    __slots__ = ()  #49 (line in Coconut source)
    _coconut_is_data = True  #49 (line in Coconut source)
    __match_args__ = ()  #49 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #49 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #49 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #49 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #49 (line in Coconut source)
    def __eq__(self, other):  #49 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #49 (line in Coconut source)
    def __hash__(self):  #49 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #49 (line in Coconut source)
    if not TYPE_CHECKING:  #49 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #49 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #49 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #49 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #49 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #49 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #49 (line in Coconut source)

class OK(_coconut_union_Result, _coconut.collections.namedtuple("OK", ()), _coconut.union_variant):  #50 (line in Coconut source)
    __slots__ = ()  #50 (line in Coconut source)
    _coconut_is_data = True  #50 (line in Coconut source)
    __match_args__ = ()  #50 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #50 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #50 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #50 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #50 (line in Coconut source)
    def __eq__(self, other):  #50 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #50 (line in Coconut source)
    def __hash__(self):  #50 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #50 (line in Coconut source)
    if not TYPE_CHECKING:  #50 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #50 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #50 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #50 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #50 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #50 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #50 (line in Coconut source)



if TYPE_CHECKING:  #44 (line in Coconut source)
    Result = Failed | GaveUp | OK  #44 (line in Coconut source)
else:  #44 (line in Coconut source)
    _coconut_union_Result.__union_variants__ = (Failed, GaveUp, OK)  #44 (line in Coconut source)
    _coconut_union_Result.__union__ = _coconut_union_Result  #44 (line in Coconut source)
    Result = _coconut_union_Result  #44 (line in Coconut source)

_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #53 (line in Coconut source)
if TYPE_CHECKING:  #53 (line in Coconut source)
    class _coconut_data_fields_Report(_coconut.typing.Tuple['int', 'int', 'Coverage[int]', 'Seed', '_coconut_typevar_A_0'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_0]):  #53 (line in Coconut source)
        __match_args__ = ('reportTests', 'reportDiscards', 'reportCoverage', 'reportSeed', 'reportStatus')  #53 (line in Coconut source)
        def __new__(cls,  #53 (line in Coconut source)
            reportTests: 'int', reportDiscards: 'int', reportCoverage: 'Coverage[int]', reportSeed: 'Seed', reportStatus: '_coconut_typevar_A_0'):  #54 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #53 (line in Coconut source)
        @_coconut.property  #53 (line in Coconut source)
        def reportTests(self) -> 'int':  #53 (line in Coconut source)
            raise _coconut.NotImplementedError()  #53 (line in Coconut source)
        @_coconut.property  #53 (line in Coconut source)
        def reportDiscards(self) -> 'int':  #53 (line in Coconut source)
            raise _coconut.NotImplementedError()  #53 (line in Coconut source)
        @_coconut.property  #53 (line in Coconut source)
        def reportCoverage(self) -> 'Coverage[int]':  #53 (line in Coconut source)
            raise _coconut.NotImplementedError()  #53 (line in Coconut source)
        @_coconut.property  #53 (line in Coconut source)
        def reportSeed(self) -> 'Seed':  #53 (line in Coconut source)
            raise _coconut.NotImplementedError()  #53 (line in Coconut source)
        @_coconut.property  #53 (line in Coconut source)
        def reportStatus(self) -> '_coconut_typevar_A_0':  #53 (line in Coconut source)
            raise _coconut.NotImplementedError()  #53 (line in Coconut source)
else:  #53 (line in Coconut source)
    class _coconut_data_fields_Report(_coconut.typing.NamedTuple("Report", [("reportTests", 'int'), ("reportDiscards", 'int'), ("reportCoverage", 'Coverage[int]'), ("reportSeed", 'Seed'), ("reportStatus", '_coconut_typevar_A_0')]), _coconut.typing.Generic[_coconut_typevar_A_0]):  #53 (line in Coconut source)
        __slots__ = ()  #53 (line in Coconut source)
class Report(_coconut_data_fields_Report[_coconut_typevar_A_0], _coconut.typing.Generic[_coconut_typevar_A_0]):  #53 (line in Coconut source)
    """
    data Report a
    -- a is Progress or Result
    """  #59 (line in Coconut source)


    __slots__ = ()  #53 (line in Coconut source)
    _coconut_is_data = True  #53 (line in Coconut source)
    __match_args__ = ('reportTests', 'reportDiscards', 'reportCoverage', 'reportSeed', 'reportStatus')  #53 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #53 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #53 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #53 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #53 (line in Coconut source)
    def __eq__(self, other):  #53 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #53 (line in Coconut source)
    def __hash__(self):  #53 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #53 (line in Coconut source)
    if not TYPE_CHECKING:  #53 (line in Coconut source)
        reportTests: int  #53 (line in Coconut source)
        reportDiscards: int  #53 (line in Coconut source)
        reportCoverage: Coverage[int]  #53 (line in Coconut source)
        reportSeed: Seed  #53 (line in Coconut source)
        reportStatus: _coconut_typevar_A_0  #53 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #53 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #53 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #53 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #53 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #53 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (reportTests, reportDiscards, reportCoverage, reportSeed, reportStatus,) = _coconut.data_field_getters(5)  #53 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #53 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('reportTests', 'reportDiscards', 'reportCoverage', 'reportSeed', 'reportStatus'))  #53 (line in Coconut source)

class Summary(_coconut.typing.NamedTuple("Summary", [("summaryWaiting", 'int'), ("summaryRunning", 'int'), ("summaryFailed", 'int'), ("summaryGaveUp", 'int'), ("summaryOK", 'int')])):  #62 (line in Coconut source)
    """
    data Summary
    -- how many of a group's properties are at each stage
    """  #72 (line in Coconut source)
    __slots__ = ()  #62 (line in Coconut source)
    _coconut_is_data = True  #62 (line in Coconut source)
    __match_args__ = ('summaryWaiting', 'summaryRunning', 'summaryFailed', 'summaryGaveUp', 'summaryOK')  #62 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #62 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #62 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #62 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #62 (line in Coconut source)
    def __eq__(self, other):  #62 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #62 (line in Coconut source)
    def __hash__(self):  #62 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #62 (line in Coconut source)
    if not TYPE_CHECKING:  #62 (line in Coconut source)
        summaryWaiting: int  #62 (line in Coconut source)
        summaryRunning: int  #62 (line in Coconut source)
        summaryFailed: int  #62 (line in Coconut source)
        summaryGaveUp: int  #62 (line in Coconut source)
        summaryOK: int  #62 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #62 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #62 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #62 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #62 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #62 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (summaryWaiting, summaryRunning, summaryFailed, summaryGaveUp, summaryOK,) = _coconut.data_field_getters(5)  #62 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #62 (line in Coconut source)
    def __new__(cls,  #62 (line in Coconut source)
        summaryWaiting: int=0,  #63 (line in Coconut source)
        summaryRunning: int=0,  #64 (line in Coconut source)
        summaryFailed: int=0,  #65 (line in Coconut source)
        summaryGaveUp: int=0,  #66 (line in Coconut source)
        summaryOK: int=0):  #67 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (summaryWaiting, summaryRunning, summaryFailed, summaryGaveUp, summaryOK))  #62 (line in Coconut source)
    if not TYPE_CHECKING:  #62 (line in Coconut source)
        _coconut_data_defaults = {0: __new__.__defaults__[0], 1: __new__.__defaults__[1], 2: __new__.__defaults__[2], 3: __new__.__defaults__[3], 4: __new__.__defaults__[4]}  #62 (line in Coconut source)
        _field_defaults = {"summaryWaiting": __new__.__defaults__[0], "summaryRunning": __new__.__defaults__[1], "summaryFailed": __new__.__defaults__[2], "summaryGaveUp": __new__.__defaults__[3], "summaryOK": __new__.__defaults__[4]}  #62 (line in Coconut source)

    def __mappend__(self, other: Summary) -> Summary:  #73 (line in Coconut source)
        return Summary(*map((_coconut.operator.add), tuple(self), tuple(other)))  #73 (line in Coconut source)


    @staticmethod  #75 (line in Coconut source)
    def __mempty__() -> Summary:  #76 (line in Coconut source)
        return Summary()  #76 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('summaryWaiting', 'summaryRunning', 'summaryFailed', 'summaryGaveUp', 'summaryOK'))  #76 (line in Coconut source)

if TYPE_CHECKING:  #79 (line in Coconut source)
    def fromResult(result: Result) -> Summary:  #79 (line in Coconut source)
        """
    fromResult :: Result -> Summary
    """  #79 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #79 (line in Coconut source)
    def _coconut_case_def_exhaustiveness_check_0_0(result: Result) -> None:  #79 (line in Coconut source)
        if _coconut.isinstance(result, Failed) or _coconut.isinstance(result, GaveUp) or _coconut.isinstance(result, OK):  #79 (line in Coconut source)
            pass  #79 (line in Coconut source)
        else:  #79 (line in Coconut source)
            _coconut.match_must_be_total(result)  #79 (line in Coconut source)

else:  #79 (line in Coconut source)
    @_coconut_match_params('1 result', {"result": 'Result', "return": 'Summary'})  #79 (line in Coconut source)
    def fromResult(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #79 (line in Coconut source)
        """
    fromResult :: Result -> Summary
    """  #79 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #79 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #79 (line in Coconut source)

        if TYPE_CHECKING:  #79 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #79 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #79 (line in Coconut source)
        if not _coconut_match_check_0:  #84 (line in Coconut source)
            if _coconut_match_args_len == 1:  #84 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[0]  #84 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_0, Failed):  #84 (line in Coconut source)
                    _coconut_match_temp_1 = _coconut_match_temp_0 if _coconut_type(_coconut_match_temp_0) is Failed and _coconut.len(_coconut_match_temp_0) == 1 else _coconut_match_data_fields(_coconut_match_temp_0, Failed, 'Failed', 1)  #84 (line in Coconut source)
                    if _coconut_match_temp_1 is not None:  #84 (line in Coconut source)
                        if not _coconut_match_kwargs:  #84 (line in Coconut source)
                            _coconut_match_check_0 = True  #84 (line in Coconut source)
            if _coconut_match_check_0:  #84 (line in Coconut source)

                return Summary(summaryFailed=1)  #84 (line in Coconut source)

        if not _coconut_match_check_0:  #85 (line in Coconut source)
            if TYPE_CHECKING:  #85 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #85 (line in Coconut source)
            if _coconut_match_args_len == 1:  #85 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_args[0]  #85 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_2, GaveUp):  #85 (line in Coconut source)
                    _coconut_match_temp_3 = _coconut_match_temp_2 if _coconut_type(_coconut_match_temp_2) is GaveUp and _coconut.len(_coconut_match_temp_2) == 0 else _coconut_match_data_fields(_coconut_match_temp_2, GaveUp, 'GaveUp', 0)  #85 (line in Coconut source)
                    if _coconut_match_temp_3 is not None:  #85 (line in Coconut source)
                        if not _coconut_match_kwargs:  #85 (line in Coconut source)
                            _coconut_match_check_0 = True  #85 (line in Coconut source)
            if _coconut_match_check_0:  #85 (line in Coconut source)

                return Summary(summaryGaveUp=1)  #85 (line in Coconut source)

        if not _coconut_match_check_0:  #86 (line in Coconut source)
            if TYPE_CHECKING:  #86 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #86 (line in Coconut source)
            if _coconut_match_args_len == 1:  #86 (line in Coconut source)
                _coconut_match_temp_4 = _coconut_match_args[0]  #86 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_4, OK):  #86 (line in Coconut source)
                    _coconut_match_temp_5 = _coconut_match_temp_4 if _coconut_type(_coconut_match_temp_4) is OK and _coconut.len(_coconut_match_temp_4) == 0 else _coconut_match_data_fields(_coconut_match_temp_4, OK, 'OK', 0)  #86 (line in Coconut source)
                    if _coconut_match_temp_5 is not None:  #86 (line in Coconut source)
                        if not _coconut_match_kwargs:  #86 (line in Coconut source)
                            _coconut_match_check_0 = True  #86 (line in Coconut source)
            if _coconut_match_check_0:  #86 (line in Coconut source)

                return Summary(summaryOK=1)  #86 (line in Coconut source)



        if _coconut_match_check_0 is False:  #79 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def fromResult:', _coconut_match_args)  #79 (line in Coconut source)




def summaryCompleted(summary: Summary) -> int:  #89 (line in Coconut source)
    """
    summaryCompleted :: Summary -> PropertyCount
    """  #92 (line in Coconut source)
    return summary.summaryFailed + summary.summaryGaveUp + summary.summaryOK  #93 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(summaryCompleted)  #89 (line in Coconut source)


def summaryTotal(summary: Summary) -> int:  #96 (line in Coconut source)
    """
    summaryTotal :: Summary -> PropertyCount
    """  #99 (line in Coconut source)
    return sum(tuple(summary))  #100 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(summaryTotal)  #96 (line in Coconut source)


def mkFailure(  #103 (line in Coconut source)
    shrinks: int, path: T.Tuple[int, ...], coverage: _coconut.typing.Optional[Coverage[int]], failed: Failure, journal: Journal  #104 (line in Coconut source)
    ) -> FailureReport:  #105 (line in Coconut source)
    """The report of a failure, from the journal of its test."""  #106 (line in Coconut source)
    _coconut_where_logs_0 = journalLogs(journal)  #117 (line in Coconut source)


    return FailureReport(  #107 (line in Coconut source)
        shrinks,  #108 (line in Coconut source)
        path,  #109 (line in Coconut source)
        coverage,  #110 (line in Coconut source)
        [log for log in _coconut_where_logs_0 if (isinstance)(log, Annotation)],  #111 (line in Coconut source)
        failed.failureLocation,  #112 (line in Coconut source)
        failed.failureMessage,  #113 (line in Coconut source)
        failed.failureDiff,  #114 (line in Coconut source)
        [log.text() for log in _coconut_where_logs_0 if (isinstance)(log, Footnote)])  #115 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(mkFailure)  #103 (line in Coconut source)


def journalLogs(journal: Journal) -> T.List[T.Any]:  #120 (line in Coconut source)
    """
    journalLogs :: Journal -> [Log]
    """  #123 (line in Coconut source)
    return ((list)((map)(_coconut.operator.itemgetter((0)), (takewhile)(((lambda _: _ != ()) if TYPE_CHECKING else _coconut_implicit_lambda(lambda _=None: _ != ())), iterate(_coconut.operator.itemgetter((1)), journal)))))[::-1]  #124 (line in Coconut source)


# Showing it. Text is made of lines, colored by a Paint: a function from the
#  name of a style and some text.

if not TYPE_CHECKING: _coconut_lazy_annotate_def(journalLogs)  #120 (line in Coconut source)


if TYPE_CHECKING:  #130 (line in Coconut source)
    Paint: _coconut.typing.TypeAlias = '_coconut.typing.Callable[[str, str], str]'  #130 (line in Coconut source)
else:  #130 (line in Coconut source)
    Paint = _coconut_type_alias('Paint', '_coconut.typing.Callable[[str, str], str]', _coconut.globals())  #130 (line in Coconut source)


_codes: T.Dict[str, str] = {  #132 (line in Coconut source)
    "failed": "91", "gave up": "33", "ok": "32", "coverage": "33", "fill": "90", "input": "35", "failed line": "91;1",  #133 (line in Coconut source)
    "removed": "31", "added": "32"}  #134 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #132 (line in Coconut source)


def paintColor(style: str, text: str) -> str:  #138 (line in Coconut source)
    """For a terminal."""  #139 (line in Coconut source)
    return "\x1b[{_coconut_format_0}m{_coconut_format_1}\x1b[0m".format(_coconut_format_0=(_codes[style]), _coconut_format_1=(text)) if style in _codes and text else text  #140 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(paintColor)  #138 (line in Coconut source)


def paintNothing(style: str, text: str) -> str:  #143 (line in Coconut source)
    """For a file."""  #144 (line in Coconut source)
    return text  #145 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(paintNothing)  #143 (line in Coconut source)


def _count(n: int, noun: str) -> str:  #148 (line in Coconut source)
    return "{_coconut_format_0} {_coconut_format_1}".format(_coconut_format_0=(n), _coconut_format_1=(noun)) + ("" if n == 1 else "s")  #148 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_count)  #148 (line in Coconut source)


def _name(name: _coconut.typing.Optional[PropertyName]) -> str:  #151 (line in Coconut source)
    return "<interactive> " if name is None else name and name + " "  #151 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_name)  #151 (line in Coconut source)


def _at(span: _coconut.typing.Optional[Span]) -> str:  #154 (line in Coconut source)
    return "" if span is None else "at {_coconut_format_0}:{_coconut_format_1}:{_coconut_format_2}".format(_coconut_format_0=(span.spanFile), _coconut_format_1=(span.spanStartLine), _coconut_format_2=(span.spanStartColumn))  #154 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_at)  #154 (line in Coconut source)


if TYPE_CHECKING:  #157 (line in Coconut source)
    def _shrinks_and_discards(shrinks: int, discards: int) -> str:  #157 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #157 (line in Coconut source)
else:  #157 (line in Coconut source)
    @_coconut_match_params('0 shrinks, discards', {"shrinks": 'int', "discards": 'int', "return": 'str'})  #157 (line in Coconut source)
    def _shrinks_and_discards(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #157 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #157 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #157 (line in Coconut source)

        if TYPE_CHECKING:  #157 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #157 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #157 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #157 (line in Coconut source)
        if not _coconut_match_check_1:  #159 (line in Coconut source)
            if _coconut_match_args_len == 2:  #159 (line in Coconut source)
                if (_coconut_match_args[0] == 0) and (_coconut_match_args[1] == 0):  #159 (line in Coconut source)
                    if not _coconut_match_kwargs:  #159 (line in Coconut source)
                        _coconut_match_check_1 = True  #159 (line in Coconut source)
            if _coconut_match_check_1:  #159 (line in Coconut source)

                return ""  #159 (line in Coconut source)

        if not _coconut_match_check_1:  #160 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #160 (line in Coconut source)
            if TYPE_CHECKING:  #160 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #160 (line in Coconut source)
                _coconut_match_set_name_discards = _coconut_sentinel  #160 (line in Coconut source)
                discards = _coconut_sentinel  #160 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("discards" in _coconut_match_kwargs)):  #160 (line in Coconut source)
                if _coconut_match_args[0] == 0:  #160 (line in Coconut source)
                    _coconut_match_temp_6 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("discards")  #160 (line in Coconut source)
                    _coconut_match_set_name_discards = _coconut_match_temp_6  #160 (line in Coconut source)
                    if not _coconut_match_kwargs:  #160 (line in Coconut source)
                        _coconut_match_check_1 = True  #160 (line in Coconut source)
            if _coconut_match_check_1:  #160 (line in Coconut source)
                discards = _coconut_match_set_name_discards  #160 (line in Coconut source)

                return " and " + _count(discards, "discard")  #160 (line in Coconut source)

        if not _coconut_match_check_1:  #161 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #161 (line in Coconut source)
            if TYPE_CHECKING:  #161 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #161 (line in Coconut source)
                _coconut_match_set_name_shrinks = _coconut_sentinel  #161 (line in Coconut source)
                shrinks = _coconut_sentinel  #161 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("shrinks" not in _coconut_match_kwargs):  #161 (line in Coconut source)
                if _coconut_match_args[1] == 0:  #161 (line in Coconut source)
                    _coconut_match_set_name_shrinks = _coconut_match_args[0]  #161 (line in Coconut source)
                    if not _coconut_match_kwargs:  #161 (line in Coconut source)
                        _coconut_match_check_1 = True  #161 (line in Coconut source)
            if _coconut_match_check_1:  #161 (line in Coconut source)
                shrinks = _coconut_match_set_name_shrinks  #161 (line in Coconut source)

                return " and " + _count(shrinks, "shrink")  #161 (line in Coconut source)

        if not _coconut_match_check_1:  #162 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #162 (line in Coconut source)
            if TYPE_CHECKING:  #162 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #162 (line in Coconut source)
                _coconut_match_set_name_shrinks = _coconut_sentinel  #162 (line in Coconut source)
                _coconut_match_set_name_discards = _coconut_sentinel  #162 (line in Coconut source)
                shrinks = _coconut_sentinel  #162 (line in Coconut source)
                discards = _coconut_sentinel  #162 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("shrinks" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("discards" in _coconut_match_kwargs)):  #162 (line in Coconut source)
                _coconut_match_temp_7 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("shrinks")  #162 (line in Coconut source)
                _coconut_match_temp_8 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("discards")  #162 (line in Coconut source)
                _coconut_match_set_name_shrinks = _coconut_match_temp_7  #162 (line in Coconut source)
                _coconut_match_set_name_discards = _coconut_match_temp_8  #162 (line in Coconut source)
                if not _coconut_match_kwargs:  #162 (line in Coconut source)
                    _coconut_match_check_1 = True  #162 (line in Coconut source)
            if _coconut_match_check_1:  #162 (line in Coconut source)
                shrinks = _coconut_match_set_name_shrinks  #162 (line in Coconut source)
                discards = _coconut_match_set_name_discards  #162 (line in Coconut source)

                return ", {_coconut_format_0} and {_coconut_format_1}".format(_coconut_format_0=(_count(shrinks, 'shrink')), _coconut_format_1=(_count(discards, 'discard')))  #162 (line in Coconut source)



        if _coconut_match_check_1 is False:  #157 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _shrinks_and_discards:', _coconut_match_args)  #157 (line in Coconut source)




def _indented(lines: _coconut.typing.Iterable[str]) -> T.List[str]:  #165 (line in Coconut source)
    return ["  " + line if line else line for line in lines]  #165 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_indented)  #165 (line in Coconut source)


def _under_icon(paint: Paint, style: str, icon: str, lines: T.List[str]) -> T.List[str]:  #168 (line in Coconut source)
    """Lines after an icon, each painted on its own."""  #169 (line in Coconut source)
    return [paint(style, icon) + " " + paint(style, lines[0]),] + ["  " + paint(style, line) for line in lines[1:]]  #170 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_under_icon)  #168 (line in Coconut source)


def renderProgress(paint: Paint, name: _coconut.typing.Optional[PropertyName], report: Report[Progress]) -> str:  #173 (line in Coconut source)
    """
    renderProgress :: MonadIO m => UseColor -> Maybe PropertyName -> Report Progress -> m String
    """  #176 (line in Coconut source)
    return "\n".join(_indented(_progress_lines(paint, name, report, report.reportStatus)))  #177 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(renderProgress)  #173 (line in Coconut source)


if TYPE_CHECKING:  #180 (line in Coconut source)
    @_coconut_tco  #180 (line in Coconut source)
    def _progress_lines(paint: Paint, name: _coconut.typing.Optional[PropertyName], report: Report[Progress], status: Progress) -> T.List[str]:  #180 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #180 (line in Coconut source)
    def _coconut_case_def_exhaustiveness_check_0_1(paint: Paint, name: _coconut.typing.Optional[PropertyName], report: Report[Progress], status: Progress) -> None:  #180 (line in Coconut source)
        if _coconut.isinstance(status, Running) or _coconut.isinstance(status, Shrinking):  #180 (line in Coconut source)
            pass  #180 (line in Coconut source)
        else:  #180 (line in Coconut source)
            _coconut.match_must_be_total(status)  #180 (line in Coconut source)

else:  #180 (line in Coconut source)
    @_coconut_tco  #180 (line in Coconut source)
    @_coconut_match_params('4 paint, name, report, status', {"paint": 'Paint', "name": '_coconut.typing.Optional[PropertyName]', "report": 'Report[Progress]', "status": 'Progress', "return": 'T.List[str]'})  #181 (line in Coconut source)
    def _progress_lines(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #180 (line in Coconut source)

        _coconut_match_check_2 = False  # type: _coconut.bool  #180 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #180 (line in Coconut source)

        if TYPE_CHECKING:  #180 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #180 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #180 (line in Coconut source)
        if not _coconut_match_check_2:  #182 (line in Coconut source)
            if TYPE_CHECKING:  #182 (line in Coconut source)
                _coconut_match_set_name_paint = _coconut_sentinel  #182 (line in Coconut source)
                _coconut_match_set_name_name = _coconut_sentinel  #182 (line in Coconut source)
                _coconut_match_set_name_report = _coconut_sentinel  #182 (line in Coconut source)
                paint = _coconut_sentinel  #182 (line in Coconut source)
                name = _coconut_sentinel  #182 (line in Coconut source)
                report = _coconut_sentinel  #182 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (_coconut_match_args_len == 4) and ("paint" not in _coconut_match_kwargs) and ("name" not in _coconut_match_kwargs) and ("report" not in _coconut_match_kwargs):  #182 (line in Coconut source)
                _coconut_match_set_name_paint = _coconut_match_args[0]  #182 (line in Coconut source)
                _coconut_match_set_name_name = _coconut_match_args[1]  #182 (line in Coconut source)
                _coconut_match_set_name_report = _coconut_match_args[2]  #182 (line in Coconut source)
                _coconut_match_temp_9 = _coconut_match_args[3]  #182 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_9, Running):  #182 (line in Coconut source)
                    _coconut_match_temp_10 = _coconut_match_temp_9 if _coconut_type(_coconut_match_temp_9) is Running and _coconut.len(_coconut_match_temp_9) == 0 else _coconut_match_data_fields(_coconut_match_temp_9, Running, 'Running', 0)  #182 (line in Coconut source)
                    if _coconut_match_temp_10 is not None:  #182 (line in Coconut source)
                        if not _coconut_match_kwargs:  #182 (line in Coconut source)
                            _coconut_match_check_2 = True  #182 (line in Coconut source)
            if _coconut_match_check_2:  #182 (line in Coconut source)
                paint = _coconut_match_set_name_paint  #182 (line in Coconut source)
                name = _coconut_match_set_name_name  #182 (line in Coconut source)
                report = _coconut_match_set_name_report  #182 (line in Coconut source)

                return ["● {_coconut_format_0}passed {_coconut_format_1}{_coconut_format_2} (running)".format(_coconut_format_0=(_name(name)), _coconut_format_1=(_count(report.reportTests, 'test')), _coconut_format_2=(_with_discards(report))),  #183 (line in Coconut source)
                    *_coverage_lines(paint, report)]  #184 (line in Coconut source)

        if not _coconut_match_check_2:  #186 (line in Coconut source)
            if TYPE_CHECKING:  #186 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #186 (line in Coconut source)
                _coconut_match_set_name_paint = _coconut_sentinel  #186 (line in Coconut source)
                _coconut_match_set_name_name = _coconut_sentinel  #186 (line in Coconut source)
                _coconut_match_set_name_report = _coconut_sentinel  #186 (line in Coconut source)
                _coconut_match_set_name_failed = _coconut_sentinel  #186 (line in Coconut source)
                paint = _coconut_sentinel  #186 (line in Coconut source)
                name = _coconut_sentinel  #186 (line in Coconut source)
                report = _coconut_sentinel  #186 (line in Coconut source)
                failed = _coconut_sentinel  #186 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (_coconut_match_args_len == 4) and ("paint" not in _coconut_match_kwargs) and ("name" not in _coconut_match_kwargs) and ("report" not in _coconut_match_kwargs):  #186 (line in Coconut source)
                _coconut_match_set_name_paint = _coconut_match_args[0]  #186 (line in Coconut source)
                _coconut_match_set_name_name = _coconut_match_args[1]  #186 (line in Coconut source)
                _coconut_match_set_name_report = _coconut_match_args[2]  #186 (line in Coconut source)
                _coconut_match_temp_11 = _coconut_match_args[3]  #186 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_11, Shrinking):  #186 (line in Coconut source)
                    _coconut_match_temp_12 = _coconut_match_temp_11 if _coconut_type(_coconut_match_temp_11) is Shrinking and _coconut.len(_coconut_match_temp_11) == 1 else _coconut_match_data_fields(_coconut_match_temp_11, Shrinking, 'Shrinking', 1)  #186 (line in Coconut source)
                    if _coconut_match_temp_12 is not None:  #186 (line in Coconut source)
                        _coconut_match_set_name_failed = _coconut_match_temp_12[0]  #186 (line in Coconut source)
                        if not _coconut_match_kwargs:  #186 (line in Coconut source)
                            _coconut_match_check_2 = True  #186 (line in Coconut source)
            if _coconut_match_check_2:  #186 (line in Coconut source)
                paint = _coconut_match_set_name_paint  #186 (line in Coconut source)
                name = _coconut_match_set_name_name  #186 (line in Coconut source)
                report = _coconut_match_set_name_report  #186 (line in Coconut source)
                failed = _coconut_match_set_name_failed  #186 (line in Coconut source)

                return _coconut_tail_call_of(_under_icon)(paint, "failed", "↯", [  #186 (line in Coconut source)
                    "{_coconut_format_0}failed {_coconut_format_1}".format(_coconut_format_0=(_name(name)), _coconut_format_1=(_at(failed.failureLocation))).rstrip(),  #187 (line in Coconut source)
                    "after {_coconut_format_0}".format(_coconut_format_0=(_count(report.reportTests, 'test')))  #188 (line in Coconut source)
                    + _shrinks_and_discards(failed.failureShrinks, report.reportDiscards) + " (shrinking)"])  #189 (line in Coconut source)



        if _coconut_match_check_2 is False:  #180 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _progress_lines:', _coconut_match_args)  #180 (line in Coconut source)




def _with_discards(report: Report[T.Any]) -> str:  #193 (line in Coconut source)
    return " with {_coconut_format_0}".format(_coconut_format_0=(_count(report.reportDiscards, 'discard'))) if report.reportDiscards else ""  #194 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_with_discards)  #193 (line in Coconut source)


def renderResult(paint: Paint, name: _coconut.typing.Optional[PropertyName], report: Report[Result]) -> str:  #197 (line in Coconut source)
    """
    renderResult :: MonadIO m => UseColor -> Maybe PropertyName -> Report Result -> m String
    """  #200 (line in Coconut source)
    return "\n".join(_indented(_result_lines(paint, name, report, report.reportStatus)))  #201 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(renderResult)  #197 (line in Coconut source)


if TYPE_CHECKING:  #204 (line in Coconut source)
    def _result_lines(paint: Paint, name: _coconut.typing.Optional[PropertyName], report: Report[Result], result: Result) -> T.List[str]:  #204 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #204 (line in Coconut source)
    def _coconut_case_def_exhaustiveness_check_0_2(paint: Paint, name: _coconut.typing.Optional[PropertyName], report: Report[Result], result: Result) -> None:  #204 (line in Coconut source)
        if _coconut.isinstance(result, OK) or _coconut.isinstance(result, GaveUp) or _coconut.isinstance(result, Failed):  #204 (line in Coconut source)
            pass  #204 (line in Coconut source)
        else:  #204 (line in Coconut source)
            _coconut.match_must_be_total(result)  #204 (line in Coconut source)

else:  #204 (line in Coconut source)
    @_coconut_match_params('4 paint, name, report, result', {"paint": 'Paint', "name": '_coconut.typing.Optional[PropertyName]', "report": 'Report[Result]', "result": 'Result', "return": 'T.List[str]'})  #204 (line in Coconut source)
    def _result_lines(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #204 (line in Coconut source)

        _coconut_match_check_3 = False  # type: _coconut.bool  #204 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #204 (line in Coconut source)

        if TYPE_CHECKING:  #204 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #204 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #204 (line in Coconut source)
        if not _coconut_match_check_3:  #206 (line in Coconut source)
            if TYPE_CHECKING:  #206 (line in Coconut source)
                _coconut_match_set_name_paint = _coconut_sentinel  #206 (line in Coconut source)
                _coconut_match_set_name_name = _coconut_sentinel  #206 (line in Coconut source)
                _coconut_match_set_name_report = _coconut_sentinel  #206 (line in Coconut source)
                paint = _coconut_sentinel  #206 (line in Coconut source)
                name = _coconut_sentinel  #206 (line in Coconut source)
                report = _coconut_sentinel  #206 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (_coconut_match_args_len == 4) and ("paint" not in _coconut_match_kwargs) and ("name" not in _coconut_match_kwargs) and ("report" not in _coconut_match_kwargs):  #206 (line in Coconut source)
                _coconut_match_set_name_paint = _coconut_match_args[0]  #206 (line in Coconut source)
                _coconut_match_set_name_name = _coconut_match_args[1]  #206 (line in Coconut source)
                _coconut_match_set_name_report = _coconut_match_args[2]  #206 (line in Coconut source)
                _coconut_match_temp_13 = _coconut_match_args[3]  #206 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_13, OK):  #206 (line in Coconut source)
                    _coconut_match_temp_14 = _coconut_match_temp_13 if _coconut_type(_coconut_match_temp_13) is OK and _coconut.len(_coconut_match_temp_13) == 0 else _coconut_match_data_fields(_coconut_match_temp_13, OK, 'OK', 0)  #206 (line in Coconut source)
                    if _coconut_match_temp_14 is not None:  #206 (line in Coconut source)
                        if not _coconut_match_kwargs:  #206 (line in Coconut source)
                            _coconut_match_check_3 = True  #206 (line in Coconut source)
            if _coconut_match_check_3:  #206 (line in Coconut source)
                paint = _coconut_match_set_name_paint  #206 (line in Coconut source)
                name = _coconut_match_set_name_name  #206 (line in Coconut source)
                report = _coconut_match_set_name_report  #206 (line in Coconut source)

                return _under_icon(paint, "ok", "✓", [  #206 (line in Coconut source)
                    "{_coconut_format_0}passed {_coconut_format_1}.".format(_coconut_format_0=(_name(name)), _coconut_format_1=(_count(report.reportTests, 'test'))),  #207 (line in Coconut source)
                    ]) + _coverage_lines(paint, report)  #208 (line in Coconut source)

        if not _coconut_match_check_3:  #209 (line in Coconut source)
            if TYPE_CHECKING:  #209 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #209 (line in Coconut source)
                _coconut_match_set_name_paint = _coconut_sentinel  #209 (line in Coconut source)
                _coconut_match_set_name_name = _coconut_sentinel  #209 (line in Coconut source)
                _coconut_match_set_name_report = _coconut_sentinel  #209 (line in Coconut source)
                paint = _coconut_sentinel  #209 (line in Coconut source)
                name = _coconut_sentinel  #209 (line in Coconut source)
                report = _coconut_sentinel  #209 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (_coconut_match_args_len == 4) and ("paint" not in _coconut_match_kwargs) and ("name" not in _coconut_match_kwargs) and ("report" not in _coconut_match_kwargs):  #209 (line in Coconut source)
                _coconut_match_set_name_paint = _coconut_match_args[0]  #209 (line in Coconut source)
                _coconut_match_set_name_name = _coconut_match_args[1]  #209 (line in Coconut source)
                _coconut_match_set_name_report = _coconut_match_args[2]  #209 (line in Coconut source)
                _coconut_match_temp_15 = _coconut_match_args[3]  #209 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_15, GaveUp):  #209 (line in Coconut source)
                    _coconut_match_temp_16 = _coconut_match_temp_15 if _coconut_type(_coconut_match_temp_15) is GaveUp and _coconut.len(_coconut_match_temp_15) == 0 else _coconut_match_data_fields(_coconut_match_temp_15, GaveUp, 'GaveUp', 0)  #209 (line in Coconut source)
                    if _coconut_match_temp_16 is not None:  #209 (line in Coconut source)
                        if not _coconut_match_kwargs:  #209 (line in Coconut source)
                            _coconut_match_check_3 = True  #209 (line in Coconut source)
            if _coconut_match_check_3:  #209 (line in Coconut source)
                paint = _coconut_match_set_name_paint  #209 (line in Coconut source)
                name = _coconut_match_set_name_name  #209 (line in Coconut source)
                report = _coconut_match_set_name_report  #209 (line in Coconut source)

                return _under_icon(paint, "gave up", "⚐", [  #209 (line in Coconut source)
                    "{_coconut_format_0}gave up after {_coconut_format_1}, ".format(_coconut_format_0=(_name(name)), _coconut_format_1=(_count(report.reportDiscards, 'discard')))  #210 (line in Coconut source)
                    + "passed {_coconut_format_0}.".format(_coconut_format_0=(_count(report.reportTests, 'test'))),  #211 (line in Coconut source)
                    ]) + _coverage_lines(paint, report)  #212 (line in Coconut source)

        if not _coconut_match_check_3:  #213 (line in Coconut source)
            if TYPE_CHECKING:  #213 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #213 (line in Coconut source)
                _coconut_match_set_name_paint = _coconut_sentinel  #213 (line in Coconut source)
                _coconut_match_set_name_name = _coconut_sentinel  #213 (line in Coconut source)
                _coconut_match_set_name_report = _coconut_sentinel  #213 (line in Coconut source)
                _coconut_match_set_name_failed = _coconut_sentinel  #213 (line in Coconut source)
                paint = _coconut_sentinel  #213 (line in Coconut source)
                name = _coconut_sentinel  #213 (line in Coconut source)
                report = _coconut_sentinel  #213 (line in Coconut source)
                failed = _coconut_sentinel  #213 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (_coconut_match_args_len == 4) and ("paint" not in _coconut_match_kwargs) and ("name" not in _coconut_match_kwargs) and ("report" not in _coconut_match_kwargs):  #213 (line in Coconut source)
                _coconut_match_set_name_paint = _coconut_match_args[0]  #213 (line in Coconut source)
                _coconut_match_set_name_name = _coconut_match_args[1]  #213 (line in Coconut source)
                _coconut_match_set_name_report = _coconut_match_args[2]  #213 (line in Coconut source)
                _coconut_match_temp_17 = _coconut_match_args[3]  #213 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_17, Failed):  #213 (line in Coconut source)
                    _coconut_match_temp_18 = _coconut_match_temp_17 if _coconut_type(_coconut_match_temp_17) is Failed and _coconut.len(_coconut_match_temp_17) == 1 else _coconut_match_data_fields(_coconut_match_temp_17, Failed, 'Failed', 1)  #213 (line in Coconut source)
                    if _coconut_match_temp_18 is not None:  #213 (line in Coconut source)
                        _coconut_match_set_name_failed = _coconut_match_temp_18[0]  #213 (line in Coconut source)
                        if not _coconut_match_kwargs:  #213 (line in Coconut source)
                            _coconut_match_check_3 = True  #213 (line in Coconut source)
            if _coconut_match_check_3:  #213 (line in Coconut source)
                paint = _coconut_match_set_name_paint  #213 (line in Coconut source)
                name = _coconut_match_set_name_name  #213 (line in Coconut source)
                report = _coconut_match_set_name_report  #213 (line in Coconut source)
                failed = _coconut_match_set_name_failed  #213 (line in Coconut source)

                return _under_icon(paint, "failed", "✗", [  #213 (line in Coconut source)
                    "{_coconut_format_0}failed {_coconut_format_1}".format(_coconut_format_0=(_name(name)), _coconut_format_1=(_at(failed.failureLocation))).rstrip(),  #214 (line in Coconut source)
                    "after {_coconut_format_0}".format(_coconut_format_0=(_count(report.reportTests, 'test')))  #215 (line in Coconut source)
                    + _shrinks_and_discards(failed.failureShrinks, report.reportDiscards) + ".",  #216 (line in Coconut source)
                    "shrink path: {_coconut_format_0}".format(_coconut_format_0=(_skip_to(report, failed)))  #217 (line in Coconut source)
                    ]) + _coverage_lines(paint, report) + _failure_lines(paint, name, report, failed)  #218 (line in Coconut source)



        if _coconut_match_check_3 is False:  #204 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _result_lines:', _coconut_match_args)  #204 (line in Coconut source)




@_coconut_tco  #221 (line in Coconut source)
def _skip_to(report: Report[T.Any], failed: FailureReport) -> str:  #221 (line in Coconut source)
    return _coconut_tail_call_of(skipCompress)(SkipToShrink(report.reportTests, report.reportDiscards, failed.failureShrinkPath))  #222 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_skip_to)  #221 (line in Coconut source)


def _failure_lines(paint: Paint, name: _coconut.typing.Optional[PropertyName], report: Report[Result], failed: FailureReport) -> T.List[str]:  #225 (line in Coconut source)
    """The inputs and the failure, in the source if possible, and how to do it again."""  #226 (line in Coconut source)
    noted = [(input_, _input_note(paint, input_)) for input_ in failed.failureAnnotations]  #227 (line in Coconut source)
    failure_note = _failure_note(paint, failed.failureLocation, _message_lines(paint, failed))  #228 (line in Coconut source)
    uncovered = [  #229 (line in Coconut source)
        _failure_note(paint, l.labelLocation, ["Failed ({_coconut_format_0})".format(_coconut_format_0=(paint('coverage', _percent_of(report, l) + ' coverage'))),])  #230 (line in Coconut source)
        for l in coverageFailures(report.reportTests, failed.failureCoverage or {})]  #231 (line in Coconut source)
    unplaced = [  #233 (line in Coconut source)
        "\n".join(["forAll{_coconut_format_0} =".format(_coconut_format_0=(i)), *("  " + paint("input", line) for line in input_.text().split("\n"))])  #234 (line in Coconut source)
        for i, (input_, note) in enumerate(noted) if note is None]  #235 (line in Coconut source)
    notes = [note for note in [*(note for _, note in noted), *uncovered, failure_note] if note is not None]  #237 (line in Coconut source)
    rest = failed.failureFootnotes + ([] if failure_note is not None else _message_lines(paint, failed))  #238 (line in Coconut source)
    again = [] if failed.failureCoverage is not None else [  #239 (line in Coconut source)
        "This failure can be reproduced by running:",  #240 (line in Coconut source)
        "> recheckAt(Seed({_coconut_format_0}, {_coconut_format_1}), ".format(_coconut_format_0=(report.reportSeed.seedValue), _coconut_format_1=(report.reportSeed.seedGamma))  #241 (line in Coconut source)
        + "\"{_coconut_format_0}\", {_coconut_format_1})".format(_coconut_format_0=(_skip_to(report, failed)), _coconut_format_1=(name or '<property>'))]  #242 (line in Coconut source)
    blocks = [  #244 (line in Coconut source)
        *unplaced,  #245 (line in Coconut source)
        *("\n".join(_declaration_lines(paint, d, inside)) for d, inside in _by_declaration(notes)),  #246 (line in Coconut source)
        *(["\n".join(rest),] if rest else []),  #247 (line in Coconut source)
        *(["\n".join(again),] if again else [])]  #248 (line in Coconut source)
    return [] if not blocks else ["", *_indented("\n\n".join(blocks).split("\n")), ""]  #250 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_failure_lines)  #225 (line in Coconut source)


def _message_lines(paint: Paint, failed: FailureReport) -> T.List[str]:  #253 (line in Coconut source)
    return [  #254 (line in Coconut source)
        *(failed.failureMessage.rstrip("\n").split("\n") if failed.failureMessage else []),  #255 (line in Coconut source)
        *([] if failed.failureDiff is None else _diff_lines(paint, failed.failureDiff))]  #256 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_message_lines)  #253 (line in Coconut source)


def _diff_lines(paint: Paint, d: Diff) -> T.List[str]:  #260 (line in Coconut source)
    return [  #261 (line in Coconut source)
        d.diffPrefix + paint("removed", d.diffRemoved) + d.diffInfix + paint("added", d.diffAdded) + d.diffSuffix,  #262 (line in Coconut source)
        ] + [_diff_line(paint, line) for line in toLineDiff(d.diffValue)]  #263 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_diff_lines)  #260 (line in Coconut source)


if TYPE_CHECKING:  #266 (line in Coconut source)
    @_coconut_tco  #266 (line in Coconut source)
    def _diff_line(paint: Paint, line: LineDiff) -> str:  #266 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #266 (line in Coconut source)
    def _coconut_case_def_exhaustiveness_check_0_3(paint: Paint, line: LineDiff) -> None:  #266 (line in Coconut source)
        if _coconut.isinstance(line, LineSame) or _coconut.isinstance(line, LineRemoved) or _coconut.isinstance(line, LineAdded):  #266 (line in Coconut source)
            pass  #266 (line in Coconut source)
        else:  #266 (line in Coconut source)
            _coconut.match_must_be_total(line)  #266 (line in Coconut source)

else:  #266 (line in Coconut source)
    @_coconut_tco  #266 (line in Coconut source)
    @_coconut_match_params('2 paint, line', {"paint": 'Paint', "line": 'LineDiff', "return": 'str'})  #267 (line in Coconut source)
    def _diff_line(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #266 (line in Coconut source)

        _coconut_match_check_4 = False  # type: _coconut.bool  #266 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #266 (line in Coconut source)

        if TYPE_CHECKING:  #266 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #266 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #266 (line in Coconut source)
        if not _coconut_match_check_4:  #268 (line in Coconut source)
            if TYPE_CHECKING:  #268 (line in Coconut source)
                _coconut_match_set_name_s = _coconut_sentinel  #268 (line in Coconut source)
                s = _coconut_sentinel  #268 (line in Coconut source)
            if _coconut_match_args_len == 2:  #268 (line in Coconut source)
                _coconut_match_temp_19 = _coconut_match_args[1]  #268 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_19, LineSame):  #268 (line in Coconut source)
                    _coconut_match_temp_20 = _coconut_match_fields(_coconut_match_temp_19, LineSame, 'LineSame', 1)  #268 (line in Coconut source)
                    if _coconut_match_temp_20 is not None:  #268 (line in Coconut source)
                        _coconut_match_set_name_s = _coconut_match_temp_20[0]  #268 (line in Coconut source)
                        if not _coconut_match_kwargs:  #268 (line in Coconut source)
                            _coconut_match_check_4 = True  #268 (line in Coconut source)
            if _coconut_match_check_4:  #268 (line in Coconut source)
                s = _coconut_match_set_name_s  #268 (line in Coconut source)

                return "  " + s  #268 (line in Coconut source)

        if not _coconut_match_check_4:  #269 (line in Coconut source)
            if TYPE_CHECKING:  #269 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #269 (line in Coconut source)
                _coconut_match_set_name_paint = _coconut_sentinel  #269 (line in Coconut source)
                _coconut_match_set_name_s = _coconut_sentinel  #269 (line in Coconut source)
                paint = _coconut_sentinel  #269 (line in Coconut source)
                s = _coconut_sentinel  #269 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("paint" not in _coconut_match_kwargs):  #269 (line in Coconut source)
                _coconut_match_set_name_paint = _coconut_match_args[0]  #269 (line in Coconut source)
                _coconut_match_temp_21 = _coconut_match_args[1]  #269 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_21, LineRemoved):  #269 (line in Coconut source)
                    _coconut_match_temp_22 = _coconut_match_fields(_coconut_match_temp_21, LineRemoved, 'LineRemoved', 1)  #269 (line in Coconut source)
                    if _coconut_match_temp_22 is not None:  #269 (line in Coconut source)
                        _coconut_match_set_name_s = _coconut_match_temp_22[0]  #269 (line in Coconut source)
                        if not _coconut_match_kwargs:  #269 (line in Coconut source)
                            _coconut_match_check_4 = True  #269 (line in Coconut source)
            if _coconut_match_check_4:  #269 (line in Coconut source)
                paint = _coconut_match_set_name_paint  #269 (line in Coconut source)
                s = _coconut_match_set_name_s  #269 (line in Coconut source)

                return _coconut_tail_call_of(paint)("removed", "- " + s)  #269 (line in Coconut source)

        if not _coconut_match_check_4:  #270 (line in Coconut source)
            if TYPE_CHECKING:  #270 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #270 (line in Coconut source)
                _coconut_match_set_name_paint = _coconut_sentinel  #270 (line in Coconut source)
                _coconut_match_set_name_s = _coconut_sentinel  #270 (line in Coconut source)
                paint = _coconut_sentinel  #270 (line in Coconut source)
                s = _coconut_sentinel  #270 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("paint" not in _coconut_match_kwargs):  #270 (line in Coconut source)
                _coconut_match_set_name_paint = _coconut_match_args[0]  #270 (line in Coconut source)
                _coconut_match_temp_23 = _coconut_match_args[1]  #270 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_23, LineAdded):  #270 (line in Coconut source)
                    _coconut_match_temp_24 = _coconut_match_fields(_coconut_match_temp_23, LineAdded, 'LineAdded', 1)  #270 (line in Coconut source)
                    if _coconut_match_temp_24 is not None:  #270 (line in Coconut source)
                        _coconut_match_set_name_s = _coconut_match_temp_24[0]  #270 (line in Coconut source)
                        if not _coconut_match_kwargs:  #270 (line in Coconut source)
                            _coconut_match_check_4 = True  #270 (line in Coconut source)
            if _coconut_match_check_4:  #270 (line in Coconut source)
                paint = _coconut_match_set_name_paint  #270 (line in Coconut source)
                s = _coconut_match_set_name_s  #270 (line in Coconut source)

                return _coconut_tail_call_of(paint)("added", "+ " + s)  #270 (line in Coconut source)


# In the source:



        if _coconut_match_check_4 is False:  #266 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _diff_line:', _coconut_match_args)  #266 (line in Coconut source)




class _Note(_coconut.typing.NamedTuple("_Note", [("span", 'Span'), ("found", 'Declaration'), ("failed", 'bool'), ("lines", 'T.List[str]')])):  #276 (line in Coconut source)
    """What to show under a span of a declaration."""  #277 (line in Coconut source)


    __slots__ = ()  #276 (line in Coconut source)
    _coconut_is_data = True  #276 (line in Coconut source)
    __match_args__ = ('span', 'found', 'failed', 'lines')  #276 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #276 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #276 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #276 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #276 (line in Coconut source)
    def __eq__(self, other):  #276 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #276 (line in Coconut source)
    def __hash__(self):  #276 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #276 (line in Coconut source)
    if not TYPE_CHECKING:  #276 (line in Coconut source)
        span: Span  #276 (line in Coconut source)
        found: Declaration  #276 (line in Coconut source)
        failed: bool  #276 (line in Coconut source)
        lines: T.List[str]  #276 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #276 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #276 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #276 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #276 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #276 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (span, found, failed, lines,) = _coconut.data_field_getters(4)  #276 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #276 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('span', 'found', 'failed', 'lines'))  #276 (line in Coconut source)

def _note(span: _coconut.typing.Optional[Span], failed: bool, lines: _coconut.typing.Callable[[], T.List[str]]) -> _coconut.typing.Optional[_Note]:  #280 (line in Coconut source)
    _coconut_where_found_0 = None if span is None else readDeclaration(span)  #282 (line in Coconut source)


    return None if span is None or _coconut_where_found_0 is None else _Note(span, _coconut_where_found_0, failed, lines())  #281 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_note)  #280 (line in Coconut source)


@_coconut_tco  #285 (line in Coconut source)
def _input_note(paint: Paint, input_: Annotation) -> _coconut.typing.Optional[_Note]:  #285 (line in Coconut source)
    return _coconut_tail_call_of(_note)(input_.location, False, lambda: [paint("input", "│ " + line) for line in input_.text().split("\n")])  #286 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_input_note)  #285 (line in Coconut source)


@_coconut_tco  #289 (line in Coconut source)
def _failure_note(paint: Paint, span: _coconut.typing.Optional[Span], lines: T.List[str]) -> _coconut.typing.Optional[_Note]:  #289 (line in Coconut source)
    return _coconut_tail_call_of(_note)(span, True, lambda: ["│ " + line for line in lines])  #290 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_failure_note)  #289 (line in Coconut source)


def _by_declaration(notes: T.List[_Note]) -> _coconut.typing.Iterable[(_coconut.typing.Tuple[Declaration, T.List[_Note]])]:  #293 (line in Coconut source)
    return (  #294 (line in Coconut source)
        (map)(lambda same: (same[0].found, same), (  #297 (line in Coconut source)
        collectby(lambda note: (note.found.file, note.found.line), notes))  #295 (line in Coconut source)
        .values()))  #296 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_by_declaration)  #293 (line in Coconut source)


def _declaration_lines(paint: Paint, d: Declaration, notes: T.List[_Note]) -> T.List[str]:  #301 (line in Coconut source)
    _coconut_where_digits_0 = len(str(d.line + len(d.source) - 1))  #310 (line in Coconut source)


    return [  #302 (line in Coconut source)
        " " * (_coconut_where_digits_0 + 1) + "┏━━ {_coconut_format_0} ━━━".format(_coconut_format_0=(d.file)),  #303 (line in Coconut source)
        ] + [  #304 (line in Coconut source)
        line for n, source in enumerate(d.source, d.line)  #305 (line in Coconut source)
        for line in _source_lines(paint, _coconut_where_digits_0, n, source, [  #306 (line in Coconut source)
            note for note in notes if note.span.spanStartLine <= n <= note.span.spanEndLine])]  #307 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_declaration_lines)  #301 (line in Coconut source)


def _source_lines(paint: Paint, digits: int, n: int, source: str, notes: T.List[_Note]) -> T.List[str]:  #313 (line in Coconut source)
    """A line of the source, and the notes that go under it."""  #314 (line in Coconut source)
    _coconut_where_failed_0 = any((note.failed for note in notes))  #320 (line in Coconut source)
    _coconut_where_number_0 = "failed" if _coconut_where_failed_0 else "input" if notes else ""  #321 (line in Coconut source)
    _coconut_where_code_0 = "failed line" if _coconut_where_failed_0 else ""  #322 (line in Coconut source)


# Coverage:


    return ["{_coconut_format_0} ┃ {_coconut_format_1}".format(_coconut_format_0=(paint(_coconut_where_number_0, str(n).rjust(digits))), _coconut_format_1=(paint(_coconut_where_code_0, source))).rstrip(),] + [  #315 (line in Coconut source)
        "{_coconut_format_0} ┃ {_coconut_format_1}{_coconut_format_2}".format(_coconut_format_0=(' ' * digits), _coconut_format_1=(' ' * (note.span.spanStartColumn - 1)), _coconut_format_2=(line))  #316 (line in Coconut source)
        for note in notes if note.span.spanEndLine == n  #317 (line in Coconut source)
        for line in ([paint("failed", "^" * max(1, note.span.spanEndColumn - note.span.spanStartColumn)),] if note.failed else []) + note.lines]  #318 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_source_lines)  #313 (line in Coconut source)


def _percent(p: CoverPercentage) -> str:  #328 (line in Coconut source)
    return "{_coconut_format_0:.0f}%".format(_coconut_format_0=(p))  #328 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_percent)  #328 (line in Coconut source)


@_coconut_tco  #331 (line in Coconut source)
def _percent_of(report: Report[T.Any], l: Label[int]) -> str:  #331 (line in Coconut source)
    return _coconut_tail_call_of(_percent)(coverPercentage(report.reportTests, l.labelAnnotation))  #332 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_percent_of)  #331 (line in Coconut source)


def _coverage_lines(paint: Paint, report: Report[T.Any]) -> T.List[str]:  #335 (line in Coconut source)
    _coconut_where_labels_0 = list(report.reportCoverage.values())  #340 (line in Coconut source)
    _coconut_where_covering_0 = max((len(_percent_of(report, l)) for l in _coconut_where_labels_0), default=0)  #341 (line in Coconut source)
    _coconut_where_least_0 = max((len(_percent(l.labelMinimum)) for l in _coconut_where_labels_0 if l.labelMinimum > 0), default=0)  #342 (line in Coconut source)
    _coconut_where_name_0 = max((len(l.labelName) for l in _coconut_where_labels_0), default=0)  #343 (line in Coconut source)


    return [  #336 (line in Coconut source)
        _label_line(paint, report, l, _coconut_where_covering_0, _coconut_where_least_0, _coconut_where_name_0)  #337 (line in Coconut source)
        for l in sorted(_coconut_where_labels_0, key=(lambda l: tuple(l.labelLocation or ())))]  #338 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coverage_lines)  #335 (line in Coconut source)


@_coconut_tco  #346 (line in Coconut source)
def _label_line(  #346 (line in Coconut source)
    paint: Paint, report: Report[T.Any], l: Label[int], covering: int, least: int, name: int  #347 (line in Coconut source)
    ) -> str:  #348 (line in Coconut source)
    """A label, with a bar for how many of the tests it covers, and how many it should."""  #349 (line in Coconut source)
    covered = labelCovered(report.reportTests, l)  #350 (line in Coconut source)
    shade = (lambda text: text) if covered else _coconut_partial(paint, "coverage")  #351 (line in Coconut source)
    minimum = (  #352 (line in Coconut source)
        "" if least == 0  #353 (line in Coconut source)
        else " ✗ {_coconut_format_0}".format(_coconut_format_0=(_percent(l.labelMinimum).rjust(least))) if not covered  #354 (line in Coconut source)
        else " " * (3 + least) if l.labelMinimum <= 0  #355 (line in Coconut source)
        else " ✓ {_coconut_format_0}".format(_coconut_format_0=(_percent(l.labelMinimum).rjust(least))))  #356 (line in Coconut source)
    percentage = coverPercentage(report.reportTests, l.labelAnnotation)  #358 (line in Coconut source)
    return _coconut_tail_call_of((  #359 (line in Coconut source)
        ("  " if covered else paint("coverage", "⚠ "))  #360 (line in Coconut source)
        + " ".join([  #361 (line in Coconut source)
            shade(l.labelName.ljust(name)),  #362 (line in Coconut source)
            shade(_percent(percentage).rjust(covering)),  #363 (line in Coconut source)
            _cover_bar(paint, percentage, l.labelMinimum)  #364 (line in Coconut source)
        ]) + shade(minimum)  #365 (line in Coconut source)
        ).rstrip)()  #366 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_label_line)  #346 (line in Coconut source)


_bar_parts = "·▏▎▍▌▋▊▉"  #369 (line in Coconut source)


def _cover_bar(paint: Paint, percentage: CoverPercentage, minimum: CoverPercentage) -> str:  #372 (line in Coconut source)
    """A bar 20 wide, whose empty part goes up to the minimum in another color."""  #373 (line in Coconut source)
    _coconut_where_width_0 = percentage / 100 * 20  #380 (line in Coconut source)
    _coconut_where_full_0 = int(_coconut_where_width_0)  #381 (line in Coconut source)
    _coconut_where_part_0 = int((_coconut_where_width_0 - _coconut_where_full_0) * len(_bar_parts))  #382 (line in Coconut source)
    _coconut_where_empty_0 = 20 - _coconut_where_full_0 - 1  #383 (line in Coconut source)
    _coconut_where_missing_0 = max(0, int(minimum / 100 * 20) - _coconut_where_full_0 - 1)  #384 (line in Coconut source)


# Groups:


    return (  #374 (line in Coconut source)
        "█" *  #375 (line in Coconut source)
        _coconut_where_full_0 + ("" if _coconut_where_empty_0 < 0 else _bar_parts[_coconut_where_part_0] if _coconut_where_part_0 else paint("failed" if _coconut_where_missing_0 else "fill", _bar_parts[0]))  #376 (line in Coconut source)
        + paint("failed", _bar_parts[0] * _coconut_where_missing_0)  #377 (line in Coconut source)
        + paint("fill", _bar_parts[0] * (_coconut_where_empty_0 - _coconut_where_missing_0)))  #378 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_cover_bar)  #372 (line in Coconut source)


def renderSummary(paint: Paint, summary: Summary) -> str:  #390 (line in Coconut source)
    """
    renderSummary :: MonadIO m => UseColor -> Summary -> m String
    """  #393 (line in Coconut source)
    _coconut_where_done_0 = summaryCompleted(summary)  #397 (line in Coconut source)
    _coconut_where_complete_0 = _coconut_where_done_0 == summaryTotal(summary)  #398 (line in Coconut source)
    _coconut_where_progress_0 = [] if _coconut_where_complete_0 else ["{_coconut_format_0}/{_coconut_format_1} complete".format(_coconut_format_0=(_coconut_where_done_0), _coconut_format_1=(summaryTotal(summary))),]  #399 (line in Coconut source)
    _coconut_where_counts_0 = ["{_coconut_format_0} {_coconut_format_1}".format(_coconut_format_0=(n), _coconut_format_1=(what)) for n, what in [  #400 (line in Coconut source)
        (summary.summaryFailed, "failed"),  #401 (line in Coconut source)
        (summary.summaryGaveUp, "gave up"),  #402 (line in Coconut source)
        (summary.summaryOK if _coconut_where_complete_0 else 0, "succeeded")  #403 (line in Coconut source)
        ] if n > 0] or (["no properties",] if _coconut_where_complete_0 else [])  #404 (line in Coconut source)
    _coconut_where_style_0, _coconut_where_icon_0 = (  #405 (line in Coconut source)
        ("failed", "✗") if summary.summaryFailed  #406 (line in Coconut source)
        else ("gave up", "⚐") if summary.summaryGaveUp  #407 (line in Coconut source)
        else ("ok", "✓") if  #408 (line in Coconut source)
        _coconut_where_complete_0 else ("", "○"))  #409 (line in Coconut source)


    return "\n".join(_indented(_under_icon(paint, _coconut_where_style_0, _coconut_where_icon_0, [  #394 (line in Coconut source)
        ": ".join([*_coconut_where_progress_0, *([", ".join(_coconut_where_counts_0),] if _coconut_where_counts_0 else [])]) + ("." if _coconut_where_complete_0 else " (running)"),])))  #395 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(renderSummary)  #390 (line in Coconut source)


__all__ = [  #413 (line in Coconut source)
    "FailureReport",  #414 (line in Coconut source)
    "Progress",  #415 (line in Coconut source)
    "Running",  #416 (line in Coconut source)
    "Shrinking",  #417 (line in Coconut source)
    "Result",  #418 (line in Coconut source)
    "Failed",  #419 (line in Coconut source)
    "GaveUp",  #420 (line in Coconut source)
    "OK",  #421 (line in Coconut source)
    "Report",  #422 (line in Coconut source)
    "Summary",  #423 (line in Coconut source)
    "fromResult",  #424 (line in Coconut source)
    "summaryCompleted",  #425 (line in Coconut source)
    "summaryTotal",  #426 (line in Coconut source)
    "mkFailure",  #427 (line in Coconut source)
    "journalLogs",  #428 (line in Coconut source)
    "Paint",  #429 (line in Coconut source)
    "paintColor",  #430 (line in Coconut source)
    "paintNothing",  #431 (line in Coconut source)
    "renderProgress",  #432 (line in Coconut source)
    "renderResult",  #433 (line in Coconut source)
    "renderSummary"]  #434 (line in Coconut source)
