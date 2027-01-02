#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xdc8e148a

# Compiled with Coconut version 3.4.0-post_dev144
# This file was compiled from ../../../../prelude-source/Data/Aeson/Encode/Pretty.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Data.Aeson.Encode.Pretty: JSON for people to read (the aeson-pretty package).

    encodePretty({"a": [1, 2]}) == (
        b'{\\n    "a": [\\n        1,\\n        2\\n    ]\\n}'
    )
    tidy = defConfig._replace(confIndent=Tab(), confCompare=keyOrder(["name", "age"]))
    encodePretty_(tidy, {"age": 5, "name": "Al"}) == b'{\\n\\t"name": "Al",\\n\\t"age": 5\\n}'
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev144', '39', True)
    _coconut_cached__coconut__ = _coconut_sys.modules.get('__coconut__')
    _coconut_file_dir = _coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.abspath(__file__)))))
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
            _coconut_module_name = ".".join((__name__ if "__path__" in globals() else __name__.rpartition(".")[0]).split(".")[:-3])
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



if TYPE_CHECKING:  #11 (line in Coconut source)
    import typing as T  #11 (line in Coconut source)
else:  #11 (line in Coconut source)
    try:  #11 (line in Coconut source)
        T = _coconut.typing  #11 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #11 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #11 (line in Coconut source)
from functools import cmp_to_key  #12 (line in Coconut source)

from prelude.base.classes import mempty  #14 (line in Coconut source)
from prelude.base.enum import fromEnum  #15 (line in Coconut source)
from prelude.base.types import compare  #16 (line in Coconut source)
from prelude.base.types import nothing  #16 (line in Coconut source)
from prelude.base.types import Ordering  #16 (line in Coconut source)
from prelude.Data.Aeson import Array  #17 (line in Coconut source)
from prelude.Data.Aeson import Number  #17 (line in Coconut source)
from prelude.Data.Aeson import Object  #17 (line in Coconut source)
from prelude.Data.Aeson import toJSON  #17 (line in Coconut source)
from prelude.Data.Aeson import Value  #17 (line in Coconut source)
from prelude.Data.Aeson.Text import encodeToLazyText  #18 (line in Coconut source)
from prelude.Data.Scientific import formatScientific  #19 (line in Coconut source)
from prelude.Data.Scientific import fromFloatDigits  #19 (line in Coconut source)
from prelude.Data.Scientific import Scientific as _Scientific  #20 (line in Coconut source)
from prelude.Data.Text.Lazy.Builder import Builder  #21 (line in Coconut source)
from prelude.Data.Text.Lazy.Builder import fromText  #21 (line in Coconut source)
from prelude.Data.Text.Lazy.Builder.RealFloat import Exponent  #22 (line in Coconut source)
from prelude.Data.Text.Lazy.Builder.RealFloat import Fixed  #22 (line in Coconut source)


class _coconut_union_Indent(_coconut.union_base):  #25 (line in Coconut source)
    """
    data Indent = Spaces Int | Tab
    -- what each level is indented by. Spaces(0) leaves out all of the spaces and newlines
    """  #29 (line in Coconut source)
    __slots__ = ()  #25 (line in Coconut source)
    if TYPE_CHECKING:  #25 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[Spaces], _coconut.typing.Type[Tab]], ...]]'  #25 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_Indent]]'  #25 (line in Coconut source)
    else:  #25 (line in Coconut source)
        _coconut_union_variants = ('Spaces', 'Tab')  #25 (line in Coconut source)
if not TYPE_CHECKING: _coconut_union_Indent = _coconut.class_named(_coconut_py_str('Indent'))(_coconut_union_Indent)  #25 (line in Coconut source)
class Spaces(_coconut_union_Indent, _coconut.NamedTuple("Spaces", [("spaces", 'int')]), _coconut.union_variant):  #30 (line in Coconut source)
    __slots__ = ()  #30 (line in Coconut source)
    _coconut_is_data = True  #30 (line in Coconut source)
    __match_args__ = ('spaces',)  #30 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #30 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #30 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #30 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #30 (line in Coconut source)
    def __eq__(self, other):  #30 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #30 (line in Coconut source)
    def __hash__(self):  #30 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #30 (line in Coconut source)
    if not TYPE_CHECKING:  #30 (line in Coconut source)
        spaces: int  #30 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #30 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #30 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #30 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #30 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #30 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (spaces,) = _coconut.data_field_getters(1)  #30 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #30 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('spaces',))  #30 (line in Coconut source)
class Tab(_coconut_union_Indent, _coconut.collections.namedtuple("Tab", ()), _coconut.union_variant):  #31 (line in Coconut source)
    __slots__ = ()  #31 (line in Coconut source)
    _coconut_is_data = True  #31 (line in Coconut source)
    __match_args__ = ()  #31 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #31 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #31 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #31 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #31 (line in Coconut source)
    def __eq__(self, other):  #31 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #31 (line in Coconut source)
    def __hash__(self):  #31 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #31 (line in Coconut source)
    if not TYPE_CHECKING:  #31 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #31 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #31 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #31 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #31 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #31 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #31 (line in Coconut source)



if TYPE_CHECKING:  #25 (line in Coconut source)
    Indent: _coconut.typing.TypeAlias = Spaces | Tab  #25 (line in Coconut source)
else:  #25 (line in Coconut source)
    _coconut_union_Indent.__union_variants__ = (Spaces, Tab)  #25 (line in Coconut source)
    _coconut_union_Indent.__union__ = _coconut_union_Indent  #25 (line in Coconut source)
    Indent = _coconut_union_Indent  #25 (line in Coconut source)

class _coconut_union_NumberFormat(_coconut.union_base):  #34 (line in Coconut source)
    """
    data NumberFormat = Generic | Scientific | Decimal | Custom (Scientific -> Builder)
    -- as encode writes them (except that those above 1e19 are in scientific notation),
    -- all in scientific notation, none, or by a function to a str or a Builder
    """  #39 (line in Coconut source)
    __slots__ = ()  #34 (line in Coconut source)
    if TYPE_CHECKING:  #34 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[Generic], _coconut.typing.Type[Scientific], _coconut.typing.Type[Decimal], _coconut.typing.Type[Custom]], ...]]'  #34 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_NumberFormat]]'  #34 (line in Coconut source)
    else:  #34 (line in Coconut source)
        _coconut_union_variants = ('Generic', 'Scientific', 'Decimal', 'Custom')  #34 (line in Coconut source)
if not TYPE_CHECKING: _coconut_union_NumberFormat = _coconut.class_named(_coconut_py_str('NumberFormat'))(_coconut_union_NumberFormat)  #34 (line in Coconut source)
class Generic(_coconut_union_NumberFormat, _coconut.collections.namedtuple("Generic", ()), _coconut.union_variant):  #40 (line in Coconut source)
    __slots__ = ()  #40 (line in Coconut source)
    _coconut_is_data = True  #40 (line in Coconut source)
    __match_args__ = ()  #40 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #40 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #40 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #40 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #40 (line in Coconut source)
    def __eq__(self, other):  #40 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #40 (line in Coconut source)
    def __hash__(self):  #40 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #40 (line in Coconut source)
    if not TYPE_CHECKING:  #40 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #40 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #40 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #40 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #40 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #40 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #40 (line in Coconut source)

class Scientific(_coconut_union_NumberFormat, _coconut.collections.namedtuple("Scientific", ()), _coconut.union_variant):  #41 (line in Coconut source)
    __slots__ = ()  #41 (line in Coconut source)
    _coconut_is_data = True  #41 (line in Coconut source)
    __match_args__ = ()  #41 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #41 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #41 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #41 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #41 (line in Coconut source)
    def __eq__(self, other):  #41 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #41 (line in Coconut source)
    def __hash__(self):  #41 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #41 (line in Coconut source)
    if not TYPE_CHECKING:  #41 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #41 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #41 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #41 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #41 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #41 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #41 (line in Coconut source)

class Decimal(_coconut_union_NumberFormat, _coconut.collections.namedtuple("Decimal", ()), _coconut.union_variant):  #42 (line in Coconut source)
    __slots__ = ()  #42 (line in Coconut source)
    _coconut_is_data = True  #42 (line in Coconut source)
    __match_args__ = ()  #42 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #42 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #42 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #42 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #42 (line in Coconut source)
    def __eq__(self, other):  #42 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #42 (line in Coconut source)
    def __hash__(self):  #42 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #42 (line in Coconut source)
    if not TYPE_CHECKING:  #42 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #42 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #42 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #42 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #42 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #42 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #42 (line in Coconut source)

class Custom(_coconut_union_NumberFormat, _coconut.NamedTuple("Custom", [("format", '_coconut.typing.Callable[[T.Any], _coconut.typing.Union[str, Builder]]')]), _coconut.union_variant):  #43 (line in Coconut source)
    __slots__ = ()  #43 (line in Coconut source)
    _coconut_is_data = True  #43 (line in Coconut source)
    __match_args__ = ('format',)  #43 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #43 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #43 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #43 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #43 (line in Coconut source)
    def __eq__(self, other):  #43 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #43 (line in Coconut source)
    def __hash__(self):  #43 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #43 (line in Coconut source)
    if not TYPE_CHECKING:  #43 (line in Coconut source)
        format: _coconut.typing.Callable[[T.Any], _coconut.typing.Union[str, Builder]]  #43 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #43 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #43 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #43 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #43 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #43 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (format,) = _coconut.data_field_getters(1)  #43 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #43 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('format',))  #43 (line in Coconut source)


if TYPE_CHECKING:  #34 (line in Coconut source)
    NumberFormat: _coconut.typing.TypeAlias = Generic | Scientific | Decimal | Custom  #34 (line in Coconut source)
else:  #34 (line in Coconut source)
    _coconut_union_NumberFormat.__union_variants__ = (Generic, Scientific, Decimal, Custom)  #34 (line in Coconut source)
    _coconut_union_NumberFormat.__union__ = _coconut_union_NumberFormat  #34 (line in Coconut source)
    NumberFormat = _coconut_union_NumberFormat  #34 (line in Coconut source)

class Config(_coconut.NamedTuple("Config", [("confIndent", 'Indent'), ("confCompare", 'T.Any'), ("confNumFormat", 'NumberFormat'), ("confTrailingNewline", 'bool')])):  #46 (line in Coconut source)
    """
    data Config = Config
      {confIndent :: Indent, confCompare :: Text -> Text -> Ordering,
       confNumFormat :: NumberFormat, confTrailingNewline :: Bool}
    -- confCompare orders an object's keys, unless it's mempty
    """  #57 (line in Coconut source)
    __slots__ = ()  #46 (line in Coconut source)
    _coconut_is_data = True  #46 (line in Coconut source)
    __match_args__ = ('confIndent', 'confCompare', 'confNumFormat', 'confTrailingNewline')  #46 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #46 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #46 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #46 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #46 (line in Coconut source)
    def __eq__(self, other):  #46 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #46 (line in Coconut source)
    def __hash__(self):  #46 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #46 (line in Coconut source)
    if not TYPE_CHECKING:  #46 (line in Coconut source)
        confIndent: Indent  #46 (line in Coconut source)
        confCompare: T.Any  #46 (line in Coconut source)
        confNumFormat: NumberFormat  #46 (line in Coconut source)
        confTrailingNewline: bool  #46 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #46 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #46 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #46 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #46 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #46 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (confIndent, confCompare, confNumFormat, confTrailingNewline,) = _coconut.data_field_getters(4)  #46 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #46 (line in Coconut source)
    __record_syntax__ = True  #58 (line in Coconut source)


    #: defConfig :: Config
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('confIndent', 'confCompare', 'confNumFormat', 'confTrailingNewline'))  #58 (line in Coconut source)

defConfig = Config(  #62 (line in Coconut source)
    confIndent=Spaces(4),  #63 (line in Coconut source)
    confCompare=mempty,  #64 (line in Coconut source)
    confNumFormat=Generic(),  #65 (line in Coconut source)
    confTrailingNewline=False)  #66 (line in Coconut source)


def keyOrder(keys: T.List[str]) -> _coconut.typing.Callable[[str, str], Ordering]:  #70 (line in Coconut source)
    """
    keyOrder :: [Text] -> Text -> Text -> Ordering
    -- the order of the keys in a list, with all others after them, as they were
    """  #74 (line in Coconut source)
    @_coconut_tco  #75 (line in Coconut source)
    def _coconut_where_place_0(key: str) -> int:  #75 (line in Coconut source)
        if key in keys:  #76 (line in Coconut source)
            return _coconut_tail_call_of(keys.index)(key)  #76 (line in Coconut source)
        return len(keys)  #76 (line in Coconut source)


    if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_where_place_0, None, lambda: {"str": lambda: str, "int": lambda: int})  #76 (line in Coconut source)


    return lambda a, b: compare(_coconut_where_place_0(a), _coconut_where_place_0(b))  #75 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(keyOrder)  #70 (line in Coconut source)


@_coconut_tco  #79 (line in Coconut source)
def _exact(n: _coconut.typing.Union[int, float, _Scientific]) -> _Scientific:  #79 (line in Coconut source)
    _coconut_case_match_to_0 = n  #79 (line in Coconut source)
    _coconut_case_match_check_0 = False  # type: _coconut.bool  #80 (line in Coconut source)
    if TYPE_CHECKING:  #80 (line in Coconut source)
        _coconut_case_match_to_0_orig = _coconut_case_match_to_0  #80 (line in Coconut source)
    if (_coconut.isinstance(_coconut_case_match_to_0, int)) and ((int is _coconut.int or _coconut_match_fields(_coconut_case_match_to_0, int, 'int', 0) is not None)):  #80 (line in Coconut source)
        _coconut_case_match_check_0 = True  #80 (line in Coconut source)
    if _coconut_case_match_check_0 is True:  #80 (line in Coconut source)
        if TYPE_CHECKING:  #80 (line in Coconut source)
            assert _coconut.isinstance(n, int)  #80 (line in Coconut source)
        return _coconut_tail_call_of(_Scientific)(n, 0)  #80 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #81 (line in Coconut source)
        if TYPE_CHECKING:  #81 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #81 (line in Coconut source)
            assert not _coconut.isinstance(n, int)  #81 (line in Coconut source)
        if (_coconut.isinstance(_coconut_case_match_to_0, float)) and ((float is _coconut.float or _coconut_match_fields(_coconut_case_match_to_0, float, 'float', 0) is not None)):  #81 (line in Coconut source)
            _coconut_case_match_check_0 = True  #81 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #81 (line in Coconut source)
            if TYPE_CHECKING:  #81 (line in Coconut source)
                assert _coconut.isinstance(n, float)  #81 (line in Coconut source)
            return _coconut_tail_call_of(fromFloatDigits)(n)  #81 (line in Coconut source)
    if TYPE_CHECKING:  #82 (line in Coconut source)
        assert not _coconut.isinstance(n, float)  #82 (line in Coconut source)
    return n  #82 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_exact)  #79 (line in Coconut source)


@_coconut_tco  #85 (line in Coconut source)
def _number(style: NumberFormat, n: T.Any) -> str:  #85 (line in Coconut source)
    _coconut_case_match_to_1 = style  #85 (line in Coconut source)
    _coconut_case_match_check_1 = False  # type: _coconut.bool  #86 (line in Coconut source)
    if TYPE_CHECKING:  #86 (line in Coconut source)
        _coconut_case_match_to_1_orig = _coconut_case_match_to_1  #86 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_1, Generic):  #86 (line in Coconut source)
        _coconut_match_temp_0 = _coconut_case_match_to_1 if _coconut_type(_coconut_case_match_to_1) is Generic and _coconut.len(_coconut_case_match_to_1) == 0 else _coconut_match_data_fields(_coconut_case_match_to_1, Generic, 'Generic', 0)  #86 (line in Coconut source)
        if _coconut_match_temp_0 is not None:  #86 (line in Coconut source)
            _coconut_case_match_check_1 = True  #86 (line in Coconut source)
    if _coconut_case_match_check_1 and not (abs(n) <= 10**19):  #86 (line in Coconut source)
        _coconut_case_match_check_1 = False  #86 (line in Coconut source)

    if _coconut_case_match_check_1 is True:  #86 (line in Coconut source)
        if TYPE_CHECKING:  #86 (line in Coconut source)
            assert abs(n) <= 10**19  #86 (line in Coconut source)
        return _coconut_tail_call_of(encodeToLazyText)(Number(n))  #86 (line in Coconut source)
    if _coconut_case_match_check_1 is False:  #87 (line in Coconut source)
        if TYPE_CHECKING:  #87 (line in Coconut source)
            _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #87 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_1, Decimal):  #87 (line in Coconut source)
            _coconut_match_temp_1 = _coconut_case_match_to_1 if _coconut_type(_coconut_case_match_to_1) is Decimal and _coconut.len(_coconut_case_match_to_1) == 0 else _coconut_match_data_fields(_coconut_case_match_to_1, Decimal, 'Decimal', 0)  #87 (line in Coconut source)
            if _coconut_match_temp_1 is not None:  #87 (line in Coconut source)
                _coconut_case_match_check_1 = True  #87 (line in Coconut source)
        if _coconut_case_match_check_1 is True:  #87 (line in Coconut source)
            return _coconut_tail_call_of(formatScientific)(Fixed(), nothing, _exact(n))  #87 (line in Coconut source)
    if _coconut_case_match_check_1 is False:  #88 (line in Coconut source)
        if TYPE_CHECKING:  #88 (line in Coconut source)
            _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #88 (line in Coconut source)
            _coconut_match_set_name_write = _coconut.unmatched  #88 (line in Coconut source)
            write = _coconut.unmatched  #88 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_1, Custom):  #88 (line in Coconut source)
            _coconut_match_temp_2 = _coconut_case_match_to_1 if _coconut_type(_coconut_case_match_to_1) is Custom and _coconut.len(_coconut_case_match_to_1) == 1 else _coconut_match_data_fields(_coconut_case_match_to_1, Custom, 'Custom', 1)  #88 (line in Coconut source)
            if _coconut_match_temp_2 is not None:  #88 (line in Coconut source)
                _coconut_match_set_name_write = _coconut_match_temp_2[0]  #88 (line in Coconut source)
                _coconut_case_match_check_1 = True  #88 (line in Coconut source)
        if _coconut_case_match_check_1:  #88 (line in Coconut source)
            write = _coconut_match_set_name_write  #88 (line in Coconut source)
        if _coconut_case_match_check_1 is True:  #88 (line in Coconut source)
            return str(write(n))  #88 (line in Coconut source)
    return _coconut_tail_call_of(formatScientific)(Exponent(), nothing, _exact(n))  #89 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_number)  #85 (line in Coconut source)


if TYPE_CHECKING:  #92 (line in Coconut source)
    @_coconut_tco  #92 (line in Coconut source)
    def _pretty(conf: Config, margin: str, v: Value) -> str:  #92 (line in Coconut source)
        """A value's text, where each new line starts with margin."""  #92 (line in Coconut source)

        _coconut_case_fields_0 = _coconut_match_fields(None, Number, 'Number', 1)  # type: _coconut_matched_fields  #95 (line in Coconut source)
        _coconut_case_fields_1 = _coconut_match_fields(None, Array, 'Array', 1)  # type: _coconut_matched_fields  #96 (line in Coconut source)
        _coconut_case_fields_2 = _coconut_match_fields(None, Object, 'Object', 1)  # type: _coconut_matched_fields  #99 (line in Coconut source)
        if _coconut.isinstance(v, Number):  #95 (line in Coconut source)
            n = _coconut.data_fields_tuple(_coconut.fields_of(Number)(v))[0]  #95 (line in Coconut source)
            return _number(conf.confNumFormat, n)  #95 (line in Coconut source)
        if _coconut.isinstance(v, Array):  #96 (line in Coconut source)
            elems = _coconut.data_fields_tuple(_coconut.fields_of(Array)(v))[0]  #96 (line in Coconut source)
            if elems:  #96 (line in Coconut source)
                _coconut_where_inner_0 = margin + _step(conf)  #98 (line in Coconut source)
                return _bracketed(conf, margin, "[]", [_pretty(conf, _coconut_where_inner_0, v) for v in elems])  #97 (line in Coconut source)

        if _coconut.isinstance(v, Object):  #99 (line in Coconut source)
            items = _coconut_sentinel  #99 (line in Coconut source)
            if items:  #99 (line in Coconut source)
                _coconut_where_inner_1 = margin + _step(conf)  #109 (line in Coconut source)
                _coconut_where_colon_0 = ": " if _step(conf) else ":"  #110 (line in Coconut source)
                return _bracketed(  #100 (line in Coconut source)
                    conf,  #101 (line in Coconut source)
                    margin,  #102 (line in Coconut source)
                    "{}", [  #103 (line in Coconut source)
                        encodeToLazyText(k) + _coconut_where_colon_0 + _pretty(conf, _coconut_where_inner_1, items[k])  #105 (line in Coconut source)
                        for k in _sorted(conf, list(items))])  #106 (line in Coconut source)

        _coconut_case_v_0 = _coconut_sentinel  #111 (line in Coconut source)
        return encodeToLazyText(_coconut_case_v_0)  #111 (line in Coconut source)


else:  #92 (line in Coconut source)
    @_coconut_tco  #92 (line in Coconut source)
    @_coconut_match_params('0 conf, margin, v', {"conf": 'Config', "margin": 'str', "v": 'Value', "return": 'str'})  #92 (line in Coconut source)
    def _pretty(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #92 (line in Coconut source)
        """A value's text, where each new line starts with margin."""  #92 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #92 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #92 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #92 (line in Coconut source)
        if not _coconut_match_check_0:  #95 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("conf" not in _coconut_match_kwargs):  #95 (line in Coconut source)
                _coconut_match_set_name_conf = _coconut_match_args[0]  #95 (line in Coconut source)
                _coconut_match_temp_3 = _coconut_match_args[2]  #95 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_3, Number if TYPE_CHECKING or _coconut_type(Number) is _coconut_type else _coconut_checkable(Number)):  #95 (line in Coconut source)
                    _coconut_match_temp_4 = _coconut_match_fields(_coconut_match_temp_3, Number, 'Number', 1)  # type: _coconut_matched_fields  #95 (line in Coconut source)
                    if _coconut_match_temp_4 is not None:  #95 (line in Coconut source)
                        _coconut_match_set_name_n = _coconut_match_temp_4[0]  #95 (line in Coconut source)
                        if not _coconut_match_kwargs:  #95 (line in Coconut source)
                            _coconut_match_check_0 = True  #95 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_4 is None:  #95 (line in Coconut source)
                        _coconut_match_check_0 = None  #95 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_3, Number, 'Number', 1, ())  #95 (line in Coconut source)
            if _coconut_match_check_0:  #95 (line in Coconut source)
                conf = _coconut_match_set_name_conf  #95 (line in Coconut source)
                n = _coconut_match_set_name_n  #95 (line in Coconut source)

                return _coconut_tail_call_of(_number)(conf.confNumFormat, n)  #95 (line in Coconut source)

        if not _coconut_match_check_0:  #96 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("conf" not in _coconut_match_kwargs) and ("margin" not in _coconut_match_kwargs):  #96 (line in Coconut source)
                _coconut_match_set_name_conf = _coconut_match_args[0]  #96 (line in Coconut source)
                _coconut_match_set_name_margin = _coconut_match_args[1]  #96 (line in Coconut source)
                _coconut_match_temp_5 = _coconut_match_args[2]  #96 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_5, Array if TYPE_CHECKING or _coconut_type(Array) is _coconut_type else _coconut_checkable(Array)):  #96 (line in Coconut source)
                    _coconut_match_temp_6 = _coconut_match_fields(_coconut_match_temp_5, Array, 'Array', 1)  # type: _coconut_matched_fields  #96 (line in Coconut source)
                    if _coconut_match_temp_6 is not None:  #96 (line in Coconut source)
                        _coconut_match_set_name_elems = _coconut_match_temp_6[0]  #96 (line in Coconut source)
                        if not _coconut_match_kwargs:  #96 (line in Coconut source)
                            _coconut_match_check_0 = True  #96 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_6 is None:  #96 (line in Coconut source)
                        _coconut_match_check_0 = None  #96 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_5, Array, 'Array', 1, ())  #96 (line in Coconut source)
            if _coconut_match_check_0:  #96 (line in Coconut source)
                conf = _coconut_match_set_name_conf  #96 (line in Coconut source)
                margin = _coconut_match_set_name_margin  #96 (line in Coconut source)
                elems = _coconut_match_set_name_elems  #96 (line in Coconut source)
                if elems:  #96 (line in Coconut source)

                    _coconut_where_inner_0 = margin + _step(conf)  #98 (line in Coconut source)
                    return _coconut_tail_call_of(_bracketed)(conf, margin, "[]", [_pretty(conf, _coconut_where_inner_0, v) for v in elems])  #97 (line in Coconut source)

                else:  #96 (line in Coconut source)
                    _coconut_match_check_0 = False  #96 (line in Coconut source)

        if not _coconut_match_check_0:  #99 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("conf" not in _coconut_match_kwargs) and ("margin" not in _coconut_match_kwargs):  #99 (line in Coconut source)
                _coconut_match_set_name_conf = _coconut_match_args[0]  #99 (line in Coconut source)
                _coconut_match_set_name_margin = _coconut_match_args[1]  #99 (line in Coconut source)
                _coconut_match_temp_7 = _coconut_match_args[2]  #99 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_7, Object if TYPE_CHECKING or _coconut_type(Object) is _coconut_type else _coconut_checkable(Object)):  #99 (line in Coconut source)
                    _coconut_match_temp_8 = _coconut_match_fields(_coconut_match_temp_7, Object, 'Object', 1)  # type: _coconut_matched_fields  #99 (line in Coconut source)
                    if _coconut_match_temp_8 is not None:  #99 (line in Coconut source)
                        _coconut_match_set_name_items = _coconut_match_temp_8[0]  #99 (line in Coconut source)
                        if not _coconut_match_kwargs:  #99 (line in Coconut source)
                            _coconut_match_check_0 = True  #99 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_8 is None:  #99 (line in Coconut source)
                        _coconut_match_check_0 = None  #99 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_7, Object, 'Object', 1, ())  #99 (line in Coconut source)
            if _coconut_match_check_0:  #99 (line in Coconut source)
                conf = _coconut_match_set_name_conf  #99 (line in Coconut source)
                margin = _coconut_match_set_name_margin  #99 (line in Coconut source)
                items = _coconut_match_set_name_items  #99 (line in Coconut source)
                if items:  #99 (line in Coconut source)

                    _coconut_where_inner_1 = margin + _step(conf)  #109 (line in Coconut source)
                    _coconut_where_colon_0 = ": " if _step(conf) else ":"  #110 (line in Coconut source)
                    return _coconut_tail_call_of(_bracketed)(  #100 (line in Coconut source)
                        conf,  #101 (line in Coconut source)
                        margin,  #102 (line in Coconut source)
                        "{}", [  #103 (line in Coconut source)
                            encodeToLazyText(k) + _coconut_where_colon_0 + _pretty(conf, _coconut_where_inner_1, items[k])  #105 (line in Coconut source)
                            for k in _sorted(conf, list(items))])  #106 (line in Coconut source)

                else:  #99 (line in Coconut source)
                    _coconut_match_check_0 = False  #99 (line in Coconut source)

        if not _coconut_match_check_0:  #111 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 2) != ("v" in _coconut_match_kwargs)):  #111 (line in Coconut source)
                _coconut_match_temp_9 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("v")  #111 (line in Coconut source)
                _coconut_match_set_name_v = _coconut_match_temp_9  #111 (line in Coconut source)
                if not _coconut_match_kwargs:  #111 (line in Coconut source)
                    _coconut_match_check_0 = True  #111 (line in Coconut source)
            if _coconut_match_check_0:  #111 (line in Coconut source)
                v = _coconut_match_set_name_v  #111 (line in Coconut source)

                return _coconut_tail_call_of(encodeToLazyText)(v)  #111 (line in Coconut source)



        if not _coconut_match_check_0:  #92 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _pretty', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_0 is None and _coconut_match_left_out_0)  #92 (line in Coconut source)




def _step(conf: Config) -> str:  #114 (line in Coconut source)
    _coconut_case_match_to_2 = conf.confIndent  #114 (line in Coconut source)
    _coconut_case_match_check_2 = False  # type: _coconut.bool  #115 (line in Coconut source)
    if TYPE_CHECKING:  #115 (line in Coconut source)
        _coconut_case_match_to_2_orig = _coconut_case_match_to_2  #115 (line in Coconut source)
        _coconut_match_set_name_n = _coconut.unmatched  #115 (line in Coconut source)
        n = _coconut.unmatched  #115 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_2, Spaces):  #115 (line in Coconut source)
        _coconut_match_temp_10 = _coconut_case_match_to_2 if _coconut_type(_coconut_case_match_to_2) is Spaces and _coconut.len(_coconut_case_match_to_2) == 1 else _coconut_match_data_fields(_coconut_case_match_to_2, Spaces, 'Spaces', 1)  #115 (line in Coconut source)
        if _coconut_match_temp_10 is not None:  #115 (line in Coconut source)
            _coconut_match_set_name_n = _coconut_match_temp_10[0]  #115 (line in Coconut source)
            _coconut_case_match_check_2 = True  #115 (line in Coconut source)
    if _coconut_case_match_check_2:  #115 (line in Coconut source)
        n = _coconut_match_set_name_n  #115 (line in Coconut source)
    if _coconut_case_match_check_2 is True:  #115 (line in Coconut source)
        return " " * n  #115 (line in Coconut source)
    if _coconut_case_match_check_2 is False:  #116 (line in Coconut source)
        if TYPE_CHECKING:  #116 (line in Coconut source)
            _coconut_case_match_to_2 = _coconut_case_match_to_2_orig  #116 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_2, Tab):  #116 (line in Coconut source)
            _coconut_match_temp_11 = _coconut_case_match_to_2 if _coconut_type(_coconut_case_match_to_2) is Tab and _coconut.len(_coconut_case_match_to_2) == 0 else _coconut_match_data_fields(_coconut_case_match_to_2, Tab, 'Tab', 0)  #116 (line in Coconut source)
            if _coconut_match_temp_11 is not None:  #116 (line in Coconut source)
                _coconut_case_match_check_2 = True  #116 (line in Coconut source)
        if _coconut_case_match_check_2 is True:  #116 (line in Coconut source)
            return "\t"  #116 (line in Coconut source)


    if _coconut_case_match_check_2 is False:  #114 (line in Coconut source)
        if TYPE_CHECKING:  #114 (line in Coconut source)
            _coconut_case_match_to_2 = _coconut_case_match_to_2_orig  #114 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_2, Spaces) or _coconut.isinstance(_coconut_case_match_to_2, Tab):  #114 (line in Coconut source)
                _coconut.match_already_handled()  #114 (line in Coconut source)
            else:  #114 (line in Coconut source)
                _coconut.match_must_be_total(_coconut_case_match_to_2)  #114 (line in Coconut source)
                _coconut.match_unhandled(_coconut_case_match_to_2)  #114 (line in Coconut source)

    raise _coconut_MatchError('def _step(conf: Config) -> str = match conf.confIndent:', _coconut_case_match_to_2)  #114 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_step)  #114 (line in Coconut source)


def _sorted(conf: Config, keys: T.List[str]) -> T.List[str]:  #119 (line in Coconut source)
    return keys if conf.confCompare is mempty else (  #120 (line in Coconut source)
        sorted(keys, key=cmp_to_key(lambda a, b: _sign(conf.confCompare(a, b)))))  #121 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_sorted)  #119 (line in Coconut source)


def _sign(ordering: Ordering) -> int:  #125 (line in Coconut source)
    return fromEnum(ordering) - 1  #125 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_sign)  #125 (line in Coconut source)


def _bracketed(conf: Config, margin: str, brackets: str, items: T.List[str]) -> str:  #128 (line in Coconut source)
    _coconut_where_newline_0 = "\n" + margin if _step(conf) else ""  #130 (line in Coconut source)
    _coconut_where_inner_2 = _coconut_where_newline_0 + _step(conf)  #131 (line in Coconut source)


    return brackets[0] + _coconut_where_inner_2 + f",{_coconut_where_inner_2}".join(items) + _coconut_where_newline_0 + brackets[1]  #129 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_bracketed)  #128 (line in Coconut source)


def _to_text(conf: Config, x: T.Any) -> str:  #134 (line in Coconut source)
    return _pretty(conf, "", toJSON(x)) + ("\n" if conf.confTrailingNewline else "")  #135 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_to_text)  #134 (line in Coconut source)


@_coconut_tco  #138 (line in Coconut source)
def encodePretty_(conf: Config, x: T.Any) -> bytes:  #138 (line in Coconut source)
    """
    encodePretty' :: ToJSON a => Config -> a -> ByteString
    """  #141 (line in Coconut source)
    return _coconut_tail_call_of(_to_text(conf, x).encode)("utf-8")  #142 (line in Coconut source)


#: encodePretty :: ToJSON a => a -> ByteString -- with defConfig
if not TYPE_CHECKING: _coconut_lazy_annotate_def(encodePretty_)  #138 (line in Coconut source)


encodePretty = _coconut_partial(encodePretty_, defConfig)  #146 (line in Coconut source)


@_coconut_tco  #149 (line in Coconut source)
def encodePrettyToTextBuilder_(conf: Config, x: T.Any) -> Builder:  #149 (line in Coconut source)
    """
    encodePrettyToTextBuilder' :: ToJSON a => Config -> a -> Builder
    """  #152 (line in Coconut source)
    return _coconut_tail_call_of(fromText)(_to_text(conf, x))  #153 (line in Coconut source)


#: encodePrettyToTextBuilder :: ToJSON a => a -> Builder
if not TYPE_CHECKING: _coconut_lazy_annotate_def(encodePrettyToTextBuilder_)  #149 (line in Coconut source)


encodePrettyToTextBuilder = _coconut_partial(encodePrettyToTextBuilder_, defConfig)  #157 (line in Coconut source)


__all__ = [  #160 (line in Coconut source)
    "encodePretty",  #161 (line in Coconut source)
    "encodePretty_",  #162 (line in Coconut source)
    "encodePrettyToTextBuilder",  #163 (line in Coconut source)
    "encodePrettyToTextBuilder_",  #164 (line in Coconut source)
    "Config",  #165 (line in Coconut source)
    "defConfig",  #166 (line in Coconut source)
    "Indent",  #167 (line in Coconut source)
    "Spaces",  #168 (line in Coconut source)
    "Tab",  #169 (line in Coconut source)
    "NumberFormat",  #170 (line in Coconut source)
    "Generic",  #171 (line in Coconut source)
    "Scientific",  #172 (line in Coconut source)
    "Decimal", "Custom", "keyOrder", "mempty", "compare"]  #173 (line in Coconut source)
