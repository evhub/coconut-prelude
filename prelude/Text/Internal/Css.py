#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x6ab83c03

# Compiled with Coconut version 3.4.0-post_dev141
# This file was compiled from ../../../prelude-source/Text/Internal/Css.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Text.Internal.Css (the shakespeare package): what CSS templates are made of, how
they're run, and how the result is written.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev141', '39', True)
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



if TYPE_CHECKING:  #6 (line in Coconut source)
    import typing as T  #6 (line in Coconut source)
else:  #6 (line in Coconut source)
    try:  #6 (line in Coconut source)
        T = _coconut.typing  #6 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #6 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #6 (line in Coconut source)

from prelude.base.instances import defines  #8 (line in Coconut source)
from prelude.base.instances import method  #8 (line in Coconut source)
from prelude.base.instances import noInstance  #8 (line in Coconut source)
from prelude.base.types import error  #9 (line in Coconut source)
from prelude.Text.Shakespeare import RenderUrl  #10 (line in Coconut source)
from prelude.Text.Shakespeare import VarType  #10 (line in Coconut source)
from prelude.Text.Shakespeare import VTMixin  #10 (line in Coconut source)
from prelude.Text.Shakespeare import VTPlain  #10 (line in Coconut source)
from prelude.Text.Shakespeare import VTUrl  #10 (line in Coconut source)
from prelude.Text.Shakespeare import VTUrlParam  #10 (line in Coconut source)
from prelude.Text.Shakespeare.Base import Deref  #18 (line in Coconut source)
from prelude.Text.Shakespeare.Base import DerefIdent  #18 (line in Coconut source)
from prelude.Text.Shakespeare.Base import Scope  #18 (line in Coconut source)
from prelude.Text.Shakespeare.Base import derefValue  #18 (line in Coconut source)
from prelude.Text.Shakespeare.Base import extended  #18 (line in Coconut source)


# Templates, where a name's value isn't known yet:


class _coconut_union_Content(_coconut.union_base):  #30 (line in Coconut source)
    """
    data Content = ContentRaw String | ContentVar Deref | ContentUrl Deref
        | ContentUrlParam Deref | ContentMixin Deref
    """  #34 (line in Coconut source)
    __slots__ = ()  #30 (line in Coconut source)
    if TYPE_CHECKING:  #30 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[ContentRaw], _coconut.typing.Type[ContentVar], _coconut.typing.Type[ContentUrl], _coconut.typing.Type[ContentUrlParam], _coconut.typing.Type[ContentMixin]], ...]]'  #30 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_Content]]'  #30 (line in Coconut source)
    else:  #30 (line in Coconut source)
        _coconut_union_variants = ('ContentRaw', 'ContentVar', 'ContentUrl', 'ContentUrlParam', 'ContentMixin')  #30 (line in Coconut source)
if not TYPE_CHECKING: _coconut_union_Content = _coconut.class_named(_coconut_py_str('Content'))(_coconut_union_Content)  #30 (line in Coconut source)
class ContentRaw(_coconut_union_Content, _coconut.NamedTuple("ContentRaw", [("text", 'str')]), _coconut.union_variant):  #35 (line in Coconut source)
    __slots__ = ()  #35 (line in Coconut source)
    _coconut_is_data = True  #35 (line in Coconut source)
    __match_args__ = ('text',)  #35 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #35 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #35 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #35 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #35 (line in Coconut source)
    def __eq__(self, other):  #35 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #35 (line in Coconut source)
    def __hash__(self):  #35 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #35 (line in Coconut source)
    if not TYPE_CHECKING:  #35 (line in Coconut source)
        text: str  #35 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #35 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #35 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #35 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #35 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #35 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (text,) = _coconut.data_field_getters(1)  #35 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #35 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('text',))  #35 (line in Coconut source)
class ContentVar(_coconut_union_Content, _coconut.NamedTuple("ContentVar", [("deref", 'Deref')]), _coconut.union_variant):  #36 (line in Coconut source)
    __slots__ = ()  #36 (line in Coconut source)
    _coconut_is_data = True  #36 (line in Coconut source)
    __match_args__ = ('deref',)  #36 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #36 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #36 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #36 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #36 (line in Coconut source)
    def __eq__(self, other):  #36 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #36 (line in Coconut source)
    def __hash__(self):  #36 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #36 (line in Coconut source)
    if not TYPE_CHECKING:  #36 (line in Coconut source)
        deref: Deref  #36 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #36 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #36 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #36 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #36 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #36 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (deref,) = _coconut.data_field_getters(1)  #36 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #36 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('deref',))  #36 (line in Coconut source)
class ContentUrl(_coconut_union_Content, _coconut.NamedTuple("ContentUrl", [("deref", 'Deref')]), _coconut.union_variant):  #37 (line in Coconut source)
    __slots__ = ()  #37 (line in Coconut source)
    _coconut_is_data = True  #37 (line in Coconut source)
    __match_args__ = ('deref',)  #37 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #37 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #37 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #37 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #37 (line in Coconut source)
    def __eq__(self, other):  #37 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #37 (line in Coconut source)
    def __hash__(self):  #37 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #37 (line in Coconut source)
    if not TYPE_CHECKING:  #37 (line in Coconut source)
        deref: Deref  #37 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #37 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #37 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #37 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #37 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #37 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (deref,) = _coconut.data_field_getters(1)  #37 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #37 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('deref',))  #37 (line in Coconut source)
class ContentUrlParam(_coconut_union_Content, _coconut.NamedTuple("ContentUrlParam", [("deref", 'Deref')]), _coconut.union_variant):  #38 (line in Coconut source)
    __slots__ = ()  #38 (line in Coconut source)
    _coconut_is_data = True  #38 (line in Coconut source)
    __match_args__ = ('deref',)  #38 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #38 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #38 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #38 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #38 (line in Coconut source)
    def __eq__(self, other):  #38 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #38 (line in Coconut source)
    def __hash__(self):  #38 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #38 (line in Coconut source)
    if not TYPE_CHECKING:  #38 (line in Coconut source)
        deref: Deref  #38 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #38 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #38 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #38 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #38 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #38 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (deref,) = _coconut.data_field_getters(1)  #38 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #38 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('deref',))  #38 (line in Coconut source)
class ContentMixin(_coconut_union_Content, _coconut.NamedTuple("ContentMixin", [("deref", 'Deref')]), _coconut.union_variant):  #39 (line in Coconut source)
    __slots__ = ()  #39 (line in Coconut source)
    _coconut_is_data = True  #39 (line in Coconut source)
    __match_args__ = ('deref',)  #39 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #39 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #39 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #39 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #39 (line in Coconut source)
    def __eq__(self, other):  #39 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #39 (line in Coconut source)
    def __hash__(self):  #39 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #39 (line in Coconut source)
    if not TYPE_CHECKING:  #39 (line in Coconut source)
        deref: Deref  #39 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #39 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #39 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #39 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #39 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #39 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (deref,) = _coconut.data_field_getters(1)  #39 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #39 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('deref',))  #39 (line in Coconut source)


#: type Contents = [Content]
if TYPE_CHECKING:  #30 (line in Coconut source)
    Content: _coconut.typing.TypeAlias = ContentRaw | ContentVar | ContentUrl | ContentUrlParam | ContentMixin  #30 (line in Coconut source)
else:  #30 (line in Coconut source)
    _coconut_union_Content.__union_variants__ = (ContentRaw, ContentVar, ContentUrl, ContentUrlParam, ContentMixin)  #30 (line in Coconut source)
    _coconut_union_Content.__union__ = _coconut_union_Content  #30 (line in Coconut source)
    Content = _coconut_union_Content  #30 (line in Coconut source)

if TYPE_CHECKING:  #43 (line in Coconut source)
    Contents = _coconut.TypeAliasType("Contents", '_coconut.typing.Sequence[Content]')  # type: _coconut.typing.TypeAlias  #43 (line in Coconut source)
else:  #43 (line in Coconut source)
    Contents = _coconut_type_alias('Contents', '_coconut.typing.Sequence[Content]', _coconut.globals())  #43 (line in Coconut source)



class AttrUnresolved(_coconut.NamedTuple("AttrUnresolved", [("key", 'Contents'), ("value", 'Contents')])):  #46 (line in Coconut source)
    """data Attr 'Unresolved"""  #47 (line in Coconut source)


    __slots__ = ()  #46 (line in Coconut source)
    _coconut_is_data = True  #46 (line in Coconut source)
    __match_args__ = ('key', 'value')  #46 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #46 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #46 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #46 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #46 (line in Coconut source)
    def __eq__(self, other):  #46 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #46 (line in Coconut source)
    def __hash__(self):  #46 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #46 (line in Coconut source)
    if not TYPE_CHECKING:  #46 (line in Coconut source)
        key: Contents  #46 (line in Coconut source)
        value: Contents  #46 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #46 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #46 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #46 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #46 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #46 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (key, value,) = _coconut.data_field_getters(2)  #46 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #46 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('key', 'value'))  #46 (line in Coconut source)

class BlockUnresolved(_coconut.NamedTuple("BlockUnresolved", [("selectors", '_coconut.typing.Sequence[Contents]'), ("attrsAndMixins", '_coconut.typing.Sequence[(_coconut.typing.Union[AttrUnresolved, ContentMixin])]'), ("blocks", '_coconut.typing.Sequence[(_coconut.typing.Tuple[bool, BlockUnresolved])]')])):  #50 (line in Coconut source)
    """
    data Block 'Unresolved
    -- a block, and those inside of it, each with whether there's a space
    --  between its selector and this one's (there's none after an &)
    """  #59 (line in Coconut source)


    # What they turn into:


    __slots__ = ()  #50 (line in Coconut source)
    _coconut_is_data = True  #50 (line in Coconut source)
    __match_args__ = ('selectors', 'attrsAndMixins', 'blocks')  #50 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #50 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #50 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #50 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #50 (line in Coconut source)
    def __eq__(self, other):  #50 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #50 (line in Coconut source)
    def __hash__(self):  #50 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #50 (line in Coconut source)
    if not TYPE_CHECKING:  #50 (line in Coconut source)
        selectors: _coconut.typing.Sequence[Contents]  #50 (line in Coconut source)
        attrsAndMixins: _coconut.typing.Sequence[(_coconut.typing.Union[AttrUnresolved, ContentMixin])]  #50 (line in Coconut source)
        blocks: _coconut.typing.Sequence[(_coconut.typing.Tuple[bool, BlockUnresolved])]  #50 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #50 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #50 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #50 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #50 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #50 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (selectors, attrsAndMixins, blocks,) = _coconut.data_field_getters(3)  #50 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #50 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('selectors', 'attrsAndMixins', 'blocks'))  #50 (line in Coconut source)

class Attr(_coconut.NamedTuple("Attr", [("key", 'str'), ("value", 'str')])):  #65 (line in Coconut source)
    """data Attr 'Resolved"""  #66 (line in Coconut source)


    __slots__ = ()  #65 (line in Coconut source)
    _coconut_is_data = True  #65 (line in Coconut source)
    __match_args__ = ('key', 'value')  #65 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #65 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #65 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #65 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #65 (line in Coconut source)
    def __eq__(self, other):  #65 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #65 (line in Coconut source)
    def __hash__(self):  #65 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #65 (line in Coconut source)
    if not TYPE_CHECKING:  #65 (line in Coconut source)
        key: str  #65 (line in Coconut source)
        value: str  #65 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #65 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #65 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #65 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #65 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #65 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (key, value,) = _coconut.data_field_getters(2)  #65 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #65 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('key', 'value'))  #65 (line in Coconut source)

class Block(_coconut.NamedTuple("Block", [("selectors", 'str'), ("attrs", '_coconut.typing.Sequence[Attr]')])):  #69 (line in Coconut source)
    """data Block 'Resolved"""  #70 (line in Coconut source)


    __slots__ = ()  #69 (line in Coconut source)
    _coconut_is_data = True  #69 (line in Coconut source)
    __match_args__ = ('selectors', 'attrs')  #69 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #69 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #69 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #69 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #69 (line in Coconut source)
    def __eq__(self, other):  #69 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #69 (line in Coconut source)
    def __hash__(self):  #69 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #69 (line in Coconut source)
    if not TYPE_CHECKING:  #69 (line in Coconut source)
        selectors: str  #69 (line in Coconut source)
        attrs: _coconut.typing.Sequence[Attr]  #69 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #69 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #69 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #69 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #69 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #69 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (selectors, attrs,) = _coconut.data_field_getters(2)  #69 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #69 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('selectors', 'attrs'))  #69 (line in Coconut source)

class Mixin(_coconut.NamedTuple("Mixin", [("mixinAttrs", '_coconut.typing.Sequence[Attr]'), ("mixinBlocks", '_coconut.typing.Sequence[(_coconut.typing.Tuple[bool, Block])]')])):  #73 (line in Coconut source)
    """
    data Mixin = Mixin { mixinAttrs :: [Attr], mixinBlocks :: [(Bool, Block)] }
    -- attributes and blocks that can be put into any other block
    """  #77 (line in Coconut source)

    __slots__ = ()  #73 (line in Coconut source)
    _coconut_is_data = True  #73 (line in Coconut source)
    __match_args__ = ('mixinAttrs', 'mixinBlocks')  #73 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #73 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #73 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #73 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #73 (line in Coconut source)
    def __eq__(self, other):  #73 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #73 (line in Coconut source)
    def __hash__(self):  #73 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #73 (line in Coconut source)
    if not TYPE_CHECKING:  #73 (line in Coconut source)
        mixinAttrs: _coconut.typing.Sequence[Attr]  #73 (line in Coconut source)
        mixinBlocks: _coconut.typing.Sequence[(_coconut.typing.Tuple[bool, Block])]  #73 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #73 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #73 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #73 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #73 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #73 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (mixinAttrs, mixinBlocks,) = _coconut.data_field_getters(2)  #73 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #73 (line in Coconut source)

    def __mappend__(self, other: Mixin) -> Mixin:  #79 (line in Coconut source)
        return Mixin(  #79 (line in Coconut source)
            [*self.mixinAttrs, *other.mixinAttrs], [*self.mixinBlocks, *other.mixinBlocks])  #80 (line in Coconut source)


    @staticmethod  #83 (line in Coconut source)
    def __mempty__() -> Mixin:  #84 (line in Coconut source)
        return Mixin([], [])  #84 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('mixinAttrs', 'mixinBlocks'))  #84 (line in Coconut source)

_coconut_typevar_C_0 = _coconut.typing.TypeVar("_coconut_typevar_C_0", infer_variance=True)  #87 (line in Coconut source)
_coconut_typevar_B_0 = _coconut.typing.TypeVar("_coconut_typevar_B_0", infer_variance=True)  #87 (line in Coconut source)
class _coconut_union_TopLevel(_coconut.union_base, _coconut.typing.Generic[_coconut_typevar_C_0, _coconut_typevar_B_0]):  #87 (line in Coconut source)
    """
    data TopLevel = TopBlock Block | TopAtBlock String Str [Block]
        | TopAtDecl String Str | TopVar String String
    -- what's in a stylesheet, where C is its text and B its blocks: a block,
    --  one like @media with more inside, a line like @import, or a variable
    """  #93 (line in Coconut source)
    __slots__ = ()  #87 (line in Coconut source)
    if TYPE_CHECKING:  #87 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Type[_coconut_union_TopLevel[_coconut.typing.Any, _coconut.typing.Any]], ...]]'  #87 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_TopLevel[_coconut.typing.Any, _coconut.typing.Any]]]'  #87 (line in Coconut source)
    else:  #87 (line in Coconut source)
        _coconut_union_variants = ('TopBlock', 'TopAtBlock', 'TopAtDecl', 'TopVar')  #87 (line in Coconut source)
if not TYPE_CHECKING: _coconut_union_TopLevel = _coconut.class_named(_coconut_py_str('TopLevel'))(_coconut_union_TopLevel)  #87 (line in Coconut source)
if TYPE_CHECKING:  #94 (line in Coconut source)
    class _coconut_data_fields_TopBlock(_coconut.typing.Tuple['_coconut_typevar_B_0'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_C_0, _coconut_typevar_B_0]):  #94 (line in Coconut source)
        __match_args__ = ('block',)  #94 (line in Coconut source)
        def __new__(cls, block: '_coconut_typevar_B_0') -> 'TopBlock[_coconut.typing.Any, _coconut_typevar_B_0]':  #94 (line in Coconut source)
            raise _coconut.NotImplementedError()  #94 (line in Coconut source)
        @_coconut.property  #94 (line in Coconut source)
        def block(self) -> '_coconut_typevar_B_0':  #94 (line in Coconut source)
            raise _coconut.NotImplementedError()  #94 (line in Coconut source)
else:  #94 (line in Coconut source)
    class _coconut_data_fields_TopBlock(_coconut.NamedTuple("TopBlock", [("block", '_coconut_typevar_B_0')]), _coconut.typing.Generic[_coconut_typevar_C_0, _coconut_typevar_B_0]):  #94 (line in Coconut source)
        __slots__ = ()  #94 (line in Coconut source)
class TopBlock(_coconut_union_TopLevel[_coconut_typevar_C_0, _coconut_typevar_B_0], _coconut_data_fields_TopBlock[_coconut_typevar_C_0, _coconut_typevar_B_0], _coconut.union_variant):  #94 (line in Coconut source)
    __slots__ = ()  #94 (line in Coconut source)
    _coconut_is_data = True  #94 (line in Coconut source)
    __match_args__ = ('block',)  #94 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #94 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #94 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #94 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #94 (line in Coconut source)
    def __eq__(self, other):  #94 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #94 (line in Coconut source)
    def __hash__(self):  #94 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #94 (line in Coconut source)
    if not TYPE_CHECKING:  #94 (line in Coconut source)
        block: _coconut_typevar_B_0  #94 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #94 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #94 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #94 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #94 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #94 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #94 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (block,) = _coconut.data_field_getters(1)  #94 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #94 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('block',))  #94 (line in Coconut source)
if TYPE_CHECKING:  #95 (line in Coconut source)
    class _coconut_data_fields_TopAtBlock(_coconut.typing.Tuple['str', '_coconut_typevar_C_0', '_coconut.typing.Sequence[_coconut_typevar_B_0]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_C_0, _coconut_typevar_B_0]):  #95 (line in Coconut source)
        __match_args__ = ('name', 'selector', 'blocks')  #95 (line in Coconut source)
        def __new__(cls, name: 'str', selector: '_coconut_typevar_C_0', blocks: '_coconut.typing.Sequence[_coconut_typevar_B_0]'):  #95 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #95 (line in Coconut source)
        @_coconut.property  #95 (line in Coconut source)
        def name(self) -> 'str':  #95 (line in Coconut source)
            raise _coconut.NotImplementedError()  #95 (line in Coconut source)
        @_coconut.property  #95 (line in Coconut source)
        def selector(self) -> '_coconut_typevar_C_0':  #95 (line in Coconut source)
            raise _coconut.NotImplementedError()  #95 (line in Coconut source)
        @_coconut.property  #95 (line in Coconut source)
        def blocks(self) -> '_coconut.typing.Sequence[_coconut_typevar_B_0]':  #95 (line in Coconut source)
            raise _coconut.NotImplementedError()  #95 (line in Coconut source)
else:  #95 (line in Coconut source)
    class _coconut_data_fields_TopAtBlock(_coconut.NamedTuple("TopAtBlock", [("name", 'str'), ("selector", '_coconut_typevar_C_0'), ("blocks", '_coconut.typing.Sequence[_coconut_typevar_B_0]')]), _coconut.typing.Generic[_coconut_typevar_C_0, _coconut_typevar_B_0]):  #95 (line in Coconut source)
        __slots__ = ()  #95 (line in Coconut source)
class TopAtBlock(_coconut_union_TopLevel[_coconut_typevar_C_0, _coconut_typevar_B_0], _coconut_data_fields_TopAtBlock[_coconut_typevar_C_0, _coconut_typevar_B_0], _coconut.union_variant):  #95 (line in Coconut source)
    __slots__ = ()  #95 (line in Coconut source)
    _coconut_is_data = True  #95 (line in Coconut source)
    __match_args__ = ('name', 'selector', 'blocks')  #95 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #95 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #95 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #95 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #95 (line in Coconut source)
    def __eq__(self, other):  #95 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #95 (line in Coconut source)
    def __hash__(self):  #95 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #95 (line in Coconut source)
    if not TYPE_CHECKING:  #95 (line in Coconut source)
        name: str  #95 (line in Coconut source)
        selector: _coconut_typevar_C_0  #95 (line in Coconut source)
        blocks: _coconut.typing.Sequence[_coconut_typevar_B_0]  #95 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #95 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #95 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #95 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #95 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #95 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #95 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (name, selector, blocks,) = _coconut.data_field_getters(3)  #95 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #95 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('name', 'selector', 'blocks'))  #95 (line in Coconut source)
if TYPE_CHECKING:  #96 (line in Coconut source)
    class _coconut_data_fields_TopAtDecl(_coconut.typing.Tuple['str', '_coconut_typevar_C_0'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_C_0, _coconut_typevar_B_0]):  #96 (line in Coconut source)
        __match_args__ = ('name', 'text')  #96 (line in Coconut source)
        def __new__(cls, name: 'str', text: '_coconut_typevar_C_0') -> 'TopAtDecl[_coconut_typevar_C_0, _coconut.typing.Any]':  #96 (line in Coconut source)
            raise _coconut.NotImplementedError()  #96 (line in Coconut source)
        @_coconut.property  #96 (line in Coconut source)
        def name(self) -> 'str':  #96 (line in Coconut source)
            raise _coconut.NotImplementedError()  #96 (line in Coconut source)
        @_coconut.property  #96 (line in Coconut source)
        def text(self) -> '_coconut_typevar_C_0':  #96 (line in Coconut source)
            raise _coconut.NotImplementedError()  #96 (line in Coconut source)
else:  #96 (line in Coconut source)
    class _coconut_data_fields_TopAtDecl(_coconut.NamedTuple("TopAtDecl", [("name", 'str'), ("text", '_coconut_typevar_C_0')]), _coconut.typing.Generic[_coconut_typevar_C_0, _coconut_typevar_B_0]):  #96 (line in Coconut source)
        __slots__ = ()  #96 (line in Coconut source)
class TopAtDecl(_coconut_union_TopLevel[_coconut_typevar_C_0, _coconut_typevar_B_0], _coconut_data_fields_TopAtDecl[_coconut_typevar_C_0, _coconut_typevar_B_0], _coconut.union_variant):  #96 (line in Coconut source)
    __slots__ = ()  #96 (line in Coconut source)
    _coconut_is_data = True  #96 (line in Coconut source)
    __match_args__ = ('name', 'text')  #96 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #96 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #96 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #96 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #96 (line in Coconut source)
    def __eq__(self, other):  #96 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #96 (line in Coconut source)
    def __hash__(self):  #96 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #96 (line in Coconut source)
    if not TYPE_CHECKING:  #96 (line in Coconut source)
        name: str  #96 (line in Coconut source)
        text: _coconut_typevar_C_0  #96 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #96 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #96 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #96 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #96 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #96 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #96 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (name, text,) = _coconut.data_field_getters(2)  #96 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #96 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('name', 'text'))  #96 (line in Coconut source)
if TYPE_CHECKING:  #97 (line in Coconut source)
    class _coconut_data_fields_TopVar(_coconut.typing.Tuple['str', 'str'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_C_0, _coconut_typevar_B_0]):  #97 (line in Coconut source)
        __match_args__ = ('name', 'text')  #97 (line in Coconut source)
        def __new__(cls, name: 'str', text: 'str') -> 'TopVar[_coconut.typing.Any, _coconut.typing.Any]':  #97 (line in Coconut source)
            raise _coconut.NotImplementedError()  #97 (line in Coconut source)
        @_coconut.property  #97 (line in Coconut source)
        def name(self) -> 'str':  #97 (line in Coconut source)
            raise _coconut.NotImplementedError()  #97 (line in Coconut source)
        @_coconut.property  #97 (line in Coconut source)
        def text(self) -> 'str':  #97 (line in Coconut source)
            raise _coconut.NotImplementedError()  #97 (line in Coconut source)
else:  #97 (line in Coconut source)
    class _coconut_data_fields_TopVar(_coconut.NamedTuple("TopVar", [("name", 'str'), ("text", 'str')]), _coconut.typing.Generic[_coconut_typevar_C_0, _coconut_typevar_B_0]):  #97 (line in Coconut source)
        __slots__ = ()  #97 (line in Coconut source)
class TopVar(_coconut_union_TopLevel[_coconut_typevar_C_0, _coconut_typevar_B_0], _coconut_data_fields_TopVar[_coconut_typevar_C_0, _coconut_typevar_B_0], _coconut.union_variant):  #97 (line in Coconut source)
    __slots__ = ()  #97 (line in Coconut source)
    _coconut_is_data = True  #97 (line in Coconut source)
    __match_args__ = ('name', 'text')  #97 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #97 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #97 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #97 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #97 (line in Coconut source)
    def __eq__(self, other):  #97 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #97 (line in Coconut source)
    def __hash__(self):  #97 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #97 (line in Coconut source)
    if not TYPE_CHECKING:  #97 (line in Coconut source)
        name: str  #97 (line in Coconut source)
        text: str  #97 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #97 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #97 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #97 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #97 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #97 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #97 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (name, text,) = _coconut.data_field_getters(2)  #97 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #97 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('name', 'text'))  #97 (line in Coconut source)


if TYPE_CHECKING:  #87 (line in Coconut source)
    TopLevel: _coconut.typing.TypeAlias = _coconut.typing.Union[TopBlock[_coconut_typevar_C_0, _coconut_typevar_B_0], TopAtBlock[_coconut_typevar_C_0, _coconut_typevar_B_0], TopAtDecl[_coconut_typevar_C_0, _coconut_typevar_B_0], TopVar[_coconut_typevar_C_0, _coconut_typevar_B_0]]  #87 (line in Coconut source)
else:  #87 (line in Coconut source)
    _coconut_union_TopLevel.__union_variants__ = (TopBlock, TopAtBlock, TopAtDecl, TopVar)  #87 (line in Coconut source)
    _coconut_union_TopLevel.__union__ = _coconut_union_TopLevel  #87 (line in Coconut source)
    TopLevel = _coconut_union_TopLevel  #87 (line in Coconut source)

if TYPE_CHECKING:  #100 (line in Coconut source)
    TopLevelUnresolved = _coconut.TypeAliasType("TopLevelUnresolved", 'TopLevel[Contents, BlockUnresolved]')  # type: _coconut.typing.TypeAlias  #100 (line in Coconut source)
else:  #100 (line in Coconut source)
    TopLevelUnresolved = _coconut_type_alias('TopLevelUnresolved', 'TopLevel[Contents, BlockUnresolved]', _coconut.globals())  #100 (line in Coconut source)

if TYPE_CHECKING:  #101 (line in Coconut source)
    TopLevelResolved = _coconut.TypeAliasType("TopLevelResolved", 'TopLevel[str, Block]')  # type: _coconut.typing.TypeAlias  #101 (line in Coconut source)
else:  #101 (line in Coconut source)
    TopLevelResolved = _coconut_type_alias('TopLevelResolved', 'TopLevel[str, Block]', _coconut.globals())  #101 (line in Coconut source)



class _coconut_union_Css(_coconut.union_base):  #104 (line in Coconut source)
    """
    data Css = CssWhitespace [TopLevel] | CssNoWhitespace [TopLevel]
    -- a stylesheet, to write in a way that's easy to read, or as short as it
    --  can be
    """  #109 (line in Coconut source)
    __slots__ = ()  #104 (line in Coconut source)
    if TYPE_CHECKING:  #104 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[CssWhitespace], _coconut.typing.Type[CssNoWhitespace]], ...]]'  #104 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_Css]]'  #104 (line in Coconut source)
    else:  #104 (line in Coconut source)
        _coconut_union_variants = ('CssWhitespace', 'CssNoWhitespace')  #104 (line in Coconut source)
if not TYPE_CHECKING: _coconut_union_Css = _coconut.class_named(_coconut_py_str('Css'))(_coconut_union_Css)  #104 (line in Coconut source)
class CssWhitespace(_coconut_union_Css, _coconut.NamedTuple("CssWhitespace", [("items", '_coconut.typing.Sequence[TopLevelResolved]')]), _coconut.union_variant):  #110 (line in Coconut source)
    __slots__ = ()  #110 (line in Coconut source)
    _coconut_is_data = True  #110 (line in Coconut source)
    __match_args__ = ('items',)  #110 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #110 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #110 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #110 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #110 (line in Coconut source)
    def __eq__(self, other):  #110 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #110 (line in Coconut source)
    def __hash__(self):  #110 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #110 (line in Coconut source)
    if not TYPE_CHECKING:  #110 (line in Coconut source)
        items: _coconut.typing.Sequence[TopLevelResolved]  #110 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #110 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #110 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #110 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #110 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #110 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (items,) = _coconut.data_field_getters(1)  #110 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #110 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('items',))  #110 (line in Coconut source)
class CssNoWhitespace(_coconut_union_Css, _coconut.NamedTuple("CssNoWhitespace", [("items", '_coconut.typing.Sequence[TopLevelResolved]')]), _coconut.union_variant):  #111 (line in Coconut source)
    __slots__ = ()  #111 (line in Coconut source)
    _coconut_is_data = True  #111 (line in Coconut source)
    __match_args__ = ('items',)  #111 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #111 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #111 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #111 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #111 (line in Coconut source)
    def __eq__(self, other):  #111 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #111 (line in Coconut source)
    def __hash__(self):  #111 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #111 (line in Coconut source)
    if not TYPE_CHECKING:  #111 (line in Coconut source)
        items: _coconut.typing.Sequence[TopLevelResolved]  #111 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #111 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #111 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #111 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #111 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #111 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (items,) = _coconut.data_field_getters(1)  #111 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #111 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('items',))  #111 (line in Coconut source)


#: type CssUrl url = (url -> [(Text, Text)] -> Text) -> Css
if TYPE_CHECKING:  #104 (line in Coconut source)
    Css: _coconut.typing.TypeAlias = CssWhitespace | CssNoWhitespace  #104 (line in Coconut source)
else:  #104 (line in Coconut source)
    _coconut_union_Css.__union_variants__ = (CssWhitespace, CssNoWhitespace)  #104 (line in Coconut source)
    _coconut_union_Css.__union__ = _coconut_union_Css  #104 (line in Coconut source)
    Css = _coconut_union_Css  #104 (line in Coconut source)

_coconut_typevar_U_0 = _coconut.typing.TypeVar("_coconut_typevar_U_0", infer_variance=True)  #115 (line in Coconut source)
if TYPE_CHECKING:  #115 (line in Coconut source)
    CssUrl = _coconut.TypeAliasType("CssUrl", '_coconut.typing.Callable[[RenderUrl[_coconut_typevar_U_0]], Css]', type_params=(_coconut_typevar_U_0,))  # type: _coconut.typing.TypeAlias  #115 (line in Coconut source)
else:  #115 (line in Coconut source)
    CssUrl = _coconut_type_alias('CssUrl', '_coconut.typing.Callable[[RenderUrl[_coconut_typevar_U_0]], Css]', _coconut.globals(), None, None, (_coconut_typevar_U_0,))  #115 (line in Coconut source)



if TYPE_CHECKING:  #118 (line in Coconut source)
    @_coconut_tco  #118 (line in Coconut source)
    def toCss(x: T.Any) -> str:  #118 (line in Coconut source)
        """
    toCss :: ToCss a => a -> Builder
    """  #118 (line in Coconut source)

        _coconut_case_x_0 = x  #123 (line in Coconut source)
        if (defines)(_coconut_case_x_0, "__toCss__"):  #123 (line in Coconut source)
            return method(_coconut_case_x_0, "__toCss__")()  #123 (line in Coconut source)
        if _coconut.isinstance(x, str):  #124 (line in Coconut source)
            s = _coconut_sentinel  #124 (line in Coconut source)
            return s  #124 (line in Coconut source)
        _coconut_case_x_1 = _coconut_sentinel  #125 (line in Coconut source)
        return noInstance("ToCss", _coconut_case_x_1)  #125 (line in Coconut source)


# Running templates:


else:  #118 (line in Coconut source)
    @_coconut_tco  #118 (line in Coconut source)
    @_coconut_match_params('0 x', {"x": 'T.Any', "return": 'str'})  #118 (line in Coconut source)
    def toCss(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #118 (line in Coconut source)
        """
    toCss :: ToCss a => a -> Builder
    """  #118 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #118 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #118 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #118 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #118 (line in Coconut source)
        if not _coconut_match_check_0:  #123 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #123 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #123 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #123 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_0  #123 (line in Coconut source)
                if not _coconut_match_kwargs:  #123 (line in Coconut source)
                    _coconut_match_check_0 = True  #123 (line in Coconut source)
            if _coconut_match_check_0:  #123 (line in Coconut source)
                x = _coconut_match_set_name_x  #123 (line in Coconut source)
                if (defines)(x, "__toCss__"):  #123 (line in Coconut source)

                    return _coconut_tail_call_of(method(x, "__toCss__"))()  #123 (line in Coconut source)
                else:  #123 (line in Coconut source)
                    _coconut_match_check_0 = False  #123 (line in Coconut source)

        if not _coconut_match_check_0:  #124 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #124 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("s" in _coconut_match_kwargs)):  #124 (line in Coconut source)
                _coconut_match_temp_1 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("s")  #124 (line in Coconut source)
                if (_coconut.isinstance)(_coconut_match_temp_1, str):  #124 (line in Coconut source)
                    _coconut_match_set_name_s = _coconut_match_temp_1  #124 (line in Coconut source)
                    if not _coconut_match_kwargs:  #124 (line in Coconut source)
                        _coconut_match_check_0 = True  #124 (line in Coconut source)
            if _coconut_match_check_0:  #124 (line in Coconut source)
                s = _coconut_match_set_name_s  #124 (line in Coconut source)

                return s  #124 (line in Coconut source)

        if not _coconut_match_check_0:  #125 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #125 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #125 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #125 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_2  #125 (line in Coconut source)
                if not _coconut_match_kwargs:  #125 (line in Coconut source)
                    _coconut_match_check_0 = True  #125 (line in Coconut source)
            if _coconut_match_check_0:  #125 (line in Coconut source)
                x = _coconut_match_set_name_x  #125 (line in Coconut source)

                return _coconut_tail_call_of(noInstance)("ToCss", x)  #125 (line in Coconut source)






        if _coconut_match_check_0 is False:  #118 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def toCss', _coconut_match_args, _coconut_match_kwargs)  #118 (line in Coconut source)




class _Run(_coconut.NamedTuple("_Run", [("render", 'RenderUrl[T.Any]'), ("scope", 'Scope')])):  #131 (line in Coconut source)
    """What a template is being run with."""  #132 (line in Coconut source)


    __slots__ = ()  #131 (line in Coconut source)
    _coconut_is_data = True  #131 (line in Coconut source)
    __match_args__ = ('render', 'scope')  #131 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #131 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #131 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #131 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #131 (line in Coconut source)
    def __eq__(self, other):  #131 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #131 (line in Coconut source)
    def __hash__(self):  #131 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #131 (line in Coconut source)
    if not TYPE_CHECKING:  #131 (line in Coconut source)
        render: RenderUrl[T.Any]  #131 (line in Coconut source)
        scope: Scope  #131 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #131 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #131 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #131 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #131 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #131 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (render, scope,) = _coconut.data_field_getters(2)  #131 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #131 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('render', 'scope'))  #131 (line in Coconut source)

@_coconut_tco  #135 (line in Coconut source)
def no_urls(url: T.Any, query: _coconut.typing.Sequence[(_coconut.typing.Tuple[str, str])]) -> str:  #135 (line in Coconut source)
    return _coconut_tail_call_of(error)("Mixins can't have URLs in them")  #136 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(no_urls)  #135 (line in Coconut source)


def run_top_levels(  #139 (line in Coconut source)
    render: RenderUrl[T.Any],  #140 (line in Coconut source)
    scope: Scope,  #141 (line in Coconut source)
    items: _coconut.typing.Sequence[TopLevelUnresolved]) -> _coconut.typing.Sequence[TopLevelResolved]:  #142 (line in Coconut source)
    """Runs a stylesheet, where a variable can be used in what comes after it."""  #144 (line in Coconut source)
    _coconut_where_runs_0 = scan(_with_variable, items, _Run(render, scope))  #150 (line in Coconut source)


    return [  #145 (line in Coconut source)
        result  #146 (line in Coconut source)
        for run, item in zip(_coconut_where_runs_0, items)  #147 (line in Coconut source)
        for result in _run_top_level(run, item)]  #148 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(run_top_levels)  #139 (line in Coconut source)


if TYPE_CHECKING:  #153 (line in Coconut source)
    @_coconut_tco  #153 (line in Coconut source)
    def _with_variable(run: _Run, item: TopLevelUnresolved) -> _Run:  #153 (line in Coconut source)

        if _coconut.isinstance(item, TopVar):  #155 (line in Coconut source)
            name = item.name  #155 (line in Coconut source)
            value = item.text  #155 (line in Coconut source)
            return run._replace(  #155 (line in Coconut source)
                scope=extended(run.scope, {name: value}))  #156 (line in Coconut source)
        return run  #158 (line in Coconut source)


else:  #153 (line in Coconut source)
    @_coconut_tco  #153 (line in Coconut source)
    @_coconut_match_params('2 run, item', {"run": '_Run', "item": 'TopLevelUnresolved', "return": '_Run'})  #153 (line in Coconut source)
    def _with_variable(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #153 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #153 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #153 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #153 (line in Coconut source)
        if not _coconut_match_check_1:  #155 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("run" not in _coconut_match_kwargs):  #155 (line in Coconut source)
                _coconut_match_set_name_run = _coconut_match_args[0]  #155 (line in Coconut source)
                _coconut_match_temp_3 = _coconut_match_args[1]  #155 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_3, TopVar):  #155 (line in Coconut source)
                    _coconut_match_temp_4 = _coconut_match_temp_3 if _coconut_type(_coconut_match_temp_3) is TopVar and _coconut.len(_coconut_match_temp_3) == 2 else _coconut_match_data_fields(_coconut_match_temp_3, TopVar, 'TopVar', 2)  #155 (line in Coconut source)
                    if _coconut_match_temp_4 is not None:  #155 (line in Coconut source)
                        _coconut_match_set_name_name = _coconut_match_temp_4[0]  #155 (line in Coconut source)
                        _coconut_match_set_name_value = _coconut_match_temp_4[1]  #155 (line in Coconut source)
                        if not _coconut_match_kwargs:  #155 (line in Coconut source)
                            _coconut_match_check_1 = True  #155 (line in Coconut source)
            if _coconut_match_check_1:  #155 (line in Coconut source)
                run = _coconut_match_set_name_run  #155 (line in Coconut source)
                name = _coconut_match_set_name_name  #155 (line in Coconut source)
                value = _coconut_match_set_name_value  #155 (line in Coconut source)

                return _coconut_tail_call_of(run._replace)(  #155 (line in Coconut source)
                    scope=extended(run.scope, {name: value}))  #156 (line in Coconut source)

        if not _coconut_match_check_1:  #158 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("run" not in _coconut_match_kwargs):  #158 (line in Coconut source)
                _coconut_match_set_name_run = _coconut_match_args[0]  #158 (line in Coconut source)
                if not _coconut_match_kwargs:  #158 (line in Coconut source)
                    _coconut_match_check_1 = True  #158 (line in Coconut source)
            if _coconut_match_check_1:  #158 (line in Coconut source)
                run = _coconut_match_set_name_run  #158 (line in Coconut source)

                return run  #158 (line in Coconut source)



        if _coconut_match_check_1 is False:  #153 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _with_variable', _coconut_match_args, _coconut_match_kwargs)  #153 (line in Coconut source)




if TYPE_CHECKING:  #161 (line in Coconut source)
    def _run_top_level(run: _Run, item: TopLevelUnresolved) -> _coconut.typing.Sequence[TopLevelResolved]:  #161 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_0() -> None:  #161 (line in Coconut source)
            if _coconut.isinstance(item, TopBlock) or _coconut.isinstance(item, TopAtBlock) or _coconut.isinstance(item, TopAtDecl) or _coconut.isinstance(item, TopVar):  #161 (line in Coconut source)
                pass  #161 (line in Coconut source)
            else:  #161 (line in Coconut source)
                _coconut.match_must_be_total(item)  #161 (line in Coconut source)
        if _coconut.isinstance(item, TopBlock):  #163 (line in Coconut source)
            _coconut_case_block_0 = item.block  #163 (line in Coconut source)
            return [TopBlock(b) for b in run_block(run, None, _coconut_case_block_0)]  #163 (line in Coconut source)
        if _coconut.isinstance(item, TopAtBlock):  #164 (line in Coconut source)
            _coconut_case_name_0 = item.name  #164 (line in Coconut source)
            selector = item.selector  #164 (line in Coconut source)
            blocks = item.blocks  #164 (line in Coconut source)
            return [TopAtBlock(_coconut_case_name_0, _run_contents(run, selector),  #167 (line in Coconut source)
                    [b for block in blocks for b in run_block(run, None, block)]),]  #168 (line in Coconut source)
        if _coconut.isinstance(item, TopAtDecl):  #171 (line in Coconut source)
            _coconut_case_name_1 = item.name  #171 (line in Coconut source)
            text = item.text  #171 (line in Coconut source)
            return [TopAtDecl(_coconut_case_name_1, _run_contents(run, text)),]  #171 (line in Coconut source)
        if _coconut.isinstance(item, TopVar):  #172 (line in Coconut source)
            return []  #172 (line in Coconut source)


        raise _coconut.NotImplementedError  #161 (line in Coconut source)
else:  #161 (line in Coconut source)
    @_coconut_match_params('2 run, item', {"run": '_Run', "item": 'TopLevelUnresolved', "return": '_coconut.typing.Sequence[TopLevelResolved]'})  #161 (line in Coconut source)
    def _run_top_level(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #161 (line in Coconut source)

        _coconut_match_check_2 = False  # type: _coconut.bool  #161 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #161 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #161 (line in Coconut source)
        if not _coconut_match_check_2:  #163 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("run" not in _coconut_match_kwargs):  #163 (line in Coconut source)
                _coconut_match_set_name_run = _coconut_match_args[0]  #163 (line in Coconut source)
                _coconut_match_temp_5 = _coconut_match_args[1]  #163 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_5, TopBlock):  #163 (line in Coconut source)
                    _coconut_match_temp_6 = _coconut_match_temp_5 if _coconut_type(_coconut_match_temp_5) is TopBlock and _coconut.len(_coconut_match_temp_5) == 1 else _coconut_match_data_fields(_coconut_match_temp_5, TopBlock, 'TopBlock', 1)  #163 (line in Coconut source)
                    if _coconut_match_temp_6 is not None:  #163 (line in Coconut source)
                        _coconut_match_set_name_block = _coconut_match_temp_6[0]  #163 (line in Coconut source)
                        if not _coconut_match_kwargs:  #163 (line in Coconut source)
                            _coconut_match_check_2 = True  #163 (line in Coconut source)
            if _coconut_match_check_2:  #163 (line in Coconut source)
                run = _coconut_match_set_name_run  #163 (line in Coconut source)
                block = _coconut_match_set_name_block  #163 (line in Coconut source)

                return [TopBlock(b) for b in run_block(run, None, block)]  #163 (line in Coconut source)

        if not _coconut_match_check_2:  #164 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("run" not in _coconut_match_kwargs):  #164 (line in Coconut source)
                _coconut_match_set_name_run = _coconut_match_args[0]  #164 (line in Coconut source)
                _coconut_match_temp_7 = _coconut_match_args[1]  #164 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_7, TopAtBlock):  #164 (line in Coconut source)
                    _coconut_match_temp_8 = _coconut_match_temp_7 if _coconut_type(_coconut_match_temp_7) is TopAtBlock and _coconut.len(_coconut_match_temp_7) == 3 else _coconut_match_data_fields(_coconut_match_temp_7, TopAtBlock, 'TopAtBlock', 3)  #164 (line in Coconut source)
                    if _coconut_match_temp_8 is not None:  #164 (line in Coconut source)
                        _coconut_match_set_name_name = _coconut_match_temp_8[0]  #164 (line in Coconut source)
                        _coconut_match_set_name_selector = _coconut_match_temp_8[1]  #164 (line in Coconut source)
                        _coconut_match_set_name_blocks = _coconut_match_temp_8[2]  #164 (line in Coconut source)
                        if not _coconut_match_kwargs:  #164 (line in Coconut source)
                            _coconut_match_check_2 = True  #164 (line in Coconut source)
            if _coconut_match_check_2:  #164 (line in Coconut source)
                run = _coconut_match_set_name_run  #164 (line in Coconut source)
                name = _coconut_match_set_name_name  #164 (line in Coconut source)
                selector = _coconut_match_set_name_selector  #164 (line in Coconut source)
                blocks = _coconut_match_set_name_blocks  #164 (line in Coconut source)

                return [TopAtBlock(  #165 (line in Coconut source)
                        name,  #166 (line in Coconut source)
                        _run_contents(run, selector),  #167 (line in Coconut source)
                        [b for block in blocks for b in run_block(run, None, block)]),]  #168 (line in Coconut source)

        if not _coconut_match_check_2:  #171 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("run" not in _coconut_match_kwargs):  #171 (line in Coconut source)
                _coconut_match_set_name_run = _coconut_match_args[0]  #171 (line in Coconut source)
                _coconut_match_temp_9 = _coconut_match_args[1]  #171 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_9, TopAtDecl):  #171 (line in Coconut source)
                    _coconut_match_temp_10 = _coconut_match_temp_9 if _coconut_type(_coconut_match_temp_9) is TopAtDecl and _coconut.len(_coconut_match_temp_9) == 2 else _coconut_match_data_fields(_coconut_match_temp_9, TopAtDecl, 'TopAtDecl', 2)  #171 (line in Coconut source)
                    if _coconut_match_temp_10 is not None:  #171 (line in Coconut source)
                        _coconut_match_set_name_name = _coconut_match_temp_10[0]  #171 (line in Coconut source)
                        _coconut_match_set_name_text = _coconut_match_temp_10[1]  #171 (line in Coconut source)
                        if not _coconut_match_kwargs:  #171 (line in Coconut source)
                            _coconut_match_check_2 = True  #171 (line in Coconut source)
            if _coconut_match_check_2:  #171 (line in Coconut source)
                run = _coconut_match_set_name_run  #171 (line in Coconut source)
                name = _coconut_match_set_name_name  #171 (line in Coconut source)
                text = _coconut_match_set_name_text  #171 (line in Coconut source)

                return [TopAtDecl(name, _run_contents(run, text)),]  #171 (line in Coconut source)

        if not _coconut_match_check_2:  #172 (line in Coconut source)
            if _coconut_match_args_len == 2:  #172 (line in Coconut source)
                _coconut_match_temp_11 = _coconut_match_args[1]  #172 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_11, TopVar):  #172 (line in Coconut source)
                    _coconut_match_temp_12 = _coconut_match_temp_11 if _coconut_type(_coconut_match_temp_11) is TopVar and _coconut.len(_coconut_match_temp_11) == 2 else _coconut_match_data_fields(_coconut_match_temp_11, TopVar, 'TopVar', 2)  #172 (line in Coconut source)
                    if _coconut_match_temp_12 is not None:  #172 (line in Coconut source)
                        if not _coconut_match_kwargs:  #172 (line in Coconut source)
                            _coconut_match_check_2 = True  #172 (line in Coconut source)
            if _coconut_match_check_2:  #172 (line in Coconut source)

                return []  #172 (line in Coconut source)



        if _coconut_match_check_2 is False:  #161 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _run_top_level', _coconut_match_args, _coconut_match_kwargs)  #161 (line in Coconut source)




def run_block(run: _Run, parents: _coconut.typing.Optional[_coconut.typing.Sequence[str]], block: BlockUnresolved) -> _coconut.typing.Sequence[Block]:  #175 (line in Coconut source)
    """
    A block, and then those inside of it, whose selectors have those of the
    blocks around them before them.
    """  #179 (line in Coconut source)
    selectors = [_run_contents(run, selector) for selector in block.selectors]  #180 (line in Coconut source)
    full = (  #181 (line in Coconut source)
        selectors  #182 (line in Coconut source)
        if parents is None  #183 (line in Coconut source)
        else [parent + selector for parent in parents for selector in selectors])  #184 (line in Coconut source)
    selector = ",".join(full)  #186 (line in Coconut source)
    attrs, blocks = _run_inside(run, full, block)  #187 (line in Coconut source)
    return [  #188 (line in Coconut source)
        Block(selector, attrs), *(  #189 (line in Coconut source)
            Block(selector + inner.selectors, inner.attrs)  #191 (line in Coconut source)
            if from_mixin  #192 (line in Coconut source)
            else inner  #193 (line in Coconut source)
            for from_mixin, inner in blocks)]  #194 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(run_block)  #175 (line in Coconut source)


def _run_inside(  #199 (line in Coconut source)
    run: _Run,  #200 (line in Coconut source)
    parents: _coconut.typing.Sequence[str],  #201 (line in Coconut source)
    block: BlockUnresolved) -> (  #202 (line in Coconut source)
    _coconut.typing.Tuple[_coconut.typing.Sequence[Attr], _coconut.typing.Sequence[(_coconut.typing.Tuple[bool, Block])]]):  #203 (line in Coconut source)
    """
    The attributes of a block, and the blocks inside of it, where those that
    come from mixins don't have the block's own selectors in theirs yet.
    """  #207 (line in Coconut source)
    mixins = [_run_attr(run, item) for item in block.attrsAndMixins]  #208 (line in Coconut source)
    return (  #209 (line in Coconut source)
        [attr for mixin in mixins for attr in mixin.mixinAttrs], [*(  #210 (line in Coconut source)
                (False, b)  #213 (line in Coconut source)
                for spaced, inner in block.blocks  #214 (line in Coconut source)
                for b in run_block(  #215 (line in Coconut source)
                    run, [p + " " if spaced else p for p in parents], inner)), *(  #216 (line in Coconut source)
                (True, b._replace(selectors=" " + b.selectors) if spaced else b)  #220 (line in Coconut source)
                for mixin in mixins  #221 (line in Coconut source)
                for spaced, b in mixin.mixinBlocks)])  #222 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_run_inside)  #199 (line in Coconut source)


def run_mixin(scope: Scope, block: BlockUnresolved) -> Mixin:  #228 (line in Coconut source)
    """blockToMixin :: Name -> Scope -> Block 'Unresolved -> Q Exp"""  #229 (line in Coconut source)
    _coconut_where_run_0 = _Run(no_urls, scope)  #241 (line in Coconut source)
    _coconut_where_mixins_0 = [_run_attr(_coconut_where_run_0, item) for item in block.attrsAndMixins]  #242 (line in Coconut source)


    return Mixin(  #230 (line in Coconut source)
        [attr for mixin in _coconut_where_mixins_0 for attr in mixin.mixinAttrs], [*(  #231 (line in Coconut source)
                (spaced, b)  #234 (line in Coconut source)
                for spaced, inner in block.blocks  #235 (line in Coconut source)
                for b in run_block(_coconut_where_run_0, None, inner)),  #236 (line in Coconut source)
            *(b for mixin in _coconut_where_mixins_0 for b in mixin.mixinBlocks)])  #238 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(run_mixin)  #228 (line in Coconut source)


if TYPE_CHECKING:  #245 (line in Coconut source)
    @_coconut_tco  #245 (line in Coconut source)
    def _run_attr(run: _Run, item: _coconut.typing.Union[AttrUnresolved, ContentMixin]) -> Mixin:  #245 (line in Coconut source)
        """A mixin, which an attribute is turned into too."""  #245 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_1() -> None:  #245 (line in Coconut source)
            if _coconut.isinstance(item, AttrUnresolved) or _coconut.isinstance(item, ContentMixin):  #245 (line in Coconut source)
                pass  #245 (line in Coconut source)
            else:  #245 (line in Coconut source)
                _coconut.match_must_be_total(item)  #245 (line in Coconut source)
        if _coconut.isinstance(item, AttrUnresolved):  #248 (line in Coconut source)
            key = item.key  #248 (line in Coconut source)
            value = item.value  #248 (line in Coconut source)
            return Mixin([Attr(_run_contents(run, key), _run_contents(run, value)),], [])  #249 (line in Coconut source)
        if _coconut.isinstance(item, ContentMixin):  #250 (line in Coconut source)
            deref = item.deref  #250 (line in Coconut source)
            _coconut_case_match_to_0 = derefValue(run.scope, deref)  #251 (line in Coconut source)
            _coconut_case_match_check_0 = False  # type: _coconut.bool  #252 (line in Coconut source)
            if TYPE_CHECKING:  #252 (line in Coconut source)
                _coconut_case_match_to_0_orig = _coconut_case_match_to_0  #252 (line in Coconut source)
                _coconut_match_set_name_mixin = _coconut.unmatched  #252 (line in Coconut source)
                mixin = _coconut.unmatched  #252 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_0, Mixin):  #252 (line in Coconut source)
                _coconut_match_set_name_mixin = _coconut_case_match_to_0  #252 (line in Coconut source)
                _coconut_match_temp_13 = _coconut_match_data_fields(_coconut_case_match_to_0, Mixin, 'Mixin', 2)  #252 (line in Coconut source)
                if _coconut_match_temp_13 is not None:  #252 (line in Coconut source)
                    _coconut_case_match_check_0 = True  #252 (line in Coconut source)
            if _coconut_case_match_check_0:  #252 (line in Coconut source)
                mixin = _coconut_match_set_name_mixin  #252 (line in Coconut source)
            if _coconut_case_match_check_0 is True:  #252 (line in Coconut source)
                return mixin  #252 (line in Coconut source)
            if TYPE_CHECKING:  #253 (line in Coconut source)
                x = _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #253 (line in Coconut source)
                assert not _coconut.isinstance(_coconut_case_match_to_0, Mixin)  #253 (line in Coconut source)
            x = _coconut_case_match_to_0  #253 (line in Coconut source)
            return error(f"Expected a Mixin for {deref!r}, not {x!r}")  #253 (line in Coconut source)


        raise _coconut.NotImplementedError  #245 (line in Coconut source)
else:  #245 (line in Coconut source)
    @_coconut_tco  #245 (line in Coconut source)
    @_coconut_match_params('2 run, item', {"run": '_Run', "item": '_coconut.typing.Union[AttrUnresolved, ContentMixin]', "return": 'Mixin'})  #245 (line in Coconut source)
    def _run_attr(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #245 (line in Coconut source)
        """A mixin, which an attribute is turned into too."""  #245 (line in Coconut source)

        _coconut_match_check_3 = False  # type: _coconut.bool  #245 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #245 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #245 (line in Coconut source)
        if not _coconut_match_check_3:  #248 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("run" not in _coconut_match_kwargs):  #248 (line in Coconut source)
                _coconut_match_set_name_run = _coconut_match_args[0]  #248 (line in Coconut source)
                _coconut_match_temp_14 = _coconut_match_args[1]  #248 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_14, AttrUnresolved):  #248 (line in Coconut source)
                    _coconut_match_temp_15 = _coconut_match_temp_14 if _coconut_type(_coconut_match_temp_14) is AttrUnresolved and _coconut.len(_coconut_match_temp_14) == 2 else _coconut_match_data_fields(_coconut_match_temp_14, AttrUnresolved, 'AttrUnresolved', 2)  #248 (line in Coconut source)
                    if _coconut_match_temp_15 is not None:  #248 (line in Coconut source)
                        _coconut_match_set_name_key = _coconut_match_temp_15[0]  #248 (line in Coconut source)
                        _coconut_match_set_name_value = _coconut_match_temp_15[1]  #248 (line in Coconut source)
                        if not _coconut_match_kwargs:  #248 (line in Coconut source)
                            _coconut_match_check_3 = True  #248 (line in Coconut source)
            if _coconut_match_check_3:  #248 (line in Coconut source)
                run = _coconut_match_set_name_run  #248 (line in Coconut source)
                key = _coconut_match_set_name_key  #248 (line in Coconut source)
                value = _coconut_match_set_name_value  #248 (line in Coconut source)

                return Mixin([Attr(_run_contents(run, key), _run_contents(run, value)),], [])  #249 (line in Coconut source)

        if not _coconut_match_check_3:  #250 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("run" not in _coconut_match_kwargs):  #250 (line in Coconut source)
                _coconut_match_set_name_run = _coconut_match_args[0]  #250 (line in Coconut source)
                _coconut_match_temp_16 = _coconut_match_args[1]  #250 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_16, ContentMixin):  #250 (line in Coconut source)
                    _coconut_match_temp_17 = _coconut_match_temp_16 if _coconut_type(_coconut_match_temp_16) is ContentMixin and _coconut.len(_coconut_match_temp_16) == 1 else _coconut_match_data_fields(_coconut_match_temp_16, ContentMixin, 'ContentMixin', 1)  #250 (line in Coconut source)
                    if _coconut_match_temp_17 is not None:  #250 (line in Coconut source)
                        _coconut_match_set_name_deref = _coconut_match_temp_17[0]  #250 (line in Coconut source)
                        if not _coconut_match_kwargs:  #250 (line in Coconut source)
                            _coconut_match_check_3 = True  #250 (line in Coconut source)
            if _coconut_match_check_3:  #250 (line in Coconut source)
                run = _coconut_match_set_name_run  #250 (line in Coconut source)
                deref = _coconut_match_set_name_deref  #250 (line in Coconut source)

                _coconut_case_match_to_0 = derefValue(run.scope, deref)  #251 (line in Coconut source)
                _coconut_case_match_check_0 = False  # type: _coconut.bool  #252 (line in Coconut source)
                if TYPE_CHECKING:  #252 (line in Coconut source)
                    _coconut_case_match_to_0_orig = _coconut_case_match_to_0  #252 (line in Coconut source)
                    _coconut_match_set_name_mixin = _coconut.unmatched  #252 (line in Coconut source)
                    mixin = _coconut.unmatched  #252 (line in Coconut source)
                if _coconut.isinstance(_coconut_case_match_to_0, Mixin):  #252 (line in Coconut source)
                    _coconut_match_set_name_mixin = _coconut_case_match_to_0  #252 (line in Coconut source)
                    _coconut_match_temp_13 = _coconut_case_match_to_0 if _coconut_type(_coconut_case_match_to_0) is Mixin and _coconut.len(_coconut_case_match_to_0) == 2 else _coconut_match_data_fields(_coconut_case_match_to_0, Mixin, 'Mixin', 2)  #252 (line in Coconut source)
                    if _coconut_match_temp_13 is not None:  #252 (line in Coconut source)
                        _coconut_case_match_check_0 = True  #252 (line in Coconut source)
                if _coconut_case_match_check_0:  #252 (line in Coconut source)
                    mixin = _coconut_match_set_name_mixin  #252 (line in Coconut source)
                if _coconut_case_match_check_0 is True:  #252 (line in Coconut source)
                    return mixin  #252 (line in Coconut source)
                if TYPE_CHECKING:  #253 (line in Coconut source)
                    x = _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #253 (line in Coconut source)
                    assert not _coconut.isinstance(_coconut_case_match_to_0, Mixin)  #253 (line in Coconut source)
                x = _coconut_case_match_to_0  #253 (line in Coconut source)
                return _coconut_tail_call_of(error)(f"Expected a Mixin for {deref!r}, not {x!r}")  #253 (line in Coconut source)



        if _coconut_match_check_3 is False:  #245 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _run_attr', _coconut_match_args, _coconut_match_kwargs)  #245 (line in Coconut source)




def _run_contents(run: _Run, contents: Contents) -> str:  #256 (line in Coconut source)
    return "".join([_run_content(run, content) for content in contents])  #257 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_run_contents)  #256 (line in Coconut source)


if TYPE_CHECKING:  #260 (line in Coconut source)
    @_coconut_tco  #260 (line in Coconut source)
    def _run_content(run: _Run, content: Content) -> str:  #260 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_2() -> None:  #260 (line in Coconut source)
            if _coconut.isinstance(content, ContentRaw) or _coconut.isinstance(content, ContentVar) or _coconut.isinstance(content, ContentUrl) or _coconut.isinstance(content, ContentUrlParam) or _coconut.isinstance(content, ContentMixin):  #260 (line in Coconut source)
                pass  #260 (line in Coconut source)
            else:  #260 (line in Coconut source)
                _coconut.match_must_be_total(content)  #260 (line in Coconut source)
        if _coconut.isinstance(content, ContentRaw):  #262 (line in Coconut source)
            s = content.text  #262 (line in Coconut source)
            return s  #262 (line in Coconut source)
        if _coconut.isinstance(content, ContentVar):  #263 (line in Coconut source)
            _coconut_case_deref_0 = content.deref  #263 (line in Coconut source)
            return toCss(derefValue(run.scope, _coconut_case_deref_0))  #263 (line in Coconut source)
        if _coconut.isinstance(content, ContentUrl):  #264 (line in Coconut source)
            _coconut_case_deref_1 = content.deref  #264 (line in Coconut source)
            return run.render(derefValue(run.scope, _coconut_case_deref_1), [])  #264 (line in Coconut source)
        if _coconut.isinstance(content, ContentUrlParam):  #265 (line in Coconut source)
            _coconut_case_deref_2 = content.deref  #265 (line in Coconut source)
            return run.render(*derefValue(run.scope, _coconut_case_deref_2))  #265 (line in Coconut source)
        if _coconut.isinstance(content, ContentMixin):  #266 (line in Coconut source)
            _coconut_case_deref_3 = content.deref  #266 (line in Coconut source)
            return error(f"{_coconut_case_deref_3!r} is a mixin, which can't be here")  #266 (line in Coconut source)


        # What a template uses:


        raise _coconut.NotImplementedError  #260 (line in Coconut source)
else:  #260 (line in Coconut source)
    @_coconut_tco  #260 (line in Coconut source)
    @_coconut_match_params('2 run, content', {"run": '_Run', "content": 'Content', "return": 'str'})  #260 (line in Coconut source)
    def _run_content(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #260 (line in Coconut source)

        _coconut_match_check_4 = False  # type: _coconut.bool  #260 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #260 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #260 (line in Coconut source)
        if not _coconut_match_check_4:  #262 (line in Coconut source)
            if _coconut_match_args_len == 2:  #262 (line in Coconut source)
                _coconut_match_temp_18 = _coconut_match_args[1]  #262 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_18, ContentRaw):  #262 (line in Coconut source)
                    _coconut_match_temp_19 = _coconut_match_temp_18 if _coconut_type(_coconut_match_temp_18) is ContentRaw and _coconut.len(_coconut_match_temp_18) == 1 else _coconut_match_data_fields(_coconut_match_temp_18, ContentRaw, 'ContentRaw', 1)  #262 (line in Coconut source)
                    if _coconut_match_temp_19 is not None:  #262 (line in Coconut source)
                        _coconut_match_set_name_s = _coconut_match_temp_19[0]  #262 (line in Coconut source)
                        if not _coconut_match_kwargs:  #262 (line in Coconut source)
                            _coconut_match_check_4 = True  #262 (line in Coconut source)
            if _coconut_match_check_4:  #262 (line in Coconut source)
                s = _coconut_match_set_name_s  #262 (line in Coconut source)

                return s  #262 (line in Coconut source)

        if not _coconut_match_check_4:  #263 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("run" not in _coconut_match_kwargs):  #263 (line in Coconut source)
                _coconut_match_set_name_run = _coconut_match_args[0]  #263 (line in Coconut source)
                _coconut_match_temp_20 = _coconut_match_args[1]  #263 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_20, ContentVar):  #263 (line in Coconut source)
                    _coconut_match_temp_21 = _coconut_match_temp_20 if _coconut_type(_coconut_match_temp_20) is ContentVar and _coconut.len(_coconut_match_temp_20) == 1 else _coconut_match_data_fields(_coconut_match_temp_20, ContentVar, 'ContentVar', 1)  #263 (line in Coconut source)
                    if _coconut_match_temp_21 is not None:  #263 (line in Coconut source)
                        _coconut_match_set_name_deref = _coconut_match_temp_21[0]  #263 (line in Coconut source)
                        if not _coconut_match_kwargs:  #263 (line in Coconut source)
                            _coconut_match_check_4 = True  #263 (line in Coconut source)
            if _coconut_match_check_4:  #263 (line in Coconut source)
                run = _coconut_match_set_name_run  #263 (line in Coconut source)
                deref = _coconut_match_set_name_deref  #263 (line in Coconut source)

                return _coconut_tail_call_of(toCss)(derefValue(run.scope, deref))  #263 (line in Coconut source)

        if not _coconut_match_check_4:  #264 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("run" not in _coconut_match_kwargs):  #264 (line in Coconut source)
                _coconut_match_set_name_run = _coconut_match_args[0]  #264 (line in Coconut source)
                _coconut_match_temp_22 = _coconut_match_args[1]  #264 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_22, ContentUrl):  #264 (line in Coconut source)
                    _coconut_match_temp_23 = _coconut_match_temp_22 if _coconut_type(_coconut_match_temp_22) is ContentUrl and _coconut.len(_coconut_match_temp_22) == 1 else _coconut_match_data_fields(_coconut_match_temp_22, ContentUrl, 'ContentUrl', 1)  #264 (line in Coconut source)
                    if _coconut_match_temp_23 is not None:  #264 (line in Coconut source)
                        _coconut_match_set_name_deref = _coconut_match_temp_23[0]  #264 (line in Coconut source)
                        if not _coconut_match_kwargs:  #264 (line in Coconut source)
                            _coconut_match_check_4 = True  #264 (line in Coconut source)
            if _coconut_match_check_4:  #264 (line in Coconut source)
                run = _coconut_match_set_name_run  #264 (line in Coconut source)
                deref = _coconut_match_set_name_deref  #264 (line in Coconut source)

                return _coconut_tail_call_of(run.render)(derefValue(run.scope, deref), [])  #264 (line in Coconut source)

        if not _coconut_match_check_4:  #265 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("run" not in _coconut_match_kwargs):  #265 (line in Coconut source)
                _coconut_match_set_name_run = _coconut_match_args[0]  #265 (line in Coconut source)
                _coconut_match_temp_24 = _coconut_match_args[1]  #265 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_24, ContentUrlParam):  #265 (line in Coconut source)
                    _coconut_match_temp_25 = _coconut_match_temp_24 if _coconut_type(_coconut_match_temp_24) is ContentUrlParam and _coconut.len(_coconut_match_temp_24) == 1 else _coconut_match_data_fields(_coconut_match_temp_24, ContentUrlParam, 'ContentUrlParam', 1)  #265 (line in Coconut source)
                    if _coconut_match_temp_25 is not None:  #265 (line in Coconut source)
                        _coconut_match_set_name_deref = _coconut_match_temp_25[0]  #265 (line in Coconut source)
                        if not _coconut_match_kwargs:  #265 (line in Coconut source)
                            _coconut_match_check_4 = True  #265 (line in Coconut source)
            if _coconut_match_check_4:  #265 (line in Coconut source)
                run = _coconut_match_set_name_run  #265 (line in Coconut source)
                deref = _coconut_match_set_name_deref  #265 (line in Coconut source)

                return _coconut_tail_call_of(run.render)(*derefValue(run.scope, deref))  #265 (line in Coconut source)

        if not _coconut_match_check_4:  #266 (line in Coconut source)
            if _coconut_match_args_len == 2:  #266 (line in Coconut source)
                _coconut_match_temp_26 = _coconut_match_args[1]  #266 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_26, ContentMixin):  #266 (line in Coconut source)
                    _coconut_match_temp_27 = _coconut_match_temp_26 if _coconut_type(_coconut_match_temp_26) is ContentMixin and _coconut.len(_coconut_match_temp_26) == 1 else _coconut_match_data_fields(_coconut_match_temp_26, ContentMixin, 'ContentMixin', 1)  #266 (line in Coconut source)
                    if _coconut_match_temp_27 is not None:  #266 (line in Coconut source)
                        _coconut_match_set_name_deref = _coconut_match_temp_27[0]  #266 (line in Coconut source)
                        if not _coconut_match_kwargs:  #266 (line in Coconut source)
                            _coconut_match_check_4 = True  #266 (line in Coconut source)
            if _coconut_match_check_4:  #266 (line in Coconut source)
                deref = _coconut_match_set_name_deref  #266 (line in Coconut source)

                return _coconut_tail_call_of(error)(f"{deref!r} is a mixin, which can't be here")  #266 (line in Coconut source)






        if _coconut_match_check_4 is False:  #260 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _run_content', _coconut_match_args, _coconut_match_kwargs)  #260 (line in Coconut source)




def used_identifiers(items: _coconut.typing.Sequence[TopLevelUnresolved]) -> _coconut.typing.Sequence[(_coconut.typing.Tuple[Deref, VarType])]:  #272 (line in Coconut source)
    """cssUsedIdentifiers, once the template is parsed"""  #273 (line in Coconut source)
    _coconut_where_variables_0 = {DerefIdent(item.name) for item in items if (_coconut.isinstance)(item, TopVar)}  #280 (line in Coconut source)


    return [  #274 (line in Coconut source)
        found  #275 (line in Coconut source)
        for content in _top_contents(items)  #276 (line in Coconut source)
        for found in _used(content)  #277 (line in Coconut source)
        if found[0] not in _coconut_where_variables_0]  #278 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(used_identifiers)  #272 (line in Coconut source)


if TYPE_CHECKING:  #283 (line in Coconut source)
    def _used(content: Content) -> _coconut.typing.Sequence[(_coconut.typing.Tuple[Deref, VarType])]:  #283 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_3() -> None:  #283 (line in Coconut source)
            if _coconut.isinstance(content, ContentRaw) or _coconut.isinstance(content, ContentVar) or _coconut.isinstance(content, ContentUrl) or _coconut.isinstance(content, ContentUrlParam) or _coconut.isinstance(content, ContentMixin):  #283 (line in Coconut source)
                pass  #283 (line in Coconut source)
            else:  #283 (line in Coconut source)
                _coconut.match_must_be_total(content)  #283 (line in Coconut source)
        if _coconut.isinstance(content, ContentRaw):  #285 (line in Coconut source)
            return []  #285 (line in Coconut source)
        if _coconut.isinstance(content, ContentVar):  #286 (line in Coconut source)
            _coconut_case_deref_4 = content.deref  #286 (line in Coconut source)
            return [(_coconut_case_deref_4, VTPlain()),]  #286 (line in Coconut source)
        if _coconut.isinstance(content, ContentUrl):  #287 (line in Coconut source)
            _coconut_case_deref_5 = content.deref  #287 (line in Coconut source)
            return [(_coconut_case_deref_5, VTUrl()),]  #287 (line in Coconut source)
        if _coconut.isinstance(content, ContentUrlParam):  #288 (line in Coconut source)
            _coconut_case_deref_6 = content.deref  #288 (line in Coconut source)
            return [(_coconut_case_deref_6, VTUrlParam()),]  #288 (line in Coconut source)
        if _coconut.isinstance(content, ContentMixin):  #289 (line in Coconut source)
            _coconut_case_deref_7 = content.deref  #289 (line in Coconut source)
            return [(_coconut_case_deref_7, VTMixin()),]  #289 (line in Coconut source)


        raise _coconut.NotImplementedError  #283 (line in Coconut source)
else:  #283 (line in Coconut source)
    @_coconut_match_params('1 content', {"content": 'Content', "return": '_coconut.typing.Sequence[(_coconut.typing.Tuple[Deref, VarType])]'})  #283 (line in Coconut source)
    def _used(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #283 (line in Coconut source)

        _coconut_match_check_5 = False  # type: _coconut.bool  #283 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #283 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #283 (line in Coconut source)
        if not _coconut_match_check_5:  #285 (line in Coconut source)
            if _coconut_match_args_len == 1:  #285 (line in Coconut source)
                _coconut_match_temp_28 = _coconut_match_args[0]  #285 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_28, ContentRaw):  #285 (line in Coconut source)
                    _coconut_match_temp_29 = _coconut_match_temp_28 if _coconut_type(_coconut_match_temp_28) is ContentRaw and _coconut.len(_coconut_match_temp_28) == 1 else _coconut_match_data_fields(_coconut_match_temp_28, ContentRaw, 'ContentRaw', 1)  #285 (line in Coconut source)
                    if _coconut_match_temp_29 is not None:  #285 (line in Coconut source)
                        if not _coconut_match_kwargs:  #285 (line in Coconut source)
                            _coconut_match_check_5 = True  #285 (line in Coconut source)
            if _coconut_match_check_5:  #285 (line in Coconut source)

                return []  #285 (line in Coconut source)

        if not _coconut_match_check_5:  #286 (line in Coconut source)
            if _coconut_match_args_len == 1:  #286 (line in Coconut source)
                _coconut_match_temp_30 = _coconut_match_args[0]  #286 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_30, ContentVar):  #286 (line in Coconut source)
                    _coconut_match_temp_31 = _coconut_match_temp_30 if _coconut_type(_coconut_match_temp_30) is ContentVar and _coconut.len(_coconut_match_temp_30) == 1 else _coconut_match_data_fields(_coconut_match_temp_30, ContentVar, 'ContentVar', 1)  #286 (line in Coconut source)
                    if _coconut_match_temp_31 is not None:  #286 (line in Coconut source)
                        _coconut_match_set_name_deref = _coconut_match_temp_31[0]  #286 (line in Coconut source)
                        if not _coconut_match_kwargs:  #286 (line in Coconut source)
                            _coconut_match_check_5 = True  #286 (line in Coconut source)
            if _coconut_match_check_5:  #286 (line in Coconut source)
                deref = _coconut_match_set_name_deref  #286 (line in Coconut source)

                return [(deref, VTPlain()),]  #286 (line in Coconut source)

        if not _coconut_match_check_5:  #287 (line in Coconut source)
            if _coconut_match_args_len == 1:  #287 (line in Coconut source)
                _coconut_match_temp_32 = _coconut_match_args[0]  #287 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_32, ContentUrl):  #287 (line in Coconut source)
                    _coconut_match_temp_33 = _coconut_match_temp_32 if _coconut_type(_coconut_match_temp_32) is ContentUrl and _coconut.len(_coconut_match_temp_32) == 1 else _coconut_match_data_fields(_coconut_match_temp_32, ContentUrl, 'ContentUrl', 1)  #287 (line in Coconut source)
                    if _coconut_match_temp_33 is not None:  #287 (line in Coconut source)
                        _coconut_match_set_name_deref = _coconut_match_temp_33[0]  #287 (line in Coconut source)
                        if not _coconut_match_kwargs:  #287 (line in Coconut source)
                            _coconut_match_check_5 = True  #287 (line in Coconut source)
            if _coconut_match_check_5:  #287 (line in Coconut source)
                deref = _coconut_match_set_name_deref  #287 (line in Coconut source)

                return [(deref, VTUrl()),]  #287 (line in Coconut source)

        if not _coconut_match_check_5:  #288 (line in Coconut source)
            if _coconut_match_args_len == 1:  #288 (line in Coconut source)
                _coconut_match_temp_34 = _coconut_match_args[0]  #288 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_34, ContentUrlParam):  #288 (line in Coconut source)
                    _coconut_match_temp_35 = _coconut_match_temp_34 if _coconut_type(_coconut_match_temp_34) is ContentUrlParam and _coconut.len(_coconut_match_temp_34) == 1 else _coconut_match_data_fields(_coconut_match_temp_34, ContentUrlParam, 'ContentUrlParam', 1)  #288 (line in Coconut source)
                    if _coconut_match_temp_35 is not None:  #288 (line in Coconut source)
                        _coconut_match_set_name_deref = _coconut_match_temp_35[0]  #288 (line in Coconut source)
                        if not _coconut_match_kwargs:  #288 (line in Coconut source)
                            _coconut_match_check_5 = True  #288 (line in Coconut source)
            if _coconut_match_check_5:  #288 (line in Coconut source)
                deref = _coconut_match_set_name_deref  #288 (line in Coconut source)

                return [(deref, VTUrlParam()),]  #288 (line in Coconut source)

        if not _coconut_match_check_5:  #289 (line in Coconut source)
            if _coconut_match_args_len == 1:  #289 (line in Coconut source)
                _coconut_match_temp_36 = _coconut_match_args[0]  #289 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_36, ContentMixin):  #289 (line in Coconut source)
                    _coconut_match_temp_37 = _coconut_match_temp_36 if _coconut_type(_coconut_match_temp_36) is ContentMixin and _coconut.len(_coconut_match_temp_36) == 1 else _coconut_match_data_fields(_coconut_match_temp_36, ContentMixin, 'ContentMixin', 1)  #289 (line in Coconut source)
                    if _coconut_match_temp_37 is not None:  #289 (line in Coconut source)
                        _coconut_match_set_name_deref = _coconut_match_temp_37[0]  #289 (line in Coconut source)
                        if not _coconut_match_kwargs:  #289 (line in Coconut source)
                            _coconut_match_check_5 = True  #289 (line in Coconut source)
            if _coconut_match_check_5:  #289 (line in Coconut source)
                deref = _coconut_match_set_name_deref  #289 (line in Coconut source)

                return [(deref, VTMixin()),]  #289 (line in Coconut source)



        if _coconut_match_check_5 is False:  #283 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _used', _coconut_match_args, _coconut_match_kwargs)  #283 (line in Coconut source)




def _top_contents(items: _coconut.typing.Sequence[TopLevelUnresolved]) -> _coconut.typing.Iterable[Content]:  #292 (line in Coconut source)
    return flatten(map(_contents_in, items))  #293 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_top_contents)  #292 (line in Coconut source)


if TYPE_CHECKING:  #296 (line in Coconut source)
    @_coconut_tco  #296 (line in Coconut source)
    def _contents_in(item: TopLevelUnresolved) -> Contents:  #296 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_4() -> None:  #296 (line in Coconut source)
            if _coconut.isinstance(item, TopBlock) or _coconut.isinstance(item, TopAtBlock) or _coconut.isinstance(item, TopAtDecl) or _coconut.isinstance(item, TopVar):  #296 (line in Coconut source)
                pass  #296 (line in Coconut source)
            else:  #296 (line in Coconut source)
                _coconut.match_must_be_total(item)  #296 (line in Coconut source)
        if _coconut.isinstance(item, TopBlock):  #298 (line in Coconut source)
            block = item.block  #298 (line in Coconut source)
            return _block_contents(block)  #298 (line in Coconut source)
        if _coconut.isinstance(item, TopAtBlock):  #299 (line in Coconut source)
            selector = item.selector  #299 (line in Coconut source)
            blocks = item.blocks  #299 (line in Coconut source)
            return [*selector, *flatten(map(_block_contents, blocks))]  #300 (line in Coconut source)
        if _coconut.isinstance(item, TopAtDecl):  #301 (line in Coconut source)
            text = item.text  #301 (line in Coconut source)
            return text  #301 (line in Coconut source)
        if _coconut.isinstance(item, TopVar):  #302 (line in Coconut source)
            return []  #302 (line in Coconut source)


        raise _coconut.NotImplementedError  #296 (line in Coconut source)
else:  #296 (line in Coconut source)
    @_coconut_tco  #296 (line in Coconut source)
    @_coconut_match_params('1 item', {"item": 'TopLevelUnresolved', "return": 'Contents'})  #296 (line in Coconut source)
    def _contents_in(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #296 (line in Coconut source)

        _coconut_match_check_6 = False  # type: _coconut.bool  #296 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #296 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #296 (line in Coconut source)
        if not _coconut_match_check_6:  #298 (line in Coconut source)
            if _coconut_match_args_len == 1:  #298 (line in Coconut source)
                _coconut_match_temp_38 = _coconut_match_args[0]  #298 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_38, TopBlock):  #298 (line in Coconut source)
                    _coconut_match_temp_39 = _coconut_match_temp_38 if _coconut_type(_coconut_match_temp_38) is TopBlock and _coconut.len(_coconut_match_temp_38) == 1 else _coconut_match_data_fields(_coconut_match_temp_38, TopBlock, 'TopBlock', 1)  #298 (line in Coconut source)
                    if _coconut_match_temp_39 is not None:  #298 (line in Coconut source)
                        _coconut_match_set_name_block = _coconut_match_temp_39[0]  #298 (line in Coconut source)
                        if not _coconut_match_kwargs:  #298 (line in Coconut source)
                            _coconut_match_check_6 = True  #298 (line in Coconut source)
            if _coconut_match_check_6:  #298 (line in Coconut source)
                block = _coconut_match_set_name_block  #298 (line in Coconut source)

                return _coconut_tail_call_of(_block_contents)(block)  #298 (line in Coconut source)

        if not _coconut_match_check_6:  #299 (line in Coconut source)
            if _coconut_match_args_len == 1:  #299 (line in Coconut source)
                _coconut_match_temp_40 = _coconut_match_args[0]  #299 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_40, TopAtBlock):  #299 (line in Coconut source)
                    _coconut_match_temp_41 = _coconut_match_temp_40 if _coconut_type(_coconut_match_temp_40) is TopAtBlock and _coconut.len(_coconut_match_temp_40) == 3 else _coconut_match_data_fields(_coconut_match_temp_40, TopAtBlock, 'TopAtBlock', 3)  #299 (line in Coconut source)
                    if _coconut_match_temp_41 is not None:  #299 (line in Coconut source)
                        _coconut_match_set_name_selector = _coconut_match_temp_41[1]  #299 (line in Coconut source)
                        _coconut_match_set_name_blocks = _coconut_match_temp_41[2]  #299 (line in Coconut source)
                        if not _coconut_match_kwargs:  #299 (line in Coconut source)
                            _coconut_match_check_6 = True  #299 (line in Coconut source)
            if _coconut_match_check_6:  #299 (line in Coconut source)
                selector = _coconut_match_set_name_selector  #299 (line in Coconut source)
                blocks = _coconut_match_set_name_blocks  #299 (line in Coconut source)

                return [*selector, *flatten(map(_block_contents, blocks))]  #300 (line in Coconut source)

        if not _coconut_match_check_6:  #301 (line in Coconut source)
            if _coconut_match_args_len == 1:  #301 (line in Coconut source)
                _coconut_match_temp_42 = _coconut_match_args[0]  #301 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_42, TopAtDecl):  #301 (line in Coconut source)
                    _coconut_match_temp_43 = _coconut_match_temp_42 if _coconut_type(_coconut_match_temp_42) is TopAtDecl and _coconut.len(_coconut_match_temp_42) == 2 else _coconut_match_data_fields(_coconut_match_temp_42, TopAtDecl, 'TopAtDecl', 2)  #301 (line in Coconut source)
                    if _coconut_match_temp_43 is not None:  #301 (line in Coconut source)
                        _coconut_match_set_name_text = _coconut_match_temp_43[1]  #301 (line in Coconut source)
                        if not _coconut_match_kwargs:  #301 (line in Coconut source)
                            _coconut_match_check_6 = True  #301 (line in Coconut source)
            if _coconut_match_check_6:  #301 (line in Coconut source)
                text = _coconut_match_set_name_text  #301 (line in Coconut source)

                return text  #301 (line in Coconut source)

        if not _coconut_match_check_6:  #302 (line in Coconut source)
            if _coconut_match_args_len == 1:  #302 (line in Coconut source)
                _coconut_match_temp_44 = _coconut_match_args[0]  #302 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_44, TopVar):  #302 (line in Coconut source)
                    _coconut_match_temp_45 = _coconut_match_temp_44 if _coconut_type(_coconut_match_temp_44) is TopVar and _coconut.len(_coconut_match_temp_44) == 2 else _coconut_match_data_fields(_coconut_match_temp_44, TopVar, 'TopVar', 2)  #302 (line in Coconut source)
                    if _coconut_match_temp_45 is not None:  #302 (line in Coconut source)
                        if not _coconut_match_kwargs:  #302 (line in Coconut source)
                            _coconut_match_check_6 = True  #302 (line in Coconut source)
            if _coconut_match_check_6:  #302 (line in Coconut source)

                return []  #302 (line in Coconut source)



        if _coconut_match_check_6 is False:  #296 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _contents_in', _coconut_match_args, _coconut_match_kwargs)  #296 (line in Coconut source)




def _block_contents(block: BlockUnresolved) -> Contents:  #305 (line in Coconut source)
    return [*flatten(block.selectors),  #306 (line in Coconut source)
        *flatten(  #307 (line in Coconut source)
            ([item,] if (_coconut.isinstance)(item, ContentMixin) else [*item.key, *item.value]  #308 (line in Coconut source)
            for item in block.attrsAndMixins)),  #309 (line in Coconut source)
        *flatten((_block_contents(inner) for _, inner in block.blocks))]  #311 (line in Coconut source)


# Writing stylesheets:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_block_contents)  #305 (line in Coconut source)


if TYPE_CHECKING:  #318 (line in Coconut source)
    def renderCss(css: Css) -> str:  #318 (line in Coconut source)
        """
    renderCss :: Css -> TL.Text
    """  #318 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_5() -> None:  #318 (line in Coconut source)
            if _coconut.isinstance(css, CssWhitespace) or _coconut.isinstance(css, CssNoWhitespace):  #318 (line in Coconut source)
                pass  #318 (line in Coconut source)
            else:  #318 (line in Coconut source)
                _coconut.match_must_be_total(css)  #318 (line in Coconut source)
        if _coconut.isinstance(css, CssWhitespace):  #323 (line in Coconut source)
            _coconut_case_items_0 = css.items  #323 (line in Coconut source)
            return "".join([_render_item(True, item) for item in _coconut_case_items_0])  #323 (line in Coconut source)
        if _coconut.isinstance(css, CssNoWhitespace):  #324 (line in Coconut source)
            _coconut_case_items_1 = css.items  #324 (line in Coconut source)
            return "".join([_render_item(False, item) for item in _coconut_case_items_1])  #324 (line in Coconut source)


        raise _coconut.NotImplementedError  #318 (line in Coconut source)
else:  #318 (line in Coconut source)
    @_coconut_match_params('1 css', {"css": 'Css', "return": 'str'})  #318 (line in Coconut source)
    def renderCss(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #318 (line in Coconut source)
        """
    renderCss :: Css -> TL.Text
    """  #318 (line in Coconut source)

        _coconut_match_check_7 = False  # type: _coconut.bool  #318 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #318 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #318 (line in Coconut source)
        if not _coconut_match_check_7:  #323 (line in Coconut source)
            if _coconut_match_args_len == 1:  #323 (line in Coconut source)
                _coconut_match_temp_46 = _coconut_match_args[0]  #323 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_46, CssWhitespace):  #323 (line in Coconut source)
                    _coconut_match_temp_47 = _coconut_match_temp_46 if _coconut_type(_coconut_match_temp_46) is CssWhitespace and _coconut.len(_coconut_match_temp_46) == 1 else _coconut_match_data_fields(_coconut_match_temp_46, CssWhitespace, 'CssWhitespace', 1)  #323 (line in Coconut source)
                    if _coconut_match_temp_47 is not None:  #323 (line in Coconut source)
                        _coconut_match_set_name_items = _coconut_match_temp_47[0]  #323 (line in Coconut source)
                        if not _coconut_match_kwargs:  #323 (line in Coconut source)
                            _coconut_match_check_7 = True  #323 (line in Coconut source)
            if _coconut_match_check_7:  #323 (line in Coconut source)
                items = _coconut_match_set_name_items  #323 (line in Coconut source)

                return "".join([_render_item(True, item) for item in items])  #323 (line in Coconut source)

        if not _coconut_match_check_7:  #324 (line in Coconut source)
            if _coconut_match_args_len == 1:  #324 (line in Coconut source)
                _coconut_match_temp_48 = _coconut_match_args[0]  #324 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_48, CssNoWhitespace):  #324 (line in Coconut source)
                    _coconut_match_temp_49 = _coconut_match_temp_48 if _coconut_type(_coconut_match_temp_48) is CssNoWhitespace and _coconut.len(_coconut_match_temp_48) == 1 else _coconut_match_data_fields(_coconut_match_temp_48, CssNoWhitespace, 'CssNoWhitespace', 1)  #324 (line in Coconut source)
                    if _coconut_match_temp_49 is not None:  #324 (line in Coconut source)
                        _coconut_match_set_name_items = _coconut_match_temp_49[0]  #324 (line in Coconut source)
                        if not _coconut_match_kwargs:  #324 (line in Coconut source)
                            _coconut_match_check_7 = True  #324 (line in Coconut source)
            if _coconut_match_check_7:  #324 (line in Coconut source)
                items = _coconut_match_set_name_items  #324 (line in Coconut source)

                return "".join([_render_item(False, item) for item in items])  #324 (line in Coconut source)



        if _coconut_match_check_7 is False:  #318 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def renderCss', _coconut_match_args, _coconut_match_kwargs)  #318 (line in Coconut source)




if TYPE_CHECKING:  #327 (line in Coconut source)
    @_coconut_tco  #327 (line in Coconut source)
    def _render_item(spaced: bool, item: TopLevelResolved) -> str:  #327 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_6() -> None:  #327 (line in Coconut source)
            if _coconut.isinstance(item, TopBlock) or _coconut.isinstance(item, TopAtDecl) or _coconut.isinstance(item, TopVar):  #327 (line in Coconut source)
                pass  #327 (line in Coconut source)
            elif _coconut.isinstance(item, TopAtBlock):  #327 (line in Coconut source)
                _coconut.match_unhandled(item)  #327 (line in Coconut source)
                if spaced is True or spaced is False:  #327 (line in Coconut source)
                    pass  #327 (line in Coconut source)
                else:  #327 (line in Coconut source)
                    _coconut.match_must_be_total(spaced)  #327 (line in Coconut source)
            else:  #327 (line in Coconut source)
                _coconut.match_must_be_total(item)  #327 (line in Coconut source)
        if _coconut.isinstance(item, TopBlock):  #329 (line in Coconut source)
            block = item.block  #329 (line in Coconut source)
            return _render_block(spaced, "", block)  #329 (line in Coconut source)
        if _coconut.isinstance(spaced, _coconut.bool) and spaced is True and _coconut.isinstance(item, TopAtBlock):  #330 (line in Coconut source)
            _coconut_case_name_2 = item.name  #330 (line in Coconut source)
            _coconut_case_selector_0 = item.selector  #330 (line in Coconut source)
            _coconut_case_blocks_0 = item.blocks  #331 (line in Coconut source)
            return (f"@{_coconut_case_name_2} {_coconut_case_selector_0} {{\n"  #331 (line in Coconut source)
                + "".join([_render_block(True, "    ", b) for b in _coconut_case_blocks_0])  #332 (line in Coconut source)
                + "}\n")  #333 (line in Coconut source)
        if _coconut.isinstance(spaced, _coconut.bool) and spaced is False and _coconut.isinstance(item, TopAtBlock):  #335 (line in Coconut source)
            _coconut_case_name_3 = item.name  #335 (line in Coconut source)
            _coconut_case_selector_1 = item.selector  #335 (line in Coconut source)
            _coconut_case_blocks_1 = item.blocks  #336 (line in Coconut source)
            return (f"@{_coconut_case_name_3} {_coconut_case_selector_1}{{"  #336 (line in Coconut source)
                + "".join([_render_block(False, "", b) for b in _coconut_case_blocks_1])  #337 (line in Coconut source)
                + "}")  #338 (line in Coconut source)
        if _coconut.isinstance(item, TopAtDecl):  #340 (line in Coconut source)
            _coconut_case_name_4 = item.name  #340 (line in Coconut source)
            text = item.text  #340 (line in Coconut source)
            return f"@{_coconut_case_name_4} {text};" + ("\n" if spaced else "")  #341 (line in Coconut source)
        if _coconut.isinstance(item, TopVar):  #342 (line in Coconut source)
            return ""  #342 (line in Coconut source)


        raise _coconut.NotImplementedError  #327 (line in Coconut source)
else:  #327 (line in Coconut source)
    @_coconut_tco  #327 (line in Coconut source)
    @_coconut_match_params('2 spaced, item', {"spaced": 'bool', "item": 'TopLevelResolved', "return": 'str'})  #327 (line in Coconut source)
    def _render_item(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #327 (line in Coconut source)

        _coconut_match_check_8 = False  # type: _coconut.bool  #327 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #327 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #327 (line in Coconut source)
        if not _coconut_match_check_8:  #329 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("spaced" not in _coconut_match_kwargs):  #329 (line in Coconut source)
                _coconut_match_set_name_spaced = _coconut_match_args[0]  #329 (line in Coconut source)
                _coconut_match_temp_50 = _coconut_match_args[1]  #329 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_50, TopBlock):  #329 (line in Coconut source)
                    _coconut_match_temp_51 = _coconut_match_temp_50 if _coconut_type(_coconut_match_temp_50) is TopBlock and _coconut.len(_coconut_match_temp_50) == 1 else _coconut_match_data_fields(_coconut_match_temp_50, TopBlock, 'TopBlock', 1)  #329 (line in Coconut source)
                    if _coconut_match_temp_51 is not None:  #329 (line in Coconut source)
                        _coconut_match_set_name_block = _coconut_match_temp_51[0]  #329 (line in Coconut source)
                        if not _coconut_match_kwargs:  #329 (line in Coconut source)
                            _coconut_match_check_8 = True  #329 (line in Coconut source)
            if _coconut_match_check_8:  #329 (line in Coconut source)
                spaced = _coconut_match_set_name_spaced  #329 (line in Coconut source)
                block = _coconut_match_set_name_block  #329 (line in Coconut source)

                return _coconut_tail_call_of(_render_block)(spaced, "", block)  #329 (line in Coconut source)

        if not _coconut_match_check_8:  #330 (line in Coconut source)
            if _coconut_match_args_len == 2:  #330 (line in Coconut source)
                if _coconut_match_args[0] is True:  #330 (line in Coconut source)
                    _coconut_match_temp_52 = _coconut_match_args[1]  #330 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_52, TopAtBlock):  #330 (line in Coconut source)
                        _coconut_match_temp_53 = _coconut_match_temp_52 if _coconut_type(_coconut_match_temp_52) is TopAtBlock and _coconut.len(_coconut_match_temp_52) == 3 else _coconut_match_data_fields(_coconut_match_temp_52, TopAtBlock, 'TopAtBlock', 3)  #330 (line in Coconut source)
                        if _coconut_match_temp_53 is not None:  #330 (line in Coconut source)
                            _coconut_match_set_name_name = _coconut_match_temp_53[0]  #330 (line in Coconut source)
                            _coconut_match_set_name_selector = _coconut_match_temp_53[1]  #330 (line in Coconut source)
                            _coconut_match_set_name_blocks = _coconut_match_temp_53[2]  #330 (line in Coconut source)
                            if not _coconut_match_kwargs:  #330 (line in Coconut source)
                                _coconut_match_check_8 = True  #330 (line in Coconut source)
            if _coconut_match_check_8:  #330 (line in Coconut source)
                name = _coconut_match_set_name_name  #330 (line in Coconut source)
                selector = _coconut_match_set_name_selector  #330 (line in Coconut source)
                blocks = _coconut_match_set_name_blocks  #330 (line in Coconut source)

                return (f"@{name} {selector} {{\n"  #331 (line in Coconut source)
                    + "".join([_render_block(True, "    ", b) for b in blocks])  #332 (line in Coconut source)
                    + "}\n")  #333 (line in Coconut source)

        if not _coconut_match_check_8:  #335 (line in Coconut source)
            if _coconut_match_args_len == 2:  #335 (line in Coconut source)
                if _coconut_match_args[0] is False:  #335 (line in Coconut source)
                    _coconut_match_temp_54 = _coconut_match_args[1]  #335 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_54, TopAtBlock):  #335 (line in Coconut source)
                        _coconut_match_temp_55 = _coconut_match_temp_54 if _coconut_type(_coconut_match_temp_54) is TopAtBlock and _coconut.len(_coconut_match_temp_54) == 3 else _coconut_match_data_fields(_coconut_match_temp_54, TopAtBlock, 'TopAtBlock', 3)  #335 (line in Coconut source)
                        if _coconut_match_temp_55 is not None:  #335 (line in Coconut source)
                            _coconut_match_set_name_name = _coconut_match_temp_55[0]  #335 (line in Coconut source)
                            _coconut_match_set_name_selector = _coconut_match_temp_55[1]  #335 (line in Coconut source)
                            _coconut_match_set_name_blocks = _coconut_match_temp_55[2]  #335 (line in Coconut source)
                            if not _coconut_match_kwargs:  #335 (line in Coconut source)
                                _coconut_match_check_8 = True  #335 (line in Coconut source)
            if _coconut_match_check_8:  #335 (line in Coconut source)
                name = _coconut_match_set_name_name  #335 (line in Coconut source)
                selector = _coconut_match_set_name_selector  #335 (line in Coconut source)
                blocks = _coconut_match_set_name_blocks  #335 (line in Coconut source)

                return (f"@{name} {selector}{{"  #336 (line in Coconut source)
                    + "".join([_render_block(False, "", b) for b in blocks])  #337 (line in Coconut source)
                    + "}")  #338 (line in Coconut source)

        if not _coconut_match_check_8:  #340 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("spaced" not in _coconut_match_kwargs):  #340 (line in Coconut source)
                _coconut_match_set_name_spaced = _coconut_match_args[0]  #340 (line in Coconut source)
                _coconut_match_temp_56 = _coconut_match_args[1]  #340 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_56, TopAtDecl):  #340 (line in Coconut source)
                    _coconut_match_temp_57 = _coconut_match_temp_56 if _coconut_type(_coconut_match_temp_56) is TopAtDecl and _coconut.len(_coconut_match_temp_56) == 2 else _coconut_match_data_fields(_coconut_match_temp_56, TopAtDecl, 'TopAtDecl', 2)  #340 (line in Coconut source)
                    if _coconut_match_temp_57 is not None:  #340 (line in Coconut source)
                        _coconut_match_set_name_name = _coconut_match_temp_57[0]  #340 (line in Coconut source)
                        _coconut_match_set_name_text = _coconut_match_temp_57[1]  #340 (line in Coconut source)
                        if not _coconut_match_kwargs:  #340 (line in Coconut source)
                            _coconut_match_check_8 = True  #340 (line in Coconut source)
            if _coconut_match_check_8:  #340 (line in Coconut source)
                spaced = _coconut_match_set_name_spaced  #340 (line in Coconut source)
                name = _coconut_match_set_name_name  #340 (line in Coconut source)
                text = _coconut_match_set_name_text  #340 (line in Coconut source)

                return f"@{name} {text};" + ("\n" if spaced else "")  #341 (line in Coconut source)

        if not _coconut_match_check_8:  #342 (line in Coconut source)
            if _coconut_match_args_len == 2:  #342 (line in Coconut source)
                _coconut_match_temp_58 = _coconut_match_args[1]  #342 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_58, TopVar):  #342 (line in Coconut source)
                    _coconut_match_temp_59 = _coconut_match_temp_58 if _coconut_type(_coconut_match_temp_58) is TopVar and _coconut.len(_coconut_match_temp_58) == 2 else _coconut_match_data_fields(_coconut_match_temp_58, TopVar, 'TopVar', 2)  #342 (line in Coconut source)
                    if _coconut_match_temp_59 is not None:  #342 (line in Coconut source)
                        if not _coconut_match_kwargs:  #342 (line in Coconut source)
                            _coconut_match_check_8 = True  #342 (line in Coconut source)
            if _coconut_match_check_8:  #342 (line in Coconut source)

                return ""  #342 (line in Coconut source)



        if _coconut_match_check_8 is False:  #327 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _render_item', _coconut_match_args, _coconut_match_kwargs)  #327 (line in Coconut source)




if TYPE_CHECKING:  #345 (line in Coconut source)
    def _render_block(spaced: bool, indent: str, block: Block) -> str:  #345 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_7() -> None:  #345 (line in Coconut source)
            if spaced is True:  #345 (line in Coconut source)
                if _coconut.isinstance(block, Block):  #345 (line in Coconut source)
                    pass  #345 (line in Coconut source)
                else:  #345 (line in Coconut source)
                    _coconut.match_must_be_total(block)  #345 (line in Coconut source)
            elif spaced is False:  #345 (line in Coconut source)
                _coconut.match_unhandled(spaced)  #345 (line in Coconut source)
                if _coconut.isinstance(block, Block):  #345 (line in Coconut source)
                    pass  #345 (line in Coconut source)
                else:  #345 (line in Coconut source)
                    _coconut.match_must_be_total(block)  #345 (line in Coconut source)
            else:  #345 (line in Coconut source)
                _coconut.match_must_be_total(spaced)  #345 (line in Coconut source)
        if _coconut.isinstance(block, Block):  #347 (line in Coconut source)
            _coconut_case_attrs_0 = block.attrs  #347 (line in Coconut source)
            if not _coconut_case_attrs_0:  #347 (line in Coconut source)
                return ""  #347 (line in Coconut source)
        if _coconut.isinstance(spaced, _coconut.bool) and spaced is True and _coconut.isinstance(block, Block):  #348 (line in Coconut source)
            _coconut_case_attrs_1 = _coconut_sentinel  #348 (line in Coconut source)
            _coconut_case_selectors_0 = block.selectors  #348 (line in Coconut source)
            return (f"{indent}{_coconut_case_selectors_0} {{\n"  #349 (line in Coconut source)
                + "".join([f"{indent}    {key}: {value};\n" for key, value in _coconut_case_attrs_1])  #350 (line in Coconut source)
                + indent  #351 (line in Coconut source)
                + "}\n")  #352 (line in Coconut source)
        if _coconut.isinstance(spaced, _coconut.bool) and spaced is False and _coconut.isinstance(block, Block):  #354 (line in Coconut source)
            _coconut_case_attrs_2 = _coconut_sentinel  #354 (line in Coconut source)
            _coconut_case_selectors_1 = block.selectors  #354 (line in Coconut source)
            return f"{_coconut_case_selectors_1}{{" + ";".join([f"{key}:{value}" for key, value in _coconut_case_attrs_2]) + "}"  #355 (line in Coconut source)


        raise _coconut.NotImplementedError  #345 (line in Coconut source)
else:  #345 (line in Coconut source)
    @_coconut_match_params('3 spaced, indent, block', {"spaced": 'bool', "indent": 'str', "block": 'Block', "return": 'str'})  #345 (line in Coconut source)
    def _render_block(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #345 (line in Coconut source)

        _coconut_match_check_9 = False  # type: _coconut.bool  #345 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #345 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #345 (line in Coconut source)
        if not _coconut_match_check_9:  #347 (line in Coconut source)
            if _coconut_match_args_len == 3:  #347 (line in Coconut source)
                _coconut_match_temp_60 = _coconut_match_args[2]  #347 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_60, Block):  #347 (line in Coconut source)
                    _coconut_match_temp_61 = _coconut_match_temp_60 if _coconut_type(_coconut_match_temp_60) is Block and _coconut.len(_coconut_match_temp_60) == 2 else _coconut_match_data_fields(_coconut_match_temp_60, Block, 'Block', 2)  #347 (line in Coconut source)
                    if _coconut_match_temp_61 is not None:  #347 (line in Coconut source)
                        _coconut_match_set_name_attrs = _coconut_match_temp_61[1]  #347 (line in Coconut source)
                        if not _coconut_match_kwargs:  #347 (line in Coconut source)
                            _coconut_match_check_9 = True  #347 (line in Coconut source)
            if _coconut_match_check_9:  #347 (line in Coconut source)
                attrs = _coconut_match_set_name_attrs  #347 (line in Coconut source)
                if not attrs:  #347 (line in Coconut source)

                    return ""  #347 (line in Coconut source)
                else:  #347 (line in Coconut source)
                    _coconut_match_check_9 = False  #347 (line in Coconut source)

        if not _coconut_match_check_9:  #348 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("indent" not in _coconut_match_kwargs):  #348 (line in Coconut source)
                if _coconut_match_args[0] is True:  #348 (line in Coconut source)
                    _coconut_match_set_name_indent = _coconut_match_args[1]  #348 (line in Coconut source)
                    _coconut_match_temp_62 = _coconut_match_args[2]  #348 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_62, Block):  #348 (line in Coconut source)
                        _coconut_match_temp_63 = _coconut_match_temp_62 if _coconut_type(_coconut_match_temp_62) is Block and _coconut.len(_coconut_match_temp_62) == 2 else _coconut_match_data_fields(_coconut_match_temp_62, Block, 'Block', 2)  #348 (line in Coconut source)
                        if _coconut_match_temp_63 is not None:  #348 (line in Coconut source)
                            _coconut_match_set_name_selectors = _coconut_match_temp_63[0]  #348 (line in Coconut source)
                            _coconut_match_set_name_attrs = _coconut_match_temp_63[1]  #348 (line in Coconut source)
                            if not _coconut_match_kwargs:  #348 (line in Coconut source)
                                _coconut_match_check_9 = True  #348 (line in Coconut source)
            if _coconut_match_check_9:  #348 (line in Coconut source)
                indent = _coconut_match_set_name_indent  #348 (line in Coconut source)
                selectors = _coconut_match_set_name_selectors  #348 (line in Coconut source)
                attrs = _coconut_match_set_name_attrs  #348 (line in Coconut source)

                return (f"{indent}{selectors} {{\n"  #349 (line in Coconut source)
                    + "".join([f"{indent}    {key}: {value};\n" for key, value in attrs])  #350 (line in Coconut source)
                    + indent  #351 (line in Coconut source)
                    + "}\n")  #352 (line in Coconut source)

        if not _coconut_match_check_9:  #354 (line in Coconut source)
            if _coconut_match_args_len == 3:  #354 (line in Coconut source)
                if _coconut_match_args[0] is False:  #354 (line in Coconut source)
                    _coconut_match_temp_64 = _coconut_match_args[2]  #354 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_64, Block):  #354 (line in Coconut source)
                        _coconut_match_temp_65 = _coconut_match_temp_64 if _coconut_type(_coconut_match_temp_64) is Block and _coconut.len(_coconut_match_temp_64) == 2 else _coconut_match_data_fields(_coconut_match_temp_64, Block, 'Block', 2)  #354 (line in Coconut source)
                        if _coconut_match_temp_65 is not None:  #354 (line in Coconut source)
                            _coconut_match_set_name_selectors = _coconut_match_temp_65[0]  #354 (line in Coconut source)
                            _coconut_match_set_name_attrs = _coconut_match_temp_65[1]  #354 (line in Coconut source)
                            if not _coconut_match_kwargs:  #354 (line in Coconut source)
                                _coconut_match_check_9 = True  #354 (line in Coconut source)
            if _coconut_match_check_9:  #354 (line in Coconut source)
                selectors = _coconut_match_set_name_selectors  #354 (line in Coconut source)
                attrs = _coconut_match_set_name_attrs  #354 (line in Coconut source)

                return f"{selectors}{{" + ";".join([f"{key}:{value}" for key, value in attrs]) + "}"  #355 (line in Coconut source)



        if _coconut_match_check_9 is False:  #345 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _render_block', _coconut_match_args, _coconut_match_kwargs)  #345 (line in Coconut source)




__all__ = [  #358 (line in Coconut source)
    "Css",  #359 (line in Coconut source)
    "CssWhitespace",  #360 (line in Coconut source)
    "CssNoWhitespace",  #361 (line in Coconut source)
    "CssUrl",  #362 (line in Coconut source)
    "TopLevel",  #363 (line in Coconut source)
    "TopBlock",  #364 (line in Coconut source)
    "TopAtBlock",  #365 (line in Coconut source)
    "TopAtDecl",  #366 (line in Coconut source)
    "TopVar",  #367 (line in Coconut source)
    "TopLevelUnresolved",  #368 (line in Coconut source)
    "TopLevelResolved",  #369 (line in Coconut source)
    "Block",  #370 (line in Coconut source)
    "BlockUnresolved",  #371 (line in Coconut source)
    "Attr",  #372 (line in Coconut source)
    "AttrUnresolved",  #373 (line in Coconut source)
    "Mixin",  #374 (line in Coconut source)
    "Content",  #375 (line in Coconut source)
    "ContentRaw",  #376 (line in Coconut source)
    "ContentVar",  #377 (line in Coconut source)
    "ContentUrl",  #378 (line in Coconut source)
    "ContentUrlParam",  #379 (line in Coconut source)
    "ContentMixin",  #380 (line in Coconut source)
    "Contents",  #381 (line in Coconut source)
    "toCss",  #382 (line in Coconut source)
    "renderCss"]  #383 (line in Coconut source)
