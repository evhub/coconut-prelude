#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xb2f7390a

# Compiled with Coconut version 3.4.0-post_dev75
# This file was compiled from ../../../prelude-source/Hedgehog/Internal/Property.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Hedgehog.Internal.Property: tests, properties, and what they can do.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev75', '39', True)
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
from __coconut__ import *  # pyright: ignore[reportAssignmentType]
from __coconut__ import _coconut_tail_call_of, _coconut_tco, _coconut_async_yield_from, _coconut_async_gen_return, _coconut_returning_async_gen, _coconut_except_star, _namedtuple_of, _coconut, _coconut_Expected, _coconut_MatchError, _coconut_SupportsAdd, _coconut_SupportsMinus, _coconut_SupportsMul, _coconut_SupportsPow, _coconut_SupportsTruediv, _coconut_SupportsFloordiv, _coconut_SupportsMod, _coconut_SupportsAnd, _coconut_SupportsXor, _coconut_SupportsOr, _coconut_SupportsLshift, _coconut_SupportsRshift, _coconut_SupportsMatmul, _coconut_SupportsInv, _coconut_SupportsLt, _coconut_SupportsLe, _coconut_SupportsGt, _coconut_SupportsGe, _coconut_StdlibProtocol, _coconut_iter_getitem, _coconut_base_compose, _coconut_forward_compose, _coconut_back_compose, _coconut_forward_star_compose, _coconut_back_star_compose, _coconut_forward_dubstar_compose, _coconut_back_dubstar_compose, _coconut_pipe, _coconut_star_pipe, _coconut_dubstar_pipe, _coconut_back_pipe, _coconut_back_star_pipe, _coconut_back_dubstar_pipe, _coconut_none_pipe, _coconut_none_star_pipe, _coconut_none_dubstar_pipe, _coconut_bool_and, _coconut_bool_or, _coconut_none_coalesce, _coconut_minus, _coconut_map, _coconut_partial, _coconut_lambda_partial, _coconut_builtin_partial, _coconut_left_section, _coconut_complex_partial, _coconut_get_function_match_error, _coconut_pattern_calls, _coconut_base_pattern_func, _coconut_addpattern, _coconut_sentinel, _coconut_assert, _coconut_raise, _coconut_mark_as_match, _coconut_mark_new_as_match, _coconut_match_params, _coconut_new_match_params, _coconut_gen_return, _coconut_returning_gen, _coconut_reiterable, _coconut_self_match_types, _coconut_self_match, _coconut_iterable_types, _coconut_match_take, _coconut_match_rest, _coconut_match_iterators, _coconut_pattern_iterators, _coconut_caught, _coconut_except_if, _coconut_is_data_type, _coconut_match_fields, _coconut_match_data_fields, _coconut_matched_fields, _coconut_tuple_getitem, _coconut_tuple_len, _coconut_fields_eq, _coconut_fields_hash, _coconut_all_fields, _coconut_dict_merge, _coconut_exec, _coconut_comma_op, _coconut_chain_op, _coconut_data_reduce, _coconut_arr_concat_op, _coconut_mk_anon_namedtuple, _coconut_mk_dict, _coconut_matmul, _coconut_py_str, _coconut_flatten, _coconut_multiset, _coconut_frozendict, _coconut_back_none_pipe, _coconut_back_none_star_pipe, _coconut_back_none_dubstar_pipe, _coconut_forward_none_compose, _coconut_back_none_compose, _coconut_forward_none_star_compose, _coconut_back_none_star_compose, _coconut_forward_none_dubstar_compose, _coconut_back_none_dubstar_compose, _coconut_call_or_coefficient, _coconut_in, _coconut_not_in, _coconut_attritemgetter, _coconut_if_op, _coconut_CoconutWarning, _coconut_lazy_module, _coconut_lazy_get, _coconut_type, _coconut_assert_msg, _coconut_eager_thunk, _coconut_update, _coconut_updater, _coconut_update_target, _coconut_match_signature, _coconut_implicit_lambda, _coconut_lazy_annotate_def, _coconut_lazy_annotate_namespace, _coconut_type_alias, _coconut_star_import, _coconut_header_vars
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


if TYPE_CHECKING:  #5 (line in Coconut source)
    import typing as T  #5 (line in Coconut source)
else:  #5 (line in Coconut source)
    try:  #5 (line in Coconut source)
        T = _coconut.typing  #5 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #5 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #5 (line in Coconut source)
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
from prelude.Hedgehog.Internal.Source import Span  #30 (line in Coconut source)
from prelude.Hedgehog.Internal.Source import getCaller  #30 (line in Coconut source)
from prelude.Hedgehog.Internal.Source import raisedAt  #30 (line in Coconut source)
from prelude.Hedgehog.Internal.Tree import Node  #31 (line in Coconut source)

if TYPE_CHECKING:  #33 (line in Coconut source)
    PropertyName = _coconut.TypeAliasType("PropertyName", 'str')  # type: _coconut.typing.TypeAlias  #33 (line in Coconut source)
else:  #33 (line in Coconut source)
    PropertyName = _coconut_type_alias('PropertyName', 'str', _coconut.globals())  #33 (line in Coconut source)

if TYPE_CHECKING:  #34 (line in Coconut source)
    GroupName = _coconut.TypeAliasType("GroupName", 'str')  # type: _coconut.typing.TypeAlias  #34 (line in Coconut source)
else:  #34 (line in Coconut source)
    GroupName = _coconut_type_alias('GroupName', 'str', _coconut.globals())  #34 (line in Coconut source)

if TYPE_CHECKING:  #35 (line in Coconut source)
    LabelName = _coconut.TypeAliasType("LabelName", 'str')  # type: _coconut.typing.TypeAlias  #35 (line in Coconut source)
else:  #35 (line in Coconut source)
    LabelName = _coconut_type_alias('LabelName', 'str', _coconut.globals())  #35 (line in Coconut source)

if TYPE_CHECKING:  #36 (line in Coconut source)
    CoverPercentage = _coconut.TypeAliasType("CoverPercentage", 'float')  # type: _coconut.typing.TypeAlias  #36 (line in Coconut source)
else:  #36 (line in Coconut source)
    CoverPercentage = _coconut_type_alias('CoverPercentage', 'float', _coconut.globals())  #36 (line in Coconut source)



# What tests say:


_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #42 (line in Coconut source)
if TYPE_CHECKING:  #42 (line in Coconut source)
    class _coconut_data_fields_Label(_coconut.typing.Tuple['LabelName', '_coconut.typing.Optional[Span]', 'CoverPercentage', '_coconut_typevar_A_0'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_0]):  #42 (line in Coconut source)
        __match_args__ = ('labelName', 'labelLocation', 'labelMinimum', 'labelAnnotation')  #42 (line in Coconut source)
        def __new__(cls,  #42 (line in Coconut source)
            labelName: 'LabelName',  #43 (line in Coconut source)
            labelLocation: '_coconut.typing.Optional[Span]',  #44 (line in Coconut source)
            labelMinimum: 'CoverPercentage',  #45 (line in Coconut source)
            labelAnnotation: '_coconut_typevar_A_0'):  #46 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #42 (line in Coconut source)
        @_coconut.property  #42 (line in Coconut source)
        def labelName(self) -> 'LabelName':  #42 (line in Coconut source)
            raise _coconut.NotImplementedError()  #42 (line in Coconut source)
        @_coconut.property  #42 (line in Coconut source)
        def labelLocation(self) -> '_coconut.typing.Optional[Span]':  #42 (line in Coconut source)
            raise _coconut.NotImplementedError()  #42 (line in Coconut source)
        @_coconut.property  #42 (line in Coconut source)
        def labelMinimum(self) -> 'CoverPercentage':  #42 (line in Coconut source)
            raise _coconut.NotImplementedError()  #42 (line in Coconut source)
        @_coconut.property  #42 (line in Coconut source)
        def labelAnnotation(self) -> '_coconut_typevar_A_0':  #42 (line in Coconut source)
            raise _coconut.NotImplementedError()  #42 (line in Coconut source)
else:  #42 (line in Coconut source)
    class _coconut_data_fields_Label(_coconut.NamedTuple("Label", [("labelName", 'LabelName'), ("labelLocation", '_coconut.typing.Optional[Span]'), ("labelMinimum", 'CoverPercentage'), ("labelAnnotation", '_coconut_typevar_A_0')]), _coconut.typing.Generic[_coconut_typevar_A_0]):  #42 (line in Coconut source)
        __slots__ = ()  #42 (line in Coconut source)
class Label(_coconut_data_fields_Label[_coconut_typevar_A_0], _coconut.typing.Generic[_coconut_typevar_A_0]):  #42 (line in Coconut source)
    """
    data Label a = MkLabel
      { labelName :: LabelName, labelLocation :: Maybe Span
      , labelMinimum :: CoverPercentage, labelAnnotation :: a }
    -- a class of test cases, with whether a test is in it, or how many are
    """  #53 (line in Coconut source)


    __slots__ = ()  #42 (line in Coconut source)
    _coconut_is_data = True  #42 (line in Coconut source)
    __match_args__ = ('labelName', 'labelLocation', 'labelMinimum', 'labelAnnotation')  #42 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #42 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #42 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #42 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #42 (line in Coconut source)
    def __eq__(self, other):  #42 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #42 (line in Coconut source)
    def __hash__(self):  #42 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #42 (line in Coconut source)
    if not TYPE_CHECKING:  #42 (line in Coconut source)
        labelName: LabelName  #42 (line in Coconut source)
        labelLocation: _coconut.typing.Optional[Span]  #42 (line in Coconut source)
        labelMinimum: CoverPercentage  #42 (line in Coconut source)
        labelAnnotation: _coconut_typevar_A_0  #42 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #42 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #42 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #42 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #42 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #42 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (labelName, labelLocation, labelMinimum, labelAnnotation,) = _coconut.data_field_getters(4)  #42 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #42 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('labelName', 'labelLocation', 'labelMinimum', 'labelAnnotation'))  #42 (line in Coconut source)

class _coconut_union_Log(_coconut.union_base):  #56 (line in Coconut source)
    """
    data Log
      = Annotation (Maybe Span) String
      | Footnote String
      | Label (Label Cover)  -- (called Labelled here)
    """  #62 (line in Coconut source)
    # (text is a function, so that a value is only laid out if it's reported)
    __slots__ = ()  #56 (line in Coconut source)
    if TYPE_CHECKING:  #56 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[Annotation], _coconut.typing.Type[Footnote], _coconut.typing.Type[Labelled]], ...]]'  #56 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_Log]]'  #56 (line in Coconut source)
    else:  #56 (line in Coconut source)
        _coconut_union_variants = ('Annotation', 'Footnote', 'Labelled')  #56 (line in Coconut source)
if not TYPE_CHECKING: _coconut_union_Log = _coconut.class_named(_coconut_py_str('Log'))(_coconut_union_Log)  #56 (line in Coconut source)
class Annotation(_coconut_union_Log, _coconut.NamedTuple("Annotation", [("location", '_coconut.typing.Optional[Span]'), ("text", '_coconut.typing.Callable[[], str]')]), _coconut.union_variant):  #64 (line in Coconut source)
    __slots__ = ()  #64 (line in Coconut source)
    _coconut_is_data = True  #64 (line in Coconut source)
    __match_args__ = ('location', 'text')  #64 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #64 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #64 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #64 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #64 (line in Coconut source)
    def __eq__(self, other):  #64 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #64 (line in Coconut source)
    def __hash__(self):  #64 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #64 (line in Coconut source)
    if not TYPE_CHECKING:  #64 (line in Coconut source)
        location: _coconut.typing.Optional[Span]  #64 (line in Coconut source)
        text: _coconut.typing.Callable[[], str]  #64 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #64 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #64 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #64 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #64 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #64 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (location, text,) = _coconut.data_field_getters(2)  #64 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #64 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('location', 'text'))  #64 (line in Coconut source)
class Footnote(_coconut_union_Log, _coconut.NamedTuple("Footnote", [("text", '_coconut.typing.Callable[[], str]')]), _coconut.union_variant):  #65 (line in Coconut source)
    __slots__ = ()  #65 (line in Coconut source)
    _coconut_is_data = True  #65 (line in Coconut source)
    __match_args__ = ('text',)  #65 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #65 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #65 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #65 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #65 (line in Coconut source)
    def __eq__(self, other):  #65 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #65 (line in Coconut source)
    def __hash__(self):  #65 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #65 (line in Coconut source)
    if not TYPE_CHECKING:  #65 (line in Coconut source)
        text: _coconut.typing.Callable[[], str]  #65 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #65 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #65 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #65 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #65 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #65 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (text,) = _coconut.data_field_getters(1)  #65 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #65 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('text',))  #65 (line in Coconut source)
class Labelled(_coconut_union_Log, _coconut.NamedTuple("Labelled", [("label", 'Label[bool]')]), _coconut.union_variant):  #66 (line in Coconut source)
    __slots__ = ()  #66 (line in Coconut source)
    _coconut_is_data = True  #66 (line in Coconut source)
    __match_args__ = ('label',)  #66 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #66 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #66 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #66 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #66 (line in Coconut source)
    def __eq__(self, other):  #66 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #66 (line in Coconut source)
    def __hash__(self):  #66 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #66 (line in Coconut source)
    if not TYPE_CHECKING:  #66 (line in Coconut source)
        label: Label[bool]  #66 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #66 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #66 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #66 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #66 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #66 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (label,) = _coconut.data_field_getters(1)  #66 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #66 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('label',))  #66 (line in Coconut source)


if TYPE_CHECKING:  #56 (line in Coconut source)
    Log = Annotation | Footnote | Labelled  #56 (line in Coconut source)
else:  #56 (line in Coconut source)
    _coconut_union_Log.__union_variants__ = (Annotation, Footnote, Labelled)  #56 (line in Coconut source)
    _coconut_union_Log.__union__ = _coconut_union_Log  #56 (line in Coconut source)
    Log = _coconut_union_Log  #56 (line in Coconut source)

class Diff(_coconut.NamedTuple("Diff", [("diffPrefix", 'str'), ("diffRemoved", 'str'), ("diffInfix", 'str'), ("diffAdded", 'str'), ("diffSuffix", 'str'), ("diffValue", 'ValueDiff')])):  #69 (line in Coconut source)
    """
    data Diff
    -- a diff and the parts of its title
    """  #80 (line in Coconut source)


    __slots__ = ()  #69 (line in Coconut source)
    _coconut_is_data = True  #69 (line in Coconut source)
    __match_args__ = ('diffPrefix', 'diffRemoved', 'diffInfix', 'diffAdded', 'diffSuffix', 'diffValue')  #69 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #69 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #69 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #69 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #69 (line in Coconut source)
    def __eq__(self, other):  #69 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #69 (line in Coconut source)
    def __hash__(self):  #69 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #69 (line in Coconut source)
    if not TYPE_CHECKING:  #69 (line in Coconut source)
        diffPrefix: str  #69 (line in Coconut source)
        diffRemoved: str  #69 (line in Coconut source)
        diffInfix: str  #69 (line in Coconut source)
        diffAdded: str  #69 (line in Coconut source)
        diffSuffix: str  #69 (line in Coconut source)
        diffValue: ValueDiff  #69 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #69 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #69 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #69 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #69 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #69 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (diffPrefix, diffRemoved, diffInfix, diffAdded, diffSuffix, diffValue,) = _coconut.data_field_getters(6)  #69 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #69 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('diffPrefix', 'diffRemoved', 'diffInfix', 'diffAdded', 'diffSuffix', 'diffValue'))  #69 (line in Coconut source)

class Failure(_coconut.NamedTuple("Failure", [("failureLocation", '_coconut.typing.Optional[Span]'), ("failureMessage", 'str'), ("failureDiff", '_coconut.typing.Optional[Diff]')])):  #83 (line in Coconut source)
    """
    data Failure = Failure (Maybe Span) String (Maybe Diff)
    """  #86 (line in Coconut source)


    __slots__ = ()  #83 (line in Coconut source)
    _coconut_is_data = True  #83 (line in Coconut source)
    __match_args__ = ('failureLocation', 'failureMessage', 'failureDiff')  #83 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #83 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #83 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #83 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #83 (line in Coconut source)
    def __eq__(self, other):  #83 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #83 (line in Coconut source)
    def __hash__(self):  #83 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #83 (line in Coconut source)
    if not TYPE_CHECKING:  #83 (line in Coconut source)
        failureLocation: _coconut.typing.Optional[Span]  #83 (line in Coconut source)
        failureMessage: str  #83 (line in Coconut source)
        failureDiff: _coconut.typing.Optional[Diff]  #83 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #83 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #83 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #83 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #83 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #83 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (failureLocation, failureMessage, failureDiff,) = _coconut.data_field_getters(3)  #83 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #83 (line in Coconut source)
    def __new__(cls, failureLocation: _coconut.typing.Optional[Span], failureMessage: str, failureDiff: _coconut.typing.Optional[Diff]=None):  #83 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (failureLocation, failureMessage, failureDiff))  #83 (line in Coconut source)
    if not TYPE_CHECKING:  #83 (line in Coconut source)
        _coconut_data_defaults = {2: __new__.__defaults__[0]}  #83 (line in Coconut source)
        _field_defaults = {"failureDiff": __new__.__defaults__[0]}  #83 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('failureLocation', 'failureMessage', 'failureDiff'))  #83 (line in Coconut source)

_coconut_typevar_M_0 = _coconut.typing.TypeVar("_coconut_typevar_M_0", infer_variance=True)  #89 (line in Coconut source)
_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #89 (line in Coconut source)
_coconut_typevar_B_0 = _coconut.typing.TypeVar("_coconut_typevar_B_0", infer_variance=True)  #96 (line in Coconut source)
_coconut_typevar_B_1 = _coconut.typing.TypeVar("_coconut_typevar_B_1", infer_variance=True)  #98 (line in Coconut source)
_coconut_typevar_B_2 = _coconut.typing.TypeVar("_coconut_typevar_B_2", infer_variance=True)  #102 (line in Coconut source)
_coconut_typevar_B_3 = _coconut.typing.TypeVar("_coconut_typevar_B_3", infer_variance=True)  #111 (line in Coconut source)
if TYPE_CHECKING:  #89 (line in Coconut source)
    class _coconut_data_fields_PropertyT(_coconut.typing.Tuple['_P.Program'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_M_0, _coconut_typevar_A_1]):  #89 (line in Coconut source)
        __match_args__ = ('program',)  #89 (line in Coconut source)
        def __new__(cls, program: '_P.Program') -> 'PropertyT[_coconut.typing.Any, _coconut.typing.Any]':  #89 (line in Coconut source)
            raise _coconut.NotImplementedError()  #89 (line in Coconut source)
        @_coconut.property  #89 (line in Coconut source)
        def program(self) -> '_P.Program':  #89 (line in Coconut source)
            raise _coconut.NotImplementedError()  #89 (line in Coconut source)
else:  #89 (line in Coconut source)
    class _coconut_data_fields_PropertyT(_coconut.NamedTuple("PropertyT", [("program", '_P.Program')]), _coconut.typing.Generic[_coconut_typevar_M_0, _coconut_typevar_A_1]):  #89 (line in Coconut source)
        __slots__ = ()  #89 (line in Coconut source)
class PropertyT(_coconut_data_fields_PropertyT[_coconut_typevar_M_0, _coconut_typevar_A_1], Monadic[_coconut_typevar_A_1], Liftable, _coconut.typing.Generic[_coconut_typevar_M_0, _coconut_typevar_A_1]):  #89 (line in Coconut source)
    """
    newtype PropertyT m a = PropertyT {unPropertyT :: TestT (GenT m) a}
    -- a test, which can generate values with forAll, and use actions of the
    --  monad m with evalIO, evalM, lift, and liftIO
    """  #94 (line in Coconut source)
    __slots__ = ()  #89 (line in Coconut source)
    _coconut_is_data = True  #89 (line in Coconut source)
    __match_args__ = ('program',)  #89 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #89 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #89 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #89 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #89 (line in Coconut source)
    def __eq__(self, other):  #89 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #89 (line in Coconut source)
    def __hash__(self):  #89 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #89 (line in Coconut source)
    if not TYPE_CHECKING:  #89 (line in Coconut source)
        program: _P.Program  #89 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #89 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #89 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #89 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #89 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (program,) = _coconut.data_field_getters(1)  #89 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #89 (line in Coconut source)

    @staticmethod  #95 (line in Coconut source)
    def __pure__(x: _coconut_typevar_B_0) -> PropertyT[T.Any, _coconut_typevar_B_0]:  #96 (line in Coconut source)
        return PropertyT(_P.Pure(x))  #96 (line in Coconut source)


    def __fmap__(self, func: _coconut.typing.Callable[[_coconut_typevar_A_1], _coconut_typevar_B_1]) -> PropertyT[_coconut_typevar_M_0, _coconut_typevar_B_1]:  #98 (line in Coconut source)
        return PropertyT(  #98 (line in Coconut source)
            _P.Map(self.program, func))  #99 (line in Coconut source)


    def __bind__(self, func: _coconut.typing.Callable[[_coconut_typevar_A_1], PropertyT[_coconut_typevar_M_0, _coconut_typevar_B_2]]) -> PropertyT[_coconut_typevar_M_0, _coconut_typevar_B_2]:  #102 (line in Coconut source)
        return PropertyT(_P.Bind(self.program, func, _program_of))  #103 (line in Coconut source)


    @staticmethod  #105 (line in Coconut source)
    def __fail__(msg: str) -> PropertyT:  #106 (line in Coconut source)
        return PropertyT(_P.Fail(Failure(None, msg)))  #106 (line in Coconut source)


    @staticmethod  #108 (line in Coconut source)
    def __empty__() -> PropertyT:  #109 (line in Coconut source)
        return PropertyT(_P.Discard())  #109 (line in Coconut source)


    def __alt__(self, other: PropertyT[_coconut_typevar_M_0, _coconut_typevar_B_3]) -> PropertyT[_coconut_typevar_M_0, _coconut.typing.Union[_coconut_typevar_A_1, _coconut_typevar_B_3]]:  #111 (line in Coconut source)
        return PropertyT(_P.OrElse(self.program, asPropertyT(other).program))  #112 (line in Coconut source)


    @staticmethod  #114 (line in Coconut source)
    def __lift__(m: T.Any) -> PropertyT:  #115 (line in Coconut source)
        return PropertyT(_P.Lift(m))  #115 (line in Coconut source)


    @staticmethod  #117 (line in Coconut source)
    def __liftIO__(io: T.Any) -> PropertyT:  #118 (line in Coconut source)
        return PropertyT(_P.Lift(liftIO(io)))  #118 (line in Coconut source)


    @staticmethod  #120 (line in Coconut source)
    def __controlT__(func: T.Any) -> PropertyT:  #121 (line in Coconut source)
        return PropertyT(  #121 (line in Coconut source)
            _P.Control(lambda run: func(_coconut_base_compose(_program_of, (run, 0, False)))))  #122 (line in Coconut source)


    @staticmethod  #125 (line in Coconut source)
    @_coconut_tco  #126 (line in Coconut source)
    def __resultT__(state: T.Any) -> Maybe[T.Any]:  #126 (line in Coconut source)
        if (isinstance)(state, Node) and not (isinstance)(state.value, _P.Halted):  #129 (line in Coconut source)
            return _coconut_tail_call_of(Just)(state.value)  #128 (line in Coconut source)
        return nothing  #130 (line in Coconut source)


    def __hoist__(self, nat: _coconut.typing.Callable[[T.Any], T.Any]) -> PropertyT:  #133 (line in Coconut source)
        return PropertyT(  #133 (line in Coconut source)
            _hoisted(nat, self.program))  #134 (line in Coconut source)


    @_coconut_tco  #137 (line in Coconut source)
    def __within__(self, example: T.Any) -> T.Any:  #137 (line in Coconut source)
        return _coconut_tail_call_of(_within)(self, example)  #137 (line in Coconut source)


    def __repr__(self) -> str:  #139 (line in Coconut source)
        return "<PropertyT>"  #139 (line in Coconut source)


    # (TestT is PropertyT without the generators, but nothing depends on that here)

    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('program',))  #139 (line in Coconut source)

TestT = PropertyT  #143 (line in Coconut source)

#: type Test = TestT Identity
_coconut_typevar_A_2 = _coconut.typing.TypeVar("_coconut_typevar_A_2", infer_variance=True)  #146 (line in Coconut source)
if TYPE_CHECKING:  #146 (line in Coconut source)
    Test = _coconut.TypeAliasType("Test", 'PropertyT[T.Any, _coconut_typevar_A_2]', type_params=(_coconut_typevar_A_2,))  # type: _coconut.typing.TypeAlias  #146 (line in Coconut source)
else:  #146 (line in Coconut source)
    Test = _coconut_type_alias('Test', 'PropertyT[T.Any, _coconut_typevar_A_2]', _coconut.globals(), None, None, (_coconut_typevar_A_2,))  #146 (line in Coconut source)



_nullProperty: PropertyT = PropertyT(_P.Pure(None))  #149 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #149 (line in Coconut source)


_coconut_typevar_M_1 = _coconut.typing.TypeVar("_coconut_typevar_M_1", infer_variance=True)  #152 (line in Coconut source)
_coconut_typevar_A_3 = _coconut.typing.TypeVar("_coconut_typevar_A_3", infer_variance=True)  #152 (line in Coconut source)

@_coconut_tco  #156 (line in Coconut source)
def asPropertyT(m: PropertyT[_coconut_typevar_M_1, _coconut_typevar_A_3]) -> PropertyT[_coconut_typevar_M_1, _coconut_typevar_A_3]:  #152 (line in Coconut source)
    """
    asPropertyT :: PropertyT m a -> PropertyT m a
    -- resolves placeholders like pure(x) and lift(m) to PropertyT
    """  #156 (line in Coconut source)
    if (isinstance)(m, GenT):  #157 (line in Coconut source)
        raise TypeError(  #158 (line in Coconut source)
            "a generator can't be used as an action of a property; use forAll to draw from it")  #159 (line in Coconut source)
    if (isinstance)(m, IO):  #161 (line in Coconut source)
        raise TypeError(  #162 (line in Coconut source)
            "an IO action can't be used as an action of a property; use evalIO to run it")  #163 (line in Coconut source)
    return _coconut_tail_call_of((asActionOf))(m, _nullProperty)  #165 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(asPropertyT)  #152 (line in Coconut source)


def _program_of(m: T.Any) -> _P.Program:  #168 (line in Coconut source)
    return asPropertyT(m).program  #168 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_program_of)  #168 (line in Coconut source)


_coconut_typevar_M_2 = _coconut.typing.TypeVar("_coconut_typevar_M_2", infer_variance=True)  #171 (line in Coconut source)
_coconut_typevar_A_4 = _coconut.typing.TypeVar("_coconut_typevar_A_4", infer_variance=True)  #171 (line in Coconut source)

def test(m: PropertyT[_coconut_typevar_M_2, _coconut_typevar_A_4]) -> PropertyT[_coconut_typevar_M_2, _coconut_typevar_A_4]:  #171 (line in Coconut source)
    """
    test :: Monad m => TestT m a -> PropertyT m a
    -- (there's no difference between them here)
    """  #175 (line in Coconut source)
    return m  #176 (line in Coconut source)


# Failing:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test)  #171 (line in Coconut source)


def _fail_at(  #182 (line in Coconut source)
    location: _coconut.typing.Optional[Span],  #183 (line in Coconut source)
    msg: str,  #184 (line in Coconut source)
    difference: _coconut.typing.Optional[Diff]=None  #185 (line in Coconut source)
    ) -> PropertyT[T.Any, T.Any]:  #186 (line in Coconut source)
    return PropertyT(_P.Fail(Failure(location, msg, difference)))  #187 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_fail_at)  #182 (line in Coconut source)


@_coconut_tco  #190 (line in Coconut source)
def failWith(difference: _coconut.typing.Optional[Diff], msg: str) -> PropertyT[T.Any, T.Any]:  #190 (line in Coconut source)
    """
    failWith :: (MonadTest m, HasCallStack) => Maybe Diff -> String -> m a
    """  #193 (line in Coconut source)
    site = getCaller()  #194 (line in Coconut source)
    return _coconut_tail_call_of(_fail_at)(site, msg, difference)  #195 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(failWith)  #190 (line in Coconut source)


@_coconut_tco  #198 (line in Coconut source)
def failure() -> PropertyT[T.Any, T.Any]:  #198 (line in Coconut source)
    """
    failure :: (MonadTest m, HasCallStack) => m a
    -- (a function, so that it can tell where it was called)
    """  #202 (line in Coconut source)
    site = getCaller()  #203 (line in Coconut source)
    return _coconut_tail_call_of(_fail_at)(site, "")  #204 (line in Coconut source)


#: success :: MonadTest m => m ()
if not TYPE_CHECKING: _coconut_lazy_annotate_def(failure)  #198 (line in Coconut source)


success: PropertyT[T.Any, Unit] = PropertyT(_P.Pure(()))  #208 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #208 (line in Coconut source)


def _exception_message(err: BaseException, *headers: str) -> str:  #211 (line in Coconut source)
    return "\n".join([  #212 (line in Coconut source)
            *headers,  #214 (line in Coconut source)
            f"━━━ Exception ({type(err).__name__}) ━━━",  #215 (line in Coconut source)
            displayException(err).rstrip()])  #216 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_exception_message)  #211 (line in Coconut source)


@_coconut_tco  #221 (line in Coconut source)
def failException(err: BaseException) -> PropertyT[T.Any, T.Any]:  #221 (line in Coconut source)
    """
    failException :: (MonadTest m, HasCallStack) => SomeException -> m a
    """  #224 (line in Coconut source)
    site = getCaller()  #225 (line in Coconut source)
    return _coconut_tail_call_of(_fail_at)(site, _exception_message(err))  #226 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(failException)  #221 (line in Coconut source)


@_coconut_tco  #229 (line in Coconut source)
def failDiff(x: T.Any, y: T.Any) -> PropertyT[T.Any, T.Any]:  #229 (line in Coconut source)
    """
    failDiff :: (MonadTest m, Show a, Show b, HasCallStack) => a -> b -> m ()
    -- fails with the difference between the values
    """  #233 (line in Coconut source)
    site = getCaller()  #234 (line in Coconut source)
    return _coconut_tail_call_of(_fail_diff)(site, x, y)  #235 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(failDiff)  #229 (line in Coconut source)


@_coconut_tco  #238 (line in Coconut source)
def _fail_diff(site: _coconut.typing.Optional[Span], x: T.Any, y: T.Any) -> PropertyT[T.Any, T.Any]:  #238 (line in Coconut source)
    _coconut_where_found_0 = diffOf(x, y)  #242 (line in Coconut source)


    if (isinstance)(_coconut_where_found_0, Just):  #239 (line in Coconut source)
        return _coconut_tail_call_of(_fail_at)(site, "", _diff_of(_coconut_where_found_0.x))  #239 (line in Coconut source)
    return _coconut_tail_call_of(_fail_at)(site, "\n".join([  #239 (line in Coconut source)
        "Failed", "━━ lhs ━━", showPretty(x), "━━ rhs ━━", showPretty(y)]))  #240 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_fail_diff)  #238 (line in Coconut source)


if TYPE_CHECKING:  #245 (line in Coconut source)
    def _diff_of(found: ValueDiff) -> Diff:  #245 (line in Coconut source)

        _coconut_case_fields_0 = _coconut_match_fields(None, ValueSame, 'ValueSame', 1)  # type: _coconut_matched_fields  #247 (line in Coconut source)
        if _coconut.isinstance(found, ValueSame):  #247 (line in Coconut source)
            _coconut_case_found_0 = found  #247 (line in Coconut source)
            return Diff(  #247 (line in Coconut source)
                "━━━ Failed (", "", "no differences", "", ") ━━━", _coconut_case_found_0)  #248 (line in Coconut source)
        return Diff("━━━ Failed (", "- lhs", ") (", "+ rhs", ") ━━━", found)  #250 (line in Coconut source)


# Checking:


else:  #245 (line in Coconut source)
    @_coconut_match_params('0 found', {"found": 'ValueDiff', "return": 'Diff'})  #245 (line in Coconut source)
    def _diff_of(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #245 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #245 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #245 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #245 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #245 (line in Coconut source)
        if not _coconut_match_check_0:  #247 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #247 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("found" in _coconut_match_kwargs)):  #247 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("found")  #247 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_0, ValueSame):  #247 (line in Coconut source)
                    _coconut_match_set_name_found = _coconut_match_temp_0  #247 (line in Coconut source)
                    _coconut_match_temp_1 = _coconut_match_fields(_coconut_match_temp_0, ValueSame, 'ValueSame', 1)  # type: _coconut_matched_fields  #247 (line in Coconut source)
                    if _coconut_match_temp_1 is not None:  #247 (line in Coconut source)
                        if not _coconut_match_kwargs:  #247 (line in Coconut source)
                            _coconut_match_check_0 = True  #247 (line in Coconut source)
            if _coconut_match_check_0:  #247 (line in Coconut source)
                found = _coconut_match_set_name_found  #247 (line in Coconut source)

                return Diff(  #247 (line in Coconut source)
                    "━━━ Failed (", "", "no differences", "", ") ━━━", found)  #248 (line in Coconut source)

        if not _coconut_match_check_0:  #250 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #250 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("found" in _coconut_match_kwargs)):  #250 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("found")  #250 (line in Coconut source)
                _coconut_match_set_name_found = _coconut_match_temp_2  #250 (line in Coconut source)
                if not _coconut_match_kwargs:  #250 (line in Coconut source)
                    _coconut_match_check_0 = True  #250 (line in Coconut source)
            if _coconut_match_check_0:  #250 (line in Coconut source)
                found = _coconut_match_set_name_found  #250 (line in Coconut source)

                return Diff("━━━ Failed (", "- lhs", ") (", "+ rhs", ") ━━━", found)  #250 (line in Coconut source)






        if _coconut_match_check_0 is False:  #245 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _diff_of', _coconut_match_args, _coconut_match_kwargs)  #245 (line in Coconut source)




@_coconut_tco  #256 (line in Coconut source)
def assert_(cond: bool) -> PropertyT[T.Any, Unit]:  #256 (line in Coconut source)
    """
    assert :: (MonadTest m, HasCallStack) => Bool -> m ()
    """  #259 (line in Coconut source)
    site = getCaller()  #260 (line in Coconut source)
    if cond:  #261 (line in Coconut source)
        return success  #261 (line in Coconut source)
    return _coconut_tail_call_of(_fail_at)(site, "")  #261 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(assert_)  #256 (line in Coconut source)


_coconut_typevar_A_5 = _coconut.typing.TypeVar("_coconut_typevar_A_5", infer_variance=True)  #264 (line in Coconut source)
_coconut_typevar_B_4 = _coconut.typing.TypeVar("_coconut_typevar_B_4", infer_variance=True)  #264 (line in Coconut source)

@_coconut_tco  #269 (line in Coconut source)
def diff(x: _coconut_typevar_A_5, op: _coconut.typing.Callable[[_coconut_typevar_A_5, _coconut_typevar_B_4], bool], y: _coconut_typevar_B_4) -> PropertyT[T.Any, Unit]:  #264 (line in Coconut source)
    """
    diff :: (MonadTest m, Show a, Show b, HasCallStack) => a -> (a -> b -> Bool) -> b -> m ()
    -- fails with the difference between x and y unless op(x, y):
    --  diff(len(xs), (<), 100)
    """  #269 (line in Coconut source)
    site = getCaller()  #270 (line in Coconut source)
    if op(x, y):  #271 (line in Coconut source)
        return success  #271 (line in Coconut source)
    return _coconut_tail_call_of(_fail_diff)(site, x, y)  #271 (line in Coconut source)




if not TYPE_CHECKING: _coconut_lazy_annotate_def(diff)  #264 (line in Coconut source)


@_coconut_tco  #278 (line in Coconut source)
def _coconut_op_U3d_U3d_U3d(x, y) -> PropertyT[T.Any, Unit]:  #278 (line in Coconut source)
    """
    (===) :: (MonadTest m, Eq a, Show a, HasCallStack) => a -> a -> m ()
    -- fails unless x and y are equal, with the difference between them
    """  #282 (line in Coconut source)
    site = getCaller()  #283 (line in Coconut source)
    if x == y:  #284 (line in Coconut source)
        return success  #284 (line in Coconut source)
    return _coconut_tail_call_of(_fail_diff)(site, x, y)  #284 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_op_U3d_U3d_U3d)  #278 (line in Coconut source)


@_coconut_tco  #287 (line in Coconut source)
def _coconut_op_U2f_U3d_U3d(x, y) -> PropertyT[T.Any, Unit]:  #287 (line in Coconut source)
    """
    (/==) :: (MonadTest m, Eq a, Show a, HasCallStack) => a -> a -> m ()
    -- fails if x and y are equal
    """  #291 (line in Coconut source)
    site = getCaller()  #292 (line in Coconut source)
    if x != y:  #293 (line in Coconut source)
        return success  #293 (line in Coconut source)
    return _coconut_tail_call_of(_fail_diff)(site, x, y)  #293 (line in Coconut source)


# Running things that might raise exceptions, to say where:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_op_U2f_U3d_U3d)  #287 (line in Coconut source)


_coconut_typevar_A_6 = _coconut.typing.TypeVar("_coconut_typevar_A_6", infer_variance=True)  #299 (line in Coconut source)

@_coconut_tco  #304 (line in Coconut source)
def eval(thunk: _coconut.typing.Callable[[], _coconut_typevar_A_6]) -> PropertyT[T.Any, _coconut_typevar_A_6]:  #299 (line in Coconut source)
    """
    eval :: (MonadTest m, HasCallStack) => a -> m a
    -- fails if calling thunk raises an exception (Python is strict, so it
    --  has to be a function)
    """  #304 (line in Coconut source)
    site = getCaller()  #305 (line in Coconut source)
    return _coconut_tail_call_of(_evaluated)(site, (), thunk)  #306 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(eval)  #299 (line in Coconut source)


_coconut_typevar_A_7 = _coconut.typing.TypeVar("_coconut_typevar_A_7", infer_variance=True)  #309 (line in Coconut source)

@_coconut_tco  #313 (line in Coconut source)
def evalNF(thunk: _coconut.typing.Callable[[], _coconut_typevar_A_7]) -> PropertyT[T.Any, _coconut_typevar_A_7]:  #309 (line in Coconut source)
    """
    evalNF :: (MonadTest m, NFData a, HasCallStack) => a -> m a
    -- eval, which evaluates the lazy parts of what thunk gives too
    """  #313 (line in Coconut source)
    site = getCaller()  #314 (line in Coconut source)
    return _coconut_tail_call_of(_evaluated)(  #315 (line in Coconut source)
        site,  #316 (line in Coconut source)
        ("━━━ Value could not be evaluated to normal form ━━━",),  #317 (line in Coconut source)
        lambda: ident(thunk(), side_effect=rnf))  #318 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(evalNF)  #309 (line in Coconut source)


@_coconut_tco  #322 (line in Coconut source)
def _evaluated(  #322 (line in Coconut source)
    site: _coconut.typing.Optional[Span],  #323 (line in Coconut source)
    headers: T.Tuple[str, ...],  #324 (line in Coconut source)
    thunk: _coconut.typing.Callable[[], T.Any]  #325 (line in Coconut source)
    ) -> PropertyT[T.Any, T.Any]:  #326 (line in Coconut source)
    return _coconut_tail_call_of(PropertyT(_P.Try(_P.Map(_P.Pure(()), lambda _: thunk()))).__bind__)(_coconut_lambda_partial(  #327 (line in Coconut source)
        either, lambda err: _fail_at(site, _exception_message(err, *headers)), pure))  #328 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_evaluated)  #322 (line in Coconut source)


@_coconut_tco  #332 (line in Coconut source)
def evalM(m: T.Any) -> T.Any:  #332 (line in Coconut source)
    """
    evalM :: (MonadTest m, MonadCatch m, HasCallStack) => m a -> m a
    -- fails if m raises an exception
    """  #336 (line in Coconut source)
    site = getCaller()  #337 (line in Coconut source)
    return _coconut_tail_call_of((bind))(_tried(m), _coconut_lambda_partial(either, lambda err: _fail_at(site, _exception_message(err)), pure))  #338 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(evalM)  #332 (line in Coconut source)


if TYPE_CHECKING:  #341 (line in Coconut source)
    @_coconut_tco  #341 (line in Coconut source)
    def _tried(m: T.Any) -> T.Any:  #341 (line in Coconut source)
        """try, which keeps what was logged before an exception if it's a property."""  #341 (line in Coconut source)

        if _coconut.isinstance(m, PropertyT):  #344 (line in Coconut source)
            _coconut_case_m_0 = m  #344 (line in Coconut source)
            return PropertyT(_P.Try(_coconut_case_m_0.program))  #344 (line in Coconut source)
        return try_(m)  #345 (line in Coconut source)


else:  #341 (line in Coconut source)
    @_coconut_tco  #341 (line in Coconut source)
    @_coconut_match_params('0 m', {"m": 'T.Any', "return": 'T.Any'})  #341 (line in Coconut source)
    def _tried(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #341 (line in Coconut source)
        """try, which keeps what was logged before an exception if it's a property."""  #341 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #341 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #341 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #341 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #341 (line in Coconut source)
        if not _coconut_match_check_1:  #344 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #344 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("m" in _coconut_match_kwargs)):  #344 (line in Coconut source)
                _coconut_match_temp_3 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("m")  #344 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_3, PropertyT):  #344 (line in Coconut source)
                    _coconut_match_set_name_m = _coconut_match_temp_3  #344 (line in Coconut source)
                    if not _coconut_match_kwargs:  #344 (line in Coconut source)
                        _coconut_match_check_1 = True  #344 (line in Coconut source)
            if _coconut_match_check_1:  #344 (line in Coconut source)
                m = _coconut_match_set_name_m  #344 (line in Coconut source)

                return PropertyT(_P.Try(m.program))  #344 (line in Coconut source)

        if not _coconut_match_check_1:  #345 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #345 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("m" in _coconut_match_kwargs)):  #345 (line in Coconut source)
                _coconut_match_temp_4 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("m")  #345 (line in Coconut source)
                _coconut_match_set_name_m = _coconut_match_temp_4  #345 (line in Coconut source)
                if not _coconut_match_kwargs:  #345 (line in Coconut source)
                    _coconut_match_check_1 = True  #345 (line in Coconut source)
            if _coconut_match_check_1:  #345 (line in Coconut source)
                m = _coconut_match_set_name_m  #345 (line in Coconut source)

                return _coconut_tail_call_of(try_)(m)  #345 (line in Coconut source)



        if _coconut_match_check_1 is False:  #341 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _tried', _coconut_match_args, _coconut_match_kwargs)  #341 (line in Coconut source)




_coconut_typevar_A_8 = _coconut.typing.TypeVar("_coconut_typevar_A_8", infer_variance=True)  #348 (line in Coconut source)

@_coconut_tco  #352 (line in Coconut source)
def evalIO(io: IO[_coconut_typevar_A_8]) -> PropertyT[T.Any, _coconut_typevar_A_8]:  #348 (line in Coconut source)
    """
    evalIO :: (MonadTest m, MonadIO m, HasCallStack) => IO a -> m a
    -- runs io, and fails if it raises an exception
    """  #352 (line in Coconut source)
    site = getCaller()  #353 (line in Coconut source)
    return _coconut_tail_call_of(PropertyT(_P.Try(_P.Lift(liftIO(io)))).__bind__)(_coconut_lambda_partial(  #354 (line in Coconut source)
        either, lambda err: _fail_at(site, _exception_message(err)), pure))  #355 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(evalIO)  #348 (line in Coconut source)


@_coconut_tco  #359 (line in Coconut source)
def _right(site: _coconut.typing.Optional[Span], x: Either[T.Any, T.Any]) -> PropertyT[T.Any, T.Any]:  #359 (line in Coconut source)
    return _coconut_tail_call_of(either)(lambda err: _fail_at(site, showPretty(err)), PropertyT.__pure__, x)  #360 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_right)  #359 (line in Coconut source)


_coconut_typevar_A_9 = _coconut.typing.TypeVar("_coconut_typevar_A_9", infer_variance=True)  #363 (line in Coconut source)

@_coconut_tco  #367 (line in Coconut source)
def evalEither(x: Either[T.Any, _coconut_typevar_A_9]) -> PropertyT[T.Any, _coconut_typevar_A_9]:  #363 (line in Coconut source)
    """
    evalEither :: (MonadTest m, Show x, HasCallStack) => Either x a -> m a
    -- fails for a Left
    """  #367 (line in Coconut source)
    site = getCaller()  #368 (line in Coconut source)
    return _coconut_tail_call_of(_right)(site, x)  #369 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(evalEither)  #363 (line in Coconut source)


@_coconut_tco  #372 (line in Coconut source)
def evalEitherM(m: T.Any) -> T.Any:  #372 (line in Coconut source)
    """
    evalEitherM :: (MonadTest m, Show x, MonadCatch m, HasCallStack) => m (Either x a) -> m a
    """  #375 (line in Coconut source)
    site = getCaller()  #376 (line in Coconut source)
    return _coconut_tail_call_of((bind))(_tried(m), _coconut_lambda_partial(either,  #377 (line in Coconut source)
        lambda err: _fail_at(site, _exception_message(err)), lambda x: _right(site, x)))  #378 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(evalEitherM)  #372 (line in Coconut source)


@_coconut_tco  #382 (line in Coconut source)
def evalExceptT(m: T.Any) -> T.Any:  #382 (line in Coconut source)
    """
    evalExceptT :: (MonadTest m, Show x, HasCallStack) => ExceptT x m a -> m a
    """  #385 (line in Coconut source)
    site = getCaller()  #386 (line in Coconut source)
    return _coconut_tail_call_of((bind))(runExceptT(m), (lambda x: _right(site, x)))  #387 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(evalExceptT)  #382 (line in Coconut source)


@_coconut_tco  #390 (line in Coconut source)
def _present(site: _coconut.typing.Optional[Span], x: Maybe[T.Any]) -> PropertyT[T.Any, T.Any]:  #390 (line in Coconut source)
    if (isinstance)(x, Just):  #393 (line in Coconut source)
        return _coconut_tail_call_of(PropertyT.__pure__)(x.x)  #392 (line in Coconut source)
    return _coconut_tail_call_of(_fail_at)(site, "the value was Nothing")  #394 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_present)  #390 (line in Coconut source)


_coconut_typevar_A_10 = _coconut.typing.TypeVar("_coconut_typevar_A_10", infer_variance=True)  #398 (line in Coconut source)

@_coconut_tco  #402 (line in Coconut source)
def evalMaybe(x: Maybe[_coconut_typevar_A_10]) -> PropertyT[T.Any, _coconut_typevar_A_10]:  #398 (line in Coconut source)
    """
    evalMaybe :: (MonadTest m, Show a, HasCallStack) => Maybe a -> m a
    -- fails for Nothing
    """  #402 (line in Coconut source)
    site = getCaller()  #403 (line in Coconut source)
    return _coconut_tail_call_of(_present)(site, x)  #404 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(evalMaybe)  #398 (line in Coconut source)


@_coconut_tco  #407 (line in Coconut source)
def evalMaybeM(m: T.Any) -> T.Any:  #407 (line in Coconut source)
    """
    evalMaybeM :: (MonadTest m, Show a, MonadCatch m, HasCallStack) => m (Maybe a) -> m a
    """  #410 (line in Coconut source)
    site = getCaller()  #411 (line in Coconut source)
    return _coconut_tail_call_of((bind))(_tried(m), _coconut_lambda_partial(either,  #412 (line in Coconut source)
        lambda err: _fail_at(site, _exception_message(err)), lambda x: _present(site, x)))  #413 (line in Coconut source)


# Notes, which are shown if the test fails:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(evalMaybeM)  #407 (line in Coconut source)


def _log(entry: Log) -> PropertyT[T.Any, Unit]:  #420 (line in Coconut source)
    return PropertyT(_P.Log(entry))  #420 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_log)  #420 (line in Coconut source)


@_coconut_tco  #423 (line in Coconut source)
def annotate(note: str) -> PropertyT[T.Any, Unit]:  #423 (line in Coconut source)
    """
    annotate :: (MonadTest m, HasCallStack) => String -> m ()
    -- shows note under this line of the source
    """  #427 (line in Coconut source)
    site = getCaller()  #428 (line in Coconut source)
    return _coconut_tail_call_of(_log)(Annotation(site, const(note)))  #429 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(annotate)  #423 (line in Coconut source)


@_coconut_tco  #432 (line in Coconut source)
def annotateShow(x: T.Any) -> PropertyT[T.Any, Unit]:  #432 (line in Coconut source)
    """
    annotateShow :: (MonadTest m, Show a, HasCallStack) => a -> m ()
    """  #435 (line in Coconut source)
    site = getCaller()  #436 (line in Coconut source)
    return _coconut_tail_call_of(_log)(Annotation(site, _coconut_partial(prettyShown, show(x))))  #437 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(annotateShow)  #432 (line in Coconut source)


@_coconut_tco  #440 (line in Coconut source)
def footnote(note: str) -> PropertyT[T.Any, Unit]:  #440 (line in Coconut source)
    """
    footnote :: MonadTest m => String -> m ()
    -- shows note after the source
    """  #444 (line in Coconut source)
    return _coconut_tail_call_of(_log)(Footnote(const(note)))  #445 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(footnote)  #440 (line in Coconut source)


@_coconut_tco  #448 (line in Coconut source)
def footnoteShow(x: T.Any) -> PropertyT[T.Any, Unit]:  #448 (line in Coconut source)
    """
    footnoteShow :: (MonadTest m, Show a) => a -> m ()
    """  #451 (line in Coconut source)
    return _coconut_tail_call_of(_log)(Footnote(_coconut_partial(prettyShown, show(x))))  #452 (line in Coconut source)


# Generating:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(footnoteShow)  #448 (line in Coconut source)


_coconut_typevar_A_11 = _coconut.typing.TypeVar("_coconut_typevar_A_11", infer_variance=True)  #458 (line in Coconut source)

@_coconut_tco  #462 (line in Coconut source)
def forAllWith(render: _coconut.typing.Callable[[_coconut_typevar_A_11], str], g: GenT[T.Any, _coconut_typevar_A_11]) -> PropertyT[T.Any, _coconut_typevar_A_11]:  #458 (line in Coconut source)
    """
    forAllWith :: (Monad m, HasCallStack) => (a -> String) -> Gen a -> PropertyT m a
    -- forAll, for a value that show doesn't work for
    """  #462 (line in Coconut source)
    site = getCaller()  #463 (line in Coconut source)
    return _coconut_tail_call_of(_drawn)(site, lambda x: const(render(x)), g)  #464 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(forAllWith)  #458 (line in Coconut source)


class ShownLater():  #467 (line in Coconut source)
    """Something that's slow to show and never changes, so forAll only shows it if it's needed."""  #468 (line in Coconut source)


def _shown(x: T.Any) -> _coconut.typing.Callable[[], str]:  #471 (line in Coconut source)
    # (other values are shown right away, in case they're changed later, though they're only laid out if needed)
    return (_coconut_implicit_lambda(lambda _=None: prettyShown(show(x)))) if (isinstance)(x, ShownLater) else _coconut_partial(prettyShown, show(x))  #473 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_shown)  #471 (line in Coconut source)


_coconut_typevar_A_12 = _coconut.typing.TypeVar("_coconut_typevar_A_12", infer_variance=True)  #476 (line in Coconut source)

@_coconut_tco  #480 (line in Coconut source)
def forAll(g: GenT[T.Any, _coconut_typevar_A_12]) -> PropertyT[T.Any, _coconut_typevar_A_12]:  #476 (line in Coconut source)
    """
    forAll :: (Monad m, Show a, HasCallStack) => Gen a -> PropertyT m a
    -- generates a value, which is shown if the test fails
    """  #480 (line in Coconut source)
    site = getCaller()  #481 (line in Coconut source)
    return _coconut_tail_call_of(_drawn)(site, _shown, g)  #482 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(forAll)  #476 (line in Coconut source)


@_coconut_tco  #485 (line in Coconut source)
def _drawn(  #485 (line in Coconut source)
    site: _coconut.typing.Optional[Span],  #486 (line in Coconut source)
    text: _coconut.typing.Callable[[T.Any], (_coconut.typing.Callable[[], str])],  #487 (line in Coconut source)
    g: T.Any  #488 (line in Coconut source)
    ) -> PropertyT[T.Any, T.Any]:  #489 (line in Coconut source)
    return _coconut_tail_call_of(PropertyT(asGenT(g).program).__bind__)(  #490 (line in Coconut source)
        lambda x: _log(Annotation(site, text(x))).__fmap__(const(x)))  #491 (line in Coconut source)


# (a GenT with effects can be used in the same way)
if not TYPE_CHECKING: _coconut_lazy_annotate_def(_drawn)  #485 (line in Coconut source)


forAllT = forAll  #496 (line in Coconut source)
forAllWithT = forAllWith  #497 (line in Coconut source)

#: discard :: Monad m => PropertyT m a
#: -- gives up on this test, which then doesn't count as one
discard: PropertyT[T.Any, T.Any] = PropertyT(_P.Discard())  #501 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #501 (line in Coconut source)


# Coverage:


@_coconut_tco  #507 (line in Coconut source)
def cover(  #507 (line in Coconut source)
    minimum: CoverPercentage,  #508 (line in Coconut source)
    name: LabelName,  #509 (line in Coconut source)
    covered: bool  #510 (line in Coconut source)
    ) -> PropertyT[T.Any, Unit]:  #511 (line in Coconut source)
    """
    cover :: (MonadTest m, HasCallStack) => CoverPercentage -> LabelName -> Bool -> m ()
    -- classify, but the property fails if less than minimum percent of the
    --  tests are covered
    """  #516 (line in Coconut source)
    site = getCaller()  #517 (line in Coconut source)
    return _coconut_tail_call_of(_log)(Labelled(Label(name, site, minimum, covered)))  #518 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(cover)  #507 (line in Coconut source)


@_coconut_tco  #521 (line in Coconut source)
def classify(name: LabelName, covered: bool) -> PropertyT[T.Any, Unit]:  #521 (line in Coconut source)
    """
    classify :: (MonadTest m, HasCallStack) => LabelName -> Bool -> m ()
    -- reports what percent of the tests are covered
    """  #525 (line in Coconut source)
    site = getCaller()  #526 (line in Coconut source)
    return _coconut_tail_call_of(_log)(Labelled(Label(name, site, 0, covered)))  #527 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(classify)  #521 (line in Coconut source)


@_coconut_tco  #530 (line in Coconut source)
def label(name: LabelName) -> PropertyT[T.Any, Unit]:  #530 (line in Coconut source)
    """
    label :: (MonadTest m, HasCallStack) => LabelName -> m ()
    """  #533 (line in Coconut source)
    site = getCaller()  #534 (line in Coconut source)
    return _coconut_tail_call_of(_log)(Labelled(Label(name, site, 0, True)))  #535 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(label)  #530 (line in Coconut source)


@_coconut_tco  #538 (line in Coconut source)
def collect(x: T.Any) -> PropertyT[T.Any, Unit]:  #538 (line in Coconut source)
    """
    collect :: (MonadTest m, Show a, HasCallStack) => a -> m ()
    -- a label for what x shows as
    """  #542 (line in Coconut source)
    site = getCaller()  #543 (line in Coconut source)
    return _coconut_tail_call_of(_log)(Labelled(Label(show(x), site, 0, True)))  #544 (line in Coconut source)


#: newtype Coverage a = Coverage {coverageLabels :: Map LabelName (Label a)}
if not TYPE_CHECKING: _coconut_lazy_annotate_def(collect)  #538 (line in Coconut source)


_coconut_typevar_A_13 = _coconut.typing.TypeVar("_coconut_typevar_A_13", infer_variance=True)  #548 (line in Coconut source)
if TYPE_CHECKING:  #548 (line in Coconut source)
    Coverage = _coconut.TypeAliasType("Coverage", 'T.Mapping[LabelName, Label[_coconut_typevar_A_13]]', type_params=(_coconut_typevar_A_13,))  # type: _coconut.typing.TypeAlias  #548 (line in Coconut source)
else:  #548 (line in Coconut source)
    Coverage = _coconut_type_alias('Coverage', 'T.Mapping[LabelName, Label[_coconut_typevar_A_13]]', _coconut.globals(), None, None, (_coconut_typevar_A_13,))  #548 (line in Coconut source)



def journalCoverage(logs: _coconut.typing.Iterable[Log]) -> Coverage[int]:  #551 (line in Coconut source)
    """
    journalCoverage :: Journal -> Coverage CoverCount
    -- 1 for each label that a test is in, and 0 for the others
    """  #555 (line in Coconut source)
    if TYPE_CHECKING:  #556 (line in Coconut source)
        _coconut_lambda_0 = (  #558 (line in Coconut source)
            lambda _coconut_lambda_arg_0: ([((  #557 (line in Coconut source)
                name,  #558 (line in Coconut source)
                labels[-1]._replace(  #559 (line in Coconut source)
                    labelAnnotation=int(any((l.labelAnnotation for l in labels)))))) for  #560 (line in Coconut source)
            [name, labels] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #557 (line in Coconut source)
    else:  #556 (line in Coconut source)
        @_coconut_match_params('1 _coconut_match_arg_0')  #556 (line in Coconut source)
        def _coconut_lambda_0(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #556 (line in Coconut source)
            if TYPE_CHECKING:  #556 (line in Coconut source)
                _coconut_match_set_name_name = _coconut_sentinel  #556 (line in Coconut source)
                _coconut_match_set_name_labels = _coconut_sentinel  #556 (line in Coconut source)
                name = _coconut_sentinel  #556 (line in Coconut source)
                labels = _coconut_sentinel  #556 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #558 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #556 (line in Coconut source)
            if not (_coconut_match_args_len == 1):  #556 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((name, labels))', _coconut_match_args, _coconut_match_kwargs)  #556 (line in Coconut source)
            _coconut_match_temp_5 = _coconut_match_args[0]  #556 (line in Coconut source)
            if not (((_coconut.isinstance(_coconut_match_temp_5, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_5, _coconut.list) or _coconut.isinstance(_coconut_match_temp_5, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_5) == 2)):  #556 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((name, labels))', _coconut_match_args, _coconut_match_kwargs)  #556 (line in Coconut source)
            _coconut_match_set_name_name = _coconut_match_temp_5[0]  #556 (line in Coconut source)
            _coconut_match_set_name_labels = _coconut_match_temp_5[1]  #556 (line in Coconut source)
            if _coconut_match_kwargs:  #556 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((name, labels))', _coconut_match_args, _coconut_match_kwargs)  #556 (line in Coconut source)
            name = _coconut_match_set_name_name  #556 (line in Coconut source)
            labels = _coconut_match_set_name_labels  #556 (line in Coconut source)
            if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_5, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_5, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_5, _coconut.str_like_types)):  #556 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def ((name, labels))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #556 (line in Coconut source)
            return (name,  #558 (line in Coconut source)
                    labels[-1]._replace(  #559 (line in Coconut source)
                        labelAnnotation=int(any((l.labelAnnotation for l in labels)))))  #560 (line in Coconut source)

    return (dict)(  #563 (line in Coconut source)
        (map)(  #556 (line in Coconut source)
        ((lambda _coconut_lambda_arg_0: ([((  #557 (line in Coconut source)
            name,  #558 (line in Coconut source)
            labels[-1]._replace(  #559 (line in Coconut source)
                labelAnnotation=int(any((l.labelAnnotation for l in labels)))))) for  #560 (line in Coconut source)
        [name, labels] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_0),  #557 (line in Coconut source)
        (collectby(((lambda _coconut_obj: _coconut_obj.labelName) if TYPE_CHECKING else _coconut.operator.attrgetter("labelName")), [log.label for log in logs if (isinstance)(log, Labelled)])).items()))  #556 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(journalCoverage)  #551 (line in Coconut source)


def combineCoverage(old: Coverage[int], new: Coverage[int]) -> Coverage[int]:  #566 (line in Coconut source)
    """(<>) for coverage: adds up the counts."""  #567 (line in Coconut source)
    return {**old, **{  #568 (line in Coconut source)
        name: l._replace(  #569 (line in Coconut source)
            labelAnnotation=l.labelAnnotation + old[name].labelAnnotation  #570 (line in Coconut source)
        ) if name in old else l  #571 (line in Coconut source)
        for name, l in new.items()}}  #572 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(combineCoverage)  #566 (line in Coconut source)


def coverPercentage(tests: int, covered: int) -> CoverPercentage:  #576 (line in Coconut source)
    """
    coverPercentage :: TestCount -> CoverCount -> CoverPercentage
    -- to one decimal place
    """  #580 (line in Coconut source)
    return round(covered / tests * 1000) / 10 if tests else 0.0  #581 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(coverPercentage)  #576 (line in Coconut source)


def labelCovered(tests: int, l: Label[int]) -> bool:  #584 (line in Coconut source)
    """
    labelCovered :: TestCount -> Label CoverCount -> Bool
    """  #587 (line in Coconut source)
    # (without any tests, there's nothing that could be covered)
    return l.labelMinimum <= 0 or coverPercentage(tests, l.labelAnnotation) >= l.labelMinimum  #589 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(labelCovered)  #584 (line in Coconut source)


def coverageFailures(tests: int, coverage: Coverage[int]) -> T.List[Label[int]]:  #592 (line in Coconut source)
    """
    coverageFailures :: TestCount -> Coverage CoverCount -> [Label CoverCount]
    """  #595 (line in Coconut source)
    return [l for l in coverage.values() if not labelCovered(tests, l)]  #596 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(coverageFailures)  #592 (line in Coconut source)


def coverageSuccess(tests: int, coverage: Coverage[int]) -> bool:  #599 (line in Coconut source)
    """
    coverageSuccess :: TestCount -> Coverage CoverCount -> Bool
    """  #602 (line in Coconut source)
    return not coverageFailures(tests, coverage)  #603 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(coverageSuccess)  #599 (line in Coconut source)


def confidenceSuccess(tests: int, confidence: int, coverage: Coverage[int]) -> bool:  #606 (line in Coconut source)
    """
    confidenceSuccess :: TestCount -> Confidence -> Coverage CoverCount -> Bool
    -- whether it's (almost) certain that every label is covered enough
    """  #610 (line in Coconut source)
    return all(  #611 (line in Coconut source)
        (_bounds(tests, confidence, l)[0] >= l.labelMinimum / 100  #612 (line in Coconut source)
        for l in coverage.values()))  #613 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(confidenceSuccess)  #606 (line in Coconut source)


def confidenceFailure(tests: int, confidence: int, coverage: Coverage[int]) -> bool:  #617 (line in Coconut source)
    """
    confidenceFailure :: TestCount -> Confidence -> Coverage CoverCount -> Bool
    -- whether it's (almost) certain that some label isn't
    """  #621 (line in Coconut source)
    return any(  #622 (line in Coconut source)
        (_bounds(tests, confidence, l)[1] < l.labelMinimum / 100  #623 (line in Coconut source)
        for l in coverage.values()))  #624 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(confidenceFailure)  #617 (line in Coconut source)


@_coconut_tco  #628 (line in Coconut source)
def _bounds(tests: int, confidence: int, l: Label[int]) -> (_coconut.typing.Tuple[float, float]):  #628 (line in Coconut source)
    return _coconut_tail_call_of(wilsonBounds)(l.labelAnnotation, tests, 1 / confidence)  #629 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_bounds)  #628 (line in Coconut source)


def wilsonBounds(positives: int, total: int, acceptance: float) -> (_coconut.typing.Tuple[float, float]):  #632 (line in Coconut source)
    """
    wilsonBounds :: Integer -> Integer -> Double -> (Double, Double)
    -- the Wilson score interval for a proportion
    """  #636 (line in Coconut source)
    _coconut_where_p_0 = positives / total  #638 (line in Coconut source)
    _coconut_where_z_0 = _statistics.NormalDist().inv_cdf(1 - acceptance / 2)  #639 (line in Coconut source)
    _coconut_where_denominator_0 = 1 + _coconut_where_z_0**2 / total  #640 (line in Coconut source)
    _coconut_where_midpoint_0 = _coconut_where_p_0 + _coconut_where_z_0**2 / (2 * total)  #641 (line in Coconut source)
    _coconut_where_offset_0 = _coconut_where_z_0 / _coconut_where_denominator_0 * (_coconut_where_p_0 * (1 - _coconut_where_p_0) / total + _coconut_where_z_0**2 / (4 * total**2))**0.5  #642 (line in Coconut source)


    # Which tests to run:


    return ((_coconut_where_midpoint_0 - _coconut_where_offset_0) / _coconut_where_denominator_0, (_coconut_where_midpoint_0 + _coconut_where_offset_0) / _coconut_where_denominator_0)  #637 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(wilsonBounds)  #632 (line in Coconut source)


class _coconut_union_Skip(_coconut.union_base):  #648 (line in Coconut source)
    """
    data Skip
      = SkipNothing
      | SkipToTest TestCount DiscardCount
      | SkipToShrink TestCount DiscardCount ShrinkPath
    -- where to go straight to: a test, or one of its shrinks. A str like
    --  "12:aB2", as in the report of a failure, works too.
    """  #656 (line in Coconut source)
    __slots__ = ()  #648 (line in Coconut source)
    if TYPE_CHECKING:  #648 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[SkipNothing], _coconut.typing.Type[SkipToTest], _coconut.typing.Type[SkipToShrink]], ...]]'  #648 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_Skip]]'  #648 (line in Coconut source)
    else:  #648 (line in Coconut source)
        _coconut_union_variants = ('SkipNothing', 'SkipToTest', 'SkipToShrink')  #648 (line in Coconut source)
if not TYPE_CHECKING: _coconut_union_Skip = _coconut.class_named(_coconut_py_str('Skip'))(_coconut_union_Skip)  #648 (line in Coconut source)
class SkipNothing(_coconut_union_Skip, _coconut.collections.namedtuple("SkipNothing", ()), _coconut.union_variant):  #657 (line in Coconut source)
    __slots__ = ()  #657 (line in Coconut source)
    _coconut_is_data = True  #657 (line in Coconut source)
    __match_args__ = ()  #657 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #657 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #657 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #657 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #657 (line in Coconut source)
    def __eq__(self, other):  #657 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #657 (line in Coconut source)
    def __hash__(self):  #657 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #657 (line in Coconut source)
    if not TYPE_CHECKING:  #657 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #657 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #657 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #657 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #657 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #657 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #657 (line in Coconut source)

class SkipToTest(_coconut_union_Skip, _coconut.NamedTuple("SkipToTest", [("tests", 'int'), ("discards", 'int')]), _coconut.union_variant):  #658 (line in Coconut source)
    __slots__ = ()  #658 (line in Coconut source)
    _coconut_is_data = True  #658 (line in Coconut source)
    __match_args__ = ('tests', 'discards')  #658 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #658 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #658 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #658 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #658 (line in Coconut source)
    def __eq__(self, other):  #658 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #658 (line in Coconut source)
    def __hash__(self):  #658 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #658 (line in Coconut source)
    if not TYPE_CHECKING:  #658 (line in Coconut source)
        tests: int  #658 (line in Coconut source)
        discards: int  #658 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #658 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #658 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #658 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #658 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #658 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (tests, discards,) = _coconut.data_field_getters(2)  #658 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #658 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('tests', 'discards'))  #658 (line in Coconut source)
class SkipToShrink(_coconut_union_Skip, _coconut.NamedTuple("SkipToShrink", [("tests", 'int'), ("discards", 'int'), ("path", 'T.Tuple[int, ...]')]), _coconut.union_variant):  #659 (line in Coconut source)
    __slots__ = ()  #659 (line in Coconut source)
    _coconut_is_data = True  #659 (line in Coconut source)
    __match_args__ = ('tests', 'discards', 'path')  #659 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #659 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #659 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #659 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #659 (line in Coconut source)
    def __eq__(self, other):  #659 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #659 (line in Coconut source)
    def __hash__(self):  #659 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #659 (line in Coconut source)
    if not TYPE_CHECKING:  #659 (line in Coconut source)
        tests: int  #659 (line in Coconut source)
        discards: int  #659 (line in Coconut source)
        path: T.Tuple[int, ...]  #659 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #659 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #659 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #659 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #659 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #659 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (tests, discards, path,) = _coconut.data_field_getters(3)  #659 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #659 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('tests', 'discards', 'path'))  #659 (line in Coconut source)


if TYPE_CHECKING:  #648 (line in Coconut source)
    Skip = SkipNothing | SkipToTest | SkipToShrink  #648 (line in Coconut source)
else:  #648 (line in Coconut source)
    _coconut_union_Skip.__union_variants__ = (SkipNothing, SkipToTest, SkipToShrink)  #648 (line in Coconut source)
    _coconut_union_Skip.__union__ = _coconut_union_Skip  #648 (line in Coconut source)
    Skip = _coconut_union_Skip  #648 (line in Coconut source)

if TYPE_CHECKING:  #662 (line in Coconut source)
    def skipCompress(skip: Skip) -> str:  #662 (line in Coconut source)
        """
    skipCompress :: Skip -> String
    """  #662 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_0() -> None:  #662 (line in Coconut source)
            if _coconut.isinstance(skip, SkipNothing) or _coconut.isinstance(skip, SkipToTest) or _coconut.isinstance(skip, SkipToShrink):  #662 (line in Coconut source)
                pass  #662 (line in Coconut source)
            else:  #662 (line in Coconut source)
                _coconut.match_must_be_total(skip)  #662 (line in Coconut source)
        if _coconut.isinstance(skip, SkipNothing):  #667 (line in Coconut source)
            return ""  #667 (line in Coconut source)
        if _coconut.isinstance(skip, SkipToTest) and skip.discards == 0:  #668 (line in Coconut source)
            _coconut_case_tests_0 = skip.tests  #668 (line in Coconut source)
            return str(_coconut_case_tests_0)  #668 (line in Coconut source)
        if _coconut.isinstance(skip, SkipToTest):  #669 (line in Coconut source)
            _coconut_case_tests_1 = skip.tests  #669 (line in Coconut source)
            _coconut_case_discards_0 = skip.discards  #669 (line in Coconut source)
            return f"{_coconut_case_tests_1}/{_coconut_case_discards_0}"  #669 (line in Coconut source)
        if _coconut.isinstance(skip, SkipToShrink):  #670 (line in Coconut source)
            _coconut_case_tests_2 = skip.tests  #670 (line in Coconut source)
            _coconut_case_discards_1 = skip.discards  #670 (line in Coconut source)
            path = skip.path  #670 (line in Coconut source)
            return f"{skipCompress(SkipToTest(_coconut_case_tests_2, _coconut_case_discards_1))}:{shrinkPathCompress(path)}"  #671 (line in Coconut source)


        raise _coconut.NotImplementedError  #662 (line in Coconut source)
else:  #662 (line in Coconut source)
    @_coconut_match_params('1 skip', {"skip": 'Skip', "return": 'str'})  #662 (line in Coconut source)
    def skipCompress(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #662 (line in Coconut source)
        """
    skipCompress :: Skip -> String
    """  #662 (line in Coconut source)

        _coconut_match_check_2 = False  # type: _coconut.bool  #662 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #662 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #662 (line in Coconut source)
        if not _coconut_match_check_2:  #667 (line in Coconut source)
            if _coconut_match_args_len == 1:  #667 (line in Coconut source)
                _coconut_match_temp_6 = _coconut_match_args[0]  #667 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_6, SkipNothing):  #667 (line in Coconut source)
                    _coconut_match_temp_7 = _coconut_match_temp_6 if _coconut_type(_coconut_match_temp_6) is SkipNothing and _coconut.len(_coconut_match_temp_6) == 0 else _coconut_match_data_fields(_coconut_match_temp_6, SkipNothing, 'SkipNothing', 0)  #667 (line in Coconut source)
                    if _coconut_match_temp_7 is not None:  #667 (line in Coconut source)
                        if not _coconut_match_kwargs:  #667 (line in Coconut source)
                            _coconut_match_check_2 = True  #667 (line in Coconut source)
            if _coconut_match_check_2:  #667 (line in Coconut source)

                return ""  #667 (line in Coconut source)

        if not _coconut_match_check_2:  #668 (line in Coconut source)
            if _coconut_match_args_len == 1:  #668 (line in Coconut source)
                _coconut_match_temp_8 = _coconut_match_args[0]  #668 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_8, SkipToTest):  #668 (line in Coconut source)
                    _coconut_match_temp_9 = _coconut_match_temp_8 if _coconut_type(_coconut_match_temp_8) is SkipToTest and _coconut.len(_coconut_match_temp_8) == 2 else _coconut_match_data_fields(_coconut_match_temp_8, SkipToTest, 'SkipToTest', 2)  #668 (line in Coconut source)
                    if (_coconut_match_temp_9 is not None) and (_coconut_match_temp_9[1] == 0):  #668 (line in Coconut source)
                        _coconut_match_set_name_tests = _coconut_match_temp_9[0]  #668 (line in Coconut source)
                        if not _coconut_match_kwargs:  #668 (line in Coconut source)
                            _coconut_match_check_2 = True  #668 (line in Coconut source)
            if _coconut_match_check_2:  #668 (line in Coconut source)
                tests = _coconut_match_set_name_tests  #668 (line in Coconut source)

                return str(tests)  #668 (line in Coconut source)

        if not _coconut_match_check_2:  #669 (line in Coconut source)
            if _coconut_match_args_len == 1:  #669 (line in Coconut source)
                _coconut_match_temp_10 = _coconut_match_args[0]  #669 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_10, SkipToTest):  #669 (line in Coconut source)
                    _coconut_match_temp_11 = _coconut_match_temp_10 if _coconut_type(_coconut_match_temp_10) is SkipToTest and _coconut.len(_coconut_match_temp_10) == 2 else _coconut_match_data_fields(_coconut_match_temp_10, SkipToTest, 'SkipToTest', 2)  #669 (line in Coconut source)
                    if _coconut_match_temp_11 is not None:  #669 (line in Coconut source)
                        _coconut_match_set_name_tests = _coconut_match_temp_11[0]  #669 (line in Coconut source)
                        _coconut_match_set_name_discards = _coconut_match_temp_11[1]  #669 (line in Coconut source)
                        if not _coconut_match_kwargs:  #669 (line in Coconut source)
                            _coconut_match_check_2 = True  #669 (line in Coconut source)
            if _coconut_match_check_2:  #669 (line in Coconut source)
                tests = _coconut_match_set_name_tests  #669 (line in Coconut source)
                discards = _coconut_match_set_name_discards  #669 (line in Coconut source)

                return f"{tests}/{discards}"  #669 (line in Coconut source)

        if not _coconut_match_check_2:  #670 (line in Coconut source)
            if _coconut_match_args_len == 1:  #670 (line in Coconut source)
                _coconut_match_temp_12 = _coconut_match_args[0]  #670 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_12, SkipToShrink):  #670 (line in Coconut source)
                    _coconut_match_temp_13 = _coconut_match_temp_12 if _coconut_type(_coconut_match_temp_12) is SkipToShrink and _coconut.len(_coconut_match_temp_12) == 3 else _coconut_match_data_fields(_coconut_match_temp_12, SkipToShrink, 'SkipToShrink', 3)  #670 (line in Coconut source)
                    if _coconut_match_temp_13 is not None:  #670 (line in Coconut source)
                        _coconut_match_set_name_tests = _coconut_match_temp_13[0]  #670 (line in Coconut source)
                        _coconut_match_set_name_discards = _coconut_match_temp_13[1]  #670 (line in Coconut source)
                        _coconut_match_set_name_path = _coconut_match_temp_13[2]  #670 (line in Coconut source)
                        if not _coconut_match_kwargs:  #670 (line in Coconut source)
                            _coconut_match_check_2 = True  #670 (line in Coconut source)
            if _coconut_match_check_2:  #670 (line in Coconut source)
                tests = _coconut_match_set_name_tests  #670 (line in Coconut source)
                discards = _coconut_match_set_name_discards  #670 (line in Coconut source)
                path = _coconut_match_set_name_path  #670 (line in Coconut source)

                return f"{skipCompress(SkipToTest(tests, discards))}:{shrinkPathCompress(path)}"  #671 (line in Coconut source)



        if _coconut_match_check_2 is False:  #662 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def skipCompress', _coconut_match_args, _coconut_match_kwargs)  #662 (line in Coconut source)




def shrinkPathCompress(path: _coconut.typing.Iterable[int]) -> str:  #674 (line in Coconut source)
    """
    shrinkPathCompress :: ShrinkPath -> String
    -- which shrink was taken each time, in base 26, with how many times in
    --  a row, and in lowercase and uppercase by turns
    """  #679 (line in Coconut source)
    return "".join(  #680 (line in Coconut source)
        (_in_letters(n, a) + (str(times) if times > 1 else "")  #681 (line in Coconut source)
        for a,  #682 (line in Coconut source)
        (n, times) in zip(  #683 (line in Coconut source)
            cycle("aA"), [(n, len(list(same))) for n, same in _itertools.groupby(path)])))  #684 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(shrinkPathCompress)  #674 (line in Coconut source)


def _in_letters(n: int, a: str) -> str:  #689 (line in Coconut source)
    return (_in_letters(n // 26, a) if n >= 26 else "") + chr(ord(a) + n % 26)  #690 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_in_letters)  #689 (line in Coconut source)


_skip = _re.compile(r"(\d+)(?:/(\d+))?(?::((?:(?:[a-z]+|[A-Z]+)\d*)*))?")  #693 (line in Coconut source)
_shrink_steps = _re.compile(r"([a-z]+|[A-Z]+)(\d*)")  #694 (line in Coconut source)


@_coconut_tco  #697 (line in Coconut source)
def skipDecompress(text: str) -> Maybe[Skip]:  #697 (line in Coconut source)
    """
    skipDecompress :: String -> Maybe Skip
    """  #700 (line in Coconut source)
    _coconut_where_found_1 = _skip.fullmatch(text)  #707 (line in Coconut source)


    if not text:  #701 (line in Coconut source)
        return _coconut_tail_call_of(Just)(SkipNothing())  #701 (line in Coconut source)
    if _coconut_where_found_1 is None:  #701 (line in Coconut source)
        return nothing  #701 (line in Coconut source)
    return _coconut_tail_call_of(Just)(  #701 (line in Coconut source)
        SkipToTest(int(_coconut_where_found_1[1]), int(_coconut_where_found_1[2] or 0)) if _coconut_where_found_1[3] is None  #702 (line in Coconut source)
        else SkipToShrink(  #703 (line in Coconut source)
            int(_coconut_where_found_1[1]), int(_coconut_where_found_1[2] or 0), shrinkPathDecompress(_coconut_where_found_1[3])))  #704 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(skipDecompress)  #697 (line in Coconut source)


def shrinkPathDecompress(text: str) -> T.Tuple[int, ...]:  #710 (line in Coconut source)
    """
    shrinkPathDecompress :: String -> Maybe ShrinkPath
    """  #713 (line in Coconut source)
    return tuple(  #714 (line in Coconut source)
        (n  #715 (line in Coconut source)
        for letters, times in _shrink_steps.findall(text)  #716 (line in Coconut source)
        for n in [_from_letters(letters),] * int(times or 1)))  #717 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(shrinkPathDecompress)  #710 (line in Coconut source)


def _from_letters(letters: str) -> int:  #721 (line in Coconut source)
    return reduce(  #721 (line in Coconut source)
        lambda acc, c: acc * 26 + ord(c) - ord("a"), letters.lower(), 0)  #722 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_from_letters)  #721 (line in Coconut source)


if TYPE_CHECKING:  #726 (line in Coconut source)
    def toSkip(skip: _coconut.typing.Union[Skip, str]) -> Skip:  #726 (line in Coconut source)
        """What fromString does for Skips (and for a Skip, nothing)."""  #726 (line in Coconut source)

        if _coconut.isinstance(skip, str):  #729 (line in Coconut source)
            text = skip  #729 (line in Coconut source)
            _coconut_match_to_0 = skipDecompress(text)  #730 (line in Coconut source)
            _coconut_match_check_3 = False  #730 (line in Coconut source)
            if TYPE_CHECKING:  #730 (line in Coconut source)
                _coconut_match_set_name_skip = _coconut_sentinel  #730 (line in Coconut source)
                _coconut_case_skip_0 = _coconut_sentinel  #730 (line in Coconut source)
            if _coconut.isinstance(_coconut_match_to_0, Just):  #730 (line in Coconut source)
                _coconut_match_temp_14 = _coconut_match_fields(_coconut_match_to_0, Just, 'Just', 1)  # type: _coconut_matched_fields  #730 (line in Coconut source)
                if _coconut_match_temp_14 is not None:  #730 (line in Coconut source)
                    _coconut_match_set_name_skip = _coconut_match_temp_14[0]  #730 (line in Coconut source)
                    _coconut_match_check_3 = True  #730 (line in Coconut source)
            if _coconut_match_check_3:  #730 (line in Coconut source)
                _coconut_case_skip_0 = _coconut_match_set_name_skip  #730 (line in Coconut source)
            if _coconut_match_check_3:  #730 (line in Coconut source)
                return _coconut_case_skip_0  #731 (line in Coconut source)
            raise ValueError(f"not a valid Skip: {text}")  #732 (line in Coconut source)
        return skip  #733 (line in Coconut source)


else:  #726 (line in Coconut source)
    @_coconut_match_params('0 skip', {"skip": '_coconut.typing.Union[Skip, str]', "return": 'Skip'})  #726 (line in Coconut source)
    def toSkip(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #726 (line in Coconut source)
        """What fromString does for Skips (and for a Skip, nothing)."""  #726 (line in Coconut source)

        _coconut_match_check_4 = False  # type: _coconut.bool  #726 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #726 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #726 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #726 (line in Coconut source)
        if not _coconut_match_check_4:  #729 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #729 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("text" in _coconut_match_kwargs)):  #729 (line in Coconut source)
                _coconut_match_temp_15 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("text")  #729 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_15, str):  #729 (line in Coconut source)
                    _coconut_match_set_name_text = _coconut_match_temp_15  #729 (line in Coconut source)
                    if not _coconut_match_kwargs:  #729 (line in Coconut source)
                        _coconut_match_check_4 = True  #729 (line in Coconut source)
            if _coconut_match_check_4:  #729 (line in Coconut source)
                text = _coconut_match_set_name_text  #729 (line in Coconut source)

                _coconut_match_to_0 = skipDecompress(text)  #730 (line in Coconut source)
                _coconut_match_check_3 = False  #730 (line in Coconut source)
                if TYPE_CHECKING:  #730 (line in Coconut source)
                    _coconut_match_set_name_skip = _coconut_sentinel  #730 (line in Coconut source)
                    skip = _coconut_sentinel  #730 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_to_0, Just):  #730 (line in Coconut source)
                    _coconut_match_temp_14 = _coconut_match_fields(_coconut_match_to_0, Just, 'Just', 1)  # type: _coconut_matched_fields  #730 (line in Coconut source)
                    if _coconut_match_temp_14 is not None:  #730 (line in Coconut source)
                        _coconut_match_set_name_skip = _coconut_match_temp_14[0]  #730 (line in Coconut source)
                        _coconut_match_check_3 = True  #730 (line in Coconut source)
                if _coconut_match_check_3:  #730 (line in Coconut source)
                    skip = _coconut_match_set_name_skip  #730 (line in Coconut source)
                if _coconut_match_check_3:  #730 (line in Coconut source)
                    return skip  #731 (line in Coconut source)
                raise ValueError(f"not a valid Skip: {text}")  #732 (line in Coconut source)

        if not _coconut_match_check_4:  #733 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #733 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("skip" in _coconut_match_kwargs)):  #733 (line in Coconut source)
                _coconut_match_temp_16 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("skip")  #733 (line in Coconut source)
                _coconut_match_set_name_skip = _coconut_match_temp_16  #733 (line in Coconut source)
                if not _coconut_match_kwargs:  #733 (line in Coconut source)
                    _coconut_match_check_4 = True  #733 (line in Coconut source)
            if _coconut_match_check_4:  #733 (line in Coconut source)
                skip = _coconut_match_set_name_skip  #733 (line in Coconut source)

                return skip  #733 (line in Coconut source)



        if _coconut_match_check_4 is False:  #726 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def toSkip', _coconut_match_args, _coconut_match_kwargs)  #726 (line in Coconut source)




class _coconut_union_TerminationCriteria(_coconut.union_base):  #736 (line in Coconut source)
    """
    data TerminationCriteria
      = EarlyTermination Confidence TestLimit
      | NoEarlyTermination Confidence TestLimit
      | NoConfidenceTermination TestLimit
    """  #742 (line in Coconut source)
    __slots__ = ()  #736 (line in Coconut source)
    if TYPE_CHECKING:  #736 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[EarlyTermination], _coconut.typing.Type[NoEarlyTermination], _coconut.typing.Type[NoConfidenceTermination]], ...]]'  #736 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_TerminationCriteria]]'  #736 (line in Coconut source)
    else:  #736 (line in Coconut source)
        _coconut_union_variants = ('EarlyTermination', 'NoEarlyTermination', 'NoConfidenceTermination')  #736 (line in Coconut source)
if not TYPE_CHECKING: _coconut_union_TerminationCriteria = _coconut.class_named(_coconut_py_str('TerminationCriteria'))(_coconut_union_TerminationCriteria)  #736 (line in Coconut source)
class EarlyTermination(_coconut_union_TerminationCriteria, _coconut.NamedTuple("EarlyTermination", [("confidence", '_coconut.typing.Optional[int]'), ("tests", 'int')]), _coconut.union_variant):  #743 (line in Coconut source)
    __slots__ = ()  #743 (line in Coconut source)
    _coconut_is_data = True  #743 (line in Coconut source)
    __match_args__ = ('confidence', 'tests')  #743 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #743 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #743 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #743 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #743 (line in Coconut source)
    def __eq__(self, other):  #743 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #743 (line in Coconut source)
    def __hash__(self):  #743 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #743 (line in Coconut source)
    if not TYPE_CHECKING:  #743 (line in Coconut source)
        confidence: _coconut.typing.Optional[int]  #743 (line in Coconut source)
        tests: int  #743 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #743 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #743 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #743 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #743 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #743 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (confidence, tests,) = _coconut.data_field_getters(2)  #743 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #743 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('confidence', 'tests'))  #743 (line in Coconut source)
class NoEarlyTermination(_coconut_union_TerminationCriteria, _coconut.NamedTuple("NoEarlyTermination", [("confidence", '_coconut.typing.Optional[int]'), ("tests", 'int')]), _coconut.union_variant):  #744 (line in Coconut source)
    __slots__ = ()  #744 (line in Coconut source)
    _coconut_is_data = True  #744 (line in Coconut source)
    __match_args__ = ('confidence', 'tests')  #744 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #744 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #744 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #744 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #744 (line in Coconut source)
    def __eq__(self, other):  #744 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #744 (line in Coconut source)
    def __hash__(self):  #744 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #744 (line in Coconut source)
    if not TYPE_CHECKING:  #744 (line in Coconut source)
        confidence: _coconut.typing.Optional[int]  #744 (line in Coconut source)
        tests: int  #744 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #744 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #744 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #744 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #744 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #744 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (confidence, tests,) = _coconut.data_field_getters(2)  #744 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #744 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('confidence', 'tests'))  #744 (line in Coconut source)
class NoConfidenceTermination(_coconut_union_TerminationCriteria, _coconut.NamedTuple("NoConfidenceTermination", [("tests", 'int'), ("confidence", '_coconut.typing.Optional[int]')]), _coconut.union_variant):  #745 (line in Coconut source)
    __slots__ = ()  #745 (line in Coconut source)
    _coconut_is_data = True  #745 (line in Coconut source)
    __match_args__ = ('tests', 'confidence')  #745 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #745 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #745 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #745 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #745 (line in Coconut source)
    def __eq__(self, other):  #745 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #745 (line in Coconut source)
    def __hash__(self):  #745 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #745 (line in Coconut source)
    if not TYPE_CHECKING:  #745 (line in Coconut source)
        tests: int  #745 (line in Coconut source)
        confidence: _coconut.typing.Optional[int]  #745 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #745 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #745 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #745 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #745 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #745 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (tests, confidence,) = _coconut.data_field_getters(2)  #745 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #745 (line in Coconut source)
    def __new__(cls, tests: int, confidence: _coconut.typing.Optional[int]=None):  #745 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (tests, confidence))  #745 (line in Coconut source)
    if not TYPE_CHECKING:  #745 (line in Coconut source)
        _coconut_data_defaults = {1: __new__.__defaults__[0]}  #745 (line in Coconut source)
        _field_defaults = {"confidence": __new__.__defaults__[0]}  #745 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('tests', 'confidence'))  #745 (line in Coconut source)


if TYPE_CHECKING:  #736 (line in Coconut source)
    TerminationCriteria = EarlyTermination | NoEarlyTermination | NoConfidenceTermination  #736 (line in Coconut source)
else:  #736 (line in Coconut source)
    _coconut_union_TerminationCriteria.__union_variants__ = (EarlyTermination, NoEarlyTermination, NoConfidenceTermination)  #736 (line in Coconut source)
    _coconut_union_TerminationCriteria.__union__ = _coconut_union_TerminationCriteria  #736 (line in Coconut source)
    TerminationCriteria = _coconut_union_TerminationCriteria  #736 (line in Coconut source)

class PropertyConfig(_coconut.NamedTuple("PropertyConfig", [("propertyDiscardLimit", 'int'), ("propertyShrinkLimit", 'int'), ("propertyShrinkRetries", 'int'), ("propertyTerminationCriteria", 'TerminationCriteria'), ("propertySkip", '_coconut.typing.Optional[Skip]')])):  #748 (line in Coconut source)
    """
    data PropertyConfig
    """  #757 (line in Coconut source)


    __slots__ = ()  #748 (line in Coconut source)
    _coconut_is_data = True  #748 (line in Coconut source)
    __match_args__ = ('propertyDiscardLimit', 'propertyShrinkLimit', 'propertyShrinkRetries', 'propertyTerminationCriteria', 'propertySkip')  #748 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #748 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #748 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #748 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #748 (line in Coconut source)
    def __eq__(self, other):  #748 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #748 (line in Coconut source)
    def __hash__(self):  #748 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #748 (line in Coconut source)
    if not TYPE_CHECKING:  #748 (line in Coconut source)
        propertyDiscardLimit: int  #748 (line in Coconut source)
        propertyShrinkLimit: int  #748 (line in Coconut source)
        propertyShrinkRetries: int  #748 (line in Coconut source)
        propertyTerminationCriteria: TerminationCriteria  #748 (line in Coconut source)
        propertySkip: _coconut.typing.Optional[Skip]  #748 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #748 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #748 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #748 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #748 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #748 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (propertyDiscardLimit, propertyShrinkLimit, propertyShrinkRetries, propertyTerminationCriteria, propertySkip,) = _coconut.data_field_getters(5)  #748 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #748 (line in Coconut source)
    def __new__(cls,  #748 (line in Coconut source)
        propertyDiscardLimit: int=100,  #749 (line in Coconut source)
        propertyShrinkLimit: int=1000,  #750 (line in Coconut source)
        propertyShrinkRetries: int=0,  #751 (line in Coconut source)
        propertyTerminationCriteria: TerminationCriteria=NoConfidenceTermination(100),  #752 (line in Coconut source)
        propertySkip: _coconut.typing.Optional[Skip]=None):  #753 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (propertyDiscardLimit, propertyShrinkLimit, propertyShrinkRetries, propertyTerminationCriteria, propertySkip))  #748 (line in Coconut source)
    if not TYPE_CHECKING:  #748 (line in Coconut source)
        _coconut_data_defaults = {0: __new__.__defaults__[0], 1: __new__.__defaults__[1], 2: __new__.__defaults__[2], 3: __new__.__defaults__[3], 4: __new__.__defaults__[4]}  #748 (line in Coconut source)
        _field_defaults = {"propertyDiscardLimit": __new__.__defaults__[0], "propertyShrinkLimit": __new__.__defaults__[1], "propertyShrinkRetries": __new__.__defaults__[2], "propertyTerminationCriteria": __new__.__defaults__[3], "propertySkip": __new__.__defaults__[4]}  #748 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('propertyDiscardLimit', 'propertyShrinkLimit', 'propertyShrinkRetries', 'propertyTerminationCriteria', 'propertySkip'))  #748 (line in Coconut source)

class Property(_coconut.NamedTuple("Property", [("propertyConfig", 'PropertyConfig'), ("propertyTest", 'PropertyT[IO, T.Any]')])):  #760 (line in Coconut source)
    """
    data Property = Property {propertyConfig :: PropertyConfig, propertyTest :: PropertyT IO ()}
    """  #763 (line in Coconut source)
    __slots__ = ()  #760 (line in Coconut source)
    _coconut_is_data = True  #760 (line in Coconut source)
    __match_args__ = ('propertyConfig', 'propertyTest')  #760 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #760 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #760 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #760 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #760 (line in Coconut source)
    def __eq__(self, other):  #760 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #760 (line in Coconut source)
    def __hash__(self):  #760 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #760 (line in Coconut source)
    if not TYPE_CHECKING:  #760 (line in Coconut source)
        propertyConfig: PropertyConfig  #760 (line in Coconut source)
        propertyTest: PropertyT[IO, T.Any]  #760 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #760 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #760 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #760 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #760 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (propertyConfig, propertyTest,) = _coconut.data_field_getters(2)  #760 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #760 (line in Coconut source)

    def __repr__(self) -> str:  #764 (line in Coconut source)
        return "<Property>"  #764 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('propertyConfig', 'propertyTest'))  #764 (line in Coconut source)

class Group(_coconut.NamedTuple("Group", [("groupName", 'GroupName'), ("groupProperties", '_coconut.typing.Sequence[(_coconut.typing.Tuple[PropertyName, Property])]')])):  #767 (line in Coconut source)
    """
    data Group = Group {groupName :: GroupName, groupProperties :: [(PropertyName, Property)]}
    """  #770 (line in Coconut source)


    __slots__ = ()  #767 (line in Coconut source)
    _coconut_is_data = True  #767 (line in Coconut source)
    __match_args__ = ('groupName', 'groupProperties')  #767 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #767 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #767 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #767 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #767 (line in Coconut source)
    def __eq__(self, other):  #767 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #767 (line in Coconut source)
    def __hash__(self):  #767 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #767 (line in Coconut source)
    if not TYPE_CHECKING:  #767 (line in Coconut source)
        groupName: GroupName  #767 (line in Coconut source)
        groupProperties: _coconut.typing.Sequence[(_coconut.typing.Tuple[PropertyName, Property])]  #767 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #767 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #767 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #767 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #767 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #767 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (groupName, groupProperties,) = _coconut.data_field_getters(2)  #767 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #767 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('groupName', 'groupProperties'))  #767 (line in Coconut source)

if TYPE_CHECKING:  #773 (line in Coconut source)
    @_coconut.typing.overload  #773 (line in Coconut source)
    @_coconut_tco  #773 (line in Coconut source)
    def property(m: PropertyT[T.Any, T.Any]) -> Property:  #773 (line in Coconut source)
        """
    property :: HasCallStack => PropertyT IO () -> Property
    -- property can decorate a do block (without needing do):
    --  @property
    --  async def prop_reverse():
    --      xs = await forAll(Gen.list(Range.linear(0, 100), Gen.alpha))
    --      return reverse(reverse(xs)) === xs
    """  #773 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #773 (line in Coconut source)
    @_coconut.typing.overload  #773 (line in Coconut source)
    @_coconut_tco  #773 (line in Coconut source)
    def property(m: _coconut.typing.Callable[[], PropertyT[T.Any, T.Any]]) -> Property:  #773 (line in Coconut source)
        """
    property :: HasCallStack => PropertyT IO () -> Property
    -- property can decorate a do block (without needing do):
    --  @property
    --  async def prop_reverse():
    --      xs = await forAll(Gen.list(Range.linear(0, 100), Gen.alpha))
    --      return reverse(reverse(xs)) === xs
    """  #773 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #773 (line in Coconut source)
    @_coconut.typing.overload  #773 (line in Coconut source)
    @_coconut_tco  #773 (line in Coconut source)
    def property(m: _coconut.typing.Callable[[], T.Coroutine[T.Any, T.Any, PropertyT[T.Any, T.Any]]]) -> Property:  #773 (line in Coconut source)
        """
    property :: HasCallStack => PropertyT IO () -> Property
    -- property can decorate a do block (without needing do):
    --  @property
    --  async def prop_reverse():
    --      xs = await forAll(Gen.list(Range.linear(0, 100), Gen.alpha))
    --      return reverse(reverse(xs)) === xs
    """  #773 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #773 (line in Coconut source)
    @_coconut_tco  #773 (line in Coconut source)
    def property(*_coconut_args: _coconut.typing.Any, **_coconut_kwargs: _coconut.typing.Any):  #773 (line in Coconut source)
        """
    property :: HasCallStack => PropertyT IO () -> Property
    -- property can decorate a do block (without needing do):
    --  @property
    --  async def prop_reverse():
    --      xs = await forAll(Gen.list(Range.linear(0, 100), Gen.alpha))
    --      return reverse(reverse(xs)) === xs
    """  #773 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #773 (line in Coconut source)
else:  #773 (line in Coconut source)
    @_coconut_tco  #773 (line in Coconut source)
    @_coconut_match_params(('0 block', '0 m'))  #773 (line in Coconut source)
    def property(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #773 (line in Coconut source)
        """
    property :: HasCallStack => PropertyT IO () -> Property
    -- property can decorate a do block (without needing do):
    --  @property
    --  async def prop_reverse():
    --      xs = await forAll(Gen.list(Range.linear(0, 100), Gen.alpha))
    --      return reverse(reverse(xs)) === xs
    """  #773 (line in Coconut source)

        _coconut_match_check_5 = False  # type: _coconut.bool  #773 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #773 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #773 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #773 (line in Coconut source)
        if not _coconut_match_check_5:  #785 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #785 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("block" in _coconut_match_kwargs)):  #785 (line in Coconut source)
                _coconut_match_temp_17 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("block")  #785 (line in Coconut source)
                _coconut_match_set_name_block = _coconut_match_temp_17  #785 (line in Coconut source)
                if not _coconut_match_kwargs:  #785 (line in Coconut source)
                    _coconut_match_check_5 = True  #785 (line in Coconut source)
            if _coconut_match_check_5:  #785 (line in Coconut source)
                block = _coconut_match_set_name_block  #785 (line in Coconut source)
                if _inspect.iscoroutinefunction(block) or _inspect.isgeneratorfunction(block):  #787 (line in Coconut source)

                    return _coconut_tail_call_of(_of_action)(do(block))  #788 (line in Coconut source)
                else:  #787 (line in Coconut source)
                    _coconut_match_check_5 = False  #785 (line in Coconut source)

        if not _coconut_match_check_5:  #789 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #789 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("m" in _coconut_match_kwargs)):  #789 (line in Coconut source)
                _coconut_match_temp_18 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("m")  #789 (line in Coconut source)
                _coconut_match_set_name_m = _coconut_match_temp_18  #789 (line in Coconut source)
                if not _coconut_match_kwargs:  #789 (line in Coconut source)
                    _coconut_match_check_5 = True  #789 (line in Coconut source)
            if _coconut_match_check_5:  #789 (line in Coconut source)
                m = _coconut_match_set_name_m  #789 (line in Coconut source)
                if callable(m):  #789 (line in Coconut source)

                    return _coconut_tail_call_of(_of_action)(m)  #789 (line in Coconut source)
                else:  #789 (line in Coconut source)
                    _coconut_match_check_5 = False  #789 (line in Coconut source)

        if not _coconut_match_check_5:  #790 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #790 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("m" in _coconut_match_kwargs)):  #790 (line in Coconut source)
                _coconut_match_temp_19 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("m")  #790 (line in Coconut source)
                _coconut_match_set_name_m = _coconut_match_temp_19  #790 (line in Coconut source)
                if not _coconut_match_kwargs:  #790 (line in Coconut source)
                    _coconut_match_check_5 = True  #790 (line in Coconut source)
            if _coconut_match_check_5:  #790 (line in Coconut source)
                m = _coconut_match_set_name_m  #790 (line in Coconut source)

                return _coconut_tail_call_of(_of_action)(const(m))  #790 (line in Coconut source)



        if _coconut_match_check_5 is False:  #773 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def \\property', _coconut_match_args, _coconut_match_kwargs)  #773 (line in Coconut source)




def _of_action(block: _coconut.typing.Callable[[], T.Any]) -> Property:  #793 (line in Coconut source)
    # (called afresh for each test, inside the Try, in case it raises an exception)
    return Property(PropertyConfig(), PropertyT(_P.Try(_program_of(success.__bind__(lambda _: block())))).__bind__(  #795 (line in Coconut source)
        _coconut_lambda_partial(either, lambda err: _fail_at(raisedAt(err), _exception_message(err)), pure)))  #796 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_of_action)  #793 (line in Coconut source)


@_coconut_tco  #800 (line in Coconut source)
def mapConfig(func: _coconut.typing.Callable[[PropertyConfig], PropertyConfig], prop: Property) -> Property:  #800 (line in Coconut source)
    """
    mapConfig :: (PropertyConfig -> PropertyConfig) -> Property -> Property
    """  #803 (line in Coconut source)
    return _coconut_tail_call_of(prop._replace)(propertyConfig=func(prop.propertyConfig))  #804 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(mapConfig)  #800 (line in Coconut source)


@_coconut_tco  #807 (line in Coconut source)
def withTests(n: int, prop: Property) -> Property:  #807 (line in Coconut source)
    """
    withTests :: TestLimit -> Property -> Property
    -- how many tests have to pass (100 by default). Each of these can be a
    --  decorator above property: @withTests$(1000)
    """  #812 (line in Coconut source)
    return _coconut_tail_call_of(_with_criteria)(_coconut.operator.methodcaller("_replace", tests=n), prop)  #813 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(withTests)  #807 (line in Coconut source)


@_coconut_tco  #816 (line in Coconut source)
def _with_criteria(  #816 (line in Coconut source)
    func: _coconut.typing.Callable[[TerminationCriteria], TerminationCriteria],  #817 (line in Coconut source)
    prop: Property  #818 (line in Coconut source)
    ) -> Property:  #819 (line in Coconut source)
    return _coconut_tail_call_of(mapConfig)(  #820 (line in Coconut source)
        lambda config: config._replace(  #821 (line in Coconut source)
            propertyTerminationCriteria=func(config.propertyTerminationCriteria)),  #822 (line in Coconut source)
        prop)  #824 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_with_criteria)  #816 (line in Coconut source)


@_coconut_tco  #828 (line in Coconut source)
def withDiscards(n: int, prop: Property) -> Property:  #828 (line in Coconut source)
    """
    withDiscards :: DiscardLimit -> Property -> Property
    -- how many tests can be discarded before giving up (100 by default)
    """  #832 (line in Coconut source)
    return _coconut_tail_call_of(mapConfig)(_coconut.operator.methodcaller("_replace", propertyDiscardLimit=n), prop)  #833 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(withDiscards)  #828 (line in Coconut source)


@_coconut_tco  #836 (line in Coconut source)
def withShrinks(n: int, prop: Property) -> Property:  #836 (line in Coconut source)
    """
    withShrinks :: ShrinkLimit -> Property -> Property
    -- how many times to shrink before giving up (1000 by default)
    """  #840 (line in Coconut source)
    return _coconut_tail_call_of(mapConfig)(_coconut.operator.methodcaller("_replace", propertyShrinkLimit=n), prop)  #841 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(withShrinks)  #836 (line in Coconut source)


@_coconut_tco  #844 (line in Coconut source)
def withRetries(n: int, prop: Property) -> Property:  #844 (line in Coconut source)
    """
    withRetries :: ShrinkRetries -> Property -> Property
    -- how many times to try a shrink that passes again, for a test that
    --  doesn't always fail
    """  #849 (line in Coconut source)
    return _coconut_tail_call_of(mapConfig)(_coconut.operator.methodcaller("_replace", propertyShrinkRetries=n), prop)  #850 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(withRetries)  #844 (line in Coconut source)


@_coconut_tco  #853 (line in Coconut source)
def withSkip(skip: _coconut.typing.Union[Skip, str], prop: Property) -> Property:  #853 (line in Coconut source)
    """
    withSkip :: Skip -> Property -> Property
    """  #856 (line in Coconut source)
    return _coconut_tail_call_of(mapConfig)(_coconut.operator.methodcaller("_replace", propertySkip=toSkip(skip)), prop)  #857 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(withSkip)  #853 (line in Coconut source)


@_coconut_tco  #860 (line in Coconut source)
def withConfidence(confidence: int, prop: Property) -> Property:  #860 (line in Coconut source)
    """
    withConfidence :: Confidence -> Property -> Property
    -- how sure to be that coverage is met: 10**9 means a one in a billion
    --  chance of being wrong
    """  #865 (line in Coconut source)
    return _coconut_tail_call_of(_with_criteria)(_coconut_partial(_confident, confidence), prop)  #866 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(withConfidence)  #860 (line in Coconut source)


if TYPE_CHECKING:  #869 (line in Coconut source)
    def _confident(confidence: int, criteria: TerminationCriteria) -> TerminationCriteria:  #869 (line in Coconut source)

        if _coconut.isinstance(criteria, EarlyTermination):  #871 (line in Coconut source)
            tests = criteria.tests  #871 (line in Coconut source)
            return EarlyTermination(confidence, tests)  #871 (line in Coconut source)
        return NoEarlyTermination(confidence, criteria.tests)  #872 (line in Coconut source)


else:  #869 (line in Coconut source)
    @_coconut_match_params('0 confidence, criteria', {"confidence": 'int', "criteria": 'TerminationCriteria', "return": 'TerminationCriteria'})  #869 (line in Coconut source)
    def _confident(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #869 (line in Coconut source)

        _coconut_match_check_6 = False  # type: _coconut.bool  #869 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #869 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #869 (line in Coconut source)
        if not _coconut_match_check_6:  #871 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("confidence" not in _coconut_match_kwargs):  #871 (line in Coconut source)
                _coconut_match_set_name_confidence = _coconut_match_args[0]  #871 (line in Coconut source)
                _coconut_match_temp_20 = _coconut_match_args[1]  #871 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_20, EarlyTermination):  #871 (line in Coconut source)
                    _coconut_match_temp_21 = _coconut_match_temp_20 if _coconut_type(_coconut_match_temp_20) is EarlyTermination and _coconut.len(_coconut_match_temp_20) == 2 else _coconut_match_data_fields(_coconut_match_temp_20, EarlyTermination, 'EarlyTermination', 2)  #871 (line in Coconut source)
                    if _coconut_match_temp_21 is not None:  #871 (line in Coconut source)
                        _coconut_match_set_name_tests = _coconut_match_temp_21[1]  #871 (line in Coconut source)
                        if not _coconut_match_kwargs:  #871 (line in Coconut source)
                            _coconut_match_check_6 = True  #871 (line in Coconut source)
            if _coconut_match_check_6:  #871 (line in Coconut source)
                confidence = _coconut_match_set_name_confidence  #871 (line in Coconut source)
                tests = _coconut_match_set_name_tests  #871 (line in Coconut source)

                return EarlyTermination(confidence, tests)  #871 (line in Coconut source)

        if not _coconut_match_check_6:  #872 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("confidence" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("criteria" in _coconut_match_kwargs)):  #872 (line in Coconut source)
                _coconut_match_temp_22 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("confidence")  #872 (line in Coconut source)
                _coconut_match_temp_23 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("criteria")  #872 (line in Coconut source)
                _coconut_match_set_name_confidence = _coconut_match_temp_22  #872 (line in Coconut source)
                _coconut_match_set_name_criteria = _coconut_match_temp_23  #872 (line in Coconut source)
                if not _coconut_match_kwargs:  #872 (line in Coconut source)
                    _coconut_match_check_6 = True  #872 (line in Coconut source)
            if _coconut_match_check_6:  #872 (line in Coconut source)
                confidence = _coconut_match_set_name_confidence  #872 (line in Coconut source)
                criteria = _coconut_match_set_name_criteria  #872 (line in Coconut source)

                return NoEarlyTermination(confidence, criteria.tests)  #872 (line in Coconut source)



        if _coconut_match_check_6 is False:  #869 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _confident', _coconut_match_args, _coconut_match_kwargs)  #869 (line in Coconut source)




@_coconut_tco  #875 (line in Coconut source)
def verifiedTermination(prop: Property) -> Property:  #875 (line in Coconut source)
    """
    verifiedTermination :: Property -> Property
    -- runs until it's sure whether the coverage is met, and no longer
    """  #879 (line in Coconut source)
    return _coconut_tail_call_of(_with_criteria)(  #880 (line in Coconut source)
        lambda criteria: EarlyTermination(criteria.confidence or 10**9, criteria.tests), prop)  #881 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(verifiedTermination)  #875 (line in Coconut source)


__all__ = [  #885 (line in Coconut source)
    "Label",  #886 (line in Coconut source)
    "Log",  #887 (line in Coconut source)
    "Diff",  #888 (line in Coconut source)
    "Failure",  #889 (line in Coconut source)
    "PropertyT",  #890 (line in Coconut source)
    "TestT",  #891 (line in Coconut source)
    "asPropertyT",  #892 (line in Coconut source)
    "test",  #893 (line in Coconut source)
    "failWith",  #894 (line in Coconut source)
    "failure",  #895 (line in Coconut source)
    "success",  #896 (line in Coconut source)
    "failException",  #897 (line in Coconut source)
    "failDiff",  #898 (line in Coconut source)
    "assert_",  #899 (line in Coconut source)
    "diff",  #900 (line in Coconut source)
    "eval",  #901 (line in Coconut source)
    "evalNF",  #902 (line in Coconut source)
    "evalM",  #903 (line in Coconut source)
    "evalIO",  #904 (line in Coconut source)
    "evalEither",  #905 (line in Coconut source)
    "evalEitherM",  #906 (line in Coconut source)
    "evalExceptT",  #907 (line in Coconut source)
    "evalMaybe",  #908 (line in Coconut source)
    "evalMaybeM",  #909 (line in Coconut source)
    "annotate",  #910 (line in Coconut source)
    "annotateShow",  #911 (line in Coconut source)
    "footnote",  #912 (line in Coconut source)
    "footnoteShow",  #913 (line in Coconut source)
    "forAllWith",  #914 (line in Coconut source)
    "forAll",  #915 (line in Coconut source)
    "forAllT",  #916 (line in Coconut source)
    "forAllWithT",  #917 (line in Coconut source)
    "discard",  #918 (line in Coconut source)
    "cover",  #919 (line in Coconut source)
    "classify",  #920 (line in Coconut source)
    "label",  #921 (line in Coconut source)
    "collect",  #922 (line in Coconut source)
    "journalCoverage",  #923 (line in Coconut source)
    "combineCoverage",  #924 (line in Coconut source)
    "coverPercentage",  #925 (line in Coconut source)
    "labelCovered",  #926 (line in Coconut source)
    "coverageFailures",  #927 (line in Coconut source)
    "coverageSuccess",  #928 (line in Coconut source)
    "confidenceSuccess",  #929 (line in Coconut source)
    "confidenceFailure",  #930 (line in Coconut source)
    "wilsonBounds",  #931 (line in Coconut source)
    "Skip",  #932 (line in Coconut source)
    "skipCompress",  #933 (line in Coconut source)
    "shrinkPathCompress",  #934 (line in Coconut source)
    "skipDecompress",  #935 (line in Coconut source)
    "shrinkPathDecompress",  #936 (line in Coconut source)
    "toSkip",  #937 (line in Coconut source)
    "TerminationCriteria",  #938 (line in Coconut source)
    "PropertyConfig",  #939 (line in Coconut source)
    "Property",  #940 (line in Coconut source)
    "Group",  #941 (line in Coconut source)
    "property",  #942 (line in Coconut source)
    "mapConfig",  #943 (line in Coconut source)
    "withTests",  #944 (line in Coconut source)
    "withDiscards",  #945 (line in Coconut source)
    "withShrinks",  #946 (line in Coconut source)
    "withRetries",  #947 (line in Coconut source)
    "withSkip",  #948 (line in Coconut source)
    "withConfidence",  #949 (line in Coconut source)
    "verifiedTermination",  #950 (line in Coconut source)
    "Annotation",  #951 (line in Coconut source)
    "Footnote",  #952 (line in Coconut source)
    "Labelled",  #953 (line in Coconut source)
    "SkipNothing",  #954 (line in Coconut source)
    "SkipToTest",  #955 (line in Coconut source)
    "SkipToShrink",  #956 (line in Coconut source)
    "EarlyTermination",  #957 (line in Coconut source)
    "NoEarlyTermination",  #958 (line in Coconut source)
    "NoConfidenceTermination",  #959 (line in Coconut source)
    "PropertyName",  #960 (line in Coconut source)
    "GroupName",  #961 (line in Coconut source)
    "LabelName",  #962 (line in Coconut source)
    "CoverPercentage",  #963 (line in Coconut source)
    "Coverage",  #964 (line in Coconut source)
    "Test", "_coconut_op_U3d_U3d_U3d", "_coconut_op_U2f_U3d_U3d"]  #965 (line in Coconut source)
