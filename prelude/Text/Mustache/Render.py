#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x4e6960d2

# Compiled with Coconut version 3.4.0-post_dev39
# This file was compiled from ../../../prelude-source/Text/Mustache/Render.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Text.Mustache.Render: filling mustache templates in.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev39', '39', True)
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
        raise _coconut.ImportError(_coconut.str(_coconut_imp_err))  #5 (line in Coconut source)

from prelude.base.classes import bind  #7 (line in Coconut source)
from prelude.base.show import show as _show  #8 (line in Coconut source)
from prelude.base.types import Just  #9 (line in Coconut source)
from prelude.base.types import Maybe  #9 (line in Coconut source)
from prelude.base.types import Nothing  #9 (line in Coconut source)
from prelude.base.types import Unit  #9 (line in Coconut source)
from prelude.base.types import nothing  #9 (line in Coconut source)
from prelude.Data.List import mapAccumL  #10 (line in Coconut source)
from prelude.Data.Scientific import Scientific  #11 (line in Coconut source)
from prelude.Data.Scientific import floatingOrInteger  #11 (line in Coconut source)
from prelude.Text.Mustache.Types import Array  #12 (line in Coconut source)
from prelude.Text.Mustache.Types import Bool  #12 (line in Coconut source)
from prelude.Text.Mustache.Types import Context  #12 (line in Coconut source)
from prelude.Text.Mustache.Types import Implicit  #12 (line in Coconut source)
from prelude.Text.Mustache.Types import InvertedSection  #12 (line in Coconut source)
from prelude.Text.Mustache.Types import Key  #12 (line in Coconut source)
from prelude.Text.Mustache.Types import Lambda  #12 (line in Coconut source)
from prelude.Text.Mustache.Types import NamedData  #12 (line in Coconut source)
from prelude.Text.Mustache.Types import Node  #12 (line in Coconut source)
from prelude.Text.Mustache.Types import Null  #12 (line in Coconut source)
from prelude.Text.Mustache.Types import Number  #12 (line in Coconut source)
from prelude.Text.Mustache.Types import Object  #12 (line in Coconut source)
from prelude.Text.Mustache.Types import Partial  #12 (line in Coconut source)
from prelude.Text.Mustache.Types import STree  #12 (line in Coconut source)
from prelude.Text.Mustache.Types import Section  #12 (line in Coconut source)
from prelude.Text.Mustache.Types import String  #12 (line in Coconut source)
from prelude.Text.Mustache.Types import SubM  #12 (line in Coconut source)
from prelude.Text.Mustache.Types import Template  #12 (line in Coconut source)
from prelude.Text.Mustache.Types import TemplateCache  #12 (line in Coconut source)
from prelude.Text.Mustache.Types import TextBlock  #12 (line in Coconut source)
from prelude.Text.Mustache.Types import Value  #12 (line in Coconut source)
from prelude.Text.Mustache.Types import Variable  #12 (line in Coconut source)
from prelude.Text.Mustache.Types import _Pieces  #12 (line in Coconut source)
from prelude.Text.Mustache.Types import toMustache  #12 (line in Coconut source)


class _coconut_union_SubstitutionError(_coconut.union_base):  #40 (line in Coconut source)
    """
    data SubstitutionError
        = VariableNotFound [Key]
        | InvalidImplicitSectionContextType String
        | InvertedImplicitSection
        | SectionTargetNotFound [Key]
        | PartialNotFound FilePath
        | DirectlyRenderedValue Value
    """  #49 (line in Coconut source)
    __slots__ = ()  #40 (line in Coconut source)
    if TYPE_CHECKING:  #40 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[VariableNotFound], _coconut.typing.Type[InvalidImplicitSectionContextType], _coconut.typing.Type[InvertedImplicitSection], _coconut.typing.Type[SectionTargetNotFound], _coconut.typing.Type[PartialNotFound], _coconut.typing.Type[DirectlyRenderedValue]], ...]]'  #40 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_SubstitutionError]]'  #40 (line in Coconut source)
    else:  #40 (line in Coconut source)
        _coconut_union_variants = ('VariableNotFound', 'InvalidImplicitSectionContextType', 'InvertedImplicitSection', 'SectionTargetNotFound', 'PartialNotFound', 'DirectlyRenderedValue')  #40 (line in Coconut source)
_coconut.class_named(_coconut_py_str('SubstitutionError'))(_coconut_union_SubstitutionError)  #40 (line in Coconut source)
class VariableNotFound(_coconut_union_SubstitutionError, _coconut.typing.NamedTuple("VariableNotFound", [("keys", 'T.List[Key]')]), _coconut.union_variant):  #50 (line in Coconut source)
    __slots__ = ()  #50 (line in Coconut source)
    _coconut_is_data = True  #50 (line in Coconut source)
    __match_args__ = ('keys',)  #50 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #50 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #50 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #50 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #50 (line in Coconut source)
    def __eq__(self, other):  #50 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #50 (line in Coconut source)
    def __hash__(self):  #50 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #50 (line in Coconut source)
    if not TYPE_CHECKING:  #50 (line in Coconut source)
        keys: T.List[Key]  #50 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #50 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #50 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #50 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #50 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #50 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (keys,) = _coconut.data_field_getters(1)  #50 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #50 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('keys',))  #50 (line in Coconut source)
class InvalidImplicitSectionContextType(_coconut_union_SubstitutionError, _coconut.typing.NamedTuple("InvalidImplicitSectionContextType", [("kind", 'str')]), _coconut.union_variant):  #51 (line in Coconut source)
    __slots__ = ()  #51 (line in Coconut source)
    _coconut_is_data = True  #51 (line in Coconut source)
    __match_args__ = ('kind',)  #51 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #51 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #51 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #51 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #51 (line in Coconut source)
    def __eq__(self, other):  #51 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #51 (line in Coconut source)
    def __hash__(self):  #51 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #51 (line in Coconut source)
    if not TYPE_CHECKING:  #51 (line in Coconut source)
        kind: str  #51 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #51 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #51 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #51 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #51 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #51 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (kind,) = _coconut.data_field_getters(1)  #51 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #51 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('kind',))  #51 (line in Coconut source)
class InvertedImplicitSection(_coconut_union_SubstitutionError, _coconut.collections.namedtuple("InvertedImplicitSection", ()), _coconut.union_variant):  #52 (line in Coconut source)
    __slots__ = ()  #52 (line in Coconut source)
    _coconut_is_data = True  #52 (line in Coconut source)
    __match_args__ = ()  #52 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #52 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #52 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #52 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #52 (line in Coconut source)
    def __eq__(self, other):  #52 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #52 (line in Coconut source)
    def __hash__(self):  #52 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #52 (line in Coconut source)
    if not TYPE_CHECKING:  #52 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #52 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #52 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #52 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #52 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #52 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #52 (line in Coconut source)

class SectionTargetNotFound(_coconut_union_SubstitutionError, _coconut.typing.NamedTuple("SectionTargetNotFound", [("keys", 'T.List[Key]')]), _coconut.union_variant):  #53 (line in Coconut source)
    __slots__ = ()  #53 (line in Coconut source)
    _coconut_is_data = True  #53 (line in Coconut source)
    __match_args__ = ('keys',)  #53 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #53 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #53 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #53 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #53 (line in Coconut source)
    def __eq__(self, other):  #53 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #53 (line in Coconut source)
    def __hash__(self):  #53 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #53 (line in Coconut source)
    if not TYPE_CHECKING:  #53 (line in Coconut source)
        keys: T.List[Key]  #53 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #53 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #53 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #53 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #53 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #53 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (keys,) = _coconut.data_field_getters(1)  #53 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #53 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('keys',))  #53 (line in Coconut source)
class PartialNotFound(_coconut_union_SubstitutionError, _coconut.typing.NamedTuple("PartialNotFound", [("name", 'str')]), _coconut.union_variant):  #54 (line in Coconut source)
    __slots__ = ()  #54 (line in Coconut source)
    _coconut_is_data = True  #54 (line in Coconut source)
    __match_args__ = ('name',)  #54 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #54 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #54 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #54 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #54 (line in Coconut source)
    def __eq__(self, other):  #54 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #54 (line in Coconut source)
    def __hash__(self):  #54 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #54 (line in Coconut source)
    if not TYPE_CHECKING:  #54 (line in Coconut source)
        name: str  #54 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #54 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #54 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #54 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #54 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #54 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (name,) = _coconut.data_field_getters(1)  #54 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #54 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('name',))  #54 (line in Coconut source)
class DirectlyRenderedValue(_coconut_union_SubstitutionError, _coconut.typing.NamedTuple("DirectlyRenderedValue", [("value", 'Value')]), _coconut.union_variant):  #55 (line in Coconut source)
    __slots__ = ()  #55 (line in Coconut source)
    _coconut_is_data = True  #55 (line in Coconut source)
    __match_args__ = ('value',)  #55 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #55 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #55 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #55 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #55 (line in Coconut source)
    def __eq__(self, other):  #55 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #55 (line in Coconut source)
    def __hash__(self):  #55 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #55 (line in Coconut source)
    if not TYPE_CHECKING:  #55 (line in Coconut source)
        value: Value  #55 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #55 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #55 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #55 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #55 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #55 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (value,) = _coconut.data_field_getters(1)  #55 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #55 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('value',))  #55 (line in Coconut source)


if TYPE_CHECKING:  #40 (line in Coconut source)
    SubstitutionError = VariableNotFound | InvalidImplicitSectionContextType | InvertedImplicitSection | SectionTargetNotFound | PartialNotFound | DirectlyRenderedValue  #40 (line in Coconut source)
else:  #40 (line in Coconut source)
    _coconut_union_SubstitutionError.__union_variants__ = (VariableNotFound, InvalidImplicitSectionContextType, InvertedImplicitSection, SectionTargetNotFound, PartialNotFound, DirectlyRenderedValue)  #40 (line in Coconut source)
    _coconut_union_SubstitutionError.__union__ = _coconut_union_SubstitutionError  #40 (line in Coconut source)
    SubstitutionError = _coconut_union_SubstitutionError  #40 (line in Coconut source)

@_coconut_tco  #58 (line in Coconut source)
def substitute(template: Template, x: T.Any) -> str:  #58 (line in Coconut source)
    """
    substitute :: ToMustache k => Template -> k -> Text
    -- the template filled in with x, and with nothing where that has no value
    """  #62 (line in Coconut source)
    return _coconut_tail_call_of(substituteValue)(template, toMustache(x))  #63 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(substitute)  #58 (line in Coconut source)


@_coconut_tco  #66 (line in Coconut source)
def checkedSubstitute(template: Template, x: T.Any) -> (_coconut.typing.Tuple[T.List[SubstitutionError], str]):  #66 (line in Coconut source)
    """
    checkedSubstitute :: ToMustache k => Template -> k -> ([SubstitutionError], Text)
    -- with what went wrong
    """  #70 (line in Coconut source)
    return _coconut_tail_call_of(checkedSubstituteValue)(template, toMustache(x))  #71 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(checkedSubstitute)  #66 (line in Coconut source)


def substituteValue(template: Template, value: Value) -> str:  #74 (line in Coconut source)
    """
    substituteValue :: Template -> Value -> Text
    """  #77 (line in Coconut source)
    return checkedSubstituteValue(template, value)[1]  #78 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(substituteValue)  #74 (line in Coconut source)


@_coconut_tco  #81 (line in Coconut source)
def checkedSubstituteValue(template: Template, value: Value) -> (_coconut.typing.Tuple[T.List[SubstitutionError], str]):  #81 (line in Coconut source)
    """
    checkedSubstituteValue :: Template -> Value -> ([SubstitutionError], Text)
    """  #84 (line in Coconut source)
    return _coconut_tail_call_of(_separated)(_render(template.ast, Context([], value), template.partials))  #85 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(checkedSubstituteValue)  #81 (line in Coconut source)


def _separated(pieces: _Pieces) -> (_coconut.typing.Tuple[T.List[SubstitutionError], str]):  #88 (line in Coconut source)
    _coconut_where_everything_0 = list(pieces)  #90 (line in Coconut source)


    return ([x for x in _coconut_where_everything_0 if not (isinstance)(x, str)], "".join((x for x in _coconut_where_everything_0 if (isinstance)(x, str))))  #89 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_separated)  #88 (line in Coconut source)


def _render(nodes: STree, ctx: Context, partials: TemplateCache) -> _Pieces:  #93 (line in Coconut source)
    """The pieces of text that some nodes turn into, and the errors, in order."""  #94 (line in Coconut source)
    return flatten(map(_coconut_complex_partial(_node, {1: ctx, 2: partials}, 3, ()), nodes))  #95 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_render)  #93 (line in Coconut source)


@_coconut_tco  #98 (line in Coconut source)
def _enter(ctx: Context, focus: Value, *between: Value) -> Context:  #98 (line in Coconut source)
    """The context inside of a section."""  #99 (line in Coconut source)
    return _coconut_tail_call_of(Context)([*between, ctx.focus, *ctx.parents], focus)  #100 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_enter)  #98 (line in Coconut source)


if TYPE_CHECKING:  #103 (line in Coconut source)
    @_coconut_tco  #103 (line in Coconut source)
    def _node(node: Node, ctx: Context, partials: TemplateCache) -> _Pieces:  #103 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_0() -> None:  #103 (line in Coconut source)
            if _coconut.isinstance(node, _coconut.unhandled_data_type(TextBlock, 1)[0] or TextBlock) or _coconut.isinstance(node, _coconut.unhandled_data_type(Partial, 2)[0] or Partial) or _coconut.isinstance(node, _coconut.unhandled_data_type(Section, 2)[0] or Section) and (_coconut.isinstance(node, _coconut.unhandled_data_type(InvertedSection, 2)[0] or InvertedSection) or _coconut.isinstance(node, _coconut.unhandled_data_type(Variable, 2)[0] or Variable)) or _coconut.isinstance(node, _coconut.unhandled_data_type(InvertedSection, 2)[0] or InvertedSection) and _coconut.isinstance(node, _coconut.unhandled_data_type(Variable, 2)[0] or Variable):  #103 (line in Coconut source)
                pass  #103 (line in Coconut source)
            elif _coconut.isinstance(node, _coconut.unhandled_data_type(Section, 2)[0] or Section):  #103 (line in Coconut source)
                _coconut.match_unhandled(node)  #103 (line in Coconut source)
                _coconut_exhaustiveness_field_0 = _coconut.fields_of(Section)(node)[0]  #103 (line in Coconut source)
                if _coconut.isinstance(_coconut_exhaustiveness_field_0, _coconut.unhandled_data_type(NamedData, 1)[0] or NamedData):  #103 (line in Coconut source)
                    pass  #103 (line in Coconut source)
                elif _coconut.isinstance(_coconut_exhaustiveness_field_0, _coconut.unhandled_data_type(Implicit, 0)[0] or Implicit):  #103 (line in Coconut source)
                    _coconut.match_unhandled(_coconut_exhaustiveness_field_0)  #103 (line in Coconut source)
                    if _coconut.isinstance(ctx, _coconut.unhandled_data_type(Context, 2)[0] or Context):  #103 (line in Coconut source)
                        pass  #103 (line in Coconut source)
                    else:  #103 (line in Coconut source)
                        _coconut.match_must_be_total(ctx)  #103 (line in Coconut source)
                else:  #103 (line in Coconut source)
                    _coconut.match_must_be_total(_coconut_exhaustiveness_field_0)  #103 (line in Coconut source)
            elif _coconut.isinstance(node, _coconut.unhandled_data_type(InvertedSection, 2)[0] or InvertedSection):  #103 (line in Coconut source)
                _coconut.match_unhandled(node)  #103 (line in Coconut source)
                _coconut_exhaustiveness_field_1 = _coconut.fields_of(InvertedSection)(node)[0]  #103 (line in Coconut source)
                if _coconut.isinstance(_coconut_exhaustiveness_field_1, _coconut.unhandled_data_type(Implicit, 0)[0] or Implicit) or _coconut.isinstance(_coconut_exhaustiveness_field_1, _coconut.unhandled_data_type(NamedData, 1)[0] or NamedData):  #103 (line in Coconut source)
                    pass  #103 (line in Coconut source)
                else:  #103 (line in Coconut source)
                    _coconut.match_must_be_total(_coconut_exhaustiveness_field_1)  #103 (line in Coconut source)
            elif _coconut.isinstance(node, _coconut.unhandled_data_type(Variable, 2)[0] or Variable):  #103 (line in Coconut source)
                _coconut.match_unhandled(node)  #103 (line in Coconut source)
                _coconut_exhaustiveness_field_2 = _coconut.fields_of(Variable)(node)[1]  #103 (line in Coconut source)
                if _coconut.isinstance(_coconut_exhaustiveness_field_2, _coconut.unhandled_data_type(Implicit, 0)[0] or Implicit) or _coconut.isinstance(_coconut_exhaustiveness_field_2, _coconut.unhandled_data_type(NamedData, 1)[0] or NamedData):  #103 (line in Coconut source)
                    pass  #103 (line in Coconut source)
                else:  #103 (line in Coconut source)
                    _coconut.match_must_be_total(_coconut_exhaustiveness_field_2)  #103 (line in Coconut source)
            else:  #103 (line in Coconut source)
                _coconut.match_must_be_total(node)  #103 (line in Coconut source)
        _coconut_case_fields_0 = _coconut_match_fields(None, TextBlock, 'TextBlock', 1)  # type: _coconut_matched_fields  #105 (line in Coconut source)
        _coconut_case_fields_1 = _coconut_match_fields(None, Section, 'Section', 2)  # type: _coconut_matched_fields  #106 (line in Coconut source)
        _coconut_case_fields_2 = _coconut_match_fields(None, Implicit, 'Implicit', 0)  # type: _coconut_matched_fields  #106 (line in Coconut source)
        _coconut_case_fields_3 = _coconut_match_fields(None, Context, 'Context', 2)  # type: _coconut_matched_fields  #106 (line in Coconut source)
        _coconut_case_fields_4 = _coconut_match_fields(None, Section, 'Section', 2)  # type: _coconut_matched_fields  #111 (line in Coconut source)
        _coconut_case_fields_5 = _coconut_match_fields(None, NamedData, 'NamedData', 1)  # type: _coconut_matched_fields  #111 (line in Coconut source)
        _coconut_case_fields_6 = _coconut_match_fields(None, InvertedSection, 'InvertedSection', 2)  # type: _coconut_matched_fields  #114 (line in Coconut source)
        _coconut_case_fields_7 = _coconut_match_fields(None, Implicit, 'Implicit', 0)  # type: _coconut_matched_fields  #114 (line in Coconut source)
        _coconut_case_fields_8 = _coconut_match_fields(None, InvertedSection, 'InvertedSection', 2)  # type: _coconut_matched_fields  #115 (line in Coconut source)
        _coconut_case_fields_9 = _coconut_match_fields(None, NamedData, 'NamedData', 1)  # type: _coconut_matched_fields  #115 (line in Coconut source)
        _coconut_case_fields_10 = _coconut_match_fields(None, Variable, 'Variable', 2)  # type: _coconut_matched_fields  #118 (line in Coconut source)
        _coconut_case_fields_11 = _coconut_match_fields(None, Implicit, 'Implicit', 0)  # type: _coconut_matched_fields  #118 (line in Coconut source)
        _coconut_case_fields_12 = _coconut_match_fields(None, Variable, 'Variable', 2)  # type: _coconut_matched_fields  #121 (line in Coconut source)
        _coconut_case_fields_13 = _coconut_match_fields(None, NamedData, 'NamedData', 1)  # type: _coconut_matched_fields  #121 (line in Coconut source)
        _coconut_case_fields_14 = _coconut_match_fields(None, Partial, 'Partial', 2)  # type: _coconut_matched_fields  #123 (line in Coconut source)
        _coconut_case_fields_15 = _coconut_match_fields(None, Partial, 'Partial', 2)  # type: _coconut_matched_fields  #124 (line in Coconut source)
        if _coconut.isinstance(node, TextBlock):  #105 (line in Coconut source)
            text = _coconut.fields_of(TextBlock)(node)[0]  #105 (line in Coconut source)
            return [text,]  #105 (line in Coconut source)
        _coconut_case_instance_0 = _coconut.instance_of(Implicit, _coconut.typing.cast(Implicit, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #106 (line in Coconut source)
        if _coconut.isinstance(node, Section) and _coconut.isinstance(ctx, Context) and _coconut.bool():  #107 (line in Coconut source)
            _coconut_case_item_0 = _coconut.fields_of(Section)(node)[0]  #107 (line in Coconut source)
            assert _coconut.is_instance(_coconut_case_item_0, _coconut_case_instance_0)  #107 (line in Coconut source)
            _coconut_case_body_0 = _coconut.fields_of(Section)(node)[1]  #107 (line in Coconut source)
            focus = _coconut.fields_of(Context)(ctx)[1]  #108 (line in Coconut source)
            _coconut_case_ctx_0 = ctx  #110 (line in Coconut source)
            return _implicit_section(focus, _coconut_case_body_0, _coconut_case_ctx_0, partials)  #110 (line in Coconut source)
        if _coconut.isinstance(node, Section) and _coconut.bool():  #111 (line in Coconut source)
            _coconut_case_ctx_1 = _coconut_sentinel  #111 (line in Coconut source)
            _coconut_case_item_1 = _coconut.fields_of(Section)(node)[0]  #111 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_1, NamedData)  #111 (line in Coconut source)
            _coconut_case_keys_0 = _coconut.fields_of(NamedData)(_coconut_case_item_1)[0]  #111 (line in Coconut source)
            _coconut_case_body_1 = _coconut.fields_of(Section)(node)[1]  #111 (line in Coconut source)
            return _section(  #111 (line in Coconut source)
                _coconut_case_keys_0, _search(_coconut_case_keys_0, _coconut_case_ctx_1), _coconut_case_body_1, _coconut_case_ctx_1, partials)  #112 (line in Coconut source)
        _coconut_case_instance_1 = _coconut.instance_of(Implicit, _coconut.typing.cast(Implicit, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #114 (line in Coconut source)
        if _coconut.isinstance(node, InvertedSection) and _coconut.bool():  #114 (line in Coconut source)
            _coconut_case_item_2 = _coconut.fields_of(InvertedSection)(node)[0]  #114 (line in Coconut source)
            assert _coconut.is_instance(_coconut_case_item_2, _coconut_case_instance_1)  #114 (line in Coconut source)
            return [InvertedImplicitSection(),]  #114 (line in Coconut source)
        if _coconut.isinstance(node, InvertedSection) and _coconut.bool():  #115 (line in Coconut source)
            _coconut_case_ctx_2 = _coconut_sentinel  #115 (line in Coconut source)
            _coconut_case_item_3 = _coconut.fields_of(InvertedSection)(node)[0]  #115 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_3, NamedData)  #115 (line in Coconut source)
            _coconut_case_keys_1 = _coconut.fields_of(NamedData)(_coconut_case_item_3)[0]  #115 (line in Coconut source)
            _coconut_case_body_2 = _coconut.fields_of(InvertedSection)(node)[1]  #115 (line in Coconut source)
            return _render(_coconut_case_body_2, _coconut_case_ctx_2, partials) if _is_empty(_search(_coconut_case_keys_1, _coconut_case_ctx_2)) else []  #116 (line in Coconut source)
# (Haskell doesn't escape these, unlike mustache's specification)
        _coconut_case_instance_2 = _coconut.instance_of(Implicit, _coconut.typing.cast(Implicit, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #118 (line in Coconut source)
        if _coconut.isinstance(node, Variable) and _coconut.bool():  #118 (line in Coconut source)
            _coconut_case_escaped_0 = _coconut_sentinel  #118 (line in Coconut source)
            _coconut_case_item_4 = _coconut.fields_of(Variable)(node)[1]  #118 (line in Coconut source)
            assert _coconut.is_instance(_coconut_case_item_4, _coconut_case_instance_2)  #118 (line in Coconut source)
            return _variable(  #118 (line in Coconut source)
                [], _coconut_case_escaped_0, Just(ctx.focus), ctx, partials)  #119 (line in Coconut source)
        if _coconut.isinstance(node, Variable) and _coconut.bool():  #121 (line in Coconut source)
            _coconut_case_escaped_1 = _coconut_sentinel  #121 (line in Coconut source)
            _coconut_case_item_5 = _coconut.fields_of(Variable)(node)[1]  #121 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_5, NamedData)  #121 (line in Coconut source)
            _coconut_case_keys_2 = _coconut.fields_of(NamedData)(_coconut_case_item_5)[0]  #121 (line in Coconut source)
            return _variable(_coconut_case_keys_2, _coconut_case_escaped_1, _search(_coconut_case_keys_2, ctx), ctx, partials)  #122 (line in Coconut source)
        if _coconut.isinstance(node, Partial):  #123 (line in Coconut source)
            _coconut_case_name_0 = _coconut_sentinel  #123 (line in Coconut source)
            if _coconut_case_name_0 not in partials:  #123 (line in Coconut source)
                return [PartialNotFound(_coconut_case_name_0),]  #123 (line in Coconut source)
        if _coconut.isinstance(node, Partial):  #124 (line in Coconut source)
            indentation = _coconut_case_name_1 = _coconut_sentinel  #124 (line in Coconut source)
            return _render(  #125 (line in Coconut source)
                _indented(indentation, partials[_coconut_case_name_1].ast),  #126 (line in Coconut source)
                ctx,  #127 (line in Coconut source)
                {**partials, **partials[_coconut_case_name_1].partials})  #128 (line in Coconut source)


        raise _coconut.NotImplementedError  #103 (line in Coconut source)
else:  #103 (line in Coconut source)
    @_coconut_tco  #103 (line in Coconut source)
    @_coconut_match_params('1 node, ctx, partials', {"node": 'Node', "ctx": 'Context', "partials": 'TemplateCache', "return": '_Pieces'})  #104 (line in Coconut source)
    def _node(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #103 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #103 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #103 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #103 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #103 (line in Coconut source)
        if not _coconut_match_check_0:  #105 (line in Coconut source)
            if _coconut_match_args_len == 3:  #105 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[0]  #105 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_0, TextBlock):  #105 (line in Coconut source)
                    _coconut_match_temp_1 = _coconut_match_fields(_coconut_match_temp_0, TextBlock, 'TextBlock', 1)  # type: _coconut_matched_fields  #105 (line in Coconut source)
                    if _coconut_match_temp_1 is not None:  #105 (line in Coconut source)
                        _coconut_match_set_name_text = _coconut_match_temp_1[0]  #105 (line in Coconut source)
                        if not _coconut_match_kwargs:  #105 (line in Coconut source)
                            _coconut_match_check_0 = True  #105 (line in Coconut source)
            if _coconut_match_check_0:  #105 (line in Coconut source)
                text = _coconut_match_set_name_text  #105 (line in Coconut source)

                return [text,]  #105 (line in Coconut source)

        if not _coconut_match_check_0:  #106 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #106 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 1) != ("ctx" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("partials" in _coconut_match_kwargs)):  #106 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_args[0]  #106 (line in Coconut source)
                _coconut_match_temp_3 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("ctx")  #106 (line in Coconut source)
                _coconut_match_temp_4 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("partials")  #106 (line in Coconut source)
                if (  #106 (line in Coconut source)
                    _coconut.isinstance(_coconut_match_temp_2, Section)) and (_coconut.isinstance(_coconut_match_temp_3, Context)):  #107 (line in Coconut source)
                    _coconut_match_temp_5 = _coconut_match_fields(_coconut_match_temp_2, Section, 'Section', 2)  # type: _coconut_matched_fields  #106 (line in Coconut source)
                    _coconut_match_set_name_ctx = _coconut_match_temp_3  #106 (line in Coconut source)
                    _coconut_match_temp_6 = _coconut_match_fields(_coconut_match_temp_3, Context, 'Context', 2)  # type: _coconut_matched_fields  #106 (line in Coconut source)
                    _coconut_match_set_name_partials = _coconut_match_temp_4  #106 (line in Coconut source)
                    if (_coconut_match_temp_5 is not None) and (_coconut_match_temp_6 is not None):  #106 (line in Coconut source)
                        _coconut_match_temp_7 = _coconut_match_temp_5[0]  #106 (line in Coconut source)
                        _coconut_match_set_name_body = _coconut_match_temp_5[1]  #106 (line in Coconut source)
                        _coconut_match_set_name_focus = _coconut_match_temp_6[1]  #106 (line in Coconut source)
                        if _coconut.isinstance(_coconut_match_temp_7, Implicit):  #106 (line in Coconut source)
                            _coconut_match_temp_8 = _coconut_match_fields(_coconut_match_temp_7, Implicit, 'Implicit', 0)  # type: _coconut_matched_fields  #106 (line in Coconut source)
                            if _coconut_match_temp_8 is not None:  #106 (line in Coconut source)
                                if not _coconut_match_kwargs:  #106 (line in Coconut source)
                                    _coconut_match_check_0 = True  #106 (line in Coconut source)
            if _coconut_match_check_0:  #106 (line in Coconut source)
                body = _coconut_match_set_name_body  #106 (line in Coconut source)
                ctx = _coconut_match_set_name_ctx  #106 (line in Coconut source)
                focus = _coconut_match_set_name_focus  #106 (line in Coconut source)
                partials = _coconut_match_set_name_partials  #106 (line in Coconut source)

                return _coconut_tail_call_of(_implicit_section)(focus, body, ctx, partials)  #110 (line in Coconut source)

        if not _coconut_match_check_0:  #111 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #111 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 1) != ("ctx" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("partials" in _coconut_match_kwargs)):  #111 (line in Coconut source)
                _coconut_match_temp_9 = _coconut_match_args[0]  #111 (line in Coconut source)
                _coconut_match_temp_10 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("ctx")  #111 (line in Coconut source)
                _coconut_match_temp_11 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("partials")  #111 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_9, Section):  #111 (line in Coconut source)
                    _coconut_match_temp_12 = _coconut_match_fields(_coconut_match_temp_9, Section, 'Section', 2)  # type: _coconut_matched_fields  #111 (line in Coconut source)
                    _coconut_match_set_name_ctx = _coconut_match_temp_10  #111 (line in Coconut source)
                    _coconut_match_set_name_partials = _coconut_match_temp_11  #111 (line in Coconut source)
                    if _coconut_match_temp_12 is not None:  #111 (line in Coconut source)
                        _coconut_match_temp_13 = _coconut_match_temp_12[0]  #111 (line in Coconut source)
                        _coconut_match_set_name_body = _coconut_match_temp_12[1]  #111 (line in Coconut source)
                        if _coconut.isinstance(_coconut_match_temp_13, NamedData):  #111 (line in Coconut source)
                            _coconut_match_temp_14 = _coconut_match_fields(_coconut_match_temp_13, NamedData, 'NamedData', 1)  # type: _coconut_matched_fields  #111 (line in Coconut source)
                            if _coconut_match_temp_14 is not None:  #111 (line in Coconut source)
                                _coconut_match_set_name_keys = _coconut_match_temp_14[0]  #111 (line in Coconut source)
                                if not _coconut_match_kwargs:  #111 (line in Coconut source)
                                    _coconut_match_check_0 = True  #111 (line in Coconut source)
            if _coconut_match_check_0:  #111 (line in Coconut source)
                keys = _coconut_match_set_name_keys  #111 (line in Coconut source)
                body = _coconut_match_set_name_body  #111 (line in Coconut source)
                ctx = _coconut_match_set_name_ctx  #111 (line in Coconut source)
                partials = _coconut_match_set_name_partials  #111 (line in Coconut source)

                return _coconut_tail_call_of(_section)(  #111 (line in Coconut source)
                    keys, _search(keys, ctx), body, ctx, partials)  #112 (line in Coconut source)

        if not _coconut_match_check_0:  #114 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #114 (line in Coconut source)
            if _coconut_match_args_len == 3:  #114 (line in Coconut source)
                _coconut_match_temp_15 = _coconut_match_args[0]  #114 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_15, InvertedSection):  #114 (line in Coconut source)
                    _coconut_match_temp_16 = _coconut_match_fields(_coconut_match_temp_15, InvertedSection, 'InvertedSection', 2)  # type: _coconut_matched_fields  #114 (line in Coconut source)
                    if _coconut_match_temp_16 is not None:  #114 (line in Coconut source)
                        _coconut_match_temp_17 = _coconut_match_temp_16[0]  #114 (line in Coconut source)
                        if _coconut.isinstance(_coconut_match_temp_17, Implicit):  #114 (line in Coconut source)
                            _coconut_match_temp_18 = _coconut_match_fields(_coconut_match_temp_17, Implicit, 'Implicit', 0)  # type: _coconut_matched_fields  #114 (line in Coconut source)
                            if _coconut_match_temp_18 is not None:  #114 (line in Coconut source)
                                if not _coconut_match_kwargs:  #114 (line in Coconut source)
                                    _coconut_match_check_0 = True  #114 (line in Coconut source)
            if _coconut_match_check_0:  #114 (line in Coconut source)

                return [InvertedImplicitSection(),]  #114 (line in Coconut source)

        if not _coconut_match_check_0:  #115 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #115 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 1) != ("ctx" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("partials" in _coconut_match_kwargs)):  #115 (line in Coconut source)
                _coconut_match_temp_19 = _coconut_match_args[0]  #115 (line in Coconut source)
                _coconut_match_temp_20 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("ctx")  #115 (line in Coconut source)
                _coconut_match_temp_21 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("partials")  #115 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_19, InvertedSection):  #115 (line in Coconut source)
                    _coconut_match_temp_22 = _coconut_match_fields(_coconut_match_temp_19, InvertedSection, 'InvertedSection', 2)  # type: _coconut_matched_fields  #115 (line in Coconut source)
                    _coconut_match_set_name_ctx = _coconut_match_temp_20  #115 (line in Coconut source)
                    _coconut_match_set_name_partials = _coconut_match_temp_21  #115 (line in Coconut source)
                    if _coconut_match_temp_22 is not None:  #115 (line in Coconut source)
                        _coconut_match_temp_23 = _coconut_match_temp_22[0]  #115 (line in Coconut source)
                        _coconut_match_set_name_body = _coconut_match_temp_22[1]  #115 (line in Coconut source)
                        if _coconut.isinstance(_coconut_match_temp_23, NamedData):  #115 (line in Coconut source)
                            _coconut_match_temp_24 = _coconut_match_fields(_coconut_match_temp_23, NamedData, 'NamedData', 1)  # type: _coconut_matched_fields  #115 (line in Coconut source)
                            if _coconut_match_temp_24 is not None:  #115 (line in Coconut source)
                                _coconut_match_set_name_keys = _coconut_match_temp_24[0]  #115 (line in Coconut source)
                                if not _coconut_match_kwargs:  #115 (line in Coconut source)
                                    _coconut_match_check_0 = True  #115 (line in Coconut source)
            if _coconut_match_check_0:  #115 (line in Coconut source)
                keys = _coconut_match_set_name_keys  #115 (line in Coconut source)
                body = _coconut_match_set_name_body  #115 (line in Coconut source)
                ctx = _coconut_match_set_name_ctx  #115 (line in Coconut source)
                partials = _coconut_match_set_name_partials  #115 (line in Coconut source)

                if _is_empty(_search(keys, ctx)):  #116 (line in Coconut source)
                    return _coconut_tail_call_of(_render)(body, ctx, partials)  #116 (line in Coconut source)
                return []  #116 (line in Coconut source)


        if not _coconut_match_check_0:  #118 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #118 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 1) != ("ctx" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("partials" in _coconut_match_kwargs)):  #118 (line in Coconut source)
                _coconut_match_temp_25 = _coconut_match_args[0]  #118 (line in Coconut source)
                _coconut_match_temp_26 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("ctx")  #118 (line in Coconut source)
                _coconut_match_temp_27 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("partials")  #118 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_25, Variable):  #118 (line in Coconut source)
                    _coconut_match_temp_28 = _coconut_match_fields(_coconut_match_temp_25, Variable, 'Variable', 2)  # type: _coconut_matched_fields  #118 (line in Coconut source)
                    _coconut_match_set_name_ctx = _coconut_match_temp_26  #118 (line in Coconut source)
                    _coconut_match_set_name_partials = _coconut_match_temp_27  #118 (line in Coconut source)
                    if _coconut_match_temp_28 is not None:  #118 (line in Coconut source)
                        _coconut_match_set_name_escaped = _coconut_match_temp_28[0]  #118 (line in Coconut source)
                        _coconut_match_temp_29 = _coconut_match_temp_28[1]  #118 (line in Coconut source)
                        if _coconut.isinstance(_coconut_match_temp_29, Implicit):  #118 (line in Coconut source)
                            _coconut_match_temp_30 = _coconut_match_fields(_coconut_match_temp_29, Implicit, 'Implicit', 0)  # type: _coconut_matched_fields  #118 (line in Coconut source)
                            if _coconut_match_temp_30 is not None:  #118 (line in Coconut source)
                                if not _coconut_match_kwargs:  #118 (line in Coconut source)
                                    _coconut_match_check_0 = True  #118 (line in Coconut source)
            if _coconut_match_check_0:  #118 (line in Coconut source)
                escaped = _coconut_match_set_name_escaped  #118 (line in Coconut source)
                ctx = _coconut_match_set_name_ctx  #118 (line in Coconut source)
                partials = _coconut_match_set_name_partials  #118 (line in Coconut source)

                return _coconut_tail_call_of(_variable)(  #118 (line in Coconut source)
                    [], escaped, Just(ctx.focus), ctx, partials)  #119 (line in Coconut source)

        if not _coconut_match_check_0:  #121 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #121 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 1) != ("ctx" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("partials" in _coconut_match_kwargs)):  #121 (line in Coconut source)
                _coconut_match_temp_31 = _coconut_match_args[0]  #121 (line in Coconut source)
                _coconut_match_temp_32 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("ctx")  #121 (line in Coconut source)
                _coconut_match_temp_33 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("partials")  #121 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_31, Variable):  #121 (line in Coconut source)
                    _coconut_match_temp_34 = _coconut_match_fields(_coconut_match_temp_31, Variable, 'Variable', 2)  # type: _coconut_matched_fields  #121 (line in Coconut source)
                    _coconut_match_set_name_ctx = _coconut_match_temp_32  #121 (line in Coconut source)
                    _coconut_match_set_name_partials = _coconut_match_temp_33  #121 (line in Coconut source)
                    if _coconut_match_temp_34 is not None:  #121 (line in Coconut source)
                        _coconut_match_set_name_escaped = _coconut_match_temp_34[0]  #121 (line in Coconut source)
                        _coconut_match_temp_35 = _coconut_match_temp_34[1]  #121 (line in Coconut source)
                        if _coconut.isinstance(_coconut_match_temp_35, NamedData):  #121 (line in Coconut source)
                            _coconut_match_temp_36 = _coconut_match_fields(_coconut_match_temp_35, NamedData, 'NamedData', 1)  # type: _coconut_matched_fields  #121 (line in Coconut source)
                            if _coconut_match_temp_36 is not None:  #121 (line in Coconut source)
                                _coconut_match_set_name_keys = _coconut_match_temp_36[0]  #121 (line in Coconut source)
                                if not _coconut_match_kwargs:  #121 (line in Coconut source)
                                    _coconut_match_check_0 = True  #121 (line in Coconut source)
            if _coconut_match_check_0:  #121 (line in Coconut source)
                escaped = _coconut_match_set_name_escaped  #121 (line in Coconut source)
                keys = _coconut_match_set_name_keys  #121 (line in Coconut source)
                ctx = _coconut_match_set_name_ctx  #121 (line in Coconut source)
                partials = _coconut_match_set_name_partials  #121 (line in Coconut source)

                return _coconut_tail_call_of(_variable)(keys, escaped, _search(keys, ctx), ctx, partials)  #122 (line in Coconut source)

        if not _coconut_match_check_0:  #123 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #123 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 2) != ("partials" in _coconut_match_kwargs)):  #123 (line in Coconut source)
                _coconut_match_temp_37 = _coconut_match_args[0]  #123 (line in Coconut source)
                _coconut_match_temp_38 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("partials")  #123 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_37, Partial):  #123 (line in Coconut source)
                    _coconut_match_temp_39 = _coconut_match_fields(_coconut_match_temp_37, Partial, 'Partial', 2)  # type: _coconut_matched_fields  #123 (line in Coconut source)
                    _coconut_match_set_name_partials = _coconut_match_temp_38  #123 (line in Coconut source)
                    if _coconut_match_temp_39 is not None:  #123 (line in Coconut source)
                        _coconut_match_set_name_name = _coconut_match_temp_39[1]  #123 (line in Coconut source)
                        if not _coconut_match_kwargs:  #123 (line in Coconut source)
                            _coconut_match_check_0 = True  #123 (line in Coconut source)
            if _coconut_match_check_0:  #123 (line in Coconut source)
                name = _coconut_match_set_name_name  #123 (line in Coconut source)
                partials = _coconut_match_set_name_partials  #123 (line in Coconut source)
                if name not in partials:  #123 (line in Coconut source)

                    return [PartialNotFound(name),]  #123 (line in Coconut source)
                else:  #123 (line in Coconut source)
                    _coconut_match_check_0 = False  #123 (line in Coconut source)

        if not _coconut_match_check_0:  #124 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #124 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 1) != ("ctx" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("partials" in _coconut_match_kwargs)):  #124 (line in Coconut source)
                _coconut_match_temp_40 = _coconut_match_args[0]  #124 (line in Coconut source)
                _coconut_match_temp_41 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("ctx")  #124 (line in Coconut source)
                _coconut_match_temp_42 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("partials")  #124 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_40, Partial):  #124 (line in Coconut source)
                    _coconut_match_temp_43 = _coconut_match_fields(_coconut_match_temp_40, Partial, 'Partial', 2)  # type: _coconut_matched_fields  #124 (line in Coconut source)
                    _coconut_match_set_name_ctx = _coconut_match_temp_41  #124 (line in Coconut source)
                    _coconut_match_set_name_partials = _coconut_match_temp_42  #124 (line in Coconut source)
                    if _coconut_match_temp_43 is not None:  #124 (line in Coconut source)
                        _coconut_match_set_name_indentation = _coconut_match_temp_43[0]  #124 (line in Coconut source)
                        _coconut_match_set_name_name = _coconut_match_temp_43[1]  #124 (line in Coconut source)
                        if not _coconut_match_kwargs:  #124 (line in Coconut source)
                            _coconut_match_check_0 = True  #124 (line in Coconut source)
            if _coconut_match_check_0:  #124 (line in Coconut source)
                indentation = _coconut_match_set_name_indentation  #124 (line in Coconut source)
                name = _coconut_match_set_name_name  #124 (line in Coconut source)
                ctx = _coconut_match_set_name_ctx  #124 (line in Coconut source)
                partials = _coconut_match_set_name_partials  #124 (line in Coconut source)

                return _coconut_tail_call_of(_render)(  #125 (line in Coconut source)
                    _indented(indentation, partials[name].ast),  #126 (line in Coconut source)
                    ctx,  #127 (line in Coconut source)
                    {**partials, **partials[name].partials})  #128 (line in Coconut source)



        if _coconut_match_check_0 is False:  #103 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _node:', _coconut_match_args, _coconut_match_kwargs)  #103 (line in Coconut source)




if TYPE_CHECKING:  #132 (line in Coconut source)
    @_coconut_tco  #132 (line in Coconut source)
    def _implicit_section(focus: Value, body: STree, ctx: Context, partials: TemplateCache) -> _Pieces:  #132 (line in Coconut source)

        _coconut_case_fields_16 = _coconut_match_fields(None, Array, 'Array', 1)  # type: _coconut_matched_fields  #134 (line in Coconut source)
        _coconut_case_fields_17 = _coconut_match_fields(None, Object, 'Object', 1)  # type: _coconut_matched_fields  #137 (line in Coconut source)
        if _coconut.isinstance(focus, Array):  #134 (line in Coconut source)
            elements = _coconut.fields_of(Array)(focus)[0]  #134 (line in Coconut source)
            return flatten(  #134 (line in Coconut source)
                (_render(body, _enter(ctx, x), partials) for x in elements))  #135 (line in Coconut source)
        if _coconut.isinstance(focus, Object):  #137 (line in Coconut source)
            return _render(body, ctx, partials)  #137 (line in Coconut source)
        return [InvalidImplicitSectionContextType(type(focus).__name__),]  #138 (line in Coconut source)


else:  #132 (line in Coconut source)
    @_coconut_tco  #132 (line in Coconut source)
    @_coconut_match_params('0 focus, body, ctx, partials', {"focus": 'Value', "body": 'STree', "ctx": 'Context', "partials": 'TemplateCache', "return": '_Pieces'})  #133 (line in Coconut source)
    def _implicit_section(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #132 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #132 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #132 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #132 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #132 (line in Coconut source)
        if not _coconut_match_check_1:  #134 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #134 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 4) and ((_coconut_match_args_len > 1) != ("body" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("ctx" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 3) != ("partials" in _coconut_match_kwargs)):  #134 (line in Coconut source)
                _coconut_match_temp_44 = _coconut_match_args[0]  #134 (line in Coconut source)
                _coconut_match_temp_45 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("body")  #134 (line in Coconut source)
                _coconut_match_temp_46 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("ctx")  #134 (line in Coconut source)
                _coconut_match_temp_47 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("partials")  #134 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_44, Array):  #134 (line in Coconut source)
                    _coconut_match_temp_48 = _coconut_match_fields(_coconut_match_temp_44, Array, 'Array', 1)  # type: _coconut_matched_fields  #134 (line in Coconut source)
                    _coconut_match_set_name_body = _coconut_match_temp_45  #134 (line in Coconut source)
                    _coconut_match_set_name_ctx = _coconut_match_temp_46  #134 (line in Coconut source)
                    _coconut_match_set_name_partials = _coconut_match_temp_47  #134 (line in Coconut source)
                    if _coconut_match_temp_48 is not None:  #134 (line in Coconut source)
                        _coconut_match_set_name_elements = _coconut_match_temp_48[0]  #134 (line in Coconut source)
                        if not _coconut_match_kwargs:  #134 (line in Coconut source)
                            _coconut_match_check_1 = True  #134 (line in Coconut source)
            if _coconut_match_check_1:  #134 (line in Coconut source)
                elements = _coconut_match_set_name_elements  #134 (line in Coconut source)
                body = _coconut_match_set_name_body  #134 (line in Coconut source)
                ctx = _coconut_match_set_name_ctx  #134 (line in Coconut source)
                partials = _coconut_match_set_name_partials  #134 (line in Coconut source)

                return flatten(  #134 (line in Coconut source)
                    (_render(body, _enter(ctx, x), partials) for x in elements))  #135 (line in Coconut source)

        if not _coconut_match_check_1:  #137 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #137 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 4) and ((_coconut_match_args_len > 1) != ("body" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("ctx" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 3) != ("partials" in _coconut_match_kwargs)):  #137 (line in Coconut source)
                _coconut_match_temp_49 = _coconut_match_args[0]  #137 (line in Coconut source)
                _coconut_match_temp_50 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("body")  #137 (line in Coconut source)
                _coconut_match_temp_51 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("ctx")  #137 (line in Coconut source)
                _coconut_match_temp_52 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("partials")  #137 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_49, Object):  #137 (line in Coconut source)
                    _coconut_match_temp_53 = _coconut_match_fields(_coconut_match_temp_49, Object, 'Object', 1)  # type: _coconut_matched_fields  #137 (line in Coconut source)
                    _coconut_match_set_name_body = _coconut_match_temp_50  #137 (line in Coconut source)
                    _coconut_match_set_name_ctx = _coconut_match_temp_51  #137 (line in Coconut source)
                    _coconut_match_set_name_partials = _coconut_match_temp_52  #137 (line in Coconut source)
                    if _coconut_match_temp_53 is not None:  #137 (line in Coconut source)
                        if not _coconut_match_kwargs:  #137 (line in Coconut source)
                            _coconut_match_check_1 = True  #137 (line in Coconut source)
            if _coconut_match_check_1:  #137 (line in Coconut source)
                body = _coconut_match_set_name_body  #137 (line in Coconut source)
                ctx = _coconut_match_set_name_ctx  #137 (line in Coconut source)
                partials = _coconut_match_set_name_partials  #137 (line in Coconut source)

                return _coconut_tail_call_of(_render)(body, ctx, partials)  #137 (line in Coconut source)

        if not _coconut_match_check_1:  #138 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #138 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (_coconut_match_args_len == 4) and ("focus" not in _coconut_match_kwargs):  #138 (line in Coconut source)
                _coconut_match_set_name_focus = _coconut_match_args[0]  #138 (line in Coconut source)
                if not _coconut_match_kwargs:  #138 (line in Coconut source)
                    _coconut_match_check_1 = True  #138 (line in Coconut source)
            if _coconut_match_check_1:  #138 (line in Coconut source)
                focus = _coconut_match_set_name_focus  #138 (line in Coconut source)

                return [InvalidImplicitSectionContextType(type(focus).__name__),]  #138 (line in Coconut source)



        if _coconut_match_check_1 is False:  #132 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _implicit_section:', _coconut_match_args, _coconut_match_kwargs)  #132 (line in Coconut source)




if TYPE_CHECKING:  #141 (line in Coconut source)
    @_coconut_tco  #141 (line in Coconut source)
    def _section(keys: T.List[Key], target: Maybe[Value], body: STree, ctx: Context, partials: TemplateCache) -> _Pieces:  #141 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_1() -> None:  #141 (line in Coconut source)
            if _coconut.isinstance(target, _coconut.unhandled_data_type(Nothing, 0)[0] or Nothing) or _coconut.isinstance(target, _coconut.unhandled_data_type(Just, 1)[0] or Just):  #141 (line in Coconut source)
                pass  #141 (line in Coconut source)
            else:  #141 (line in Coconut source)
                _coconut.match_must_be_total(target)  #141 (line in Coconut source)
        _coconut_case_fields_18 = _coconut_match_fields(None, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #149 (line in Coconut source)
        _coconut_case_fields_19 = _coconut_match_fields(None, Just, 'Just', 1)  # type: _coconut_matched_fields  #151 (line in Coconut source)
        _coconut_case_fields_20 = _coconut_match_fields(None, Array, 'Array', 1)  # type: _coconut_matched_fields  #151 (line in Coconut source)
        _coconut_case_fields_21 = _coconut_match_fields(None, Just, 'Just', 1)  # type: _coconut_matched_fields  #153 (line in Coconut source)
        _coconut_case_fields_22 = _coconut_match_fields(None, Lambda, 'Lambda', 1)  # type: _coconut_matched_fields  #153 (line in Coconut source)
        _coconut_case_fields_23 = _coconut_match_fields(None, Just, 'Just', 1)  # type: _coconut_matched_fields  #156 (line in Coconut source)
        _coconut_case_instance_3 = _coconut.instance_of(Nothing, _coconut.typing.cast(Nothing, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #149 (line in Coconut source)
        if _coconut.is_instance(target, _coconut_case_instance_3):  #149 (line in Coconut source)
            return [SectionTargetNotFound(keys),]  #149 (line in Coconut source)
        if _is_empty(target):  #150 (line in Coconut source)
            return []  #150 (line in Coconut source)
        if _coconut.isinstance(target, Just) and _coconut.bool():  #151 (line in Coconut source)
            _coconut_case_item_6 = _coconut.fields_of(Just)(target)[0]  #151 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_6, Array)  #151 (line in Coconut source)
            elements = _coconut.fields_of(Array)(_coconut_case_item_6)[0]  #151 (line in Coconut source)
            whole = _coconut_case_item_6  #151 (line in Coconut source)
            return flatten((_render(body, _enter(ctx, x, whole), partials) for x in elements))  #152 (line in Coconut source)
        if _coconut.isinstance(target, Just) and _coconut.bool():  #153 (line in Coconut source)
            _coconut_case_item_7 = _coconut.fields_of(Just)(target)[0]  #153 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_7, Lambda)  #153 (line in Coconut source)
            func = _coconut.fields_of(Lambda)(_coconut_case_item_7)[0]  #153 (line in Coconut source)
            _coconut_where_new_body_0, _coconut_where_pieces_0 = func(body).runSubM(ctx, partials)  #155 (line in Coconut source)
            return _coconut_flatten(_coconut_reiterable(_coconut_func() for _coconut_func in (_coconut_eager_thunk(lambda: _coconut_where_pieces_0), lambda: _render(_coconut_where_new_body_0, ctx, partials))))  #154 (line in Coconut source)

        if _coconut.isinstance(target, Just):  #156 (line in Coconut source)
            focus = _coconut_sentinel  #156 (line in Coconut source)
            return _render(  #156 (line in Coconut source)
                body, _enter(ctx, focus), partials)  #157 (line in Coconut source)


        raise _coconut.NotImplementedError  #141 (line in Coconut source)
else:  #141 (line in Coconut source)
    @_coconut_tco  #141 (line in Coconut source)
    @_coconut_match_params('0 keys, target, body, ctx, partials', {"keys": 'T.List[Key]', "target": 'Maybe[Value]', "body": 'STree', "ctx": 'Context', "partials": 'TemplateCache', "return": '_Pieces'})  #142 (line in Coconut source)
    def _section(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #141 (line in Coconut source)

        _coconut_match_check_2 = False  # type: _coconut.bool  #141 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #141 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #141 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #141 (line in Coconut source)
        if not _coconut_match_check_2:  #149 (line in Coconut source)
            if _coconut_match_args_len == 5 and not _coconut_match_kwargs or (_coconut_match_args_len == 5) and ("keys" not in _coconut_match_kwargs):  #149 (line in Coconut source)
                _coconut_match_set_name_keys = _coconut_match_args[0]  #149 (line in Coconut source)
                _coconut_match_temp_54 = _coconut_match_args[1]  #149 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_54, Nothing):  #149 (line in Coconut source)
                    _coconut_match_temp_55 = _coconut_match_fields(_coconut_match_temp_54, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #149 (line in Coconut source)
                    if _coconut_match_temp_55 is not None:  #149 (line in Coconut source)
                        if not _coconut_match_kwargs:  #149 (line in Coconut source)
                            _coconut_match_check_2 = True  #149 (line in Coconut source)
            if _coconut_match_check_2:  #149 (line in Coconut source)
                keys = _coconut_match_set_name_keys  #149 (line in Coconut source)

                return [SectionTargetNotFound(keys),]  #149 (line in Coconut source)

        if not _coconut_match_check_2:  #150 (line in Coconut source)
            if _coconut_match_args_len == 5 and not _coconut_match_kwargs or (_coconut_match_args_len == 5) and ("target" not in _coconut_match_kwargs):  #150 (line in Coconut source)
                _coconut_match_set_name_target = _coconut_match_args[1]  #150 (line in Coconut source)
                if not _coconut_match_kwargs:  #150 (line in Coconut source)
                    _coconut_match_check_2 = True  #150 (line in Coconut source)
            if _coconut_match_check_2:  #150 (line in Coconut source)
                target = _coconut_match_set_name_target  #150 (line in Coconut source)
                if _is_empty(target):  #150 (line in Coconut source)

                    return []  #150 (line in Coconut source)
                else:  #150 (line in Coconut source)
                    _coconut_match_check_2 = False  #150 (line in Coconut source)

        if not _coconut_match_check_2:  #151 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #151 (line in Coconut source)
            if _coconut_match_args_len == 5 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 5) and ((_coconut_match_args_len > 2) != ("body" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 3) != ("ctx" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 4) != ("partials" in _coconut_match_kwargs)):  #151 (line in Coconut source)
                _coconut_match_temp_56 = _coconut_match_args[1]  #151 (line in Coconut source)
                _coconut_match_temp_57 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("body")  #151 (line in Coconut source)
                _coconut_match_temp_58 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("ctx")  #151 (line in Coconut source)
                _coconut_match_temp_59 = _coconut_match_args[4] if _coconut_match_args_len > 4 else _coconut_match_kwargs.pop("partials")  #151 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_56, Just):  #151 (line in Coconut source)
                    _coconut_match_temp_60 = _coconut_match_fields(_coconut_match_temp_56, Just, 'Just', 1)  # type: _coconut_matched_fields  #151 (line in Coconut source)
                    _coconut_match_set_name_body = _coconut_match_temp_57  #151 (line in Coconut source)
                    _coconut_match_set_name_ctx = _coconut_match_temp_58  #151 (line in Coconut source)
                    _coconut_match_set_name_partials = _coconut_match_temp_59  #151 (line in Coconut source)
                    if _coconut_match_temp_60 is not None:  #151 (line in Coconut source)
                        _coconut_match_set_name_whole = _coconut_match_temp_60[0]  #151 (line in Coconut source)
                        _coconut_match_temp_61 = _coconut_match_temp_60[0]  #151 (line in Coconut source)
                        if _coconut.isinstance(_coconut_match_temp_61, Array):  #151 (line in Coconut source)
                            _coconut_match_temp_62 = _coconut_match_fields(_coconut_match_temp_61, Array, 'Array', 1)  # type: _coconut_matched_fields  #151 (line in Coconut source)
                            if _coconut_match_temp_62 is not None:  #151 (line in Coconut source)
                                _coconut_match_set_name_elements = _coconut_match_temp_62[0]  #151 (line in Coconut source)
                                if not _coconut_match_kwargs:  #151 (line in Coconut source)
                                    _coconut_match_check_2 = True  #151 (line in Coconut source)
            if _coconut_match_check_2:  #151 (line in Coconut source)
                whole = _coconut_match_set_name_whole  #151 (line in Coconut source)
                elements = _coconut_match_set_name_elements  #151 (line in Coconut source)
                body = _coconut_match_set_name_body  #151 (line in Coconut source)
                ctx = _coconut_match_set_name_ctx  #151 (line in Coconut source)
                partials = _coconut_match_set_name_partials  #151 (line in Coconut source)

                return flatten((_render(body, _enter(ctx, x, whole), partials) for x in elements))  #152 (line in Coconut source)

        if not _coconut_match_check_2:  #153 (line in Coconut source)
            if not TYPE_CHECKING:  #153 (line in Coconut source)
                _coconut_case_fact_0 = (_coconut.isinstance(_coconut_match_args[1], Just)) if 2 <= _coconut_match_args_len <= 5 else False  #153 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_0:  #153 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #153 (line in Coconut source)
                if _coconut_match_args_len == 5 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 5) and ((_coconut_match_args_len > 2) != ("body" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 3) != ("ctx" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 4) != ("partials" in _coconut_match_kwargs)):  #153 (line in Coconut source)
                    _coconut_match_temp_63 = _coconut_match_args[1]  #153 (line in Coconut source)
                    _coconut_match_temp_64 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("body")  #153 (line in Coconut source)
                    _coconut_match_temp_65 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("ctx")  #153 (line in Coconut source)
                    _coconut_match_temp_66 = _coconut_match_args[4] if _coconut_match_args_len > 4 else _coconut_match_kwargs.pop("partials")  #153 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_63, Just):  #153 (line in Coconut source)
                        _coconut_match_temp_67 = _coconut_match_fields(_coconut_match_temp_63, Just, 'Just', 1)  # type: _coconut_matched_fields  #153 (line in Coconut source)
                        _coconut_match_set_name_body = _coconut_match_temp_64  #153 (line in Coconut source)
                        _coconut_match_set_name_ctx = _coconut_match_temp_65  #153 (line in Coconut source)
                        _coconut_match_set_name_partials = _coconut_match_temp_66  #153 (line in Coconut source)
                        if _coconut_match_temp_67 is not None:  #153 (line in Coconut source)
                            _coconut_match_temp_68 = _coconut_match_temp_67[0]  #153 (line in Coconut source)
                            if _coconut.isinstance(_coconut_match_temp_68, Lambda):  #153 (line in Coconut source)
                                _coconut_match_temp_69 = _coconut_match_fields(_coconut_match_temp_68, Lambda, 'Lambda', 1)  # type: _coconut_matched_fields  #153 (line in Coconut source)
                                if _coconut_match_temp_69 is not None:  #153 (line in Coconut source)
                                    _coconut_match_set_name_func = _coconut_match_temp_69[0]  #153 (line in Coconut source)
                                    if not _coconut_match_kwargs:  #153 (line in Coconut source)
                                        _coconut_match_check_2 = True  #153 (line in Coconut source)
                if _coconut_match_check_2:  #153 (line in Coconut source)
                    func = _coconut_match_set_name_func  #153 (line in Coconut source)
                    body = _coconut_match_set_name_body  #153 (line in Coconut source)
                    ctx = _coconut_match_set_name_ctx  #153 (line in Coconut source)
                    partials = _coconut_match_set_name_partials  #153 (line in Coconut source)

                    _coconut_where_new_body_0, _coconut_where_pieces_0 = func(body).runSubM(ctx, partials)  #155 (line in Coconut source)
                    return _coconut_flatten(_coconut_reiterable(_coconut_func() for _coconut_func in (_coconut_eager_thunk(lambda: _coconut_where_pieces_0), lambda: _render(_coconut_where_new_body_0, ctx, partials))))  #154 (line in Coconut source)


        if not _coconut_match_check_2:  #156 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_0:  #156 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #156 (line in Coconut source)
                if _coconut_match_args_len == 5 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 5) and ((_coconut_match_args_len > 2) != ("body" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 3) != ("ctx" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 4) != ("partials" in _coconut_match_kwargs)):  #156 (line in Coconut source)
                    _coconut_match_temp_70 = _coconut_match_args[1]  #156 (line in Coconut source)
                    _coconut_match_temp_71 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("body")  #156 (line in Coconut source)
                    _coconut_match_temp_72 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("ctx")  #156 (line in Coconut source)
                    _coconut_match_temp_73 = _coconut_match_args[4] if _coconut_match_args_len > 4 else _coconut_match_kwargs.pop("partials")  #156 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_70, Just):  #156 (line in Coconut source)
                        _coconut_match_temp_74 = _coconut_match_fields(_coconut_match_temp_70, Just, 'Just', 1)  # type: _coconut_matched_fields  #156 (line in Coconut source)
                        _coconut_match_set_name_body = _coconut_match_temp_71  #156 (line in Coconut source)
                        _coconut_match_set_name_ctx = _coconut_match_temp_72  #156 (line in Coconut source)
                        _coconut_match_set_name_partials = _coconut_match_temp_73  #156 (line in Coconut source)
                        if _coconut_match_temp_74 is not None:  #156 (line in Coconut source)
                            _coconut_match_set_name_focus = _coconut_match_temp_74[0]  #156 (line in Coconut source)
                            if not _coconut_match_kwargs:  #156 (line in Coconut source)
                                _coconut_match_check_2 = True  #156 (line in Coconut source)
                if _coconut_match_check_2:  #156 (line in Coconut source)
                    focus = _coconut_match_set_name_focus  #156 (line in Coconut source)
                    body = _coconut_match_set_name_body  #156 (line in Coconut source)
                    ctx = _coconut_match_set_name_ctx  #156 (line in Coconut source)
                    partials = _coconut_match_set_name_partials  #156 (line in Coconut source)

                    return _coconut_tail_call_of(_render)(  #156 (line in Coconut source)
                        body, _enter(ctx, focus), partials)  #157 (line in Coconut source)



        if _coconut_match_check_2 is False:  #141 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _section:', _coconut_match_args, _coconut_match_kwargs)  #141 (line in Coconut source)




if TYPE_CHECKING:  #161 (line in Coconut source)
    def _is_empty(target: Maybe[Value]) -> bool:  #161 (line in Coconut source)
        """Whether an inverted section is there for a value, and a section isn't."""  #161 (line in Coconut source)

        _coconut_case_fields_24 = _coconut_match_fields(None, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #164 (line in Coconut source)
        _coconut_case_fields_25 = _coconut_match_fields(None, Just, 'Just', 1)  # type: _coconut_matched_fields  #165 (line in Coconut source)
        _coconut_case_fields_26 = _coconut_match_fields(None, Bool, 'Bool', 1)  # type: _coconut_matched_fields  #165 (line in Coconut source)
        _coconut_case_fields_27 = _coconut_match_fields(None, Just, 'Just', 1)  # type: _coconut_matched_fields  #166 (line in Coconut source)
        _coconut_case_fields_28 = _coconut_match_fields(None, Null, 'Null', 0)  # type: _coconut_matched_fields  #166 (line in Coconut source)
        _coconut_case_fields_29 = _coconut_match_fields(None, Just, 'Just', 1)  # type: _coconut_matched_fields  #167 (line in Coconut source)
        _coconut_case_fields_30 = _coconut_match_fields(None, Array, 'Array', 1)  # type: _coconut_matched_fields  #167 (line in Coconut source)
        _coconut_case_instance_4 = _coconut.instance_of(Nothing, _coconut.typing.cast(Nothing, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #164 (line in Coconut source)
        if _coconut.is_instance(target, _coconut_case_instance_4):  #164 (line in Coconut source)
            return True  #164 (line in Coconut source)
        if _coconut.isinstance(target, Just) and _coconut.bool():  #165 (line in Coconut source)
            _coconut_case_item_8 = _coconut.fields_of(Just)(target)[0]  #165 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_8, Bool)  #165 (line in Coconut source)
            b = _coconut.fields_of(Bool)(_coconut_case_item_8)[0]  #165 (line in Coconut source)
            return not b  #165 (line in Coconut source)
        _coconut_case_instance_5 = _coconut.instance_of(Null, _coconut.typing.cast(Null, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #166 (line in Coconut source)
        if _coconut.isinstance(target, Just) and _coconut.bool():  #166 (line in Coconut source)
            _coconut_case_item_9 = _coconut.fields_of(Just)(target)[0]  #166 (line in Coconut source)
            assert _coconut.is_instance(_coconut_case_item_9, _coconut_case_instance_5)  #166 (line in Coconut source)
            return True  #166 (line in Coconut source)
        if _coconut.isinstance(target, Just) and _coconut.bool():  #167 (line in Coconut source)
            _coconut_case_item_10 = _coconut.fields_of(Just)(target)[0]  #167 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_10, Array)  #167 (line in Coconut source)
            elements = _coconut.fields_of(Array)(_coconut_case_item_10)[0]  #167 (line in Coconut source)
            return not elements  #167 (line in Coconut source)
        return False  #168 (line in Coconut source)


else:  #161 (line in Coconut source)
    @_coconut_match_params('1 target', {"target": 'Maybe[Value]', "return": 'bool'})  #161 (line in Coconut source)
    def _is_empty(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #161 (line in Coconut source)
        """Whether an inverted section is there for a value, and a section isn't."""  #161 (line in Coconut source)

        _coconut_match_check_3 = False  # type: _coconut.bool  #161 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #161 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #161 (line in Coconut source)
        if not _coconut_match_check_3:  #164 (line in Coconut source)
            if _coconut_match_args_len == 1:  #164 (line in Coconut source)
                _coconut_match_temp_75 = _coconut_match_args[0]  #164 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_75, Nothing):  #164 (line in Coconut source)
                    _coconut_match_temp_76 = _coconut_match_fields(_coconut_match_temp_75, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #164 (line in Coconut source)
                    if _coconut_match_temp_76 is not None:  #164 (line in Coconut source)
                        if not _coconut_match_kwargs:  #164 (line in Coconut source)
                            _coconut_match_check_3 = True  #164 (line in Coconut source)
            if _coconut_match_check_3:  #164 (line in Coconut source)

                return True  #164 (line in Coconut source)

        if not _coconut_match_check_3:  #165 (line in Coconut source)
            if _coconut_match_args_len == 1:  #165 (line in Coconut source)
                _coconut_match_temp_77 = _coconut_match_args[0]  #165 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_77, Just):  #165 (line in Coconut source)
                    _coconut_match_temp_78 = _coconut_match_fields(_coconut_match_temp_77, Just, 'Just', 1)  # type: _coconut_matched_fields  #165 (line in Coconut source)
                    if _coconut_match_temp_78 is not None:  #165 (line in Coconut source)
                        _coconut_match_temp_79 = _coconut_match_temp_78[0]  #165 (line in Coconut source)
                        if _coconut.isinstance(_coconut_match_temp_79, Bool):  #165 (line in Coconut source)
                            _coconut_match_temp_80 = _coconut_match_fields(_coconut_match_temp_79, Bool, 'Bool', 1)  # type: _coconut_matched_fields  #165 (line in Coconut source)
                            if _coconut_match_temp_80 is not None:  #165 (line in Coconut source)
                                _coconut_match_set_name_b = _coconut_match_temp_80[0]  #165 (line in Coconut source)
                                if not _coconut_match_kwargs:  #165 (line in Coconut source)
                                    _coconut_match_check_3 = True  #165 (line in Coconut source)
            if _coconut_match_check_3:  #165 (line in Coconut source)
                b = _coconut_match_set_name_b  #165 (line in Coconut source)

                return not b  #165 (line in Coconut source)

        if not _coconut_match_check_3:  #166 (line in Coconut source)
            if not TYPE_CHECKING:  #166 (line in Coconut source)
                _coconut_case_fact_1 = (_coconut.isinstance(_coconut_match_args[0], Just)) if _coconut_match_args_len == 1 else False  #166 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_1:  #166 (line in Coconut source)
                if _coconut_match_args_len == 1:  #166 (line in Coconut source)
                    _coconut_match_temp_81 = _coconut_match_args[0]  #166 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_81, Just):  #166 (line in Coconut source)
                        _coconut_match_temp_82 = _coconut_match_fields(_coconut_match_temp_81, Just, 'Just', 1)  # type: _coconut_matched_fields  #166 (line in Coconut source)
                        if _coconut_match_temp_82 is not None:  #166 (line in Coconut source)
                            _coconut_match_temp_83 = _coconut_match_temp_82[0]  #166 (line in Coconut source)
                            if _coconut.isinstance(_coconut_match_temp_83, Null):  #166 (line in Coconut source)
                                _coconut_match_temp_84 = _coconut_match_fields(_coconut_match_temp_83, Null, 'Null', 0)  # type: _coconut_matched_fields  #166 (line in Coconut source)
                                if _coconut_match_temp_84 is not None:  #166 (line in Coconut source)
                                    if not _coconut_match_kwargs:  #166 (line in Coconut source)
                                        _coconut_match_check_3 = True  #166 (line in Coconut source)
                if _coconut_match_check_3:  #166 (line in Coconut source)

                    return True  #166 (line in Coconut source)

        if not _coconut_match_check_3:  #167 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_1:  #167 (line in Coconut source)
                if _coconut_match_args_len == 1:  #167 (line in Coconut source)
                    _coconut_match_temp_85 = _coconut_match_args[0]  #167 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_85, Just):  #167 (line in Coconut source)
                        _coconut_match_temp_86 = _coconut_match_fields(_coconut_match_temp_85, Just, 'Just', 1)  # type: _coconut_matched_fields  #167 (line in Coconut source)
                        if _coconut_match_temp_86 is not None:  #167 (line in Coconut source)
                            _coconut_match_temp_87 = _coconut_match_temp_86[0]  #167 (line in Coconut source)
                            if _coconut.isinstance(_coconut_match_temp_87, Array):  #167 (line in Coconut source)
                                _coconut_match_temp_88 = _coconut_match_fields(_coconut_match_temp_87, Array, 'Array', 1)  # type: _coconut_matched_fields  #167 (line in Coconut source)
                                if _coconut_match_temp_88 is not None:  #167 (line in Coconut source)
                                    _coconut_match_set_name_elements = _coconut_match_temp_88[0]  #167 (line in Coconut source)
                                    if not _coconut_match_kwargs:  #167 (line in Coconut source)
                                        _coconut_match_check_3 = True  #167 (line in Coconut source)
                if _coconut_match_check_3:  #167 (line in Coconut source)
                    elements = _coconut_match_set_name_elements  #167 (line in Coconut source)

                    return not elements  #167 (line in Coconut source)

        if not _coconut_match_check_3:  #168 (line in Coconut source)
            if _coconut_match_args_len == 1:  #168 (line in Coconut source)
                if not _coconut_match_kwargs:  #168 (line in Coconut source)
                    _coconut_match_check_3 = True  #168 (line in Coconut source)
            if _coconut_match_check_3:  #168 (line in Coconut source)

                return False  #168 (line in Coconut source)



        if _coconut_match_check_3 is False:  #161 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _is_empty:', _coconut_match_args, _coconut_match_kwargs)  #161 (line in Coconut source)




if TYPE_CHECKING:  #171 (line in Coconut source)
    @_coconut_tco  #171 (line in Coconut source)
    def _variable(keys: T.List[Key], escaped: bool, target: Maybe[Value], ctx: Context, partials: TemplateCache) -> _Pieces:  #171 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_2() -> None:  #171 (line in Coconut source)
            if _coconut.isinstance(target, _coconut.unhandled_data_type(Nothing, 0)[0] or Nothing) or _coconut.isinstance(target, _coconut.unhandled_data_type(Just, 1)[0] or Just):  #171 (line in Coconut source)
                pass  #171 (line in Coconut source)
            else:  #171 (line in Coconut source)
                _coconut.match_must_be_total(target)  #171 (line in Coconut source)
        _coconut_case_fields_31 = _coconut_match_fields(None, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #179 (line in Coconut source)
        _coconut_case_fields_32 = _coconut_match_fields(None, Just, 'Just', 1)  # type: _coconut_matched_fields  #180 (line in Coconut source)
        _coconut_case_fields_33 = _coconut_match_fields(None, Just, 'Just', 1)  # type: _coconut_matched_fields  #185 (line in Coconut source)
        _coconut_case_instance_6 = _coconut.instance_of(Nothing, _coconut.typing.cast(Nothing, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #179 (line in Coconut source)
        if _coconut.is_instance(target, _coconut_case_instance_6):  #179 (line in Coconut source)
            return [VariableNotFound(keys),]  #179 (line in Coconut source)
        if _coconut.isinstance(escaped, _coconut.bool) and escaped is True and _coconut.isinstance(target, Just):  #180 (line in Coconut source)
            _coconut_case_value_0 = _coconut.fields_of(Just)(target)[0]  #180 (line in Coconut source)
            return (  #181 (line in Coconut source)
                x.translate(_escapes) if (isinstance)(x, str) else x  #182 (line in Coconut source)
                for x in _text_of(_coconut_case_value_0, ctx, partials))  #183 (line in Coconut source)
        if _coconut.isinstance(target, Just):  #185 (line in Coconut source)
            _coconut_case_value_1 = _coconut.fields_of(Just)(target)[0]  #185 (line in Coconut source)
            return _text_of(_coconut_case_value_1, ctx, partials)  #185 (line in Coconut source)


#: what & < > " and ' are in XML
        raise _coconut.NotImplementedError  #171 (line in Coconut source)
else:  #171 (line in Coconut source)
    @_coconut_tco  #171 (line in Coconut source)
    @_coconut_match_params('3 keys, escaped, target, ctx, partials', {"keys": 'T.List[Key]', "escaped": 'bool', "target": 'Maybe[Value]', "ctx": 'Context', "partials": 'TemplateCache', "return": '_Pieces'})  #172 (line in Coconut source)
    def _variable(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #171 (line in Coconut source)

        _coconut_match_check_4 = False  # type: _coconut.bool  #171 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #171 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #171 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #171 (line in Coconut source)
        if not _coconut_match_check_4:  #179 (line in Coconut source)
            if _coconut_match_args_len == 5 and not _coconut_match_kwargs or (_coconut_match_args_len == 5) and ("keys" not in _coconut_match_kwargs):  #179 (line in Coconut source)
                _coconut_match_set_name_keys = _coconut_match_args[0]  #179 (line in Coconut source)
                _coconut_match_temp_89 = _coconut_match_args[2]  #179 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_89, Nothing):  #179 (line in Coconut source)
                    _coconut_match_temp_90 = _coconut_match_fields(_coconut_match_temp_89, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #179 (line in Coconut source)
                    if _coconut_match_temp_90 is not None:  #179 (line in Coconut source)
                        if not _coconut_match_kwargs:  #179 (line in Coconut source)
                            _coconut_match_check_4 = True  #179 (line in Coconut source)
            if _coconut_match_check_4:  #179 (line in Coconut source)
                keys = _coconut_match_set_name_keys  #179 (line in Coconut source)

                return [VariableNotFound(keys),]  #179 (line in Coconut source)

        if not _coconut_match_check_4:  #180 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #180 (line in Coconut source)
            if _coconut_match_args_len == 5 and not _coconut_match_kwargs or (3 <= _coconut_match_args_len <= 5) and ((_coconut_match_args_len > 3) != ("ctx" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 4) != ("partials" in _coconut_match_kwargs)):  #180 (line in Coconut source)
                if _coconut_match_args[1] is True:  #180 (line in Coconut source)
                    _coconut_match_temp_91 = _coconut_match_args[2]  #180 (line in Coconut source)
                    _coconut_match_temp_92 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("ctx")  #180 (line in Coconut source)
                    _coconut_match_temp_93 = _coconut_match_args[4] if _coconut_match_args_len > 4 else _coconut_match_kwargs.pop("partials")  #180 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_91, Just):  #180 (line in Coconut source)
                        _coconut_match_temp_94 = _coconut_match_fields(_coconut_match_temp_91, Just, 'Just', 1)  # type: _coconut_matched_fields  #180 (line in Coconut source)
                        _coconut_match_set_name_ctx = _coconut_match_temp_92  #180 (line in Coconut source)
                        _coconut_match_set_name_partials = _coconut_match_temp_93  #180 (line in Coconut source)
                        if _coconut_match_temp_94 is not None:  #180 (line in Coconut source)
                            _coconut_match_set_name_value = _coconut_match_temp_94[0]  #180 (line in Coconut source)
                            if not _coconut_match_kwargs:  #180 (line in Coconut source)
                                _coconut_match_check_4 = True  #180 (line in Coconut source)
            if _coconut_match_check_4:  #180 (line in Coconut source)
                value = _coconut_match_set_name_value  #180 (line in Coconut source)
                ctx = _coconut_match_set_name_ctx  #180 (line in Coconut source)
                partials = _coconut_match_set_name_partials  #180 (line in Coconut source)

                return (x.translate(_escapes) if (isinstance)(x, str) else x  #182 (line in Coconut source)
                    for x in _text_of(value, ctx, partials))  #183 (line in Coconut source)

        if not _coconut_match_check_4:  #185 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #185 (line in Coconut source)
            if _coconut_match_args_len == 5 and not _coconut_match_kwargs or (3 <= _coconut_match_args_len <= 5) and ((_coconut_match_args_len > 3) != ("ctx" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 4) != ("partials" in _coconut_match_kwargs)):  #185 (line in Coconut source)
                _coconut_match_temp_95 = _coconut_match_args[2]  #185 (line in Coconut source)
                _coconut_match_temp_96 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("ctx")  #185 (line in Coconut source)
                _coconut_match_temp_97 = _coconut_match_args[4] if _coconut_match_args_len > 4 else _coconut_match_kwargs.pop("partials")  #185 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_95, Just):  #185 (line in Coconut source)
                    _coconut_match_temp_98 = _coconut_match_fields(_coconut_match_temp_95, Just, 'Just', 1)  # type: _coconut_matched_fields  #185 (line in Coconut source)
                    _coconut_match_set_name_ctx = _coconut_match_temp_96  #185 (line in Coconut source)
                    _coconut_match_set_name_partials = _coconut_match_temp_97  #185 (line in Coconut source)
                    if _coconut_match_temp_98 is not None:  #185 (line in Coconut source)
                        _coconut_match_set_name_value = _coconut_match_temp_98[0]  #185 (line in Coconut source)
                        if not _coconut_match_kwargs:  #185 (line in Coconut source)
                            _coconut_match_check_4 = True  #185 (line in Coconut source)
            if _coconut_match_check_4:  #185 (line in Coconut source)
                value = _coconut_match_set_name_value  #185 (line in Coconut source)
                ctx = _coconut_match_set_name_ctx  #185 (line in Coconut source)
                partials = _coconut_match_set_name_partials  #185 (line in Coconut source)

                return _coconut_tail_call_of(_text_of)(value, ctx, partials)  #185 (line in Coconut source)




        if _coconut_match_check_4 is False:  #171 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _variable:', _coconut_match_args, _coconut_match_kwargs)  #171 (line in Coconut source)




_escapes = str.maketrans(  #189 (line in Coconut source)
    {'"': "&quot;", "'": "&#39;", "&": "&amp;", "<": "&lt;", ">": "&gt;"})  #190 (line in Coconut source)


if TYPE_CHECKING:  #194 (line in Coconut source)
    @_coconut_tco  #194 (line in Coconut source)
    def _text_of(value: Value, ctx: Context, partials: TemplateCache) -> _Pieces:  #194 (line in Coconut source)

        _coconut_case_fields_34 = _coconut_match_fields(None, String, 'String', 1)  # type: _coconut_matched_fields  #196 (line in Coconut source)
        _coconut_case_fields_35 = _coconut_match_fields(None, Number, 'Number', 1)  # type: _coconut_matched_fields  #197 (line in Coconut source)
        _coconut_case_fields_36 = _coconut_match_fields(None, Number, 'Number', 1)  # type: _coconut_matched_fields  #198 (line in Coconut source)
        _coconut_case_fields_37 = _coconut_match_fields(None, Lambda, 'Lambda', 1)  # type: _coconut_matched_fields  #199 (line in Coconut source)
        if _coconut.isinstance(value, String):  #196 (line in Coconut source)
            text = _coconut.fields_of(String)(value)[0]  #196 (line in Coconut source)
            return [text,]  #196 (line in Coconut source)
        _coconut_case_instance_7 = _coconut.instance_of(Scientific, _coconut.typing.cast(Scientific, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #197 (line in Coconut source)
        if _coconut.isinstance(value, Number) and _coconut.bool():  #197 (line in Coconut source)
            _coconut_case_item_11 = _coconut.fields_of(Number)(value)[0]  #197 (line in Coconut source)
            assert _coconut.is_instance(_coconut_case_item_11, _coconut_case_instance_7)  #197 (line in Coconut source)
            _coconut_case_n_0 = _coconut_case_item_11  #197 (line in Coconut source)
            return [_show(floatingOrInteger(_coconut_case_n_0).x),]  #197 (line in Coconut source)
        if _coconut.isinstance(value, Number):  #198 (line in Coconut source)
            _coconut_case_n_1 = _coconut_sentinel  #198 (line in Coconut source)
            return [_show(int(_coconut_case_n_1) if int(_coconut_case_n_1) == _coconut_case_n_1 else _coconut_case_n_1),]  #198 (line in Coconut source)
        if _coconut.isinstance(value, Lambda):  #199 (line in Coconut source)
            _coconut_case_value_2 = value  #199 (line in Coconut source)
            return _section(  #199 (line in Coconut source)
                [], Just(_coconut_case_value_2), [], ctx, partials)  #200 (line in Coconut source)
        return [DirectlyRenderedValue(value), _show(value)]  #202 (line in Coconut source)


else:  #194 (line in Coconut source)
    @_coconut_tco  #194 (line in Coconut source)
    @_coconut_match_params('0 value, ctx, partials', {"value": 'Value', "ctx": 'Context', "partials": 'TemplateCache', "return": '_Pieces'})  #195 (line in Coconut source)
    def _text_of(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #194 (line in Coconut source)

        _coconut_match_check_5 = False  # type: _coconut.bool  #194 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #194 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #194 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #194 (line in Coconut source)
        if not _coconut_match_check_5:  #196 (line in Coconut source)
            if _coconut_match_args_len == 3:  #196 (line in Coconut source)
                _coconut_match_temp_99 = _coconut_match_args[0]  #196 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_99, String):  #196 (line in Coconut source)
                    _coconut_match_temp_100 = _coconut_match_fields(_coconut_match_temp_99, String, 'String', 1)  # type: _coconut_matched_fields  #196 (line in Coconut source)
                    if _coconut_match_temp_100 is not None:  #196 (line in Coconut source)
                        _coconut_match_set_name_text = _coconut_match_temp_100[0]  #196 (line in Coconut source)
                        if not _coconut_match_kwargs:  #196 (line in Coconut source)
                            _coconut_match_check_5 = True  #196 (line in Coconut source)
            if _coconut_match_check_5:  #196 (line in Coconut source)
                text = _coconut_match_set_name_text  #196 (line in Coconut source)

                return [text,]  #196 (line in Coconut source)

        if not _coconut_match_check_5:  #197 (line in Coconut source)
            if _coconut_match_args_len == 3:  #197 (line in Coconut source)
                _coconut_match_temp_101 = _coconut_match_args[0]  #197 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_101, Number):  #197 (line in Coconut source)
                    _coconut_match_temp_102 = _coconut_match_fields(_coconut_match_temp_101, Number, 'Number', 1)  # type: _coconut_matched_fields  #197 (line in Coconut source)
                    if (_coconut_match_temp_102 is not None) and ((isinstance)(_coconut_match_temp_102[0], Scientific)):  #197 (line in Coconut source)
                        _coconut_match_set_name_n = _coconut_match_temp_102[0]  #197 (line in Coconut source)
                        if not _coconut_match_kwargs:  #197 (line in Coconut source)
                            _coconut_match_check_5 = True  #197 (line in Coconut source)
            if _coconut_match_check_5:  #197 (line in Coconut source)
                n = _coconut_match_set_name_n  #197 (line in Coconut source)

                return [_show(floatingOrInteger(n).x),]  #197 (line in Coconut source)

        if not _coconut_match_check_5:  #198 (line in Coconut source)
            if _coconut_match_args_len == 3:  #198 (line in Coconut source)
                _coconut_match_temp_103 = _coconut_match_args[0]  #198 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_103, Number):  #198 (line in Coconut source)
                    _coconut_match_temp_104 = _coconut_match_fields(_coconut_match_temp_103, Number, 'Number', 1)  # type: _coconut_matched_fields  #198 (line in Coconut source)
                    if _coconut_match_temp_104 is not None:  #198 (line in Coconut source)
                        _coconut_match_set_name_n = _coconut_match_temp_104[0]  #198 (line in Coconut source)
                        if not _coconut_match_kwargs:  #198 (line in Coconut source)
                            _coconut_match_check_5 = True  #198 (line in Coconut source)
            if _coconut_match_check_5:  #198 (line in Coconut source)
                n = _coconut_match_set_name_n  #198 (line in Coconut source)

                return [_show(int(n) if int(n) == n else n),]  #198 (line in Coconut source)

        if not _coconut_match_check_5:  #199 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #199 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("value" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("ctx" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("partials" in _coconut_match_kwargs)):  #199 (line in Coconut source)
                _coconut_match_temp_105 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("value")  #199 (line in Coconut source)
                _coconut_match_temp_106 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("ctx")  #199 (line in Coconut source)
                _coconut_match_temp_107 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("partials")  #199 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_105, Lambda):  #199 (line in Coconut source)
                    _coconut_match_set_name_value = _coconut_match_temp_105  #199 (line in Coconut source)
                    _coconut_match_temp_108 = _coconut_match_fields(_coconut_match_temp_105, Lambda, 'Lambda', 1)  # type: _coconut_matched_fields  #199 (line in Coconut source)
                    _coconut_match_set_name_ctx = _coconut_match_temp_106  #199 (line in Coconut source)
                    _coconut_match_set_name_partials = _coconut_match_temp_107  #199 (line in Coconut source)
                    if _coconut_match_temp_108 is not None:  #199 (line in Coconut source)
                        if not _coconut_match_kwargs:  #199 (line in Coconut source)
                            _coconut_match_check_5 = True  #199 (line in Coconut source)
            if _coconut_match_check_5:  #199 (line in Coconut source)
                value = _coconut_match_set_name_value  #199 (line in Coconut source)
                ctx = _coconut_match_set_name_ctx  #199 (line in Coconut source)
                partials = _coconut_match_set_name_partials  #199 (line in Coconut source)

                return _coconut_tail_call_of(_section)(  #199 (line in Coconut source)
                    [], Just(value), [], ctx, partials)  #200 (line in Coconut source)

        if not _coconut_match_check_5:  #202 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #202 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("value" not in _coconut_match_kwargs):  #202 (line in Coconut source)
                _coconut_match_set_name_value = _coconut_match_args[0]  #202 (line in Coconut source)
                if not _coconut_match_kwargs:  #202 (line in Coconut source)
                    _coconut_match_check_5 = True  #202 (line in Coconut source)
            if _coconut_match_check_5:  #202 (line in Coconut source)
                value = _coconut_match_set_name_value  #202 (line in Coconut source)

                return [DirectlyRenderedValue(value), _show(value)]  #202 (line in Coconut source)



        if _coconut_match_check_5 is False:  #194 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _text_of:', _coconut_match_args, _coconut_match_kwargs)  #194 (line in Coconut source)




@_coconut_tco  #205 (line in Coconut source)
def _search(keys: T.List[Key], ctx: Context) -> Maybe[Value]:  #205 (line in Coconut source)
    """The value of the first key in the closest object that has it, and then of the others in that."""  #206 (line in Coconut source)
    _coconut_where_key_0, *_coconut_where_others_0 = keys  #208 (line in Coconut source)
    _coconut_where_found_0 = [  #209 (line in Coconut source)
        x  #210 (line in Coconut source)
        for x in [ctx.focus, *ctx.parents]  #211 (line in Coconut source)
        if (isinstance)(x, Object) and _coconut_where_key_0 in x.fields  #212 (line in Coconut source)
        ][:1]  #213 (line in Coconut source)


    return _coconut_tail_call_of((bind))((Just(_coconut_where_found_0[0].fields[_coconut_where_key_0]) if _coconut_where_found_0 else nothing), _coconut_partial(innerSearch, _coconut_where_others_0))  #207 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_search)  #205 (line in Coconut source)


if TYPE_CHECKING:  #216 (line in Coconut source)
    @_coconut_tco  #216 (line in Coconut source)
    def innerSearch(keys: T.List[Key], value: Value) -> Maybe[Value]:  #216 (line in Coconut source)
        """
    innerSearch :: [Key] -> Value -> Maybe Value
    -- the value of keys, each in the object that's the value of the one before
    """  #216 (line in Coconut source)

        _coconut_case_fields_38 = _coconut_match_fields(None, Object, 'Object', 1)  # type: _coconut_matched_fields  #223 (line in Coconut source)
        if _coconut.isinstance(keys, _coconut.abc.Sequence) and _coconut.len(keys) == 0:  #222 (line in Coconut source)
            return Just(value)  #222 (line in Coconut source)
        _coconut_case_item_12 = keys  #223 (line in Coconut source)
        if _coconut.isinstance(value, Object) and _coconut.bool():  #223 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_12, _coconut.abc.Sequence)  #223 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_12) >= 1  #223 (line in Coconut source)
            key = _coconut_case_item_12[0]  # pyright: ignore[reportGeneralTypeIssues]  #223 (line in Coconut source)
            _coconut_case_keys_3 = _coconut.list(_coconut_case_item_12)[1:]  #223 (line in Coconut source)
            fields = _coconut.fields_of(Object)(value)[0]  #223 (line in Coconut source)
            if key in fields:  #223 (line in Coconut source)
                return innerSearch(_coconut_case_keys_3, fields[key])  #223 (line in Coconut source)
        return nothing  #224 (line in Coconut source)


else:  #216 (line in Coconut source)
    @_coconut_tco  #216 (line in Coconut source)
    @_coconut_match_params('1 keys, value', {"keys": 'T.List[Key]', "value": 'Value', "return": 'Maybe[Value]'})  #220 (line in Coconut source)
    def innerSearch(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #216 (line in Coconut source)
        """
    innerSearch :: [Key] -> Value -> Maybe Value
    -- the value of keys, each in the object that's the value of the one before
    """  #216 (line in Coconut source)
        def _coconut_mock_0(*_coconut_match_args, **_coconut_match_kwargs):  # type: (...) -> _coconut.typing.Any  #216 (line in Coconut source)
            return (_coconut_match_args, _coconut_match_kwargs,)  #216 (line in Coconut source)
        while True:  #216 (line in Coconut source)

            _coconut_match_check_6 = False  # type: _coconut.bool  #216 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #216 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #216 (line in Coconut source)
            _coconut_match_kwargs_store = _coconut_match_kwargs  #216 (line in Coconut source)
            if not _coconut_match_check_6:  #222 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #222 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("value" in _coconut_match_kwargs)):  #222 (line in Coconut source)
                    _coconut_match_temp_109 = _coconut_match_args[0]  #222 (line in Coconut source)
                    _coconut_match_temp_110 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("value")  #222 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_109, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_109, _coconut.list) or _coconut.isinstance(_coconut_match_temp_109, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_109) == 0):  #222 (line in Coconut source)
                        _coconut_match_set_name_value = _coconut_match_temp_110  #222 (line in Coconut source)
                        if not _coconut_match_kwargs:  #222 (line in Coconut source)
                            _coconut_match_check_6 = True  #222 (line in Coconut source)
                if _coconut_match_check_6:  #222 (line in Coconut source)
                    value = _coconut_match_set_name_value  #222 (line in Coconut source)
                    if _coconut_match_check_6 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_109, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_109, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_109, _coconut.str_like_types)):  #222 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case def innerSearch:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #222 (line in Coconut source)

                    return _coconut_tail_call_of(Just)(value)  #222 (line in Coconut source)

            if not _coconut_match_check_6:  #223 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #223 (line in Coconut source)
                if _coconut_match_args_len == 2:  #223 (line in Coconut source)
                    _coconut_match_temp_111 = _coconut_match_args[0]  #223 (line in Coconut source)
                    _coconut_match_temp_112 = _coconut_match_args[1]  #223 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_111, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_111, _coconut.list) or _coconut.isinstance(_coconut_match_temp_111, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_111) >= 1) and (_coconut.isinstance(_coconut_match_temp_112, Object)):  #223 (line in Coconut source)
                        _coconut_match_set_name_key = _coconut_match_temp_111[0]  #223 (line in Coconut source)
                        _coconut_match_temp_113 = _coconut_match_fields(_coconut_match_temp_112, Object, 'Object', 1)  # type: _coconut_matched_fields  #223 (line in Coconut source)
                        if _coconut_match_temp_113 is not None:  #223 (line in Coconut source)
                            _coconut_match_temp_114 = _coconut.list(_coconut_match_temp_111)[1:]  #223 (line in Coconut source)
                            _coconut_match_set_name_fields = _coconut_match_temp_113[0]  #223 (line in Coconut source)
                            _coconut_match_set_name_keys = _coconut_match_temp_114  #223 (line in Coconut source)
                            if not _coconut_match_kwargs:  #223 (line in Coconut source)
                                _coconut_match_check_6 = True  #223 (line in Coconut source)
                if _coconut_match_check_6:  #223 (line in Coconut source)
                    key = _coconut_match_set_name_key  #223 (line in Coconut source)
                    keys = _coconut_match_set_name_keys  #223 (line in Coconut source)
                    fields = _coconut_match_set_name_fields  #223 (line in Coconut source)
                    if key in fields:  #223 (line in Coconut source)
                        if _coconut_match_check_6 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_111, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_111, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_111, _coconut.str_like_types)):  #223 (line in Coconut source)
                            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case def innerSearch:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #223 (line in Coconut source)

                        try:  #223 (line in Coconut source)
                            _coconut_tre_check_0 = innerSearch is _coconut_recursive_func_0  #223 (line in Coconut source)
                        except _coconut.NameError:  #223 (line in Coconut source)
                            _coconut_tre_check_0 = False  #223 (line in Coconut source)
                        if _coconut_tre_check_0:  #223 (line in Coconut source)
                            (_coconut_match_args, _coconut_match_kwargs,) = _coconut_mock_0(keys, fields[key])  #223 (line in Coconut source)
                            continue  #223 (line in Coconut source)
                        else:  #223 (line in Coconut source)
                            return _coconut_tail_call_of(innerSearch)(keys, fields[key])  #223 (line in Coconut source)

                    else:  #223 (line in Coconut source)
                        _coconut_match_check_6 = False  #223 (line in Coconut source)

            if not _coconut_match_check_6:  #224 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #224 (line in Coconut source)
                if _coconut_match_args_len == 2:  #224 (line in Coconut source)
                    if not _coconut_match_kwargs:  #224 (line in Coconut source)
                        _coconut_match_check_6 = True  #224 (line in Coconut source)
                if _coconut_match_check_6:  #224 (line in Coconut source)

                    return nothing  #224 (line in Coconut source)



            if _coconut_match_check_6 is False:  #216 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def innerSearch:', _coconut_match_args, _coconut_match_kwargs)  #216 (line in Coconut source)
            return None  #216 (line in Coconut source)

    _coconut_recursive_func_0 = innerSearch  #216 (line in Coconut source)



if TYPE_CHECKING:  #227 (line in Coconut source)
    def _indented(indentation: Maybe[str], nodes: STree) -> STree:  #227 (line in Coconut source)
        """
    The nodes of a partial, with an indentation at the start of each line. (Haskell's leaves out the lines after a
    section, and indents a partial at the start of a partial twice.)
    """  #227 (line in Coconut source)

        _coconut_case_fields_39 = _coconut_match_fields(None, Just, 'Just', 1)  # type: _coconut_matched_fields  #233 (line in Coconut source)
        if _coconut.isinstance(indentation, Just):  #233 (line in Coconut source)
            _coconut_case_indentation_0 = _coconut.fields_of(Just)(indentation)[0]  #233 (line in Coconut source)
            if _coconut_case_indentation_0:  #233 (line in Coconut source)
                return _indent_all(  #233 (line in Coconut source)
                    _coconut_case_indentation_0, True, nodes  #234 (line in Coconut source)
                    )[1]  #235 (line in Coconut source)
        return nodes  #236 (line in Coconut source)


else:  #227 (line in Coconut source)
    @_coconut_match_params('1 indentation, nodes', {"indentation": 'Maybe[str]', "nodes": 'STree', "return": 'STree'})  #227 (line in Coconut source)
    def _indented(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #227 (line in Coconut source)
        """
    The nodes of a partial, with an indentation at the start of each line. (Haskell's leaves out the lines after a
    section, and indents a partial at the start of a partial twice.)
    """  #227 (line in Coconut source)

        _coconut_match_check_7 = False  # type: _coconut.bool  #227 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #227 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #227 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #227 (line in Coconut source)
        if not _coconut_match_check_7:  #233 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #233 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("nodes" in _coconut_match_kwargs)):  #233 (line in Coconut source)
                _coconut_match_temp_115 = _coconut_match_args[0]  #233 (line in Coconut source)
                _coconut_match_temp_116 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("nodes")  #233 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_115, Just):  #233 (line in Coconut source)
                    _coconut_match_temp_117 = _coconut_match_fields(_coconut_match_temp_115, Just, 'Just', 1)  # type: _coconut_matched_fields  #233 (line in Coconut source)
                    _coconut_match_set_name_nodes = _coconut_match_temp_116  #233 (line in Coconut source)
                    if _coconut_match_temp_117 is not None:  #233 (line in Coconut source)
                        _coconut_match_set_name_indentation = _coconut_match_temp_117[0]  #233 (line in Coconut source)
                        if not _coconut_match_kwargs:  #233 (line in Coconut source)
                            _coconut_match_check_7 = True  #233 (line in Coconut source)
            if _coconut_match_check_7:  #233 (line in Coconut source)
                indentation = _coconut_match_set_name_indentation  #233 (line in Coconut source)
                nodes = _coconut_match_set_name_nodes  #233 (line in Coconut source)
                if indentation:  #233 (line in Coconut source)

                    return _indent_all(  #233 (line in Coconut source)
                        indentation, True, nodes  #234 (line in Coconut source)
                        )[1]  #235 (line in Coconut source)
                else:  #233 (line in Coconut source)
                    _coconut_match_check_7 = False  #233 (line in Coconut source)

        if not _coconut_match_check_7:  #236 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #236 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("nodes" in _coconut_match_kwargs)):  #236 (line in Coconut source)
                _coconut_match_temp_118 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("nodes")  #236 (line in Coconut source)
                _coconut_match_set_name_nodes = _coconut_match_temp_118  #236 (line in Coconut source)
                if not _coconut_match_kwargs:  #236 (line in Coconut source)
                    _coconut_match_check_7 = True  #236 (line in Coconut source)
            if _coconut_match_check_7:  #236 (line in Coconut source)
                nodes = _coconut_match_set_name_nodes  #236 (line in Coconut source)

                return nodes  #236 (line in Coconut source)



        if _coconut_match_check_7 is False:  #227 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _indented:', _coconut_match_args, _coconut_match_kwargs)  #227 (line in Coconut source)




def _indent_all(indentation: str, at_start: bool, nodes: STree) -> (_coconut.typing.Tuple[bool, STree]):  #239 (line in Coconut source)
    """Indents nodes that begin at the start of a line, or don't, and says whether what's after them does."""  #240 (line in Coconut source)
    _coconut_where_at_end_0, _coconut_where_indented_0 = mapAccumL(_coconut_partial(_indent, indentation), at_start, nodes)  #242 (line in Coconut source)


    return (_coconut_where_at_end_0, list(flatten(_coconut_where_indented_0)))  #241 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_indent_all)  #239 (line in Coconut source)


if TYPE_CHECKING:  #245 (line in Coconut source)
    @_coconut_tco  #245 (line in Coconut source)
    def _indent(indentation: str, at_start: bool, node: Node) -> (_coconut.typing.Tuple[bool, STree]):  #245 (line in Coconut source)

        _coconut_case_fields_40 = _coconut_match_fields(None, TextBlock, 'TextBlock', 1)  # type: _coconut_matched_fields  #247 (line in Coconut source)
        _coconut_case_fields_41 = _coconut_match_fields(None, Partial, 'Partial', 2)  # type: _coconut_matched_fields  #252 (line in Coconut source)
        _coconut_case_fields_42 = _coconut_match_fields(None, Just, 'Just', 1)  # type: _coconut_matched_fields  #252 (line in Coconut source)
        _coconut_case_fields_43 = _coconut_match_fields(None, Section, 'Section', 2)  # type: _coconut_matched_fields  #255 (line in Coconut source)
        _coconut_case_fields_44 = _coconut_match_fields(None, InvertedSection, 'InvertedSection', 2)  # type: _coconut_matched_fields  #258 (line in Coconut source)
        if _coconut.isinstance(node, TextBlock):  #247 (line in Coconut source)
            text = _coconut.fields_of(TextBlock)(node)[0]  #247 (line in Coconut source)
            _coconut_where_start_0 = indentation if at_start else ""  #248 (line in Coconut source)
            _coconut_where_indented_1 = (  #249 (line in Coconut source)
                (_coconut.operator.methodcaller("removesuffix", indentation) if text.endswith("\n") else ident))(  #250 (line in Coconut source)
                text.replace("\n", "\n" + indentation))  #249 (line in Coconut source)
            return (text.endswith("\n"), [TextBlock(_coconut_where_start_0 + _coconut_where_indented_1),])  #247 (line in Coconut source)

        if _coconut.isinstance(at_start, _coconut.bool) and at_start is True and _coconut.isinstance(node, Partial) and _coconut.bool():  #253 (line in Coconut source)
            _coconut_case_item_13 = _coconut.fields_of(Partial)(node)[0]  #253 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_13, Just)  #253 (line in Coconut source)
            more = _coconut.fields_of(Just)(_coconut_case_item_13)[0]  #253 (line in Coconut source)
            name = _coconut.fields_of(Partial)(node)[1]  #253 (line in Coconut source)
            return (True, [Partial(Just(indentation + more), name),])  #253 (line in Coconut source)
        if _coconut.isinstance(node, Section):  #255 (line in Coconut source)
            _coconut_case_target_0 = _coconut.fields_of(Section)(node)[0]  #255 (line in Coconut source)
            _coconut_case_body_3 = _coconut.fields_of(Section)(node)[1]  #255 (line in Coconut source)
            return _indent_section(  #255 (line in Coconut source)
                indentation, at_start, _coconut_partial(Section, _coconut_case_target_0), _coconut_case_body_3)  #256 (line in Coconut source)
        if _coconut.isinstance(node, InvertedSection):  #258 (line in Coconut source)
            _coconut_case_target_1 = _coconut.fields_of(InvertedSection)(node)[0]  #258 (line in Coconut source)
            _coconut_case_body_4 = _coconut.fields_of(InvertedSection)(node)[1]  #258 (line in Coconut source)
            return _indent_section(indentation, at_start, _coconut_partial(InvertedSection, _coconut_case_target_1), _coconut_case_body_4)  #259 (line in Coconut source)
        if _coconut.isinstance(at_start, _coconut.bool) and at_start is True:  #260 (line in Coconut source)
            return (False, [TextBlock(indentation), node])  #260 (line in Coconut source)
        return (False, [node,])  #261 (line in Coconut source)


else:  #245 (line in Coconut source)
    @_coconut_tco  #245 (line in Coconut source)
    @_coconut_match_params('0 indentation, at_start, node', {"indentation": 'str', "at_start": 'bool', "node": 'Node', "return": '(_coconut.typing.Tuple[bool, STree])'})  #246 (line in Coconut source)
    def _indent(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #245 (line in Coconut source)

        _coconut_match_check_8 = False  # type: _coconut.bool  #245 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #245 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #245 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #245 (line in Coconut source)
        if not _coconut_match_check_8:  #247 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("indentation" not in _coconut_match_kwargs) and ("at_start" not in _coconut_match_kwargs):  #247 (line in Coconut source)
                _coconut_match_set_name_indentation = _coconut_match_args[0]  #247 (line in Coconut source)
                _coconut_match_set_name_at_start = _coconut_match_args[1]  #247 (line in Coconut source)
                _coconut_match_temp_119 = _coconut_match_args[2]  #247 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_119, TextBlock):  #247 (line in Coconut source)
                    _coconut_match_temp_120 = _coconut_match_fields(_coconut_match_temp_119, TextBlock, 'TextBlock', 1)  # type: _coconut_matched_fields  #247 (line in Coconut source)
                    if _coconut_match_temp_120 is not None:  #247 (line in Coconut source)
                        _coconut_match_set_name_text = _coconut_match_temp_120[0]  #247 (line in Coconut source)
                        if not _coconut_match_kwargs:  #247 (line in Coconut source)
                            _coconut_match_check_8 = True  #247 (line in Coconut source)
            if _coconut_match_check_8:  #247 (line in Coconut source)
                indentation = _coconut_match_set_name_indentation  #247 (line in Coconut source)
                at_start = _coconut_match_set_name_at_start  #247 (line in Coconut source)
                text = _coconut_match_set_name_text  #247 (line in Coconut source)

                _coconut_where_start_0 = indentation if at_start else ""  #248 (line in Coconut source)
                _coconut_where_indented_1 = ((_coconut.operator.methodcaller("removesuffix", indentation) if text.endswith("\n") else ident))(  #250 (line in Coconut source)
                    text.replace("\n", "\n" + indentation))  #249 (line in Coconut source)
                return (text.endswith("\n"), [TextBlock(_coconut_where_start_0 + _coconut_where_indented_1),])  #247 (line in Coconut source)


        if not _coconut_match_check_8:  #252 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("indentation" not in _coconut_match_kwargs):  #252 (line in Coconut source)
                if _coconut_match_args[1] is True:  #252 (line in Coconut source)
                    _coconut_match_set_name_indentation = _coconut_match_args[0]  #252 (line in Coconut source)
                    _coconut_match_temp_121 = _coconut_match_args[2]  #252 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_121, Partial):  #252 (line in Coconut source)
                        _coconut_match_temp_122 = _coconut_match_fields(_coconut_match_temp_121, Partial, 'Partial', 2)  # type: _coconut_matched_fields  #252 (line in Coconut source)
                        if _coconut_match_temp_122 is not None:  #252 (line in Coconut source)
                            _coconut_match_temp_123 = _coconut_match_temp_122[0]  #252 (line in Coconut source)
                            _coconut_match_set_name_name = _coconut_match_temp_122[1]  #252 (line in Coconut source)
                            if _coconut.isinstance(_coconut_match_temp_123, Just):  #252 (line in Coconut source)
                                _coconut_match_temp_124 = _coconut_match_fields(_coconut_match_temp_123, Just, 'Just', 1)  # type: _coconut_matched_fields  #252 (line in Coconut source)
                                if _coconut_match_temp_124 is not None:  #252 (line in Coconut source)
                                    _coconut_match_set_name_more = _coconut_match_temp_124[0]  #252 (line in Coconut source)
                                    if not _coconut_match_kwargs:  #252 (line in Coconut source)
                                        _coconut_match_check_8 = True  #252 (line in Coconut source)
            if _coconut_match_check_8:  #252 (line in Coconut source)
                indentation = _coconut_match_set_name_indentation  #252 (line in Coconut source)
                more = _coconut_match_set_name_more  #252 (line in Coconut source)
                name = _coconut_match_set_name_name  #252 (line in Coconut source)

                return (True, [Partial(Just(indentation + more), name),])  #253 (line in Coconut source)

        if not _coconut_match_check_8:  #255 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("indentation" not in _coconut_match_kwargs) and ("at_start" not in _coconut_match_kwargs):  #255 (line in Coconut source)
                _coconut_match_set_name_indentation = _coconut_match_args[0]  #255 (line in Coconut source)
                _coconut_match_set_name_at_start = _coconut_match_args[1]  #255 (line in Coconut source)
                _coconut_match_temp_125 = _coconut_match_args[2]  #255 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_125, Section):  #255 (line in Coconut source)
                    _coconut_match_temp_126 = _coconut_match_fields(_coconut_match_temp_125, Section, 'Section', 2)  # type: _coconut_matched_fields  #255 (line in Coconut source)
                    if _coconut_match_temp_126 is not None:  #255 (line in Coconut source)
                        _coconut_match_set_name_target = _coconut_match_temp_126[0]  #255 (line in Coconut source)
                        _coconut_match_set_name_body = _coconut_match_temp_126[1]  #255 (line in Coconut source)
                        if not _coconut_match_kwargs:  #255 (line in Coconut source)
                            _coconut_match_check_8 = True  #255 (line in Coconut source)
            if _coconut_match_check_8:  #255 (line in Coconut source)
                indentation = _coconut_match_set_name_indentation  #255 (line in Coconut source)
                at_start = _coconut_match_set_name_at_start  #255 (line in Coconut source)
                target = _coconut_match_set_name_target  #255 (line in Coconut source)
                body = _coconut_match_set_name_body  #255 (line in Coconut source)

                return _coconut_tail_call_of(_indent_section)(indentation, at_start, _coconut_partial(Section,  #255 (line in Coconut source)
                    target), body)  #256 (line in Coconut source)

        if not _coconut_match_check_8:  #258 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("indentation" not in _coconut_match_kwargs) and ("at_start" not in _coconut_match_kwargs):  #258 (line in Coconut source)
                _coconut_match_set_name_indentation = _coconut_match_args[0]  #258 (line in Coconut source)
                _coconut_match_set_name_at_start = _coconut_match_args[1]  #258 (line in Coconut source)
                _coconut_match_temp_127 = _coconut_match_args[2]  #258 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_127, InvertedSection):  #258 (line in Coconut source)
                    _coconut_match_temp_128 = _coconut_match_fields(_coconut_match_temp_127, InvertedSection, 'InvertedSection', 2)  # type: _coconut_matched_fields  #258 (line in Coconut source)
                    if _coconut_match_temp_128 is not None:  #258 (line in Coconut source)
                        _coconut_match_set_name_target = _coconut_match_temp_128[0]  #258 (line in Coconut source)
                        _coconut_match_set_name_body = _coconut_match_temp_128[1]  #258 (line in Coconut source)
                        if not _coconut_match_kwargs:  #258 (line in Coconut source)
                            _coconut_match_check_8 = True  #258 (line in Coconut source)
            if _coconut_match_check_8:  #258 (line in Coconut source)
                indentation = _coconut_match_set_name_indentation  #258 (line in Coconut source)
                at_start = _coconut_match_set_name_at_start  #258 (line in Coconut source)
                target = _coconut_match_set_name_target  #258 (line in Coconut source)
                body = _coconut_match_set_name_body  #258 (line in Coconut source)

                return _coconut_tail_call_of(_indent_section)(indentation, at_start, _coconut_partial(InvertedSection, target), body)  #259 (line in Coconut source)

        if not _coconut_match_check_8:  #260 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #260 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ("indentation" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 2) != ("node" in _coconut_match_kwargs)):  #260 (line in Coconut source)
                if _coconut_match_args[1] is True:  #260 (line in Coconut source)
                    _coconut_match_set_name_indentation = _coconut_match_args[0]  #260 (line in Coconut source)
                    _coconut_match_temp_129 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("node")  #260 (line in Coconut source)
                    _coconut_match_set_name_node = _coconut_match_temp_129  #260 (line in Coconut source)
                    if not _coconut_match_kwargs:  #260 (line in Coconut source)
                        _coconut_match_check_8 = True  #260 (line in Coconut source)
            if _coconut_match_check_8:  #260 (line in Coconut source)
                indentation = _coconut_match_set_name_indentation  #260 (line in Coconut source)
                node = _coconut_match_set_name_node  #260 (line in Coconut source)

                return (False, [TextBlock(indentation), node])  #260 (line in Coconut source)

        if not _coconut_match_check_8:  #261 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #261 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 2) != ("node" in _coconut_match_kwargs)):  #261 (line in Coconut source)
                _coconut_match_temp_130 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("node")  #261 (line in Coconut source)
                _coconut_match_set_name_node = _coconut_match_temp_130  #261 (line in Coconut source)
                if not _coconut_match_kwargs:  #261 (line in Coconut source)
                    _coconut_match_check_8 = True  #261 (line in Coconut source)
            if _coconut_match_check_8:  #261 (line in Coconut source)
                node = _coconut_match_set_name_node  #261 (line in Coconut source)

                return (False, [node,])  #261 (line in Coconut source)



        if _coconut_match_check_8 is False:  #245 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _indent:', _coconut_match_args, _coconut_match_kwargs)  #245 (line in Coconut source)




def _indent_section(indentation: str, at_start: bool, make: _coconut.typing.Callable[[STree], Node], body: STree) -> (_coconut.typing.Tuple[bool, STree]):  #264 (line in Coconut source)
# (if its body ends at the start of a line, then its tags are on lines of their own)
    _coconut_where_at_end_1, _coconut_where_indented_2 = _indent_all(indentation, at_start, body)  #267 (line in Coconut source)
    _coconut_where___0, _coconut_where_inside_0 = _indent_all(indentation, False, body)  #268 (line in Coconut source)


# For lambdas:


    return (at_start or _coconut_where_at_end_1, [make(_coconut_where_indented_2),]) if _coconut_where_at_end_1 or not at_start else (False, [TextBlock(indentation), make(_coconut_where_inside_0)])  #266 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_indent_section)  #264 (line in Coconut source)


@_coconut_tco  #274 (line in Coconut source)
def search(keys: T.List[Key]) -> SubM[Maybe[Value]]:  #274 (line in Coconut source)
    """
    search :: [Key] -> SubM (Maybe Value)
    -- what a variable with these keys would be
    """  #278 (line in Coconut source)
    return _coconut_tail_call_of(SubM)(lambda ctx, _: (_search(keys, ctx), []))  #279 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(search)  #274 (line in Coconut source)


@_coconut_tco  #282 (line in Coconut source)
def substituteNode(node: Node) -> SubM[Unit]:  #282 (line in Coconut source)
    """
    substituteNode :: Node Text -> SubM ()
    """  #285 (line in Coconut source)
    return _coconut_tail_call_of(substituteAST)([node,])  #286 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(substituteNode)  #282 (line in Coconut source)


@_coconut_tco  #289 (line in Coconut source)
def substituteAST(nodes: STree) -> SubM[Unit]:  #289 (line in Coconut source)
    """
    substituteAST :: STree -> SubM ()
    -- writes what the nodes turn into
    """  #293 (line in Coconut source)
    return _coconut_tail_call_of(SubM)(lambda ctx, partials: ((), _render(nodes, ctx, partials)))  #294 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(substituteAST)  #289 (line in Coconut source)


_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #297 (line in Coconut source)

@_coconut_tco  #297 (line in Coconut source)
def catchSubstitute(m: SubM[_coconut_typevar_A_0]) -> SubM[(_coconut.typing.Tuple[_coconut_typevar_A_0, str])]:  #297 (line in Coconut source)
    """
    catchSubstitute :: SubM a -> SubM (a, Text)
    -- the text that m writes, instead of writing it
    """  #301 (line in Coconut source)
    return _coconut_tail_call_of(SubM)(lambda ctx, partials: _caught(*m.runSubM(ctx, partials)))  #302 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(catchSubstitute)  #297 (line in Coconut source)


def _caught(x: T.Any, pieces: _Pieces) -> (_coconut.typing.Tuple[T.Any, _Pieces]):  #305 (line in Coconut source)
    _coconut_where_errors_0, _coconut_where_text_0 = _separated(pieces)  #306 (line in Coconut source)


    return ((x, _coconut_where_text_0), _coconut_where_errors_0)  #305 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_caught)  #305 (line in Coconut source)


@_coconut_tco  #309 (line in Coconut source)
def toString(value: Value) -> SubM[str]:  #309 (line in Coconut source)
    """
    toString :: Value -> SubM Text
    """  #312 (line in Coconut source)
    return _coconut_tail_call_of(catchSubstitute(  #313 (line in Coconut source)
        SubM(lambda ctx, partials: ((), _text_of(value, ctx, partials)))  #314 (line in Coconut source)
        ).__fmap__)(_coconut.operator.itemgetter((1)))  #315 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(toString)  #309 (line in Coconut source)


@_coconut_tco  #318 (line in Coconut source)
def overText(func: _coconut.typing.Callable[[str], str]) -> Value:  #318 (line in Coconut source)
    """
    overText :: (Text -> Text) -> Value
    -- a Lambda that changes the text that a section turns into
    """  #322 (line in Coconut source)
    return _coconut_tail_call_of(Lambda)(lambda body: catchSubstitute(substituteAST(body)).__fmap__(_coconut_partial(_changed, func)))  #323 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(overText)  #318 (line in Coconut source)


def _changed(func: _coconut.typing.Callable[[str], str], caught: (_coconut.typing.Tuple[Unit, str])) -> STree:  #326 (line in Coconut source)
    return [TextBlock(func(caught[1])),]  #326 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_changed)  #326 (line in Coconut source)


__all__ = [  #329 (line in Coconut source)
    "SubstitutionError",  #330 (line in Coconut source)
    "substitute",  #331 (line in Coconut source)
    "checkedSubstitute",  #332 (line in Coconut source)
    "substituteValue",  #333 (line in Coconut source)
    "checkedSubstituteValue",  #334 (line in Coconut source)
    "innerSearch",  #335 (line in Coconut source)
    "search",  #336 (line in Coconut source)
    "substituteNode",  #337 (line in Coconut source)
    "substituteAST",  #338 (line in Coconut source)
    "catchSubstitute",  #339 (line in Coconut source)
    "toString",  #340 (line in Coconut source)
    "overText",  #341 (line in Coconut source)
    "VariableNotFound",  #342 (line in Coconut source)
    "InvalidImplicitSectionContextType",  #343 (line in Coconut source)
    "InvertedImplicitSection",  #344 (line in Coconut source)
    "SectionTargetNotFound",  #345 (line in Coconut source)
    "PartialNotFound",  #346 (line in Coconut source)
    "DirectlyRenderedValue"]  #347 (line in Coconut source)
