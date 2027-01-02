#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x14f5b4cb

# Compiled with Coconut version 3.4.0-post_dev144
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
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #42 (line in Coconut source)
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
    Log: _coconut.typing.TypeAlias = Annotation | Footnote | Labelled  #56 (line in Coconut source)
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
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #89 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (program,) = _coconut.data_field_getters(1)  #89 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #89 (line in Coconut source)
        __reduce_ex__ = _coconut.object.__reduce_ex__  #89 (line in Coconut source)
        __reversed__ = _coconut.data_reversed  #89 (line in Coconut source)
        __iter_getitem__ = None  #89 (line in Coconut source)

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


    def __alt__(self, other: PropertyT[_coconut_typevar_M_0, _coconut_typevar_B_3]) -> PropertyT[_coconut_typevar_M_0, _coconut.Union[_coconut_typevar_A_1, _coconut_typevar_B_3]]:  #111 (line in Coconut source)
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
        if (isinstance)(state, Node) and not (isinstance)(state.value, _P.Halted):  #128 (line in Coconut source)
            return _coconut_tail_call_of(Just)(state.value)  #127 (line in Coconut source)
        return nothing  #129 (line in Coconut source)


    def __hoist__(self, nat: _coconut.typing.Callable[[T.Any], T.Any]) -> PropertyT:  #132 (line in Coconut source)
        return PropertyT(  #132 (line in Coconut source)
            _hoisted(nat, self.program))  #133 (line in Coconut source)


    @_coconut_tco  #136 (line in Coconut source)
    def __within__(self, example: T.Any) -> T.Any:  #136 (line in Coconut source)
        return _coconut_tail_call_of(_within)(self, example)  #136 (line in Coconut source)


    def __repr__(self) -> str:  #138 (line in Coconut source)
        return "<PropertyT>"  #138 (line in Coconut source)


    # (TestT is PropertyT without the generators, but nothing depends on that here)

    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('program',))  #138 (line in Coconut source)

TestT = PropertyT  #142 (line in Coconut source)

#: type Test = TestT Identity
_coconut_typevar_A_2 = _coconut.typing.TypeVar("_coconut_typevar_A_2", infer_variance=True)  #145 (line in Coconut source)
if TYPE_CHECKING:  #145 (line in Coconut source)
    Test = _coconut.TypeAliasType("Test", 'PropertyT[T.Any, _coconut_typevar_A_2]', type_params=(_coconut_typevar_A_2,))  # type: _coconut.typing.TypeAlias  #145 (line in Coconut source)
else:  #145 (line in Coconut source)
    Test = _coconut_type_alias('Test', 'PropertyT[T.Any, _coconut_typevar_A_2]', _coconut.globals(), None, None, (_coconut_typevar_A_2,))  #145 (line in Coconut source)



_nullProperty: PropertyT = PropertyT(_P.Pure(None))  #148 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #148 (line in Coconut source)


_coconut_typevar_M_1 = _coconut.typing.TypeVar("_coconut_typevar_M_1", infer_variance=True)  #151 (line in Coconut source)
_coconut_typevar_A_3 = _coconut.typing.TypeVar("_coconut_typevar_A_3", infer_variance=True)  #151 (line in Coconut source)

@_coconut_tco  #155 (line in Coconut source)
def asPropertyT(m: PropertyT[_coconut_typevar_M_1, _coconut_typevar_A_3]) -> PropertyT[_coconut_typevar_M_1, _coconut_typevar_A_3]:  #151 (line in Coconut source)
    """
    asPropertyT :: PropertyT m a -> PropertyT m a
    -- resolves placeholders like pure(x) and lift(m) to PropertyT
    """  #155 (line in Coconut source)
    if (isinstance)(m, GenT):  #156 (line in Coconut source)
        raise TypeError(  #157 (line in Coconut source)
            "a generator can't be used as an action of a property; use forAll to draw from it")  #158 (line in Coconut source)
    if (isinstance)(m, IO):  #160 (line in Coconut source)
        raise TypeError(  #161 (line in Coconut source)
            "an IO action can't be used as an action of a property; use evalIO to run it")  #162 (line in Coconut source)
    return _coconut_tail_call_of((asActionOf))(m, _nullProperty)  #164 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(asPropertyT)  #151 (line in Coconut source)


def _program_of(m: T.Any) -> _P.Program:  #167 (line in Coconut source)
    return asPropertyT(m).program  #167 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_program_of)  #167 (line in Coconut source)


_coconut_typevar_M_2 = _coconut.typing.TypeVar("_coconut_typevar_M_2", infer_variance=True)  #170 (line in Coconut source)
_coconut_typevar_A_4 = _coconut.typing.TypeVar("_coconut_typevar_A_4", infer_variance=True)  #170 (line in Coconut source)

def test(m: PropertyT[_coconut_typevar_M_2, _coconut_typevar_A_4]) -> PropertyT[_coconut_typevar_M_2, _coconut_typevar_A_4]:  #170 (line in Coconut source)
    """
    test :: Monad m => TestT m a -> PropertyT m a
    -- (there's no difference between them here)
    """  #174 (line in Coconut source)
    return m  #175 (line in Coconut source)


# Failing:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test)  #170 (line in Coconut source)


def _fail_at(  #181 (line in Coconut source)
    location: _coconut.typing.Optional[Span],  #182 (line in Coconut source)
    msg: str,  #183 (line in Coconut source)
    difference: _coconut.typing.Optional[Diff]=None  #184 (line in Coconut source)
    ) -> PropertyT[T.Any, T.Any]:  #185 (line in Coconut source)
    return PropertyT(_P.Fail(Failure(location, msg, difference)))  #186 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_fail_at)  #181 (line in Coconut source)


@_coconut_tco  #189 (line in Coconut source)
def failWith(difference: _coconut.typing.Optional[Diff], msg: str) -> PropertyT[T.Any, T.Any]:  #189 (line in Coconut source)
    """
    failWith :: (MonadTest m, HasCallStack) => Maybe Diff -> String -> m a
    """  #192 (line in Coconut source)
    site = getCaller()  #193 (line in Coconut source)
    return _coconut_tail_call_of(_fail_at)(site, msg, difference)  #194 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(failWith)  #189 (line in Coconut source)


@_coconut_tco  #197 (line in Coconut source)
def failure() -> PropertyT[T.Any, T.Any]:  #197 (line in Coconut source)
    """
    failure :: (MonadTest m, HasCallStack) => m a
    -- (a function, so that it can tell where it was called)
    """  #201 (line in Coconut source)
    site = getCaller()  #202 (line in Coconut source)
    return _coconut_tail_call_of(_fail_at)(site, "")  #203 (line in Coconut source)


#: success :: MonadTest m => m ()
if not TYPE_CHECKING: _coconut_lazy_annotate_def(failure)  #197 (line in Coconut source)


success: PropertyT[T.Any, Unit] = PropertyT(_P.Pure(()))  #207 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #207 (line in Coconut source)


def _exception_message(err: BaseException, *headers: str) -> str:  #210 (line in Coconut source)
    return "\n".join([  #211 (line in Coconut source)
            *headers,  #213 (line in Coconut source)
            f"━━━ Exception ({type(err).__name__}) ━━━",  #214 (line in Coconut source)
            displayException(err).rstrip()])  #215 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_exception_message)  #210 (line in Coconut source)


@_coconut_tco  #220 (line in Coconut source)
def failException(err: BaseException) -> PropertyT[T.Any, T.Any]:  #220 (line in Coconut source)
    """
    failException :: (MonadTest m, HasCallStack) => SomeException -> m a
    """  #223 (line in Coconut source)
    site = getCaller()  #224 (line in Coconut source)
    return _coconut_tail_call_of(_fail_at)(site, _exception_message(err))  #225 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(failException)  #220 (line in Coconut source)


@_coconut_tco  #228 (line in Coconut source)
def failDiff(x: T.Any, y: T.Any) -> PropertyT[T.Any, T.Any]:  #228 (line in Coconut source)
    """
    failDiff :: (MonadTest m, Show a, Show b, HasCallStack) => a -> b -> m ()
    -- fails with the difference between the values
    """  #232 (line in Coconut source)
    site = getCaller()  #233 (line in Coconut source)
    return _coconut_tail_call_of(_fail_diff)(site, x, y)  #234 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(failDiff)  #228 (line in Coconut source)


@_coconut_tco  #237 (line in Coconut source)
def _fail_diff(site: _coconut.typing.Optional[Span], x: T.Any, y: T.Any) -> PropertyT[T.Any, T.Any]:  #237 (line in Coconut source)
    _coconut_where_found_0 = diffOf(x, y)  #241 (line in Coconut source)


    if (isinstance)(_coconut_where_found_0, Just):  #238 (line in Coconut source)
        return _coconut_tail_call_of(_fail_at)(site, "", _diff_of(_coconut_where_found_0.x))  #238 (line in Coconut source)
    return _coconut_tail_call_of(_fail_at)(site, "\n".join([  #238 (line in Coconut source)
        "Failed", "━━ lhs ━━", showPretty(x), "━━ rhs ━━", showPretty(y)]))  #239 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_fail_diff)  #237 (line in Coconut source)


if TYPE_CHECKING:  #244 (line in Coconut source)
    def _diff_of(found: ValueDiff) -> Diff:  #244 (line in Coconut source)

        _coconut_case_fields_0 = _coconut_match_fields(None, ValueSame, 'ValueSame', 1)  # type: _coconut_matched_fields  #246 (line in Coconut source)
        if _coconut.isinstance(found, ValueSame):  #246 (line in Coconut source)
            _coconut_case_found_0 = found  #246 (line in Coconut source)
            return Diff(  #246 (line in Coconut source)
                "━━━ Failed (", "", "no differences", "", ") ━━━", _coconut_case_found_0)  #247 (line in Coconut source)
        return Diff("━━━ Failed (", "- lhs", ") (", "+ rhs", ") ━━━", found)  #249 (line in Coconut source)


# Checking:


else:  #244 (line in Coconut source)
    @_coconut_match_params('0 found', {"found": 'ValueDiff', "return": 'Diff'})  #244 (line in Coconut source)
    def _diff_of(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #244 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #244 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #244 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #244 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #244 (line in Coconut source)
        if not _coconut_match_check_0:  #246 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #246 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("found" in _coconut_match_kwargs)):  #246 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("found")  #246 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_0, ValueSame if TYPE_CHECKING or _coconut_type(ValueSame) is _coconut_type else _coconut_checkable(ValueSame)):  #246 (line in Coconut source)
                    _coconut_match_set_name_found = _coconut_match_temp_0  #246 (line in Coconut source)
                    _coconut_match_temp_1 = _coconut_match_fields(_coconut_match_temp_0, ValueSame, 'ValueSame', 1)  # type: _coconut_matched_fields  #246 (line in Coconut source)
                    if _coconut_match_temp_1 is not None:  #246 (line in Coconut source)
                        if not _coconut_match_kwargs:  #246 (line in Coconut source)
                            _coconut_match_check_0 = True  #246 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_1 is None:  #246 (line in Coconut source)
                        _coconut_match_check_0 = None  #246 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_0, ValueSame, 'ValueSame', 1, ())  #246 (line in Coconut source)
            if _coconut_match_check_0:  #246 (line in Coconut source)
                found = _coconut_match_set_name_found  #246 (line in Coconut source)

                return Diff(  #246 (line in Coconut source)
                    "━━━ Failed (", "", "no differences", "", ") ━━━", found)  #247 (line in Coconut source)

        if not _coconut_match_check_0:  #249 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #249 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("found" in _coconut_match_kwargs)):  #249 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("found")  #249 (line in Coconut source)
                _coconut_match_set_name_found = _coconut_match_temp_2  #249 (line in Coconut source)
                if not _coconut_match_kwargs:  #249 (line in Coconut source)
                    _coconut_match_check_0 = True  #249 (line in Coconut source)
            if _coconut_match_check_0:  #249 (line in Coconut source)
                found = _coconut_match_set_name_found  #249 (line in Coconut source)

                return Diff("━━━ Failed (", "- lhs", ") (", "+ rhs", ") ━━━", found)  #249 (line in Coconut source)






        if not _coconut_match_check_0:  #244 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _diff_of', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_0 is None and _coconut_match_left_out_0)  #244 (line in Coconut source)




@_coconut_tco  #255 (line in Coconut source)
def assert_(cond: bool) -> PropertyT[T.Any, Unit]:  #255 (line in Coconut source)
    """
    assert :: (MonadTest m, HasCallStack) => Bool -> m ()
    """  #258 (line in Coconut source)
    site = getCaller()  #259 (line in Coconut source)
    if cond:  #260 (line in Coconut source)
        return success  #260 (line in Coconut source)
    return _coconut_tail_call_of(_fail_at)(site, "")  #260 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(assert_)  #255 (line in Coconut source)


_coconut_typevar_A_5 = _coconut.typing.TypeVar("_coconut_typevar_A_5", infer_variance=True)  #263 (line in Coconut source)
_coconut_typevar_B_4 = _coconut.typing.TypeVar("_coconut_typevar_B_4", infer_variance=True)  #263 (line in Coconut source)

@_coconut_tco  #268 (line in Coconut source)
def diff(x: _coconut_typevar_A_5, op: _coconut.typing.Callable[[_coconut_typevar_A_5, _coconut_typevar_B_4], bool], y: _coconut_typevar_B_4) -> PropertyT[T.Any, Unit]:  #263 (line in Coconut source)
    """
    diff :: (MonadTest m, Show a, Show b, HasCallStack) => a -> (a -> b -> Bool) -> b -> m ()
    -- fails with the difference between x and y unless op(x, y):
    --  diff(len(xs), (<), 100)
    """  #268 (line in Coconut source)
    site = getCaller()  #269 (line in Coconut source)
    if op(x, y):  #270 (line in Coconut source)
        return success  #270 (line in Coconut source)
    return _coconut_tail_call_of(_fail_diff)(site, x, y)  #270 (line in Coconut source)




if not TYPE_CHECKING: _coconut_lazy_annotate_def(diff)  #263 (line in Coconut source)


@_coconut_tco  #277 (line in Coconut source)
def _coconut_op_U3d_U3d_U3d(x, y) -> PropertyT[T.Any, Unit]:  #277 (line in Coconut source)
    """
    (===) :: (MonadTest m, Eq a, Show a, HasCallStack) => a -> a -> m ()
    -- fails unless x and y are equal, with the difference between them
    """  #281 (line in Coconut source)
    site = getCaller()  #282 (line in Coconut source)
    if x == y:  #283 (line in Coconut source)
        return success  #283 (line in Coconut source)
    return _coconut_tail_call_of(_fail_diff)(site, x, y)  #283 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_op_U3d_U3d_U3d)  #277 (line in Coconut source)


@_coconut_tco  #286 (line in Coconut source)
def _coconut_op_U2f_U3d_U3d(x, y) -> PropertyT[T.Any, Unit]:  #286 (line in Coconut source)
    """
    (/==) :: (MonadTest m, Eq a, Show a, HasCallStack) => a -> a -> m ()
    -- fails if x and y are equal
    """  #290 (line in Coconut source)
    site = getCaller()  #291 (line in Coconut source)
    if x != y:  #292 (line in Coconut source)
        return success  #292 (line in Coconut source)
    return _coconut_tail_call_of(_fail_diff)(site, x, y)  #292 (line in Coconut source)


# Running things that might raise exceptions, to say where:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_op_U2f_U3d_U3d)  #286 (line in Coconut source)


_coconut_typevar_A_6 = _coconut.typing.TypeVar("_coconut_typevar_A_6", infer_variance=True)  #298 (line in Coconut source)

@_coconut_tco  #303 (line in Coconut source)
def eval(thunk: _coconut.typing.Callable[[], _coconut_typevar_A_6]) -> PropertyT[T.Any, _coconut_typevar_A_6]:  #298 (line in Coconut source)
    """
    eval :: (MonadTest m, HasCallStack) => a -> m a
    -- fails if calling thunk raises an exception (Python is strict, so it
    --  has to be a function)
    """  #303 (line in Coconut source)
    site = getCaller()  #304 (line in Coconut source)
    return _coconut_tail_call_of(_evaluated)(site, (), thunk)  #305 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(eval)  #298 (line in Coconut source)


_coconut_typevar_A_7 = _coconut.typing.TypeVar("_coconut_typevar_A_7", infer_variance=True)  #308 (line in Coconut source)

@_coconut_tco  #312 (line in Coconut source)
def evalNF(thunk: _coconut.typing.Callable[[], _coconut_typevar_A_7]) -> PropertyT[T.Any, _coconut_typevar_A_7]:  #308 (line in Coconut source)
    """
    evalNF :: (MonadTest m, NFData a, HasCallStack) => a -> m a
    -- eval, which evaluates the lazy parts of what thunk gives too
    """  #312 (line in Coconut source)
    site = getCaller()  #313 (line in Coconut source)
    return _coconut_tail_call_of(_evaluated)(  #314 (line in Coconut source)
        site,  #315 (line in Coconut source)
        ("━━━ Value could not be evaluated to normal form ━━━",),  #316 (line in Coconut source)
        lambda: ident(thunk(), side_effect=rnf))  #317 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(evalNF)  #308 (line in Coconut source)


@_coconut_tco  #321 (line in Coconut source)
def _evaluated(  #321 (line in Coconut source)
    site: _coconut.typing.Optional[Span],  #322 (line in Coconut source)
    headers: T.Tuple[str, ...],  #323 (line in Coconut source)
    thunk: _coconut.typing.Callable[[], T.Any]  #324 (line in Coconut source)
    ) -> PropertyT[T.Any, T.Any]:  #325 (line in Coconut source)
    return _coconut_tail_call_of(PropertyT(_P.Try(_P.Map(_P.Pure(()), lambda _: thunk()))).__bind__)(_coconut_lambda_partial(  #326 (line in Coconut source)
        either, lambda err: _fail_at(site, _exception_message(err, *headers)), pure))  #327 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_evaluated)  #321 (line in Coconut source)


@_coconut_tco  #331 (line in Coconut source)
def evalM(m: T.Any) -> T.Any:  #331 (line in Coconut source)
    """
    evalM :: (MonadTest m, MonadCatch m, HasCallStack) => m a -> m a
    -- fails if m raises an exception
    """  #335 (line in Coconut source)
    site = getCaller()  #336 (line in Coconut source)
    return _coconut_tail_call_of((bind))(_tried(m), _coconut_lambda_partial(either, lambda err: _fail_at(site, _exception_message(err)), pure))  #337 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(evalM)  #331 (line in Coconut source)


if TYPE_CHECKING:  #340 (line in Coconut source)
    @_coconut_tco  #340 (line in Coconut source)
    def _tried(m: T.Any) -> T.Any:  #340 (line in Coconut source)
        """try, which keeps what was logged before an exception if it's a property."""  #340 (line in Coconut source)

        if _coconut.isinstance(m, PropertyT):  #343 (line in Coconut source)
            _coconut_case_m_0 = m  #343 (line in Coconut source)
            return PropertyT(_P.Try(_coconut_case_m_0.program))  #343 (line in Coconut source)
        return try_(m)  #344 (line in Coconut source)


else:  #340 (line in Coconut source)
    @_coconut_tco  #340 (line in Coconut source)
    @_coconut_match_params('0 m', {"m": 'T.Any', "return": 'T.Any'})  #340 (line in Coconut source)
    def _tried(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #340 (line in Coconut source)
        """try, which keeps what was logged before an exception if it's a property."""  #340 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #340 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #340 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #340 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #340 (line in Coconut source)
        if not _coconut_match_check_1:  #343 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #343 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("m" in _coconut_match_kwargs)):  #343 (line in Coconut source)
                _coconut_match_temp_3 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("m")  #343 (line in Coconut source)
                if (_coconut.isinstance)(_coconut_match_temp_3, PropertyT):  #343 (line in Coconut source)
                    _coconut_match_set_name_m = _coconut_match_temp_3  #343 (line in Coconut source)
                    if not _coconut_match_kwargs:  #343 (line in Coconut source)
                        _coconut_match_check_1 = True  #343 (line in Coconut source)
            if _coconut_match_check_1:  #343 (line in Coconut source)
                m = _coconut_match_set_name_m  #343 (line in Coconut source)

                return PropertyT(_P.Try(m.program))  #343 (line in Coconut source)

        if not _coconut_match_check_1:  #344 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #344 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("m" in _coconut_match_kwargs)):  #344 (line in Coconut source)
                _coconut_match_temp_4 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("m")  #344 (line in Coconut source)
                _coconut_match_set_name_m = _coconut_match_temp_4  #344 (line in Coconut source)
                if not _coconut_match_kwargs:  #344 (line in Coconut source)
                    _coconut_match_check_1 = True  #344 (line in Coconut source)
            if _coconut_match_check_1:  #344 (line in Coconut source)
                m = _coconut_match_set_name_m  #344 (line in Coconut source)

                return _coconut_tail_call_of(try_)(m)  #344 (line in Coconut source)



        if _coconut_match_check_1 is False:  #340 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _tried', _coconut_match_args, _coconut_match_kwargs)  #340 (line in Coconut source)




_coconut_typevar_A_8 = _coconut.typing.TypeVar("_coconut_typevar_A_8", infer_variance=True)  #347 (line in Coconut source)

@_coconut_tco  #351 (line in Coconut source)
def evalIO(io: IO[_coconut_typevar_A_8]) -> PropertyT[T.Any, _coconut_typevar_A_8]:  #347 (line in Coconut source)
    """
    evalIO :: (MonadTest m, MonadIO m, HasCallStack) => IO a -> m a
    -- runs io, and fails if it raises an exception
    """  #351 (line in Coconut source)
    site = getCaller()  #352 (line in Coconut source)
    return _coconut_tail_call_of(PropertyT(_P.Try(_P.Lift(liftIO(io)))).__bind__)(_coconut_lambda_partial(  #353 (line in Coconut source)
        either, lambda err: _fail_at(site, _exception_message(err)), pure))  #354 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(evalIO)  #347 (line in Coconut source)


@_coconut_tco  #358 (line in Coconut source)
def _right(site: _coconut.typing.Optional[Span], x: Either[T.Any, T.Any]) -> PropertyT[T.Any, T.Any]:  #358 (line in Coconut source)
    return _coconut_tail_call_of(either)(lambda err: _fail_at(site, showPretty(err)), PropertyT.__pure__, x)  #359 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_right)  #358 (line in Coconut source)


_coconut_typevar_A_9 = _coconut.typing.TypeVar("_coconut_typevar_A_9", infer_variance=True)  #362 (line in Coconut source)

@_coconut_tco  #366 (line in Coconut source)
def evalEither(x: Either[T.Any, _coconut_typevar_A_9]) -> PropertyT[T.Any, _coconut_typevar_A_9]:  #362 (line in Coconut source)
    """
    evalEither :: (MonadTest m, Show x, HasCallStack) => Either x a -> m a
    -- fails for a Left
    """  #366 (line in Coconut source)
    site = getCaller()  #367 (line in Coconut source)
    return _coconut_tail_call_of(_right)(site, x)  #368 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(evalEither)  #362 (line in Coconut source)


@_coconut_tco  #371 (line in Coconut source)
def evalEitherM(m: T.Any) -> T.Any:  #371 (line in Coconut source)
    """
    evalEitherM :: (MonadTest m, Show x, MonadCatch m, HasCallStack) => m (Either x a) -> m a
    """  #374 (line in Coconut source)
    site = getCaller()  #375 (line in Coconut source)
    return _coconut_tail_call_of((bind))(_tried(m), _coconut_lambda_partial(either,  #376 (line in Coconut source)
        lambda err: _fail_at(site, _exception_message(err)), lambda x: _right(site, x)))  #377 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(evalEitherM)  #371 (line in Coconut source)


@_coconut_tco  #381 (line in Coconut source)
def evalExceptT(m: T.Any) -> T.Any:  #381 (line in Coconut source)
    """
    evalExceptT :: (MonadTest m, Show x, HasCallStack) => ExceptT x m a -> m a
    """  #384 (line in Coconut source)
    site = getCaller()  #385 (line in Coconut source)
    return _coconut_tail_call_of((bind))(runExceptT(m), (lambda x: _right(site, x)))  #386 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(evalExceptT)  #381 (line in Coconut source)


@_coconut_tco  #389 (line in Coconut source)
def _present(site: _coconut.typing.Optional[Span], x: Maybe[T.Any]) -> PropertyT[T.Any, T.Any]:  #389 (line in Coconut source)
    if (isinstance)(x, Just):  #391 (line in Coconut source)
        return _coconut_tail_call_of(PropertyT.__pure__)(x.x)  #390 (line in Coconut source)
    return _coconut_tail_call_of(_fail_at)(site, "the value was Nothing")  #392 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_present)  #389 (line in Coconut source)


_coconut_typevar_A_10 = _coconut.typing.TypeVar("_coconut_typevar_A_10", infer_variance=True)  #396 (line in Coconut source)

@_coconut_tco  #400 (line in Coconut source)
def evalMaybe(x: Maybe[_coconut_typevar_A_10]) -> PropertyT[T.Any, _coconut_typevar_A_10]:  #396 (line in Coconut source)
    """
    evalMaybe :: (MonadTest m, Show a, HasCallStack) => Maybe a -> m a
    -- fails for Nothing
    """  #400 (line in Coconut source)
    site = getCaller()  #401 (line in Coconut source)
    return _coconut_tail_call_of(_present)(site, x)  #402 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(evalMaybe)  #396 (line in Coconut source)


@_coconut_tco  #405 (line in Coconut source)
def evalMaybeM(m: T.Any) -> T.Any:  #405 (line in Coconut source)
    """
    evalMaybeM :: (MonadTest m, Show a, MonadCatch m, HasCallStack) => m (Maybe a) -> m a
    """  #408 (line in Coconut source)
    site = getCaller()  #409 (line in Coconut source)
    return _coconut_tail_call_of((bind))(_tried(m), _coconut_lambda_partial(either,  #410 (line in Coconut source)
        lambda err: _fail_at(site, _exception_message(err)), lambda x: _present(site, x)))  #411 (line in Coconut source)


# Notes, which are shown if the test fails:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(evalMaybeM)  #405 (line in Coconut source)


def _log(entry: Log) -> PropertyT[T.Any, Unit]:  #418 (line in Coconut source)
    return PropertyT(_P.Log(entry))  #418 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_log)  #418 (line in Coconut source)


@_coconut_tco  #421 (line in Coconut source)
def annotate(note: str) -> PropertyT[T.Any, Unit]:  #421 (line in Coconut source)
    """
    annotate :: (MonadTest m, HasCallStack) => String -> m ()
    -- shows note under this line of the source
    """  #425 (line in Coconut source)
    site = getCaller()  #426 (line in Coconut source)
    return _coconut_tail_call_of(_log)(Annotation(site, const(note)))  #427 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(annotate)  #421 (line in Coconut source)


@_coconut_tco  #430 (line in Coconut source)
def annotateShow(x: T.Any) -> PropertyT[T.Any, Unit]:  #430 (line in Coconut source)
    """
    annotateShow :: (MonadTest m, Show a, HasCallStack) => a -> m ()
    """  #433 (line in Coconut source)
    site = getCaller()  #434 (line in Coconut source)
    return _coconut_tail_call_of(_log)(Annotation(site, _coconut_partial(prettyShown, show(x))))  #435 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(annotateShow)  #430 (line in Coconut source)


@_coconut_tco  #438 (line in Coconut source)
def footnote(note: str) -> PropertyT[T.Any, Unit]:  #438 (line in Coconut source)
    """
    footnote :: MonadTest m => String -> m ()
    -- shows note after the source
    """  #442 (line in Coconut source)
    return _coconut_tail_call_of(_log)(Footnote(const(note)))  #443 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(footnote)  #438 (line in Coconut source)


@_coconut_tco  #446 (line in Coconut source)
def footnoteShow(x: T.Any) -> PropertyT[T.Any, Unit]:  #446 (line in Coconut source)
    """
    footnoteShow :: (MonadTest m, Show a) => a -> m ()
    """  #449 (line in Coconut source)
    return _coconut_tail_call_of(_log)(Footnote(_coconut_partial(prettyShown, show(x))))  #450 (line in Coconut source)


# Generating:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(footnoteShow)  #446 (line in Coconut source)


_coconut_typevar_A_11 = _coconut.typing.TypeVar("_coconut_typevar_A_11", infer_variance=True)  #456 (line in Coconut source)

@_coconut_tco  #460 (line in Coconut source)
def forAllWith(render: _coconut.typing.Callable[[_coconut_typevar_A_11], str], g: GenT[T.Any, _coconut_typevar_A_11]) -> PropertyT[T.Any, _coconut_typevar_A_11]:  #456 (line in Coconut source)
    """
    forAllWith :: (Monad m, HasCallStack) => (a -> String) -> Gen a -> PropertyT m a
    -- forAll, for a value that show doesn't work for
    """  #460 (line in Coconut source)
    site = getCaller()  #461 (line in Coconut source)
    return _coconut_tail_call_of(_drawn)(site, lambda x: const(render(x)), g)  #462 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(forAllWith)  #456 (line in Coconut source)


class ShownLater():  #465 (line in Coconut source)
    """Something that's slow to show and never changes, so forAll only shows it if it's needed."""  #466 (line in Coconut source)


def _shown(x: T.Any) -> _coconut.typing.Callable[[], str]:  #469 (line in Coconut source)
    # (other values are shown right away, in case they're changed later, though they're only laid out if needed)
    return (_coconut_implicit_lambda(lambda _=None: prettyShown(show(x)))) if (_coconut.isinstance)(x, ShownLater) else _coconut_partial(prettyShown, show(x))  #471 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_shown)  #469 (line in Coconut source)


_coconut_typevar_A_12 = _coconut.typing.TypeVar("_coconut_typevar_A_12", infer_variance=True)  #474 (line in Coconut source)

@_coconut_tco  #478 (line in Coconut source)
def forAll(g: GenT[T.Any, _coconut_typevar_A_12]) -> PropertyT[T.Any, _coconut_typevar_A_12]:  #474 (line in Coconut source)
    """
    forAll :: (Monad m, Show a, HasCallStack) => Gen a -> PropertyT m a
    -- generates a value, which is shown if the test fails
    """  #478 (line in Coconut source)
    site = getCaller()  #479 (line in Coconut source)
    return _coconut_tail_call_of(_drawn)(site, _shown, g)  #480 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(forAll)  #474 (line in Coconut source)


@_coconut_tco  #483 (line in Coconut source)
def _drawn(  #483 (line in Coconut source)
    site: _coconut.typing.Optional[Span],  #484 (line in Coconut source)
    text: _coconut.typing.Callable[[T.Any], (_coconut.typing.Callable[[], str])],  #485 (line in Coconut source)
    g: T.Any  #486 (line in Coconut source)
    ) -> PropertyT[T.Any, T.Any]:  #487 (line in Coconut source)
    return _coconut_tail_call_of(PropertyT(asGenT(g).program).__bind__)(  #488 (line in Coconut source)
        lambda x: _log(Annotation(site, text(x))).__fmap__(const(x)))  #489 (line in Coconut source)


# (a GenT with effects can be used in the same way)
if not TYPE_CHECKING: _coconut_lazy_annotate_def(_drawn)  #483 (line in Coconut source)


forAllT = forAll  #494 (line in Coconut source)
forAllWithT = forAllWith  #495 (line in Coconut source)

#: discard :: Monad m => PropertyT m a
#: -- gives up on this test, which then doesn't count as one
discard: PropertyT[T.Any, T.Any] = PropertyT(_P.Discard())  #499 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #499 (line in Coconut source)


# Coverage:


@_coconut_tco  #505 (line in Coconut source)
def cover(  #505 (line in Coconut source)
    minimum: CoverPercentage,  #506 (line in Coconut source)
    name: LabelName,  #507 (line in Coconut source)
    covered: bool  #508 (line in Coconut source)
    ) -> PropertyT[T.Any, Unit]:  #509 (line in Coconut source)
    """
    cover :: (MonadTest m, HasCallStack) => CoverPercentage -> LabelName -> Bool -> m ()
    -- classify, but the property fails if less than minimum percent of the
    --  tests are covered
    """  #514 (line in Coconut source)
    site = getCaller()  #515 (line in Coconut source)
    return _coconut_tail_call_of(_log)(Labelled(Label(name, site, minimum, covered)))  #516 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(cover)  #505 (line in Coconut source)


@_coconut_tco  #519 (line in Coconut source)
def classify(name: LabelName, covered: bool) -> PropertyT[T.Any, Unit]:  #519 (line in Coconut source)
    """
    classify :: (MonadTest m, HasCallStack) => LabelName -> Bool -> m ()
    -- reports what percent of the tests are covered
    """  #523 (line in Coconut source)
    site = getCaller()  #524 (line in Coconut source)
    return _coconut_tail_call_of(_log)(Labelled(Label(name, site, 0, covered)))  #525 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(classify)  #519 (line in Coconut source)


@_coconut_tco  #528 (line in Coconut source)
def label(name: LabelName) -> PropertyT[T.Any, Unit]:  #528 (line in Coconut source)
    """
    label :: (MonadTest m, HasCallStack) => LabelName -> m ()
    """  #531 (line in Coconut source)
    site = getCaller()  #532 (line in Coconut source)
    return _coconut_tail_call_of(_log)(Labelled(Label(name, site, 0, True)))  #533 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(label)  #528 (line in Coconut source)


@_coconut_tco  #536 (line in Coconut source)
def collect(x: T.Any) -> PropertyT[T.Any, Unit]:  #536 (line in Coconut source)
    """
    collect :: (MonadTest m, Show a, HasCallStack) => a -> m ()
    -- a label for what x shows as
    """  #540 (line in Coconut source)
    site = getCaller()  #541 (line in Coconut source)
    return _coconut_tail_call_of(_log)(Labelled(Label(show(x), site, 0, True)))  #542 (line in Coconut source)


#: newtype Coverage a = Coverage {coverageLabels :: Map LabelName (Label a)}
if not TYPE_CHECKING: _coconut_lazy_annotate_def(collect)  #536 (line in Coconut source)


_coconut_typevar_A_13 = _coconut.typing.TypeVar("_coconut_typevar_A_13", infer_variance=True)  #546 (line in Coconut source)
if TYPE_CHECKING:  #546 (line in Coconut source)
    Coverage = _coconut.TypeAliasType("Coverage", 'T.Mapping[LabelName, Label[_coconut_typevar_A_13]]', type_params=(_coconut_typevar_A_13,))  # type: _coconut.typing.TypeAlias  #546 (line in Coconut source)
else:  #546 (line in Coconut source)
    Coverage = _coconut_type_alias('Coverage', 'T.Mapping[LabelName, Label[_coconut_typevar_A_13]]', _coconut.globals(), None, None, (_coconut_typevar_A_13,))  #546 (line in Coconut source)



def journalCoverage(logs: _coconut.typing.Iterable[Log]) -> Coverage[int]:  #549 (line in Coconut source)
    """
    journalCoverage :: Journal -> Coverage CoverCount
    -- 1 for each label that a test is in, and 0 for the others
    """  #553 (line in Coconut source)
    if TYPE_CHECKING:  #554 (line in Coconut source)
        _coconut_lambda_0 = (  #556 (line in Coconut source)
            lambda _coconut_lambda_arg_0: ([((  #555 (line in Coconut source)
                name,  #556 (line in Coconut source)
                labels[-1]._replace(  #557 (line in Coconut source)
                    labelAnnotation=int(any((l.labelAnnotation for l in labels)))))) for  #558 (line in Coconut source)
            [name, labels] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #555 (line in Coconut source)
    else:  #554 (line in Coconut source)
        @_coconut_match_params('1 _coconut_match_arg_0')  #554 (line in Coconut source)
        def _coconut_lambda_0(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #554 (line in Coconut source)
            if TYPE_CHECKING:  #554 (line in Coconut source)
                _coconut_match_set_name_name = _coconut.unmatched  #554 (line in Coconut source)
                _coconut_match_set_name_labels = _coconut.unmatched  #554 (line in Coconut source)
                name = _coconut.unmatched  #554 (line in Coconut source)
                labels = _coconut.unmatched  #554 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #556 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #554 (line in Coconut source)
            if not (_coconut_match_args_len == 1):  #554 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((name, labels))', _coconut_match_args, _coconut_match_kwargs)  #554 (line in Coconut source)
            _coconut_match_temp_5 = _coconut_match_args[0]  #554 (line in Coconut source)
            if not (((_coconut.isinstance(_coconut_match_temp_5, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_5, _coconut.list) or _coconut.isinstance(_coconut_match_temp_5, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_5, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_5) == 2)):  #554 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((name, labels))', _coconut_match_args, _coconut_match_kwargs)  #554 (line in Coconut source)
            _coconut_match_set_name_name = _coconut_match_temp_5[0]  #554 (line in Coconut source)
            _coconut_match_set_name_labels = _coconut_match_temp_5[1]  #554 (line in Coconut source)
            if _coconut_match_kwargs:  #554 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((name, labels))', _coconut_match_args, _coconut_match_kwargs)  #554 (line in Coconut source)
            name = _coconut_match_set_name_name  #554 (line in Coconut source)
            labels = _coconut_match_set_name_labels  #554 (line in Coconut source)
            if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_5, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_5, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_5, _coconut.str_like_types)):  #554 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def ((name, labels))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #554 (line in Coconut source)
            return (name,  #556 (line in Coconut source)
                    labels[-1]._replace(  #557 (line in Coconut source)
                        labelAnnotation=int(any((l.labelAnnotation for l in labels)))))  #558 (line in Coconut source)

    return (dict)(  #561 (line in Coconut source)
        (_coconut.map)(  #554 (line in Coconut source)
        ((lambda _coconut_lambda_arg_0: ([((  #555 (line in Coconut source)
            name,  #556 (line in Coconut source)
            labels[-1]._replace(  #557 (line in Coconut source)
                labelAnnotation=int(any((l.labelAnnotation for l in labels)))))) for  #558 (line in Coconut source)
        [name, labels] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_0),  #555 (line in Coconut source)
        (collectby(((lambda _coconut_obj: _coconut_obj.labelName) if TYPE_CHECKING else _coconut.operator.attrgetter("labelName")), [log.label for log in logs if (_coconut.isinstance)(log, Labelled)])).items()))  #554 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(journalCoverage)  #549 (line in Coconut source)


def combineCoverage(old: Coverage[int], new: Coverage[int]) -> Coverage[int]:  #564 (line in Coconut source)
    """(<>) for coverage: adds up the counts."""  #565 (line in Coconut source)
    return {**old, **{  #566 (line in Coconut source)
        name: l._replace(  #567 (line in Coconut source)
            labelAnnotation=l.labelAnnotation + old[name].labelAnnotation  #568 (line in Coconut source)
        ) if name in old else l  #569 (line in Coconut source)
        for name, l in new.items()}}  #570 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(combineCoverage)  #564 (line in Coconut source)


def coverPercentage(tests: int, covered: int) -> CoverPercentage:  #574 (line in Coconut source)
    """
    coverPercentage :: TestCount -> CoverCount -> CoverPercentage
    -- to one decimal place
    """  #578 (line in Coconut source)
    return round(covered / tests * 1000) / 10 if tests else 0.0  #579 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(coverPercentage)  #574 (line in Coconut source)


def labelCovered(tests: int, l: Label[int]) -> bool:  #582 (line in Coconut source)
    """
    labelCovered :: TestCount -> Label CoverCount -> Bool
    """  #585 (line in Coconut source)
    # (without any tests, there's nothing that could be covered)
    return l.labelMinimum <= 0 or coverPercentage(tests, l.labelAnnotation) >= l.labelMinimum  #587 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(labelCovered)  #582 (line in Coconut source)


def coverageFailures(tests: int, coverage: Coverage[int]) -> T.List[Label[int]]:  #590 (line in Coconut source)
    """
    coverageFailures :: TestCount -> Coverage CoverCount -> [Label CoverCount]
    """  #593 (line in Coconut source)
    return [l for l in coverage.values() if not labelCovered(tests, l)]  #594 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(coverageFailures)  #590 (line in Coconut source)


def coverageSuccess(tests: int, coverage: Coverage[int]) -> bool:  #597 (line in Coconut source)
    """
    coverageSuccess :: TestCount -> Coverage CoverCount -> Bool
    """  #600 (line in Coconut source)
    return not coverageFailures(tests, coverage)  #601 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(coverageSuccess)  #597 (line in Coconut source)


def confidenceSuccess(tests: int, confidence: int, coverage: Coverage[int]) -> bool:  #604 (line in Coconut source)
    """
    confidenceSuccess :: TestCount -> Confidence -> Coverage CoverCount -> Bool
    -- whether it's (almost) certain that every label is covered enough
    """  #608 (line in Coconut source)
    return all(  #609 (line in Coconut source)
        (_bounds(tests, confidence, l)[0] >= l.labelMinimum / 100  #610 (line in Coconut source)
        for l in coverage.values()))  #611 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(confidenceSuccess)  #604 (line in Coconut source)


def confidenceFailure(tests: int, confidence: int, coverage: Coverage[int]) -> bool:  #615 (line in Coconut source)
    """
    confidenceFailure :: TestCount -> Confidence -> Coverage CoverCount -> Bool
    -- whether it's (almost) certain that some label isn't
    """  #619 (line in Coconut source)
    return any(  #620 (line in Coconut source)
        (_bounds(tests, confidence, l)[1] < l.labelMinimum / 100  #621 (line in Coconut source)
        for l in coverage.values()))  #622 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(confidenceFailure)  #615 (line in Coconut source)


@_coconut_tco  #626 (line in Coconut source)
def _bounds(tests: int, confidence: int, l: Label[int]) -> (_coconut.typing.Tuple[float, float]):  #626 (line in Coconut source)
    return _coconut_tail_call_of(wilsonBounds)(l.labelAnnotation, tests, 1 / confidence)  #627 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_bounds)  #626 (line in Coconut source)


def wilsonBounds(positives: int, total: int, acceptance: float) -> (_coconut.typing.Tuple[float, float]):  #630 (line in Coconut source)
    """
    wilsonBounds :: Integer -> Integer -> Double -> (Double, Double)
    -- the Wilson score interval for a proportion
    """  #634 (line in Coconut source)
    _coconut_where_p_0 = positives / total  #636 (line in Coconut source)
    _coconut_where_z_0 = _statistics.NormalDist().inv_cdf(1 - acceptance / 2)  #637 (line in Coconut source)
    _coconut_where_denominator_0 = 1 + _coconut_where_z_0**2 / total  #638 (line in Coconut source)
    _coconut_where_midpoint_0 = _coconut_where_p_0 + _coconut_where_z_0**2 / (2 * total)  #639 (line in Coconut source)
    _coconut_where_offset_0 = _coconut_where_z_0 / _coconut_where_denominator_0 * (_coconut_where_p_0 * (1 - _coconut_where_p_0) / total + _coconut_where_z_0**2 / (4 * total**2))**0.5  #640 (line in Coconut source)


    # Which tests to run:


    return ((_coconut_where_midpoint_0 - _coconut_where_offset_0) / _coconut_where_denominator_0, (_coconut_where_midpoint_0 + _coconut_where_offset_0) / _coconut_where_denominator_0)  #635 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(wilsonBounds)  #630 (line in Coconut source)


class _coconut_union_Skip(_coconut.union_base):  #646 (line in Coconut source)
    """
    data Skip
      = SkipNothing
      | SkipToTest TestCount DiscardCount
      | SkipToShrink TestCount DiscardCount ShrinkPath
    -- where to go straight to: a test, or one of its shrinks. A str like
    --  "12:aB2", as in the report of a failure, works too.
    """  #654 (line in Coconut source)
    __slots__ = ()  #646 (line in Coconut source)
    if TYPE_CHECKING:  #646 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[SkipNothing], _coconut.typing.Type[SkipToTest], _coconut.typing.Type[SkipToShrink]], ...]]'  #646 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_Skip]]'  #646 (line in Coconut source)
    else:  #646 (line in Coconut source)
        _coconut_union_variants = ('SkipNothing', 'SkipToTest', 'SkipToShrink')  #646 (line in Coconut source)
if not TYPE_CHECKING: _coconut_union_Skip = _coconut.class_named(_coconut_py_str('Skip'))(_coconut_union_Skip)  #646 (line in Coconut source)
class SkipNothing(_coconut_union_Skip, _coconut.collections.namedtuple("SkipNothing", ()), _coconut.union_variant):  #655 (line in Coconut source)
    __slots__ = ()  #655 (line in Coconut source)
    _coconut_is_data = True  #655 (line in Coconut source)
    __match_args__ = ()  #655 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #655 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #655 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #655 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #655 (line in Coconut source)
    def __eq__(self, other):  #655 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #655 (line in Coconut source)
    def __hash__(self):  #655 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #655 (line in Coconut source)
    if not TYPE_CHECKING:  #655 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #655 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #655 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #655 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #655 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #655 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #655 (line in Coconut source)

class SkipToTest(_coconut_union_Skip, _coconut.NamedTuple("SkipToTest", [("tests", 'int'), ("discards", 'int')]), _coconut.union_variant):  #656 (line in Coconut source)
    __slots__ = ()  #656 (line in Coconut source)
    _coconut_is_data = True  #656 (line in Coconut source)
    __match_args__ = ('tests', 'discards')  #656 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #656 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #656 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #656 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #656 (line in Coconut source)
    def __eq__(self, other):  #656 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #656 (line in Coconut source)
    def __hash__(self):  #656 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #656 (line in Coconut source)
    if not TYPE_CHECKING:  #656 (line in Coconut source)
        tests: int  #656 (line in Coconut source)
        discards: int  #656 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #656 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #656 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #656 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #656 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #656 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (tests, discards,) = _coconut.data_field_getters(2)  #656 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #656 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('tests', 'discards'))  #656 (line in Coconut source)
class SkipToShrink(_coconut_union_Skip, _coconut.NamedTuple("SkipToShrink", [("tests", 'int'), ("discards", 'int'), ("path", 'T.Tuple[int, ...]')]), _coconut.union_variant):  #657 (line in Coconut source)
    __slots__ = ()  #657 (line in Coconut source)
    _coconut_is_data = True  #657 (line in Coconut source)
    __match_args__ = ('tests', 'discards', 'path')  #657 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #657 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #657 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #657 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #657 (line in Coconut source)
    def __eq__(self, other):  #657 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #657 (line in Coconut source)
    def __hash__(self):  #657 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #657 (line in Coconut source)
    if not TYPE_CHECKING:  #657 (line in Coconut source)
        tests: int  #657 (line in Coconut source)
        discards: int  #657 (line in Coconut source)
        path: T.Tuple[int, ...]  #657 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #657 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #657 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #657 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #657 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #657 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (tests, discards, path,) = _coconut.data_field_getters(3)  #657 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #657 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('tests', 'discards', 'path'))  #657 (line in Coconut source)


if TYPE_CHECKING:  #646 (line in Coconut source)
    Skip: _coconut.typing.TypeAlias = SkipNothing | SkipToTest | SkipToShrink  #646 (line in Coconut source)
else:  #646 (line in Coconut source)
    _coconut_union_Skip.__union_variants__ = (SkipNothing, SkipToTest, SkipToShrink)  #646 (line in Coconut source)
    _coconut_union_Skip.__union__ = _coconut_union_Skip  #646 (line in Coconut source)
    Skip = _coconut_union_Skip  #646 (line in Coconut source)

if TYPE_CHECKING:  #660 (line in Coconut source)
    def skipCompress(skip: Skip) -> str:  #660 (line in Coconut source)
        """
    skipCompress :: Skip -> String
    """  #660 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_0() -> None:  #660 (line in Coconut source)
            if _coconut.isinstance(skip, SkipNothing) or _coconut.isinstance(skip, SkipToTest) or _coconut.isinstance(skip, SkipToShrink):  #660 (line in Coconut source)
                pass  #660 (line in Coconut source)
            else:  #660 (line in Coconut source)
                _coconut.match_must_be_total(skip)  #660 (line in Coconut source)
        if _coconut.isinstance(skip, SkipNothing):  #665 (line in Coconut source)
            return ""  #665 (line in Coconut source)
        if _coconut.isinstance(skip, SkipToTest) and skip.discards == 0:  #666 (line in Coconut source)
            _coconut_case_tests_0 = skip.tests  #666 (line in Coconut source)
            return str(_coconut_case_tests_0)  #666 (line in Coconut source)
        if _coconut.isinstance(skip, SkipToTest):  #667 (line in Coconut source)
            _coconut_case_tests_1 = skip.tests  #667 (line in Coconut source)
            _coconut_case_discards_0 = skip.discards  #667 (line in Coconut source)
            return f"{_coconut_case_tests_1}/{_coconut_case_discards_0}"  #667 (line in Coconut source)
        if _coconut.isinstance(skip, SkipToShrink):  #668 (line in Coconut source)
            _coconut_case_tests_2 = skip.tests  #668 (line in Coconut source)
            _coconut_case_discards_1 = skip.discards  #668 (line in Coconut source)
            path = skip.path  #668 (line in Coconut source)
            return f"{skipCompress(SkipToTest(_coconut_case_tests_2, _coconut_case_discards_1))}:{shrinkPathCompress(path)}"  #669 (line in Coconut source)


        raise _coconut.NotImplementedError  #660 (line in Coconut source)
else:  #660 (line in Coconut source)
    @_coconut_match_params('1 skip', {"skip": 'Skip', "return": 'str'})  #660 (line in Coconut source)
    def skipCompress(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #660 (line in Coconut source)
        """
    skipCompress :: Skip -> String
    """  #660 (line in Coconut source)

        _coconut_match_check_2 = False  # type: _coconut.bool  #660 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #660 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #660 (line in Coconut source)
        if not _coconut_match_check_2:  #665 (line in Coconut source)
            if _coconut_match_args_len == 1:  #665 (line in Coconut source)
                _coconut_match_temp_6 = _coconut_match_args[0]  #665 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_6, SkipNothing):  #665 (line in Coconut source)
                    _coconut_match_temp_7 = _coconut_match_temp_6 if _coconut_type(_coconut_match_temp_6) is SkipNothing and _coconut.len(_coconut_match_temp_6) == 0 else _coconut_match_data_fields(_coconut_match_temp_6, SkipNothing, 'SkipNothing', 0)  #665 (line in Coconut source)
                    if _coconut_match_temp_7 is not None:  #665 (line in Coconut source)
                        if not _coconut_match_kwargs:  #665 (line in Coconut source)
                            _coconut_match_check_2 = True  #665 (line in Coconut source)
            if _coconut_match_check_2:  #665 (line in Coconut source)

                return ""  #665 (line in Coconut source)

        if not _coconut_match_check_2:  #666 (line in Coconut source)
            if not TYPE_CHECKING:  #666 (line in Coconut source)
                _coconut_case_fact_0 = (_coconut.isinstance(_coconut_match_args[0], SkipToTest)) if _coconut_match_args_len == 1 else False  #666 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_0:  #666 (line in Coconut source)
                if _coconut_match_args_len == 1:  #666 (line in Coconut source)
                    _coconut_match_temp_8 = _coconut_match_args[0]  #666 (line in Coconut source)
                    if (not TYPE_CHECKING or _coconut.isinstance(_coconut_match_temp_8, SkipToTest)):  #666 (line in Coconut source)
                        _coconut_match_temp_9 = _coconut_match_temp_8 if _coconut_type(_coconut_match_temp_8) is SkipToTest and _coconut.len(_coconut_match_temp_8) == 2 else _coconut_match_data_fields(_coconut_match_temp_8, SkipToTest, 'SkipToTest', 2)  #666 (line in Coconut source)
                        if (_coconut_match_temp_9 is not None) and (_coconut_match_temp_9[1] == 0):  #666 (line in Coconut source)
                            _coconut_match_set_name_tests = _coconut_match_temp_9[0]  #666 (line in Coconut source)
                            if not _coconut_match_kwargs:  #666 (line in Coconut source)
                                _coconut_match_check_2 = True  #666 (line in Coconut source)
                if _coconut_match_check_2:  #666 (line in Coconut source)
                    tests = _coconut_match_set_name_tests  #666 (line in Coconut source)

                    return str(tests)  #666 (line in Coconut source)

        if not _coconut_match_check_2:  #667 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_0:  #667 (line in Coconut source)
                if _coconut_match_args_len == 1:  #667 (line in Coconut source)
                    _coconut_match_temp_10 = _coconut_match_args[0]  #667 (line in Coconut source)
                    if (not TYPE_CHECKING or _coconut.isinstance(_coconut_match_temp_10, SkipToTest)):  #667 (line in Coconut source)
                        _coconut_match_temp_11 = _coconut_match_temp_10 if _coconut_type(_coconut_match_temp_10) is SkipToTest and _coconut.len(_coconut_match_temp_10) == 2 else _coconut_match_data_fields(_coconut_match_temp_10, SkipToTest, 'SkipToTest', 2)  #667 (line in Coconut source)
                        if _coconut_match_temp_11 is not None:  #667 (line in Coconut source)
                            _coconut_match_set_name_tests = _coconut_match_temp_11[0]  #667 (line in Coconut source)
                            _coconut_match_set_name_discards = _coconut_match_temp_11[1]  #667 (line in Coconut source)
                            if not _coconut_match_kwargs:  #667 (line in Coconut source)
                                _coconut_match_check_2 = True  #667 (line in Coconut source)
                if _coconut_match_check_2:  #667 (line in Coconut source)
                    tests = _coconut_match_set_name_tests  #667 (line in Coconut source)
                    discards = _coconut_match_set_name_discards  #667 (line in Coconut source)

                    return f"{tests}/{discards}"  #667 (line in Coconut source)

        if not _coconut_match_check_2:  #668 (line in Coconut source)
            if _coconut_match_args_len == 1:  #668 (line in Coconut source)
                _coconut_match_temp_12 = _coconut_match_args[0]  #668 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_12, SkipToShrink):  #668 (line in Coconut source)
                    _coconut_match_temp_13 = _coconut_match_temp_12 if _coconut_type(_coconut_match_temp_12) is SkipToShrink and _coconut.len(_coconut_match_temp_12) == 3 else _coconut_match_data_fields(_coconut_match_temp_12, SkipToShrink, 'SkipToShrink', 3)  #668 (line in Coconut source)
                    if _coconut_match_temp_13 is not None:  #668 (line in Coconut source)
                        _coconut_match_set_name_tests = _coconut_match_temp_13[0]  #668 (line in Coconut source)
                        _coconut_match_set_name_discards = _coconut_match_temp_13[1]  #668 (line in Coconut source)
                        _coconut_match_set_name_path = _coconut_match_temp_13[2]  #668 (line in Coconut source)
                        if not _coconut_match_kwargs:  #668 (line in Coconut source)
                            _coconut_match_check_2 = True  #668 (line in Coconut source)
            if _coconut_match_check_2:  #668 (line in Coconut source)
                tests = _coconut_match_set_name_tests  #668 (line in Coconut source)
                discards = _coconut_match_set_name_discards  #668 (line in Coconut source)
                path = _coconut_match_set_name_path  #668 (line in Coconut source)

                return f"{skipCompress(SkipToTest(tests, discards))}:{shrinkPathCompress(path)}"  #669 (line in Coconut source)



        if _coconut_match_check_2 is False:  #660 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def skipCompress', _coconut_match_args, _coconut_match_kwargs)  #660 (line in Coconut source)




def shrinkPathCompress(path: _coconut.typing.Iterable[int]) -> str:  #672 (line in Coconut source)
    """
    shrinkPathCompress :: ShrinkPath -> String
    -- which shrink was taken each time, in base 26, with how many times in
    --  a row, and in lowercase and uppercase by turns
    """  #677 (line in Coconut source)
    return "".join(  #678 (line in Coconut source)
        [_in_letters(n, a) + (str(times) if times > 1 else "")  #679 (line in Coconut source)
        for a,  #680 (line in Coconut source)
        (n, times) in zip(  #681 (line in Coconut source)
            cycle("aA"), [(n, len(list(same))) for n, same in _itertools.groupby(path)])])  #682 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(shrinkPathCompress)  #672 (line in Coconut source)


def _in_letters(n: int, a: str) -> str:  #687 (line in Coconut source)
    return (_in_letters(n // 26, a) if n >= 26 else "") + chr(ord(a) + n % 26)  #688 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_in_letters)  #687 (line in Coconut source)


_skip = _re.compile(r"(\d+)(?:/(\d+))?(?::((?:(?:[a-z]+|[A-Z]+)\d*)*))?")  #691 (line in Coconut source)
_shrink_steps = _re.compile(r"([a-z]+|[A-Z]+)(\d*)")  #692 (line in Coconut source)


@_coconut_tco  #695 (line in Coconut source)
def skipDecompress(text: str) -> Maybe[Skip]:  #695 (line in Coconut source)
    """
    skipDecompress :: String -> Maybe Skip
    """  #698 (line in Coconut source)
    _coconut_where_found_1 = _skip.fullmatch(text)  #705 (line in Coconut source)


    if not text:  #699 (line in Coconut source)
        return _coconut_tail_call_of(Just)(SkipNothing())  #699 (line in Coconut source)
    if _coconut_where_found_1 is None:  #699 (line in Coconut source)
        return nothing  #699 (line in Coconut source)
    return _coconut_tail_call_of(Just)(  #699 (line in Coconut source)
        SkipToTest(int(_coconut_where_found_1[1]), int(_coconut_where_found_1[2] or 0)) if _coconut_where_found_1[3] is None  #700 (line in Coconut source)
        else SkipToShrink(  #701 (line in Coconut source)
            int(_coconut_where_found_1[1]), int(_coconut_where_found_1[2] or 0), shrinkPathDecompress(_coconut_where_found_1[3])))  #702 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(skipDecompress)  #695 (line in Coconut source)


def shrinkPathDecompress(text: str) -> T.Tuple[int, ...]:  #708 (line in Coconut source)
    """
    shrinkPathDecompress :: String -> Maybe ShrinkPath
    """  #711 (line in Coconut source)
    return tuple(  #712 (line in Coconut source)
        (n  #713 (line in Coconut source)
        for letters, times in _shrink_steps.findall(text)  #714 (line in Coconut source)
        for n in [_from_letters(letters),] * int(times or 1)))  #715 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(shrinkPathDecompress)  #708 (line in Coconut source)


def _from_letters(letters: str) -> int:  #719 (line in Coconut source)
    return reduce(  #719 (line in Coconut source)
        lambda acc, c: acc * 26 + ord(c) - ord("a"), letters.lower(), 0)  #720 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_from_letters)  #719 (line in Coconut source)


if TYPE_CHECKING:  #724 (line in Coconut source)
    def toSkip(skip: _coconut.typing.Union[Skip, str]) -> Skip:  #724 (line in Coconut source)
        """What fromString does for Skips (and for a Skip, nothing)."""  #724 (line in Coconut source)

        if _coconut.isinstance(skip, str):  #727 (line in Coconut source)
            text = skip  #727 (line in Coconut source)
            _coconut_match_to_0 = skipDecompress(text)  #728 (line in Coconut source)
            _coconut_match_check_3 = False  #728 (line in Coconut source)
            if TYPE_CHECKING:  #728 (line in Coconut source)
                _coconut_match_set_name_skip = _coconut.unmatched  #728 (line in Coconut source)
                _coconut_case_skip_0 = _coconut.unmatched  #728 (line in Coconut source)
            if _coconut.isinstance(_coconut_match_to_0, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just)):  #728 (line in Coconut source)
                _coconut_match_temp_14 = _coconut_match_fields(_coconut_match_to_0, Just, 'Just', 1)  # type: _coconut_matched_fields  #728 (line in Coconut source)
                if _coconut_match_temp_14 is not None:  #728 (line in Coconut source)
                    _coconut_match_set_name_skip = _coconut_match_temp_14[0]  #728 (line in Coconut source)
                    _coconut_match_check_3 = True  #728 (line in Coconut source)
            if _coconut_match_check_3:  #728 (line in Coconut source)
                _coconut_case_skip_0 = _coconut_match_set_name_skip  #728 (line in Coconut source)
            if _coconut_match_check_3:  #728 (line in Coconut source)
                return _coconut_case_skip_0  #729 (line in Coconut source)
            raise ValueError(f"not a valid Skip: {text}")  #730 (line in Coconut source)
        return skip  #731 (line in Coconut source)


else:  #724 (line in Coconut source)
    @_coconut_match_params('0 skip', {"skip": '_coconut.typing.Union[Skip, str]', "return": 'Skip'})  #724 (line in Coconut source)
    def toSkip(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #724 (line in Coconut source)
        """What fromString does for Skips (and for a Skip, nothing)."""  #724 (line in Coconut source)

        _coconut_match_check_4 = False  # type: _coconut.bool  #724 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #724 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #724 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #724 (line in Coconut source)
        if not _coconut_match_check_4:  #727 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #727 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("text" in _coconut_match_kwargs)):  #727 (line in Coconut source)
                _coconut_match_temp_15 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("text")  #727 (line in Coconut source)
                if (_coconut.isinstance)(_coconut_match_temp_15, str):  #727 (line in Coconut source)
                    _coconut_match_set_name_text = _coconut_match_temp_15  #727 (line in Coconut source)
                    if not _coconut_match_kwargs:  #727 (line in Coconut source)
                        _coconut_match_check_4 = True  #727 (line in Coconut source)
            if _coconut_match_check_4:  #727 (line in Coconut source)
                text = _coconut_match_set_name_text  #727 (line in Coconut source)

                _coconut_match_to_0 = skipDecompress(text)  #728 (line in Coconut source)
                _coconut_match_check_3 = False  #728 (line in Coconut source)
                if TYPE_CHECKING:  #728 (line in Coconut source)
                    _coconut_match_set_name_skip = _coconut.unmatched  #728 (line in Coconut source)
                    skip = _coconut.unmatched  #728 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_to_0, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just)):  #728 (line in Coconut source)
                    _coconut_match_temp_14 = _coconut_match_fields(_coconut_match_to_0, Just, 'Just', 1)  # type: _coconut_matched_fields  #728 (line in Coconut source)
                    if _coconut_match_temp_14 is not None:  #728 (line in Coconut source)
                        _coconut_match_set_name_skip = _coconut_match_temp_14[0]  #728 (line in Coconut source)
                        _coconut_match_check_3 = True  #728 (line in Coconut source)
                if _coconut_match_check_3:  #728 (line in Coconut source)
                    skip = _coconut_match_set_name_skip  #728 (line in Coconut source)
                if _coconut_match_check_3:  #728 (line in Coconut source)
                    return skip  #729 (line in Coconut source)
                raise ValueError(f"not a valid Skip: {text}")  #730 (line in Coconut source)

        if not _coconut_match_check_4:  #731 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #731 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("skip" in _coconut_match_kwargs)):  #731 (line in Coconut source)
                _coconut_match_temp_16 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("skip")  #731 (line in Coconut source)
                _coconut_match_set_name_skip = _coconut_match_temp_16  #731 (line in Coconut source)
                if not _coconut_match_kwargs:  #731 (line in Coconut source)
                    _coconut_match_check_4 = True  #731 (line in Coconut source)
            if _coconut_match_check_4:  #731 (line in Coconut source)
                skip = _coconut_match_set_name_skip  #731 (line in Coconut source)

                return skip  #731 (line in Coconut source)



        if _coconut_match_check_4 is False:  #724 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def toSkip', _coconut_match_args, _coconut_match_kwargs)  #724 (line in Coconut source)




class _coconut_union_TerminationCriteria(_coconut.union_base):  #734 (line in Coconut source)
    """
    data TerminationCriteria
      = EarlyTermination Confidence TestLimit
      | NoEarlyTermination Confidence TestLimit
      | NoConfidenceTermination TestLimit
    """  #740 (line in Coconut source)
    __slots__ = ()  #734 (line in Coconut source)
    if TYPE_CHECKING:  #734 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[EarlyTermination], _coconut.typing.Type[NoEarlyTermination], _coconut.typing.Type[NoConfidenceTermination]], ...]]'  #734 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_TerminationCriteria]]'  #734 (line in Coconut source)
    else:  #734 (line in Coconut source)
        _coconut_union_variants = ('EarlyTermination', 'NoEarlyTermination', 'NoConfidenceTermination')  #734 (line in Coconut source)
if not TYPE_CHECKING: _coconut_union_TerminationCriteria = _coconut.class_named(_coconut_py_str('TerminationCriteria'))(_coconut_union_TerminationCriteria)  #734 (line in Coconut source)
class EarlyTermination(_coconut_union_TerminationCriteria, _coconut.NamedTuple("EarlyTermination", [("confidence", '_coconut.typing.Optional[int]'), ("tests", 'int')]), _coconut.union_variant):  #741 (line in Coconut source)
    __slots__ = ()  #741 (line in Coconut source)
    _coconut_is_data = True  #741 (line in Coconut source)
    __match_args__ = ('confidence', 'tests')  #741 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #741 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #741 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #741 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #741 (line in Coconut source)
    def __eq__(self, other):  #741 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #741 (line in Coconut source)
    def __hash__(self):  #741 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #741 (line in Coconut source)
    if not TYPE_CHECKING:  #741 (line in Coconut source)
        confidence: _coconut.typing.Optional[int]  #741 (line in Coconut source)
        tests: int  #741 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #741 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #741 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #741 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #741 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #741 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (confidence, tests,) = _coconut.data_field_getters(2)  #741 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #741 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('confidence', 'tests'))  #741 (line in Coconut source)
class NoEarlyTermination(_coconut_union_TerminationCriteria, _coconut.NamedTuple("NoEarlyTermination", [("confidence", '_coconut.typing.Optional[int]'), ("tests", 'int')]), _coconut.union_variant):  #742 (line in Coconut source)
    __slots__ = ()  #742 (line in Coconut source)
    _coconut_is_data = True  #742 (line in Coconut source)
    __match_args__ = ('confidence', 'tests')  #742 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #742 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #742 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #742 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #742 (line in Coconut source)
    def __eq__(self, other):  #742 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #742 (line in Coconut source)
    def __hash__(self):  #742 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #742 (line in Coconut source)
    if not TYPE_CHECKING:  #742 (line in Coconut source)
        confidence: _coconut.typing.Optional[int]  #742 (line in Coconut source)
        tests: int  #742 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #742 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #742 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #742 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #742 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #742 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (confidence, tests,) = _coconut.data_field_getters(2)  #742 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #742 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('confidence', 'tests'))  #742 (line in Coconut source)
class NoConfidenceTermination(_coconut_union_TerminationCriteria, _coconut.NamedTuple("NoConfidenceTermination", [("tests", 'int'), ("confidence", '_coconut.typing.Optional[int]')]), _coconut.union_variant):  #743 (line in Coconut source)
    __slots__ = ()  #743 (line in Coconut source)
    _coconut_is_data = True  #743 (line in Coconut source)
    __match_args__ = ('tests', 'confidence')  #743 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #743 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #743 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #743 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #743 (line in Coconut source)
    def __eq__(self, other):  #743 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #743 (line in Coconut source)
    def __hash__(self):  #743 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #743 (line in Coconut source)
    if not TYPE_CHECKING:  #743 (line in Coconut source)
        tests: int  #743 (line in Coconut source)
        confidence: _coconut.typing.Optional[int]  #743 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #743 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #743 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #743 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #743 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #743 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (tests, confidence,) = _coconut.data_field_getters(2)  #743 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #743 (line in Coconut source)
    def __new__(cls, tests: int, confidence: _coconut.typing.Optional[int]=None):  #743 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (tests, confidence))  #743 (line in Coconut source)
    if not TYPE_CHECKING:  #743 (line in Coconut source)
        _coconut_data_defaults = {1: __new__.__defaults__[0]}  #743 (line in Coconut source)
        _field_defaults = {"confidence": __new__.__defaults__[0]}  #743 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('tests', 'confidence'))  #743 (line in Coconut source)


if TYPE_CHECKING:  #734 (line in Coconut source)
    TerminationCriteria: _coconut.typing.TypeAlias = EarlyTermination | NoEarlyTermination | NoConfidenceTermination  #734 (line in Coconut source)
else:  #734 (line in Coconut source)
    _coconut_union_TerminationCriteria.__union_variants__ = (EarlyTermination, NoEarlyTermination, NoConfidenceTermination)  #734 (line in Coconut source)
    _coconut_union_TerminationCriteria.__union__ = _coconut_union_TerminationCriteria  #734 (line in Coconut source)
    TerminationCriteria = _coconut_union_TerminationCriteria  #734 (line in Coconut source)

class PropertyConfig(_coconut.NamedTuple("PropertyConfig", [("propertyDiscardLimit", 'int'), ("propertyShrinkLimit", 'int'), ("propertyShrinkRetries", 'int'), ("propertyTerminationCriteria", 'TerminationCriteria'), ("propertySkip", '_coconut.typing.Optional[Skip]')])):  #746 (line in Coconut source)
    """
    data PropertyConfig
    """  #755 (line in Coconut source)


    __slots__ = ()  #746 (line in Coconut source)
    _coconut_is_data = True  #746 (line in Coconut source)
    __match_args__ = ('propertyDiscardLimit', 'propertyShrinkLimit', 'propertyShrinkRetries', 'propertyTerminationCriteria', 'propertySkip')  #746 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #746 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #746 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #746 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #746 (line in Coconut source)
    def __eq__(self, other):  #746 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #746 (line in Coconut source)
    def __hash__(self):  #746 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #746 (line in Coconut source)
    if not TYPE_CHECKING:  #746 (line in Coconut source)
        propertyDiscardLimit: int  #746 (line in Coconut source)
        propertyShrinkLimit: int  #746 (line in Coconut source)
        propertyShrinkRetries: int  #746 (line in Coconut source)
        propertyTerminationCriteria: TerminationCriteria  #746 (line in Coconut source)
        propertySkip: _coconut.typing.Optional[Skip]  #746 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #746 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #746 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #746 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #746 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #746 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (propertyDiscardLimit, propertyShrinkLimit, propertyShrinkRetries, propertyTerminationCriteria, propertySkip,) = _coconut.data_field_getters(5)  #746 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #746 (line in Coconut source)
    def __new__(cls,  #746 (line in Coconut source)
        propertyDiscardLimit: int=100,  #747 (line in Coconut source)
        propertyShrinkLimit: int=1000,  #748 (line in Coconut source)
        propertyShrinkRetries: int=0,  #749 (line in Coconut source)
        propertyTerminationCriteria: TerminationCriteria=NoConfidenceTermination(100),  #750 (line in Coconut source)
        propertySkip: _coconut.typing.Optional[Skip]=None):  #751 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (propertyDiscardLimit, propertyShrinkLimit, propertyShrinkRetries, propertyTerminationCriteria, propertySkip))  #746 (line in Coconut source)
    if not TYPE_CHECKING:  #746 (line in Coconut source)
        _coconut_data_defaults = {0: __new__.__defaults__[0], 1: __new__.__defaults__[1], 2: __new__.__defaults__[2], 3: __new__.__defaults__[3], 4: __new__.__defaults__[4]}  #746 (line in Coconut source)
        _field_defaults = {"propertyDiscardLimit": __new__.__defaults__[0], "propertyShrinkLimit": __new__.__defaults__[1], "propertyShrinkRetries": __new__.__defaults__[2], "propertyTerminationCriteria": __new__.__defaults__[3], "propertySkip": __new__.__defaults__[4]}  #746 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('propertyDiscardLimit', 'propertyShrinkLimit', 'propertyShrinkRetries', 'propertyTerminationCriteria', 'propertySkip'))  #746 (line in Coconut source)

class Property(_coconut.NamedTuple("Property", [("propertyConfig", 'PropertyConfig'), ("propertyTest", 'PropertyT[IO, T.Any]')])):  #758 (line in Coconut source)
    """
    data Property = Property {propertyConfig :: PropertyConfig, propertyTest :: PropertyT IO ()}
    """  #761 (line in Coconut source)
    __slots__ = ()  #758 (line in Coconut source)
    _coconut_is_data = True  #758 (line in Coconut source)
    __match_args__ = ('propertyConfig', 'propertyTest')  #758 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #758 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #758 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #758 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #758 (line in Coconut source)
    def __eq__(self, other):  #758 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #758 (line in Coconut source)
    def __hash__(self):  #758 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #758 (line in Coconut source)
    if not TYPE_CHECKING:  #758 (line in Coconut source)
        propertyConfig: PropertyConfig  #758 (line in Coconut source)
        propertyTest: PropertyT[IO, T.Any]  #758 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #758 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #758 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #758 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #758 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (propertyConfig, propertyTest,) = _coconut.data_field_getters(2)  #758 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #758 (line in Coconut source)

    def __repr__(self) -> str:  #762 (line in Coconut source)
        return "<Property>"  #762 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('propertyConfig', 'propertyTest'))  #762 (line in Coconut source)

class Group(_coconut.NamedTuple("Group", [("groupName", 'GroupName'), ("groupProperties", '_coconut.typing.Sequence[(_coconut.typing.Tuple[PropertyName, Property])]')])):  #765 (line in Coconut source)
    """
    data Group = Group {groupName :: GroupName, groupProperties :: [(PropertyName, Property)]}
    """  #768 (line in Coconut source)


    __slots__ = ()  #765 (line in Coconut source)
    _coconut_is_data = True  #765 (line in Coconut source)
    __match_args__ = ('groupName', 'groupProperties')  #765 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #765 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #765 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #765 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #765 (line in Coconut source)
    def __eq__(self, other):  #765 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #765 (line in Coconut source)
    def __hash__(self):  #765 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #765 (line in Coconut source)
    if not TYPE_CHECKING:  #765 (line in Coconut source)
        groupName: GroupName  #765 (line in Coconut source)
        groupProperties: _coconut.typing.Sequence[(_coconut.typing.Tuple[PropertyName, Property])]  #765 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #765 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #765 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #765 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #765 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #765 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (groupName, groupProperties,) = _coconut.data_field_getters(2)  #765 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #765 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('groupName', 'groupProperties'))  #765 (line in Coconut source)

if TYPE_CHECKING:  #771 (line in Coconut source)
    @_coconut.typing.overload  #771 (line in Coconut source)
    @_coconut_tco  #771 (line in Coconut source)
    def property(m: PropertyT[T.Any, T.Any]) -> Property:  #771 (line in Coconut source)
        """
    property :: HasCallStack => PropertyT IO () -> Property
    -- property can decorate a do block (without needing do):
    --  @property
    --  async def prop_reverse():
    --      xs = await forAll(Gen.list(Range.linear(0, 100), Gen.alpha))
    --      return reverse(reverse(xs)) === xs
    """  #771 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #771 (line in Coconut source)
    @_coconut.typing.overload  #771 (line in Coconut source)
    @_coconut_tco  #771 (line in Coconut source)
    def property(m: _coconut.typing.Callable[[], PropertyT[T.Any, T.Any]]) -> Property:  #771 (line in Coconut source)
        """
    property :: HasCallStack => PropertyT IO () -> Property
    -- property can decorate a do block (without needing do):
    --  @property
    --  async def prop_reverse():
    --      xs = await forAll(Gen.list(Range.linear(0, 100), Gen.alpha))
    --      return reverse(reverse(xs)) === xs
    """  #771 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #771 (line in Coconut source)
    @_coconut.typing.overload  #771 (line in Coconut source)
    @_coconut_tco  #771 (line in Coconut source)
    def property(m: _coconut.typing.Callable[[], T.Coroutine[T.Any, T.Any, PropertyT[T.Any, T.Any]]]) -> Property:  #771 (line in Coconut source)
        """
    property :: HasCallStack => PropertyT IO () -> Property
    -- property can decorate a do block (without needing do):
    --  @property
    --  async def prop_reverse():
    --      xs = await forAll(Gen.list(Range.linear(0, 100), Gen.alpha))
    --      return reverse(reverse(xs)) === xs
    """  #771 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #771 (line in Coconut source)
    @_coconut_tco  #771 (line in Coconut source)
    def property(*_coconut_args: _coconut.typing.Any, **_coconut_kwargs: _coconut.typing.Any):  #771 (line in Coconut source)
        """
    property :: HasCallStack => PropertyT IO () -> Property
    -- property can decorate a do block (without needing do):
    --  @property
    --  async def prop_reverse():
    --      xs = await forAll(Gen.list(Range.linear(0, 100), Gen.alpha))
    --      return reverse(reverse(xs)) === xs
    """  #771 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #771 (line in Coconut source)
else:  #771 (line in Coconut source)
    @_coconut_tco  #771 (line in Coconut source)
    @_coconut_match_params(('0 block', '0 m'))  #771 (line in Coconut source)
    def property(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #771 (line in Coconut source)
        """
    property :: HasCallStack => PropertyT IO () -> Property
    -- property can decorate a do block (without needing do):
    --  @property
    --  async def prop_reverse():
    --      xs = await forAll(Gen.list(Range.linear(0, 100), Gen.alpha))
    --      return reverse(reverse(xs)) === xs
    """  #771 (line in Coconut source)

        _coconut_match_check_5 = False  # type: _coconut.bool  #771 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #771 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #771 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #771 (line in Coconut source)
        if not _coconut_match_check_5:  #783 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #783 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("block" in _coconut_match_kwargs)):  #783 (line in Coconut source)
                _coconut_match_temp_17 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("block")  #783 (line in Coconut source)
                _coconut_match_set_name_block = _coconut_match_temp_17  #783 (line in Coconut source)
                if not _coconut_match_kwargs:  #783 (line in Coconut source)
                    _coconut_match_check_5 = True  #783 (line in Coconut source)
            if _coconut_match_check_5:  #783 (line in Coconut source)
                block = _coconut_match_set_name_block  #783 (line in Coconut source)
                if _inspect.iscoroutinefunction(block) or _inspect.isgeneratorfunction(block):  #785 (line in Coconut source)

                    return _coconut_tail_call_of(_of_action)(do(block))  #786 (line in Coconut source)
                else:  #785 (line in Coconut source)
                    _coconut_match_check_5 = False  #783 (line in Coconut source)

        if not _coconut_match_check_5:  #787 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #787 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("m" in _coconut_match_kwargs)):  #787 (line in Coconut source)
                _coconut_match_temp_18 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("m")  #787 (line in Coconut source)
                _coconut_match_set_name_m = _coconut_match_temp_18  #787 (line in Coconut source)
                if not _coconut_match_kwargs:  #787 (line in Coconut source)
                    _coconut_match_check_5 = True  #787 (line in Coconut source)
            if _coconut_match_check_5:  #787 (line in Coconut source)
                m = _coconut_match_set_name_m  #787 (line in Coconut source)
                if callable(m):  #787 (line in Coconut source)

                    return _coconut_tail_call_of(_of_action)(m)  #787 (line in Coconut source)
                else:  #787 (line in Coconut source)
                    _coconut_match_check_5 = False  #787 (line in Coconut source)

        if not _coconut_match_check_5:  #788 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #788 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("m" in _coconut_match_kwargs)):  #788 (line in Coconut source)
                _coconut_match_temp_19 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("m")  #788 (line in Coconut source)
                _coconut_match_set_name_m = _coconut_match_temp_19  #788 (line in Coconut source)
                if not _coconut_match_kwargs:  #788 (line in Coconut source)
                    _coconut_match_check_5 = True  #788 (line in Coconut source)
            if _coconut_match_check_5:  #788 (line in Coconut source)
                m = _coconut_match_set_name_m  #788 (line in Coconut source)

                return _coconut_tail_call_of(_of_action)(const(m))  #788 (line in Coconut source)



        if _coconut_match_check_5 is False:  #771 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def \\property', _coconut_match_args, _coconut_match_kwargs)  #771 (line in Coconut source)




def _of_action(block: _coconut.typing.Callable[[], T.Any]) -> Property:  #791 (line in Coconut source)
    # (called afresh for each test, inside the Try, in case it raises an exception)
    return Property(PropertyConfig(), PropertyT(_P.Try(_program_of(success.__bind__(lambda _: block())))).__bind__(  #793 (line in Coconut source)
        _coconut_lambda_partial(either, lambda err: _fail_at(raisedAt(err), _exception_message(err)), pure)))  #794 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_of_action)  #791 (line in Coconut source)


@_coconut_tco  #798 (line in Coconut source)
def mapConfig(func: _coconut.typing.Callable[[PropertyConfig], PropertyConfig], prop: Property) -> Property:  #798 (line in Coconut source)
    """
    mapConfig :: (PropertyConfig -> PropertyConfig) -> Property -> Property
    """  #801 (line in Coconut source)
    return _coconut_tail_call_of(prop._replace)(propertyConfig=func(prop.propertyConfig))  #802 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(mapConfig)  #798 (line in Coconut source)


@_coconut_tco  #805 (line in Coconut source)
def withTests(n: int, prop: Property) -> Property:  #805 (line in Coconut source)
    """
    withTests :: TestLimit -> Property -> Property
    -- how many tests have to pass (100 by default). Each of these can be a
    --  decorator above property: @withTests$(1000)
    """  #810 (line in Coconut source)
    return _coconut_tail_call_of(_with_criteria)(_coconut.operator.methodcaller("_replace", tests=n), prop)  #811 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(withTests)  #805 (line in Coconut source)


@_coconut_tco  #814 (line in Coconut source)
def _with_criteria(  #814 (line in Coconut source)
    func: _coconut.typing.Callable[[TerminationCriteria], TerminationCriteria],  #815 (line in Coconut source)
    prop: Property  #816 (line in Coconut source)
    ) -> Property:  #817 (line in Coconut source)
    return _coconut_tail_call_of(mapConfig)(  #818 (line in Coconut source)
        lambda config: config._replace(  #819 (line in Coconut source)
            propertyTerminationCriteria=func(config.propertyTerminationCriteria)),  #820 (line in Coconut source)
        prop)  #822 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_with_criteria)  #814 (line in Coconut source)


@_coconut_tco  #826 (line in Coconut source)
def withDiscards(n: int, prop: Property) -> Property:  #826 (line in Coconut source)
    """
    withDiscards :: DiscardLimit -> Property -> Property
    -- how many tests can be discarded before giving up (100 by default)
    """  #830 (line in Coconut source)
    return _coconut_tail_call_of(mapConfig)(_coconut.operator.methodcaller("_replace", propertyDiscardLimit=n), prop)  #831 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(withDiscards)  #826 (line in Coconut source)


@_coconut_tco  #834 (line in Coconut source)
def withShrinks(n: int, prop: Property) -> Property:  #834 (line in Coconut source)
    """
    withShrinks :: ShrinkLimit -> Property -> Property
    -- how many times to shrink before giving up (1000 by default)
    """  #838 (line in Coconut source)
    return _coconut_tail_call_of(mapConfig)(_coconut.operator.methodcaller("_replace", propertyShrinkLimit=n), prop)  #839 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(withShrinks)  #834 (line in Coconut source)


@_coconut_tco  #842 (line in Coconut source)
def withRetries(n: int, prop: Property) -> Property:  #842 (line in Coconut source)
    """
    withRetries :: ShrinkRetries -> Property -> Property
    -- how many times to try a shrink that passes again, for a test that
    --  doesn't always fail
    """  #847 (line in Coconut source)
    return _coconut_tail_call_of(mapConfig)(_coconut.operator.methodcaller("_replace", propertyShrinkRetries=n), prop)  #848 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(withRetries)  #842 (line in Coconut source)


@_coconut_tco  #851 (line in Coconut source)
def withSkip(skip: _coconut.typing.Union[Skip, str], prop: Property) -> Property:  #851 (line in Coconut source)
    """
    withSkip :: Skip -> Property -> Property
    """  #854 (line in Coconut source)
    return _coconut_tail_call_of(mapConfig)(_coconut.operator.methodcaller("_replace", propertySkip=toSkip(skip)), prop)  #855 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(withSkip)  #851 (line in Coconut source)


@_coconut_tco  #858 (line in Coconut source)
def withConfidence(confidence: int, prop: Property) -> Property:  #858 (line in Coconut source)
    """
    withConfidence :: Confidence -> Property -> Property
    -- how sure to be that coverage is met: 10**9 means a one in a billion
    --  chance of being wrong
    """  #863 (line in Coconut source)
    return _coconut_tail_call_of(_with_criteria)(_coconut_partial(_confident, confidence), prop)  #864 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(withConfidence)  #858 (line in Coconut source)


if TYPE_CHECKING:  #867 (line in Coconut source)
    def _confident(confidence: int, criteria: TerminationCriteria) -> TerminationCriteria:  #867 (line in Coconut source)

        if _coconut.isinstance(criteria, EarlyTermination):  #869 (line in Coconut source)
            tests = criteria.tests  #869 (line in Coconut source)
            return EarlyTermination(confidence, tests)  #869 (line in Coconut source)
        return NoEarlyTermination(confidence, criteria.tests)  #870 (line in Coconut source)


else:  #867 (line in Coconut source)
    @_coconut_match_params('0 confidence, criteria', {"confidence": 'int', "criteria": 'TerminationCriteria', "return": 'TerminationCriteria'})  #867 (line in Coconut source)
    def _confident(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #867 (line in Coconut source)

        _coconut_match_check_6 = False  # type: _coconut.bool  #867 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #867 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #867 (line in Coconut source)
        if not _coconut_match_check_6:  #869 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("confidence" not in _coconut_match_kwargs):  #869 (line in Coconut source)
                _coconut_match_set_name_confidence = _coconut_match_args[0]  #869 (line in Coconut source)
                _coconut_match_temp_20 = _coconut_match_args[1]  #869 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_20, EarlyTermination):  #869 (line in Coconut source)
                    _coconut_match_temp_21 = _coconut_match_temp_20 if _coconut_type(_coconut_match_temp_20) is EarlyTermination and _coconut.len(_coconut_match_temp_20) == 2 else _coconut_match_data_fields(_coconut_match_temp_20, EarlyTermination, 'EarlyTermination', 2)  #869 (line in Coconut source)
                    if _coconut_match_temp_21 is not None:  #869 (line in Coconut source)
                        _coconut_match_set_name_tests = _coconut_match_temp_21[1]  #869 (line in Coconut source)
                        if not _coconut_match_kwargs:  #869 (line in Coconut source)
                            _coconut_match_check_6 = True  #869 (line in Coconut source)
            if _coconut_match_check_6:  #869 (line in Coconut source)
                confidence = _coconut_match_set_name_confidence  #869 (line in Coconut source)
                tests = _coconut_match_set_name_tests  #869 (line in Coconut source)

                return EarlyTermination(confidence, tests)  #869 (line in Coconut source)

        if not _coconut_match_check_6:  #870 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("confidence" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("criteria" in _coconut_match_kwargs)):  #870 (line in Coconut source)
                _coconut_match_temp_22 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("confidence")  #870 (line in Coconut source)
                _coconut_match_temp_23 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("criteria")  #870 (line in Coconut source)
                _coconut_match_set_name_confidence = _coconut_match_temp_22  #870 (line in Coconut source)
                _coconut_match_set_name_criteria = _coconut_match_temp_23  #870 (line in Coconut source)
                if not _coconut_match_kwargs:  #870 (line in Coconut source)
                    _coconut_match_check_6 = True  #870 (line in Coconut source)
            if _coconut_match_check_6:  #870 (line in Coconut source)
                confidence = _coconut_match_set_name_confidence  #870 (line in Coconut source)
                criteria = _coconut_match_set_name_criteria  #870 (line in Coconut source)

                return NoEarlyTermination(confidence, criteria.tests)  #870 (line in Coconut source)



        if _coconut_match_check_6 is False:  #867 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _confident', _coconut_match_args, _coconut_match_kwargs)  #867 (line in Coconut source)




@_coconut_tco  #873 (line in Coconut source)
def verifiedTermination(prop: Property) -> Property:  #873 (line in Coconut source)
    """
    verifiedTermination :: Property -> Property
    -- runs until it's sure whether the coverage is met, and no longer
    """  #877 (line in Coconut source)
    return _coconut_tail_call_of(_with_criteria)(  #878 (line in Coconut source)
        lambda criteria: EarlyTermination(criteria.confidence or 10**9, criteria.tests), prop)  #879 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(verifiedTermination)  #873 (line in Coconut source)


__all__ = [  #883 (line in Coconut source)
    "Label",  #884 (line in Coconut source)
    "Log",  #885 (line in Coconut source)
    "Diff",  #886 (line in Coconut source)
    "Failure",  #887 (line in Coconut source)
    "PropertyT",  #888 (line in Coconut source)
    "TestT",  #889 (line in Coconut source)
    "asPropertyT",  #890 (line in Coconut source)
    "test",  #891 (line in Coconut source)
    "failWith",  #892 (line in Coconut source)
    "failure",  #893 (line in Coconut source)
    "success",  #894 (line in Coconut source)
    "failException",  #895 (line in Coconut source)
    "failDiff",  #896 (line in Coconut source)
    "assert_",  #897 (line in Coconut source)
    "diff",  #898 (line in Coconut source)
    "eval",  #899 (line in Coconut source)
    "evalNF",  #900 (line in Coconut source)
    "evalM",  #901 (line in Coconut source)
    "evalIO",  #902 (line in Coconut source)
    "evalEither",  #903 (line in Coconut source)
    "evalEitherM",  #904 (line in Coconut source)
    "evalExceptT",  #905 (line in Coconut source)
    "evalMaybe",  #906 (line in Coconut source)
    "evalMaybeM",  #907 (line in Coconut source)
    "annotate",  #908 (line in Coconut source)
    "annotateShow",  #909 (line in Coconut source)
    "footnote",  #910 (line in Coconut source)
    "footnoteShow",  #911 (line in Coconut source)
    "forAllWith",  #912 (line in Coconut source)
    "forAll",  #913 (line in Coconut source)
    "forAllT",  #914 (line in Coconut source)
    "forAllWithT",  #915 (line in Coconut source)
    "discard",  #916 (line in Coconut source)
    "cover",  #917 (line in Coconut source)
    "classify",  #918 (line in Coconut source)
    "label",  #919 (line in Coconut source)
    "collect",  #920 (line in Coconut source)
    "journalCoverage",  #921 (line in Coconut source)
    "combineCoverage",  #922 (line in Coconut source)
    "coverPercentage",  #923 (line in Coconut source)
    "labelCovered",  #924 (line in Coconut source)
    "coverageFailures",  #925 (line in Coconut source)
    "coverageSuccess",  #926 (line in Coconut source)
    "confidenceSuccess",  #927 (line in Coconut source)
    "confidenceFailure",  #928 (line in Coconut source)
    "wilsonBounds",  #929 (line in Coconut source)
    "Skip",  #930 (line in Coconut source)
    "skipCompress",  #931 (line in Coconut source)
    "shrinkPathCompress",  #932 (line in Coconut source)
    "skipDecompress",  #933 (line in Coconut source)
    "shrinkPathDecompress",  #934 (line in Coconut source)
    "toSkip",  #935 (line in Coconut source)
    "TerminationCriteria",  #936 (line in Coconut source)
    "PropertyConfig",  #937 (line in Coconut source)
    "Property",  #938 (line in Coconut source)
    "Group",  #939 (line in Coconut source)
    "property",  #940 (line in Coconut source)
    "mapConfig",  #941 (line in Coconut source)
    "withTests",  #942 (line in Coconut source)
    "withDiscards",  #943 (line in Coconut source)
    "withShrinks",  #944 (line in Coconut source)
    "withRetries",  #945 (line in Coconut source)
    "withSkip",  #946 (line in Coconut source)
    "withConfidence",  #947 (line in Coconut source)
    "verifiedTermination",  #948 (line in Coconut source)
    "Annotation",  #949 (line in Coconut source)
    "Footnote",  #950 (line in Coconut source)
    "Labelled",  #951 (line in Coconut source)
    "SkipNothing",  #952 (line in Coconut source)
    "SkipToTest",  #953 (line in Coconut source)
    "SkipToShrink",  #954 (line in Coconut source)
    "EarlyTermination",  #955 (line in Coconut source)
    "NoEarlyTermination",  #956 (line in Coconut source)
    "NoConfidenceTermination",  #957 (line in Coconut source)
    "PropertyName",  #958 (line in Coconut source)
    "GroupName",  #959 (line in Coconut source)
    "LabelName",  #960 (line in Coconut source)
    "CoverPercentage",  #961 (line in Coconut source)
    "Coverage",  #962 (line in Coconut source)
    "Test", "_coconut_op_U3d_U3d_U3d", "_coconut_op_U2f_U3d_U3d"]  #963 (line in Coconut source)
