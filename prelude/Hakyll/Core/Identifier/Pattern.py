#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xff76bff5

# Compiled with Coconut version 3.4.0-post_dev144
# This file was compiled from ../../../../prelude-source/Hakyll/Core/Identifier/Pattern.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Hakyll.Core.Identifier.Pattern (the hakyll package): which identifiers a rule
is for.

    match_("posts/*.md", ...)
    match_("posts/**" .&&. complement("posts/drafts/**"), ...)

In a glob, * is anything but a /, and ** is anything. Anything here that takes
a Pattern also takes a str, for a glob. Patterns also have &, |, and ~, which
do what .&&., .||., and complement do.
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



import re as _re  #13 (line in Coconut source)
if TYPE_CHECKING:  #14 (line in Coconut source)
    import typing as T  #14 (line in Coconut source)
else:  #14 (line in Coconut source)
    try:  #14 (line in Coconut source)
        T = _coconut.typing  #14 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #14 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #14 (line in Coconut source)

from prelude.base.types import error  #16 (line in Coconut source)
from prelude.base.types import Just  #16 (line in Coconut source)
from prelude.base.types import Maybe  #16 (line in Coconut source)
from prelude.base.types import Nothing  #16 (line in Coconut source)
from prelude.Data.Set import Set  #17 (line in Coconut source)
from prelude.Hakyll.Core.Identifier import asIdentifier  #18 (line in Coconut source)
from prelude.Hakyll.Core.Identifier import fromFilePath  #18 (line in Coconut source)
from prelude.Hakyll.Core.Identifier import Identifier  #18 (line in Coconut source)
from prelude.Hakyll.Core.Identifier import toFilePath  #18 (line in Coconut source)
from prelude.Hakyll.Core.Util.String import removeWinPathSeparator  #24 (line in Coconut source)
from prelude.Hakyll.Core.Util.File import _normal_path  #25 (line in Coconut source)
from prelude.Text.Regex.Base import matchOnce  #26 (line in Coconut source)
from prelude.Text.Regex.TDFA import makeRegex  #27 (line in Coconut source)



class _coconut_union_GlobComponent(_coconut.union_base):  #33 (line in Coconut source)
    """
    data GlobComponent = Capture | CaptureMany | Literal String
    """  #36 (line in Coconut source)
    __slots__ = ()  #33 (line in Coconut source)
    if TYPE_CHECKING:  #33 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[Capture], _coconut.typing.Type[CaptureMany], _coconut.typing.Type[Literal]], ...]]'  #33 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_GlobComponent]]'  #33 (line in Coconut source)
    else:  #33 (line in Coconut source)
        _coconut_union_variants = ('Capture', 'CaptureMany', 'Literal')  #33 (line in Coconut source)
if not TYPE_CHECKING: _coconut_union_GlobComponent = _coconut.class_named(_coconut_py_str('GlobComponent'))(_coconut_union_GlobComponent)  #33 (line in Coconut source)
class Capture(_coconut_union_GlobComponent, _coconut.collections.namedtuple("Capture", ()), _coconut.union_variant):  #37 (line in Coconut source)
    __slots__ = ()  #37 (line in Coconut source)
    _coconut_is_data = True  #37 (line in Coconut source)
    __match_args__ = ()  #37 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #37 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #37 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #37 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #37 (line in Coconut source)
    def __eq__(self, other):  #37 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #37 (line in Coconut source)
    def __hash__(self):  #37 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #37 (line in Coconut source)
    if not TYPE_CHECKING:  #37 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #37 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #37 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #37 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #37 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #37 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #37 (line in Coconut source)

class CaptureMany(_coconut_union_GlobComponent, _coconut.collections.namedtuple("CaptureMany", ()), _coconut.union_variant):  #38 (line in Coconut source)
    __slots__ = ()  #38 (line in Coconut source)
    _coconut_is_data = True  #38 (line in Coconut source)
    __match_args__ = ()  #38 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #38 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #38 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #38 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #38 (line in Coconut source)
    def __eq__(self, other):  #38 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #38 (line in Coconut source)
    def __hash__(self):  #38 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #38 (line in Coconut source)
    if not TYPE_CHECKING:  #38 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #38 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #38 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #38 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #38 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #38 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #38 (line in Coconut source)

class Literal(_coconut_union_GlobComponent, _coconut.NamedTuple("Literal", [("text", 'str')]), _coconut.union_variant):  #39 (line in Coconut source)
    __slots__ = ()  #39 (line in Coconut source)
    _coconut_is_data = True  #39 (line in Coconut source)
    __match_args__ = ('text',)  #39 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #39 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #39 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #39 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #39 (line in Coconut source)
    def __eq__(self, other):  #39 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #39 (line in Coconut source)
    def __hash__(self):  #39 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #39 (line in Coconut source)
    if not TYPE_CHECKING:  #39 (line in Coconut source)
        text: str  #39 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #39 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #39 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #39 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #39 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #39 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (text,) = _coconut.data_field_getters(1)  #39 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #39 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('text',))  #39 (line in Coconut source)


if TYPE_CHECKING:  #33 (line in Coconut source)
    GlobComponent: _coconut.typing.TypeAlias = Capture | CaptureMany | Literal  #33 (line in Coconut source)
else:  #33 (line in Coconut source)
    _coconut_union_GlobComponent.__union_variants__ = (Capture, CaptureMany, Literal)  #33 (line in Coconut source)
    _coconut_union_GlobComponent.__union__ = _coconut_union_GlobComponent  #33 (line in Coconut source)
    GlobComponent = _coconut_union_GlobComponent  #33 (line in Coconut source)

class _coconut_union_Pattern(_coconut.union_base):  #42 (line in Coconut source)
    """
    data Pattern = Everything | Complement Pattern | And Pattern Pattern | Glob [GlobComponent] | List (Set Identifier) | Regex String | Version (Maybe String)
    """  #45 (line in Coconut source)
    __slots__ = ()  #42 (line in Coconut source)
    if TYPE_CHECKING:  #42 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[Everything], _coconut.typing.Type[Complement], _coconut.typing.Type[And], _coconut.typing.Type[Glob], _coconut.typing.Type[List], _coconut.typing.Type[Regex], _coconut.typing.Type[Version]], ...]]'  #42 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_Pattern]]'  #42 (line in Coconut source)
    else:  #42 (line in Coconut source)
        _coconut_union_variants = ('Everything', 'Complement', 'And', 'Glob', 'List', 'Regex', 'Version')  #42 (line in Coconut source)

    @_coconut_tco  #55 (line in Coconut source)
    def __mappend__(self: Pattern, other: _coconut.typing.Union[Pattern, str]) -> Pattern:  # pyright: ignore[reportGeneralTypeIssues]  #55 (line in Coconut source)
        return _coconut_tail_call_of((_coconut_op_U2e_U26_U26_U2e))(self, other)  #55 (line in Coconut source)


    @staticmethod  #57 (line in Coconut source)
    def __mempty__() -> Pattern:  #58 (line in Coconut source)
        return Everything()  #58 (line in Coconut source)


    @_coconut_tco  #60 (line in Coconut source)
    def __and__(self: Pattern, other: _coconut.typing.Union[Pattern, str]) -> Pattern:  # pyright: ignore[reportGeneralTypeIssues]  #60 (line in Coconut source)
        return _coconut_tail_call_of((_coconut_op_U2e_U26_U26_U2e))(self, other)  #60 (line in Coconut source)


    @_coconut_tco  #62 (line in Coconut source)
    def __rand__(self: Pattern, other: str) -> Pattern:  # pyright: ignore[reportGeneralTypeIssues]  #62 (line in Coconut source)
        return _coconut_tail_call_of((_coconut_op_U2e_U26_U26_U2e))(other, self)  #62 (line in Coconut source)


    @_coconut_tco  #64 (line in Coconut source)
    def __or__(self: Pattern, other: _coconut.typing.Union[Pattern, str]) -> Pattern:  # pyright: ignore[reportGeneralTypeIssues]  #64 (line in Coconut source)
        return _coconut_tail_call_of((_coconut_op_U2e_U7c_U7c_U2e))(self, other)  #64 (line in Coconut source)


    @_coconut_tco  #66 (line in Coconut source)
    def __ror__(self: Pattern, other: str) -> Pattern:  # pyright: ignore[reportGeneralTypeIssues]  #66 (line in Coconut source)
        return _coconut_tail_call_of((_coconut_op_U2e_U7c_U7c_U2e))(other, self)  #66 (line in Coconut source)


    @_coconut_tco  #68 (line in Coconut source)
    def __invert__(self: Pattern) -> Pattern:  # pyright: ignore[reportGeneralTypeIssues]  #68 (line in Coconut source)
        return _coconut_tail_call_of(complement)(self)  #68 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #42 (line in Coconut source)
if not TYPE_CHECKING: _coconut_union_Pattern = _coconut.class_named(_coconut_py_str('Pattern'))(_coconut_union_Pattern)  #42 (line in Coconut source)
class Everything(_coconut_union_Pattern, _coconut.collections.namedtuple("Everything", ()), _coconut.union_variant):  #46 (line in Coconut source)
    __slots__ = ()  #46 (line in Coconut source)
    _coconut_is_data = True  #46 (line in Coconut source)
    __match_args__ = ()  #46 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #46 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #46 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #46 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #46 (line in Coconut source)
    def __eq__(self, other):  #46 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #46 (line in Coconut source)
    def __hash__(self):  #46 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #46 (line in Coconut source)
    if not TYPE_CHECKING:  #46 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #46 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #46 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #46 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #46 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #46 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #46 (line in Coconut source)

class Complement(_coconut_union_Pattern, _coconut.NamedTuple("Complement", [("pattern", 'Pattern')]), _coconut.union_variant):  #47 (line in Coconut source)
    __slots__ = ()  #47 (line in Coconut source)
    _coconut_is_data = True  #47 (line in Coconut source)
    __match_args__ = ('pattern',)  #47 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #47 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #47 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #47 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #47 (line in Coconut source)
    def __eq__(self, other):  #47 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #47 (line in Coconut source)
    def __hash__(self):  #47 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #47 (line in Coconut source)
    if not TYPE_CHECKING:  #47 (line in Coconut source)
        pattern: Pattern  #47 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #47 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #47 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #47 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #47 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #47 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (pattern,) = _coconut.data_field_getters(1)  #47 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #47 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('pattern',))  #47 (line in Coconut source)
class And(_coconut_union_Pattern, _coconut.NamedTuple("And", [("left", 'Pattern'), ("right", 'Pattern')]), _coconut.union_variant):  #48 (line in Coconut source)
    __slots__ = ()  #48 (line in Coconut source)
    _coconut_is_data = True  #48 (line in Coconut source)
    __match_args__ = ('left', 'right')  #48 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #48 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #48 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #48 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #48 (line in Coconut source)
    def __eq__(self, other):  #48 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #48 (line in Coconut source)
    def __hash__(self):  #48 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #48 (line in Coconut source)
    if not TYPE_CHECKING:  #48 (line in Coconut source)
        left: Pattern  #48 (line in Coconut source)
        right: Pattern  #48 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #48 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #48 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #48 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #48 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #48 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (left, right,) = _coconut.data_field_getters(2)  #48 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #48 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('left', 'right'))  #48 (line in Coconut source)
class Glob(_coconut_union_Pattern, _coconut.NamedTuple("Glob", [("components", 'T.Tuple[GlobComponent, ...]')]), _coconut.union_variant):  #49 (line in Coconut source)
    __slots__ = ()  #49 (line in Coconut source)
    _coconut_is_data = True  #49 (line in Coconut source)
    __match_args__ = ('components',)  #49 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #49 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #49 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #49 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #49 (line in Coconut source)
    def __eq__(self, other):  #49 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #49 (line in Coconut source)
    def __hash__(self):  #49 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #49 (line in Coconut source)
    if not TYPE_CHECKING:  #49 (line in Coconut source)
        components: T.Tuple[GlobComponent, ...]  #49 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #49 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #49 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #49 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #49 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #49 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (components,) = _coconut.data_field_getters(1)  #49 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #49 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('components',))  #49 (line in Coconut source)
class List(_coconut_union_Pattern, _coconut.NamedTuple("List", [("identifiers", 'Set[Identifier]')]), _coconut.union_variant):  #50 (line in Coconut source)
    __slots__ = ()  #50 (line in Coconut source)
    _coconut_is_data = True  #50 (line in Coconut source)
    __match_args__ = ('identifiers',)  #50 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #50 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #50 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #50 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #50 (line in Coconut source)
    def __eq__(self, other):  #50 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #50 (line in Coconut source)
    def __hash__(self):  #50 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #50 (line in Coconut source)
    if not TYPE_CHECKING:  #50 (line in Coconut source)
        identifiers: Set[Identifier]  #50 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #50 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #50 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #50 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #50 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #50 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (identifiers,) = _coconut.data_field_getters(1)  #50 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #50 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('identifiers',))  #50 (line in Coconut source)
class Regex(_coconut_union_Pattern, _coconut.NamedTuple("Regex", [("regex", 'str')]), _coconut.union_variant):  #51 (line in Coconut source)
    __slots__ = ()  #51 (line in Coconut source)
    _coconut_is_data = True  #51 (line in Coconut source)
    __match_args__ = ('regex',)  #51 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #51 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #51 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #51 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #51 (line in Coconut source)
    def __eq__(self, other):  #51 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #51 (line in Coconut source)
    def __hash__(self):  #51 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #51 (line in Coconut source)
    if not TYPE_CHECKING:  #51 (line in Coconut source)
        regex: str  #51 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #51 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #51 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #51 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #51 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #51 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (regex,) = _coconut.data_field_getters(1)  #51 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #51 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('regex',))  #51 (line in Coconut source)
class Version(_coconut_union_Pattern, _coconut.NamedTuple("Version", [("version", 'Maybe[str]')]), _coconut.union_variant):  #52 (line in Coconut source)
    __slots__ = ()  #52 (line in Coconut source)
    _coconut_is_data = True  #52 (line in Coconut source)
    __match_args__ = ('version',)  #52 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #52 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #52 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #52 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #52 (line in Coconut source)
    def __eq__(self, other):  #52 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #52 (line in Coconut source)
    def __hash__(self):  #52 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #52 (line in Coconut source)
    if not TYPE_CHECKING:  #52 (line in Coconut source)
        version: Maybe[str]  #52 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #52 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #52 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #52 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #52 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #52 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (version,) = _coconut.data_field_getters(1)  #52 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #52 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('version',))  #52 (line in Coconut source)

if TYPE_CHECKING:  #42 (line in Coconut source)
    Pattern: _coconut.typing.TypeAlias = Everything | Complement | And | Glob | List | Regex | Version  #42 (line in Coconut source)
else:  #42 (line in Coconut source)
    _coconut_union_Pattern.__union_variants__ = (Everything, Complement, And, Glob, List, Regex, Version)  #42 (line in Coconut source)
    _coconut_union_Pattern.__union__ = _coconut_union_Pattern  #42 (line in Coconut source)
    Pattern = _coconut_union_Pattern  #42 (line in Coconut source)

def _component(text: str) -> GlobComponent:  #71 (line in Coconut source)
    return (CaptureMany() if text == "**" else Capture() if text == "*" else Literal(text))  #72 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_component)  #71 (line in Coconut source)


def fromGlob(glob: str) -> Pattern:  #76 (line in Coconut source)
    """
    fromGlob :: String -> Pattern
    """  #79 (line in Coconut source)
    return Glob(  #80 (line in Coconut source)
        tuple(  #81 (line in Coconut source)
            (_component(part)  #82 (line in Coconut source)
            for part in _re.split(r"(\*\*|\*)", _normal_path(glob))  #83 (line in Coconut source)
            if part)))  #84 (line in Coconut source)


#: What's made into a Pattern where one is needed: a glob, or a list of names
if not TYPE_CHECKING: _coconut_lazy_annotate_def(fromGlob)  #76 (line in Coconut source)


if TYPE_CHECKING:  #90 (line in Coconut source)
    AnyPattern = _coconut.TypeAliasType("AnyPattern", '_coconut.typing.Union[Pattern, str, T.List[str], T.List[Identifier]]')  # type: _coconut.typing.TypeAlias  #90 (line in Coconut source)
else:  #90 (line in Coconut source)
    AnyPattern = _coconut_type_alias('AnyPattern', '_coconut.typing.Union[Pattern, str, T.List[str], T.List[Identifier]]', _coconut.globals())  #90 (line in Coconut source)



if TYPE_CHECKING:  #93 (line in Coconut source)
    @_coconut_tco  #93 (line in Coconut source)
    def asPattern(pattern: AnyPattern) -> Pattern:  #93 (line in Coconut source)
        """
    The Pattern of a glob, or of a list of names, or a Pattern as it is, which
    is what Haskell's IsString instance is for.
    """  #93 (line in Coconut source)

        if _coconut.isinstance(pattern, str):  #99 (line in Coconut source)
            glob = pattern  #99 (line in Coconut source)
            return fromGlob(glob)  #99 (line in Coconut source)
        if _coconut.isinstance(pattern, list):  #100 (line in Coconut source)
            names = pattern  #100 (line in Coconut source)
            return fromList(names)  #100 (line in Coconut source)
        return pattern  #101 (line in Coconut source)


else:  #93 (line in Coconut source)
    @_coconut_tco  #93 (line in Coconut source)
    @_coconut_match_params('0 pattern', {"pattern": 'AnyPattern', "return": 'Pattern'})  #93 (line in Coconut source)
    def asPattern(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #93 (line in Coconut source)
        """
    The Pattern of a glob, or of a list of names, or a Pattern as it is, which
    is what Haskell's IsString instance is for.
    """  #93 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #93 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #93 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #93 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #93 (line in Coconut source)
        if not _coconut_match_check_0:  #99 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #99 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("glob" in _coconut_match_kwargs)):  #99 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("glob")  #99 (line in Coconut source)
                if (_coconut.isinstance)(_coconut_match_temp_0, str):  #99 (line in Coconut source)
                    _coconut_match_set_name_glob = _coconut_match_temp_0  #99 (line in Coconut source)
                    if not _coconut_match_kwargs:  #99 (line in Coconut source)
                        _coconut_match_check_0 = True  #99 (line in Coconut source)
            if _coconut_match_check_0:  #99 (line in Coconut source)
                glob = _coconut_match_set_name_glob  #99 (line in Coconut source)

                return _coconut_tail_call_of(fromGlob)(glob)  #99 (line in Coconut source)

        if not _coconut_match_check_0:  #100 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #100 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("names" in _coconut_match_kwargs)):  #100 (line in Coconut source)
                _coconut_match_temp_1 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("names")  #100 (line in Coconut source)
                if (_coconut.isinstance)(_coconut_match_temp_1, list):  #100 (line in Coconut source)
                    _coconut_match_set_name_names = _coconut_match_temp_1  #100 (line in Coconut source)
                    if not _coconut_match_kwargs:  #100 (line in Coconut source)
                        _coconut_match_check_0 = True  #100 (line in Coconut source)
            if _coconut_match_check_0:  #100 (line in Coconut source)
                names = _coconut_match_set_name_names  #100 (line in Coconut source)

                return _coconut_tail_call_of(fromList)(names)  #100 (line in Coconut source)

        if not _coconut_match_check_0:  #101 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #101 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("pattern" in _coconut_match_kwargs)):  #101 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("pattern")  #101 (line in Coconut source)
                _coconut_match_set_name_pattern = _coconut_match_temp_2  #101 (line in Coconut source)
                if not _coconut_match_kwargs:  #101 (line in Coconut source)
                    _coconut_match_check_0 = True  #101 (line in Coconut source)
            if _coconut_match_check_0:  #101 (line in Coconut source)
                pattern = _coconut_match_set_name_pattern  #101 (line in Coconut source)

                return pattern  #101 (line in Coconut source)



        if _coconut_match_check_0 is False:  #93 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def asPattern', _coconut_match_args, _coconut_match_kwargs)  #93 (line in Coconut source)




def fromList(identifiers: _coconut.typing.Iterable[(_coconut.typing.Union[Identifier, str])]) -> Pattern:  #104 (line in Coconut source)
    """
    fromList :: [Identifier] -> Pattern
    """  #107 (line in Coconut source)
    return List(frozenset(map(asIdentifier, identifiers)))  #108 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fromList)  #104 (line in Coconut source)


def fromRegex(regex: str) -> Pattern:  #111 (line in Coconut source)
    """
    fromRegex :: String -> Pattern
    -- a POSIX regular expression that matches somewhere in the path
    """  #115 (line in Coconut source)
    return Regex(regex)  #116 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fromRegex)  #111 (line in Coconut source)


def fromVersion(version: Maybe[str]) -> Pattern:  #119 (line in Coconut source)
    """
    fromVersion :: Maybe String -> Pattern
    """  #122 (line in Coconut source)
    return Version(version)  #123 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fromVersion)  #119 (line in Coconut source)


@_coconut_tco  #126 (line in Coconut source)
def hasVersion(version: str) -> Pattern:  #126 (line in Coconut source)
    """
    hasVersion :: String -> Pattern
    """  #129 (line in Coconut source)
    return _coconut_tail_call_of(fromVersion)(Just(version))  #130 (line in Coconut source)


#: hasNoVersion :: Pattern
if not TYPE_CHECKING: _coconut_lazy_annotate_def(hasVersion)  #126 (line in Coconut source)


hasNoVersion: Pattern = fromVersion(Nothing())  #134 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #134 (line in Coconut source)


def _coconut_op_U2e_U26_U26_U2e(x: _coconut.typing.Union[Pattern, str], y: _coconut.typing.Union[Pattern, str]) -> Pattern:  #137 (line in Coconut source)
    """
    (.&&.) :: Pattern -> Pattern -> Pattern
    """  #140 (line in Coconut source)
    return And(asPattern(x), asPattern(y))  #141 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_op_U2e_U26_U26_U2e)  #137 (line in Coconut source)


@_coconut_tco  #144 (line in Coconut source)
def _coconut_op_U2e_U7c_U7c_U2e(x: _coconut.typing.Union[Pattern, str], y: _coconut.typing.Union[Pattern, str]) -> Pattern:  #144 (line in Coconut source)
    """
    (.||.) :: Pattern -> Pattern -> Pattern
    """  #147 (line in Coconut source)
    return _coconut_tail_call_of(complement)((_coconut_op_U2e_U26_U26_U2e)(complement(x), complement(y)))  #148 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_op_U2e_U7c_U7c_U2e)  #144 (line in Coconut source)


def complement(pattern: AnyPattern) -> Pattern:  #151 (line in Coconut source)
    """
    complement :: Pattern -> Pattern
    """  #154 (line in Coconut source)
    return Complement(asPattern(pattern))  #155 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(complement)  #151 (line in Coconut source)


@_coconut_tco  #158 (line in Coconut source)
def matches(pattern: AnyPattern, identifier: _coconut.typing.Union[Identifier, str]) -> bool:  #158 (line in Coconut source)
    """
    matches :: Pattern -> Identifier -> Bool
    """  #161 (line in Coconut source)
    return _coconut_tail_call_of(matcher(asPattern(pattern)))(asIdentifier(identifier))  #162 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(matches)  #158 (line in Coconut source)


if TYPE_CHECKING:  #165 (line in Coconut source)
    def matcher(pattern: Pattern) -> (_coconut.typing.Callable[[Identifier], bool]):  #165 (line in Coconut source)
        """matches, for a pattern that's compared with many identifiers."""  #165 (line in Coconut source)

        if _coconut.isinstance(pattern, Everything):  #168 (line in Coconut source)
            return const(True)  #168 (line in Coconut source)
        if _coconut.isinstance(pattern, Complement):  #169 (line in Coconut source)
            _coconut_case_pattern_0 = pattern.pattern  #169 (line in Coconut source)
            _coconut_where_wanted_0 = matcher(_coconut_case_pattern_0)  #170 (line in Coconut source)
            return (lambda x: not _coconut_where_wanted_0(x))  #169 (line in Coconut source)

        if _coconut.isinstance(pattern, And):  #171 (line in Coconut source)
            _coconut_case_x_0 = pattern.left  #171 (line in Coconut source)
            y = pattern.right  #171 (line in Coconut source)
            _coconut_where_first_0 = matcher(_coconut_case_x_0)  #172 (line in Coconut source)
            _coconut_where_second_0 = matcher(y)  #173 (line in Coconut source)
            return (lambda z: _coconut_where_first_0(z) and _coconut_where_second_0(z))  #171 (line in Coconut source)

        if _coconut.isinstance(pattern, List):  #174 (line in Coconut source)
            identifiers = pattern.identifiers  #174 (line in Coconut source)
            return (_coconut_complex_partial(_coconut_in, {1: identifiers}, 2, ()))  #174 (line in Coconut source)
        if _coconut.isinstance(pattern, Version):  #175 (line in Coconut source)
            version = pattern.version  #175 (line in Coconut source)
            return (lambda x: x.identifierVersion == version)  #175 (line in Coconut source)
        if _coconut.isinstance(pattern, Glob):  #176 (line in Coconut source)
            components = pattern.components  #176 (line in Coconut source)
            _coconut_where_found_0 = _glob_regex(components).fullmatch  #177 (line in Coconut source)
            return (lambda x: _coconut_where_found_0(toFilePath(x)) is not None)  #176 (line in Coconut source)

        return (lambda x: (isinstance)(_capture(pattern, toFilePath(x)), Just))  #178 (line in Coconut source)


else:  #165 (line in Coconut source)
    @_coconut_match_params('0 pattern', {"pattern": 'Pattern', "return": '(_coconut.typing.Callable[[Identifier], bool])'})  #165 (line in Coconut source)
    def matcher(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #165 (line in Coconut source)
        """matches, for a pattern that's compared with many identifiers."""  #165 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #165 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #165 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #165 (line in Coconut source)
        if not _coconut_match_check_1:  #168 (line in Coconut source)
            if _coconut_match_args_len == 1:  #168 (line in Coconut source)
                _coconut_match_temp_3 = _coconut_match_args[0]  #168 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_3, Everything):  #168 (line in Coconut source)
                    _coconut_match_temp_4 = _coconut_match_temp_3 if _coconut_type(_coconut_match_temp_3) is Everything and _coconut.len(_coconut_match_temp_3) == 0 else _coconut_match_data_fields(_coconut_match_temp_3, Everything, 'Everything', 0)  #168 (line in Coconut source)
                    if _coconut_match_temp_4 is not None:  #168 (line in Coconut source)
                        if not _coconut_match_kwargs:  #168 (line in Coconut source)
                            _coconut_match_check_1 = True  #168 (line in Coconut source)
            if _coconut_match_check_1:  #168 (line in Coconut source)

                return const(True)  #168 (line in Coconut source)

        if not _coconut_match_check_1:  #169 (line in Coconut source)
            if _coconut_match_args_len == 1:  #169 (line in Coconut source)
                _coconut_match_temp_5 = _coconut_match_args[0]  #169 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_5, Complement):  #169 (line in Coconut source)
                    _coconut_match_temp_6 = _coconut_match_temp_5 if _coconut_type(_coconut_match_temp_5) is Complement and _coconut.len(_coconut_match_temp_5) == 1 else _coconut_match_data_fields(_coconut_match_temp_5, Complement, 'Complement', 1)  #169 (line in Coconut source)
                    if _coconut_match_temp_6 is not None:  #169 (line in Coconut source)
                        _coconut_match_set_name_pattern = _coconut_match_temp_6[0]  #169 (line in Coconut source)
                        if not _coconut_match_kwargs:  #169 (line in Coconut source)
                            _coconut_match_check_1 = True  #169 (line in Coconut source)
            if _coconut_match_check_1:  #169 (line in Coconut source)
                pattern = _coconut_match_set_name_pattern  #169 (line in Coconut source)

                _coconut_where_wanted_0 = matcher(pattern)  #170 (line in Coconut source)
                return (lambda x: not _coconut_where_wanted_0(x))  #169 (line in Coconut source)


        if not _coconut_match_check_1:  #171 (line in Coconut source)
            if _coconut_match_args_len == 1:  #171 (line in Coconut source)
                _coconut_match_temp_7 = _coconut_match_args[0]  #171 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_7, And):  #171 (line in Coconut source)
                    _coconut_match_temp_8 = _coconut_match_temp_7 if _coconut_type(_coconut_match_temp_7) is And and _coconut.len(_coconut_match_temp_7) == 2 else _coconut_match_data_fields(_coconut_match_temp_7, And, 'And', 2)  #171 (line in Coconut source)
                    if _coconut_match_temp_8 is not None:  #171 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_8[0]  #171 (line in Coconut source)
                        _coconut_match_set_name_y = _coconut_match_temp_8[1]  #171 (line in Coconut source)
                        if not _coconut_match_kwargs:  #171 (line in Coconut source)
                            _coconut_match_check_1 = True  #171 (line in Coconut source)
            if _coconut_match_check_1:  #171 (line in Coconut source)
                x = _coconut_match_set_name_x  #171 (line in Coconut source)
                y = _coconut_match_set_name_y  #171 (line in Coconut source)

                _coconut_where_first_0 = matcher(x)  #172 (line in Coconut source)
                _coconut_where_second_0 = matcher(y)  #173 (line in Coconut source)
                return (lambda z: _coconut_where_first_0(z) and _coconut_where_second_0(z))  #171 (line in Coconut source)


        if not _coconut_match_check_1:  #174 (line in Coconut source)
            if _coconut_match_args_len == 1:  #174 (line in Coconut source)
                _coconut_match_temp_9 = _coconut_match_args[0]  #174 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_9, List):  #174 (line in Coconut source)
                    _coconut_match_temp_10 = _coconut_match_temp_9 if _coconut_type(_coconut_match_temp_9) is List and _coconut.len(_coconut_match_temp_9) == 1 else _coconut_match_data_fields(_coconut_match_temp_9, List, 'List', 1)  #174 (line in Coconut source)
                    if _coconut_match_temp_10 is not None:  #174 (line in Coconut source)
                        _coconut_match_set_name_identifiers = _coconut_match_temp_10[0]  #174 (line in Coconut source)
                        if not _coconut_match_kwargs:  #174 (line in Coconut source)
                            _coconut_match_check_1 = True  #174 (line in Coconut source)
            if _coconut_match_check_1:  #174 (line in Coconut source)
                identifiers = _coconut_match_set_name_identifiers  #174 (line in Coconut source)

                return (_coconut_complex_partial(_coconut_in, {1: identifiers}, 2, ()))  #174 (line in Coconut source)

        if not _coconut_match_check_1:  #175 (line in Coconut source)
            if _coconut_match_args_len == 1:  #175 (line in Coconut source)
                _coconut_match_temp_11 = _coconut_match_args[0]  #175 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_11, Version):  #175 (line in Coconut source)
                    _coconut_match_temp_12 = _coconut_match_temp_11 if _coconut_type(_coconut_match_temp_11) is Version and _coconut.len(_coconut_match_temp_11) == 1 else _coconut_match_data_fields(_coconut_match_temp_11, Version, 'Version', 1)  #175 (line in Coconut source)
                    if _coconut_match_temp_12 is not None:  #175 (line in Coconut source)
                        _coconut_match_set_name_version = _coconut_match_temp_12[0]  #175 (line in Coconut source)
                        if not _coconut_match_kwargs:  #175 (line in Coconut source)
                            _coconut_match_check_1 = True  #175 (line in Coconut source)
            if _coconut_match_check_1:  #175 (line in Coconut source)
                version = _coconut_match_set_name_version  #175 (line in Coconut source)

                return (lambda x: x.identifierVersion == version)  #175 (line in Coconut source)

        if not _coconut_match_check_1:  #176 (line in Coconut source)
            if _coconut_match_args_len == 1:  #176 (line in Coconut source)
                _coconut_match_temp_13 = _coconut_match_args[0]  #176 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_13, Glob):  #176 (line in Coconut source)
                    _coconut_match_temp_14 = _coconut_match_temp_13 if _coconut_type(_coconut_match_temp_13) is Glob and _coconut.len(_coconut_match_temp_13) == 1 else _coconut_match_data_fields(_coconut_match_temp_13, Glob, 'Glob', 1)  #176 (line in Coconut source)
                    if _coconut_match_temp_14 is not None:  #176 (line in Coconut source)
                        _coconut_match_set_name_components = _coconut_match_temp_14[0]  #176 (line in Coconut source)
                        if not _coconut_match_kwargs:  #176 (line in Coconut source)
                            _coconut_match_check_1 = True  #176 (line in Coconut source)
            if _coconut_match_check_1:  #176 (line in Coconut source)
                components = _coconut_match_set_name_components  #176 (line in Coconut source)

                _coconut_where_found_0 = _glob_regex(components).fullmatch  #177 (line in Coconut source)
                return (lambda x: _coconut_where_found_0(toFilePath(x)) is not None)  #176 (line in Coconut source)


        if not _coconut_match_check_1:  #178 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("pattern" in _coconut_match_kwargs)):  #178 (line in Coconut source)
                _coconut_match_temp_15 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("pattern")  #178 (line in Coconut source)
                _coconut_match_set_name_pattern = _coconut_match_temp_15  #178 (line in Coconut source)
                if not _coconut_match_kwargs:  #178 (line in Coconut source)
                    _coconut_match_check_1 = True  #178 (line in Coconut source)
            if _coconut_match_check_1:  #178 (line in Coconut source)
                pattern = _coconut_match_set_name_pattern  #178 (line in Coconut source)

                return (lambda x: (isinstance)(_capture(pattern, toFilePath(x)), Just))  #178 (line in Coconut source)



        if _coconut_match_check_1 is False:  #165 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def matcher', _coconut_match_args, _coconut_match_kwargs)  #165 (line in Coconut source)




def filterMatches(  #181 (line in Coconut source)
    pattern: AnyPattern,  #182 (line in Coconut source)
    identifiers: _coconut.typing.Iterable[Identifier]  #183 (line in Coconut source)
    ) -> T.List[Identifier]:  #184 (line in Coconut source)
    """
    filterMatches :: Pattern -> [Identifier] -> [Identifier]
    """  #187 (line in Coconut source)
    return (  #188 (line in Coconut source)
        (list)(  #191 (line in Coconut source)
        (filter)(matcher(asPattern(pattern)), identifiers)))  #190 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(filterMatches)  #181 (line in Coconut source)


if TYPE_CHECKING:  #195 (line in Coconut source)
    @_coconut_tco  #195 (line in Coconut source)
    def _component_regex(component: GlobComponent) -> str:  #195 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_0() -> None:  #195 (line in Coconut source)
            if _coconut.isinstance(component, Capture) or _coconut.isinstance(component, CaptureMany) or _coconut.isinstance(component, Literal):  #195 (line in Coconut source)
                pass  #195 (line in Coconut source)
            else:  #195 (line in Coconut source)
                _coconut.match_must_be_total(component)  #195 (line in Coconut source)
        if _coconut.isinstance(component, Capture):  #197 (line in Coconut source)
            return "([^/]*)"  #197 (line in Coconut source)
        if _coconut.isinstance(component, CaptureMany):  #198 (line in Coconut source)
            return "(.*)"  #198 (line in Coconut source)
        if _coconut.isinstance(component, Literal):  #199 (line in Coconut source)
            text = component.text  #199 (line in Coconut source)
            return _re.escape(text)  #199 (line in Coconut source)


        raise _coconut.NotImplementedError  #195 (line in Coconut source)
else:  #195 (line in Coconut source)
    @_coconut_tco  #195 (line in Coconut source)
    @_coconut_match_params('1 component', {"component": 'GlobComponent', "return": 'str'})  #195 (line in Coconut source)
    def _component_regex(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #195 (line in Coconut source)

        _coconut_match_check_2 = False  # type: _coconut.bool  #195 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #195 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #195 (line in Coconut source)
        if not _coconut_match_check_2:  #197 (line in Coconut source)
            if _coconut_match_args_len == 1:  #197 (line in Coconut source)
                _coconut_match_temp_16 = _coconut_match_args[0]  #197 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_16, Capture):  #197 (line in Coconut source)
                    _coconut_match_temp_17 = _coconut_match_temp_16 if _coconut_type(_coconut_match_temp_16) is Capture and _coconut.len(_coconut_match_temp_16) == 0 else _coconut_match_data_fields(_coconut_match_temp_16, Capture, 'Capture', 0)  #197 (line in Coconut source)
                    if _coconut_match_temp_17 is not None:  #197 (line in Coconut source)
                        if not _coconut_match_kwargs:  #197 (line in Coconut source)
                            _coconut_match_check_2 = True  #197 (line in Coconut source)
            if _coconut_match_check_2:  #197 (line in Coconut source)

                return "([^/]*)"  #197 (line in Coconut source)

        if not _coconut_match_check_2:  #198 (line in Coconut source)
            if _coconut_match_args_len == 1:  #198 (line in Coconut source)
                _coconut_match_temp_18 = _coconut_match_args[0]  #198 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_18, CaptureMany):  #198 (line in Coconut source)
                    _coconut_match_temp_19 = _coconut_match_temp_18 if _coconut_type(_coconut_match_temp_18) is CaptureMany and _coconut.len(_coconut_match_temp_18) == 0 else _coconut_match_data_fields(_coconut_match_temp_18, CaptureMany, 'CaptureMany', 0)  #198 (line in Coconut source)
                    if _coconut_match_temp_19 is not None:  #198 (line in Coconut source)
                        if not _coconut_match_kwargs:  #198 (line in Coconut source)
                            _coconut_match_check_2 = True  #198 (line in Coconut source)
            if _coconut_match_check_2:  #198 (line in Coconut source)

                return "(.*)"  #198 (line in Coconut source)

        if not _coconut_match_check_2:  #199 (line in Coconut source)
            if _coconut_match_args_len == 1:  #199 (line in Coconut source)
                _coconut_match_temp_20 = _coconut_match_args[0]  #199 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_20, Literal):  #199 (line in Coconut source)
                    _coconut_match_temp_21 = _coconut_match_temp_20 if _coconut_type(_coconut_match_temp_20) is Literal and _coconut.len(_coconut_match_temp_20) == 1 else _coconut_match_data_fields(_coconut_match_temp_20, Literal, 'Literal', 1)  #199 (line in Coconut source)
                    if _coconut_match_temp_21 is not None:  #199 (line in Coconut source)
                        _coconut_match_set_name_text = _coconut_match_temp_21[0]  #199 (line in Coconut source)
                        if not _coconut_match_kwargs:  #199 (line in Coconut source)
                            _coconut_match_check_2 = True  #199 (line in Coconut source)
            if _coconut_match_check_2:  #199 (line in Coconut source)
                text = _coconut_match_set_name_text  #199 (line in Coconut source)

                return _coconut_tail_call_of(_re.escape)(text)  #199 (line in Coconut source)



        if _coconut_match_check_2 is False:  #195 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _component_regex', _coconut_match_args, _coconut_match_kwargs)  #195 (line in Coconut source)




@memoize(1024)  #202 (line in Coconut source)
@_coconut_tco  #203 (line in Coconut source)
@_coconut_lazy_annotated  #203 (line in Coconut source)
def _glob_regex(components: T.Tuple[GlobComponent, ...]) -> T.Any:  #203 (line in Coconut source)
    return _coconut_tail_call_of(_re.compile)("".join(map(_component_regex, components)), _re.DOTALL)  #204 (line in Coconut source)



@_coconut_tco  #207 (line in Coconut source)
def capture(pattern: AnyPattern, identifier: _coconut.typing.Union[Identifier, str]) -> Maybe[T.List[str]]:  #207 (line in Coconut source)
    """
    capture :: Pattern -> Identifier -> Maybe [String]
    -- what each * and ** of a glob, or each group of a regular expression,
    --  stands for in a path that matches it
    """  #212 (line in Coconut source)
    return _coconut_tail_call_of(_capture)(asPattern(pattern), toFilePath(identifier))  #213 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(capture)  #207 (line in Coconut source)


if TYPE_CHECKING:  #216 (line in Coconut source)
    @_coconut_tco  #216 (line in Coconut source)
    def _capture(pattern: Pattern, path: str) -> Maybe[T.List[str]]:  #216 (line in Coconut source)

        if _coconut.isinstance(pattern, Glob):  #218 (line in Coconut source)
            components = pattern.components  #218 (line in Coconut source)
            _coconut_case_found_0 = _glob_regex(components).fullmatch(path)  #219 (line in Coconut source)
            return Just(list(_coconut_case_found_0.groups())) if _coconut_case_found_0 else Nothing()  #220 (line in Coconut source)
        if _coconut.isinstance(pattern, Regex):  #221 (line in Coconut source)
            regex = pattern.regex  #221 (line in Coconut source)
            text = removeWinPathSeparator(path)  #222 (line in Coconut source)
            _coconut_case_found_1 = matchOnce(makeRegex(regex), text)  #223 (line in Coconut source)
            return _coconut_case_found_1.__fmap__(lambda places: [  #224 (line in Coconut source)
                text[start:start + size] if start >= 0 else ""  #225 (line in Coconut source)
                for start, size in places.arrElems[1:]])  #226 (line in Coconut source)
        return Nothing()  #228 (line in Coconut source)


else:  #216 (line in Coconut source)
    @_coconut_tco  #216 (line in Coconut source)
    @_coconut_match_params('1 pattern, path', {"pattern": 'Pattern', "path": 'str', "return": 'Maybe[T.List[str]]'})  #216 (line in Coconut source)
    def _capture(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #216 (line in Coconut source)

        _coconut_match_check_3 = False  # type: _coconut.bool  #216 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #216 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #216 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #216 (line in Coconut source)
        if not _coconut_match_check_3:  #218 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #218 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("path" in _coconut_match_kwargs)):  #218 (line in Coconut source)
                _coconut_match_temp_22 = _coconut_match_args[0]  #218 (line in Coconut source)
                _coconut_match_temp_23 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("path")  #218 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_22, Glob):  #218 (line in Coconut source)
                    _coconut_match_temp_24 = _coconut_match_temp_22 if _coconut_type(_coconut_match_temp_22) is Glob and _coconut.len(_coconut_match_temp_22) == 1 else _coconut_match_data_fields(_coconut_match_temp_22, Glob, 'Glob', 1)  #218 (line in Coconut source)
                    _coconut_match_set_name_path = _coconut_match_temp_23  #218 (line in Coconut source)
                    if _coconut_match_temp_24 is not None:  #218 (line in Coconut source)
                        _coconut_match_set_name_components = _coconut_match_temp_24[0]  #218 (line in Coconut source)
                        if not _coconut_match_kwargs:  #218 (line in Coconut source)
                            _coconut_match_check_3 = True  #218 (line in Coconut source)
            if _coconut_match_check_3:  #218 (line in Coconut source)
                components = _coconut_match_set_name_components  #218 (line in Coconut source)
                path = _coconut_match_set_name_path  #218 (line in Coconut source)

                found = _glob_regex(components).fullmatch(path)  #219 (line in Coconut source)
                if found:  #220 (line in Coconut source)
                    return _coconut_tail_call_of(Just)(list(found.groups()))  #220 (line in Coconut source)
                return _coconut_tail_call_of(Nothing)()  #220 (line in Coconut source)

        if not _coconut_match_check_3:  #221 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #221 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("path" in _coconut_match_kwargs)):  #221 (line in Coconut source)
                _coconut_match_temp_25 = _coconut_match_args[0]  #221 (line in Coconut source)
                _coconut_match_temp_26 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("path")  #221 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_25, Regex):  #221 (line in Coconut source)
                    _coconut_match_temp_27 = _coconut_match_temp_25 if _coconut_type(_coconut_match_temp_25) is Regex and _coconut.len(_coconut_match_temp_25) == 1 else _coconut_match_data_fields(_coconut_match_temp_25, Regex, 'Regex', 1)  #221 (line in Coconut source)
                    _coconut_match_set_name_path = _coconut_match_temp_26  #221 (line in Coconut source)
                    if _coconut_match_temp_27 is not None:  #221 (line in Coconut source)
                        _coconut_match_set_name_regex = _coconut_match_temp_27[0]  #221 (line in Coconut source)
                        if not _coconut_match_kwargs:  #221 (line in Coconut source)
                            _coconut_match_check_3 = True  #221 (line in Coconut source)
            if _coconut_match_check_3:  #221 (line in Coconut source)
                regex = _coconut_match_set_name_regex  #221 (line in Coconut source)
                path = _coconut_match_set_name_path  #221 (line in Coconut source)

                text = removeWinPathSeparator(path)  #222 (line in Coconut source)
                found = matchOnce(makeRegex(regex), text)  #223 (line in Coconut source)
                return _coconut_tail_call_of(found.__fmap__)(lambda places: [  #224 (line in Coconut source)
                    text[start:start + size] if start >= 0 else ""  #225 (line in Coconut source)
                    for start, size in places.arrElems[1:]])  #226 (line in Coconut source)

        if not _coconut_match_check_3:  #228 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #228 (line in Coconut source)
            if _coconut_match_args_len == 2:  #228 (line in Coconut source)
                if not _coconut_match_kwargs:  #228 (line in Coconut source)
                    _coconut_match_check_3 = True  #228 (line in Coconut source)
            if _coconut_match_check_3:  #228 (line in Coconut source)

                return _coconut_tail_call_of(Nothing)()  #228 (line in Coconut source)



        if _coconut_match_check_3 is False:  #216 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _capture', _coconut_match_args, _coconut_match_kwargs)  #216 (line in Coconut source)




@_coconut_tco  #231 (line in Coconut source)
def fromCapture(pattern: AnyPattern, text: str) -> Identifier:  #231 (line in Coconut source)
    """
    fromCapture :: Pattern -> String -> Identifier
    -- a glob with the same text for each of its *s: fromCapture("tags/*.html", "foo")
    """  #235 (line in Coconut source)
    return _coconut_tail_call_of(_filled)(asPattern(pattern), lambda _: text)  #236 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fromCapture)  #231 (line in Coconut source)


@_coconut_tco  #239 (line in Coconut source)
def fromCaptures(pattern: AnyPattern, texts: _coconut.typing.Sequence[str]) -> Identifier:  #239 (line in Coconut source)
    """
    fromCaptures :: Pattern -> [String] -> Identifier
    -- a glob with a text for each of its *s
    """  #243 (line in Coconut source)
    return _coconut_tail_call_of(_filled)(  #244 (line in Coconut source)
        asPattern(pattern),  #245 (line in Coconut source)
        lambda i: texts[i] if i < len(texts) else error(  #246 (line in Coconut source)
            "Hakyll.Core.Identifier.Pattern.fromCaptures: identifier list exhausted"))  #247 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fromCaptures)  #239 (line in Coconut source)


if TYPE_CHECKING:  #252 (line in Coconut source)
    @_coconut_tco  #252 (line in Coconut source)
    def _filled(pattern: Pattern, text_at: _coconut.typing.Callable[[int], str]) -> Identifier:  #252 (line in Coconut source)

        if _coconut.isinstance(pattern, Glob):  #254 (line in Coconut source)
            components = pattern.components  #254 (line in Coconut source)
            stars = scan(  #255 (line in Coconut source)
                (_coconut.operator.add),  #256 (line in Coconut source)
                [int(not ((_coconut.isinstance)(component, Literal))) for component in components],  #257 (line in Coconut source)
                0)  #258 (line in Coconut source)
            return fromFilePath("".join(  #260 (line in Coconut source)
                [component.text if (_coconut.isinstance)(component, Literal) else text_at(i)  #261 (line in Coconut source)
                for component, i in zip(components, stars)]))  #262 (line in Coconut source)
        return error(  #264 (line in Coconut source)
            "Hakyll.Core.Identifier.Pattern.fromCaptures: fromCaptures only works on simple globs!")  #265 (line in Coconut source)


else:  #252 (line in Coconut source)
    @_coconut_tco  #252 (line in Coconut source)
    @_coconut_match_params('1 pattern, text_at', {"pattern": 'Pattern', "text_at": '_coconut.typing.Callable[[int], str]', "return": 'Identifier'})  #252 (line in Coconut source)
    def _filled(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #252 (line in Coconut source)

        _coconut_match_check_4 = False  # type: _coconut.bool  #252 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #252 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #252 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #252 (line in Coconut source)
        if not _coconut_match_check_4:  #254 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #254 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("text_at" in _coconut_match_kwargs)):  #254 (line in Coconut source)
                _coconut_match_temp_28 = _coconut_match_args[0]  #254 (line in Coconut source)
                _coconut_match_temp_29 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("text_at")  #254 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_28, Glob):  #254 (line in Coconut source)
                    _coconut_match_temp_30 = _coconut_match_temp_28 if _coconut_type(_coconut_match_temp_28) is Glob and _coconut.len(_coconut_match_temp_28) == 1 else _coconut_match_data_fields(_coconut_match_temp_28, Glob, 'Glob', 1)  #254 (line in Coconut source)
                    _coconut_match_set_name_text_at = _coconut_match_temp_29  #254 (line in Coconut source)
                    if _coconut_match_temp_30 is not None:  #254 (line in Coconut source)
                        _coconut_match_set_name_components = _coconut_match_temp_30[0]  #254 (line in Coconut source)
                        if not _coconut_match_kwargs:  #254 (line in Coconut source)
                            _coconut_match_check_4 = True  #254 (line in Coconut source)
            if _coconut_match_check_4:  #254 (line in Coconut source)
                components = _coconut_match_set_name_components  #254 (line in Coconut source)
                text_at = _coconut_match_set_name_text_at  #254 (line in Coconut source)

                stars = scan(  #255 (line in Coconut source)
                    (_coconut.operator.add),  #256 (line in Coconut source)
                    [int(not ((_coconut.isinstance)(component, Literal))) for component in components],  #257 (line in Coconut source)
                    0)  #258 (line in Coconut source)
                return _coconut_tail_call_of(fromFilePath)("".join(  #260 (line in Coconut source)
                    [component.text if (_coconut.isinstance)(component, Literal) else text_at(i)  #261 (line in Coconut source)
                    for component, i in zip(components, stars)]))  #262 (line in Coconut source)

        if not _coconut_match_check_4:  #264 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #264 (line in Coconut source)
            if _coconut_match_args_len == 2:  #264 (line in Coconut source)
                if not _coconut_match_kwargs:  #264 (line in Coconut source)
                    _coconut_match_check_4 = True  #264 (line in Coconut source)
            if _coconut_match_check_4:  #264 (line in Coconut source)

                return _coconut_tail_call_of(error)(  #264 (line in Coconut source)
                    "Hakyll.Core.Identifier.Pattern.fromCaptures: fromCaptures only works on simple globs!")  #265 (line in Coconut source)



        if _coconut_match_check_4 is False:  #252 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _filled', _coconut_match_args, _coconut_match_kwargs)  #252 (line in Coconut source)




__all__ = [  #269 (line in Coconut source)
    "AnyPattern", "_coconut_op_U2e_U26_U26_U2e", "_coconut_op_U2e_U7c_U7c_U2e",  #270 (line in Coconut source)
    "GlobComponent",  #273 (line in Coconut source)
    "Capture",  #274 (line in Coconut source)
    "CaptureMany",  #275 (line in Coconut source)
    "Literal",  #276 (line in Coconut source)
    "Pattern",  #277 (line in Coconut source)
    "Everything",  #278 (line in Coconut source)
    "Complement",  #279 (line in Coconut source)
    "And",  #280 (line in Coconut source)
    "Glob",  #281 (line in Coconut source)
    "List",  #282 (line in Coconut source)
    "Regex",  #283 (line in Coconut source)
    "Version",  #284 (line in Coconut source)
    "fromGlob",  #285 (line in Coconut source)
    "asPattern",  #286 (line in Coconut source)
    "fromList",  #287 (line in Coconut source)
    "fromRegex",  #288 (line in Coconut source)
    "fromVersion",  #289 (line in Coconut source)
    "hasVersion",  #290 (line in Coconut source)
    "hasNoVersion",  #291 (line in Coconut source)
    "complement",  #292 (line in Coconut source)
    "matches",  #293 (line in Coconut source)
    "matcher",  #294 (line in Coconut source)
    "filterMatches",  #295 (line in Coconut source)
    "capture",  #296 (line in Coconut source)
    "fromCapture",  #297 (line in Coconut source)
    "fromCaptures"]  #298 (line in Coconut source)
