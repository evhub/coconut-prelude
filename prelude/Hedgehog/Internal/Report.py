#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x4e87db7b

# Compiled with Coconut version 3.4.0-post_dev142
# This file was compiled from ../../../prelude-source/Hedgehog/Internal/Report.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Hedgehog.Internal.Report: what a run of a property found, and how it's shown.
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
from __coconut__ import *  # pyright: ignore[reportAssignmentType, reportWildcardImportFromLibrary]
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



if TYPE_CHECKING:  #5 (line in Coconut source)
    import typing as T  #5 (line in Coconut source)
else:  #5 (line in Coconut source)
    try:  #5 (line in Coconut source)
        T = _coconut.typing  #5 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #5 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #5 (line in Coconut source)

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
from prelude.Hedgehog.Internal.Seed import Seed  #21 (line in Coconut source)
from prelude.Hedgehog.Internal.Show import LineAdded  #22 (line in Coconut source)
from prelude.Hedgehog.Internal.Show import LineDiff  #22 (line in Coconut source)
from prelude.Hedgehog.Internal.Show import LineRemoved  #22 (line in Coconut source)
from prelude.Hedgehog.Internal.Show import LineSame  #22 (line in Coconut source)
from prelude.Hedgehog.Internal.Show import toLineDiff  #22 (line in Coconut source)
from prelude.Hedgehog.Internal.Source import Declaration  #29 (line in Coconut source)
from prelude.Hedgehog.Internal.Source import Span  #29 (line in Coconut source)
from prelude.Hedgehog.Internal.Source import readDeclaration  #29 (line in Coconut source)


# What was found:


class FailureReport(_coconut.NamedTuple("FailureReport", [("failureShrinks", 'int'), ("failureShrinkPath", 'T.Tuple[int, ...]'), ("failureCoverage", '_coconut.typing.Optional[Coverage[int]]'), ("failureAnnotations", 'T.List[Annotation]'), ("failureLocation", '_coconut.typing.Optional[Span]'), ("failureMessage", 'str'), ("failureDiff", '_coconut.typing.Optional[Diff]'), ("failureFootnotes", 'T.List[str]')])):  #35 (line in Coconut source)
    """
    data FailureReport
    -- a failure, after how many shrinks, and what was logged on the way
    """  #48 (line in Coconut source)


    __slots__ = ()  #35 (line in Coconut source)
    _coconut_is_data = True  #35 (line in Coconut source)
    __match_args__ = ('failureShrinks', 'failureShrinkPath', 'failureCoverage', 'failureAnnotations', 'failureLocation', 'failureMessage', 'failureDiff', 'failureFootnotes')  #35 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #35 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #35 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #35 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #35 (line in Coconut source)
    def __eq__(self, other):  #35 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #35 (line in Coconut source)
    def __hash__(self):  #35 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #35 (line in Coconut source)
    if not TYPE_CHECKING:  #35 (line in Coconut source)
        failureShrinks: int  #35 (line in Coconut source)
        failureShrinkPath: T.Tuple[int, ...]  #35 (line in Coconut source)
        failureCoverage: _coconut.typing.Optional[Coverage[int]]  #35 (line in Coconut source)
        failureAnnotations: T.List[Annotation]  #35 (line in Coconut source)
        failureLocation: _coconut.typing.Optional[Span]  #35 (line in Coconut source)
        failureMessage: str  #35 (line in Coconut source)
        failureDiff: _coconut.typing.Optional[Diff]  #35 (line in Coconut source)
        failureFootnotes: T.List[str]  #35 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #35 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #35 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #35 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #35 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #35 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (failureShrinks, failureShrinkPath, failureCoverage, failureAnnotations, failureLocation, failureMessage, failureDiff, failureFootnotes,) = _coconut.data_field_getters(8)  #35 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #35 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('failureShrinks', 'failureShrinkPath', 'failureCoverage', 'failureAnnotations', 'failureLocation', 'failureMessage', 'failureDiff', 'failureFootnotes'))  #35 (line in Coconut source)

class _coconut_union_Progress(_coconut.union_base):  #51 (line in Coconut source)
    """
    data Progress = Running | Shrinking FailureReport
    """  #54 (line in Coconut source)
    __slots__ = ()  #51 (line in Coconut source)
    if TYPE_CHECKING:  #51 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[Running], _coconut.typing.Type[Shrinking]], ...]]'  #51 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_Progress]]'  #51 (line in Coconut source)
    else:  #51 (line in Coconut source)
        _coconut_union_variants = ('Running', 'Shrinking')  #51 (line in Coconut source)
if not TYPE_CHECKING: _coconut_union_Progress = _coconut.class_named(_coconut_py_str('Progress'))(_coconut_union_Progress)  #51 (line in Coconut source)
class Running(_coconut_union_Progress, _coconut.collections.namedtuple("Running", ()), _coconut.union_variant):  #55 (line in Coconut source)
    __slots__ = ()  #55 (line in Coconut source)
    _coconut_is_data = True  #55 (line in Coconut source)
    __match_args__ = ()  #55 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #55 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #55 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #55 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #55 (line in Coconut source)
    def __eq__(self, other):  #55 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #55 (line in Coconut source)
    def __hash__(self):  #55 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #55 (line in Coconut source)
    if not TYPE_CHECKING:  #55 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #55 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #55 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #55 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #55 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #55 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #55 (line in Coconut source)

class Shrinking(_coconut_union_Progress, _coconut.NamedTuple("Shrinking", [("failure", 'FailureReport')]), _coconut.union_variant):  #56 (line in Coconut source)
    __slots__ = ()  #56 (line in Coconut source)
    _coconut_is_data = True  #56 (line in Coconut source)
    __match_args__ = ('failure',)  #56 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #56 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #56 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #56 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #56 (line in Coconut source)
    def __eq__(self, other):  #56 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #56 (line in Coconut source)
    def __hash__(self):  #56 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #56 (line in Coconut source)
    if not TYPE_CHECKING:  #56 (line in Coconut source)
        failure: FailureReport  #56 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #56 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #56 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #56 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #56 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #56 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (failure,) = _coconut.data_field_getters(1)  #56 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #56 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('failure',))  #56 (line in Coconut source)


if TYPE_CHECKING:  #51 (line in Coconut source)
    Progress: _coconut.typing.TypeAlias = Running | Shrinking  #51 (line in Coconut source)
else:  #51 (line in Coconut source)
    _coconut_union_Progress.__union_variants__ = (Running, Shrinking)  #51 (line in Coconut source)
    _coconut_union_Progress.__union__ = _coconut_union_Progress  #51 (line in Coconut source)
    Progress = _coconut_union_Progress  #51 (line in Coconut source)

class _coconut_union_Result(_coconut.union_base):  #59 (line in Coconut source)
    """
    data Result = Failed FailureReport | GaveUp | OK
    """  #62 (line in Coconut source)
    __slots__ = ()  #59 (line in Coconut source)
    if TYPE_CHECKING:  #59 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[Failed], _coconut.typing.Type[GaveUp], _coconut.typing.Type[OK]], ...]]'  #59 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_Result]]'  #59 (line in Coconut source)
    else:  #59 (line in Coconut source)
        _coconut_union_variants = ('Failed', 'GaveUp', 'OK')  #59 (line in Coconut source)
if not TYPE_CHECKING: _coconut_union_Result = _coconut.class_named(_coconut_py_str('Result'))(_coconut_union_Result)  #59 (line in Coconut source)
class Failed(_coconut_union_Result, _coconut.NamedTuple("Failed", [("failure", 'FailureReport')]), _coconut.union_variant):  #63 (line in Coconut source)
    __slots__ = ()  #63 (line in Coconut source)
    _coconut_is_data = True  #63 (line in Coconut source)
    __match_args__ = ('failure',)  #63 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #63 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #63 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #63 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #63 (line in Coconut source)
    def __eq__(self, other):  #63 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #63 (line in Coconut source)
    def __hash__(self):  #63 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #63 (line in Coconut source)
    if not TYPE_CHECKING:  #63 (line in Coconut source)
        failure: FailureReport  #63 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #63 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #63 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #63 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #63 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #63 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (failure,) = _coconut.data_field_getters(1)  #63 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #63 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('failure',))  #63 (line in Coconut source)
class GaveUp(_coconut_union_Result, _coconut.collections.namedtuple("GaveUp", ()), _coconut.union_variant):  #64 (line in Coconut source)
    __slots__ = ()  #64 (line in Coconut source)
    _coconut_is_data = True  #64 (line in Coconut source)
    __match_args__ = ()  #64 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #64 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #64 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #64 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #64 (line in Coconut source)
    def __eq__(self, other):  #64 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #64 (line in Coconut source)
    def __hash__(self):  #64 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #64 (line in Coconut source)
    if not TYPE_CHECKING:  #64 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #64 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #64 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #64 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #64 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #64 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #64 (line in Coconut source)

class OK(_coconut_union_Result, _coconut.collections.namedtuple("OK", ()), _coconut.union_variant):  #65 (line in Coconut source)
    __slots__ = ()  #65 (line in Coconut source)
    _coconut_is_data = True  #65 (line in Coconut source)
    __match_args__ = ()  #65 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #65 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #65 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #65 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #65 (line in Coconut source)
    def __eq__(self, other):  #65 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #65 (line in Coconut source)
    def __hash__(self):  #65 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #65 (line in Coconut source)
    if not TYPE_CHECKING:  #65 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #65 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #65 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #65 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #65 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #65 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #65 (line in Coconut source)



if TYPE_CHECKING:  #59 (line in Coconut source)
    Result: _coconut.typing.TypeAlias = Failed | GaveUp | OK  #59 (line in Coconut source)
else:  #59 (line in Coconut source)
    _coconut_union_Result.__union_variants__ = (Failed, GaveUp, OK)  #59 (line in Coconut source)
    _coconut_union_Result.__union__ = _coconut_union_Result  #59 (line in Coconut source)
    Result = _coconut_union_Result  #59 (line in Coconut source)

_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #68 (line in Coconut source)
if TYPE_CHECKING:  #68 (line in Coconut source)
    class _coconut_data_fields_Report(_coconut.typing.Tuple['int', 'int', 'Coverage[int]', 'Seed', '_coconut_typevar_A_0'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_0]):  #68 (line in Coconut source)
        __match_args__ = ('reportTests', 'reportDiscards', 'reportCoverage', 'reportSeed', 'reportStatus')  #68 (line in Coconut source)
        def __new__(cls,  #68 (line in Coconut source)
            reportTests: 'int',  #69 (line in Coconut source)
            reportDiscards: 'int',  #70 (line in Coconut source)
            reportCoverage: 'Coverage[int]',  #71 (line in Coconut source)
            reportSeed: 'Seed',  #72 (line in Coconut source)
            reportStatus: '_coconut_typevar_A_0'):  #73 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #68 (line in Coconut source)
        @_coconut.property  #68 (line in Coconut source)
        def reportTests(self) -> 'int':  #68 (line in Coconut source)
            raise _coconut.NotImplementedError()  #68 (line in Coconut source)
        @_coconut.property  #68 (line in Coconut source)
        def reportDiscards(self) -> 'int':  #68 (line in Coconut source)
            raise _coconut.NotImplementedError()  #68 (line in Coconut source)
        @_coconut.property  #68 (line in Coconut source)
        def reportCoverage(self) -> 'Coverage[int]':  #68 (line in Coconut source)
            raise _coconut.NotImplementedError()  #68 (line in Coconut source)
        @_coconut.property  #68 (line in Coconut source)
        def reportSeed(self) -> 'Seed':  #68 (line in Coconut source)
            raise _coconut.NotImplementedError()  #68 (line in Coconut source)
        @_coconut.property  #68 (line in Coconut source)
        def reportStatus(self) -> '_coconut_typevar_A_0':  #68 (line in Coconut source)
            raise _coconut.NotImplementedError()  #68 (line in Coconut source)
else:  #68 (line in Coconut source)
    class _coconut_data_fields_Report(_coconut.NamedTuple("Report", [("reportTests", 'int'), ("reportDiscards", 'int'), ("reportCoverage", 'Coverage[int]'), ("reportSeed", 'Seed'), ("reportStatus", '_coconut_typevar_A_0')]), _coconut.typing.Generic[_coconut_typevar_A_0]):  #68 (line in Coconut source)
        __slots__ = ()  #68 (line in Coconut source)
class Report(_coconut_data_fields_Report[_coconut_typevar_A_0], _coconut.typing.Generic[_coconut_typevar_A_0]):  #68 (line in Coconut source)
    """
    data Report a
    -- a is Progress or Result
    """  #78 (line in Coconut source)


    __slots__ = ()  #68 (line in Coconut source)
    _coconut_is_data = True  #68 (line in Coconut source)
    __match_args__ = ('reportTests', 'reportDiscards', 'reportCoverage', 'reportSeed', 'reportStatus')  #68 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #68 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #68 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #68 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #68 (line in Coconut source)
    def __eq__(self, other):  #68 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #68 (line in Coconut source)
    def __hash__(self):  #68 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #68 (line in Coconut source)
    if not TYPE_CHECKING:  #68 (line in Coconut source)
        reportTests: int  #68 (line in Coconut source)
        reportDiscards: int  #68 (line in Coconut source)
        reportCoverage: Coverage[int]  #68 (line in Coconut source)
        reportSeed: Seed  #68 (line in Coconut source)
        reportStatus: _coconut_typevar_A_0  #68 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #68 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #68 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #68 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #68 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #68 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #68 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (reportTests, reportDiscards, reportCoverage, reportSeed, reportStatus,) = _coconut.data_field_getters(5)  #68 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #68 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('reportTests', 'reportDiscards', 'reportCoverage', 'reportSeed', 'reportStatus'))  #68 (line in Coconut source)

class Summary(_coconut.NamedTuple("Summary", [("summaryWaiting", 'int'), ("summaryRunning", 'int'), ("summaryFailed", 'int'), ("summaryGaveUp", 'int'), ("summaryOK", 'int')])):  #81 (line in Coconut source)
    """
    data Summary
    -- how many of a group's properties are at each stage
    """  #91 (line in Coconut source)

    __slots__ = ()  #81 (line in Coconut source)
    _coconut_is_data = True  #81 (line in Coconut source)
    __match_args__ = ('summaryWaiting', 'summaryRunning', 'summaryFailed', 'summaryGaveUp', 'summaryOK')  #81 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #81 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #81 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #81 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #81 (line in Coconut source)
    def __eq__(self, other):  #81 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #81 (line in Coconut source)
    def __hash__(self):  #81 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #81 (line in Coconut source)
    if not TYPE_CHECKING:  #81 (line in Coconut source)
        summaryWaiting: int  #81 (line in Coconut source)
        summaryRunning: int  #81 (line in Coconut source)
        summaryFailed: int  #81 (line in Coconut source)
        summaryGaveUp: int  #81 (line in Coconut source)
        summaryOK: int  #81 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #81 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #81 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #81 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #81 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #81 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (summaryWaiting, summaryRunning, summaryFailed, summaryGaveUp, summaryOK,) = _coconut.data_field_getters(5)  #81 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #81 (line in Coconut source)
    def __new__(cls,  #81 (line in Coconut source)
        summaryWaiting: int=0,  #82 (line in Coconut source)
        summaryRunning: int=0,  #83 (line in Coconut source)
        summaryFailed: int=0,  #84 (line in Coconut source)
        summaryGaveUp: int=0,  #85 (line in Coconut source)
        summaryOK: int=0):  #86 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (summaryWaiting, summaryRunning, summaryFailed, summaryGaveUp, summaryOK))  #81 (line in Coconut source)
    if not TYPE_CHECKING:  #81 (line in Coconut source)
        _coconut_data_defaults = {0: __new__.__defaults__[0], 1: __new__.__defaults__[1], 2: __new__.__defaults__[2], 3: __new__.__defaults__[3], 4: __new__.__defaults__[4]}  #81 (line in Coconut source)
        _field_defaults = {"summaryWaiting": __new__.__defaults__[0], "summaryRunning": __new__.__defaults__[1], "summaryFailed": __new__.__defaults__[2], "summaryGaveUp": __new__.__defaults__[3], "summaryOK": __new__.__defaults__[4]}  #81 (line in Coconut source)

    def __mappend__(self, other: Summary) -> Summary:  #93 (line in Coconut source)
        return Summary(  #93 (line in Coconut source)
            *map((_coconut.operator.add), tuple(self), tuple(other)))  #94 (line in Coconut source)


    @staticmethod  #97 (line in Coconut source)
    def __mempty__() -> Summary:  #98 (line in Coconut source)
        return Summary()  #98 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('summaryWaiting', 'summaryRunning', 'summaryFailed', 'summaryGaveUp', 'summaryOK'))  #98 (line in Coconut source)

if TYPE_CHECKING:  #101 (line in Coconut source)
    def fromResult(result: Result) -> Summary:  #101 (line in Coconut source)
        """
    fromResult :: Result -> Summary
    """  #101 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_0() -> None:  #101 (line in Coconut source)
            if _coconut.isinstance(result, Failed) or _coconut.isinstance(result, GaveUp) or _coconut.isinstance(result, OK):  #101 (line in Coconut source)
                pass  #101 (line in Coconut source)
            else:  #101 (line in Coconut source)
                _coconut.match_must_be_total(result)  #101 (line in Coconut source)
        if _coconut.isinstance(result, Failed):  #106 (line in Coconut source)
            return Summary(summaryFailed=1)  #106 (line in Coconut source)
        if _coconut.isinstance(result, GaveUp):  #107 (line in Coconut source)
            return Summary(summaryGaveUp=1)  #107 (line in Coconut source)
        if _coconut.isinstance(result, OK):  #108 (line in Coconut source)
            return Summary(summaryOK=1)  #108 (line in Coconut source)


        raise _coconut.NotImplementedError  #101 (line in Coconut source)
else:  #101 (line in Coconut source)
    @_coconut_match_params('1 result', {"result": 'Result', "return": 'Summary'})  #101 (line in Coconut source)
    def fromResult(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #101 (line in Coconut source)
        """
    fromResult :: Result -> Summary
    """  #101 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #101 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #101 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #101 (line in Coconut source)
        if not _coconut_match_check_0:  #106 (line in Coconut source)
            if _coconut_match_args_len == 1:  #106 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[0]  #106 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_0, Failed):  #106 (line in Coconut source)
                    _coconut_match_temp_1 = _coconut_match_temp_0 if _coconut_type(_coconut_match_temp_0) is Failed and _coconut.len(_coconut_match_temp_0) == 1 else _coconut_match_data_fields(_coconut_match_temp_0, Failed, 'Failed', 1)  #106 (line in Coconut source)
                    if _coconut_match_temp_1 is not None:  #106 (line in Coconut source)
                        if not _coconut_match_kwargs:  #106 (line in Coconut source)
                            _coconut_match_check_0 = True  #106 (line in Coconut source)
            if _coconut_match_check_0:  #106 (line in Coconut source)

                return Summary(summaryFailed=1)  #106 (line in Coconut source)

        if not _coconut_match_check_0:  #107 (line in Coconut source)
            if _coconut_match_args_len == 1:  #107 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_args[0]  #107 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_2, GaveUp):  #107 (line in Coconut source)
                    _coconut_match_temp_3 = _coconut_match_temp_2 if _coconut_type(_coconut_match_temp_2) is GaveUp and _coconut.len(_coconut_match_temp_2) == 0 else _coconut_match_data_fields(_coconut_match_temp_2, GaveUp, 'GaveUp', 0)  #107 (line in Coconut source)
                    if _coconut_match_temp_3 is not None:  #107 (line in Coconut source)
                        if not _coconut_match_kwargs:  #107 (line in Coconut source)
                            _coconut_match_check_0 = True  #107 (line in Coconut source)
            if _coconut_match_check_0:  #107 (line in Coconut source)

                return Summary(summaryGaveUp=1)  #107 (line in Coconut source)

        if not _coconut_match_check_0:  #108 (line in Coconut source)
            if _coconut_match_args_len == 1:  #108 (line in Coconut source)
                _coconut_match_temp_4 = _coconut_match_args[0]  #108 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_4, OK):  #108 (line in Coconut source)
                    _coconut_match_temp_5 = _coconut_match_temp_4 if _coconut_type(_coconut_match_temp_4) is OK and _coconut.len(_coconut_match_temp_4) == 0 else _coconut_match_data_fields(_coconut_match_temp_4, OK, 'OK', 0)  #108 (line in Coconut source)
                    if _coconut_match_temp_5 is not None:  #108 (line in Coconut source)
                        if not _coconut_match_kwargs:  #108 (line in Coconut source)
                            _coconut_match_check_0 = True  #108 (line in Coconut source)
            if _coconut_match_check_0:  #108 (line in Coconut source)

                return Summary(summaryOK=1)  #108 (line in Coconut source)



        if _coconut_match_check_0 is False:  #101 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def fromResult', _coconut_match_args, _coconut_match_kwargs)  #101 (line in Coconut source)




def summaryCompleted(summary: Summary) -> int:  #111 (line in Coconut source)
    """
    summaryCompleted :: Summary -> PropertyCount
    """  #114 (line in Coconut source)
    return summary.summaryFailed + summary.summaryGaveUp + summary.summaryOK  #115 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(summaryCompleted)  #111 (line in Coconut source)


def summaryTotal(summary: Summary) -> int:  #118 (line in Coconut source)
    """
    summaryTotal :: Summary -> PropertyCount
    """  #121 (line in Coconut source)
    return sum(tuple(summary))  #122 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(summaryTotal)  #118 (line in Coconut source)


def mkFailure(  #125 (line in Coconut source)
    shrinks: int,  #126 (line in Coconut source)
    path: T.Tuple[int, ...],  #127 (line in Coconut source)
    coverage: _coconut.typing.Optional[Coverage[int]],  #128 (line in Coconut source)
    failed: Failure,  #129 (line in Coconut source)
    journal: Journal  #130 (line in Coconut source)
    ) -> FailureReport:  #131 (line in Coconut source)
    """The report of a failure, from the journal of its test."""  #132 (line in Coconut source)
    _coconut_where_logs_0 = journalLogs(journal)  #143 (line in Coconut source)


    return FailureReport(  #133 (line in Coconut source)
        shrinks,  #134 (line in Coconut source)
        path,  #135 (line in Coconut source)
        coverage,  #136 (line in Coconut source)
        [log for log in _coconut_where_logs_0 if (isinstance)(log, Annotation)],  #137 (line in Coconut source)
        failed.failureLocation,  #138 (line in Coconut source)
        failed.failureMessage,  #139 (line in Coconut source)
        failed.failureDiff,  #140 (line in Coconut source)
        [log.text() for log in _coconut_where_logs_0 if (isinstance)(log, Footnote)])  #141 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(mkFailure)  #125 (line in Coconut source)


def journalLogs(journal: Journal) -> T.List[T.Any]:  #146 (line in Coconut source)
    """
    journalLogs :: Journal -> [Log]
    """  #149 (line in Coconut source)
    return ([_coconut_obj[0] for _coconut_obj in (takewhile)(((lambda _: _ != ()) if TYPE_CHECKING else _coconut_implicit_lambda(lambda _=None: _ != ())), iterate(_coconut.operator.itemgetter((1)), journal))])[::-1]  #150 (line in Coconut source)


# Showing it. Text is made of lines, colored by a Paint: a function from the
#  name of a style and some text.

if not TYPE_CHECKING: _coconut_lazy_annotate_def(journalLogs)  #146 (line in Coconut source)


if TYPE_CHECKING:  #156 (line in Coconut source)
    Paint = _coconut.TypeAliasType("Paint", '_coconut.typing.Callable[[str, str], str]')  # type: _coconut.typing.TypeAlias  #156 (line in Coconut source)
else:  #156 (line in Coconut source)
    Paint = _coconut_type_alias('Paint', '_coconut.typing.Callable[[str, str], str]', _coconut.globals())  #156 (line in Coconut source)


_codes: T.Dict[str, str] = {  #158 (line in Coconut source)
    "failed": "91",  #159 (line in Coconut source)
    "gave up": "33",  #160 (line in Coconut source)
    "ok": "32",  #161 (line in Coconut source)
    "coverage": "33",  #162 (line in Coconut source)
    "fill": "90",  #163 (line in Coconut source)
    "input": "35",  #164 (line in Coconut source)
    "failed line": "91;1",  #165 (line in Coconut source)
    "removed": "31", "added": "32"}  #166 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #158 (line in Coconut source)


def paintColor(style: str, text: str) -> str:  #170 (line in Coconut source)
    """For a terminal."""  #171 (line in Coconut source)
    return f"\x1b[{_codes[style]}m{text}\x1b[0m" if style in _codes and text else text  #172 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(paintColor)  #170 (line in Coconut source)


def paintNothing(style: str, text: str) -> str:  #175 (line in Coconut source)
    """For a file."""  #176 (line in Coconut source)
    return text  #177 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(paintNothing)  #175 (line in Coconut source)


def _count(n: int, noun: str) -> str:  #180 (line in Coconut source)
    return f"{n} {noun}" + ("" if n == 1 else "s")  #180 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_count)  #180 (line in Coconut source)


def _name(name: _coconut.typing.Optional[PropertyName]) -> str:  #183 (line in Coconut source)
    return ("<interactive> " if name is None else name and name + " ")  #184 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_name)  #183 (line in Coconut source)


def _at(span: _coconut.typing.Optional[Span]) -> str:  #188 (line in Coconut source)
    return (""  #189 (line in Coconut source)
        if span is None  #190 (line in Coconut source)
        else f"at {span.spanFile}:{span.spanStartLine}:{span.spanStartColumn}")  #191 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_at)  #188 (line in Coconut source)


if TYPE_CHECKING:  #195 (line in Coconut source)
    def _shrinks_and_discards(shrinks: int, discards: int) -> str:  #195 (line in Coconut source)

        if shrinks == 0 and discards == 0:  #197 (line in Coconut source)
            return ""  #197 (line in Coconut source)
        if shrinks == 0:  #198 (line in Coconut source)
            return " and " + _count(discards, "discard")  #198 (line in Coconut source)
        if discards == 0:  #199 (line in Coconut source)
            return " and " + _count(shrinks, "shrink")  #199 (line in Coconut source)
        return (  #200 (line in Coconut source)
            f", {_count(shrinks, 'shrink')} and {_count(discards, 'discard')}")  #201 (line in Coconut source)


else:  #195 (line in Coconut source)
    @_coconut_match_params('0 shrinks, discards', {"shrinks": 'int', "discards": 'int', "return": 'str'})  #195 (line in Coconut source)
    def _shrinks_and_discards(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #195 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #195 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #195 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #195 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #195 (line in Coconut source)
        if not _coconut_match_check_1:  #197 (line in Coconut source)
            if _coconut_match_args_len == 2:  #197 (line in Coconut source)
                if (_coconut_match_args[0] == 0) and (_coconut_match_args[1] == 0):  #197 (line in Coconut source)
                    if not _coconut_match_kwargs:  #197 (line in Coconut source)
                        _coconut_match_check_1 = True  #197 (line in Coconut source)
            if _coconut_match_check_1:  #197 (line in Coconut source)

                return ""  #197 (line in Coconut source)

        if not _coconut_match_check_1:  #198 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #198 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("discards" in _coconut_match_kwargs)):  #198 (line in Coconut source)
                if _coconut_match_args[0] == 0:  #198 (line in Coconut source)
                    _coconut_match_temp_6 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("discards")  #198 (line in Coconut source)
                    _coconut_match_set_name_discards = _coconut_match_temp_6  #198 (line in Coconut source)
                    if not _coconut_match_kwargs:  #198 (line in Coconut source)
                        _coconut_match_check_1 = True  #198 (line in Coconut source)
            if _coconut_match_check_1:  #198 (line in Coconut source)
                discards = _coconut_match_set_name_discards  #198 (line in Coconut source)

                return " and " + _count(discards, "discard")  #198 (line in Coconut source)

        if not _coconut_match_check_1:  #199 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #199 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("shrinks" not in _coconut_match_kwargs):  #199 (line in Coconut source)
                if _coconut_match_args[1] == 0:  #199 (line in Coconut source)
                    _coconut_match_set_name_shrinks = _coconut_match_args[0]  #199 (line in Coconut source)
                    if not _coconut_match_kwargs:  #199 (line in Coconut source)
                        _coconut_match_check_1 = True  #199 (line in Coconut source)
            if _coconut_match_check_1:  #199 (line in Coconut source)
                shrinks = _coconut_match_set_name_shrinks  #199 (line in Coconut source)

                return " and " + _count(shrinks, "shrink")  #199 (line in Coconut source)

        if not _coconut_match_check_1:  #200 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #200 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("shrinks" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("discards" in _coconut_match_kwargs)):  #200 (line in Coconut source)
                _coconut_match_temp_7 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("shrinks")  #200 (line in Coconut source)
                _coconut_match_temp_8 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("discards")  #200 (line in Coconut source)
                _coconut_match_set_name_shrinks = _coconut_match_temp_7  #200 (line in Coconut source)
                _coconut_match_set_name_discards = _coconut_match_temp_8  #200 (line in Coconut source)
                if not _coconut_match_kwargs:  #200 (line in Coconut source)
                    _coconut_match_check_1 = True  #200 (line in Coconut source)
            if _coconut_match_check_1:  #200 (line in Coconut source)
                shrinks = _coconut_match_set_name_shrinks  #200 (line in Coconut source)
                discards = _coconut_match_set_name_discards  #200 (line in Coconut source)

                return (f", {_count(shrinks, 'shrink')} and {_count(discards, 'discard')}")  #201 (line in Coconut source)



        if _coconut_match_check_1 is False:  #195 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _shrinks_and_discards', _coconut_match_args, _coconut_match_kwargs)  #195 (line in Coconut source)




def _indented(lines: _coconut.typing.Iterable[str]) -> T.List[str]:  #205 (line in Coconut source)
    return ["  " + line if line else line for line in lines]  #206 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_indented)  #205 (line in Coconut source)


def _under_icon(paint: Paint, style: str, icon: str, lines: T.List[str]) -> T.List[str]:  #210 (line in Coconut source)
    """Lines after an icon, each painted on its own."""  #211 (line in Coconut source)
    return [paint(style, icon) + " " + paint(style, lines[0]),] + [  #212 (line in Coconut source)
        "  " + paint(style, line) for line in lines[1:]]  #213 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_under_icon)  #210 (line in Coconut source)


def renderProgress(paint: Paint, name: _coconut.typing.Optional[PropertyName], report: Report[Progress]) -> str:  #217 (line in Coconut source)
    """
    renderProgress :: MonadIO m => UseColor -> Maybe PropertyName -> Report Progress -> m String
    """  #220 (line in Coconut source)
    return "\n".join(_indented(_progress_lines(paint, name, report, report.reportStatus)))  #221 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(renderProgress)  #217 (line in Coconut source)


if TYPE_CHECKING:  #224 (line in Coconut source)
    @_coconut_tco  #224 (line in Coconut source)
    def _progress_lines(paint: Paint, name: _coconut.typing.Optional[PropertyName], report: Report[Progress], status: Progress) -> T.List[str]:  #224 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_1() -> None:  #224 (line in Coconut source)
            if _coconut.isinstance(status, Running) or _coconut.isinstance(status, Shrinking):  #224 (line in Coconut source)
                pass  #224 (line in Coconut source)
            else:  #224 (line in Coconut source)
                _coconut.match_must_be_total(status)  #224 (line in Coconut source)
        if _coconut.isinstance(status, Running):  #231 (line in Coconut source)
            return [f"● {_name(name)}passed {_count(report.reportTests, 'test')}{_with_discards(report)} (running)",  #232 (line in Coconut source)
                *_coverage_lines(paint, report)]  #233 (line in Coconut source)
        if _coconut.isinstance(status, Shrinking):  #235 (line in Coconut source)
            failed = status.failure  #235 (line in Coconut source)
            return _under_icon(paint, "failed", "↯", [  #235 (line in Coconut source)
                f"{_name(name)}failed {_at(failed.failureLocation)}".rstrip(),  #236 (line in Coconut source)
                f"after {_count(report.reportTests, 'test')}"  #237 (line in Coconut source)
                + _shrinks_and_discards(  #238 (line in Coconut source)
                    failed.failureShrinks, report.reportDiscards  #239 (line in Coconut source)
                ) + " (shrinking)"])  #240 (line in Coconut source)


        raise _coconut.NotImplementedError  #224 (line in Coconut source)
else:  #224 (line in Coconut source)
    @_coconut_tco  #224 (line in Coconut source)
    @_coconut_match_params('4 paint, name, report, status', {"paint": 'Paint', "name": '_coconut.typing.Optional[PropertyName]', "report": 'Report[Progress]', "status": 'Progress', "return": 'T.List[str]'})  #224 (line in Coconut source)
    def _progress_lines(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #224 (line in Coconut source)

        _coconut_match_check_2 = False  # type: _coconut.bool  #224 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #224 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #224 (line in Coconut source)
        if not _coconut_match_check_2:  #231 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (_coconut_match_args_len == 4) and ("paint" not in _coconut_match_kwargs) and ("name" not in _coconut_match_kwargs) and ("report" not in _coconut_match_kwargs):  #231 (line in Coconut source)
                _coconut_match_set_name_paint = _coconut_match_args[0]  #231 (line in Coconut source)
                _coconut_match_set_name_name = _coconut_match_args[1]  #231 (line in Coconut source)
                _coconut_match_set_name_report = _coconut_match_args[2]  #231 (line in Coconut source)
                _coconut_match_temp_9 = _coconut_match_args[3]  #231 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_9, Running):  #231 (line in Coconut source)
                    _coconut_match_temp_10 = _coconut_match_temp_9 if _coconut_type(_coconut_match_temp_9) is Running and _coconut.len(_coconut_match_temp_9) == 0 else _coconut_match_data_fields(_coconut_match_temp_9, Running, 'Running', 0)  #231 (line in Coconut source)
                    if _coconut_match_temp_10 is not None:  #231 (line in Coconut source)
                        if not _coconut_match_kwargs:  #231 (line in Coconut source)
                            _coconut_match_check_2 = True  #231 (line in Coconut source)
            if _coconut_match_check_2:  #231 (line in Coconut source)
                paint = _coconut_match_set_name_paint  #231 (line in Coconut source)
                name = _coconut_match_set_name_name  #231 (line in Coconut source)
                report = _coconut_match_set_name_report  #231 (line in Coconut source)

                return [f"● {_name(name)}passed {_count(report.reportTests, 'test')}{_with_discards(report)} (running)",  #232 (line in Coconut source)
                    *_coverage_lines(paint, report)]  #233 (line in Coconut source)

        if not _coconut_match_check_2:  #235 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (_coconut_match_args_len == 4) and ("paint" not in _coconut_match_kwargs) and ("name" not in _coconut_match_kwargs) and ("report" not in _coconut_match_kwargs):  #235 (line in Coconut source)
                _coconut_match_set_name_paint = _coconut_match_args[0]  #235 (line in Coconut source)
                _coconut_match_set_name_name = _coconut_match_args[1]  #235 (line in Coconut source)
                _coconut_match_set_name_report = _coconut_match_args[2]  #235 (line in Coconut source)
                _coconut_match_temp_11 = _coconut_match_args[3]  #235 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_11, Shrinking):  #235 (line in Coconut source)
                    _coconut_match_temp_12 = _coconut_match_temp_11 if _coconut_type(_coconut_match_temp_11) is Shrinking and _coconut.len(_coconut_match_temp_11) == 1 else _coconut_match_data_fields(_coconut_match_temp_11, Shrinking, 'Shrinking', 1)  #235 (line in Coconut source)
                    if _coconut_match_temp_12 is not None:  #235 (line in Coconut source)
                        _coconut_match_set_name_failed = _coconut_match_temp_12[0]  #235 (line in Coconut source)
                        if not _coconut_match_kwargs:  #235 (line in Coconut source)
                            _coconut_match_check_2 = True  #235 (line in Coconut source)
            if _coconut_match_check_2:  #235 (line in Coconut source)
                paint = _coconut_match_set_name_paint  #235 (line in Coconut source)
                name = _coconut_match_set_name_name  #235 (line in Coconut source)
                report = _coconut_match_set_name_report  #235 (line in Coconut source)
                failed = _coconut_match_set_name_failed  #235 (line in Coconut source)

                return _coconut_tail_call_of(_under_icon)(paint, "failed", "↯", [  #235 (line in Coconut source)
                    f"{_name(name)}failed {_at(failed.failureLocation)}".rstrip(),  #236 (line in Coconut source)
                    f"after {_count(report.reportTests, 'test')}"  #237 (line in Coconut source)
                    + _shrinks_and_discards(  #238 (line in Coconut source)
                        failed.failureShrinks, report.reportDiscards  #239 (line in Coconut source)
                    ) + " (shrinking)"])  #240 (line in Coconut source)



        if _coconut_match_check_2 is False:  #224 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _progress_lines', _coconut_match_args, _coconut_match_kwargs)  #224 (line in Coconut source)




def _with_discards(report: Report[T.Any]) -> str:  #244 (line in Coconut source)
    return f" with {_count(report.reportDiscards, 'discard')}" if report.reportDiscards else ""  #245 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_with_discards)  #244 (line in Coconut source)


def renderResult(paint: Paint, name: _coconut.typing.Optional[PropertyName], report: Report[Result]) -> str:  #248 (line in Coconut source)
    """
    renderResult :: MonadIO m => UseColor -> Maybe PropertyName -> Report Result -> m String
    """  #251 (line in Coconut source)
    return "\n".join(_indented(_result_lines(paint, name, report, report.reportStatus)))  #252 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(renderResult)  #248 (line in Coconut source)


if TYPE_CHECKING:  #255 (line in Coconut source)
    def _result_lines(paint: Paint, name: _coconut.typing.Optional[PropertyName], report: Report[Result], result: Result) -> T.List[str]:  #255 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_2() -> None:  #255 (line in Coconut source)
            if _coconut.isinstance(result, OK) or _coconut.isinstance(result, GaveUp) or _coconut.isinstance(result, Failed):  #255 (line in Coconut source)
                pass  #255 (line in Coconut source)
            else:  #255 (line in Coconut source)
                _coconut.match_must_be_total(result)  #255 (line in Coconut source)
        if _coconut.isinstance(result, OK):  #262 (line in Coconut source)
            return _under_icon(paint, "ok", "✓", [  #262 (line in Coconut source)
                f"{_name(name)}passed {_count(report.reportTests, 'test')}.",  #263 (line in Coconut source)
                ]) + _coverage_lines(paint, report)  #264 (line in Coconut source)
        if _coconut.isinstance(result, GaveUp):  #265 (line in Coconut source)
            return _under_icon(paint, "gave up", "⚐", [  #265 (line in Coconut source)
                f"{_name(name)}gave up after {_count(report.reportDiscards, 'discard')}, "  #266 (line in Coconut source)
                + f"passed {_count(report.reportTests, 'test')}.",  #267 (line in Coconut source)
                ]) + _coverage_lines(paint, report)  #268 (line in Coconut source)
        if _coconut.isinstance(result, Failed):  #269 (line in Coconut source)
            failed = result.failure  #269 (line in Coconut source)
            return _under_icon(paint, "failed", "✗", [  #269 (line in Coconut source)
                f"{_name(name)}failed {_at(failed.failureLocation)}".rstrip(),  #270 (line in Coconut source)
                f"after {_count(report.reportTests, 'test')}"  #271 (line in Coconut source)
                + _shrinks_and_discards(failed.failureShrinks, report.reportDiscards) + ".",  #272 (line in Coconut source)
                f"shrink path: {_skip_to(report, failed)}"  #273 (line in Coconut source)
                ]) + _coverage_lines(paint, report) + _failure_lines(paint, name, report, failed)  #274 (line in Coconut source)


        raise _coconut.NotImplementedError  #255 (line in Coconut source)
else:  #255 (line in Coconut source)
    @_coconut_match_params('4 paint, name, report, result', {"paint": 'Paint', "name": '_coconut.typing.Optional[PropertyName]', "report": 'Report[Result]', "result": 'Result', "return": 'T.List[str]'})  #255 (line in Coconut source)
    def _result_lines(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #255 (line in Coconut source)

        _coconut_match_check_3 = False  # type: _coconut.bool  #255 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #255 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #255 (line in Coconut source)
        if not _coconut_match_check_3:  #262 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (_coconut_match_args_len == 4) and ("paint" not in _coconut_match_kwargs) and ("name" not in _coconut_match_kwargs) and ("report" not in _coconut_match_kwargs):  #262 (line in Coconut source)
                _coconut_match_set_name_paint = _coconut_match_args[0]  #262 (line in Coconut source)
                _coconut_match_set_name_name = _coconut_match_args[1]  #262 (line in Coconut source)
                _coconut_match_set_name_report = _coconut_match_args[2]  #262 (line in Coconut source)
                _coconut_match_temp_13 = _coconut_match_args[3]  #262 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_13, OK):  #262 (line in Coconut source)
                    _coconut_match_temp_14 = _coconut_match_temp_13 if _coconut_type(_coconut_match_temp_13) is OK and _coconut.len(_coconut_match_temp_13) == 0 else _coconut_match_data_fields(_coconut_match_temp_13, OK, 'OK', 0)  #262 (line in Coconut source)
                    if _coconut_match_temp_14 is not None:  #262 (line in Coconut source)
                        if not _coconut_match_kwargs:  #262 (line in Coconut source)
                            _coconut_match_check_3 = True  #262 (line in Coconut source)
            if _coconut_match_check_3:  #262 (line in Coconut source)
                paint = _coconut_match_set_name_paint  #262 (line in Coconut source)
                name = _coconut_match_set_name_name  #262 (line in Coconut source)
                report = _coconut_match_set_name_report  #262 (line in Coconut source)

                return _under_icon(paint, "ok", "✓", [  #262 (line in Coconut source)
                    f"{_name(name)}passed {_count(report.reportTests, 'test')}.",  #263 (line in Coconut source)
                    ]) + _coverage_lines(paint, report)  #264 (line in Coconut source)

        if not _coconut_match_check_3:  #265 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (_coconut_match_args_len == 4) and ("paint" not in _coconut_match_kwargs) and ("name" not in _coconut_match_kwargs) and ("report" not in _coconut_match_kwargs):  #265 (line in Coconut source)
                _coconut_match_set_name_paint = _coconut_match_args[0]  #265 (line in Coconut source)
                _coconut_match_set_name_name = _coconut_match_args[1]  #265 (line in Coconut source)
                _coconut_match_set_name_report = _coconut_match_args[2]  #265 (line in Coconut source)
                _coconut_match_temp_15 = _coconut_match_args[3]  #265 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_15, GaveUp):  #265 (line in Coconut source)
                    _coconut_match_temp_16 = _coconut_match_temp_15 if _coconut_type(_coconut_match_temp_15) is GaveUp and _coconut.len(_coconut_match_temp_15) == 0 else _coconut_match_data_fields(_coconut_match_temp_15, GaveUp, 'GaveUp', 0)  #265 (line in Coconut source)
                    if _coconut_match_temp_16 is not None:  #265 (line in Coconut source)
                        if not _coconut_match_kwargs:  #265 (line in Coconut source)
                            _coconut_match_check_3 = True  #265 (line in Coconut source)
            if _coconut_match_check_3:  #265 (line in Coconut source)
                paint = _coconut_match_set_name_paint  #265 (line in Coconut source)
                name = _coconut_match_set_name_name  #265 (line in Coconut source)
                report = _coconut_match_set_name_report  #265 (line in Coconut source)

                return _under_icon(paint, "gave up", "⚐", [  #265 (line in Coconut source)
                    f"{_name(name)}gave up after {_count(report.reportDiscards, 'discard')}, "  #266 (line in Coconut source)
                    + f"passed {_count(report.reportTests, 'test')}.",  #267 (line in Coconut source)
                    ]) + _coverage_lines(paint, report)  #268 (line in Coconut source)

        if not _coconut_match_check_3:  #269 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (_coconut_match_args_len == 4) and ("paint" not in _coconut_match_kwargs) and ("name" not in _coconut_match_kwargs) and ("report" not in _coconut_match_kwargs):  #269 (line in Coconut source)
                _coconut_match_set_name_paint = _coconut_match_args[0]  #269 (line in Coconut source)
                _coconut_match_set_name_name = _coconut_match_args[1]  #269 (line in Coconut source)
                _coconut_match_set_name_report = _coconut_match_args[2]  #269 (line in Coconut source)
                _coconut_match_temp_17 = _coconut_match_args[3]  #269 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_17, Failed):  #269 (line in Coconut source)
                    _coconut_match_temp_18 = _coconut_match_temp_17 if _coconut_type(_coconut_match_temp_17) is Failed and _coconut.len(_coconut_match_temp_17) == 1 else _coconut_match_data_fields(_coconut_match_temp_17, Failed, 'Failed', 1)  #269 (line in Coconut source)
                    if _coconut_match_temp_18 is not None:  #269 (line in Coconut source)
                        _coconut_match_set_name_failed = _coconut_match_temp_18[0]  #269 (line in Coconut source)
                        if not _coconut_match_kwargs:  #269 (line in Coconut source)
                            _coconut_match_check_3 = True  #269 (line in Coconut source)
            if _coconut_match_check_3:  #269 (line in Coconut source)
                paint = _coconut_match_set_name_paint  #269 (line in Coconut source)
                name = _coconut_match_set_name_name  #269 (line in Coconut source)
                report = _coconut_match_set_name_report  #269 (line in Coconut source)
                failed = _coconut_match_set_name_failed  #269 (line in Coconut source)

                return _under_icon(paint, "failed", "✗", [  #269 (line in Coconut source)
                    f"{_name(name)}failed {_at(failed.failureLocation)}".rstrip(),  #270 (line in Coconut source)
                    f"after {_count(report.reportTests, 'test')}"  #271 (line in Coconut source)
                    + _shrinks_and_discards(failed.failureShrinks, report.reportDiscards) + ".",  #272 (line in Coconut source)
                    f"shrink path: {_skip_to(report, failed)}"  #273 (line in Coconut source)
                    ]) + _coverage_lines(paint, report) + _failure_lines(paint, name, report, failed)  #274 (line in Coconut source)



        if _coconut_match_check_3 is False:  #255 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _result_lines', _coconut_match_args, _coconut_match_kwargs)  #255 (line in Coconut source)




@_coconut_tco  #277 (line in Coconut source)
def _skip_to(report: Report[T.Any], failed: FailureReport) -> str:  #277 (line in Coconut source)
    return _coconut_tail_call_of(skipCompress)(  #278 (line in Coconut source)
        SkipToShrink(report.reportTests, report.reportDiscards, failed.failureShrinkPath))  #279 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_skip_to)  #277 (line in Coconut source)


def _failure_lines(  #283 (line in Coconut source)
    paint: Paint,  #284 (line in Coconut source)
    name: _coconut.typing.Optional[PropertyName],  #285 (line in Coconut source)
    report: Report[Result],  #286 (line in Coconut source)
    failed: FailureReport  #287 (line in Coconut source)
    ) -> T.List[str]:  #288 (line in Coconut source)
    """The inputs and the failure, in the source if possible, and how to do it again."""  #289 (line in Coconut source)
    noted = [  #290 (line in Coconut source)
        (input_, _input_note(paint, input_)) for input_ in failed.failureAnnotations]  #291 (line in Coconut source)
    failure_note = _failure_note(  #293 (line in Coconut source)
        paint, failed.failureLocation, _message_lines(paint, failed))  #294 (line in Coconut source)
    uncovered = [  #296 (line in Coconut source)
        _failure_note(  #297 (line in Coconut source)
            paint,  #298 (line in Coconut source)
            l.labelLocation,  #299 (line in Coconut source)
            [f"Failed ({paint('coverage', _percent_of(report, l) + ' coverage')})",])  #300 (line in Coconut source)
        for l in coverageFailures(report.reportTests, failed.failureCoverage or {})]  #302 (line in Coconut source)
    unplaced = [  #304 (line in Coconut source)
        "\n".join([  #305 (line in Coconut source)
                f"forAll{i} =",  #307 (line in Coconut source)
                *("  " + paint("input", line) for line in input_.text().split("\n"))])  #308 (line in Coconut source)
        for i, (input_, note) in enumerate(noted) if note is None]  #311 (line in Coconut source)
    notes = [  #313 (line in Coconut source)
        note  #314 (line in Coconut source)
        for note in [*(note for _, note in noted), *uncovered, failure_note]  #315 (line in Coconut source)
        if note is not None]  #316 (line in Coconut source)
    rest = failed.failureFootnotes + (  #318 (line in Coconut source)
        [] if failure_note is not None else _message_lines(paint, failed))  #319 (line in Coconut source)
    again = [] if failed.failureCoverage is not None else [  #321 (line in Coconut source)
        "This failure can be reproduced by running:",  #322 (line in Coconut source)
        f"> recheckAt(Seed({report.reportSeed.seedValue}, {report.reportSeed.seedGamma}), "  #323 (line in Coconut source)
        + f"\"{_skip_to(report, failed)}\", {name or '<property>'})"]  #324 (line in Coconut source)
    blocks = [  #326 (line in Coconut source)
        *unplaced, *(  #327 (line in Coconut source)
            "\n".join(_declaration_lines(paint, d, inside))  #329 (line in Coconut source)
            for d, inside in _by_declaration(notes)),  #330 (line in Coconut source)
        *(["\n".join(rest),] if rest else []),  #332 (line in Coconut source)
        *(["\n".join(again),] if again else [])]  #333 (line in Coconut source)
    return [] if not blocks else ["", *_indented("\n\n".join(blocks).split("\n")), ""]  #335 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_failure_lines)  #283 (line in Coconut source)


def _message_lines(paint: Paint, failed: FailureReport) -> T.List[str]:  #338 (line in Coconut source)
    return [*(  #339 (line in Coconut source)
            failed.failureMessage.rstrip("\n").split("\n")  #341 (line in Coconut source)
            if failed.failureMessage  #342 (line in Coconut source)
            else []),  #343 (line in Coconut source)
        *([] if failed.failureDiff is None else _diff_lines(paint, failed.failureDiff))]  #345 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_message_lines)  #338 (line in Coconut source)


def _diff_lines(paint: Paint, d: Diff) -> T.List[str]:  #349 (line in Coconut source)
    return [  #350 (line in Coconut source)
        d.diffPrefix  #351 (line in Coconut source)
        + paint("removed", d.diffRemoved)  #352 (line in Coconut source)
        + d.diffInfix  #353 (line in Coconut source)
        + paint("added", d.diffAdded)  #354 (line in Coconut source)
        + d.diffSuffix,  #355 (line in Coconut source)
        ] + [_diff_line(paint, line) for line in toLineDiff(d.diffValue)]  #356 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_diff_lines)  #349 (line in Coconut source)


if TYPE_CHECKING:  #359 (line in Coconut source)
    @_coconut_tco  #359 (line in Coconut source)
    def _diff_line(paint: Paint, line: LineDiff) -> str:  #359 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_3() -> None:  #359 (line in Coconut source)
            if _coconut.isinstance(line, _coconut.unhandled_data_type(LineSame, 1)[0] or LineSame) or _coconut.isinstance(line, _coconut.unhandled_data_type(LineRemoved, 1)[0] or LineRemoved) or _coconut.isinstance(line, _coconut.unhandled_data_type(LineAdded, 1)[0] or LineAdded):  #359 (line in Coconut source)
                pass  #359 (line in Coconut source)
            else:  #359 (line in Coconut source)
                _coconut.match_must_be_total(line)  #359 (line in Coconut source)
        _coconut_case_fields_0 = _coconut_match_fields(None, LineSame, 'LineSame', 1)  # type: _coconut_matched_fields  #361 (line in Coconut source)
        _coconut_case_fields_1 = _coconut_match_fields(None, LineRemoved, 'LineRemoved', 1)  # type: _coconut_matched_fields  #362 (line in Coconut source)
        _coconut_case_fields_2 = _coconut_match_fields(None, LineAdded, 'LineAdded', 1)  # type: _coconut_matched_fields  #363 (line in Coconut source)
        if _coconut.isinstance(line, LineSame):  #361 (line in Coconut source)
            _coconut_case_s_0 = _coconut.data_fields_tuple(_coconut.fields_of(LineSame)(line))[0]  #361 (line in Coconut source)
            return "  " + _coconut_case_s_0  #361 (line in Coconut source)
        if _coconut.isinstance(line, LineRemoved):  #362 (line in Coconut source)
            _coconut_case_s_1 = _coconut.data_fields_tuple(_coconut.fields_of(LineRemoved)(line))[0]  #362 (line in Coconut source)
            return paint("removed", "- " + _coconut_case_s_1)  #362 (line in Coconut source)
        if _coconut.isinstance(line, LineAdded):  #363 (line in Coconut source)
            _coconut_case_s_2 = _coconut.data_fields_tuple(_coconut.fields_of(LineAdded)(line))[0]  #363 (line in Coconut source)
            return paint("added", "+ " + _coconut_case_s_2)  #363 (line in Coconut source)


        # In the source:


        raise _coconut.NotImplementedError  #359 (line in Coconut source)
else:  #359 (line in Coconut source)
    @_coconut_tco  #359 (line in Coconut source)
    @_coconut_match_params('2 paint, line', {"paint": 'Paint', "line": 'LineDiff', "return": 'str'})  #359 (line in Coconut source)
    def _diff_line(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #359 (line in Coconut source)

        _coconut_match_check_4 = False  # type: _coconut.bool  #359 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #359 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #359 (line in Coconut source)
        if not _coconut_match_check_4:  #361 (line in Coconut source)
            if _coconut_match_args_len == 2:  #361 (line in Coconut source)
                _coconut_match_temp_19 = _coconut_match_args[1]  #361 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_19, LineSame if TYPE_CHECKING or _coconut_type(LineSame) is _coconut_type else _coconut_checkable(LineSame)):  #361 (line in Coconut source)
                    _coconut_match_temp_20 = _coconut_match_fields(_coconut_match_temp_19, LineSame, 'LineSame', 1)  # type: _coconut_matched_fields  #361 (line in Coconut source)
                    if _coconut_match_temp_20 is not None:  #361 (line in Coconut source)
                        _coconut_match_set_name_s = _coconut_match_temp_20[0]  #361 (line in Coconut source)
                        if not _coconut_match_kwargs:  #361 (line in Coconut source)
                            _coconut_match_check_4 = True  #361 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_20 is None:  #361 (line in Coconut source)
                        _coconut_match_check_4 = None  #361 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_19, LineSame, 'LineSame', 1, ())  #361 (line in Coconut source)
            if _coconut_match_check_4:  #361 (line in Coconut source)
                s = _coconut_match_set_name_s  #361 (line in Coconut source)

                return "  " + s  #361 (line in Coconut source)

        if not _coconut_match_check_4:  #362 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("paint" not in _coconut_match_kwargs):  #362 (line in Coconut source)
                _coconut_match_set_name_paint = _coconut_match_args[0]  #362 (line in Coconut source)
                _coconut_match_temp_21 = _coconut_match_args[1]  #362 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_21, LineRemoved if TYPE_CHECKING or _coconut_type(LineRemoved) is _coconut_type else _coconut_checkable(LineRemoved)):  #362 (line in Coconut source)
                    _coconut_match_temp_22 = _coconut_match_fields(_coconut_match_temp_21, LineRemoved, 'LineRemoved', 1)  # type: _coconut_matched_fields  #362 (line in Coconut source)
                    if _coconut_match_temp_22 is not None:  #362 (line in Coconut source)
                        _coconut_match_set_name_s = _coconut_match_temp_22[0]  #362 (line in Coconut source)
                        if not _coconut_match_kwargs:  #362 (line in Coconut source)
                            _coconut_match_check_4 = True  #362 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_22 is None:  #362 (line in Coconut source)
                        _coconut_match_check_4 = None  #362 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_21, LineRemoved, 'LineRemoved', 1, ())  #362 (line in Coconut source)
            if _coconut_match_check_4:  #362 (line in Coconut source)
                paint = _coconut_match_set_name_paint  #362 (line in Coconut source)
                s = _coconut_match_set_name_s  #362 (line in Coconut source)

                return _coconut_tail_call_of(paint)("removed", "- " + s)  #362 (line in Coconut source)

        if not _coconut_match_check_4:  #363 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("paint" not in _coconut_match_kwargs):  #363 (line in Coconut source)
                _coconut_match_set_name_paint = _coconut_match_args[0]  #363 (line in Coconut source)
                _coconut_match_temp_23 = _coconut_match_args[1]  #363 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_23, LineAdded if TYPE_CHECKING or _coconut_type(LineAdded) is _coconut_type else _coconut_checkable(LineAdded)):  #363 (line in Coconut source)
                    _coconut_match_temp_24 = _coconut_match_fields(_coconut_match_temp_23, LineAdded, 'LineAdded', 1)  # type: _coconut_matched_fields  #363 (line in Coconut source)
                    if _coconut_match_temp_24 is not None:  #363 (line in Coconut source)
                        _coconut_match_set_name_s = _coconut_match_temp_24[0]  #363 (line in Coconut source)
                        if not _coconut_match_kwargs:  #363 (line in Coconut source)
                            _coconut_match_check_4 = True  #363 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_24 is None:  #363 (line in Coconut source)
                        _coconut_match_check_4 = None  #363 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_23, LineAdded, 'LineAdded', 1, ())  #363 (line in Coconut source)
            if _coconut_match_check_4:  #363 (line in Coconut source)
                paint = _coconut_match_set_name_paint  #363 (line in Coconut source)
                s = _coconut_match_set_name_s  #363 (line in Coconut source)

                return _coconut_tail_call_of(paint)("added", "+ " + s)  #363 (line in Coconut source)






        if not _coconut_match_check_4:  #359 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _diff_line', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_4 is None and _coconut_match_left_out_0)  #359 (line in Coconut source)




class _Note(_coconut.NamedTuple("_Note", [("span", 'Span'), ("found", 'Declaration'), ("failed", 'bool'), ("lines", 'T.List[str]')])):  #369 (line in Coconut source)
    """What to show under a span of a declaration."""  #370 (line in Coconut source)


    __slots__ = ()  #369 (line in Coconut source)
    _coconut_is_data = True  #369 (line in Coconut source)
    __match_args__ = ('span', 'found', 'failed', 'lines')  #369 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #369 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #369 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #369 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #369 (line in Coconut source)
    def __eq__(self, other):  #369 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #369 (line in Coconut source)
    def __hash__(self):  #369 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #369 (line in Coconut source)
    if not TYPE_CHECKING:  #369 (line in Coconut source)
        span: Span  #369 (line in Coconut source)
        found: Declaration  #369 (line in Coconut source)
        failed: bool  #369 (line in Coconut source)
        lines: T.List[str]  #369 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #369 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #369 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #369 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #369 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #369 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (span, found, failed, lines,) = _coconut.data_field_getters(4)  #369 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #369 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('span', 'found', 'failed', 'lines'))  #369 (line in Coconut source)

def _note(span: _coconut.typing.Optional[Span], failed: bool, lines: _coconut.typing.Callable[[], T.List[str]]) -> _coconut.typing.Optional[_Note]:  #373 (line in Coconut source)
    _coconut_where_found_0 = None if span is None else readDeclaration(span)  #375 (line in Coconut source)


    return None if span is None or _coconut_where_found_0 is None else _Note(span, _coconut_where_found_0, failed, lines())  #374 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_note)  #373 (line in Coconut source)


@_coconut_tco  #378 (line in Coconut source)
def _input_note(paint: Paint, input_: Annotation) -> _coconut.typing.Optional[_Note]:  #378 (line in Coconut source)
    return _coconut_tail_call_of(_note)(  #379 (line in Coconut source)
        input_.location,  #380 (line in Coconut source)
        False,  #381 (line in Coconut source)
        lambda: [paint("input", "│ " + line) for line in input_.text().split("\n")])  #382 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_input_note)  #378 (line in Coconut source)


@_coconut_tco  #386 (line in Coconut source)
def _failure_note(paint: Paint, span: _coconut.typing.Optional[Span], lines: T.List[str]) -> _coconut.typing.Optional[_Note]:  #386 (line in Coconut source)
    return _coconut_tail_call_of(_note)(span, True, lambda: ["│ " + line for line in lines])  #387 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_failure_note)  #386 (line in Coconut source)


def _by_declaration(notes: T.List[_Note]) -> _coconut.typing.Iterable[(_coconut.typing.Tuple[Declaration, T.List[_Note]])]:  #390 (line in Coconut source)
    return ((map)(lambda same: (same[0].found, same), (  #393 (line in Coconut source)
        collectby(lambda note: (note.found.file, note.found.line), notes))  #391 (line in Coconut source)
        .values()))  #392 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_by_declaration)  #390 (line in Coconut source)


def _declaration_lines(  #397 (line in Coconut source)
    paint: Paint,  #398 (line in Coconut source)
    d: Declaration,  #399 (line in Coconut source)
    notes: T.List[_Note]  #400 (line in Coconut source)
    ) -> T.List[str]:  #401 (line in Coconut source)
    _coconut_where_digits_0 = len(str(d.line + len(d.source) - 1))  #412 (line in Coconut source)


    return [  #402 (line in Coconut source)
        " " * (_coconut_where_digits_0 + 1) + f"┏━━ {d.file} ━━━",  #403 (line in Coconut source)
        ] + [  #404 (line in Coconut source)
        line for n, source in enumerate(d.source, d.line)  #405 (line in Coconut source)
        for line in _source_lines(paint, _coconut_where_digits_0, n, source, [  #406 (line in Coconut source)
            note  #407 (line in Coconut source)
            for note in notes  #408 (line in Coconut source)
            if note.span.spanStartLine <= n <= note.span.spanEndLine])]  #409 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_declaration_lines)  #397 (line in Coconut source)


def _source_lines(  #415 (line in Coconut source)
    paint: Paint,  #416 (line in Coconut source)
    digits: int,  #417 (line in Coconut source)
    n: int,  #418 (line in Coconut source)
    source: str,  #419 (line in Coconut source)
    notes: T.List[_Note]  #420 (line in Coconut source)
    ) -> T.List[str]:  #421 (line in Coconut source)
    """A line of the source, and the notes that go under it."""  #422 (line in Coconut source)
    _coconut_where_failed_0 = any((note.failed for note in notes))  #437 (line in Coconut source)
    _coconut_where_number_0 = "failed" if _coconut_where_failed_0 else "input" if notes else ""  #438 (line in Coconut source)
    _coconut_where_code_0 = "failed line" if _coconut_where_failed_0 else ""  #439 (line in Coconut source)


    # Coverage:


    return [f"{paint(_coconut_where_number_0, str(n).rjust(digits))} ┃ {paint(_coconut_where_code_0, source)}".rstrip(),] + [  #423 (line in Coconut source)
        f"{' ' * digits} ┃ {' ' * (note.span.spanStartColumn - 1)}{line}"  #424 (line in Coconut source)
        for note in notes if note.span.spanEndLine == n  #425 (line in Coconut source)
        for line in ([  #426 (line in Coconut source)
                paint(  #428 (line in Coconut source)
                    "failed",  #429 (line in Coconut source)
                    "^" * max(1, note.span.spanEndColumn - note.span.spanStartColumn)),]  #430 (line in Coconut source)
            if note.failed  #433 (line in Coconut source)
            else []  #434 (line in Coconut source)
        ) + note.lines]  #435 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_source_lines)  #415 (line in Coconut source)


def _percent(p: CoverPercentage) -> str:  #445 (line in Coconut source)
    return f"{p:.0f}%"  #445 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_percent)  #445 (line in Coconut source)


@_coconut_tco  #448 (line in Coconut source)
def _percent_of(report: Report[T.Any], l: Label[int]) -> str:  #448 (line in Coconut source)
    return _coconut_tail_call_of(_percent)(coverPercentage(report.reportTests, l.labelAnnotation))  #449 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_percent_of)  #448 (line in Coconut source)


def _coverage_lines(paint: Paint, report: Report[T.Any]) -> T.List[str]:  #452 (line in Coconut source)
    _coconut_where_labels_0 = list(report.reportCoverage.values())  #457 (line in Coconut source)
    _coconut_where_covering_0 = max((len(_percent_of(report, l)) for l in _coconut_where_labels_0), default=0)  #458 (line in Coconut source)
    _coconut_where_least_0 = max(  #459 (line in Coconut source)
        (len(_percent(l.labelMinimum)) for l in _coconut_where_labels_0 if l.labelMinimum > 0),  #460 (line in Coconut source)
        default=0)  #461 (line in Coconut source)
    _coconut_where_name_0 = max((len(l.labelName) for l in _coconut_where_labels_0), default=0)  #463 (line in Coconut source)


    return [  #453 (line in Coconut source)
        _label_line(paint, report, l, _coconut_where_covering_0, _coconut_where_least_0, _coconut_where_name_0)  #454 (line in Coconut source)
        for l in sorted(_coconut_where_labels_0, key=(lambda l: tuple(l.labelLocation or ())))]  #455 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coverage_lines)  #452 (line in Coconut source)


@_coconut_tco  #466 (line in Coconut source)
def _label_line(  #466 (line in Coconut source)
    paint: Paint,  #467 (line in Coconut source)
    report: Report[T.Any],  #468 (line in Coconut source)
    l: Label[int],  #469 (line in Coconut source)
    covering: int,  #470 (line in Coconut source)
    least: int,  #471 (line in Coconut source)
    name: int  #472 (line in Coconut source)
    ) -> str:  #473 (line in Coconut source)
    """A label, with a bar for how many of the tests it covers, and how many it should."""  #474 (line in Coconut source)
    covered = labelCovered(report.reportTests, l)  #475 (line in Coconut source)
    shade = (lambda text: text) if covered else _coconut_partial(paint, "coverage")  #476 (line in Coconut source)
    minimum = (  #477 (line in Coconut source)
        "" if least == 0  #478 (line in Coconut source)
        else f" ✗ {_percent(l.labelMinimum).rjust(least)}" if not covered  #479 (line in Coconut source)
        else " " * (3 + least) if l.labelMinimum <= 0  #480 (line in Coconut source)
        else f" ✓ {_percent(l.labelMinimum).rjust(least)}")  #481 (line in Coconut source)
    percentage = coverPercentage(report.reportTests, l.labelAnnotation)  #483 (line in Coconut source)
    return _coconut_tail_call_of((  #484 (line in Coconut source)
        ("  " if covered else paint("coverage", "⚠ "))  #485 (line in Coconut source)
        + " ".join([  #486 (line in Coconut source)
            shade(l.labelName.ljust(name)),  #487 (line in Coconut source)
            shade(_percent(percentage).rjust(covering)),  #488 (line in Coconut source)
            _cover_bar(paint, percentage, l.labelMinimum)  #489 (line in Coconut source)
        ]) + shade(minimum)  #490 (line in Coconut source)
        ).rstrip)()  #491 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_label_line)  #466 (line in Coconut source)


_bar_parts = "·▏▎▍▌▋▊▉"  #494 (line in Coconut source)


def _cover_bar(  #497 (line in Coconut source)
    paint: Paint,  #498 (line in Coconut source)
    percentage: CoverPercentage,  #499 (line in Coconut source)
    minimum: CoverPercentage  #500 (line in Coconut source)
    ) -> str:  #501 (line in Coconut source)
    """A bar 20 wide, whose empty part goes up to the minimum in another color."""  #502 (line in Coconut source)
    _coconut_where_width_0 = percentage / 100 * 20  #515 (line in Coconut source)
    _coconut_where_full_0 = int(_coconut_where_width_0)  #516 (line in Coconut source)
    _coconut_where_part_0 = int((_coconut_where_width_0 - _coconut_where_full_0) * len(_bar_parts))  #517 (line in Coconut source)
    _coconut_where_empty_0 = 20 - _coconut_where_full_0 - 1  #518 (line in Coconut source)
    _coconut_where_missing_0 = max(0, int(minimum / 100 * 20) - _coconut_where_full_0 - 1)  #519 (line in Coconut source)


    # Groups:


    return (  #503 (line in Coconut source)
        "█" *  #504 (line in Coconut source)
        _coconut_where_full_0 + (  #505 (line in Coconut source)
            ""  #506 (line in Coconut source)
            if _coconut_where_empty_0 < 0  #507 (line in Coconut source)
            else _bar_parts[_coconut_where_part_0] if  #508 (line in Coconut source)
            _coconut_where_part_0 else paint("failed" if _coconut_where_missing_0 else "fill", _bar_parts[0]))  #510 (line in Coconut source)
        + paint("failed", _bar_parts[0] * _coconut_where_missing_0)  #512 (line in Coconut source)
        + paint("fill", _bar_parts[0] * (_coconut_where_empty_0 - _coconut_where_missing_0)))  #513 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_cover_bar)  #497 (line in Coconut source)


def renderSummary(paint: Paint, summary: Summary) -> str:  #525 (line in Coconut source)
    """
    renderSummary :: MonadIO m => UseColor -> Summary -> m String
    """  #528 (line in Coconut source)
    _coconut_where_done_0 = summaryCompleted(summary)  #533 (line in Coconut source)
    _coconut_where_complete_0 = _coconut_where_done_0 == summaryTotal(summary)  #534 (line in Coconut source)
    _coconut_where_progress_0 = [] if _coconut_where_complete_0 else [f"{_coconut_where_done_0}/{summaryTotal(summary)} complete",]  #535 (line in Coconut source)
    _coconut_where_counts_0 = [f"{n} {what}" for n, what in [  #536 (line in Coconut source)
        (summary.summaryFailed, "failed"),  #537 (line in Coconut source)
        (summary.summaryGaveUp, "gave up"),  #538 (line in Coconut source)
        (summary.summaryOK if _coconut_where_complete_0 else 0, "succeeded")  #539 (line in Coconut source)
        ] if n > 0] or (["no properties",] if _coconut_where_complete_0 else [])  #540 (line in Coconut source)
    _coconut_where_style_0, _coconut_where_icon_0 = (  #541 (line in Coconut source)
        ("failed", "✗") if summary.summaryFailed  #542 (line in Coconut source)
        else ("gave up", "⚐") if summary.summaryGaveUp  #543 (line in Coconut source)
        else ("ok", "✓") if  #544 (line in Coconut source)
        _coconut_where_complete_0 else ("", "○"))  #545 (line in Coconut source)


    return "\n".join(_indented(_under_icon(paint, _coconut_where_style_0, _coconut_where_icon_0, [  #529 (line in Coconut source)
        ": ".join([*_coconut_where_progress_0, *([", ".join(_coconut_where_counts_0),] if _coconut_where_counts_0 else [])])  #530 (line in Coconut source)
        + ("." if _coconut_where_complete_0 else " (running)"),])))  #531 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(renderSummary)  #525 (line in Coconut source)


__all__ = [  #549 (line in Coconut source)
    "FailureReport",  #550 (line in Coconut source)
    "Progress",  #551 (line in Coconut source)
    "Running",  #552 (line in Coconut source)
    "Shrinking",  #553 (line in Coconut source)
    "Result",  #554 (line in Coconut source)
    "Failed",  #555 (line in Coconut source)
    "GaveUp",  #556 (line in Coconut source)
    "OK",  #557 (line in Coconut source)
    "Report",  #558 (line in Coconut source)
    "Summary",  #559 (line in Coconut source)
    "fromResult",  #560 (line in Coconut source)
    "summaryCompleted",  #561 (line in Coconut source)
    "summaryTotal",  #562 (line in Coconut source)
    "mkFailure",  #563 (line in Coconut source)
    "journalLogs",  #564 (line in Coconut source)
    "Paint",  #565 (line in Coconut source)
    "paintColor",  #566 (line in Coconut source)
    "paintNothing",  #567 (line in Coconut source)
    "renderProgress",  #568 (line in Coconut source)
    "renderResult",  #569 (line in Coconut source)
    "renderSummary"]  #570 (line in Coconut source)
