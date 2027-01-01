#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xc2140557

# Compiled with Coconut version 3.4.0-post_dev140
# This file was compiled from ../../../prelude-source/Text/Mustache/Types.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Text.Mustache.Types: what mustache templates are made of, and the data that
they're filled in with.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev140', '39', True)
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
import collections.abc as _abc  #7 (line in Coconut source)
import inspect as _inspect  #8 (line in Coconut source)

from prelude.base.classes import Monadic  #10 (line in Coconut source)
from prelude.base.classes import asTypeOf  #10 (line in Coconut source)
from prelude.base.instances import defines  #11 (line in Coconut source)
from prelude.base.instances import method  #11 (line in Coconut source)
from prelude.base.show import show as _show  #12 (line in Coconut source)
from prelude.base.types import Just  #13 (line in Coconut source)
from prelude.base.types import Nothing  #13 (line in Coconut source)
from prelude.base.types import Maybe  #13 (line in Coconut source)
from prelude.Data.Scientific import Scientific  #14 (line in Coconut source)
import prelude.Data.Aeson as _Aeson  #15 (line in Coconut source)


# Templates:

#: type Key = Text
if TYPE_CHECKING:  #21 (line in Coconut source)
    Key = _coconut.TypeAliasType("Key", 'str')  # type: _coconut.typing.TypeAlias  #21 (line in Coconut source)
else:  #21 (line in Coconut source)
    Key = _coconut_type_alias('Key', 'str', _coconut.globals())  #21 (line in Coconut source)



class _coconut_union_DataIdentifier(_coconut.union_base):  #24 (line in Coconut source)
    """
    data DataIdentifier = NamedData [Key] | Implicit
    -- what a tag is about: {{a.b}} is NamedData(["a", "b"]), and {{.}} Implicit()
    """  #28 (line in Coconut source)
    __slots__ = ()  #24 (line in Coconut source)
    if TYPE_CHECKING:  #24 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[NamedData], _coconut.typing.Type[Implicit]], ...]]'  #24 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_DataIdentifier]]'  #24 (line in Coconut source)
    else:  #24 (line in Coconut source)
        _coconut_union_variants = ('NamedData', 'Implicit')  #24 (line in Coconut source)
if not TYPE_CHECKING: _coconut_union_DataIdentifier = _coconut.class_named(_coconut_py_str('DataIdentifier'))(_coconut_union_DataIdentifier)  #24 (line in Coconut source)
class NamedData(_coconut_union_DataIdentifier, _coconut.NamedTuple("NamedData", [("keys", 'T.List[Key]')]), _coconut.union_variant):  #29 (line in Coconut source)
    __slots__ = ()  #29 (line in Coconut source)
    _coconut_is_data = True  #29 (line in Coconut source)
    __match_args__ = ('keys',)  #29 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #29 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #29 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #29 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #29 (line in Coconut source)
    def __eq__(self, other):  #29 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #29 (line in Coconut source)
    def __hash__(self):  #29 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #29 (line in Coconut source)
    if not TYPE_CHECKING:  #29 (line in Coconut source)
        keys: T.List[Key]  #29 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #29 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #29 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #29 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #29 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #29 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (keys,) = _coconut.data_field_getters(1)  #29 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #29 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('keys',))  #29 (line in Coconut source)
class Implicit(_coconut_union_DataIdentifier, _coconut.collections.namedtuple("Implicit", ()), _coconut.union_variant):  #30 (line in Coconut source)
    __slots__ = ()  #30 (line in Coconut source)
    _coconut_is_data = True  #30 (line in Coconut source)
    __match_args__ = ()  #30 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #30 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #30 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #30 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #30 (line in Coconut source)
    def __eq__(self, other):  #30 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #30 (line in Coconut source)
    def __hash__(self):  #30 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #30 (line in Coconut source)
    if not TYPE_CHECKING:  #30 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #30 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #30 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #30 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #30 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #30 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #30 (line in Coconut source)



if TYPE_CHECKING:  #24 (line in Coconut source)
    DataIdentifier: _coconut.typing.TypeAlias = NamedData | Implicit  #24 (line in Coconut source)
else:  #24 (line in Coconut source)
    _coconut_union_DataIdentifier.__union_variants__ = (NamedData, Implicit)  #24 (line in Coconut source)
    _coconut_union_DataIdentifier.__union__ = _coconut_union_DataIdentifier  #24 (line in Coconut source)
    DataIdentifier = _coconut_union_DataIdentifier  #24 (line in Coconut source)

class _coconut_union_Node(_coconut.union_base):  #33 (line in Coconut source)
    """
    data Node α
        = TextBlock α
        | Section DataIdentifier (ASTree α)
        | InvertedSection DataIdentifier (ASTree α)
        | Variable Bool DataIdentifier  -- whether it's escaped
        | Partial (Maybe α) FilePath  -- with its indentation, if it's on a line of its own
    """  #41 (line in Coconut source)
    __slots__ = ()  #33 (line in Coconut source)
    if TYPE_CHECKING:  #33 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[TextBlock], _coconut.typing.Type[Section], _coconut.typing.Type[InvertedSection], _coconut.typing.Type[Variable], _coconut.typing.Type[Partial]], ...]]'  #33 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_Node]]'  #33 (line in Coconut source)
    else:  #33 (line in Coconut source)
        _coconut_union_variants = ('TextBlock', 'Section', 'InvertedSection', 'Variable', 'Partial')  #33 (line in Coconut source)
if not TYPE_CHECKING: _coconut_union_Node = _coconut.class_named(_coconut_py_str('Node'))(_coconut_union_Node)  #33 (line in Coconut source)
class TextBlock(_coconut_union_Node, _coconut.NamedTuple("TextBlock", [("text", 'str')]), _coconut.union_variant):  #42 (line in Coconut source)
    __slots__ = ()  #42 (line in Coconut source)
    _coconut_is_data = True  #42 (line in Coconut source)
    __match_args__ = ('text',)  #42 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #42 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #42 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #42 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #42 (line in Coconut source)
    def __eq__(self, other):  #42 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #42 (line in Coconut source)
    def __hash__(self):  #42 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #42 (line in Coconut source)
    if not TYPE_CHECKING:  #42 (line in Coconut source)
        text: str  #42 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #42 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #42 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #42 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #42 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #42 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (text,) = _coconut.data_field_getters(1)  #42 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #42 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('text',))  #42 (line in Coconut source)
class Section(_coconut_union_Node, _coconut.NamedTuple("Section", [("target", 'DataIdentifier'), ("body", 'T.List[Node]')]), _coconut.union_variant):  #43 (line in Coconut source)
    __slots__ = ()  #43 (line in Coconut source)
    _coconut_is_data = True  #43 (line in Coconut source)
    __match_args__ = ('target', 'body')  #43 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #43 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #43 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #43 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #43 (line in Coconut source)
    def __eq__(self, other):  #43 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #43 (line in Coconut source)
    def __hash__(self):  #43 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #43 (line in Coconut source)
    if not TYPE_CHECKING:  #43 (line in Coconut source)
        target: DataIdentifier  #43 (line in Coconut source)
        body: T.List[Node]  #43 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #43 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #43 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #43 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #43 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #43 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (target, body,) = _coconut.data_field_getters(2)  #43 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #43 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('target', 'body'))  #43 (line in Coconut source)
class InvertedSection(_coconut_union_Node, _coconut.NamedTuple("InvertedSection", [("target", 'DataIdentifier'), ("body", 'T.List[Node]')]), _coconut.union_variant):  #44 (line in Coconut source)
    __slots__ = ()  #44 (line in Coconut source)
    _coconut_is_data = True  #44 (line in Coconut source)
    __match_args__ = ('target', 'body')  #44 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #44 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #44 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #44 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #44 (line in Coconut source)
    def __eq__(self, other):  #44 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #44 (line in Coconut source)
    def __hash__(self):  #44 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #44 (line in Coconut source)
    if not TYPE_CHECKING:  #44 (line in Coconut source)
        target: DataIdentifier  #44 (line in Coconut source)
        body: T.List[Node]  #44 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #44 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #44 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #44 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #44 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #44 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (target, body,) = _coconut.data_field_getters(2)  #44 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #44 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('target', 'body'))  #44 (line in Coconut source)
class Variable(_coconut_union_Node, _coconut.NamedTuple("Variable", [("escaped", 'bool'), ("target", 'DataIdentifier')]), _coconut.union_variant):  #45 (line in Coconut source)
    __slots__ = ()  #45 (line in Coconut source)
    _coconut_is_data = True  #45 (line in Coconut source)
    __match_args__ = ('escaped', 'target')  #45 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #45 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #45 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #45 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #45 (line in Coconut source)
    def __eq__(self, other):  #45 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #45 (line in Coconut source)
    def __hash__(self):  #45 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #45 (line in Coconut source)
    if not TYPE_CHECKING:  #45 (line in Coconut source)
        escaped: bool  #45 (line in Coconut source)
        target: DataIdentifier  #45 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #45 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #45 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #45 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #45 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #45 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (escaped, target,) = _coconut.data_field_getters(2)  #45 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #45 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('escaped', 'target'))  #45 (line in Coconut source)
class Partial(_coconut_union_Node, _coconut.NamedTuple("Partial", [("indentation", 'Maybe[str]'), ("name", 'str')]), _coconut.union_variant):  #46 (line in Coconut source)
    __slots__ = ()  #46 (line in Coconut source)
    _coconut_is_data = True  #46 (line in Coconut source)
    __match_args__ = ('indentation', 'name')  #46 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #46 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #46 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #46 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #46 (line in Coconut source)
    def __eq__(self, other):  #46 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #46 (line in Coconut source)
    def __hash__(self):  #46 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #46 (line in Coconut source)
    if not TYPE_CHECKING:  #46 (line in Coconut source)
        indentation: Maybe[str]  #46 (line in Coconut source)
        name: str  #46 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #46 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #46 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #46 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #46 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #46 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (indentation, name,) = _coconut.data_field_getters(2)  #46 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #46 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('indentation', 'name'))  #46 (line in Coconut source)


#: type STree = ASTree Text
if TYPE_CHECKING:  #33 (line in Coconut source)
    Node: _coconut.typing.TypeAlias = TextBlock | Section | InvertedSection | Variable | Partial  #33 (line in Coconut source)
else:  #33 (line in Coconut source)
    _coconut_union_Node.__union_variants__ = (TextBlock, Section, InvertedSection, Variable, Partial)  #33 (line in Coconut source)
    _coconut_union_Node.__union__ = _coconut_union_Node  #33 (line in Coconut source)
    Node = _coconut_union_Node  #33 (line in Coconut source)

if TYPE_CHECKING:  #50 (line in Coconut source)
    STree = _coconut.TypeAliasType("STree", 'T.List[Node]')  # type: _coconut.typing.TypeAlias  #50 (line in Coconut source)
else:  #50 (line in Coconut source)
    STree = _coconut_type_alias('STree', 'T.List[Node]', _coconut.globals())  #50 (line in Coconut source)


#: type TemplateCache = HashMap String Template
if TYPE_CHECKING:  #53 (line in Coconut source)
    TemplateCache = _coconut.TypeAliasType("TemplateCache", 'T.Mapping[str, Template]')  # type: _coconut.typing.TypeAlias  #53 (line in Coconut source)
else:  #53 (line in Coconut source)
    TemplateCache = _coconut_type_alias('TemplateCache', 'T.Mapping[str, Template]', _coconut.globals())  #53 (line in Coconut source)



class Template(_coconut.NamedTuple("Template", [("name", 'str'), ("ast", 'STree'), ("partials", 'TemplateCache')])):  #56 (line in Coconut source)
    """
    data Template = Template {name :: String, ast :: STree, partials :: TemplateCache}
    """  #59 (line in Coconut source)


    # Data:


    __slots__ = ()  #56 (line in Coconut source)
    _coconut_is_data = True  #56 (line in Coconut source)
    __match_args__ = ('name', 'ast', 'partials')  #56 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #56 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #56 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #56 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #56 (line in Coconut source)
    def __eq__(self, other):  #56 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #56 (line in Coconut source)
    def __hash__(self):  #56 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #56 (line in Coconut source)
    if not TYPE_CHECKING:  #56 (line in Coconut source)
        name: str  #56 (line in Coconut source)
        ast: STree  #56 (line in Coconut source)
        partials: TemplateCache  #56 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #56 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #56 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #56 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #56 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #56 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (name, ast, partials,) = _coconut.data_field_getters(3)  #56 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #56 (line in Coconut source)
    def __new__(cls, name: str, ast: STree, partials: TemplateCache=_coconut_frozendict()):  #56 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (name, ast, partials))  #56 (line in Coconut source)
    if not TYPE_CHECKING:  #56 (line in Coconut source)
        _coconut_data_defaults = {2: __new__.__defaults__[0]}  #56 (line in Coconut source)
        _field_defaults = {"partials": __new__.__defaults__[0]}  #56 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('name', 'ast', 'partials'))  #56 (line in Coconut source)

class _coconut_union_Value(_coconut.union_base):  #65 (line in Coconut source)
    """
    data Value = Object Object | Array Array | Number Scientific | String Text | Lambda (STree -> SubM STree) | Bool Bool | Null
    -- like Aeson's, with functions of a section's contents
    """  #69 (line in Coconut source)
    __slots__ = ()  #65 (line in Coconut source)
    if TYPE_CHECKING:  #65 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[Object], _coconut.typing.Type[Array], _coconut.typing.Type[Number], _coconut.typing.Type[String], _coconut.typing.Type[Lambda], _coconut.typing.Type[Bool], _coconut.typing.Type[Null]], ...]]'  #65 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_Value]]'  #65 (line in Coconut source)
    else:  #65 (line in Coconut source)
        _coconut_union_variants = ('Object', 'Array', 'Number', 'String', 'Lambda', 'Bool', 'Null')  #65 (line in Coconut source)

    @_coconut_tco  #79 (line in Coconut source)
    def __show__(self: Value) -> str:  # pyright: ignore[reportGeneralTypeIssues]  #79 (line in Coconut source)
        return _coconut_tail_call_of(_show_value)(self)  #79 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #65 (line in Coconut source)
if not TYPE_CHECKING: _coconut_union_Value = _coconut.class_named(_coconut_py_str('Value'))(_coconut_union_Value)  #65 (line in Coconut source)
class Object(_coconut_union_Value, _coconut.NamedTuple("Object", [("fields", 'T.Mapping[str, Value]')]), _coconut.union_variant):  #70 (line in Coconut source)
    __slots__ = ()  #70 (line in Coconut source)
    _coconut_is_data = True  #70 (line in Coconut source)
    __match_args__ = ('fields',)  #70 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #70 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #70 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #70 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #70 (line in Coconut source)
    def __eq__(self, other):  #70 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #70 (line in Coconut source)
    def __hash__(self):  #70 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #70 (line in Coconut source)
    if not TYPE_CHECKING:  #70 (line in Coconut source)
        fields: T.Mapping[str, Value]  #70 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #70 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #70 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #70 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #70 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #70 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (fields,) = _coconut.data_field_getters(1)  #70 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #70 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('fields',))  #70 (line in Coconut source)
class Array(_coconut_union_Value, _coconut.NamedTuple("Array", [("elements", 'T.List[Value]')]), _coconut.union_variant):  #71 (line in Coconut source)
    __slots__ = ()  #71 (line in Coconut source)
    _coconut_is_data = True  #71 (line in Coconut source)
    __match_args__ = ('elements',)  #71 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #71 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #71 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #71 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #71 (line in Coconut source)
    def __eq__(self, other):  #71 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #71 (line in Coconut source)
    def __hash__(self):  #71 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #71 (line in Coconut source)
    if not TYPE_CHECKING:  #71 (line in Coconut source)
        elements: T.List[Value]  #71 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #71 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #71 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #71 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #71 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #71 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (elements,) = _coconut.data_field_getters(1)  #71 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #71 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('elements',))  #71 (line in Coconut source)
class Number(_coconut_union_Value, _coconut.NamedTuple("Number", [("number", 'T.Any')]), _coconut.union_variant):  #72 (line in Coconut source)
    __slots__ = ()  #72 (line in Coconut source)
    _coconut_is_data = True  #72 (line in Coconut source)
    __match_args__ = ('number',)  #72 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #72 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #72 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #72 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #72 (line in Coconut source)
    def __eq__(self, other):  #72 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #72 (line in Coconut source)
    def __hash__(self):  #72 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #72 (line in Coconut source)
    if not TYPE_CHECKING:  #72 (line in Coconut source)
        number: T.Any  #72 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #72 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #72 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #72 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #72 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #72 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (number,) = _coconut.data_field_getters(1)  #72 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #72 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('number',))  #72 (line in Coconut source)
class String(_coconut_union_Value, _coconut.NamedTuple("String", [("text", 'str')]), _coconut.union_variant):  #73 (line in Coconut source)
    __slots__ = ()  #73 (line in Coconut source)
    _coconut_is_data = True  #73 (line in Coconut source)
    __match_args__ = ('text',)  #73 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #73 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #73 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #73 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #73 (line in Coconut source)
    def __eq__(self, other):  #73 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #73 (line in Coconut source)
    def __hash__(self):  #73 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #73 (line in Coconut source)
    if not TYPE_CHECKING:  #73 (line in Coconut source)
        text: str  #73 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #73 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #73 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #73 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #73 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #73 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (text,) = _coconut.data_field_getters(1)  #73 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #73 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('text',))  #73 (line in Coconut source)
class Lambda(_coconut_union_Value, _coconut.NamedTuple("Lambda", [("func", '_coconut.typing.Callable[[STree], SubM[STree]]')]), _coconut.union_variant):  #74 (line in Coconut source)
    __slots__ = ()  #74 (line in Coconut source)
    _coconut_is_data = True  #74 (line in Coconut source)
    __match_args__ = ('func',)  #74 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #74 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #74 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #74 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #74 (line in Coconut source)
    def __eq__(self, other):  #74 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #74 (line in Coconut source)
    def __hash__(self):  #74 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #74 (line in Coconut source)
    if not TYPE_CHECKING:  #74 (line in Coconut source)
        func: _coconut.typing.Callable[[STree], SubM[STree]]  #74 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #74 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #74 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #74 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #74 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #74 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (func,) = _coconut.data_field_getters(1)  #74 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #74 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('func',))  #74 (line in Coconut source)
class Bool(_coconut_union_Value, _coconut.NamedTuple("Bool", [("value", 'bool')]), _coconut.union_variant):  #75 (line in Coconut source)
    __slots__ = ()  #75 (line in Coconut source)
    _coconut_is_data = True  #75 (line in Coconut source)
    __match_args__ = ('value',)  #75 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #75 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #75 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #75 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #75 (line in Coconut source)
    def __eq__(self, other):  #75 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #75 (line in Coconut source)
    def __hash__(self):  #75 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #75 (line in Coconut source)
    if not TYPE_CHECKING:  #75 (line in Coconut source)
        value: bool  #75 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #75 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #75 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #75 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #75 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #75 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (value,) = _coconut.data_field_getters(1)  #75 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #75 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('value',))  #75 (line in Coconut source)
class Null(_coconut_union_Value, _coconut.collections.namedtuple("Null", ()), _coconut.union_variant):  #76 (line in Coconut source)
    __slots__ = ()  #76 (line in Coconut source)
    _coconut_is_data = True  #76 (line in Coconut source)
    __match_args__ = ()  #76 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #76 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #76 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #76 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #76 (line in Coconut source)
    def __eq__(self, other):  #76 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #76 (line in Coconut source)
    def __hash__(self):  #76 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #76 (line in Coconut source)
    if not TYPE_CHECKING:  #76 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #76 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #76 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #76 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #76 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #76 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #76 (line in Coconut source)


if TYPE_CHECKING:  #65 (line in Coconut source)
    Value: _coconut.typing.TypeAlias = Object | Array | Number | String | Lambda | Bool | Null  #65 (line in Coconut source)
else:  #65 (line in Coconut source)
    _coconut_union_Value.__union_variants__ = (Object, Array, Number, String, Lambda, Bool, Null)  #65 (line in Coconut source)
    _coconut_union_Value.__union__ = _coconut_union_Value  #65 (line in Coconut source)
    Value = _coconut_union_Value  #65 (line in Coconut source)

if TYPE_CHECKING:  #82 (line in Coconut source)
    @_coconut_tco  #82 (line in Coconut source)
    def _show_value(v: Value) -> str:  #82 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_0() -> None:  #82 (line in Coconut source)
            if _coconut.isinstance(v, Object) or _coconut.isinstance(v, Array) or _coconut.isinstance(v, Number) or _coconut.isinstance(v, String) or _coconut.isinstance(v, Lambda) or _coconut.isinstance(v, Bool) or _coconut.isinstance(v, Null):  #82 (line in Coconut source)
                pass  #82 (line in Coconut source)
            else:  #82 (line in Coconut source)
                _coconut.match_must_be_total(v)  #82 (line in Coconut source)
        if _coconut.isinstance(v, Object):  #84 (line in Coconut source)
            fields = v.fields  #84 (line in Coconut source)
            return _show(fields)  #84 (line in Coconut source)
        if _coconut.isinstance(v, Array):  #85 (line in Coconut source)
            elements = v.elements  #85 (line in Coconut source)
            return _show(elements)  #85 (line in Coconut source)
        if _coconut.isinstance(v, Number):  #86 (line in Coconut source)
            n = v.number  #86 (line in Coconut source)
            return _show(n)  #86 (line in Coconut source)
        if _coconut.isinstance(v, String):  #87 (line in Coconut source)
            text = v.text  #87 (line in Coconut source)
            return _show(text)  #87 (line in Coconut source)
        if _coconut.isinstance(v, Lambda):  #88 (line in Coconut source)
            return "Lambda function"  #88 (line in Coconut source)
        if _coconut.isinstance(v, Bool):  #89 (line in Coconut source)
            b = v.value  #89 (line in Coconut source)
            return _show(b)  #89 (line in Coconut source)
        if _coconut.isinstance(v, Null):  #90 (line in Coconut source)
            return "null"  #90 (line in Coconut source)


        raise _coconut.NotImplementedError  #82 (line in Coconut source)
else:  #82 (line in Coconut source)
    @_coconut_tco  #82 (line in Coconut source)
    @_coconut_match_params('1 v', {"v": 'Value', "return": 'str'})  #82 (line in Coconut source)
    def _show_value(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #82 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #82 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #82 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #82 (line in Coconut source)
        if not _coconut_match_check_0:  #84 (line in Coconut source)
            if _coconut_match_args_len == 1:  #84 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[0]  #84 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_0, Object):  #84 (line in Coconut source)
                    _coconut_match_temp_1 = _coconut_match_temp_0 if _coconut_type(_coconut_match_temp_0) is Object and _coconut.len(_coconut_match_temp_0) == 1 else _coconut_match_data_fields(_coconut_match_temp_0, Object, 'Object', 1)  #84 (line in Coconut source)
                    if _coconut_match_temp_1 is not None:  #84 (line in Coconut source)
                        _coconut_match_set_name_fields = _coconut_match_temp_1[0]  #84 (line in Coconut source)
                        if not _coconut_match_kwargs:  #84 (line in Coconut source)
                            _coconut_match_check_0 = True  #84 (line in Coconut source)
            if _coconut_match_check_0:  #84 (line in Coconut source)
                fields = _coconut_match_set_name_fields  #84 (line in Coconut source)

                return _coconut_tail_call_of(_show)(fields)  #84 (line in Coconut source)

        if not _coconut_match_check_0:  #85 (line in Coconut source)
            if _coconut_match_args_len == 1:  #85 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_args[0]  #85 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_2, Array):  #85 (line in Coconut source)
                    _coconut_match_temp_3 = _coconut_match_temp_2 if _coconut_type(_coconut_match_temp_2) is Array and _coconut.len(_coconut_match_temp_2) == 1 else _coconut_match_data_fields(_coconut_match_temp_2, Array, 'Array', 1)  #85 (line in Coconut source)
                    if _coconut_match_temp_3 is not None:  #85 (line in Coconut source)
                        _coconut_match_set_name_elements = _coconut_match_temp_3[0]  #85 (line in Coconut source)
                        if not _coconut_match_kwargs:  #85 (line in Coconut source)
                            _coconut_match_check_0 = True  #85 (line in Coconut source)
            if _coconut_match_check_0:  #85 (line in Coconut source)
                elements = _coconut_match_set_name_elements  #85 (line in Coconut source)

                return _coconut_tail_call_of(_show)(elements)  #85 (line in Coconut source)

        if not _coconut_match_check_0:  #86 (line in Coconut source)
            if _coconut_match_args_len == 1:  #86 (line in Coconut source)
                _coconut_match_temp_4 = _coconut_match_args[0]  #86 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_4, Number):  #86 (line in Coconut source)
                    _coconut_match_temp_5 = _coconut_match_temp_4 if _coconut_type(_coconut_match_temp_4) is Number and _coconut.len(_coconut_match_temp_4) == 1 else _coconut_match_data_fields(_coconut_match_temp_4, Number, 'Number', 1)  #86 (line in Coconut source)
                    if _coconut_match_temp_5 is not None:  #86 (line in Coconut source)
                        _coconut_match_set_name_n = _coconut_match_temp_5[0]  #86 (line in Coconut source)
                        if not _coconut_match_kwargs:  #86 (line in Coconut source)
                            _coconut_match_check_0 = True  #86 (line in Coconut source)
            if _coconut_match_check_0:  #86 (line in Coconut source)
                n = _coconut_match_set_name_n  #86 (line in Coconut source)

                return _coconut_tail_call_of(_show)(n)  #86 (line in Coconut source)

        if not _coconut_match_check_0:  #87 (line in Coconut source)
            if _coconut_match_args_len == 1:  #87 (line in Coconut source)
                _coconut_match_temp_6 = _coconut_match_args[0]  #87 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_6, String):  #87 (line in Coconut source)
                    _coconut_match_temp_7 = _coconut_match_temp_6 if _coconut_type(_coconut_match_temp_6) is String and _coconut.len(_coconut_match_temp_6) == 1 else _coconut_match_data_fields(_coconut_match_temp_6, String, 'String', 1)  #87 (line in Coconut source)
                    if _coconut_match_temp_7 is not None:  #87 (line in Coconut source)
                        _coconut_match_set_name_text = _coconut_match_temp_7[0]  #87 (line in Coconut source)
                        if not _coconut_match_kwargs:  #87 (line in Coconut source)
                            _coconut_match_check_0 = True  #87 (line in Coconut source)
            if _coconut_match_check_0:  #87 (line in Coconut source)
                text = _coconut_match_set_name_text  #87 (line in Coconut source)

                return _coconut_tail_call_of(_show)(text)  #87 (line in Coconut source)

        if not _coconut_match_check_0:  #88 (line in Coconut source)
            if _coconut_match_args_len == 1:  #88 (line in Coconut source)
                _coconut_match_temp_8 = _coconut_match_args[0]  #88 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_8, Lambda):  #88 (line in Coconut source)
                    _coconut_match_temp_9 = _coconut_match_temp_8 if _coconut_type(_coconut_match_temp_8) is Lambda and _coconut.len(_coconut_match_temp_8) == 1 else _coconut_match_data_fields(_coconut_match_temp_8, Lambda, 'Lambda', 1)  #88 (line in Coconut source)
                    if _coconut_match_temp_9 is not None:  #88 (line in Coconut source)
                        if not _coconut_match_kwargs:  #88 (line in Coconut source)
                            _coconut_match_check_0 = True  #88 (line in Coconut source)
            if _coconut_match_check_0:  #88 (line in Coconut source)

                return "Lambda function"  #88 (line in Coconut source)

        if not _coconut_match_check_0:  #89 (line in Coconut source)
            if _coconut_match_args_len == 1:  #89 (line in Coconut source)
                _coconut_match_temp_10 = _coconut_match_args[0]  #89 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_10, Bool):  #89 (line in Coconut source)
                    _coconut_match_temp_11 = _coconut_match_temp_10 if _coconut_type(_coconut_match_temp_10) is Bool and _coconut.len(_coconut_match_temp_10) == 1 else _coconut_match_data_fields(_coconut_match_temp_10, Bool, 'Bool', 1)  #89 (line in Coconut source)
                    if _coconut_match_temp_11 is not None:  #89 (line in Coconut source)
                        _coconut_match_set_name_b = _coconut_match_temp_11[0]  #89 (line in Coconut source)
                        if not _coconut_match_kwargs:  #89 (line in Coconut source)
                            _coconut_match_check_0 = True  #89 (line in Coconut source)
            if _coconut_match_check_0:  #89 (line in Coconut source)
                b = _coconut_match_set_name_b  #89 (line in Coconut source)

                return _coconut_tail_call_of(_show)(b)  #89 (line in Coconut source)

        if not _coconut_match_check_0:  #90 (line in Coconut source)
            if _coconut_match_args_len == 1:  #90 (line in Coconut source)
                _coconut_match_temp_12 = _coconut_match_args[0]  #90 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_12, Null):  #90 (line in Coconut source)
                    _coconut_match_temp_13 = _coconut_match_temp_12 if _coconut_type(_coconut_match_temp_12) is Null and _coconut.len(_coconut_match_temp_12) == 0 else _coconut_match_data_fields(_coconut_match_temp_12, Null, 'Null', 0)  #90 (line in Coconut source)
                    if _coconut_match_temp_13 is not None:  #90 (line in Coconut source)
                        if not _coconut_match_kwargs:  #90 (line in Coconut source)
                            _coconut_match_check_0 = True  #90 (line in Coconut source)
            if _coconut_match_check_0:  #90 (line in Coconut source)

                return "null"  #90 (line in Coconut source)



        if _coconut_match_check_0 is False:  #82 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _show_value', _coconut_match_args, _coconut_match_kwargs)  #82 (line in Coconut source)




class Context(_coconut.NamedTuple("Context", [("parents", 'T.List[Value]'), ("focus", 'Value')])):  #93 (line in Coconut source)
    """
    data Context α = Context {ctxtParents :: [α], ctxtFocus :: α}
    -- what the sections around a tag are about, the closest one first
    """  #97 (line in Coconut source)


    __slots__ = ()  #93 (line in Coconut source)
    _coconut_is_data = True  #93 (line in Coconut source)
    __match_args__ = ('parents', 'focus')  #93 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #93 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #93 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #93 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #93 (line in Coconut source)
    def __eq__(self, other):  #93 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #93 (line in Coconut source)
    def __hash__(self):  #93 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #93 (line in Coconut source)
    if not TYPE_CHECKING:  #93 (line in Coconut source)
        parents: T.List[Value]  #93 (line in Coconut source)
        focus: Value  #93 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #93 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #93 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #93 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #93 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #93 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (parents, focus,) = _coconut.data_field_getters(2)  #93 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #93 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('parents', 'focus'))  #93 (line in Coconut source)

if TYPE_CHECKING:  #100 (line in Coconut source)
    _Pieces = _coconut.TypeAliasType("_Pieces", '_coconut.typing.Iterable[T.Any]')  # type: _coconut.typing.TypeAlias  #100 (line in Coconut source)
else:  #100 (line in Coconut source)
    _Pieces = _coconut_type_alias('_Pieces', '_coconut.typing.Iterable[T.Any]', _coconut.globals())  #100 (line in Coconut source)



_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #103 (line in Coconut source)
_coconut_typevar_B_0 = _coconut.typing.TypeVar("_coconut_typevar_B_0", infer_variance=True)  #111 (line in Coconut source)
_coconut_typevar_B_1 = _coconut.typing.TypeVar("_coconut_typevar_B_1", infer_variance=True)  #113 (line in Coconut source)
_coconut_typevar_B_2 = _coconut.typing.TypeVar("_coconut_typevar_B_2", infer_variance=True)  #117 (line in Coconut source)
if TYPE_CHECKING:  #103 (line in Coconut source)
    class _coconut_data_fields_SubM(_coconut.typing.Tuple['_coconut.typing.Callable[[Context, TemplateCache], (_coconut.typing.Tuple[_coconut_typevar_A_0, _Pieces])]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_0]):  #103 (line in Coconut source)
        __match_args__ = ('runSubM',)  #103 (line in Coconut source)
        def __new__(cls, runSubM: '_coconut.typing.Callable[[Context, TemplateCache], (_coconut.typing.Tuple[_coconut_typevar_A_0, _Pieces])]'):  #103 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #103 (line in Coconut source)
        @_coconut.property  #103 (line in Coconut source)
        def runSubM(self) -> '_coconut.typing.Callable[[Context, TemplateCache], (_coconut.typing.Tuple[_coconut_typevar_A_0, _Pieces])]':  #103 (line in Coconut source)
            raise _coconut.NotImplementedError()  #103 (line in Coconut source)
else:  #103 (line in Coconut source)
    class _coconut_data_fields_SubM(_coconut.NamedTuple("SubM", [("runSubM", '_coconut.typing.Callable[[Context, TemplateCache], (_coconut.typing.Tuple[_coconut_typevar_A_0, _Pieces])]')]), _coconut.typing.Generic[_coconut_typevar_A_0]):  #103 (line in Coconut source)
        __slots__ = ()  #103 (line in Coconut source)
class SubM(_coconut_data_fields_SubM[_coconut_typevar_A_0], Monadic[_coconut_typevar_A_0], _coconut.typing.Generic[_coconut_typevar_A_0]):  #103 (line in Coconut source)
    """
    newtype SubM a
    -- an action during a substitution, for a Lambda: it can look at the
    --  Context, and writes text and errors into the result
    """  #108 (line in Coconut source)

    __slots__ = ()  #103 (line in Coconut source)
    _coconut_is_data = True  #103 (line in Coconut source)
    __match_args__ = ('runSubM',)  #103 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #103 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #103 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #103 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #103 (line in Coconut source)
    def __eq__(self, other):  #103 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #103 (line in Coconut source)
    def __hash__(self):  #103 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #103 (line in Coconut source)
    if not TYPE_CHECKING:  #103 (line in Coconut source)
        runSubM: _coconut.typing.Callable[[Context, TemplateCache], (_coconut.typing.Tuple[_coconut_typevar_A_0, _Pieces])]  #103 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #103 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #103 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #103 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #103 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (runSubM,) = _coconut.data_field_getters(1)  #103 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #103 (line in Coconut source)
        __reduce_ex__ = _coconut.object.__reduce_ex__  #103 (line in Coconut source)
        __reversed__ = _coconut.data_reversed  #103 (line in Coconut source)
        __iter_getitem__ = None  #103 (line in Coconut source)

    @staticmethod  #110 (line in Coconut source)
    def __pure__(x: _coconut_typevar_B_0) -> SubM[_coconut_typevar_B_0]:  #111 (line in Coconut source)
        return SubM(const((x, [])))  #111 (line in Coconut source)


    @_coconut_tco  #113 (line in Coconut source)
    def __fmap__(self,  #113 (line in Coconut source)
        func: _coconut.typing.Callable[[_coconut_typevar_A_0], _coconut_typevar_B_1]) -> SubM[_coconut_typevar_B_1]:  #114 (line in Coconut source)
        return _coconut_tail_call_of(self.__bind__)(  #113 (line in Coconut source)
            lambda x: SubM(const((func(x), []))))  #114 (line in Coconut source)


    def __bind__(self, func: _coconut.typing.Callable[[_coconut_typevar_A_0], SubM[_coconut_typevar_B_2]]) -> SubM[_coconut_typevar_B_2]:  #117 (line in Coconut source)
        return SubM(_coconut_partial(_then, self, func))  #117 (line in Coconut source)


    def __repr__(self) -> str:  #119 (line in Coconut source)
        return "<SubM>"  #119 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('runSubM',))  #119 (line in Coconut source)

def _then(  #122 (line in Coconut source)
    m: SubM[T.Any],  #123 (line in Coconut source)
    func: _coconut.typing.Callable[[T.Any], T.Any],  #124 (line in Coconut source)
    ctx: Context,  #125 (line in Coconut source)
    partials: TemplateCache) -> (  #126 (line in Coconut source)
    _coconut.typing.Tuple[T.Any, _Pieces]):  #127 (line in Coconut source)
    _coconut_where_x_0, _coconut_where_before_0 = m.runSubM(ctx, partials)  #129 (line in Coconut source)
    _coconut_where_y_0, _coconut_where_after_0 = asSubM(func(_coconut_where_x_0)).runSubM(ctx, partials)  #130 (line in Coconut source)


    return (_coconut_where_y_0, _coconut_chain(_coconut_lazy_list(_coconut_func() for _coconut_func in (_coconut_eager_thunk(lambda: _coconut_where_before_0), _coconut_eager_thunk(lambda: _coconut_where_after_0)))))  #128 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_then)  #122 (line in Coconut source)


_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #133 (line in Coconut source)

@_coconut_tco  #137 (line in Coconut source)
def asSubM(m: SubM[_coconut_typevar_A_1]) -> SubM[_coconut_typevar_A_1]:  #133 (line in Coconut source)
    """
    asSubM :: SubM a -> SubM a
    -- resolves placeholders like pure(x) to SubM
    """  #137 (line in Coconut source)
    return _coconut_tail_call_of((asTypeOf))(m, _example)  #138 (line in Coconut source)


#: (which asTypeOf only needs the type of)
if not TYPE_CHECKING: _coconut_lazy_annotate_def(asSubM)  #133 (line in Coconut source)


_example: SubM[T.Any] = SubM(const(((), [])))  #142 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #142 (line in Coconut source)

#: askContext :: SubM (Context Value)
askContext: SubM[Context] = SubM(lambda ctx, _: (ctx, []))  #145 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #145 (line in Coconut source)

#: askPartials :: SubM TemplateCache
askPartials: SubM[TemplateCache] = SubM(lambda _, partials: (partials, []))  #148 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #148 (line in Coconut source)


# Conversion:


if TYPE_CHECKING:  #154 (line in Coconut source)
    @_coconut_tco  #154 (line in Coconut source)
    def toMustache(x: T.Any) -> Value:  #154 (line in Coconut source)
        """
    toMustache :: ToMustache ω => ω -> Value
    -- from Python's values, anything with a __toMustache__ method, or anything
    --  that Data.Aeson's toJSON takes. A function is a Lambda, of the
    --  contents of a section, or of the Context and the contents, that
    --  results in new contents, or a str, or a SubM action for one of those.
    """  #154 (line in Coconut source)

        _coconut_case_fields_0 = _coconut_match_fields(None, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #166 (line in Coconut source)
        _coconut_case_fields_1 = _coconut_match_fields(None, Just, 'Just', 1)  # type: _coconut_matched_fields  #167 (line in Coconut source)
        _coconut_case_fields_2 = _coconut_match_fields(None, _Aeson.Object, '_Aeson.Object', 1)  # type: _coconut_matched_fields  #179 (line in Coconut source)
        _coconut_case_fields_3 = _coconut_match_fields(None, _Aeson.Array, '_Aeson.Array', 1)  # type: _coconut_matched_fields  #180 (line in Coconut source)
        _coconut_case_fields_4 = _coconut_match_fields(None, _Aeson.Number, '_Aeson.Number', 1)  # type: _coconut_matched_fields  #181 (line in Coconut source)
        _coconut_case_fields_5 = _coconut_match_fields(None, _Aeson.String, '_Aeson.String', 1)  # type: _coconut_matched_fields  #182 (line in Coconut source)
        _coconut_case_fields_6 = _coconut_match_fields(None, _Aeson.Bool, '_Aeson.Bool', 1)  # type: _coconut_matched_fields  #183 (line in Coconut source)
        _coconut_case_fields_7 = _coconut_match_fields(None, _Aeson.Null, '_Aeson.Null', 0)  # type: _coconut_matched_fields  #184 (line in Coconut source)
        _coconut_case_instance_0 = _coconut.instance_of(Value, _coconut.typing.cast(Value, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #163 (line in Coconut source)
        if _coconut.is_instance(x, _coconut_case_instance_0):  #163 (line in Coconut source)
            _coconut_case_x_0 = x  #163 (line in Coconut source)
            return _coconut_case_x_0  #163 (line in Coconut source)
        _coconut_case_x_1 = x  #164 (line in Coconut source)
        if (defines)(_coconut_case_x_1, "__toMustache__"):  #164 (line in Coconut source)
            return method(_coconut_case_x_1, "__toMustache__")()  #164 (line in Coconut source)
        if x is None:  #165 (line in Coconut source)
            return Null()  #165 (line in Coconut source)
        _coconut_case_instance_1 = _coconut.instance_of(Nothing, _coconut.typing.cast(Nothing, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #166 (line in Coconut source)
        if _coconut.is_instance(x, _coconut_case_instance_1):  #166 (line in Coconut source)
            return Null()  #166 (line in Coconut source)
        if _coconut.isinstance(x, Just):  #167 (line in Coconut source)
            y = _coconut_sentinel  #167 (line in Coconut source)
            return toMustache(y)  #167 (line in Coconut source)
        if _coconut.isinstance(x, bool):  #168 (line in Coconut source)
            _coconut_case_x_2 = _coconut_sentinel  #168 (line in Coconut source)
            return Bool(_coconut_case_x_2)  #168 (line in Coconut source)
        if _coconut.isinstance(x, str):  #169 (line in Coconut source)
            _coconut_case_x_3 = _coconut_sentinel  #169 (line in Coconut source)
            return String(_coconut_case_x_3)  #169 (line in Coconut source)
        _coconut_case_item_0 = x  #170 (line in Coconut source)
        if _coconut.bool():  #170 (line in Coconut source)
            _coconut_case_x_4 = _coconut_sentinel  #170 (line in Coconut source)
            return Number(_coconut_case_x_4)  #170 (line in Coconut source)
        _coconut_case_instance_2 = _coconut.instance_of(_abc.Mapping, _coconut.typing.cast(_abc.Mapping, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #171 (line in Coconut source)
        if _coconut.is_instance(x, _coconut_case_instance_2):  #171 (line in Coconut source)
            _coconut_case_x_5 = _coconut_sentinel  #171 (line in Coconut source)
            return Object(  #171 (line in Coconut source)
                _coconut_frozendict({str(k): toMustache(v) for k, v in _coconut_case_x_5.items()}))  #172 (line in Coconut source)
        _coconut.must_not_be_text(_coconut.matched_text((x,)))  #174 (line in Coconut source)
        if _coconut.isinstance(x, _coconut.abc.Sequence) and not _coconut.isinstance(x, (_coconut.str, _coconut.bytes)) and _coconut.len(x) == 0:  #174 (line in Coconut source)
            return Null()  #174 (line in Coconut source)
        _coconut_case_x_6 = _coconut_sentinel  #175 (line in Coconut source)
        if type(_coconut_case_x_6) in (list, tuple) or (isinstance)(_coconut_case_x_6, _abc.Set):  #177 (line in Coconut source)
            return Array(list(map(toMustache, _coconut_case_x_6)))  #178 (line in Coconut source)
        if _coconut.isinstance(x, _Aeson.Object):  #179 (line in Coconut source)
            fields = _coconut_sentinel  #179 (line in Coconut source)
            return toMustache(fields)  #179 (line in Coconut source)
        if _coconut.isinstance(x, _Aeson.Array):  #180 (line in Coconut source)
            elements = _coconut_sentinel  #180 (line in Coconut source)
            return Array(list(map(toMustache, elements)))  #180 (line in Coconut source)
        if _coconut.isinstance(x, _Aeson.Number):  #181 (line in Coconut source)
            n = _coconut_sentinel  #181 (line in Coconut source)
            return Number(n)  #181 (line in Coconut source)
        if _coconut.isinstance(x, _Aeson.String):  #182 (line in Coconut source)
            text = _coconut_sentinel  #182 (line in Coconut source)
            return String(text)  #182 (line in Coconut source)
        if _coconut.isinstance(x, _Aeson.Bool):  #183 (line in Coconut source)
            b = _coconut_sentinel  #183 (line in Coconut source)
            return Bool(b)  #183 (line in Coconut source)
        _coconut_case_instance_3 = _coconut.instance_of(_Aeson.Null, _coconut.typing.cast(_Aeson.Null, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #184 (line in Coconut source)
        if _coconut.is_instance(x, _coconut_case_instance_3):  #184 (line in Coconut source)
            return Null()  #184 (line in Coconut source)
        _coconut_case_x_7 = _coconut_sentinel  #185 (line in Coconut source)
        if callable(_coconut_case_x_7) and not (_coconut.isinstance)(_coconut_case_x_7, tuple):  #185 (line in Coconut source)
            return Lambda(_lambda(_coconut_case_x_7))  #185 (line in Coconut source)
        _coconut_case_x_8 = _coconut_sentinel  #186 (line in Coconut source)
        return mFromJSON(_coconut_case_x_8)  #186 (line in Coconut source)


else:  #154 (line in Coconut source)
    @_coconut_tco  #154 (line in Coconut source)
    @_coconut_match_params('0 x', {"x": 'T.Any', "return": 'Value'})  #154 (line in Coconut source)
    def toMustache(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #154 (line in Coconut source)
        """
    toMustache :: ToMustache ω => ω -> Value
    -- from Python's values, anything with a __toMustache__ method, or anything
    --  that Data.Aeson's toJSON takes. A function is a Lambda, of the
    --  contents of a section, or of the Context and the contents, that
    --  results in new contents, or a str, or a SubM action for one of those.
    """  #154 (line in Coconut source)
        def _coconut_mock_0(*_coconut_match_args, **_coconut_match_kwargs):  # type: (...) -> _coconut.typing.Any  #154 (line in Coconut source)
            return (_coconut_match_args, _coconut_match_kwargs,)  #154 (line in Coconut source)
        while True:  #154 (line in Coconut source)

            _coconut_match_check_1 = False  # type: _coconut.bool  #154 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #154 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #154 (line in Coconut source)
            _coconut_match_kwargs_store = _coconut_match_kwargs  #154 (line in Coconut source)
            if not _coconut_match_check_1:  #163 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #163 (line in Coconut source)
                if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #163 (line in Coconut source)
                    _coconut_match_temp_14 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #163 (line in Coconut source)
                    if (_coconut.isinstance)(_coconut_match_temp_14, Value):  #163 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_14  #163 (line in Coconut source)
                        if not _coconut_match_kwargs:  #163 (line in Coconut source)
                            _coconut_match_check_1 = True  #163 (line in Coconut source)
                if _coconut_match_check_1:  #163 (line in Coconut source)
                    x = _coconut_match_set_name_x  #163 (line in Coconut source)

                    return x  #163 (line in Coconut source)

            if not _coconut_match_check_1:  #164 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #164 (line in Coconut source)
                if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #164 (line in Coconut source)
                    _coconut_match_temp_15 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #164 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_15  #164 (line in Coconut source)
                    if not _coconut_match_kwargs:  #164 (line in Coconut source)
                        _coconut_match_check_1 = True  #164 (line in Coconut source)
                if _coconut_match_check_1:  #164 (line in Coconut source)
                    x = _coconut_match_set_name_x  #164 (line in Coconut source)
                    if (defines)(x, "__toMustache__"):  #164 (line in Coconut source)

                        return _coconut_tail_call_of(method(x, "__toMustache__"))()  #164 (line in Coconut source)
                    else:  #164 (line in Coconut source)
                        _coconut_match_check_1 = False  #164 (line in Coconut source)

            if not _coconut_match_check_1:  #165 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #165 (line in Coconut source)
                if _coconut_match_args_len == 1:  #165 (line in Coconut source)
                    if _coconut_match_args[0] is None:  #165 (line in Coconut source)
                        if not _coconut_match_kwargs:  #165 (line in Coconut source)
                            _coconut_match_check_1 = True  #165 (line in Coconut source)
                if _coconut_match_check_1:  #165 (line in Coconut source)

                    return Null()  #165 (line in Coconut source)

            if not _coconut_match_check_1:  #166 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #166 (line in Coconut source)
                if _coconut_match_args_len == 1:  #166 (line in Coconut source)
                    _coconut_match_temp_16 = _coconut_match_args[0]  #166 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_16, Nothing if TYPE_CHECKING or _coconut_type(Nothing) is _coconut_type else _coconut_checkable(Nothing)):  #166 (line in Coconut source)
                        _coconut_match_temp_17 = _coconut_match_fields(_coconut_match_temp_16, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #166 (line in Coconut source)
                        if _coconut_match_temp_17 is not None:  #166 (line in Coconut source)
                            if not _coconut_match_kwargs:  #166 (line in Coconut source)
                                _coconut_match_check_1 = True  #166 (line in Coconut source)
                        elif not TYPE_CHECKING and _coconut_match_temp_17 is None:  #166 (line in Coconut source)
                            _coconut_match_check_1 = None  #166 (line in Coconut source)
                            _coconut_match_left_out_0 = (_coconut_match_temp_16, Nothing, 'Nothing', 0, ())  #166 (line in Coconut source)
                if _coconut_match_check_1:  #166 (line in Coconut source)

                    return Null()  #166 (line in Coconut source)

            if not _coconut_match_check_1:  #167 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #167 (line in Coconut source)
                if _coconut_match_args_len == 1:  #167 (line in Coconut source)
                    _coconut_match_temp_18 = _coconut_match_args[0]  #167 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_18, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just)):  #167 (line in Coconut source)
                        _coconut_match_temp_19 = _coconut_match_fields(_coconut_match_temp_18, Just, 'Just', 1)  # type: _coconut_matched_fields  #167 (line in Coconut source)
                        if _coconut_match_temp_19 is not None:  #167 (line in Coconut source)
                            _coconut_match_set_name_y = _coconut_match_temp_19[0]  #167 (line in Coconut source)
                            if not _coconut_match_kwargs:  #167 (line in Coconut source)
                                _coconut_match_check_1 = True  #167 (line in Coconut source)
                        elif not TYPE_CHECKING and _coconut_match_temp_19 is None:  #167 (line in Coconut source)
                            _coconut_match_check_1 = None  #167 (line in Coconut source)
                            _coconut_match_left_out_0 = (_coconut_match_temp_18, Just, 'Just', 1, ())  #167 (line in Coconut source)
                if _coconut_match_check_1:  #167 (line in Coconut source)
                    y = _coconut_match_set_name_y  #167 (line in Coconut source)

                    try:  #167 (line in Coconut source)
                        _coconut_tre_check_0 = toMustache is _coconut_recursive_func_0  #167 (line in Coconut source)
                    except _coconut.NameError:  #167 (line in Coconut source)
                        _coconut_tre_check_0 = False  #167 (line in Coconut source)
                    if not TYPE_CHECKING and _coconut_tre_check_0:  #167 (line in Coconut source)
                        (_coconut_match_args, _coconut_match_kwargs,) = _coconut_mock_0(y)  #167 (line in Coconut source)
                        continue  #167 (line in Coconut source)
                    else:  #167 (line in Coconut source)
                        return _coconut_tail_call_of(toMustache)(y)  #167 (line in Coconut source)


            if not _coconut_match_check_1:  #168 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #168 (line in Coconut source)
                if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #168 (line in Coconut source)
                    _coconut_match_temp_20 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #168 (line in Coconut source)
                    if (_coconut.isinstance)(_coconut_match_temp_20, bool):  #168 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_20  #168 (line in Coconut source)
                        if not _coconut_match_kwargs:  #168 (line in Coconut source)
                            _coconut_match_check_1 = True  #168 (line in Coconut source)
                if _coconut_match_check_1:  #168 (line in Coconut source)
                    x = _coconut_match_set_name_x  #168 (line in Coconut source)

                    return Bool(x)  #168 (line in Coconut source)

            if not _coconut_match_check_1:  #169 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #169 (line in Coconut source)
                if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #169 (line in Coconut source)
                    _coconut_match_temp_21 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #169 (line in Coconut source)
                    if (_coconut.isinstance)(_coconut_match_temp_21, str):  #169 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_21  #169 (line in Coconut source)
                        if not _coconut_match_kwargs:  #169 (line in Coconut source)
                            _coconut_match_check_1 = True  #169 (line in Coconut source)
                if _coconut_match_check_1:  #169 (line in Coconut source)
                    x = _coconut_match_set_name_x  #169 (line in Coconut source)

                    return String(x)  #169 (line in Coconut source)

            if not _coconut_match_check_1:  #170 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #170 (line in Coconut source)
                if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #170 (line in Coconut source)
                    _coconut_match_temp_22 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #170 (line in Coconut source)
                    if (isinstance)(_coconut_match_temp_22, (int, float, Scientific)):  #170 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_22  #170 (line in Coconut source)
                        if not _coconut_match_kwargs:  #170 (line in Coconut source)
                            _coconut_match_check_1 = True  #170 (line in Coconut source)
                if _coconut_match_check_1:  #170 (line in Coconut source)
                    x = _coconut_match_set_name_x  #170 (line in Coconut source)

                    return Number(x)  #170 (line in Coconut source)

            if not _coconut_match_check_1:  #171 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #171 (line in Coconut source)
                if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #171 (line in Coconut source)
                    _coconut_match_temp_23 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #171 (line in Coconut source)
                    if (isinstance)(_coconut_match_temp_23, _abc.Mapping):  #171 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_23  #171 (line in Coconut source)
                        if not _coconut_match_kwargs:  #171 (line in Coconut source)
                            _coconut_match_check_1 = True  #171 (line in Coconut source)
                if _coconut_match_check_1:  #171 (line in Coconut source)
                    x = _coconut_match_set_name_x  #171 (line in Coconut source)

                    return Object(  #171 (line in Coconut source)
                        _coconut_frozendict({str(k): toMustache(v) for k, v in x.items()}))  #172 (line in Coconut source)

            if not _coconut_match_check_1:  #174 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #174 (line in Coconut source)
                if _coconut_match_args_len == 1:  #174 (line in Coconut source)
                    _coconut_match_temp_24 = _coconut_match_args[0]  #174 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_24, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_24, _coconut.list) or _coconut.isinstance(_coconut_match_temp_24, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_24, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_24) == 0):  #174 (line in Coconut source)
                        if not _coconut_match_kwargs:  #174 (line in Coconut source)
                            _coconut_match_check_1 = True  #174 (line in Coconut source)
                if _coconut_match_check_1:  #174 (line in Coconut source)
                    if _coconut_match_check_1 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_24, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_24, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_24, _coconut.str_like_types)):  #174 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case(())\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #174 (line in Coconut source)

                    return Null()  #174 (line in Coconut source)

            if not _coconut_match_check_1:  #175 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #175 (line in Coconut source)
                if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #175 (line in Coconut source)
                    _coconut_match_temp_25 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #175 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_25  #175 (line in Coconut source)
                    if not _coconut_match_kwargs:  #175 (line in Coconut source)
                        _coconut_match_check_1 = True  #175 (line in Coconut source)
                if _coconut_match_check_1:  #175 (line in Coconut source)
                    x = _coconut_match_set_name_x  #175 (line in Coconut source)
                    if type(x) in (list, tuple) or (isinstance)(x, _abc.Set):  #177 (line in Coconut source)

                        return Array(list(map(toMustache, x)))  #178 (line in Coconut source)
                    else:  #177 (line in Coconut source)
                        _coconut_match_check_1 = False  #175 (line in Coconut source)

            if not _coconut_match_check_1:  #179 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #179 (line in Coconut source)
                if _coconut_match_args_len == 1:  #179 (line in Coconut source)
                    _coconut_match_temp_26 = _coconut_match_args[0]  #179 (line in Coconut source)
                    if _coconut_isinstance(_coconut_match_temp_26, _Aeson.Object):  #179 (line in Coconut source)
                        _coconut_match_temp_27 = _coconut_match_fields(_coconut_match_temp_26, _Aeson.Object, '_Aeson.Object', 1)  # type: _coconut_matched_fields  #179 (line in Coconut source)
                        if _coconut_match_temp_27 is not None:  #179 (line in Coconut source)
                            _coconut_match_set_name_fields = _coconut_match_temp_27[0]  #179 (line in Coconut source)
                            if not _coconut_match_kwargs:  #179 (line in Coconut source)
                                _coconut_match_check_1 = True  #179 (line in Coconut source)
                        elif not TYPE_CHECKING and _coconut_match_temp_27 is None:  #179 (line in Coconut source)
                            _coconut_match_check_1 = None  #179 (line in Coconut source)
                            _coconut_match_left_out_0 = (_coconut_match_temp_26, _Aeson.Object, '_Aeson.Object', 1, ())  #179 (line in Coconut source)
                if _coconut_match_check_1:  #179 (line in Coconut source)
                    fields = _coconut_match_set_name_fields  #179 (line in Coconut source)

                    try:  #179 (line in Coconut source)
                        _coconut_tre_check_0 = toMustache is _coconut_recursive_func_0  #179 (line in Coconut source)
                    except _coconut.NameError:  #179 (line in Coconut source)
                        _coconut_tre_check_0 = False  #179 (line in Coconut source)
                    if not TYPE_CHECKING and _coconut_tre_check_0:  #179 (line in Coconut source)
                        (_coconut_match_args, _coconut_match_kwargs,) = _coconut_mock_0(fields)  #179 (line in Coconut source)
                        continue  #179 (line in Coconut source)
                    else:  #179 (line in Coconut source)
                        return _coconut_tail_call_of(toMustache)(fields)  #179 (line in Coconut source)


            if not _coconut_match_check_1:  #180 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #180 (line in Coconut source)
                if _coconut_match_args_len == 1:  #180 (line in Coconut source)
                    _coconut_match_temp_28 = _coconut_match_args[0]  #180 (line in Coconut source)
                    if _coconut_isinstance(_coconut_match_temp_28, _Aeson.Array):  #180 (line in Coconut source)
                        _coconut_match_temp_29 = _coconut_match_fields(_coconut_match_temp_28, _Aeson.Array, '_Aeson.Array', 1)  # type: _coconut_matched_fields  #180 (line in Coconut source)
                        if _coconut_match_temp_29 is not None:  #180 (line in Coconut source)
                            _coconut_match_set_name_elements = _coconut_match_temp_29[0]  #180 (line in Coconut source)
                            if not _coconut_match_kwargs:  #180 (line in Coconut source)
                                _coconut_match_check_1 = True  #180 (line in Coconut source)
                        elif not TYPE_CHECKING and _coconut_match_temp_29 is None:  #180 (line in Coconut source)
                            _coconut_match_check_1 = None  #180 (line in Coconut source)
                            _coconut_match_left_out_0 = (_coconut_match_temp_28, _Aeson.Array, '_Aeson.Array', 1, ())  #180 (line in Coconut source)
                if _coconut_match_check_1:  #180 (line in Coconut source)
                    elements = _coconut_match_set_name_elements  #180 (line in Coconut source)

                    return Array(list(map(toMustache, elements)))  #180 (line in Coconut source)

            if not _coconut_match_check_1:  #181 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #181 (line in Coconut source)
                if _coconut_match_args_len == 1:  #181 (line in Coconut source)
                    _coconut_match_temp_30 = _coconut_match_args[0]  #181 (line in Coconut source)
                    if _coconut_isinstance(_coconut_match_temp_30, _Aeson.Number):  #181 (line in Coconut source)
                        _coconut_match_temp_31 = _coconut_match_fields(_coconut_match_temp_30, _Aeson.Number, '_Aeson.Number', 1)  # type: _coconut_matched_fields  #181 (line in Coconut source)
                        if _coconut_match_temp_31 is not None:  #181 (line in Coconut source)
                            _coconut_match_set_name_n = _coconut_match_temp_31[0]  #181 (line in Coconut source)
                            if not _coconut_match_kwargs:  #181 (line in Coconut source)
                                _coconut_match_check_1 = True  #181 (line in Coconut source)
                        elif not TYPE_CHECKING and _coconut_match_temp_31 is None:  #181 (line in Coconut source)
                            _coconut_match_check_1 = None  #181 (line in Coconut source)
                            _coconut_match_left_out_0 = (_coconut_match_temp_30, _Aeson.Number, '_Aeson.Number', 1, ())  #181 (line in Coconut source)
                if _coconut_match_check_1:  #181 (line in Coconut source)
                    n = _coconut_match_set_name_n  #181 (line in Coconut source)

                    return Number(n)  #181 (line in Coconut source)

            if not _coconut_match_check_1:  #182 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #182 (line in Coconut source)
                if _coconut_match_args_len == 1:  #182 (line in Coconut source)
                    _coconut_match_temp_32 = _coconut_match_args[0]  #182 (line in Coconut source)
                    if _coconut_isinstance(_coconut_match_temp_32, _Aeson.String):  #182 (line in Coconut source)
                        _coconut_match_temp_33 = _coconut_match_fields(_coconut_match_temp_32, _Aeson.String, '_Aeson.String', 1)  # type: _coconut_matched_fields  #182 (line in Coconut source)
                        if _coconut_match_temp_33 is not None:  #182 (line in Coconut source)
                            _coconut_match_set_name_text = _coconut_match_temp_33[0]  #182 (line in Coconut source)
                            if not _coconut_match_kwargs:  #182 (line in Coconut source)
                                _coconut_match_check_1 = True  #182 (line in Coconut source)
                        elif not TYPE_CHECKING and _coconut_match_temp_33 is None:  #182 (line in Coconut source)
                            _coconut_match_check_1 = None  #182 (line in Coconut source)
                            _coconut_match_left_out_0 = (_coconut_match_temp_32, _Aeson.String, '_Aeson.String', 1, ())  #182 (line in Coconut source)
                if _coconut_match_check_1:  #182 (line in Coconut source)
                    text = _coconut_match_set_name_text  #182 (line in Coconut source)

                    return String(text)  #182 (line in Coconut source)

            if not _coconut_match_check_1:  #183 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #183 (line in Coconut source)
                if _coconut_match_args_len == 1:  #183 (line in Coconut source)
                    _coconut_match_temp_34 = _coconut_match_args[0]  #183 (line in Coconut source)
                    if _coconut_isinstance(_coconut_match_temp_34, _Aeson.Bool):  #183 (line in Coconut source)
                        _coconut_match_temp_35 = _coconut_match_fields(_coconut_match_temp_34, _Aeson.Bool, '_Aeson.Bool', 1)  # type: _coconut_matched_fields  #183 (line in Coconut source)
                        if _coconut_match_temp_35 is not None:  #183 (line in Coconut source)
                            _coconut_match_set_name_b = _coconut_match_temp_35[0]  #183 (line in Coconut source)
                            if not _coconut_match_kwargs:  #183 (line in Coconut source)
                                _coconut_match_check_1 = True  #183 (line in Coconut source)
                        elif not TYPE_CHECKING and _coconut_match_temp_35 is None:  #183 (line in Coconut source)
                            _coconut_match_check_1 = None  #183 (line in Coconut source)
                            _coconut_match_left_out_0 = (_coconut_match_temp_34, _Aeson.Bool, '_Aeson.Bool', 1, ())  #183 (line in Coconut source)
                if _coconut_match_check_1:  #183 (line in Coconut source)
                    b = _coconut_match_set_name_b  #183 (line in Coconut source)

                    return Bool(b)  #183 (line in Coconut source)

            if not _coconut_match_check_1:  #184 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #184 (line in Coconut source)
                if _coconut_match_args_len == 1:  #184 (line in Coconut source)
                    _coconut_match_temp_36 = _coconut_match_args[0]  #184 (line in Coconut source)
                    if _coconut_isinstance(_coconut_match_temp_36, _Aeson.Null):  #184 (line in Coconut source)
                        _coconut_match_temp_37 = _coconut_match_fields(_coconut_match_temp_36, _Aeson.Null, '_Aeson.Null', 0)  # type: _coconut_matched_fields  #184 (line in Coconut source)
                        if _coconut_match_temp_37 is not None:  #184 (line in Coconut source)
                            if not _coconut_match_kwargs:  #184 (line in Coconut source)
                                _coconut_match_check_1 = True  #184 (line in Coconut source)
                        elif not TYPE_CHECKING and _coconut_match_temp_37 is None:  #184 (line in Coconut source)
                            _coconut_match_check_1 = None  #184 (line in Coconut source)
                            _coconut_match_left_out_0 = (_coconut_match_temp_36, _Aeson.Null, '_Aeson.Null', 0, ())  #184 (line in Coconut source)
                if _coconut_match_check_1:  #184 (line in Coconut source)

                    return Null()  #184 (line in Coconut source)

            if not _coconut_match_check_1:  #185 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #185 (line in Coconut source)
                if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #185 (line in Coconut source)
                    _coconut_match_temp_38 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #185 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_38  #185 (line in Coconut source)
                    if not _coconut_match_kwargs:  #185 (line in Coconut source)
                        _coconut_match_check_1 = True  #185 (line in Coconut source)
                if _coconut_match_check_1:  #185 (line in Coconut source)
                    x = _coconut_match_set_name_x  #185 (line in Coconut source)
                    if callable(x) and not (_coconut.isinstance)(x, tuple):  #185 (line in Coconut source)

                        return Lambda(_lambda(x))  #185 (line in Coconut source)
                    else:  #185 (line in Coconut source)
                        _coconut_match_check_1 = False  #185 (line in Coconut source)

            if not _coconut_match_check_1:  #186 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #186 (line in Coconut source)
                if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #186 (line in Coconut source)
                    _coconut_match_temp_39 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #186 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_39  #186 (line in Coconut source)
                    if not _coconut_match_kwargs:  #186 (line in Coconut source)
                        _coconut_match_check_1 = True  #186 (line in Coconut source)
                if _coconut_match_check_1:  #186 (line in Coconut source)
                    x = _coconut_match_set_name_x  #186 (line in Coconut source)

                    return _coconut_tail_call_of(mFromJSON)(x)  #186 (line in Coconut source)



            if not _coconut_match_check_1:  #154 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def toMustache', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_1 is None and _coconut_match_left_out_0)  #154 (line in Coconut source)
            return None  #154 (line in Coconut source)

    _coconut_recursive_func_0 = toMustache  #154 (line in Coconut source)



def _lambda(func: T.Any) -> _coconut.typing.Callable[[STree], SubM[STree]]:  #189 (line in Coconut source)
    _coconut_where_takes_context_0 = len(_inspect.signature(func).parameters) > 1  #192 (line in Coconut source)


    return lambda body: SubM(lambda ctx, partials: (  #189 (line in Coconut source)
        _run_lambda(func(ctx, body) if _coconut_where_takes_context_0 else func(body), ctx, partials)))  #190 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_lambda)  #189 (line in Coconut source)


def _run_lambda(  #195 (line in Coconut source)
    result: T.Any,  #196 (line in Coconut source)
    ctx: Context,  #197 (line in Coconut source)
    partials: TemplateCache) -> (  #198 (line in Coconut source)
    _coconut.typing.Tuple[STree, _Pieces]):  #199 (line in Coconut source)
    _coconut_where_x_1, _coconut_where_pieces_0 = asSubM(  #201 (line in Coconut source)
        SubM.__pure__(result) if (_coconut.isinstance)(result, (str, list)) else result  #202 (line in Coconut source)
        ).runSubM(ctx, partials)  #203 (line in Coconut source)


    return (_as_tree(_coconut_where_x_1), _coconut_where_pieces_0)  #200 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_run_lambda)  #195 (line in Coconut source)


def _as_tree(x: T.Any) -> STree:  #206 (line in Coconut source)
    return [TextBlock(x),] if (_coconut.isinstance)(x, str) else x  #206 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_as_tree)  #206 (line in Coconut source)


@_coconut_tco  #209 (line in Coconut source)
def mFromJSON(x: T.Any) -> Value:  #209 (line in Coconut source)
    """
    mFromJSON :: ToJSON ι => ι -> Value
    """  #212 (line in Coconut source)
    return _coconut_tail_call_of(toMustache)(_Aeson.toJSON(x))  #213 (line in Coconut source)


#: integralToMustache :: Integral ω => ω -> Value
if not TYPE_CHECKING: _coconut_lazy_annotate_def(mFromJSON)  #209 (line in Coconut source)


integralToMustache = toMustache  #217 (line in Coconut source)


@_coconut_tco  #220 (line in Coconut source)
def object(pairs: T.Any=(), **fields: T.Any) -> Value:  #220 (line in Coconut source)
    """
    object :: [Pair] -> Value
    -- of pairs (from ~>), a mapping, or keyword arguments
    """  #224 (line in Coconut source)
    return _coconut_tail_call_of(toMustache)({**dict(pairs), **fields})  #225 (line in Coconut source)




if not TYPE_CHECKING: _coconut_lazy_annotate_def(object)  #220 (line in Coconut source)


def _coconut_op_U7e_U3e(key: str, x: T.Any) -> (_coconut.typing.Tuple[str, Value]):  #231 (line in Coconut source)
    """
    (~>) :: ToMustache ω => Text -> ω -> Pair
    """  #234 (line in Coconut source)
    return (key, toMustache(x))  #235 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_op_U7e_U3e)  #231 (line in Coconut source)


__all__ = [  #238 (line in Coconut source)
    "DataIdentifier",  #239 (line in Coconut source)
    "Node",  #240 (line in Coconut source)
    "Template",  #241 (line in Coconut source)
    "Value",  #242 (line in Coconut source)
    "Context",  #243 (line in Coconut source)
    "SubM",  #244 (line in Coconut source)
    "asSubM",  #245 (line in Coconut source)
    "askContext",  #246 (line in Coconut source)
    "askPartials",  #247 (line in Coconut source)
    "toMustache",  #248 (line in Coconut source)
    "mFromJSON",  #249 (line in Coconut source)
    "integralToMustache",  #250 (line in Coconut source)
    "object", "_coconut_op_U7e_U3e",  #251 (line in Coconut source)
    "Key",  #253 (line in Coconut source)
    "STree",  #254 (line in Coconut source)
    "TemplateCache",  #255 (line in Coconut source)
    "NamedData",  #256 (line in Coconut source)
    "Implicit",  #257 (line in Coconut source)
    "TextBlock",  #258 (line in Coconut source)
    "Section",  #259 (line in Coconut source)
    "InvertedSection",  #260 (line in Coconut source)
    "Variable",  #261 (line in Coconut source)
    "Partial",  #262 (line in Coconut source)
    "Object",  #263 (line in Coconut source)
    "Array",  #264 (line in Coconut source)
    "Number",  #265 (line in Coconut source)
    "String",  #266 (line in Coconut source)
    "Lambda",  #267 (line in Coconut source)
    "Bool",  #268 (line in Coconut source)
    "Null"]  #269 (line in Coconut source)
