#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x6a31e1da

# Compiled with Coconut version 3.4.0-post_dev35
# This file was compiled from ../../../prelude-source/Hedgehog/Internal/Property.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Hedgehog.Internal.Property: tests, properties, and what they can do.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
import os as _coconut_os
_coconut_header_info = ('3.4.0-post_dev35', '39', True)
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



if TYPE_CHECKING:  #5 (line in Coconut source)
    import typing as T  #5 (line in Coconut source)
else:  #5 (line in Coconut source)
    try:  #5 (line in Coconut source)
        T = _coconut.typing  #5 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #5 (line in Coconut source)
        raise _coconut.ImportError(_coconut.str(_coconut_imp_err))  #5 (line in Coconut source)
import inspect as _inspect  #6 (line in Coconut source)
import itertools as _itertools  #7 (line in Coconut source)
import re as _re  #8 (line in Coconut source)
import statistics as _statistics  #9 (line in Coconut source)

from prelude.base.classes import Monadic  #11 (line in Coconut source)
from prelude.base.classes import asActionOf  #11 (line in Coconut source)
from prelude.base.classes import bind  #11 (line in Coconut source)
from prelude.base.classes import liftIO  #11 (line in Coconut source)
from prelude.base.classes import pure  #11 (line in Coconut source)
from prelude.base.do_notation import do  #12 (line in Coconut source)
from prelude.base.io import IO  #13 (line in Coconut source)
from prelude.base.parsers import Liftable  #14 (line in Coconut source)
from prelude.base.show import show  #15 (line in Coconut source)
from prelude.base.types import Either  #16 (line in Coconut source)
from prelude.base.types import Just  #16 (line in Coconut source)
from prelude.base.types import Maybe  #16 (line in Coconut source)
from prelude.base.types import Unit  #16 (line in Coconut source)
from prelude.base.types import either  #16 (line in Coconut source)
from prelude.base.types import nothing  #16 (line in Coconut source)
from prelude.Control.DeepSeq import rnf  #17 (line in Coconut source)
from prelude.Control.Exception import displayException  #18 (line in Coconut source)
from prelude.Control.Monad.Catch import try_  #19 (line in Coconut source)
from prelude.Control.Monad.Trans.Except import runExceptT  #20 (line in Coconut source)
from prelude.Hedgehog.Internal import Program as _P  #21 (line in Coconut source)
from prelude.Hedgehog.Internal.Gen import GenT  #22 (line in Coconut source)
from prelude.Hedgehog.Internal.Gen import asGenT  #22 (line in Coconut source)
from prelude.Hedgehog.Internal.Gen import _hoisted  #22 (line in Coconut source)
from prelude.Hedgehog.Internal.Gen import _within  #22 (line in Coconut source)
from prelude.Hedgehog.Internal.Show import ValueDiff  #23 (line in Coconut source)
from prelude.Hedgehog.Internal.Show import ValueSame  #23 (line in Coconut source)
from prelude.Hedgehog.Internal.Show import diffOf  #23 (line in Coconut source)
from prelude.Hedgehog.Internal.Show import prettyShown  #23 (line in Coconut source)
from prelude.Hedgehog.Internal.Show import showPretty  #23 (line in Coconut source)
from prelude.Hedgehog.Internal.Source import Span  #24 (line in Coconut source)
from prelude.Hedgehog.Internal.Source import getCaller  #24 (line in Coconut source)
from prelude.Hedgehog.Internal.Source import raisedAt  #24 (line in Coconut source)
from prelude.Hedgehog.Internal.Tree import Node  #25 (line in Coconut source)

if TYPE_CHECKING:  #27 (line in Coconut source)
    PropertyName = _coconut.TypeAliasType("PropertyName", 'str')  # type: _coconut.typing.TypeAlias  #27 (line in Coconut source)
else:  #27 (line in Coconut source)
    PropertyName = _coconut_type_alias('PropertyName', 'str', _coconut.globals())  #27 (line in Coconut source)

if TYPE_CHECKING:  #28 (line in Coconut source)
    GroupName = _coconut.TypeAliasType("GroupName", 'str')  # type: _coconut.typing.TypeAlias  #28 (line in Coconut source)
else:  #28 (line in Coconut source)
    GroupName = _coconut_type_alias('GroupName', 'str', _coconut.globals())  #28 (line in Coconut source)

if TYPE_CHECKING:  #29 (line in Coconut source)
    LabelName = _coconut.TypeAliasType("LabelName", 'str')  # type: _coconut.typing.TypeAlias  #29 (line in Coconut source)
else:  #29 (line in Coconut source)
    LabelName = _coconut_type_alias('LabelName', 'str', _coconut.globals())  #29 (line in Coconut source)

if TYPE_CHECKING:  #30 (line in Coconut source)
    CoverPercentage = _coconut.TypeAliasType("CoverPercentage", 'float')  # type: _coconut.typing.TypeAlias  #30 (line in Coconut source)
else:  #30 (line in Coconut source)
    CoverPercentage = _coconut_type_alias('CoverPercentage', 'float', _coconut.globals())  #30 (line in Coconut source)



# What tests say:


_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #36 (line in Coconut source)
if TYPE_CHECKING:  #36 (line in Coconut source)
    class _coconut_data_fields_Label(_coconut.typing.Tuple['LabelName', '_coconut.typing.Optional[Span]', 'CoverPercentage', '_coconut_typevar_A_0'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_0]):  #36 (line in Coconut source)
        __match_args__ = ('labelName', 'labelLocation', 'labelMinimum', 'labelAnnotation')  #36 (line in Coconut source)
        def __new__(cls, labelName: 'LabelName', labelLocation: '_coconut.typing.Optional[Span]', labelMinimum: 'CoverPercentage', labelAnnotation: '_coconut_typevar_A_0'):  #36 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #36 (line in Coconut source)
        @_coconut.property  #36 (line in Coconut source)
        def labelName(self) -> 'LabelName':  #36 (line in Coconut source)
            raise _coconut.NotImplementedError()  #36 (line in Coconut source)
        @_coconut.property  #36 (line in Coconut source)
        def labelLocation(self) -> '_coconut.typing.Optional[Span]':  #36 (line in Coconut source)
            raise _coconut.NotImplementedError()  #36 (line in Coconut source)
        @_coconut.property  #36 (line in Coconut source)
        def labelMinimum(self) -> 'CoverPercentage':  #36 (line in Coconut source)
            raise _coconut.NotImplementedError()  #36 (line in Coconut source)
        @_coconut.property  #36 (line in Coconut source)
        def labelAnnotation(self) -> '_coconut_typevar_A_0':  #36 (line in Coconut source)
            raise _coconut.NotImplementedError()  #36 (line in Coconut source)
else:  #36 (line in Coconut source)
    class _coconut_data_fields_Label(_coconut.typing.NamedTuple("Label", [("labelName", 'LabelName'), ("labelLocation", '_coconut.typing.Optional[Span]'), ("labelMinimum", 'CoverPercentage'), ("labelAnnotation", '_coconut_typevar_A_0')]), _coconut.typing.Generic[_coconut_typevar_A_0]):  #36 (line in Coconut source)
        __slots__ = ()  #36 (line in Coconut source)
class Label(_coconut_data_fields_Label[_coconut_typevar_A_0], _coconut.typing.Generic[_coconut_typevar_A_0]):  #36 (line in Coconut source)
    """
    data Label a = MkLabel
      { labelName :: LabelName, labelLocation :: Maybe Span
      , labelMinimum :: CoverPercentage, labelAnnotation :: a }
    -- a class of test cases, with whether a test is in it, or how many are
    """  #42 (line in Coconut source)


    __slots__ = ()  #36 (line in Coconut source)
    _coconut_is_data = True  #36 (line in Coconut source)
    __match_args__ = ('labelName', 'labelLocation', 'labelMinimum', 'labelAnnotation')  #36 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #36 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #36 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #36 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #36 (line in Coconut source)
    def __eq__(self, other):  #36 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #36 (line in Coconut source)
    def __hash__(self):  #36 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #36 (line in Coconut source)
    if not TYPE_CHECKING:  #36 (line in Coconut source)
        labelName: LabelName  #36 (line in Coconut source)
        labelLocation: _coconut.typing.Optional[Span]  #36 (line in Coconut source)
        labelMinimum: CoverPercentage  #36 (line in Coconut source)
        labelAnnotation: _coconut_typevar_A_0  #36 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #36 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #36 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #36 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #36 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #36 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (labelName, labelLocation, labelMinimum, labelAnnotation,) = _coconut.data_field_getters(4)  #36 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #36 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('labelName', 'labelLocation', 'labelMinimum', 'labelAnnotation'))  #36 (line in Coconut source)

class _coconut_union_Log(_coconut.union_base):  #45 (line in Coconut source)
    """
    data Log
      = Annotation (Maybe Span) String
      | Footnote String
      | Label (Label Cover)  -- (called Labelled here)
    """  #51 (line in Coconut source)
# (text is a function, so that a value is only laid out if it's reported)
    __slots__ = ()  #45 (line in Coconut source)
    if TYPE_CHECKING:  #45 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[Annotation], _coconut.typing.Type[Footnote], _coconut.typing.Type[Labelled]], ...]]'  #45 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_Log]]'  #45 (line in Coconut source)
    else:  #45 (line in Coconut source)
        _coconut_union_variants = ('Annotation', 'Footnote', 'Labelled')  #45 (line in Coconut source)
_coconut.class_named(_coconut_py_str('Log'))(_coconut_union_Log)  #45 (line in Coconut source)
class Annotation(_coconut_union_Log, _coconut.typing.NamedTuple("Annotation", [("location", '_coconut.typing.Optional[Span]'), ("text", '_coconut.typing.Callable[[], str]')]), _coconut.union_variant):  #53 (line in Coconut source)
    __slots__ = ()  #53 (line in Coconut source)
    _coconut_is_data = True  #53 (line in Coconut source)
    __match_args__ = ('location', 'text')  #53 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #53 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #53 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #53 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #53 (line in Coconut source)
    def __eq__(self, other):  #53 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #53 (line in Coconut source)
    def __hash__(self):  #53 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #53 (line in Coconut source)
    if not TYPE_CHECKING:  #53 (line in Coconut source)
        location: _coconut.typing.Optional[Span]  #53 (line in Coconut source)
        text: _coconut.typing.Callable[[], str]  #53 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #53 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #53 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #53 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #53 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #53 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (location, text,) = _coconut.data_field_getters(2)  #53 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #53 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('location', 'text'))  #53 (line in Coconut source)
class Footnote(_coconut_union_Log, _coconut.typing.NamedTuple("Footnote", [("text", '_coconut.typing.Callable[[], str]')]), _coconut.union_variant):  #54 (line in Coconut source)
    __slots__ = ()  #54 (line in Coconut source)
    _coconut_is_data = True  #54 (line in Coconut source)
    __match_args__ = ('text',)  #54 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #54 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #54 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #54 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #54 (line in Coconut source)
    def __eq__(self, other):  #54 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #54 (line in Coconut source)
    def __hash__(self):  #54 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #54 (line in Coconut source)
    if not TYPE_CHECKING:  #54 (line in Coconut source)
        text: _coconut.typing.Callable[[], str]  #54 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #54 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #54 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #54 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #54 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #54 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (text,) = _coconut.data_field_getters(1)  #54 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #54 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('text',))  #54 (line in Coconut source)
class Labelled(_coconut_union_Log, _coconut.typing.NamedTuple("Labelled", [("label", 'Label[bool]')]), _coconut.union_variant):  #55 (line in Coconut source)
    __slots__ = ()  #55 (line in Coconut source)
    _coconut_is_data = True  #55 (line in Coconut source)
    __match_args__ = ('label',)  #55 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #55 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #55 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #55 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #55 (line in Coconut source)
    def __eq__(self, other):  #55 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #55 (line in Coconut source)
    def __hash__(self):  #55 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #55 (line in Coconut source)
    if not TYPE_CHECKING:  #55 (line in Coconut source)
        label: Label[bool]  #55 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #55 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #55 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #55 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #55 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #55 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (label,) = _coconut.data_field_getters(1)  #55 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #55 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('label',))  #55 (line in Coconut source)


if TYPE_CHECKING:  #45 (line in Coconut source)
    Log = Annotation | Footnote | Labelled  #45 (line in Coconut source)
else:  #45 (line in Coconut source)
    _coconut_union_Log.__union_variants__ = (Annotation, Footnote, Labelled)  #45 (line in Coconut source)
    _coconut_union_Log.__union__ = _coconut_union_Log  #45 (line in Coconut source)
    Log = _coconut_union_Log  #45 (line in Coconut source)

class Diff(_coconut.typing.NamedTuple("Diff", [("diffPrefix", 'str'), ("diffRemoved", 'str'), ("diffInfix", 'str'), ("diffAdded", 'str'), ("diffSuffix", 'str'), ("diffValue", 'ValueDiff')])):  #58 (line in Coconut source)
    """
    data Diff
    -- a diff and the parts of its title
    """  #64 (line in Coconut source)


    __slots__ = ()  #58 (line in Coconut source)
    _coconut_is_data = True  #58 (line in Coconut source)
    __match_args__ = ('diffPrefix', 'diffRemoved', 'diffInfix', 'diffAdded', 'diffSuffix', 'diffValue')  #58 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #58 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #58 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #58 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #58 (line in Coconut source)
    def __eq__(self, other):  #58 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #58 (line in Coconut source)
    def __hash__(self):  #58 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #58 (line in Coconut source)
    if not TYPE_CHECKING:  #58 (line in Coconut source)
        diffPrefix: str  #58 (line in Coconut source)
        diffRemoved: str  #58 (line in Coconut source)
        diffInfix: str  #58 (line in Coconut source)
        diffAdded: str  #58 (line in Coconut source)
        diffSuffix: str  #58 (line in Coconut source)
        diffValue: ValueDiff  #58 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #58 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #58 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #58 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #58 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #58 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (diffPrefix, diffRemoved, diffInfix, diffAdded, diffSuffix, diffValue,) = _coconut.data_field_getters(6)  #58 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #58 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('diffPrefix', 'diffRemoved', 'diffInfix', 'diffAdded', 'diffSuffix', 'diffValue'))  #58 (line in Coconut source)

class Failure(_coconut.typing.NamedTuple("Failure", [("failureLocation", '_coconut.typing.Optional[Span]'), ("failureMessage", 'str'), ("failureDiff", '_coconut.typing.Optional[Diff]')])):  #67 (line in Coconut source)
    """
    data Failure = Failure (Maybe Span) String (Maybe Diff)
    """  #70 (line in Coconut source)


    __slots__ = ()  #67 (line in Coconut source)
    _coconut_is_data = True  #67 (line in Coconut source)
    __match_args__ = ('failureLocation', 'failureMessage', 'failureDiff')  #67 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #67 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #67 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #67 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #67 (line in Coconut source)
    def __eq__(self, other):  #67 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #67 (line in Coconut source)
    def __hash__(self):  #67 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #67 (line in Coconut source)
    if not TYPE_CHECKING:  #67 (line in Coconut source)
        failureLocation: _coconut.typing.Optional[Span]  #67 (line in Coconut source)
        failureMessage: str  #67 (line in Coconut source)
        failureDiff: _coconut.typing.Optional[Diff]  #67 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #67 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #67 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #67 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #67 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #67 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (failureLocation, failureMessage, failureDiff,) = _coconut.data_field_getters(3)  #67 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #67 (line in Coconut source)
    def __new__(cls, failureLocation: _coconut.typing.Optional[Span], failureMessage: str, failureDiff: _coconut.typing.Optional[Diff]=None):  #67 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (failureLocation, failureMessage, failureDiff))  #67 (line in Coconut source)
    if not TYPE_CHECKING:  #67 (line in Coconut source)
        _coconut_data_defaults = {2: __new__.__defaults__[0]}  #67 (line in Coconut source)
        _field_defaults = {"failureDiff": __new__.__defaults__[0]}  #67 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('failureLocation', 'failureMessage', 'failureDiff'))  #67 (line in Coconut source)

_coconut_typevar_M_0 = _coconut.typing.TypeVar("_coconut_typevar_M_0", infer_variance=True)  #73 (line in Coconut source)
_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #73 (line in Coconut source)
_coconut_typevar_B_0 = _coconut.typing.TypeVar("_coconut_typevar_B_0", infer_variance=True)  #80 (line in Coconut source)
_coconut_typevar_B_1 = _coconut.typing.TypeVar("_coconut_typevar_B_1", infer_variance=True)  #82 (line in Coconut source)
_coconut_typevar_B_2 = _coconut.typing.TypeVar("_coconut_typevar_B_2", infer_variance=True)  #84 (line in Coconut source)
_coconut_typevar_B_3 = _coconut.typing.TypeVar("_coconut_typevar_B_3", infer_variance=True)  #93 (line in Coconut source)
if TYPE_CHECKING:  #73 (line in Coconut source)
    class _coconut_data_fields_PropertyT(_coconut.typing.Tuple['_P.Program'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_M_0, _coconut_typevar_A_1]):  #73 (line in Coconut source)
        __match_args__ = ('program',)  #73 (line in Coconut source)
        def __new__(cls, program: '_P.Program') -> 'PropertyT[_coconut.typing.Any, _coconut.typing.Any]':  #73 (line in Coconut source)
            raise _coconut.NotImplementedError()  #73 (line in Coconut source)
        @_coconut.property  #73 (line in Coconut source)
        def program(self) -> '_P.Program':  #73 (line in Coconut source)
            raise _coconut.NotImplementedError()  #73 (line in Coconut source)
else:  #73 (line in Coconut source)
    class _coconut_data_fields_PropertyT(_coconut.typing.NamedTuple("PropertyT", [("program", '_P.Program')]), _coconut.typing.Generic[_coconut_typevar_M_0, _coconut_typevar_A_1]):  #73 (line in Coconut source)
        __slots__ = ()  #73 (line in Coconut source)
class PropertyT(_coconut_data_fields_PropertyT[_coconut_typevar_M_0, _coconut_typevar_A_1], Monadic[_coconut_typevar_A_1], Liftable, _coconut.typing.Generic[_coconut_typevar_M_0, _coconut_typevar_A_1]):  #73 (line in Coconut source)
    """
    newtype PropertyT m a = PropertyT {unPropertyT :: TestT (GenT m) a}
    -- a test, which can generate values with forAll, and use actions of the
    --  monad m with evalIO, evalM, lift, and liftIO
    """  #78 (line in Coconut source)
    __slots__ = ()  #73 (line in Coconut source)
    _coconut_is_data = True  #73 (line in Coconut source)
    __match_args__ = ('program',)  #73 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #73 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #73 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #73 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #73 (line in Coconut source)
    def __eq__(self, other):  #73 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #73 (line in Coconut source)
    def __hash__(self):  #73 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #73 (line in Coconut source)
    if not TYPE_CHECKING:  #73 (line in Coconut source)
        program: _P.Program  #73 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #73 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #73 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #73 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #73 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (program,) = _coconut.data_field_getters(1)  #73 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #73 (line in Coconut source)

    @staticmethod  #79 (line in Coconut source)
    def __pure__(x: _coconut_typevar_B_0) -> PropertyT[T.Any, _coconut_typevar_B_0]:  #80 (line in Coconut source)
        return PropertyT(_P.Pure(x))  #80 (line in Coconut source)


    def __fmap__(self, func: _coconut.typing.Callable[[_coconut_typevar_A_1], _coconut_typevar_B_1]) -> PropertyT[_coconut_typevar_M_0, _coconut_typevar_B_1]:  #82 (line in Coconut source)
        return PropertyT(_P.Map(self.program, func))  #82 (line in Coconut source)


    def __bind__(self, func: _coconut.typing.Callable[[_coconut_typevar_A_1], PropertyT[_coconut_typevar_M_0, _coconut_typevar_B_2]]) -> PropertyT[_coconut_typevar_M_0, _coconut_typevar_B_2]:  #84 (line in Coconut source)
        return PropertyT(_P.Bind(self.program, func, _program_of))  #85 (line in Coconut source)


    @staticmethod  #87 (line in Coconut source)
    def __fail__(msg: str) -> PropertyT:  #88 (line in Coconut source)
        return PropertyT(_P.Fail(Failure(None, msg)))  #88 (line in Coconut source)


    @staticmethod  #90 (line in Coconut source)
    def __empty__() -> PropertyT:  #91 (line in Coconut source)
        return PropertyT(_P.Discard())  #91 (line in Coconut source)


    def __alt__(self, other: PropertyT[_coconut_typevar_M_0, _coconut_typevar_B_3]) -> PropertyT[_coconut_typevar_M_0, _coconut.typing.Union[_coconut_typevar_A_1, _coconut_typevar_B_3]]:  #93 (line in Coconut source)
        return PropertyT(_P.OrElse(self.program, asPropertyT(other).program))  #94 (line in Coconut source)


    @staticmethod  #96 (line in Coconut source)
    def __lift__(m: T.Any) -> PropertyT:  #97 (line in Coconut source)
        return PropertyT(_P.Lift(m))  #97 (line in Coconut source)


    @staticmethod  #99 (line in Coconut source)
    def __liftIO__(io: T.Any) -> PropertyT:  #100 (line in Coconut source)
        return PropertyT(_P.Lift(liftIO(io)))  #100 (line in Coconut source)


    @staticmethod  #102 (line in Coconut source)
    def __controlT__(func: T.Any) -> PropertyT:  #103 (line in Coconut source)
        return PropertyT(_P.Control(lambda run: func(_coconut_base_compose(_program_of, (run, 0, False)))))  #103 (line in Coconut source)


    @staticmethod  #105 (line in Coconut source)
    @_coconut_tco  #106 (line in Coconut source)
    def __resultT__(state: T.Any) -> Maybe[T.Any]:  #106 (line in Coconut source)
        if (isinstance)(state, Node) and not (isinstance)(state.value, _P.Halted):  #107 (line in Coconut source)
            return _coconut_tail_call_of(Just)(state.value)  #107 (line in Coconut source)
        return nothing  #107 (line in Coconut source)


    def __hoist__(self, nat: _coconut.typing.Callable[[T.Any], T.Any]) -> PropertyT:  #109 (line in Coconut source)
        return PropertyT(_hoisted(nat, self.program))  #109 (line in Coconut source)


    @_coconut_tco  #111 (line in Coconut source)
    def __within__(self, example: T.Any) -> T.Any:  #111 (line in Coconut source)
        return _coconut_tail_call_of(_within)(self, example)  #111 (line in Coconut source)


    def __repr__(self) -> str:  #113 (line in Coconut source)
        return "<PropertyT>"  #113 (line in Coconut source)


# (TestT is PropertyT without the generators, but nothing depends on that here)

    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('program',))  #113 (line in Coconut source)

TestT = PropertyT  #117 (line in Coconut source)

#: type Test = TestT Identity
_coconut_typevar_A_2 = _coconut.typing.TypeVar("_coconut_typevar_A_2", infer_variance=True)  #120 (line in Coconut source)
if TYPE_CHECKING:  #120 (line in Coconut source)
    Test = _coconut.TypeAliasType("Test", 'PropertyT[T.Any, _coconut_typevar_A_2]', type_params=(_coconut_typevar_A_2,))  # type: _coconut.typing.TypeAlias  #120 (line in Coconut source)
else:  #120 (line in Coconut source)
    Test = _coconut_type_alias('Test', 'PropertyT[T.Any, _coconut_typevar_A_2]', _coconut.globals(), None, None, (_coconut_typevar_A_2,))  #120 (line in Coconut source)



_nullProperty: PropertyT = PropertyT(_P.Pure(None))  #123 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #123 (line in Coconut source)


_coconut_typevar_M_1 = _coconut.typing.TypeVar("_coconut_typevar_M_1", infer_variance=True)  #126 (line in Coconut source)
_coconut_typevar_A_3 = _coconut.typing.TypeVar("_coconut_typevar_A_3", infer_variance=True)  #126 (line in Coconut source)

@_coconut_tco  #126 (line in Coconut source)
def asPropertyT(m: PropertyT[_coconut_typevar_M_1, _coconut_typevar_A_3]) -> PropertyT[_coconut_typevar_M_1, _coconut_typevar_A_3]:  #126 (line in Coconut source)
    """
    asPropertyT :: PropertyT m a -> PropertyT m a
    -- resolves placeholders like pure(x) and lift(m) to PropertyT
    """  #130 (line in Coconut source)
    if (isinstance)(m, GenT):  #131 (line in Coconut source)
        raise TypeError("a generator can't be used as an action of a property; use forAll to draw from it")  #132 (line in Coconut source)
    if (isinstance)(m, IO):  #133 (line in Coconut source)
        raise TypeError("an IO action can't be used as an action of a property; use evalIO to run it")  #134 (line in Coconut source)
    return _coconut_tail_call_of((asActionOf))(m, _nullProperty)  #135 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(asPropertyT)  #126 (line in Coconut source)


def _program_of(m: T.Any) -> _P.Program:  #138 (line in Coconut source)
    return asPropertyT(m).program  #138 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_program_of)  #138 (line in Coconut source)


_coconut_typevar_M_2 = _coconut.typing.TypeVar("_coconut_typevar_M_2", infer_variance=True)  #141 (line in Coconut source)
_coconut_typevar_A_4 = _coconut.typing.TypeVar("_coconut_typevar_A_4", infer_variance=True)  #141 (line in Coconut source)

def test(m: PropertyT[_coconut_typevar_M_2, _coconut_typevar_A_4]) -> PropertyT[_coconut_typevar_M_2, _coconut_typevar_A_4]:  #141 (line in Coconut source)
    """
    test :: Monad m => TestT m a -> PropertyT m a
    -- (there's no difference between them here)
    """  #145 (line in Coconut source)
    return m  #146 (line in Coconut source)


# Failing:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test)  #141 (line in Coconut source)


def _fail_at(location: _coconut.typing.Optional[Span], msg: str, difference: _coconut.typing.Optional[Diff]=None) -> PropertyT[T.Any, T.Any]:  #152 (line in Coconut source)
    return PropertyT(_P.Fail(Failure(location, msg, difference)))  #153 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_fail_at)  #152 (line in Coconut source)


@_coconut_tco  #156 (line in Coconut source)
def failWith(difference: _coconut.typing.Optional[Diff], msg: str) -> PropertyT[T.Any, T.Any]:  #156 (line in Coconut source)
    """
    failWith :: (MonadTest m, HasCallStack) => Maybe Diff -> String -> m a
    """  #159 (line in Coconut source)
    site = getCaller()  #160 (line in Coconut source)
    return _coconut_tail_call_of(_fail_at)(site, msg, difference)  #161 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(failWith)  #156 (line in Coconut source)


@_coconut_tco  #164 (line in Coconut source)
def failure() -> PropertyT[T.Any, T.Any]:  #164 (line in Coconut source)
    """
    failure :: (MonadTest m, HasCallStack) => m a
    -- (a function, so that it can tell where it was called)
    """  #168 (line in Coconut source)
    site = getCaller()  #169 (line in Coconut source)
    return _coconut_tail_call_of(_fail_at)(site, "")  #170 (line in Coconut source)


#: success :: MonadTest m => m ()
if not TYPE_CHECKING: _coconut_lazy_annotate_def(failure)  #164 (line in Coconut source)


success: PropertyT[T.Any, Unit] = PropertyT(_P.Pure(()))  #174 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #174 (line in Coconut source)


def _exception_message(err: BaseException, *headers: str) -> str:  #177 (line in Coconut source)
    return "\n".join([*headers, f"━━━ Exception ({type(err).__name__}) ━━━", displayException(err).rstrip()])  #178 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_exception_message)  #177 (line in Coconut source)


@_coconut_tco  #181 (line in Coconut source)
def failException(err: BaseException) -> PropertyT[T.Any, T.Any]:  #181 (line in Coconut source)
    """
    failException :: (MonadTest m, HasCallStack) => SomeException -> m a
    """  #184 (line in Coconut source)
    site = getCaller()  #185 (line in Coconut source)
    return _coconut_tail_call_of(_fail_at)(site, _exception_message(err))  #186 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(failException)  #181 (line in Coconut source)


@_coconut_tco  #189 (line in Coconut source)
def failDiff(x: T.Any, y: T.Any) -> PropertyT[T.Any, T.Any]:  #189 (line in Coconut source)
    """
    failDiff :: (MonadTest m, Show a, Show b, HasCallStack) => a -> b -> m ()
    -- fails with the difference between the values
    """  #193 (line in Coconut source)
    site = getCaller()  #194 (line in Coconut source)
    return _coconut_tail_call_of(_fail_diff)(site, x, y)  #195 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(failDiff)  #189 (line in Coconut source)


@_coconut_tco  #198 (line in Coconut source)
def _fail_diff(site: _coconut.typing.Optional[Span], x: T.Any, y: T.Any) -> PropertyT[T.Any, T.Any]:  #198 (line in Coconut source)
    _coconut_where_found_0 = diffOf(x, y)  #202 (line in Coconut source)


    if (isinstance)(_coconut_where_found_0, Just):  #199 (line in Coconut source)
        return _coconut_tail_call_of(_fail_at)(site, "", _diff_of(_coconut_where_found_0.x))  #199 (line in Coconut source)
    return _coconut_tail_call_of(_fail_at)(site, "\n".join([  #199 (line in Coconut source)
        "Failed", "━━ lhs ━━", showPretty(x), "━━ rhs ━━", showPretty(y)]))  #200 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_fail_diff)  #198 (line in Coconut source)


if TYPE_CHECKING:  #205 (line in Coconut source)
    def _diff_of(found: ValueDiff) -> Diff:  #205 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #205 (line in Coconut source)
else:  #205 (line in Coconut source)
    @_coconut_match_params('0 found', {"found": 'ValueDiff', "return": 'Diff'})  #205 (line in Coconut source)
    def _diff_of(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #205 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #205 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #205 (line in Coconut source)

        if TYPE_CHECKING:  #205 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #205 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #205 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #205 (line in Coconut source)
        if not _coconut_match_check_0:  #207 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #207 (line in Coconut source)
            if TYPE_CHECKING:  #207 (line in Coconut source)
                _coconut_match_set_name_found = _coconut_sentinel  #207 (line in Coconut source)
                found = _coconut_sentinel  #207 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("found" in _coconut_match_kwargs)):  #207 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("found")  #207 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_0, ValueSame):  #207 (line in Coconut source)
                    _coconut_match_set_name_found = _coconut_match_temp_0  #207 (line in Coconut source)
                    _coconut_match_temp_1 = _coconut_match_fields(_coconut_match_temp_0, ValueSame, 'ValueSame', 1)  # type: _coconut_matched_fields  #207 (line in Coconut source)
                    if _coconut_match_temp_1 is not None:  #207 (line in Coconut source)
                        if not _coconut_match_kwargs:  #207 (line in Coconut source)
                            _coconut_match_check_0 = True  #207 (line in Coconut source)
            if _coconut_match_check_0:  #207 (line in Coconut source)
                found = _coconut_match_set_name_found  #207 (line in Coconut source)

                return Diff("━━━ Failed (", "", "no differences", "", ") ━━━", found)  #207 (line in Coconut source)

        if not _coconut_match_check_0:  #208 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #208 (line in Coconut source)
            if TYPE_CHECKING:  #208 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #208 (line in Coconut source)
                _coconut_match_set_name_found = _coconut_sentinel  #208 (line in Coconut source)
                found = _coconut_sentinel  #208 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("found" in _coconut_match_kwargs)):  #208 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("found")  #208 (line in Coconut source)
                _coconut_match_set_name_found = _coconut_match_temp_2  #208 (line in Coconut source)
                if not _coconut_match_kwargs:  #208 (line in Coconut source)
                    _coconut_match_check_0 = True  #208 (line in Coconut source)
            if _coconut_match_check_0:  #208 (line in Coconut source)
                found = _coconut_match_set_name_found  #208 (line in Coconut source)

                return Diff("━━━ Failed (", "- lhs", ") (", "+ rhs", ") ━━━", found)  #208 (line in Coconut source)


# Checking:



        if _coconut_match_check_0 is False:  #205 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _diff_of:', _coconut_match_args, _coconut_match_kwargs)  #205 (line in Coconut source)




@_coconut_tco  #214 (line in Coconut source)
def assert_(cond: bool) -> PropertyT[T.Any, Unit]:  #214 (line in Coconut source)
    """
    assert :: (MonadTest m, HasCallStack) => Bool -> m ()
    """  #217 (line in Coconut source)
    site = getCaller()  #218 (line in Coconut source)
    if cond:  #219 (line in Coconut source)
        return success  #219 (line in Coconut source)
    return _coconut_tail_call_of(_fail_at)(site, "")  #219 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(assert_)  #214 (line in Coconut source)


_coconut_typevar_A_5 = _coconut.typing.TypeVar("_coconut_typevar_A_5", infer_variance=True)  #222 (line in Coconut source)
_coconut_typevar_B_4 = _coconut.typing.TypeVar("_coconut_typevar_B_4", infer_variance=True)  #222 (line in Coconut source)

@_coconut_tco  #222 (line in Coconut source)
def diff(x: _coconut_typevar_A_5, op: _coconut.typing.Callable[[_coconut_typevar_A_5, _coconut_typevar_B_4], bool], y: _coconut_typevar_B_4) -> PropertyT[T.Any, Unit]:  #222 (line in Coconut source)
    """
    diff :: (MonadTest m, Show a, Show b, HasCallStack) => a -> (a -> b -> Bool) -> b -> m ()
    -- fails with the difference between x and y unless op(x, y):
    --  diff(len(xs), (<), 100)
    """  #227 (line in Coconut source)
    site = getCaller()  #228 (line in Coconut source)
    if op(x, y):  #229 (line in Coconut source)
        return success  #229 (line in Coconut source)
    return _coconut_tail_call_of(_fail_diff)(site, x, y)  #229 (line in Coconut source)




if not TYPE_CHECKING: _coconut_lazy_annotate_def(diff)  #222 (line in Coconut source)


@_coconut_tco  #236 (line in Coconut source)
def _coconut_op_U3d_U3d_U3d(x, y) -> PropertyT[T.Any, Unit]:  #236 (line in Coconut source)
    """
    (===) :: (MonadTest m, Eq a, Show a, HasCallStack) => a -> a -> m ()
    -- fails unless x and y are equal, with the difference between them
    """  #240 (line in Coconut source)
    site = getCaller()  #241 (line in Coconut source)
    if x == y:  #242 (line in Coconut source)
        return success  #242 (line in Coconut source)
    return _coconut_tail_call_of(_fail_diff)(site, x, y)  #242 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_op_U3d_U3d_U3d)  #236 (line in Coconut source)


@_coconut_tco  #245 (line in Coconut source)
def _coconut_op_U2f_U3d_U3d(x, y) -> PropertyT[T.Any, Unit]:  #245 (line in Coconut source)
    """
    (/==) :: (MonadTest m, Eq a, Show a, HasCallStack) => a -> a -> m ()
    -- fails if x and y are equal
    """  #249 (line in Coconut source)
    site = getCaller()  #250 (line in Coconut source)
    if x != y:  #251 (line in Coconut source)
        return success  #251 (line in Coconut source)
    return _coconut_tail_call_of(_fail_diff)(site, x, y)  #251 (line in Coconut source)


# Running things that might raise exceptions, to say where:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_op_U2f_U3d_U3d)  #245 (line in Coconut source)


_coconut_typevar_A_6 = _coconut.typing.TypeVar("_coconut_typevar_A_6", infer_variance=True)  #257 (line in Coconut source)

@_coconut_tco  #257 (line in Coconut source)
def eval(thunk: _coconut.typing.Callable[[], _coconut_typevar_A_6]) -> PropertyT[T.Any, _coconut_typevar_A_6]:  #257 (line in Coconut source)
    """
    eval :: (MonadTest m, HasCallStack) => a -> m a
    -- fails if calling thunk raises an exception (Python is strict, so it
    --  has to be a function)
    """  #262 (line in Coconut source)
    site = getCaller()  #263 (line in Coconut source)
    return _coconut_tail_call_of(_evaluated)(site, (), thunk)  #264 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(eval)  #257 (line in Coconut source)


_coconut_typevar_A_7 = _coconut.typing.TypeVar("_coconut_typevar_A_7", infer_variance=True)  #267 (line in Coconut source)

@_coconut_tco  #267 (line in Coconut source)
def evalNF(thunk: _coconut.typing.Callable[[], _coconut_typevar_A_7]) -> PropertyT[T.Any, _coconut_typevar_A_7]:  #267 (line in Coconut source)
    """
    evalNF :: (MonadTest m, NFData a, HasCallStack) => a -> m a
    -- eval, which evaluates the lazy parts of what thunk gives too
    """  #271 (line in Coconut source)
    site = getCaller()  #272 (line in Coconut source)
    return _coconut_tail_call_of(_evaluated)(site, ("━━━ Value could not be evaluated to normal form ━━━",), lambda: ident(thunk(), side_effect=rnf))  #273 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(evalNF)  #267 (line in Coconut source)


@_coconut_tco  #276 (line in Coconut source)
def _evaluated(site: _coconut.typing.Optional[Span], headers: T.Tuple[str, ...], thunk: _coconut.typing.Callable[[], T.Any]) -> PropertyT[T.Any, T.Any]:  #276 (line in Coconut source)
    return _coconut_tail_call_of(PropertyT(_P.Try(_P.Map(_P.Pure(()), lambda _: thunk()))).__bind__)(_coconut_lambda_partial(  #277 (line in Coconut source)
        either, lambda err: _fail_at(site, _exception_message(err, *headers)), pure))  #278 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_evaluated)  #276 (line in Coconut source)


@_coconut_tco  #282 (line in Coconut source)
def evalM(m: T.Any) -> T.Any:  #282 (line in Coconut source)
    """
    evalM :: (MonadTest m, MonadCatch m, HasCallStack) => m a -> m a
    -- fails if m raises an exception
    """  #286 (line in Coconut source)
    site = getCaller()  #287 (line in Coconut source)
    return _coconut_tail_call_of((bind))(_tried(m), _coconut_lambda_partial(either, lambda err: _fail_at(site, _exception_message(err)), pure))  #288 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(evalM)  #282 (line in Coconut source)


if TYPE_CHECKING:  #291 (line in Coconut source)
    @_coconut_tco  #291 (line in Coconut source)
    def _tried(m: T.Any) -> T.Any:  #291 (line in Coconut source)
        """try, which keeps what was logged before an exception if it's a property."""  #291 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #291 (line in Coconut source)
else:  #291 (line in Coconut source)
    @_coconut_tco  #291 (line in Coconut source)
    @_coconut_match_params('0 m', {"m": 'T.Any', "return": 'T.Any'})  #292 (line in Coconut source)
    def _tried(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #291 (line in Coconut source)
        """try, which keeps what was logged before an exception if it's a property."""  #291 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #291 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #291 (line in Coconut source)

        if TYPE_CHECKING:  #291 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #291 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #291 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #291 (line in Coconut source)
        if not _coconut_match_check_1:  #294 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #294 (line in Coconut source)
            if TYPE_CHECKING:  #294 (line in Coconut source)
                _coconut_match_set_name_m = _coconut_sentinel  #294 (line in Coconut source)
                m = _coconut_sentinel  #294 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("m" in _coconut_match_kwargs)):  #294 (line in Coconut source)
                _coconut_match_temp_3 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("m")  #294 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_3, PropertyT):  #294 (line in Coconut source)
                    _coconut_match_set_name_m = _coconut_match_temp_3  #294 (line in Coconut source)
                    if not _coconut_match_kwargs:  #294 (line in Coconut source)
                        _coconut_match_check_1 = True  #294 (line in Coconut source)
            if _coconut_match_check_1:  #294 (line in Coconut source)
                m = _coconut_match_set_name_m  #294 (line in Coconut source)

                return PropertyT(_P.Try(m.program))  #294 (line in Coconut source)

        if not _coconut_match_check_1:  #295 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #295 (line in Coconut source)
            if TYPE_CHECKING:  #295 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #295 (line in Coconut source)
                _coconut_match_set_name_m = _coconut_sentinel  #295 (line in Coconut source)
                m = _coconut_sentinel  #295 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("m" in _coconut_match_kwargs)):  #295 (line in Coconut source)
                _coconut_match_temp_4 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("m")  #295 (line in Coconut source)
                _coconut_match_set_name_m = _coconut_match_temp_4  #295 (line in Coconut source)
                if not _coconut_match_kwargs:  #295 (line in Coconut source)
                    _coconut_match_check_1 = True  #295 (line in Coconut source)
            if _coconut_match_check_1:  #295 (line in Coconut source)
                m = _coconut_match_set_name_m  #295 (line in Coconut source)

                return _coconut_tail_call_of(try_)(m)  #295 (line in Coconut source)



        if _coconut_match_check_1 is False:  #291 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _tried:', _coconut_match_args, _coconut_match_kwargs)  #291 (line in Coconut source)




_coconut_typevar_A_8 = _coconut.typing.TypeVar("_coconut_typevar_A_8", infer_variance=True)  #298 (line in Coconut source)

@_coconut_tco  #298 (line in Coconut source)
def evalIO(io: IO[_coconut_typevar_A_8]) -> PropertyT[T.Any, _coconut_typevar_A_8]:  #298 (line in Coconut source)
    """
    evalIO :: (MonadTest m, MonadIO m, HasCallStack) => IO a -> m a
    -- runs io, and fails if it raises an exception
    """  #302 (line in Coconut source)
    site = getCaller()  #303 (line in Coconut source)
    return _coconut_tail_call_of(PropertyT(_P.Try(_P.Lift(liftIO(io)))).__bind__)(_coconut_lambda_partial(  #304 (line in Coconut source)
        either, lambda err: _fail_at(site, _exception_message(err)), pure))  #305 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(evalIO)  #298 (line in Coconut source)


@_coconut_tco  #309 (line in Coconut source)
def _right(site: _coconut.typing.Optional[Span], x: Either[T.Any, T.Any]) -> PropertyT[T.Any, T.Any]:  #309 (line in Coconut source)
    return _coconut_tail_call_of(either)(lambda err: _fail_at(site, showPretty(err)), PropertyT.__pure__, x)  #310 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_right)  #309 (line in Coconut source)


_coconut_typevar_A_9 = _coconut.typing.TypeVar("_coconut_typevar_A_9", infer_variance=True)  #313 (line in Coconut source)

@_coconut_tco  #313 (line in Coconut source)
def evalEither(x: Either[T.Any, _coconut_typevar_A_9]) -> PropertyT[T.Any, _coconut_typevar_A_9]:  #313 (line in Coconut source)
    """
    evalEither :: (MonadTest m, Show x, HasCallStack) => Either x a -> m a
    -- fails for a Left
    """  #317 (line in Coconut source)
    site = getCaller()  #318 (line in Coconut source)
    return _coconut_tail_call_of(_right)(site, x)  #319 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(evalEither)  #313 (line in Coconut source)


@_coconut_tco  #322 (line in Coconut source)
def evalEitherM(m: T.Any) -> T.Any:  #322 (line in Coconut source)
    """
    evalEitherM :: (MonadTest m, Show x, MonadCatch m, HasCallStack) => m (Either x a) -> m a
    """  #325 (line in Coconut source)
    site = getCaller()  #326 (line in Coconut source)
    return _coconut_tail_call_of((bind))(_tried(m), _coconut_lambda_partial(either, lambda err: _fail_at(site, _exception_message(err)), lambda x: _right(site, x)))  #327 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(evalEitherM)  #322 (line in Coconut source)


@_coconut_tco  #330 (line in Coconut source)
def evalExceptT(m: T.Any) -> T.Any:  #330 (line in Coconut source)
    """
    evalExceptT :: (MonadTest m, Show x, HasCallStack) => ExceptT x m a -> m a
    """  #333 (line in Coconut source)
    site = getCaller()  #334 (line in Coconut source)
    return _coconut_tail_call_of((bind))(runExceptT(m), (lambda x: _right(site, x)))  #335 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(evalExceptT)  #330 (line in Coconut source)


@_coconut_tco  #338 (line in Coconut source)
def _present(site: _coconut.typing.Optional[Span], x: Maybe[T.Any]) -> PropertyT[T.Any, T.Any]:  #338 (line in Coconut source)
    if (isinstance)(x, Just):  #339 (line in Coconut source)
        return _coconut_tail_call_of(PropertyT.__pure__)(x.x)  #339 (line in Coconut source)
    return _coconut_tail_call_of(_fail_at)(site, "the value was Nothing")  #339 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_present)  #338 (line in Coconut source)


_coconut_typevar_A_10 = _coconut.typing.TypeVar("_coconut_typevar_A_10", infer_variance=True)  #342 (line in Coconut source)

@_coconut_tco  #342 (line in Coconut source)
def evalMaybe(x: Maybe[_coconut_typevar_A_10]) -> PropertyT[T.Any, _coconut_typevar_A_10]:  #342 (line in Coconut source)
    """
    evalMaybe :: (MonadTest m, Show a, HasCallStack) => Maybe a -> m a
    -- fails for Nothing
    """  #346 (line in Coconut source)
    site = getCaller()  #347 (line in Coconut source)
    return _coconut_tail_call_of(_present)(site, x)  #348 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(evalMaybe)  #342 (line in Coconut source)


@_coconut_tco  #351 (line in Coconut source)
def evalMaybeM(m: T.Any) -> T.Any:  #351 (line in Coconut source)
    """
    evalMaybeM :: (MonadTest m, Show a, MonadCatch m, HasCallStack) => m (Maybe a) -> m a
    """  #354 (line in Coconut source)
    site = getCaller()  #355 (line in Coconut source)
    return _coconut_tail_call_of((bind))(_tried(m), _coconut_lambda_partial(either, lambda err: _fail_at(site, _exception_message(err)), lambda x: _present(site, x)))  #356 (line in Coconut source)


# Notes, which are shown if the test fails:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(evalMaybeM)  #351 (line in Coconut source)


def _log(entry: Log) -> PropertyT[T.Any, Unit]:  #362 (line in Coconut source)
    return PropertyT(_P.Log(entry))  #362 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_log)  #362 (line in Coconut source)


@_coconut_tco  #365 (line in Coconut source)
def annotate(note: str) -> PropertyT[T.Any, Unit]:  #365 (line in Coconut source)
    """
    annotate :: (MonadTest m, HasCallStack) => String -> m ()
    -- shows note under this line of the source
    """  #369 (line in Coconut source)
    site = getCaller()  #370 (line in Coconut source)
    return _coconut_tail_call_of(_log)(Annotation(site, const(note)))  #371 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(annotate)  #365 (line in Coconut source)


@_coconut_tco  #374 (line in Coconut source)
def annotateShow(x: T.Any) -> PropertyT[T.Any, Unit]:  #374 (line in Coconut source)
    """
    annotateShow :: (MonadTest m, Show a, HasCallStack) => a -> m ()
    """  #377 (line in Coconut source)
    site = getCaller()  #378 (line in Coconut source)
    return _coconut_tail_call_of(_log)(Annotation(site, _coconut_partial(prettyShown, show(x))))  #379 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(annotateShow)  #374 (line in Coconut source)


@_coconut_tco  #382 (line in Coconut source)
def footnote(note: str) -> PropertyT[T.Any, Unit]:  #382 (line in Coconut source)
    """
    footnote :: MonadTest m => String -> m ()
    -- shows note after the source
    """  #386 (line in Coconut source)
    return _coconut_tail_call_of(_log)(Footnote(const(note)))  #387 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(footnote)  #382 (line in Coconut source)


@_coconut_tco  #390 (line in Coconut source)
def footnoteShow(x: T.Any) -> PropertyT[T.Any, Unit]:  #390 (line in Coconut source)
    """
    footnoteShow :: (MonadTest m, Show a) => a -> m ()
    """  #393 (line in Coconut source)
    return _coconut_tail_call_of(_log)(Footnote(_coconut_partial(prettyShown, show(x))))  #394 (line in Coconut source)


# Generating:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(footnoteShow)  #390 (line in Coconut source)


_coconut_typevar_A_11 = _coconut.typing.TypeVar("_coconut_typevar_A_11", infer_variance=True)  #400 (line in Coconut source)

@_coconut_tco  #400 (line in Coconut source)
def forAllWith(render: _coconut.typing.Callable[[_coconut_typevar_A_11], str], g: GenT[T.Any, _coconut_typevar_A_11]) -> PropertyT[T.Any, _coconut_typevar_A_11]:  #400 (line in Coconut source)
    """
    forAllWith :: (Monad m, HasCallStack) => (a -> String) -> Gen a -> PropertyT m a
    -- forAll, for a value that show doesn't work for
    """  #404 (line in Coconut source)
    site = getCaller()  #405 (line in Coconut source)
    return _coconut_tail_call_of(_drawn)(site, lambda x: const(render(x)), g)  #406 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(forAllWith)  #400 (line in Coconut source)


class ShownLater():  #409 (line in Coconut source)
    """Something that's slow to show and never changes, so forAll only shows it if it's needed."""  #410 (line in Coconut source)


def _shown(x: T.Any) -> _coconut.typing.Callable[[], str]:  #413 (line in Coconut source)
# (other values are shown right away, in case they're changed later, though they're only laid out if needed)
    return (_coconut_implicit_lambda(lambda _=None: prettyShown(show(x)))) if (isinstance)(x, ShownLater) else _coconut_partial(prettyShown, show(x))  #415 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_shown)  #413 (line in Coconut source)


_coconut_typevar_A_12 = _coconut.typing.TypeVar("_coconut_typevar_A_12", infer_variance=True)  #418 (line in Coconut source)

@_coconut_tco  #418 (line in Coconut source)
def forAll(g: GenT[T.Any, _coconut_typevar_A_12]) -> PropertyT[T.Any, _coconut_typevar_A_12]:  #418 (line in Coconut source)
    """
    forAll :: (Monad m, Show a, HasCallStack) => Gen a -> PropertyT m a
    -- generates a value, which is shown if the test fails
    """  #422 (line in Coconut source)
    site = getCaller()  #423 (line in Coconut source)
    return _coconut_tail_call_of(_drawn)(site, _shown, g)  #424 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(forAll)  #418 (line in Coconut source)


@_coconut_tco  #427 (line in Coconut source)
def _drawn(site: _coconut.typing.Optional[Span], text: _coconut.typing.Callable[[T.Any], (_coconut.typing.Callable[[], str])], g: T.Any) -> PropertyT[T.Any, T.Any]:  #427 (line in Coconut source)
    return _coconut_tail_call_of(PropertyT(asGenT(g).program).__bind__)(lambda x: _log(Annotation(site, text(x))).__fmap__(const(x)))  #428 (line in Coconut source)


# (a GenT with effects can be used in the same way)
if not TYPE_CHECKING: _coconut_lazy_annotate_def(_drawn)  #427 (line in Coconut source)


forAllT = forAll  #432 (line in Coconut source)
forAllWithT = forAllWith  #433 (line in Coconut source)

#: discard :: Monad m => PropertyT m a
#: -- gives up on this test, which then doesn't count as one
discard: PropertyT[T.Any, T.Any] = PropertyT(_P.Discard())  #437 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #437 (line in Coconut source)


# Coverage:


@_coconut_tco  #443 (line in Coconut source)
def cover(minimum: CoverPercentage, name: LabelName, covered: bool) -> PropertyT[T.Any, Unit]:  #443 (line in Coconut source)
    """
    cover :: (MonadTest m, HasCallStack) => CoverPercentage -> LabelName -> Bool -> m ()
    -- classify, but the property fails if less than minimum percent of the
    --  tests are covered
    """  #448 (line in Coconut source)
    site = getCaller()  #449 (line in Coconut source)
    return _coconut_tail_call_of(_log)(Labelled(Label(name, site, minimum, covered)))  #450 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(cover)  #443 (line in Coconut source)


@_coconut_tco  #453 (line in Coconut source)
def classify(name: LabelName, covered: bool) -> PropertyT[T.Any, Unit]:  #453 (line in Coconut source)
    """
    classify :: (MonadTest m, HasCallStack) => LabelName -> Bool -> m ()
    -- reports what percent of the tests are covered
    """  #457 (line in Coconut source)
    site = getCaller()  #458 (line in Coconut source)
    return _coconut_tail_call_of(_log)(Labelled(Label(name, site, 0, covered)))  #459 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(classify)  #453 (line in Coconut source)


@_coconut_tco  #462 (line in Coconut source)
def label(name: LabelName) -> PropertyT[T.Any, Unit]:  #462 (line in Coconut source)
    """
    label :: (MonadTest m, HasCallStack) => LabelName -> m ()
    """  #465 (line in Coconut source)
    site = getCaller()  #466 (line in Coconut source)
    return _coconut_tail_call_of(_log)(Labelled(Label(name, site, 0, True)))  #467 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(label)  #462 (line in Coconut source)


@_coconut_tco  #470 (line in Coconut source)
def collect(x: T.Any) -> PropertyT[T.Any, Unit]:  #470 (line in Coconut source)
    """
    collect :: (MonadTest m, Show a, HasCallStack) => a -> m ()
    -- a label for what x shows as
    """  #474 (line in Coconut source)
    site = getCaller()  #475 (line in Coconut source)
    return _coconut_tail_call_of(_log)(Labelled(Label(show(x), site, 0, True)))  #476 (line in Coconut source)


#: newtype Coverage a = Coverage {coverageLabels :: Map LabelName (Label a)}
if not TYPE_CHECKING: _coconut_lazy_annotate_def(collect)  #470 (line in Coconut source)


_coconut_typevar_A_13 = _coconut.typing.TypeVar("_coconut_typevar_A_13", infer_variance=True)  #480 (line in Coconut source)
if TYPE_CHECKING:  #480 (line in Coconut source)
    Coverage = _coconut.TypeAliasType("Coverage", 'T.Mapping[LabelName, Label[_coconut_typevar_A_13]]', type_params=(_coconut_typevar_A_13,))  # type: _coconut.typing.TypeAlias  #480 (line in Coconut source)
else:  #480 (line in Coconut source)
    Coverage = _coconut_type_alias('Coverage', 'T.Mapping[LabelName, Label[_coconut_typevar_A_13]]', _coconut.globals(), None, None, (_coconut_typevar_A_13,))  #480 (line in Coconut source)



def journalCoverage(logs: _coconut.typing.Iterable[Log]) -> Coverage[int]:  #483 (line in Coconut source)
    """
    journalCoverage :: Journal -> Coverage CoverCount
    -- 1 for each label that a test is in, and 0 for the others
    """  #487 (line in Coconut source)
    if TYPE_CHECKING:  #488 (line in Coconut source)
        _coconut_lambda_0 = (lambda _coconut_lambda_arg_0: ([((name, labels[-1]._replace(labelAnnotation=int(any((l.labelAnnotation for l in labels)))))) for [name, labels] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #489 (line in Coconut source)
    else:  #488 (line in Coconut source)
        @_coconut_match_params('1 _coconut_match_arg_0')  #488 (line in Coconut source)
        def _coconut_lambda_0(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #488 (line in Coconut source)
            _coconut_match_check_2 = False  #488 (line in Coconut source)
            if TYPE_CHECKING:  #488 (line in Coconut source)
                _coconut_match_set_name_name = _coconut_sentinel  #488 (line in Coconut source)
                _coconut_match_set_name_labels = _coconut_sentinel  #488 (line in Coconut source)
                name = _coconut_sentinel  #488 (line in Coconut source)
                labels = _coconut_sentinel  #488 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #489 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #488 (line in Coconut source)
            if _coconut_match_args_len == 1:  #488 (line in Coconut source)
                _coconut_match_temp_5 = _coconut_match_args[0]  #488 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_5, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_5, _coconut.list) or _coconut.isinstance(_coconut_match_temp_5, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_5) == 2):  #488 (line in Coconut source)
                    _coconut_match_set_name_name = _coconut_match_temp_5[0]  #488 (line in Coconut source)
                    _coconut_match_set_name_labels = _coconut_match_temp_5[1]  #488 (line in Coconut source)
                    if not _coconut_match_kwargs:  #488 (line in Coconut source)
                        _coconut_match_check_2 = True  #488 (line in Coconut source)
            if _coconut_match_check_2:  #488 (line in Coconut source)
                name = _coconut_match_set_name_name  #488 (line in Coconut source)
                labels = _coconut_match_set_name_labels  #488 (line in Coconut source)
            if _coconut_match_check_2 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_5, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_5, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_5, _coconut.str_like_types)):  #488 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def ((name, labels)) => (name, labels[-1]._replace(labelAnnotation=int(any(l.labelAnnotation for l in labels))))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #488 (line in Coconut source)
            if _coconut_match_check_2 is False:  #488 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((name, labels)) => (name, labels[-1]._replace(labelAnnotation=int(any(l.labelAnnotation for l in labels))))', _coconut_match_args, _coconut_match_kwargs)  #488 (line in Coconut source)
            return (name, labels[-1]._replace(labelAnnotation=int(any((l.labelAnnotation for l in labels)))))  #489 (line in Coconut source)

    return (dict)(  #490 (line in Coconut source)
        (map)(  #488 (line in Coconut source)
        ((lambda _coconut_lambda_arg_0: ([((name, labels[-1]._replace(labelAnnotation=int(any((l.labelAnnotation for l in labels)))))) for [name, labels] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_0),  #489 (line in Coconut source)
        (collectby(((lambda _coconut_obj: _coconut_obj.labelName) if TYPE_CHECKING else _coconut.operator.attrgetter("labelName")), [log.label for log in logs if (isinstance)(log, Labelled)])).items()))  #488 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(journalCoverage)  #483 (line in Coconut source)


def combineCoverage(old: Coverage[int], new: Coverage[int]) -> Coverage[int]:  #493 (line in Coconut source)
    """(<>) for coverage: adds up the counts."""  #494 (line in Coconut source)
    return {**old, **{  #495 (line in Coconut source)
        name: l._replace(labelAnnotation=l.labelAnnotation + old[name].labelAnnotation) if name in old else l  #496 (line in Coconut source)
        for name, l in new.items()}}  #497 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(combineCoverage)  #493 (line in Coconut source)


def coverPercentage(tests: int, covered: int) -> CoverPercentage:  #501 (line in Coconut source)
    """
    coverPercentage :: TestCount -> CoverCount -> CoverPercentage
    -- to one decimal place
    """  #505 (line in Coconut source)
    return round(covered / tests * 1000) / 10 if tests else 0.0  #506 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(coverPercentage)  #501 (line in Coconut source)


def labelCovered(tests: int, l: Label[int]) -> bool:  #509 (line in Coconut source)
    """
    labelCovered :: TestCount -> Label CoverCount -> Bool
    """  #512 (line in Coconut source)
# (without any tests, there's nothing that could be covered)
    return l.labelMinimum <= 0 or coverPercentage(tests, l.labelAnnotation) >= l.labelMinimum  #514 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(labelCovered)  #509 (line in Coconut source)


def coverageFailures(tests: int, coverage: Coverage[int]) -> T.List[Label[int]]:  #517 (line in Coconut source)
    """
    coverageFailures :: TestCount -> Coverage CoverCount -> [Label CoverCount]
    """  #520 (line in Coconut source)
    return [l for l in coverage.values() if not labelCovered(tests, l)]  #521 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(coverageFailures)  #517 (line in Coconut source)


def coverageSuccess(tests: int, coverage: Coverage[int]) -> bool:  #524 (line in Coconut source)
    """
    coverageSuccess :: TestCount -> Coverage CoverCount -> Bool
    """  #527 (line in Coconut source)
    return not coverageFailures(tests, coverage)  #528 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(coverageSuccess)  #524 (line in Coconut source)


def confidenceSuccess(tests: int, confidence: int, coverage: Coverage[int]) -> bool:  #531 (line in Coconut source)
    """
    confidenceSuccess :: TestCount -> Confidence -> Coverage CoverCount -> Bool
    -- whether it's (almost) certain that every label is covered enough
    """  #535 (line in Coconut source)
    return all((_bounds(tests, confidence, l)[0] >= l.labelMinimum / 100 for l in coverage.values()))  #536 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(confidenceSuccess)  #531 (line in Coconut source)


def confidenceFailure(tests: int, confidence: int, coverage: Coverage[int]) -> bool:  #539 (line in Coconut source)
    """
    confidenceFailure :: TestCount -> Confidence -> Coverage CoverCount -> Bool
    -- whether it's (almost) certain that some label isn't
    """  #543 (line in Coconut source)
    return any((_bounds(tests, confidence, l)[1] < l.labelMinimum / 100 for l in coverage.values()))  #544 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(confidenceFailure)  #539 (line in Coconut source)


@_coconut_tco  #547 (line in Coconut source)
def _bounds(tests: int, confidence: int, l: Label[int]) -> (_coconut.typing.Tuple[float, float]):  #547 (line in Coconut source)
    return _coconut_tail_call_of(wilsonBounds)(l.labelAnnotation, tests, 1 / confidence)  #548 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_bounds)  #547 (line in Coconut source)


def wilsonBounds(positives: int, total: int, acceptance: float) -> (_coconut.typing.Tuple[float, float]):  #551 (line in Coconut source)
    """
    wilsonBounds :: Integer -> Integer -> Double -> (Double, Double)
    -- the Wilson score interval for a proportion
    """  #555 (line in Coconut source)
    _coconut_where_p_0 = positives / total  #557 (line in Coconut source)
    _coconut_where_z_0 = _statistics.NormalDist().inv_cdf(1 - acceptance / 2)  #558 (line in Coconut source)
    _coconut_where_denominator_0 = 1 + _coconut_where_z_0**2 / total  #559 (line in Coconut source)
    _coconut_where_midpoint_0 = _coconut_where_p_0 + _coconut_where_z_0**2 / (2 * total)  #560 (line in Coconut source)
    _coconut_where_offset_0 = _coconut_where_z_0 / _coconut_where_denominator_0 * (_coconut_where_p_0 * (1 - _coconut_where_p_0) / total + _coconut_where_z_0**2 / (4 * total**2))**0.5  #561 (line in Coconut source)


# Which tests to run:


    return ((_coconut_where_midpoint_0 - _coconut_where_offset_0) / _coconut_where_denominator_0, (_coconut_where_midpoint_0 + _coconut_where_offset_0) / _coconut_where_denominator_0)  #556 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(wilsonBounds)  #551 (line in Coconut source)


class _coconut_union_Skip(_coconut.union_base):  #567 (line in Coconut source)
    """
    data Skip
      = SkipNothing
      | SkipToTest TestCount DiscardCount
      | SkipToShrink TestCount DiscardCount ShrinkPath
    -- where to go straight to: a test, or one of its shrinks. A str like
    --  "12:aB2", as in the report of a failure, works too.
    """  #575 (line in Coconut source)
    __slots__ = ()  #567 (line in Coconut source)
    if TYPE_CHECKING:  #567 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[SkipNothing], _coconut.typing.Type[SkipToTest], _coconut.typing.Type[SkipToShrink]], ...]]'  #567 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_Skip]]'  #567 (line in Coconut source)
    else:  #567 (line in Coconut source)
        _coconut_union_variants = ('SkipNothing', 'SkipToTest', 'SkipToShrink')  #567 (line in Coconut source)
_coconut.class_named(_coconut_py_str('Skip'))(_coconut_union_Skip)  #567 (line in Coconut source)
class SkipNothing(_coconut_union_Skip, _coconut.collections.namedtuple("SkipNothing", ()), _coconut.union_variant):  #576 (line in Coconut source)
    __slots__ = ()  #576 (line in Coconut source)
    _coconut_is_data = True  #576 (line in Coconut source)
    __match_args__ = ()  #576 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #576 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #576 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #576 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #576 (line in Coconut source)
    def __eq__(self, other):  #576 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #576 (line in Coconut source)
    def __hash__(self):  #576 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #576 (line in Coconut source)
    if not TYPE_CHECKING:  #576 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #576 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #576 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #576 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #576 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #576 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #576 (line in Coconut source)

class SkipToTest(_coconut_union_Skip, _coconut.typing.NamedTuple("SkipToTest", [("tests", 'int'), ("discards", 'int')]), _coconut.union_variant):  #577 (line in Coconut source)
    __slots__ = ()  #577 (line in Coconut source)
    _coconut_is_data = True  #577 (line in Coconut source)
    __match_args__ = ('tests', 'discards')  #577 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #577 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #577 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #577 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #577 (line in Coconut source)
    def __eq__(self, other):  #577 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #577 (line in Coconut source)
    def __hash__(self):  #577 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #577 (line in Coconut source)
    if not TYPE_CHECKING:  #577 (line in Coconut source)
        tests: int  #577 (line in Coconut source)
        discards: int  #577 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #577 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #577 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #577 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #577 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #577 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (tests, discards,) = _coconut.data_field_getters(2)  #577 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #577 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('tests', 'discards'))  #577 (line in Coconut source)
class SkipToShrink(_coconut_union_Skip, _coconut.typing.NamedTuple("SkipToShrink", [("tests", 'int'), ("discards", 'int'), ("path", 'T.Tuple[int, ...]')]), _coconut.union_variant):  #578 (line in Coconut source)
    __slots__ = ()  #578 (line in Coconut source)
    _coconut_is_data = True  #578 (line in Coconut source)
    __match_args__ = ('tests', 'discards', 'path')  #578 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #578 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #578 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #578 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #578 (line in Coconut source)
    def __eq__(self, other):  #578 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #578 (line in Coconut source)
    def __hash__(self):  #578 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #578 (line in Coconut source)
    if not TYPE_CHECKING:  #578 (line in Coconut source)
        tests: int  #578 (line in Coconut source)
        discards: int  #578 (line in Coconut source)
        path: T.Tuple[int, ...]  #578 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #578 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #578 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #578 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #578 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #578 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (tests, discards, path,) = _coconut.data_field_getters(3)  #578 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #578 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('tests', 'discards', 'path'))  #578 (line in Coconut source)


if TYPE_CHECKING:  #567 (line in Coconut source)
    Skip = SkipNothing | SkipToTest | SkipToShrink  #567 (line in Coconut source)
else:  #567 (line in Coconut source)
    _coconut_union_Skip.__union_variants__ = (SkipNothing, SkipToTest, SkipToShrink)  #567 (line in Coconut source)
    _coconut_union_Skip.__union__ = _coconut_union_Skip  #567 (line in Coconut source)
    Skip = _coconut_union_Skip  #567 (line in Coconut source)

if TYPE_CHECKING:  #581 (line in Coconut source)
    def skipCompress(skip: Skip) -> str:  #581 (line in Coconut source)
        """
    skipCompress :: Skip -> String
    """  #581 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #581 (line in Coconut source)
    def _coconut_case_def_exhaustiveness_check_0_0(skip: Skip) -> None:  #581 (line in Coconut source)
        if _coconut.isinstance(skip, SkipNothing) or _coconut.isinstance(skip, SkipToTest) or _coconut.isinstance(skip, SkipToShrink):  #581 (line in Coconut source)
            pass  #581 (line in Coconut source)
        else:  #581 (line in Coconut source)
            _coconut.match_must_be_total(skip)  #581 (line in Coconut source)

else:  #581 (line in Coconut source)
    @_coconut_match_params('1 skip', {"skip": 'Skip', "return": 'str'})  #581 (line in Coconut source)
    def skipCompress(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #581 (line in Coconut source)
        """
    skipCompress :: Skip -> String
    """  #581 (line in Coconut source)

        _coconut_match_check_3 = False  # type: _coconut.bool  #581 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #581 (line in Coconut source)

        if TYPE_CHECKING:  #581 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #581 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #581 (line in Coconut source)
        if not _coconut_match_check_3:  #586 (line in Coconut source)
            if _coconut_match_args_len == 1:  #586 (line in Coconut source)
                _coconut_match_temp_6 = _coconut_match_args[0]  #586 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_6, SkipNothing):  #586 (line in Coconut source)
                    _coconut_match_temp_7 = _coconut_match_temp_6 if _coconut_type(_coconut_match_temp_6) is SkipNothing and _coconut.len(_coconut_match_temp_6) == 0 else _coconut_match_data_fields(_coconut_match_temp_6, SkipNothing, 'SkipNothing', 0)  #586 (line in Coconut source)
                    if _coconut_match_temp_7 is not None:  #586 (line in Coconut source)
                        if not _coconut_match_kwargs:  #586 (line in Coconut source)
                            _coconut_match_check_3 = True  #586 (line in Coconut source)
            if _coconut_match_check_3:  #586 (line in Coconut source)

                return ""  #586 (line in Coconut source)

        if not _coconut_match_check_3:  #587 (line in Coconut source)
            if TYPE_CHECKING:  #587 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #587 (line in Coconut source)
                _coconut_match_set_name_tests = _coconut_sentinel  #587 (line in Coconut source)
                tests = _coconut_sentinel  #587 (line in Coconut source)
            if _coconut_match_args_len == 1:  #587 (line in Coconut source)
                _coconut_match_temp_8 = _coconut_match_args[0]  #587 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_8, SkipToTest):  #587 (line in Coconut source)
                    _coconut_match_temp_9 = _coconut_match_temp_8 if _coconut_type(_coconut_match_temp_8) is SkipToTest and _coconut.len(_coconut_match_temp_8) == 2 else _coconut_match_data_fields(_coconut_match_temp_8, SkipToTest, 'SkipToTest', 2)  #587 (line in Coconut source)
                    if (_coconut_match_temp_9 is not None) and (_coconut_match_temp_9[1] == 0):  #587 (line in Coconut source)
                        _coconut_match_set_name_tests = _coconut_match_temp_9[0]  #587 (line in Coconut source)
                        if not _coconut_match_kwargs:  #587 (line in Coconut source)
                            _coconut_match_check_3 = True  #587 (line in Coconut source)
            if _coconut_match_check_3:  #587 (line in Coconut source)
                tests = _coconut_match_set_name_tests  #587 (line in Coconut source)

                return str(tests)  #587 (line in Coconut source)

        if not _coconut_match_check_3:  #588 (line in Coconut source)
            if TYPE_CHECKING:  #588 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #588 (line in Coconut source)
                _coconut_match_set_name_tests = _coconut_sentinel  #588 (line in Coconut source)
                _coconut_match_set_name_discards = _coconut_sentinel  #588 (line in Coconut source)
                tests = _coconut_sentinel  #588 (line in Coconut source)
                discards = _coconut_sentinel  #588 (line in Coconut source)
            if _coconut_match_args_len == 1:  #588 (line in Coconut source)
                _coconut_match_temp_10 = _coconut_match_args[0]  #588 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_10, SkipToTest):  #588 (line in Coconut source)
                    _coconut_match_temp_11 = _coconut_match_temp_10 if _coconut_type(_coconut_match_temp_10) is SkipToTest and _coconut.len(_coconut_match_temp_10) == 2 else _coconut_match_data_fields(_coconut_match_temp_10, SkipToTest, 'SkipToTest', 2)  #588 (line in Coconut source)
                    if _coconut_match_temp_11 is not None:  #588 (line in Coconut source)
                        _coconut_match_set_name_tests = _coconut_match_temp_11[0]  #588 (line in Coconut source)
                        _coconut_match_set_name_discards = _coconut_match_temp_11[1]  #588 (line in Coconut source)
                        if not _coconut_match_kwargs:  #588 (line in Coconut source)
                            _coconut_match_check_3 = True  #588 (line in Coconut source)
            if _coconut_match_check_3:  #588 (line in Coconut source)
                tests = _coconut_match_set_name_tests  #588 (line in Coconut source)
                discards = _coconut_match_set_name_discards  #588 (line in Coconut source)

                return f"{tests}/{discards}"  #588 (line in Coconut source)

        if not _coconut_match_check_3:  #589 (line in Coconut source)
            if TYPE_CHECKING:  #589 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #589 (line in Coconut source)
                _coconut_match_set_name_tests = _coconut_sentinel  #589 (line in Coconut source)
                _coconut_match_set_name_discards = _coconut_sentinel  #589 (line in Coconut source)
                _coconut_match_set_name_path = _coconut_sentinel  #589 (line in Coconut source)
                tests = _coconut_sentinel  #589 (line in Coconut source)
                discards = _coconut_sentinel  #589 (line in Coconut source)
                path = _coconut_sentinel  #589 (line in Coconut source)
            if _coconut_match_args_len == 1:  #589 (line in Coconut source)
                _coconut_match_temp_12 = _coconut_match_args[0]  #589 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_12, SkipToShrink):  #589 (line in Coconut source)
                    _coconut_match_temp_13 = _coconut_match_temp_12 if _coconut_type(_coconut_match_temp_12) is SkipToShrink and _coconut.len(_coconut_match_temp_12) == 3 else _coconut_match_data_fields(_coconut_match_temp_12, SkipToShrink, 'SkipToShrink', 3)  #589 (line in Coconut source)
                    if _coconut_match_temp_13 is not None:  #589 (line in Coconut source)
                        _coconut_match_set_name_tests = _coconut_match_temp_13[0]  #589 (line in Coconut source)
                        _coconut_match_set_name_discards = _coconut_match_temp_13[1]  #589 (line in Coconut source)
                        _coconut_match_set_name_path = _coconut_match_temp_13[2]  #589 (line in Coconut source)
                        if not _coconut_match_kwargs:  #589 (line in Coconut source)
                            _coconut_match_check_3 = True  #589 (line in Coconut source)
            if _coconut_match_check_3:  #589 (line in Coconut source)
                tests = _coconut_match_set_name_tests  #589 (line in Coconut source)
                discards = _coconut_match_set_name_discards  #589 (line in Coconut source)
                path = _coconut_match_set_name_path  #589 (line in Coconut source)

                return f"{skipCompress(SkipToTest(tests, discards))}:{shrinkPathCompress(path)}"  #590 (line in Coconut source)



        if _coconut_match_check_3 is False:  #581 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def skipCompress:', _coconut_match_args, _coconut_match_kwargs)  #581 (line in Coconut source)




def shrinkPathCompress(path: _coconut.typing.Iterable[int]) -> str:  #593 (line in Coconut source)
    """
    shrinkPathCompress :: ShrinkPath -> String
    -- which shrink was taken each time, in base 26, with how many times in
    --  a row, and in lowercase and uppercase by turns
    """  #598 (line in Coconut source)
    return "".join(  #599 (line in Coconut source)
        (_in_letters(n, a) + (str(times) if times > 1 else "")  #600 (line in Coconut source)
        for a, (n, times) in zip(cycle("aA"), [(n, len(list(same))) for n, same in _itertools.groupby(path)])))  #601 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(shrinkPathCompress)  #593 (line in Coconut source)


def _in_letters(n: int, a: str) -> str:  #605 (line in Coconut source)
    return (_in_letters(n // 26, a) if n >= 26 else "") + chr(ord(a) + n % 26)  #606 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_in_letters)  #605 (line in Coconut source)


_skip = _re.compile(r"(\d+)(?:/(\d+))?(?::((?:(?:[a-z]+|[A-Z]+)\d*)*))?")  #609 (line in Coconut source)
_shrink_steps = _re.compile(r"([a-z]+|[A-Z]+)(\d*)")  #610 (line in Coconut source)


@_coconut_tco  #613 (line in Coconut source)
def skipDecompress(text: str) -> Maybe[Skip]:  #613 (line in Coconut source)
    """
    skipDecompress :: String -> Maybe Skip
    """  #616 (line in Coconut source)
    _coconut_where_found_1 = _skip.fullmatch(text)  #621 (line in Coconut source)


    if not text:  #617 (line in Coconut source)
        return _coconut_tail_call_of(Just)(SkipNothing())  #617 (line in Coconut source)
    if _coconut_where_found_1 is None:  #617 (line in Coconut source)
        return nothing  #617 (line in Coconut source)
    return _coconut_tail_call_of(Just)(  #617 (line in Coconut source)
        SkipToTest(int(_coconut_where_found_1[1]), int(_coconut_where_found_1[2] or 0)) if _coconut_where_found_1[3] is None  #618 (line in Coconut source)
        else SkipToShrink(int(_coconut_where_found_1[1]), int(_coconut_where_found_1[2] or 0), shrinkPathDecompress(_coconut_where_found_1[3])))  #619 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(skipDecompress)  #613 (line in Coconut source)


def shrinkPathDecompress(text: str) -> T.Tuple[int, ...]:  #624 (line in Coconut source)
    """
    shrinkPathDecompress :: String -> Maybe ShrinkPath
    """  #627 (line in Coconut source)
    return tuple((n for letters, times in _shrink_steps.findall(text) for n in [_from_letters(letters),] * int(times or 1)))  #628 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(shrinkPathDecompress)  #624 (line in Coconut source)


def _from_letters(letters: str) -> int:  #631 (line in Coconut source)
    return reduce(lambda acc, c: acc * 26 + ord(c) - ord("a"), letters.lower(), 0)  #631 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_from_letters)  #631 (line in Coconut source)


if TYPE_CHECKING:  #634 (line in Coconut source)
    def toSkip(skip: _coconut.typing.Union[Skip, str]) -> Skip:  #634 (line in Coconut source)
        """What fromString does for Skips (and for a Skip, nothing)."""  #634 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #634 (line in Coconut source)
else:  #634 (line in Coconut source)
    @_coconut_match_params('0 skip', {"skip": '_coconut.typing.Union[Skip, str]', "return": 'Skip'})  #634 (line in Coconut source)
    def toSkip(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #634 (line in Coconut source)
        """What fromString does for Skips (and for a Skip, nothing)."""  #634 (line in Coconut source)

        _coconut_match_check_4 = False  # type: _coconut.bool  #634 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #634 (line in Coconut source)

        if TYPE_CHECKING:  #634 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #634 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #634 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #634 (line in Coconut source)
        if not _coconut_match_check_4:  #637 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #637 (line in Coconut source)
            if TYPE_CHECKING:  #637 (line in Coconut source)
                _coconut_match_set_name_text = _coconut_sentinel  #637 (line in Coconut source)
                text = _coconut_sentinel  #637 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("text" in _coconut_match_kwargs)):  #637 (line in Coconut source)
                _coconut_match_temp_14 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("text")  #637 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_14, str):  #637 (line in Coconut source)
                    _coconut_match_set_name_text = _coconut_match_temp_14  #637 (line in Coconut source)
                    if not _coconut_match_kwargs:  #637 (line in Coconut source)
                        _coconut_match_check_4 = True  #637 (line in Coconut source)
            if _coconut_match_check_4:  #637 (line in Coconut source)
                text = _coconut_match_set_name_text  #637 (line in Coconut source)

                _coconut_match_to_0 = skipDecompress(text)  #638 (line in Coconut source)
                _coconut_match_check_5 = False  #638 (line in Coconut source)
                if TYPE_CHECKING:  #638 (line in Coconut source)
                    _coconut_match_set_name_skip = _coconut_sentinel  #638 (line in Coconut source)
                    skip = _coconut_sentinel  #638 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_to_0, Just):  #638 (line in Coconut source)
                    _coconut_match_temp_15 = _coconut_match_fields(_coconut_match_to_0, Just, 'Just', 1)  # type: _coconut_matched_fields  #638 (line in Coconut source)
                    if _coconut_match_temp_15 is not None:  #638 (line in Coconut source)
                        _coconut_match_set_name_skip = _coconut_match_temp_15[0]  #638 (line in Coconut source)
                        _coconut_match_check_5 = True  #638 (line in Coconut source)
                if _coconut_match_check_5:  #638 (line in Coconut source)
                    skip = _coconut_match_set_name_skip  #638 (line in Coconut source)
                if _coconut_match_check_5:  #638 (line in Coconut source)
                    return skip  #639 (line in Coconut source)
                raise ValueError(f"not a valid Skip: {text}")  #640 (line in Coconut source)

        if not _coconut_match_check_4:  #641 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #641 (line in Coconut source)
            if TYPE_CHECKING:  #641 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #641 (line in Coconut source)
                _coconut_match_set_name_skip = _coconut_sentinel  #641 (line in Coconut source)
                skip = _coconut_sentinel  #641 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("skip" in _coconut_match_kwargs)):  #641 (line in Coconut source)
                _coconut_match_temp_16 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("skip")  #641 (line in Coconut source)
                _coconut_match_set_name_skip = _coconut_match_temp_16  #641 (line in Coconut source)
                if not _coconut_match_kwargs:  #641 (line in Coconut source)
                    _coconut_match_check_4 = True  #641 (line in Coconut source)
            if _coconut_match_check_4:  #641 (line in Coconut source)
                skip = _coconut_match_set_name_skip  #641 (line in Coconut source)

                return skip  #641 (line in Coconut source)



        if _coconut_match_check_4 is False:  #634 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def toSkip:', _coconut_match_args, _coconut_match_kwargs)  #634 (line in Coconut source)




class _coconut_union_TerminationCriteria(_coconut.union_base):  #644 (line in Coconut source)
    """
    data TerminationCriteria
      = EarlyTermination Confidence TestLimit
      | NoEarlyTermination Confidence TestLimit
      | NoConfidenceTermination TestLimit
    """  #650 (line in Coconut source)
    __slots__ = ()  #644 (line in Coconut source)
    if TYPE_CHECKING:  #644 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[EarlyTermination], _coconut.typing.Type[NoEarlyTermination], _coconut.typing.Type[NoConfidenceTermination]], ...]]'  #644 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_TerminationCriteria]]'  #644 (line in Coconut source)
    else:  #644 (line in Coconut source)
        _coconut_union_variants = ('EarlyTermination', 'NoEarlyTermination', 'NoConfidenceTermination')  #644 (line in Coconut source)
_coconut.class_named(_coconut_py_str('TerminationCriteria'))(_coconut_union_TerminationCriteria)  #644 (line in Coconut source)
class EarlyTermination(_coconut_union_TerminationCriteria, _coconut.typing.NamedTuple("EarlyTermination", [("confidence", '_coconut.typing.Optional[int]'), ("tests", 'int')]), _coconut.union_variant):  #651 (line in Coconut source)
    __slots__ = ()  #651 (line in Coconut source)
    _coconut_is_data = True  #651 (line in Coconut source)
    __match_args__ = ('confidence', 'tests')  #651 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #651 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #651 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #651 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #651 (line in Coconut source)
    def __eq__(self, other):  #651 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #651 (line in Coconut source)
    def __hash__(self):  #651 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #651 (line in Coconut source)
    if not TYPE_CHECKING:  #651 (line in Coconut source)
        confidence: _coconut.typing.Optional[int]  #651 (line in Coconut source)
        tests: int  #651 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #651 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #651 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #651 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #651 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #651 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (confidence, tests,) = _coconut.data_field_getters(2)  #651 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #651 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('confidence', 'tests'))  #651 (line in Coconut source)
class NoEarlyTermination(_coconut_union_TerminationCriteria, _coconut.typing.NamedTuple("NoEarlyTermination", [("confidence", '_coconut.typing.Optional[int]'), ("tests", 'int')]), _coconut.union_variant):  #652 (line in Coconut source)
    __slots__ = ()  #652 (line in Coconut source)
    _coconut_is_data = True  #652 (line in Coconut source)
    __match_args__ = ('confidence', 'tests')  #652 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #652 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #652 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #652 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #652 (line in Coconut source)
    def __eq__(self, other):  #652 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #652 (line in Coconut source)
    def __hash__(self):  #652 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #652 (line in Coconut source)
    if not TYPE_CHECKING:  #652 (line in Coconut source)
        confidence: _coconut.typing.Optional[int]  #652 (line in Coconut source)
        tests: int  #652 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #652 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #652 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #652 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #652 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #652 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (confidence, tests,) = _coconut.data_field_getters(2)  #652 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #652 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('confidence', 'tests'))  #652 (line in Coconut source)
class NoConfidenceTermination(_coconut_union_TerminationCriteria, _coconut.typing.NamedTuple("NoConfidenceTermination", [("tests", 'int'), ("confidence", '_coconut.typing.Optional[int]')]), _coconut.union_variant):  #653 (line in Coconut source)
    __slots__ = ()  #653 (line in Coconut source)
    _coconut_is_data = True  #653 (line in Coconut source)
    __match_args__ = ('tests', 'confidence')  #653 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #653 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #653 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #653 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #653 (line in Coconut source)
    def __eq__(self, other):  #653 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #653 (line in Coconut source)
    def __hash__(self):  #653 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #653 (line in Coconut source)
    if not TYPE_CHECKING:  #653 (line in Coconut source)
        tests: int  #653 (line in Coconut source)
        confidence: _coconut.typing.Optional[int]  #653 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #653 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #653 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #653 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #653 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #653 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (tests, confidence,) = _coconut.data_field_getters(2)  #653 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #653 (line in Coconut source)
    def __new__(cls, tests: int, confidence: _coconut.typing.Optional[int]=None):  #653 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (tests, confidence))  #653 (line in Coconut source)
    if not TYPE_CHECKING:  #653 (line in Coconut source)
        _coconut_data_defaults = {1: __new__.__defaults__[0]}  #653 (line in Coconut source)
        _field_defaults = {"confidence": __new__.__defaults__[0]}  #653 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('tests', 'confidence'))  #653 (line in Coconut source)


if TYPE_CHECKING:  #644 (line in Coconut source)
    TerminationCriteria = EarlyTermination | NoEarlyTermination | NoConfidenceTermination  #644 (line in Coconut source)
else:  #644 (line in Coconut source)
    _coconut_union_TerminationCriteria.__union_variants__ = (EarlyTermination, NoEarlyTermination, NoConfidenceTermination)  #644 (line in Coconut source)
    _coconut_union_TerminationCriteria.__union__ = _coconut_union_TerminationCriteria  #644 (line in Coconut source)
    TerminationCriteria = _coconut_union_TerminationCriteria  #644 (line in Coconut source)

class PropertyConfig(_coconut.typing.NamedTuple("PropertyConfig", [("propertyDiscardLimit", 'int'), ("propertyShrinkLimit", 'int'), ("propertyShrinkRetries", 'int'), ("propertyTerminationCriteria", 'TerminationCriteria'), ("propertySkip", '_coconut.typing.Optional[Skip]')])):  #656 (line in Coconut source)
    """
    data PropertyConfig
    """  #665 (line in Coconut source)


    __slots__ = ()  #656 (line in Coconut source)
    _coconut_is_data = True  #656 (line in Coconut source)
    __match_args__ = ('propertyDiscardLimit', 'propertyShrinkLimit', 'propertyShrinkRetries', 'propertyTerminationCriteria', 'propertySkip')  #656 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #656 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #656 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #656 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #656 (line in Coconut source)
    def __eq__(self, other):  #656 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #656 (line in Coconut source)
    def __hash__(self):  #656 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #656 (line in Coconut source)
    if not TYPE_CHECKING:  #656 (line in Coconut source)
        propertyDiscardLimit: int  #656 (line in Coconut source)
        propertyShrinkLimit: int  #656 (line in Coconut source)
        propertyShrinkRetries: int  #656 (line in Coconut source)
        propertyTerminationCriteria: TerminationCriteria  #656 (line in Coconut source)
        propertySkip: _coconut.typing.Optional[Skip]  #656 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #656 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #656 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #656 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #656 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #656 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (propertyDiscardLimit, propertyShrinkLimit, propertyShrinkRetries, propertyTerminationCriteria, propertySkip,) = _coconut.data_field_getters(5)  #656 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #656 (line in Coconut source)
    def __new__(cls,  #656 (line in Coconut source)
        propertyDiscardLimit: int=100,  #657 (line in Coconut source)
        propertyShrinkLimit: int=1000,  #658 (line in Coconut source)
        propertyShrinkRetries: int=0,  #659 (line in Coconut source)
        propertyTerminationCriteria: TerminationCriteria=NoConfidenceTermination(100),  #660 (line in Coconut source)
        propertySkip: _coconut.typing.Optional[Skip]=None):  #661 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (propertyDiscardLimit, propertyShrinkLimit, propertyShrinkRetries, propertyTerminationCriteria, propertySkip))  #656 (line in Coconut source)
    if not TYPE_CHECKING:  #656 (line in Coconut source)
        _coconut_data_defaults = {0: __new__.__defaults__[0], 1: __new__.__defaults__[1], 2: __new__.__defaults__[2], 3: __new__.__defaults__[3], 4: __new__.__defaults__[4]}  #656 (line in Coconut source)
        _field_defaults = {"propertyDiscardLimit": __new__.__defaults__[0], "propertyShrinkLimit": __new__.__defaults__[1], "propertyShrinkRetries": __new__.__defaults__[2], "propertyTerminationCriteria": __new__.__defaults__[3], "propertySkip": __new__.__defaults__[4]}  #656 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('propertyDiscardLimit', 'propertyShrinkLimit', 'propertyShrinkRetries', 'propertyTerminationCriteria', 'propertySkip'))  #656 (line in Coconut source)

class Property(_coconut.typing.NamedTuple("Property", [("propertyConfig", 'PropertyConfig'), ("propertyTest", 'PropertyT[IO, T.Any]')])):  #668 (line in Coconut source)
    """
    data Property = Property {propertyConfig :: PropertyConfig, propertyTest :: PropertyT IO ()}
    """  #671 (line in Coconut source)
    __slots__ = ()  #668 (line in Coconut source)
    _coconut_is_data = True  #668 (line in Coconut source)
    __match_args__ = ('propertyConfig', 'propertyTest')  #668 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #668 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #668 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #668 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #668 (line in Coconut source)
    def __eq__(self, other):  #668 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #668 (line in Coconut source)
    def __hash__(self):  #668 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #668 (line in Coconut source)
    if not TYPE_CHECKING:  #668 (line in Coconut source)
        propertyConfig: PropertyConfig  #668 (line in Coconut source)
        propertyTest: PropertyT[IO, T.Any]  #668 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #668 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #668 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #668 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #668 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (propertyConfig, propertyTest,) = _coconut.data_field_getters(2)  #668 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #668 (line in Coconut source)

    def __repr__(self) -> str:  #672 (line in Coconut source)
        return "<Property>"  #672 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('propertyConfig', 'propertyTest'))  #672 (line in Coconut source)

class Group(_coconut.typing.NamedTuple("Group", [("groupName", 'GroupName'), ("groupProperties", '_coconut.typing.Sequence[(_coconut.typing.Tuple[PropertyName, Property])]')])):  #675 (line in Coconut source)
    """
    data Group = Group {groupName :: GroupName, groupProperties :: [(PropertyName, Property)]}
    """  #678 (line in Coconut source)


    __slots__ = ()  #675 (line in Coconut source)
    _coconut_is_data = True  #675 (line in Coconut source)
    __match_args__ = ('groupName', 'groupProperties')  #675 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #675 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #675 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #675 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #675 (line in Coconut source)
    def __eq__(self, other):  #675 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #675 (line in Coconut source)
    def __hash__(self):  #675 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #675 (line in Coconut source)
    if not TYPE_CHECKING:  #675 (line in Coconut source)
        groupName: GroupName  #675 (line in Coconut source)
        groupProperties: _coconut.typing.Sequence[(_coconut.typing.Tuple[PropertyName, Property])]  #675 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #675 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #675 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #675 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #675 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #675 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (groupName, groupProperties,) = _coconut.data_field_getters(2)  #675 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #675 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('groupName', 'groupProperties'))  #675 (line in Coconut source)

if TYPE_CHECKING:  #681 (line in Coconut source)
    @_coconut.typing.overload  #681 (line in Coconut source)
    @_coconut_tco  #681 (line in Coconut source)
    def property(m: PropertyT[T.Any, T.Any]) -> Property:  #681 (line in Coconut source)
        """
    property :: HasCallStack => PropertyT IO () -> Property
    -- property can decorate a do block (without needing do):
    --  @property
    --  async def prop_reverse():
    --      xs = await forAll(Gen.list(Range.linear(0, 100), Gen.alpha))
    --      return reverse(reverse(xs)) === xs
    """  #681 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #681 (line in Coconut source)
    @_coconut.typing.overload  #681 (line in Coconut source)
    @_coconut_tco  #681 (line in Coconut source)
    def property(m: _coconut.typing.Callable[[], PropertyT[T.Any, T.Any]]) -> Property:  #681 (line in Coconut source)
        """
    property :: HasCallStack => PropertyT IO () -> Property
    -- property can decorate a do block (without needing do):
    --  @property
    --  async def prop_reverse():
    --      xs = await forAll(Gen.list(Range.linear(0, 100), Gen.alpha))
    --      return reverse(reverse(xs)) === xs
    """  #681 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #681 (line in Coconut source)
    @_coconut.typing.overload  #681 (line in Coconut source)
    @_coconut_tco  #681 (line in Coconut source)
    def property(m: _coconut.typing.Callable[[], T.Coroutine[T.Any, T.Any, PropertyT[T.Any, T.Any]]]) -> Property:  #681 (line in Coconut source)
        """
    property :: HasCallStack => PropertyT IO () -> Property
    -- property can decorate a do block (without needing do):
    --  @property
    --  async def prop_reverse():
    --      xs = await forAll(Gen.list(Range.linear(0, 100), Gen.alpha))
    --      return reverse(reverse(xs)) === xs
    """  #681 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #681 (line in Coconut source)
    @_coconut_tco  #681 (line in Coconut source)
    def property(*_coconut_args: _coconut.typing.Any, **_coconut_kwargs: _coconut.typing.Any):  #681 (line in Coconut source)
        """
    property :: HasCallStack => PropertyT IO () -> Property
    -- property can decorate a do block (without needing do):
    --  @property
    --  async def prop_reverse():
    --      xs = await forAll(Gen.list(Range.linear(0, 100), Gen.alpha))
    --      return reverse(reverse(xs)) === xs
    """  #681 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #681 (line in Coconut source)
else:  #681 (line in Coconut source)
    @_coconut_tco  #681 (line in Coconut source)
    @_coconut_match_params(('0 block', '0 m'))  #689 (line in Coconut source)
    def property(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #681 (line in Coconut source)
        """
    property :: HasCallStack => PropertyT IO () -> Property
    -- property can decorate a do block (without needing do):
    --  @property
    --  async def prop_reverse():
    --      xs = await forAll(Gen.list(Range.linear(0, 100), Gen.alpha))
    --      return reverse(reverse(xs)) === xs
    """  #681 (line in Coconut source)

        _coconut_match_check_6 = False  # type: _coconut.bool  #681 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #681 (line in Coconut source)

        if TYPE_CHECKING:  #681 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #681 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #681 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #681 (line in Coconut source)
        if not _coconut_match_check_6:  #693 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #693 (line in Coconut source)
            if TYPE_CHECKING:  #693 (line in Coconut source)
                _coconut_match_set_name_block = _coconut_sentinel  #693 (line in Coconut source)
                block = _coconut_sentinel  #693 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("block" in _coconut_match_kwargs)):  #693 (line in Coconut source)
                _coconut_match_temp_17 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("block")  #693 (line in Coconut source)
                _coconut_match_set_name_block = _coconut_match_temp_17  #693 (line in Coconut source)
                if not _coconut_match_kwargs:  #693 (line in Coconut source)
                    _coconut_match_check_6 = True  #693 (line in Coconut source)
            if _coconut_match_check_6:  #693 (line in Coconut source)
                block = _coconut_match_set_name_block  #693 (line in Coconut source)
                if _inspect.iscoroutinefunction(block) or _inspect.isgeneratorfunction(block):  #693 (line in Coconut source)

                    return _coconut_tail_call_of(_of_action)(do(block))  #693 (line in Coconut source)
                else:  #693 (line in Coconut source)
                    _coconut_match_check_6 = False  #693 (line in Coconut source)

        if not _coconut_match_check_6:  #694 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #694 (line in Coconut source)
            if TYPE_CHECKING:  #694 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #694 (line in Coconut source)
                _coconut_match_set_name_m = _coconut_sentinel  #694 (line in Coconut source)
                m = _coconut_sentinel  #694 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("m" in _coconut_match_kwargs)):  #694 (line in Coconut source)
                _coconut_match_temp_18 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("m")  #694 (line in Coconut source)
                _coconut_match_set_name_m = _coconut_match_temp_18  #694 (line in Coconut source)
                if not _coconut_match_kwargs:  #694 (line in Coconut source)
                    _coconut_match_check_6 = True  #694 (line in Coconut source)
            if _coconut_match_check_6:  #694 (line in Coconut source)
                m = _coconut_match_set_name_m  #694 (line in Coconut source)
                if callable(m):  #694 (line in Coconut source)

                    return _coconut_tail_call_of(_of_action)(m)  #694 (line in Coconut source)
                else:  #694 (line in Coconut source)
                    _coconut_match_check_6 = False  #694 (line in Coconut source)

        if not _coconut_match_check_6:  #695 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #695 (line in Coconut source)
            if TYPE_CHECKING:  #695 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #695 (line in Coconut source)
                _coconut_match_set_name_m = _coconut_sentinel  #695 (line in Coconut source)
                m = _coconut_sentinel  #695 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("m" in _coconut_match_kwargs)):  #695 (line in Coconut source)
                _coconut_match_temp_19 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("m")  #695 (line in Coconut source)
                _coconut_match_set_name_m = _coconut_match_temp_19  #695 (line in Coconut source)
                if not _coconut_match_kwargs:  #695 (line in Coconut source)
                    _coconut_match_check_6 = True  #695 (line in Coconut source)
            if _coconut_match_check_6:  #695 (line in Coconut source)
                m = _coconut_match_set_name_m  #695 (line in Coconut source)

                return _coconut_tail_call_of(_of_action)(const(m))  #695 (line in Coconut source)



        if _coconut_match_check_6 is False:  #681 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def \\property:', _coconut_match_args, _coconut_match_kwargs)  #681 (line in Coconut source)




def _of_action(block: _coconut.typing.Callable[[], T.Any]) -> Property:  #698 (line in Coconut source)
# (called afresh for each test, inside the Try, in case it raises an exception)
    return Property(PropertyConfig(), PropertyT(_P.Try(_program_of(success.__bind__(lambda _: block())))).__bind__(  #700 (line in Coconut source)
        _coconut_lambda_partial(either, lambda err: _fail_at(raisedAt(err), _exception_message(err)), pure)))  #701 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_of_action)  #698 (line in Coconut source)


@_coconut_tco  #705 (line in Coconut source)
def mapConfig(func: _coconut.typing.Callable[[PropertyConfig], PropertyConfig], prop: Property) -> Property:  #705 (line in Coconut source)
    """
    mapConfig :: (PropertyConfig -> PropertyConfig) -> Property -> Property
    """  #708 (line in Coconut source)
    return _coconut_tail_call_of(prop._replace)(propertyConfig=func(prop.propertyConfig))  #709 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(mapConfig)  #705 (line in Coconut source)


@_coconut_tco  #712 (line in Coconut source)
def withTests(n: int, prop: Property) -> Property:  #712 (line in Coconut source)
    """
    withTests :: TestLimit -> Property -> Property
    -- how many tests have to pass (100 by default). Each of these can be a
    --  decorator above property: @withTests$(1000)
    """  #717 (line in Coconut source)
    return _coconut_tail_call_of(_with_criteria)(_coconut.operator.methodcaller("_replace", tests=n), prop)  #718 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(withTests)  #712 (line in Coconut source)


@_coconut_tco  #721 (line in Coconut source)
def _with_criteria(func: _coconut.typing.Callable[[TerminationCriteria], TerminationCriteria], prop: Property) -> Property:  #721 (line in Coconut source)
    return _coconut_tail_call_of(mapConfig)(lambda config: config._replace(propertyTerminationCriteria=func(config.propertyTerminationCriteria)), prop)  #722 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_with_criteria)  #721 (line in Coconut source)


@_coconut_tco  #725 (line in Coconut source)
def withDiscards(n: int, prop: Property) -> Property:  #725 (line in Coconut source)
    """
    withDiscards :: DiscardLimit -> Property -> Property
    -- how many tests can be discarded before giving up (100 by default)
    """  #729 (line in Coconut source)
    return _coconut_tail_call_of(mapConfig)(_coconut.operator.methodcaller("_replace", propertyDiscardLimit=n), prop)  #730 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(withDiscards)  #725 (line in Coconut source)


@_coconut_tco  #733 (line in Coconut source)
def withShrinks(n: int, prop: Property) -> Property:  #733 (line in Coconut source)
    """
    withShrinks :: ShrinkLimit -> Property -> Property
    -- how many times to shrink before giving up (1000 by default)
    """  #737 (line in Coconut source)
    return _coconut_tail_call_of(mapConfig)(_coconut.operator.methodcaller("_replace", propertyShrinkLimit=n), prop)  #738 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(withShrinks)  #733 (line in Coconut source)


@_coconut_tco  #741 (line in Coconut source)
def withRetries(n: int, prop: Property) -> Property:  #741 (line in Coconut source)
    """
    withRetries :: ShrinkRetries -> Property -> Property
    -- how many times to try a shrink that passes again, for a test that
    --  doesn't always fail
    """  #746 (line in Coconut source)
    return _coconut_tail_call_of(mapConfig)(_coconut.operator.methodcaller("_replace", propertyShrinkRetries=n), prop)  #747 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(withRetries)  #741 (line in Coconut source)


@_coconut_tco  #750 (line in Coconut source)
def withSkip(skip: _coconut.typing.Union[Skip, str], prop: Property) -> Property:  #750 (line in Coconut source)
    """
    withSkip :: Skip -> Property -> Property
    """  #753 (line in Coconut source)
    return _coconut_tail_call_of(mapConfig)(_coconut.operator.methodcaller("_replace", propertySkip=toSkip(skip)), prop)  #754 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(withSkip)  #750 (line in Coconut source)


@_coconut_tco  #757 (line in Coconut source)
def withConfidence(confidence: int, prop: Property) -> Property:  #757 (line in Coconut source)
    """
    withConfidence :: Confidence -> Property -> Property
    -- how sure to be that coverage is met: 10**9 means a one in a billion
    --  chance of being wrong
    """  #762 (line in Coconut source)
    return _coconut_tail_call_of(_with_criteria)(_coconut_partial(_confident, confidence), prop)  #763 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(withConfidence)  #757 (line in Coconut source)


if TYPE_CHECKING:  #766 (line in Coconut source)
    def _confident(confidence: int, criteria: TerminationCriteria) -> TerminationCriteria:  #766 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #766 (line in Coconut source)
else:  #766 (line in Coconut source)
    @_coconut_match_params('0 confidence, criteria', {"confidence": 'int', "criteria": 'TerminationCriteria', "return": 'TerminationCriteria'})  #766 (line in Coconut source)
    def _confident(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #766 (line in Coconut source)

        _coconut_match_check_7 = False  # type: _coconut.bool  #766 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #766 (line in Coconut source)

        if TYPE_CHECKING:  #766 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #766 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #766 (line in Coconut source)
        if not _coconut_match_check_7:  #768 (line in Coconut source)
            if TYPE_CHECKING:  #768 (line in Coconut source)
                _coconut_match_set_name_confidence = _coconut_sentinel  #768 (line in Coconut source)
                _coconut_match_set_name_tests = _coconut_sentinel  #768 (line in Coconut source)
                confidence = _coconut_sentinel  #768 (line in Coconut source)
                tests = _coconut_sentinel  #768 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("confidence" not in _coconut_match_kwargs):  #768 (line in Coconut source)
                _coconut_match_set_name_confidence = _coconut_match_args[0]  #768 (line in Coconut source)
                _coconut_match_temp_20 = _coconut_match_args[1]  #768 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_20, EarlyTermination):  #768 (line in Coconut source)
                    _coconut_match_temp_21 = _coconut_match_temp_20 if _coconut_type(_coconut_match_temp_20) is EarlyTermination and _coconut.len(_coconut_match_temp_20) == 2 else _coconut_match_data_fields(_coconut_match_temp_20, EarlyTermination, 'EarlyTermination', 2)  #768 (line in Coconut source)
                    if _coconut_match_temp_21 is not None:  #768 (line in Coconut source)
                        _coconut_match_set_name_tests = _coconut_match_temp_21[1]  #768 (line in Coconut source)
                        if not _coconut_match_kwargs:  #768 (line in Coconut source)
                            _coconut_match_check_7 = True  #768 (line in Coconut source)
            if _coconut_match_check_7:  #768 (line in Coconut source)
                confidence = _coconut_match_set_name_confidence  #768 (line in Coconut source)
                tests = _coconut_match_set_name_tests  #768 (line in Coconut source)

                return EarlyTermination(confidence, tests)  #768 (line in Coconut source)

        if not _coconut_match_check_7:  #769 (line in Coconut source)
            if TYPE_CHECKING:  #769 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #769 (line in Coconut source)
                _coconut_match_set_name_confidence = _coconut_sentinel  #769 (line in Coconut source)
                _coconut_match_set_name_criteria = _coconut_sentinel  #769 (line in Coconut source)
                confidence = _coconut_sentinel  #769 (line in Coconut source)
                criteria = _coconut_sentinel  #769 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("confidence" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("criteria" in _coconut_match_kwargs)):  #769 (line in Coconut source)
                _coconut_match_temp_22 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("confidence")  #769 (line in Coconut source)
                _coconut_match_temp_23 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("criteria")  #769 (line in Coconut source)
                _coconut_match_set_name_confidence = _coconut_match_temp_22  #769 (line in Coconut source)
                _coconut_match_set_name_criteria = _coconut_match_temp_23  #769 (line in Coconut source)
                if not _coconut_match_kwargs:  #769 (line in Coconut source)
                    _coconut_match_check_7 = True  #769 (line in Coconut source)
            if _coconut_match_check_7:  #769 (line in Coconut source)
                confidence = _coconut_match_set_name_confidence  #769 (line in Coconut source)
                criteria = _coconut_match_set_name_criteria  #769 (line in Coconut source)

                return NoEarlyTermination(confidence, criteria.tests)  #769 (line in Coconut source)



        if _coconut_match_check_7 is False:  #766 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _confident:', _coconut_match_args, _coconut_match_kwargs)  #766 (line in Coconut source)




@_coconut_tco  #772 (line in Coconut source)
def verifiedTermination(prop: Property) -> Property:  #772 (line in Coconut source)
    """
    verifiedTermination :: Property -> Property
    -- runs until it's sure whether the coverage is met, and no longer
    """  #776 (line in Coconut source)
    return _coconut_tail_call_of(_with_criteria)(  #777 (line in Coconut source)
        lambda criteria: EarlyTermination(criteria.confidence or 10**9, criteria.tests), prop)  #778 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(verifiedTermination)  #772 (line in Coconut source)


__all__ = [  #782 (line in Coconut source)
    "Label",  #783 (line in Coconut source)
    "Log",  #784 (line in Coconut source)
    "Diff",  #785 (line in Coconut source)
    "Failure",  #786 (line in Coconut source)
    "PropertyT",  #787 (line in Coconut source)
    "TestT",  #788 (line in Coconut source)
    "asPropertyT",  #789 (line in Coconut source)
    "test",  #790 (line in Coconut source)
    "failWith",  #791 (line in Coconut source)
    "failure",  #792 (line in Coconut source)
    "success",  #793 (line in Coconut source)
    "failException",  #794 (line in Coconut source)
    "failDiff",  #795 (line in Coconut source)
    "assert_",  #796 (line in Coconut source)
    "diff",  #797 (line in Coconut source)
    "eval",  #798 (line in Coconut source)
    "evalNF",  #799 (line in Coconut source)
    "evalM",  #800 (line in Coconut source)
    "evalIO",  #801 (line in Coconut source)
    "evalEither",  #802 (line in Coconut source)
    "evalEitherM",  #803 (line in Coconut source)
    "evalExceptT",  #804 (line in Coconut source)
    "evalMaybe",  #805 (line in Coconut source)
    "evalMaybeM",  #806 (line in Coconut source)
    "annotate",  #807 (line in Coconut source)
    "annotateShow",  #808 (line in Coconut source)
    "footnote",  #809 (line in Coconut source)
    "footnoteShow",  #810 (line in Coconut source)
    "forAllWith",  #811 (line in Coconut source)
    "forAll",  #812 (line in Coconut source)
    "forAllT",  #813 (line in Coconut source)
    "forAllWithT",  #814 (line in Coconut source)
    "discard",  #815 (line in Coconut source)
    "cover",  #816 (line in Coconut source)
    "classify",  #817 (line in Coconut source)
    "label",  #818 (line in Coconut source)
    "collect",  #819 (line in Coconut source)
    "journalCoverage",  #820 (line in Coconut source)
    "combineCoverage",  #821 (line in Coconut source)
    "coverPercentage",  #822 (line in Coconut source)
    "labelCovered",  #823 (line in Coconut source)
    "coverageFailures",  #824 (line in Coconut source)
    "coverageSuccess",  #825 (line in Coconut source)
    "confidenceSuccess",  #826 (line in Coconut source)
    "confidenceFailure",  #827 (line in Coconut source)
    "wilsonBounds",  #828 (line in Coconut source)
    "Skip",  #829 (line in Coconut source)
    "skipCompress",  #830 (line in Coconut source)
    "shrinkPathCompress",  #831 (line in Coconut source)
    "skipDecompress",  #832 (line in Coconut source)
    "shrinkPathDecompress",  #833 (line in Coconut source)
    "toSkip",  #834 (line in Coconut source)
    "TerminationCriteria",  #835 (line in Coconut source)
    "PropertyConfig",  #836 (line in Coconut source)
    "Property",  #837 (line in Coconut source)
    "Group",  #838 (line in Coconut source)
    "property",  #839 (line in Coconut source)
    "mapConfig",  #840 (line in Coconut source)
    "withTests",  #841 (line in Coconut source)
    "withDiscards",  #842 (line in Coconut source)
    "withShrinks",  #843 (line in Coconut source)
    "withRetries",  #844 (line in Coconut source)
    "withSkip",  #845 (line in Coconut source)
    "withConfidence",  #846 (line in Coconut source)
    "verifiedTermination",  #847 (line in Coconut source)
    "Annotation",  #848 (line in Coconut source)
    "Footnote",  #849 (line in Coconut source)
    "Labelled",  #850 (line in Coconut source)
    "SkipNothing",  #851 (line in Coconut source)
    "SkipToTest",  #852 (line in Coconut source)
    "SkipToShrink",  #853 (line in Coconut source)
    "EarlyTermination",  #854 (line in Coconut source)
    "NoEarlyTermination",  #855 (line in Coconut source)
    "NoConfidenceTermination",  #856 (line in Coconut source)
    "PropertyName",  #857 (line in Coconut source)
    "GroupName",  #858 (line in Coconut source)
    "LabelName",  #859 (line in Coconut source)
    "CoverPercentage",  #860 (line in Coconut source)
    "Coverage",  #861 (line in Coconut source)
    "Test", "_coconut_op_U3d_U3d_U3d", "_coconut_op_U2f_U3d_U3d"]  #862 (line in Coconut source)
