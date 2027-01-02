#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x19c794b1

# Compiled with Coconut version 3.4.0-post_dev144
# This file was compiled from ../../prelude-source/Prettyprinter/__init__.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Prettyprinter (the prettyprinter package): Wadler/Leijen-style pretty
printing.

A Doc describes a set of layouts; group(doc) lets doc go on one line when
it fits, and the layout algorithm picks the best layout for a page width:

    import prelude.Prettyprinter as P
    from prelude import operator <>

    def application(name, args) = P.pretty(name) <> P.align(P.tupled(map(P.pretty, args)))

    doc = application("frobnicate", ["an argument", "another argument", "a third"])
    str(doc)  # 'frobnicate(an argument, another argument, a third)'
    P.renderString(P.layoutPretty(P.LayoutOptions(P.AvailablePerLine(30, 1.0)), doc))
    # frobnicate( an argument
    #           , another argument
    #           , a third )

str(doc) renders with the default options (80 columns), and so does
show(doc). Docs combine with mappend (<>), with +, or with the (<+>)
operator, which puts a space between them, and strings combine with
docs as if they were pretty(string), as with OverloadedStrings.
pretty(x) uses the __pretty__ method if x has one.

The layout engine is an interpreter over an explicit stack, so documents
of any depth lay out without recursion. group is a node evaluated in flat
or break mode (as in Wadler's paper) rather than an eagerly flattened
copy, which gives the same layouts.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev144', '39', True)
    _coconut_cached__coconut__ = _coconut_sys.modules.get('__coconut__')
    _coconut_file_dir = _coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.abspath(__file__)))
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
            _coconut_module_name = ".".join((__name__ if "__path__" in globals() else __name__.rpartition(".")[0]).split(".")[:-1])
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



import builtins as _builtins  #32 (line in Coconut source)
import math as _math  #33 (line in Coconut source)
if TYPE_CHECKING:  #34 (line in Coconut source)
    import typing as T  #34 (line in Coconut source)
else:  #34 (line in Coconut source)
    try:  #34 (line in Coconut source)
        T = _coconut.typing  #34 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #34 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #34 (line in Coconut source)

from prelude.base.instances import defines  #36 (line in Coconut source)
from prelude.base.instances import method  #36 (line in Coconut source)
from prelude.base.types import Unit  #37 (line in Coconut source)
from prelude.base.types import Maybe  #37 (line in Coconut source)
from prelude.base.types import Just  #37 (line in Coconut source)
from prelude.base.types import nothing  #37 (line in Coconut source)
from prelude.base.show import show  #38 (line in Coconut source)
from prelude.base.io import IO  #39 (line in Coconut source)
from prelude.base.io import putStr  #39 (line in Coconut source)
from prelude.base.classes import Mempty  #40 (line in Coconut source)
from prelude.base.classes import _is_plain_tuple  #40 (line in Coconut source)


# Docs:


class _coconut_union_Doc(_coconut.union_base):  #46 (line in Coconut source)
    """
    data Doc ann
    """  #49 (line in Coconut source)
    __slots__ = ()  #46 (line in Coconut source)
    if TYPE_CHECKING:  #46 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[_Fail], _coconut.typing.Type[_Empty], _coconut.typing.Type[_Text], _coconut.typing.Type[_Line], _coconut.typing.Type[_FlatAlt], _coconut.typing.Type[_Cat], _coconut.typing.Type[_Nest], _coconut.typing.Type[_Union], _coconut.typing.Type[_Column], _coconut.typing.Type[_Nesting], _coconut.typing.Type[_WithPageWidth], _coconut.typing.Type[_Annotated], _coconut.typing.Type[_Alter]], ...]]'  #46 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_Doc]]'  #46 (line in Coconut source)
    else:  #46 (line in Coconut source)
        _coconut_union_variants = ('_Fail', '_Empty', '_Text', '_Line', '_FlatAlt', '_Cat', '_Nest', '_Union', '_Column', '_Nesting', '_WithPageWidth', '_Annotated', '_Alter')  #46 (line in Coconut source)

    def __mappend__(self: Doc, other: T.Any) -> Doc:  # pyright: ignore[reportGeneralTypeIssues]  #65 (line in Coconut source)
        return _Cat(self, _doc(other))  #65 (line in Coconut source)


    @staticmethod  #67 (line in Coconut source)
    def __mempty__() -> Doc:  #68 (line in Coconut source)
        return _Empty()  #68 (line in Coconut source)


    def __add__(self: Doc, other: T.Any) -> Doc:  # type: ignore[override]  # pyright: ignore[reportGeneralTypeIssues]  #70 (line in Coconut source)
        return _Cat(self, _doc(other))  # type: ignore[override]  #70 (line in Coconut source)


    def __radd__(self: Doc, other: T.Any) -> Doc:  # pyright: ignore[reportGeneralTypeIssues]  #72 (line in Coconut source)
        return _Cat(_doc(other), self)  #72 (line in Coconut source)


    @_coconut_tco  #74 (line in Coconut source)
    def __fmap__(self: Doc, func: _coconut.typing.Callable[[T.Any], T.Any]) -> Doc:  # pyright: ignore[reportGeneralTypeIssues]  #74 (line in Coconut source)
        return _coconut_tail_call_of(reAnnotate)(func, self)  #74 (line in Coconut source)


    @_coconut_tco  #76 (line in Coconut source)
    def __str__(self: Doc) -> str:  # pyright: ignore[reportGeneralTypeIssues]  #76 (line in Coconut source)
        return _coconut_tail_call_of(renderString)(layoutPretty(defaultLayoutOptions, self))  #76 (line in Coconut source)


    def __show__(self: Doc) -> str:  # pyright: ignore[reportGeneralTypeIssues]  #78 (line in Coconut source)
        return str(self)  #78 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #46 (line in Coconut source)
if not TYPE_CHECKING: _coconut_union_Doc = _coconut.class_named(_coconut_py_str('Doc'))(_coconut_union_Doc)  #46 (line in Coconut source)
class _Fail(_coconut_union_Doc, _coconut.collections.namedtuple("_Fail", ()), _coconut.union_variant):  #50 (line in Coconut source)
    __slots__ = ()  #50 (line in Coconut source)
    _coconut_is_data = True  #50 (line in Coconut source)
    __match_args__ = ()  #50 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #50 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #50 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #50 (line in Coconut source)
    def __eq__(self, other):  #50 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #50 (line in Coconut source)
    def __hash__(self):  #50 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #50 (line in Coconut source)
    if not TYPE_CHECKING:  #50 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #50 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #50 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #50 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #50 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #50 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #50 (line in Coconut source)

class _Empty(_coconut_union_Doc, _coconut.collections.namedtuple("_Empty", ()), _coconut.union_variant):  #51 (line in Coconut source)
    __slots__ = ()  #51 (line in Coconut source)
    _coconut_is_data = True  #51 (line in Coconut source)
    __match_args__ = ()  #51 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #51 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #51 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #51 (line in Coconut source)
    def __eq__(self, other):  #51 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #51 (line in Coconut source)
    def __hash__(self):  #51 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #51 (line in Coconut source)
    if not TYPE_CHECKING:  #51 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #51 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #51 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #51 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #51 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #51 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #51 (line in Coconut source)

class _Text(_coconut_union_Doc, _coconut.NamedTuple("_Text", [("text", 'str')]), _coconut.union_variant):  #52 (line in Coconut source)
    __slots__ = ()  #52 (line in Coconut source)
    _coconut_is_data = True  #52 (line in Coconut source)
    __match_args__ = ('text',)  #52 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #52 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #52 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #52 (line in Coconut source)
    def __eq__(self, other):  #52 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #52 (line in Coconut source)
    def __hash__(self):  #52 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #52 (line in Coconut source)
    if not TYPE_CHECKING:  #52 (line in Coconut source)
        text: str  #52 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #52 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #52 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #52 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #52 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #52 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (text,) = _coconut.data_field_getters(1)  #52 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #52 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('text',))  #52 (line in Coconut source)
class _Line(_coconut_union_Doc, _coconut.collections.namedtuple("_Line", ()), _coconut.union_variant):  #53 (line in Coconut source)
    __slots__ = ()  #53 (line in Coconut source)
    _coconut_is_data = True  #53 (line in Coconut source)
    __match_args__ = ()  #53 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #53 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #53 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #53 (line in Coconut source)
    def __eq__(self, other):  #53 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #53 (line in Coconut source)
    def __hash__(self):  #53 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #53 (line in Coconut source)
    if not TYPE_CHECKING:  #53 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #53 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #53 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #53 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #53 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #53 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #53 (line in Coconut source)

class _FlatAlt(_coconut_union_Doc, _coconut.NamedTuple("_FlatAlt", [("default", 'T.Any'), ("flat", 'T.Any')]), _coconut.union_variant):  #54 (line in Coconut source)
    __slots__ = ()  #54 (line in Coconut source)
    _coconut_is_data = True  #54 (line in Coconut source)
    __match_args__ = ('default', 'flat')  #54 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #54 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #54 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #54 (line in Coconut source)
    def __eq__(self, other):  #54 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #54 (line in Coconut source)
    def __hash__(self):  #54 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #54 (line in Coconut source)
    if not TYPE_CHECKING:  #54 (line in Coconut source)
        default: T.Any  #54 (line in Coconut source)
        flat: T.Any  #54 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #54 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #54 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #54 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #54 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #54 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (default, flat,) = _coconut.data_field_getters(2)  #54 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #54 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('default', 'flat'))  #54 (line in Coconut source)
class _Cat(_coconut_union_Doc, _coconut.NamedTuple("_Cat", [("left", 'T.Any'), ("right", 'T.Any')]), _coconut.union_variant):  #55 (line in Coconut source)
    __slots__ = ()  #55 (line in Coconut source)
    _coconut_is_data = True  #55 (line in Coconut source)
    __match_args__ = ('left', 'right')  #55 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #55 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #55 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #55 (line in Coconut source)
    def __eq__(self, other):  #55 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #55 (line in Coconut source)
    def __hash__(self):  #55 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #55 (line in Coconut source)
    if not TYPE_CHECKING:  #55 (line in Coconut source)
        left: T.Any  #55 (line in Coconut source)
        right: T.Any  #55 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #55 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #55 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #55 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #55 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #55 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (left, right,) = _coconut.data_field_getters(2)  #55 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #55 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('left', 'right'))  #55 (line in Coconut source)
class _Nest(_coconut_union_Doc, _coconut.NamedTuple("_Nest", [("indent", 'int'), ("doc", 'T.Any')]), _coconut.union_variant):  #56 (line in Coconut source)
    __slots__ = ()  #56 (line in Coconut source)
    _coconut_is_data = True  #56 (line in Coconut source)
    __match_args__ = ('indent', 'doc')  #56 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #56 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #56 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #56 (line in Coconut source)
    def __eq__(self, other):  #56 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #56 (line in Coconut source)
    def __hash__(self):  #56 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #56 (line in Coconut source)
    if not TYPE_CHECKING:  #56 (line in Coconut source)
        indent: int  #56 (line in Coconut source)
        doc: T.Any  #56 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #56 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #56 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #56 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #56 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #56 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (indent, doc,) = _coconut.data_field_getters(2)  #56 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #56 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('indent', 'doc'))  #56 (line in Coconut source)
class _Union(_coconut_union_Doc, _coconut.NamedTuple("_Union", [("flat", 'T.Any'), ("broken", 'T.Any')]), _coconut.union_variant):  #57 (line in Coconut source)
    __slots__ = ()  #57 (line in Coconut source)
    _coconut_is_data = True  #57 (line in Coconut source)
    __match_args__ = ('flat', 'broken')  #57 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #57 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #57 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #57 (line in Coconut source)
    def __eq__(self, other):  #57 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #57 (line in Coconut source)
    def __hash__(self):  #57 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #57 (line in Coconut source)
    if not TYPE_CHECKING:  #57 (line in Coconut source)
        flat: T.Any  #57 (line in Coconut source)
        broken: T.Any  #57 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #57 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #57 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #57 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #57 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #57 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (flat, broken,) = _coconut.data_field_getters(2)  #57 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #57 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('flat', 'broken'))  #57 (line in Coconut source)
class _Column(_coconut_union_Doc, _coconut.NamedTuple("_Column", [("func", '_coconut.typing.Callable[[int], T.Any]')]), _coconut.union_variant):  #58 (line in Coconut source)
    __slots__ = ()  #58 (line in Coconut source)
    _coconut_is_data = True  #58 (line in Coconut source)
    __match_args__ = ('func',)  #58 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #58 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #58 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #58 (line in Coconut source)
    def __eq__(self, other):  #58 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #58 (line in Coconut source)
    def __hash__(self):  #58 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #58 (line in Coconut source)
    if not TYPE_CHECKING:  #58 (line in Coconut source)
        func: _coconut.typing.Callable[[int], T.Any]  #58 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #58 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #58 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #58 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #58 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #58 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (func,) = _coconut.data_field_getters(1)  #58 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #58 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('func',))  #58 (line in Coconut source)
class _Nesting(_coconut_union_Doc, _coconut.NamedTuple("_Nesting", [("func", '_coconut.typing.Callable[[int], T.Any]')]), _coconut.union_variant):  #59 (line in Coconut source)
    __slots__ = ()  #59 (line in Coconut source)
    _coconut_is_data = True  #59 (line in Coconut source)
    __match_args__ = ('func',)  #59 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #59 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #59 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #59 (line in Coconut source)
    def __eq__(self, other):  #59 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #59 (line in Coconut source)
    def __hash__(self):  #59 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #59 (line in Coconut source)
    if not TYPE_CHECKING:  #59 (line in Coconut source)
        func: _coconut.typing.Callable[[int], T.Any]  #59 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #59 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #59 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #59 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #59 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #59 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (func,) = _coconut.data_field_getters(1)  #59 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #59 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('func',))  #59 (line in Coconut source)
class _WithPageWidth(_coconut_union_Doc, _coconut.NamedTuple("_WithPageWidth", [("func", '_coconut.typing.Callable[[T.Any], T.Any]')]), _coconut.union_variant):  #60 (line in Coconut source)
    __slots__ = ()  #60 (line in Coconut source)
    _coconut_is_data = True  #60 (line in Coconut source)
    __match_args__ = ('func',)  #60 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #60 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #60 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #60 (line in Coconut source)
    def __eq__(self, other):  #60 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #60 (line in Coconut source)
    def __hash__(self):  #60 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #60 (line in Coconut source)
    if not TYPE_CHECKING:  #60 (line in Coconut source)
        func: _coconut.typing.Callable[[T.Any], T.Any]  #60 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #60 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #60 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #60 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #60 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #60 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (func,) = _coconut.data_field_getters(1)  #60 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #60 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('func',))  #60 (line in Coconut source)
class _Annotated(_coconut_union_Doc, _coconut.NamedTuple("_Annotated", [("ann", 'T.Any'), ("doc", 'T.Any')]), _coconut.union_variant):  #61 (line in Coconut source)
    __slots__ = ()  #61 (line in Coconut source)
    _coconut_is_data = True  #61 (line in Coconut source)
    __match_args__ = ('ann', 'doc')  #61 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #61 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #61 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #61 (line in Coconut source)
    def __eq__(self, other):  #61 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #61 (line in Coconut source)
    def __hash__(self):  #61 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #61 (line in Coconut source)
    if not TYPE_CHECKING:  #61 (line in Coconut source)
        ann: T.Any  #61 (line in Coconut source)
        doc: T.Any  #61 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #61 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #61 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #61 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #61 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #61 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (ann, doc,) = _coconut.data_field_getters(2)  #61 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #61 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('ann', 'doc'))  #61 (line in Coconut source)
class _Alter(_coconut_union_Doc, _coconut.NamedTuple("_Alter", [("func", '_coconut.typing.Callable[[T.Any], _coconut.typing.Sequence[T.Any]]'), ("doc", 'T.Any')]), _coconut.union_variant):  #62 (line in Coconut source)
    __slots__ = ()  #62 (line in Coconut source)
    _coconut_is_data = True  #62 (line in Coconut source)
    __match_args__ = ('func', 'doc')  #62 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #62 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #62 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #62 (line in Coconut source)
    def __eq__(self, other):  #62 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #62 (line in Coconut source)
    def __hash__(self):  #62 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #62 (line in Coconut source)
    if not TYPE_CHECKING:  #62 (line in Coconut source)
        func: _coconut.typing.Callable[[T.Any], _coconut.typing.Sequence[T.Any]]  #62 (line in Coconut source)
        doc: T.Any  #62 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #62 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #62 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #62 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #62 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #62 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (func, doc,) = _coconut.data_field_getters(2)  #62 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #62 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('func', 'doc'))  #62 (line in Coconut source)

if TYPE_CHECKING:  #46 (line in Coconut source)
    Doc: _coconut.typing.TypeAlias = _Fail | _Empty | _Text | _Line | _FlatAlt | _Cat | _Nest | _Union | _Column | _Nesting | _WithPageWidth | _Annotated | _Alter  #46 (line in Coconut source)
else:  #46 (line in Coconut source)
    _coconut_union_Doc.__union_variants__ = (_Fail, _Empty, _Text, _Line, _FlatAlt, _Cat, _Nest, _Union, _Column, _Nesting, _WithPageWidth, _Annotated, _Alter)  #46 (line in Coconut source)
    _coconut_union_Doc.__union__ = _coconut_union_Doc  #46 (line in Coconut source)
    Doc = _coconut_union_Doc  #46 (line in Coconut source)

if TYPE_CHECKING:  #81 (line in Coconut source)
    @_coconut_tco  #81 (line in Coconut source)
    def _doc(x: T.Any) -> Doc:  #81 (line in Coconut source)
        """A Doc, or a value to make into one."""  #81 (line in Coconut source)

        _coconut_case_fields_0 = _coconut_match_fields(None, Mempty, 'Mempty', 0)  # type: _coconut_matched_fields  #85 (line in Coconut source)
        _coconut_case_instance_0 = _coconut.instance_of(Doc, _coconut.typing.cast(Doc, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #84 (line in Coconut source)
        if _coconut.is_instance(x, _coconut_case_instance_0):  #84 (line in Coconut source)
            _coconut_case_x_0 = x  #84 (line in Coconut source)
            return _coconut_case_x_0  #84 (line in Coconut source)
        _coconut_case_instance_1 = _coconut.instance_of(Mempty, _coconut.typing.cast(Mempty, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #85 (line in Coconut source)
        if _coconut.is_instance(x, _coconut_case_instance_1):  #85 (line in Coconut source)
            return _Empty()  #85 (line in Coconut source)
        return pretty(x)  #86 (line in Coconut source)


else:  #81 (line in Coconut source)
    @_coconut_tco  #81 (line in Coconut source)
    @_coconut_match_params('0 x', {"x": 'T.Any', "return": 'Doc'})  #81 (line in Coconut source)
    def _doc(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #81 (line in Coconut source)
        """A Doc, or a value to make into one."""  #81 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #81 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #81 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #81 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #81 (line in Coconut source)
        if not _coconut_match_check_0:  #84 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #84 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #84 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #84 (line in Coconut source)
                if (_coconut.isinstance)(_coconut_match_temp_0, Doc):  #84 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_0  #84 (line in Coconut source)
                    if not _coconut_match_kwargs:  #84 (line in Coconut source)
                        _coconut_match_check_0 = True  #84 (line in Coconut source)
            if _coconut_match_check_0:  #84 (line in Coconut source)
                x = _coconut_match_set_name_x  #84 (line in Coconut source)

                return x  #84 (line in Coconut source)

        if not _coconut_match_check_0:  #85 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #85 (line in Coconut source)
            if _coconut_match_args_len == 1:  #85 (line in Coconut source)
                _coconut_match_temp_1 = _coconut_match_args[0]  #85 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_1, Mempty if TYPE_CHECKING or _coconut_type(Mempty) is _coconut_type else _coconut_checkable(Mempty)):  #85 (line in Coconut source)
                    _coconut_match_temp_2 = _coconut_match_fields(_coconut_match_temp_1, Mempty, 'Mempty', 0)  # type: _coconut_matched_fields  #85 (line in Coconut source)
                    if _coconut_match_temp_2 is not None:  #85 (line in Coconut source)
                        if not _coconut_match_kwargs:  #85 (line in Coconut source)
                            _coconut_match_check_0 = True  #85 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_2 is None:  #85 (line in Coconut source)
                        _coconut_match_check_0 = None  #85 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_1, Mempty, 'Mempty', 0, ())  #85 (line in Coconut source)
            if _coconut_match_check_0:  #85 (line in Coconut source)

                return _Empty()  #85 (line in Coconut source)

        if not _coconut_match_check_0:  #86 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #86 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #86 (line in Coconut source)
                _coconut_match_temp_3 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #86 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_3  #86 (line in Coconut source)
                if not _coconut_match_kwargs:  #86 (line in Coconut source)
                    _coconut_match_check_0 = True  #86 (line in Coconut source)
            if _coconut_match_check_0:  #86 (line in Coconut source)
                x = _coconut_match_set_name_x  #86 (line in Coconut source)

                return _coconut_tail_call_of(pretty)(x)  #86 (line in Coconut source)



        if not _coconut_match_check_0:  #81 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _doc', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_0 is None and _coconut_match_left_out_0)  #81 (line in Coconut source)




def _cat(*docs: T.Any) -> Doc:  #89 (line in Coconut source)
    return ((reduce)(_Cat,  #92 (line in Coconut source)
        (map)(_doc, docs)))  #91 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_cat)  #89 (line in Coconut source)


def _text(s: str) -> Doc:  #96 (line in Coconut source)
    return _Text(s) if s else _Empty()  #96 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_text)  #96 (line in Coconut source)


@_coconut_tco  #99 (line in Coconut source)
def pretty(x: T.Any) -> Doc:  #99 (line in Coconut source)
    """
    pretty :: Pretty a => a -> Doc ann
    -- strs (split into lines), numbers, bools, None as (), lists (with
    --  list), tuples (with tupled), Maybe (Nothing is emptyDoc), and Docs;
    --  overridden by the __pretty__ method
    """  #105 (line in Coconut source)
    while True:  #99 (line in Coconut source)
        if (defines)(x, "__pretty__"):  #106 (line in Coconut source)
            return _coconut_tail_call_of(method(x, "__pretty__"))()  #107 (line in Coconut source)
        if (_coconut.isinstance)(x, Doc):  #108 (line in Coconut source)
            return x  #109 (line in Coconut source)
        _coconut_case_match_to_0 = x  #110 (line in Coconut source)
        _coconut_case_match_check_0 = False  # type: _coconut.bool  #111 (line in Coconut source)
        if TYPE_CHECKING:  #111 (line in Coconut source)
            _coconut_case_match_to_0_orig = _coconut_case_match_to_0  #111 (line in Coconut source)
        if (_coconut.isinstance(_coconut_case_match_to_0, str)) and ((str is _coconut.str or _coconut_match_fields(_coconut_case_match_to_0, str, 'str', 0) is not None)):  #111 (line in Coconut source)
            _coconut_case_match_check_0 = True  #111 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #111 (line in Coconut source)
            if TYPE_CHECKING:  #111 (line in Coconut source)
                assert _coconut.isinstance(x, str)  #111 (line in Coconut source)
            return _coconut_tail_call_of((vsep))(  #112 (line in Coconut source)
                (map)(_text,  #114 (line in Coconut source)
                x.split("\n")))  #113 (line in Coconut source)
        if _coconut_case_match_check_0 is False:  #117 (line in Coconut source)
            if TYPE_CHECKING:  #117 (line in Coconut source)
                _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #117 (line in Coconut source)
                assert not _coconut.isinstance(x, str)  #117 (line in Coconut source)
            _coconut_case_match_check_0 = True  #117 (line in Coconut source)
            if _coconut_case_match_check_0:  #117 (line in Coconut source)
                _coconut_case_match_check_0 = False  #117 (line in Coconut source)
                if not _coconut_case_match_check_0:  #117 (line in Coconut source)
                    if (_coconut.isinstance(_coconut_case_match_to_0, bool)) and ((bool is _coconut.bool or _coconut_match_fields(_coconut_case_match_to_0, bool, 'bool', 0) is not None)):  #117 (line in Coconut source)
                        _coconut_case_match_check_0 = True  #117 (line in Coconut source)

                if not _coconut_case_match_check_0:  #117 (line in Coconut source)
                    if (_coconut.isinstance(_coconut_case_match_to_0, int)) and ((int is _coconut.int or _coconut_match_fields(_coconut_case_match_to_0, int, 'int', 0) is not None)):  #117 (line in Coconut source)
                        _coconut_case_match_check_0 = True  #117 (line in Coconut source)

                if not _coconut_case_match_check_0:  #117 (line in Coconut source)
                    if (_coconut.isinstance(_coconut_case_match_to_0, float)) and ((float is _coconut.float or _coconut_match_fields(_coconut_case_match_to_0, float, 'float', 0) is not None)):  #117 (line in Coconut source)
                        _coconut_case_match_check_0 = True  #117 (line in Coconut source)

            if _coconut_case_match_check_0 is True:  #117 (line in Coconut source)
                if TYPE_CHECKING:  #117 (line in Coconut source)
                    assert _coconut.isinstance(x, (bool, int, float))  #117 (line in Coconut source)
                return _Text(show(x))  #118 (line in Coconut source)
        if _coconut_case_match_check_0 is False:  #119 (line in Coconut source)
            if TYPE_CHECKING:  #119 (line in Coconut source)
                _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #119 (line in Coconut source)
            if _coconut_case_match_to_0 is None:  #119 (line in Coconut source)
                _coconut_case_match_check_0 = True  #119 (line in Coconut source)
            if _coconut_case_match_check_0 is True:  #119 (line in Coconut source)
                return _Text("()")  #120 (line in Coconut source)
        if _coconut_case_match_check_0 is False:  #121 (line in Coconut source)
            if TYPE_CHECKING:  #121 (line in Coconut source)
                _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #121 (line in Coconut source)
                _coconut_match_set_name_y = _coconut.unmatched  #121 (line in Coconut source)
                y = _coconut.unmatched  #121 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_0, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just)):  #121 (line in Coconut source)
                _coconut_match_temp_4 = _coconut_match_fields(_coconut_case_match_to_0, Just, 'Just', 1)  # type: _coconut_matched_fields  #121 (line in Coconut source)
                if _coconut_match_temp_4 is not None:  #121 (line in Coconut source)
                    _coconut_match_set_name_y = _coconut_match_temp_4[0]  #121 (line in Coconut source)
                    _coconut_case_match_check_0 = True  #121 (line in Coconut source)
            if _coconut_case_match_check_0:  #121 (line in Coconut source)
                y = _coconut_match_set_name_y  #121 (line in Coconut source)
            if _coconut_case_match_check_0 is True:  #121 (line in Coconut source)
                try:  #122 (line in Coconut source)
                    _coconut_tre_check_0 = pretty is _coconut_recursive_func_0  #122 (line in Coconut source)
                except _coconut.NameError:  #122 (line in Coconut source)
                    _coconut_tre_check_0 = False  #122 (line in Coconut source)
                if not TYPE_CHECKING and _coconut_tre_check_0:  #122 (line in Coconut source)
                    (x,) = (y,)  #122 (line in Coconut source)
                    continue  #122 (line in Coconut source)
                else:  #122 (line in Coconut source)
                    return _coconut_tail_call_of(pretty)(y)  #122 (line in Coconut source)

        if _coconut_case_match_check_0 is False:  #123 (line in Coconut source)
            if TYPE_CHECKING:  #123 (line in Coconut source)
                _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #123 (line in Coconut source)
                assert not _coconut.isinstance(x, (bool, int, float, _coconut.unhandled_data_type(Just, 1)[0] or Just)) and x is not None  #123 (line in Coconut source)
            _coconut_case_match_check_0 = True  #123 (line in Coconut source)
            if _coconut_case_match_check_0 and not (x == nothing):  #123 (line in Coconut source)
                _coconut_case_match_check_0 = False  #123 (line in Coconut source)

            if _coconut_case_match_check_0 is True:  #123 (line in Coconut source)
                if TYPE_CHECKING:  #123 (line in Coconut source)
                    assert x == nothing  #123 (line in Coconut source)
                return _Empty()  #124 (line in Coconut source)
        if _coconut_case_match_check_0 is False:  #125 (line in Coconut source)
            if TYPE_CHECKING:  #125 (line in Coconut source)
                _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #125 (line in Coconut source)
            _coconut_case_match_check_0 = True  #125 (line in Coconut source)
            if _coconut_case_match_check_0 and not (_is_plain_tuple(x)):  #125 (line in Coconut source)
                _coconut_case_match_check_0 = False  #125 (line in Coconut source)

            if _coconut_case_match_check_0 is True:  #125 (line in Coconut source)
                if TYPE_CHECKING:  #125 (line in Coconut source)
                    assert _is_plain_tuple(x)  #125 (line in Coconut source)
                return _coconut_tail_call_of((tupled))(  #126 (line in Coconut source)
                    (map)(pretty, x))  #128 (line in Coconut source)
        if _coconut_case_match_check_0 is False:  #131 (line in Coconut source)
            if TYPE_CHECKING:  #131 (line in Coconut source)
                _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #131 (line in Coconut source)
            if _coconut_isinstance(_coconut_case_match_to_0, _builtins.list):  #131 (line in Coconut source)
                _coconut_match_temp_5 = _coconut_match_fields(_coconut_case_match_to_0, _builtins.list, '_builtins.list', 0)  # type: _coconut_matched_fields  #131 (line in Coconut source)
                if _coconut_match_temp_5 is not None:  #131 (line in Coconut source)
                    _coconut_case_match_check_0 = True  #131 (line in Coconut source)
            if _coconut_case_match_check_0 is True:  #131 (line in Coconut source)
                if TYPE_CHECKING:  #131 (line in Coconut source)
                    assert _coconut.isinstance(x, _builtins.list)  #131 (line in Coconut source)
                return _coconut_tail_call_of((align))(  #132 (line in Coconut source)
                    (list)(  #135 (line in Coconut source)
                    (map)(pretty, x)))  #134 (line in Coconut source)
        if _coconut_case_match_check_0 is False:  #138 (line in Coconut source)
            if TYPE_CHECKING:  #138 (line in Coconut source)
                assert not _coconut.isinstance(x, _coconut.unhandled_data_type(_builtins.list, 0)[0] or _builtins.list)  #138 (line in Coconut source)
            raise TypeError(f"no Pretty instance for {type(x).__name__}")  #139 (line in Coconut source)
        return None  #99 (line in Coconut source)

_coconut_recursive_func_0 = pretty  #99 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(pretty)  #99 (line in Coconut source)


@_coconut_tco  #142 (line in Coconut source)
def viaShow(x: T.Any) -> Doc:  #142 (line in Coconut source)
    """
    viaShow :: Show a => a -> Doc ann
    """  #145 (line in Coconut source)
    return _coconut_tail_call_of(pretty)(show(x))  #146 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(viaShow)  #142 (line in Coconut source)


unsafeViaShow = viaShow  #149 (line in Coconut source)

#: emptyDoc :: Doc ann
emptyDoc: Doc = _Empty()  #152 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #152 (line in Coconut source)

#: hardline :: Doc ann
#: -- a line break that is never flattened
hardline: Doc = _Line()  #156 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #156 (line in Coconut source)

#: line :: Doc ann
#: -- a line break, or a space when flattened
line: Doc = _FlatAlt(_Line(), _Text(" "))  #160 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #160 (line in Coconut source)

#: line' :: Doc ann
#: -- a line break, or nothing when flattened
line_: Doc = _FlatAlt(_Line(), _Empty())  #164 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #164 (line in Coconut source)

#: softline :: Doc ann
#: -- a space if the rest fits on the line, else a line break
softline: Doc = _Union(_Text(" "), _Line())  #168 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #168 (line in Coconut source)

#: softline' :: Doc ann
softline_: Doc = _Union(_Empty(), _Line())  #171 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #171 (line in Coconut source)


def group(doc: T.Any) -> Doc:  #174 (line in Coconut source)
    """
    group :: Doc ann -> Doc ann
    -- doc on one line (flattened) if it fits, else doc as is
    """  #178 (line in Coconut source)
    return _Union(_doc(doc), _doc(doc))  #179 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(group)  #174 (line in Coconut source)


def flatAlt(default: T.Any, flat: T.Any) -> Doc:  #182 (line in Coconut source)
    """
    flatAlt :: Doc ann -> Doc ann -> Doc ann
    -- default, or flat when flattened by group
    """  #186 (line in Coconut source)
    return _FlatAlt(_doc(default), _doc(flat))  #187 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(flatAlt)  #182 (line in Coconut source)


@_coconut_tco  #190 (line in Coconut source)
def nest(i: int, doc: T.Any) -> Doc:  #190 (line in Coconut source)
    """
    nest :: Int -> Doc ann -> Doc ann
    -- doc with its line breaks indented by i more
    """  #194 (line in Coconut source)
    if i == 0:  #195 (line in Coconut source)
        return _coconut_tail_call_of(_doc)(doc)  #195 (line in Coconut source)
    return _Nest(i, _doc(doc))  #195 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(nest)  #190 (line in Coconut source)


def column(func: _coconut.typing.Callable[[int], T.Any]) -> Doc:  #198 (line in Coconut source)
    """
    column :: (Int -> Doc ann) -> Doc ann
    -- the doc for the current column
    """  #202 (line in Coconut source)
    return _Column(_coconut_base_compose(func, (_doc, 0, False)))  #203 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(column)  #198 (line in Coconut source)


def nesting(func: _coconut.typing.Callable[[int], T.Any]) -> Doc:  #206 (line in Coconut source)
    """
    nesting :: (Int -> Doc ann) -> Doc ann
    -- the doc for the current nesting level
    """  #210 (line in Coconut source)
    return _Nesting(_coconut_base_compose(func, (_doc, 0, False)))  #211 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(nesting)  #206 (line in Coconut source)


def pageWidth(func: _coconut.typing.Callable[[T.Any], T.Any]) -> Doc:  #214 (line in Coconut source)
    """
    pageWidth :: (PageWidth -> Doc ann) -> Doc ann
    """  #217 (line in Coconut source)
    return _WithPageWidth(_coconut_base_compose(func, (_doc, 0, False)))  #218 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(pageWidth)  #214 (line in Coconut source)


@_coconut_tco  #221 (line in Coconut source)
def align(doc: T.Any) -> Doc:  #221 (line in Coconut source)
    """
    align :: Doc ann -> Doc ann
    -- doc with its nesting level set to the current column
    """  #225 (line in Coconut source)
    return _coconut_tail_call_of(column)(lambda k: nesting(lambda i: nest(k - i, doc)))  #226 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(align)  #221 (line in Coconut source)


@_coconut_tco  #229 (line in Coconut source)
def hang(i: int, doc: T.Any) -> Doc:  #229 (line in Coconut source)
    """
    hang :: Int -> Doc ann -> Doc ann
    -- doc aligned, with every line but the first indented by i
    """  #233 (line in Coconut source)
    return _coconut_tail_call_of(align)(nest(i, doc))  #234 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(hang)  #229 (line in Coconut source)


@_coconut_tco  #237 (line in Coconut source)
def indent(i: int, doc: T.Any) -> Doc:  #237 (line in Coconut source)
    """
    indent :: Int -> Doc ann -> Doc ann
    -- doc indented by i, starting at the current column
    """  #241 (line in Coconut source)
    return _coconut_tail_call_of(hang)(i, _cat(spaces(i), doc))  #242 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(indent)  #237 (line in Coconut source)


@_coconut_tco  #245 (line in Coconut source)
def spaces(n: int) -> Doc:  #245 (line in Coconut source)
    """
    -- (the prettyprinter Util's spaces) n spaces
    """  #248 (line in Coconut source)
    return _coconut_tail_call_of(_text)(" " * n)  #249 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(spaces)  #245 (line in Coconut source)


@_coconut_tco  #252 (line in Coconut source)
def width(doc: T.Any, func: _coconut.typing.Callable[[int], T.Any]) -> Doc:  #252 (line in Coconut source)
    """
    width :: Doc ann -> (Int -> Doc ann) -> Doc ann
    -- doc, followed by func of the width doc took up
    """  #256 (line in Coconut source)
    return _coconut_tail_call_of(column)(lambda start: _cat(doc, column(lambda end: func(end - start))))  #257 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(width)  #252 (line in Coconut source)


@_coconut_tco  #260 (line in Coconut source)
def fill(n: int, doc: T.Any) -> Doc:  #260 (line in Coconut source)
    """
    fill :: Int -> Doc ann -> Doc ann
    -- doc, padded with spaces to width n
    """  #264 (line in Coconut source)
    return _coconut_tail_call_of(width)(doc, lambda w: spaces(n - w))  #265 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fill)  #260 (line in Coconut source)


@_coconut_tco  #268 (line in Coconut source)
def fillBreak(n: int, doc: T.Any) -> Doc:  #268 (line in Coconut source)
    """
    fillBreak :: Int -> Doc ann -> Doc ann
    -- like fill, but with a line break (to indentation n) when doc is wider
    """  #272 (line in Coconut source)
    return _coconut_tail_call_of(width)(doc, lambda w: nest(n, line_) if w > n else spaces(n - w))  #273 (line in Coconut source)


# Combining docs:




if not TYPE_CHECKING: _coconut_lazy_annotate_def(fillBreak)  #268 (line in Coconut source)


@_coconut_tco  #282 (line in Coconut source)
def _coconut_op_U3c_U2b_U3e(x, y):  #282 (line in Coconut source)
    """
    (<+>) :: Doc ann -> Doc ann -> Doc ann
    -- x and y with a space between them
    """  #286 (line in Coconut source)
    return _coconut_tail_call_of(_cat)(x, " ", y)  #287 (line in Coconut source)



class _coconut_union_FusionDepth(_coconut.union_base):  #290 (line in Coconut source)
    """
    data FusionDepth = Shallow | Deep
    """  #293 (line in Coconut source)
    __slots__ = ()  #290 (line in Coconut source)
    if TYPE_CHECKING:  #290 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[Shallow], _coconut.typing.Type[Deep]], ...]]'  #290 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_FusionDepth]]'  #290 (line in Coconut source)
    else:  #290 (line in Coconut source)
        _coconut_union_variants = ('Shallow', 'Deep')  #290 (line in Coconut source)
if not TYPE_CHECKING: _coconut_union_FusionDepth = _coconut.class_named(_coconut_py_str('FusionDepth'))(_coconut_union_FusionDepth)  #290 (line in Coconut source)
class Shallow(_coconut_union_FusionDepth, _coconut.collections.namedtuple("Shallow", ()), _coconut.union_variant):  #294 (line in Coconut source)
    __slots__ = ()  #294 (line in Coconut source)
    _coconut_is_data = True  #294 (line in Coconut source)
    __match_args__ = ()  #294 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #294 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #294 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #294 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #294 (line in Coconut source)
    def __eq__(self, other):  #294 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #294 (line in Coconut source)
    def __hash__(self):  #294 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #294 (line in Coconut source)
    if not TYPE_CHECKING:  #294 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #294 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #294 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #294 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #294 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #294 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #294 (line in Coconut source)

class Deep(_coconut_union_FusionDepth, _coconut.collections.namedtuple("Deep", ()), _coconut.union_variant):  #295 (line in Coconut source)
    __slots__ = ()  #295 (line in Coconut source)
    _coconut_is_data = True  #295 (line in Coconut source)
    __match_args__ = ()  #295 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #295 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #295 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #295 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #295 (line in Coconut source)
    def __eq__(self, other):  #295 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #295 (line in Coconut source)
    def __hash__(self):  #295 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #295 (line in Coconut source)
    if not TYPE_CHECKING:  #295 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #295 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #295 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #295 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #295 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #295 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #295 (line in Coconut source)



if TYPE_CHECKING:  #290 (line in Coconut source)
    FusionDepth: _coconut.typing.TypeAlias = Shallow | Deep  #290 (line in Coconut source)
else:  #290 (line in Coconut source)
    _coconut_union_FusionDepth.__union_variants__ = (Shallow, Deep)  #290 (line in Coconut source)
    _coconut_union_FusionDepth.__union__ = _coconut_union_FusionDepth  #290 (line in Coconut source)
    FusionDepth = _coconut_union_FusionDepth  #290 (line in Coconut source)

@_coconut_tco  #298 (line in Coconut source)
def fuse(depth: FusionDepth, doc: T.Any) -> Doc:  #298 (line in Coconut source)
    """
    fuse :: FusionDepth -> Doc ann -> Doc ann
    -- joins texts that are next to each other, which makes no difference to
    --  the layout (Deep also looks inside of what isn't concatenated)
    """  #303 (line in Coconut source)
    return _coconut_tail_call_of((_unreversed))(_fuse_parts(depth, (_doc(doc), ()), ()))  #304 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fuse)  #298 (line in Coconut source)


if TYPE_CHECKING:  #307 (line in Coconut source)
    @_coconut_tco  #307 (line in Coconut source)
    def _fuse_parts(depth: FusionDepth, stack: T.Any, out: T.Any) -> T.Any:  #307 (line in Coconut source)
        """Goes through a stack of docs in order, adding them to out (reversed)."""  #307 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_0() -> None:  #307 (line in Coconut source)
            if _coconut.isinstance(stack, _coconut.tuple) and _coconut.len(stack) == 0 or _coconut.isinstance(stack, _coconut.tuple) and _coconut.len(stack) == 2:  #307 (line in Coconut source)
                pass  #307 (line in Coconut source)
            else:  #307 (line in Coconut source)
                _coconut.match_must_be_total(_coconut.tuple_leftover(stack, stack if not _coconut.isinstance(stack, _coconut.tuple) else _coconut.typing.cast(_coconut.typing.NoReturn, None)))  #307 (line in Coconut source)
        _coconut.must_not_be_text(_coconut.matched_text((stack,)))  #310 (line in Coconut source)
        if _coconut.isinstance(stack, _coconut.abc.Sequence) and not _coconut.isinstance(stack, (_coconut.str, _coconut.bytes)) and _coconut.len(stack) == 0:  #310 (line in Coconut source)
            return out  #310 (line in Coconut source)
        _coconut.must_not_be_text(_coconut.matched_text((stack,)))  #311 (line in Coconut source)
        if _coconut.isinstance(stack, _coconut.abc.Sequence) and not _coconut.isinstance(stack, (_coconut.str, _coconut.bytes)) and _coconut.len(stack) == 2 and _coconut.bool():  #311 (line in Coconut source)
            _coconut_case_item_0 = stack[0]  # pyright: ignore[reportGeneralTypeIssues]  #311 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_0, _Empty)  #311 (line in Coconut source)
            _coconut_case_rest_0 = stack[1]  # pyright: ignore[reportGeneralTypeIssues]  #311 (line in Coconut source)
            return _fuse_parts(depth, _coconut_case_rest_0, out)  #311 (line in Coconut source)
        _coconut.must_not_be_text(_coconut.matched_text((stack,)))  #312 (line in Coconut source)
        if _coconut.isinstance(stack, _coconut.abc.Sequence) and not _coconut.isinstance(stack, (_coconut.str, _coconut.bytes)) and _coconut.len(stack) == 2 and _coconut.bool():  #312 (line in Coconut source)
            _coconut_case_item_1 = stack[0]  # pyright: ignore[reportGeneralTypeIssues]  #312 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_1, _Cat)  #312 (line in Coconut source)
            left = _coconut_case_item_1.left  #312 (line in Coconut source)
            right = _coconut_case_item_1.right  #312 (line in Coconut source)
            _coconut_case_rest_1 = stack[1]  # pyright: ignore[reportGeneralTypeIssues]  #312 (line in Coconut source)
            return _fuse_parts(  #312 (line in Coconut source)
                depth, (left, (right, _coconut_case_rest_1)), out)  #313 (line in Coconut source)
        _coconut.must_not_be_text(_coconut.matched_text((stack,)))  #315 (line in Coconut source)
        _coconut_case_item_2 = stack  #315 (line in Coconut source)
        _coconut.must_not_be_text(_coconut.matched_text((out,)))  #315 (line in Coconut source)
        _coconut_case_item_3 = out  #315 (line in Coconut source)
        if _coconut.bool():  #315 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_2, _coconut.abc.Sequence) and not _coconut.isinstance(_coconut_case_item_2, (_coconut.str, _coconut.bytes))  #315 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_2) == 2  #315 (line in Coconut source)
            _coconut_case_item_4 = _coconut_case_item_2[0]  # pyright: ignore[reportGeneralTypeIssues]  #315 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_4, _Text)  #315 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_3, _coconut.abc.Sequence) and not _coconut.isinstance(_coconut_case_item_3, (_coconut.str, _coconut.bytes))  #315 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_3) == 2  #315 (line in Coconut source)
            _coconut_case_item_5 = _coconut_case_item_3[0]  # pyright: ignore[reportGeneralTypeIssues]  #315 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_5, _Text)  #315 (line in Coconut source)
            b = _coconut_case_item_4.text  #315 (line in Coconut source)
            _coconut_case_rest_2 = _coconut_case_item_2[1]  # pyright: ignore[reportGeneralTypeIssues]  #315 (line in Coconut source)
            a = _coconut_case_item_5.text  #315 (line in Coconut source)
            _coconut_case_out_0 = _coconut_case_item_3[1]  # pyright: ignore[reportGeneralTypeIssues]  #315 (line in Coconut source)
            return _fuse_parts(  #315 (line in Coconut source)
                depth, _coconut_case_rest_2, (_Text(a + b), _coconut_case_out_0))  #316 (line in Coconut source)
        _coconut.must_not_be_text(_coconut.matched_text((stack,)))  #318 (line in Coconut source)
        if _coconut.isinstance(stack, _coconut.abc.Sequence) and not _coconut.isinstance(stack, (_coconut.str, _coconut.bytes)) and _coconut.len(stack) == 2:  #318 (line in Coconut source)
            part = _coconut_case_out_1 = _coconut_sentinel  #318 (line in Coconut source)
            _coconut_case_rest_3 = stack[1]  # pyright: ignore[reportGeneralTypeIssues]  #318 (line in Coconut source)
            return _fuse_parts(  #318 (line in Coconut source)
                depth, _coconut_case_rest_3, (_fuse_inside(part) if (_coconut.isinstance)(depth, Deep) else part, _coconut_case_out_1))  #319 (line in Coconut source)


        raise _coconut.NotImplementedError  #307 (line in Coconut source)
else:  #307 (line in Coconut source)
    @_coconut_tco  #307 (line in Coconut source)
    @_coconut_match_params('2 depth, stack, out', {"depth": 'FusionDepth', "stack": 'T.Any', "out": 'T.Any', "return": 'T.Any'})  #307 (line in Coconut source)
    def _fuse_parts(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #307 (line in Coconut source)
        """Goes through a stack of docs in order, adding them to out (reversed)."""  #307 (line in Coconut source)
        while True:  #307 (line in Coconut source)

            _coconut_match_check_1 = False  # type: _coconut.bool  #307 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #307 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #307 (line in Coconut source)
            _coconut_match_kwargs_store = _coconut_match_kwargs  #307 (line in Coconut source)
            if not _coconut_match_check_1:  #310 (line in Coconut source)
                if not TYPE_CHECKING:  #310 (line in Coconut source)
                    _coconut_case_fact_0 = (_coconut.len(_coconut_match_args[1]) if (_coconut.isinstance(_coconut_match_args[1], _coconut.tuple) or _coconut.isinstance(_coconut_match_args[1], _coconut.list) or _coconut.isinstance(_coconut_match_args[1], _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_args[1], "ndim", 1) != 0)) else -1) if 2 <= _coconut_match_args_len <= 3 else -1  #310 (line in Coconut source)
                if TYPE_CHECKING or _coconut_case_fact_0 == 0:  #310 (line in Coconut source)
                    _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #310 (line in Coconut source)
                    if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 2) != ("out" in _coconut_match_kwargs)):  #310 (line in Coconut source)
                        _coconut_match_temp_6 = _coconut_match_args[1]  #310 (line in Coconut source)
                        _coconut_match_temp_7 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("out")  #310 (line in Coconut source)
                        if ((_coconut.isinstance(_coconut_match_temp_6, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_6, _coconut.list) or _coconut.isinstance(_coconut_match_temp_6, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_6, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_6) == 0):  #310 (line in Coconut source)
                            _coconut_match_set_name_out = _coconut_match_temp_7  #310 (line in Coconut source)
                            if not _coconut_match_kwargs:  #310 (line in Coconut source)
                                _coconut_match_check_1 = True  #310 (line in Coconut source)
                    if _coconut_match_check_1:  #310 (line in Coconut source)
                        out = _coconut_match_set_name_out  #310 (line in Coconut source)
                        if _coconut_match_check_1 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_6, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_6, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_6, _coconut.str_like_types)):  #310 (line in Coconut source)
                            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case(_, (), out)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #310 (line in Coconut source)

                        return out  #310 (line in Coconut source)

            if not _coconut_match_check_1:  #311 (line in Coconut source)
                if TYPE_CHECKING or _coconut_case_fact_0 == 2:  #311 (line in Coconut source)
                    _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #311 (line in Coconut source)
                    if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ("depth" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 2) != ("out" in _coconut_match_kwargs)):  #311 (line in Coconut source)
                        _coconut_match_set_name_depth = _coconut_match_args[0]  #311 (line in Coconut source)
                        _coconut_match_temp_8 = _coconut_match_args[1]  #311 (line in Coconut source)
                        _coconut_match_temp_9 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("out")  #311 (line in Coconut source)
                        if ((_coconut.isinstance(_coconut_match_temp_8, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_8, _coconut.list) or _coconut.isinstance(_coconut_match_temp_8, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_8, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_8) == 2):  #311 (line in Coconut source)
                            _coconut_match_temp_10 = _coconut_match_temp_8[0]  #311 (line in Coconut source)
                            _coconut_match_set_name_rest = _coconut_match_temp_8[1]  #311 (line in Coconut source)
                            _coconut_match_set_name_out = _coconut_match_temp_9  #311 (line in Coconut source)
                            if _coconut.isinstance(_coconut_match_temp_10, _Empty):  #311 (line in Coconut source)
                                _coconut_match_temp_11 = _coconut_match_temp_10 if _coconut_type(_coconut_match_temp_10) is _Empty and _coconut.len(_coconut_match_temp_10) == 0 else _coconut_match_data_fields(_coconut_match_temp_10, _Empty, '_Empty', 0)  #311 (line in Coconut source)
                                if _coconut_match_temp_11 is not None:  #311 (line in Coconut source)
                                    if not _coconut_match_kwargs:  #311 (line in Coconut source)
                                        _coconut_match_check_1 = True  #311 (line in Coconut source)
                    if _coconut_match_check_1:  #311 (line in Coconut source)
                        depth = _coconut_match_set_name_depth  #311 (line in Coconut source)
                        rest = _coconut_match_set_name_rest  #311 (line in Coconut source)
                        out = _coconut_match_set_name_out  #311 (line in Coconut source)
                        if _coconut_match_check_1 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_8, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_8, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_8, _coconut.str_like_types)):  #311 (line in Coconut source)
                            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case(depth, (_Empty(), rest), out)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #311 (line in Coconut source)

                        try:  #311 (line in Coconut source)
                            _coconut_tre_check_0 = _fuse_parts is _coconut_recursive_func_1  #311 (line in Coconut source)
                        except _coconut.NameError:  #311 (line in Coconut source)
                            _coconut_tre_check_0 = False  #311 (line in Coconut source)
                        if not TYPE_CHECKING and _coconut_tre_check_0:  #311 (line in Coconut source)
                            (_coconut_match_args, _coconut_match_kwargs,) = (depth, rest, out,), {}  #311 (line in Coconut source)
                            continue  #311 (line in Coconut source)
                        else:  #311 (line in Coconut source)
                            return _coconut_tail_call_of(_fuse_parts)(depth, rest, out)  #311 (line in Coconut source)


            if not _coconut_match_check_1:  #312 (line in Coconut source)
                if TYPE_CHECKING or _coconut_case_fact_0 == 2:  #312 (line in Coconut source)
                    _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #312 (line in Coconut source)
                    if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ("depth" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 2) != ("out" in _coconut_match_kwargs)):  #312 (line in Coconut source)
                        _coconut_match_set_name_depth = _coconut_match_args[0]  #312 (line in Coconut source)
                        _coconut_match_temp_12 = _coconut_match_args[1]  #312 (line in Coconut source)
                        _coconut_match_temp_13 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("out")  #312 (line in Coconut source)
                        if ((_coconut.isinstance(_coconut_match_temp_12, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_12, _coconut.list) or _coconut.isinstance(_coconut_match_temp_12, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_12, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_12) == 2):  #312 (line in Coconut source)
                            _coconut_match_temp_14 = _coconut_match_temp_12[0]  #312 (line in Coconut source)
                            _coconut_match_set_name_rest = _coconut_match_temp_12[1]  #312 (line in Coconut source)
                            _coconut_match_set_name_out = _coconut_match_temp_13  #312 (line in Coconut source)
                            if _coconut.isinstance(_coconut_match_temp_14, _Cat):  #312 (line in Coconut source)
                                _coconut_match_temp_15 = _coconut_match_temp_14 if _coconut_type(_coconut_match_temp_14) is _Cat and _coconut.len(_coconut_match_temp_14) == 2 else _coconut_match_data_fields(_coconut_match_temp_14, _Cat, '_Cat', 2)  #312 (line in Coconut source)
                                if _coconut_match_temp_15 is not None:  #312 (line in Coconut source)
                                    _coconut_match_set_name_left = _coconut_match_temp_15[0]  #312 (line in Coconut source)
                                    _coconut_match_set_name_right = _coconut_match_temp_15[1]  #312 (line in Coconut source)
                                    if not _coconut_match_kwargs:  #312 (line in Coconut source)
                                        _coconut_match_check_1 = True  #312 (line in Coconut source)
                    if _coconut_match_check_1:  #312 (line in Coconut source)
                        depth = _coconut_match_set_name_depth  #312 (line in Coconut source)
                        left = _coconut_match_set_name_left  #312 (line in Coconut source)
                        right = _coconut_match_set_name_right  #312 (line in Coconut source)
                        rest = _coconut_match_set_name_rest  #312 (line in Coconut source)
                        out = _coconut_match_set_name_out  #312 (line in Coconut source)
                        if _coconut_match_check_1 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_12, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_12, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_12, _coconut.str_like_types)):  #312 (line in Coconut source)
                            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case(depth, (_Cat(left, right), rest), out)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #312 (line in Coconut source)

                        try:  #312 (line in Coconut source)
                            _coconut_tre_check_0 = _fuse_parts is _coconut_recursive_func_1  #312 (line in Coconut source)
                        except _coconut.NameError:  #312 (line in Coconut source)
                            _coconut_tre_check_0 = False  #312 (line in Coconut source)
                        if not TYPE_CHECKING and _coconut_tre_check_0:  #312 (line in Coconut source)
                            (_coconut_match_args, _coconut_match_kwargs,) = (depth, (left, (right, rest)), out,), {}  #312 (line in Coconut source)
                            continue  #312 (line in Coconut source)
                        else:  #312 (line in Coconut source)
                            return _coconut_tail_call_of(_fuse_parts)(  #312 (line in Coconut source)
                                depth, (left, (right, rest)), out)  #313 (line in Coconut source)


            if not _coconut_match_check_1:  #315 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #315 (line in Coconut source)
                if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("depth" not in _coconut_match_kwargs):  #315 (line in Coconut source)
                    _coconut_match_set_name_depth = _coconut_match_args[0]  #315 (line in Coconut source)
                    _coconut_match_temp_16 = _coconut_match_args[1]  #315 (line in Coconut source)
                    _coconut_match_temp_17 = _coconut_match_args[2]  #315 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_16, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_16, _coconut.list) or _coconut.isinstance(_coconut_match_temp_16, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_16, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_16) == 2) and ((_coconut.isinstance(_coconut_match_temp_17, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_17, _coconut.list) or _coconut.isinstance(_coconut_match_temp_17, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_17, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_17) == 2):  #315 (line in Coconut source)
                        _coconut_match_temp_18 = _coconut_match_temp_16[0]  #315 (line in Coconut source)
                        _coconut_match_set_name_rest = _coconut_match_temp_16[1]  #315 (line in Coconut source)
                        _coconut_match_temp_19 = _coconut_match_temp_17[0]  #315 (line in Coconut source)
                        _coconut_match_set_name_out = _coconut_match_temp_17[1]  #315 (line in Coconut source)
                        if (_coconut.isinstance(_coconut_match_temp_18, _Text)) and (_coconut.isinstance(_coconut_match_temp_19, _Text)):  #315 (line in Coconut source)
                            _coconut_match_temp_20 = _coconut_match_temp_18 if _coconut_type(_coconut_match_temp_18) is _Text and _coconut.len(_coconut_match_temp_18) == 1 else _coconut_match_data_fields(_coconut_match_temp_18, _Text, '_Text', 1)  #315 (line in Coconut source)
                            _coconut_match_temp_21 = _coconut_match_temp_19 if _coconut_type(_coconut_match_temp_19) is _Text and _coconut.len(_coconut_match_temp_19) == 1 else _coconut_match_data_fields(_coconut_match_temp_19, _Text, '_Text', 1)  #315 (line in Coconut source)
                            if (_coconut_match_temp_20 is not None) and (_coconut_match_temp_21 is not None):  #315 (line in Coconut source)
                                _coconut_match_set_name_b = _coconut_match_temp_20[0]  #315 (line in Coconut source)
                                _coconut_match_set_name_a = _coconut_match_temp_21[0]  #315 (line in Coconut source)
                                if not _coconut_match_kwargs:  #315 (line in Coconut source)
                                    _coconut_match_check_1 = True  #315 (line in Coconut source)
                if _coconut_match_check_1:  #315 (line in Coconut source)
                    depth = _coconut_match_set_name_depth  #315 (line in Coconut source)
                    b = _coconut_match_set_name_b  #315 (line in Coconut source)
                    rest = _coconut_match_set_name_rest  #315 (line in Coconut source)
                    a = _coconut_match_set_name_a  #315 (line in Coconut source)
                    out = _coconut_match_set_name_out  #315 (line in Coconut source)
                    if _coconut_match_check_1 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_16, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_16, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_16, _coconut.str_like_types) or not (_coconut.isinstance(_coconut_match_temp_17, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_17, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_17, _coconut.str_like_types)):  #315 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case(depth, (_Text(b), rest), (_Text(a), out))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #315 (line in Coconut source)

                    try:  #315 (line in Coconut source)
                        _coconut_tre_check_0 = _fuse_parts is _coconut_recursive_func_1  #315 (line in Coconut source)
                    except _coconut.NameError:  #315 (line in Coconut source)
                        _coconut_tre_check_0 = False  #315 (line in Coconut source)
                    if not TYPE_CHECKING and _coconut_tre_check_0:  #315 (line in Coconut source)
                        (_coconut_match_args, _coconut_match_kwargs,) = (  #315 (line in Coconut source)
                            depth, rest, (_Text(a + b), out),), {}  #316 (line in Coconut source)
                        continue  #315 (line in Coconut source)
                    else:  #315 (line in Coconut source)
                        return _coconut_tail_call_of(_fuse_parts)(  #315 (line in Coconut source)
                            depth, rest, (_Text(a + b), out))  #316 (line in Coconut source)


            if not _coconut_match_check_1:  #318 (line in Coconut source)
                if TYPE_CHECKING or _coconut_case_fact_0 == 2:  #318 (line in Coconut source)
                    _coconut_match_kwargs = _coconut_match_kwargs_store  #318 (line in Coconut source)
                    if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ("depth" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 2) != ("out" in _coconut_match_kwargs)):  #318 (line in Coconut source)
                        _coconut_match_set_name_depth = _coconut_match_args[0]  #318 (line in Coconut source)
                        _coconut_match_temp_22 = _coconut_match_args[1]  #318 (line in Coconut source)
                        _coconut_match_temp_23 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("out")  #318 (line in Coconut source)
                        if ((_coconut.isinstance(_coconut_match_temp_22, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_22, _coconut.list) or _coconut.isinstance(_coconut_match_temp_22, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_22, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_22) == 2):  #318 (line in Coconut source)
                            _coconut_match_set_name_part = _coconut_match_temp_22[0]  #318 (line in Coconut source)
                            _coconut_match_set_name_rest = _coconut_match_temp_22[1]  #318 (line in Coconut source)
                            _coconut_match_set_name_out = _coconut_match_temp_23  #318 (line in Coconut source)
                            if not _coconut_match_kwargs:  #318 (line in Coconut source)
                                _coconut_match_check_1 = True  #318 (line in Coconut source)
                    if _coconut_match_check_1:  #318 (line in Coconut source)
                        depth = _coconut_match_set_name_depth  #318 (line in Coconut source)
                        part = _coconut_match_set_name_part  #318 (line in Coconut source)
                        rest = _coconut_match_set_name_rest  #318 (line in Coconut source)
                        out = _coconut_match_set_name_out  #318 (line in Coconut source)
                        if _coconut_match_check_1 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_22, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_22, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_22, _coconut.str_like_types)):  #318 (line in Coconut source)
                            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case(depth, (part, rest), out)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #318 (line in Coconut source)

                        try:  #318 (line in Coconut source)
                            _coconut_tre_check_0 = _fuse_parts is _coconut_recursive_func_1  #318 (line in Coconut source)
                        except _coconut.NameError:  #318 (line in Coconut source)
                            _coconut_tre_check_0 = False  #318 (line in Coconut source)
                        if not TYPE_CHECKING and _coconut_tre_check_0:  #318 (line in Coconut source)
                            (_coconut_match_args, _coconut_match_kwargs,) = (  #318 (line in Coconut source)
                                depth, rest, (_fuse_inside(part) if (_coconut.isinstance)(depth, Deep) else part, out),), {}  #319 (line in Coconut source)
                            continue  #318 (line in Coconut source)
                        else:  #318 (line in Coconut source)
                            return _coconut_tail_call_of(_fuse_parts)(  #318 (line in Coconut source)
                                depth, rest, (_fuse_inside(part) if (_coconut.isinstance)(depth, Deep) else part, out))  #319 (line in Coconut source)




            if _coconut_match_check_1 is False:  #307 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def _fuse_parts', _coconut_match_args, _coconut_match_kwargs)  #307 (line in Coconut source)
            return None  #307 (line in Coconut source)

    _coconut_recursive_func_1 = _fuse_parts  #307 (line in Coconut source)



if TYPE_CHECKING:  #323 (line in Coconut source)
    def _fuse_inside(doc: Doc) -> Doc:  #323 (line in Coconut source)

        if _coconut.isinstance(doc, _Nest):  #325 (line in Coconut source)
            i = doc.indent  #325 (line in Coconut source)
            _coconut_case_doc_0 = doc.doc  #325 (line in Coconut source)
            return _Nest(i, fuse(Deep(), _coconut_case_doc_0))  #325 (line in Coconut source)
        if _coconut.isinstance(doc, _FlatAlt):  #326 (line in Coconut source)
            default = doc.default  #326 (line in Coconut source)
            _coconut_case_flat_0 = doc.flat  #326 (line in Coconut source)
            return _FlatAlt(fuse(Deep(), default), fuse(Deep(), _coconut_case_flat_0))  #326 (line in Coconut source)
        if _coconut.isinstance(doc, _Union):  #327 (line in Coconut source)
            _coconut_case_flat_1 = doc.flat  #327 (line in Coconut source)
            broken = doc.broken  #327 (line in Coconut source)
            return _Union(fuse(Deep(), _coconut_case_flat_1), fuse(Deep(), broken))  #327 (line in Coconut source)
        if _coconut.isinstance(doc, _Annotated):  #328 (line in Coconut source)
            ann = doc.ann  #328 (line in Coconut source)
            _coconut_case_doc_1 = doc.doc  #328 (line in Coconut source)
            return _Annotated(ann, fuse(Deep(), _coconut_case_doc_1))  #328 (line in Coconut source)
        if _coconut.isinstance(doc, _Alter):  #329 (line in Coconut source)
            _coconut_case_func_0 = doc.func  #329 (line in Coconut source)
            _coconut_case_doc_2 = doc.doc  #329 (line in Coconut source)
            return _Alter(_coconut_case_func_0, fuse(Deep(), _coconut_case_doc_2))  #329 (line in Coconut source)
        if _coconut.isinstance(doc, _Column):  #330 (line in Coconut source)
            _coconut_case_func_1 = doc.func  #330 (line in Coconut source)
            return _Column(_coconut_base_compose(_coconut_case_func_1, (_coconut_partial(fuse, Deep()), 0, False)))  #330 (line in Coconut source)
        if _coconut.isinstance(doc, _Nesting):  #331 (line in Coconut source)
            _coconut_case_func_2 = doc.func  #331 (line in Coconut source)
            return _Nesting(_coconut_base_compose(_coconut_case_func_2, (_coconut_partial(fuse, Deep()), 0, False)))  #331 (line in Coconut source)
        if _coconut.isinstance(doc, _WithPageWidth):  #332 (line in Coconut source)
            _coconut_case_func_3 = doc.func  #332 (line in Coconut source)
            return _WithPageWidth(_coconut_base_compose(_coconut_case_func_3, (_coconut_partial(fuse, Deep()), 0, False)))  #332 (line in Coconut source)
        return doc  #333 (line in Coconut source)


else:  #323 (line in Coconut source)
    @_coconut_match_params('0 doc', {"doc": 'Doc', "return": 'Doc'})  #323 (line in Coconut source)
    def _fuse_inside(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #323 (line in Coconut source)

        _coconut_match_check_2 = False  # type: _coconut.bool  #323 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #323 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #323 (line in Coconut source)
        if not _coconut_match_check_2:  #325 (line in Coconut source)
            if _coconut_match_args_len == 1:  #325 (line in Coconut source)
                _coconut_match_temp_24 = _coconut_match_args[0]  #325 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_24, _Nest):  #325 (line in Coconut source)
                    _coconut_match_temp_25 = _coconut_match_temp_24 if _coconut_type(_coconut_match_temp_24) is _Nest and _coconut.len(_coconut_match_temp_24) == 2 else _coconut_match_data_fields(_coconut_match_temp_24, _Nest, '_Nest', 2)  #325 (line in Coconut source)
                    if _coconut_match_temp_25 is not None:  #325 (line in Coconut source)
                        _coconut_match_set_name_i = _coconut_match_temp_25[0]  #325 (line in Coconut source)
                        _coconut_match_set_name_doc = _coconut_match_temp_25[1]  #325 (line in Coconut source)
                        if not _coconut_match_kwargs:  #325 (line in Coconut source)
                            _coconut_match_check_2 = True  #325 (line in Coconut source)
            if _coconut_match_check_2:  #325 (line in Coconut source)
                i = _coconut_match_set_name_i  #325 (line in Coconut source)
                doc = _coconut_match_set_name_doc  #325 (line in Coconut source)

                return _Nest(i, fuse(Deep(), doc))  #325 (line in Coconut source)

        if not _coconut_match_check_2:  #326 (line in Coconut source)
            if _coconut_match_args_len == 1:  #326 (line in Coconut source)
                _coconut_match_temp_26 = _coconut_match_args[0]  #326 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_26, _FlatAlt):  #326 (line in Coconut source)
                    _coconut_match_temp_27 = _coconut_match_temp_26 if _coconut_type(_coconut_match_temp_26) is _FlatAlt and _coconut.len(_coconut_match_temp_26) == 2 else _coconut_match_data_fields(_coconut_match_temp_26, _FlatAlt, '_FlatAlt', 2)  #326 (line in Coconut source)
                    if _coconut_match_temp_27 is not None:  #326 (line in Coconut source)
                        _coconut_match_set_name_default = _coconut_match_temp_27[0]  #326 (line in Coconut source)
                        _coconut_match_set_name_flat = _coconut_match_temp_27[1]  #326 (line in Coconut source)
                        if not _coconut_match_kwargs:  #326 (line in Coconut source)
                            _coconut_match_check_2 = True  #326 (line in Coconut source)
            if _coconut_match_check_2:  #326 (line in Coconut source)
                default = _coconut_match_set_name_default  #326 (line in Coconut source)
                flat = _coconut_match_set_name_flat  #326 (line in Coconut source)

                return _FlatAlt(fuse(Deep(), default), fuse(Deep(), flat))  #326 (line in Coconut source)

        if not _coconut_match_check_2:  #327 (line in Coconut source)
            if _coconut_match_args_len == 1:  #327 (line in Coconut source)
                _coconut_match_temp_28 = _coconut_match_args[0]  #327 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_28, _Union):  #327 (line in Coconut source)
                    _coconut_match_temp_29 = _coconut_match_temp_28 if _coconut_type(_coconut_match_temp_28) is _Union and _coconut.len(_coconut_match_temp_28) == 2 else _coconut_match_data_fields(_coconut_match_temp_28, _Union, '_Union', 2)  #327 (line in Coconut source)
                    if _coconut_match_temp_29 is not None:  #327 (line in Coconut source)
                        _coconut_match_set_name_flat = _coconut_match_temp_29[0]  #327 (line in Coconut source)
                        _coconut_match_set_name_broken = _coconut_match_temp_29[1]  #327 (line in Coconut source)
                        if not _coconut_match_kwargs:  #327 (line in Coconut source)
                            _coconut_match_check_2 = True  #327 (line in Coconut source)
            if _coconut_match_check_2:  #327 (line in Coconut source)
                flat = _coconut_match_set_name_flat  #327 (line in Coconut source)
                broken = _coconut_match_set_name_broken  #327 (line in Coconut source)

                return _Union(fuse(Deep(), flat), fuse(Deep(), broken))  #327 (line in Coconut source)

        if not _coconut_match_check_2:  #328 (line in Coconut source)
            if _coconut_match_args_len == 1:  #328 (line in Coconut source)
                _coconut_match_temp_30 = _coconut_match_args[0]  #328 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_30, _Annotated):  #328 (line in Coconut source)
                    _coconut_match_temp_31 = _coconut_match_temp_30 if _coconut_type(_coconut_match_temp_30) is _Annotated and _coconut.len(_coconut_match_temp_30) == 2 else _coconut_match_data_fields(_coconut_match_temp_30, _Annotated, '_Annotated', 2)  #328 (line in Coconut source)
                    if _coconut_match_temp_31 is not None:  #328 (line in Coconut source)
                        _coconut_match_set_name_ann = _coconut_match_temp_31[0]  #328 (line in Coconut source)
                        _coconut_match_set_name_doc = _coconut_match_temp_31[1]  #328 (line in Coconut source)
                        if not _coconut_match_kwargs:  #328 (line in Coconut source)
                            _coconut_match_check_2 = True  #328 (line in Coconut source)
            if _coconut_match_check_2:  #328 (line in Coconut source)
                ann = _coconut_match_set_name_ann  #328 (line in Coconut source)
                doc = _coconut_match_set_name_doc  #328 (line in Coconut source)

                return _Annotated(ann, fuse(Deep(), doc))  #328 (line in Coconut source)

        if not _coconut_match_check_2:  #329 (line in Coconut source)
            if _coconut_match_args_len == 1:  #329 (line in Coconut source)
                _coconut_match_temp_32 = _coconut_match_args[0]  #329 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_32, _Alter):  #329 (line in Coconut source)
                    _coconut_match_temp_33 = _coconut_match_temp_32 if _coconut_type(_coconut_match_temp_32) is _Alter and _coconut.len(_coconut_match_temp_32) == 2 else _coconut_match_data_fields(_coconut_match_temp_32, _Alter, '_Alter', 2)  #329 (line in Coconut source)
                    if _coconut_match_temp_33 is not None:  #329 (line in Coconut source)
                        _coconut_match_set_name_func = _coconut_match_temp_33[0]  #329 (line in Coconut source)
                        _coconut_match_set_name_doc = _coconut_match_temp_33[1]  #329 (line in Coconut source)
                        if not _coconut_match_kwargs:  #329 (line in Coconut source)
                            _coconut_match_check_2 = True  #329 (line in Coconut source)
            if _coconut_match_check_2:  #329 (line in Coconut source)
                func = _coconut_match_set_name_func  #329 (line in Coconut source)
                doc = _coconut_match_set_name_doc  #329 (line in Coconut source)

                return _Alter(func, fuse(Deep(), doc))  #329 (line in Coconut source)

        if not _coconut_match_check_2:  #330 (line in Coconut source)
            if _coconut_match_args_len == 1:  #330 (line in Coconut source)
                _coconut_match_temp_34 = _coconut_match_args[0]  #330 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_34, _Column):  #330 (line in Coconut source)
                    _coconut_match_temp_35 = _coconut_match_temp_34 if _coconut_type(_coconut_match_temp_34) is _Column and _coconut.len(_coconut_match_temp_34) == 1 else _coconut_match_data_fields(_coconut_match_temp_34, _Column, '_Column', 1)  #330 (line in Coconut source)
                    if _coconut_match_temp_35 is not None:  #330 (line in Coconut source)
                        _coconut_match_set_name_func = _coconut_match_temp_35[0]  #330 (line in Coconut source)
                        if not _coconut_match_kwargs:  #330 (line in Coconut source)
                            _coconut_match_check_2 = True  #330 (line in Coconut source)
            if _coconut_match_check_2:  #330 (line in Coconut source)
                func = _coconut_match_set_name_func  #330 (line in Coconut source)

                return _Column(_coconut_base_compose(func, (_coconut_partial(fuse, Deep()), 0, False)))  #330 (line in Coconut source)

        if not _coconut_match_check_2:  #331 (line in Coconut source)
            if _coconut_match_args_len == 1:  #331 (line in Coconut source)
                _coconut_match_temp_36 = _coconut_match_args[0]  #331 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_36, _Nesting):  #331 (line in Coconut source)
                    _coconut_match_temp_37 = _coconut_match_temp_36 if _coconut_type(_coconut_match_temp_36) is _Nesting and _coconut.len(_coconut_match_temp_36) == 1 else _coconut_match_data_fields(_coconut_match_temp_36, _Nesting, '_Nesting', 1)  #331 (line in Coconut source)
                    if _coconut_match_temp_37 is not None:  #331 (line in Coconut source)
                        _coconut_match_set_name_func = _coconut_match_temp_37[0]  #331 (line in Coconut source)
                        if not _coconut_match_kwargs:  #331 (line in Coconut source)
                            _coconut_match_check_2 = True  #331 (line in Coconut source)
            if _coconut_match_check_2:  #331 (line in Coconut source)
                func = _coconut_match_set_name_func  #331 (line in Coconut source)

                return _Nesting(_coconut_base_compose(func, (_coconut_partial(fuse, Deep()), 0, False)))  #331 (line in Coconut source)

        if not _coconut_match_check_2:  #332 (line in Coconut source)
            if _coconut_match_args_len == 1:  #332 (line in Coconut source)
                _coconut_match_temp_38 = _coconut_match_args[0]  #332 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_38, _WithPageWidth):  #332 (line in Coconut source)
                    _coconut_match_temp_39 = _coconut_match_temp_38 if _coconut_type(_coconut_match_temp_38) is _WithPageWidth and _coconut.len(_coconut_match_temp_38) == 1 else _coconut_match_data_fields(_coconut_match_temp_38, _WithPageWidth, '_WithPageWidth', 1)  #332 (line in Coconut source)
                    if _coconut_match_temp_39 is not None:  #332 (line in Coconut source)
                        _coconut_match_set_name_func = _coconut_match_temp_39[0]  #332 (line in Coconut source)
                        if not _coconut_match_kwargs:  #332 (line in Coconut source)
                            _coconut_match_check_2 = True  #332 (line in Coconut source)
            if _coconut_match_check_2:  #332 (line in Coconut source)
                func = _coconut_match_set_name_func  #332 (line in Coconut source)

                return _WithPageWidth(_coconut_base_compose(func, (_coconut_partial(fuse, Deep()), 0, False)))  #332 (line in Coconut source)

        if not _coconut_match_check_2:  #333 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("doc" in _coconut_match_kwargs)):  #333 (line in Coconut source)
                _coconut_match_temp_40 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("doc")  #333 (line in Coconut source)
                _coconut_match_set_name_doc = _coconut_match_temp_40  #333 (line in Coconut source)
                if not _coconut_match_kwargs:  #333 (line in Coconut source)
                    _coconut_match_check_2 = True  #333 (line in Coconut source)
            if _coconut_match_check_2:  #333 (line in Coconut source)
                doc = _coconut_match_set_name_doc  #333 (line in Coconut source)

                return doc  #333 (line in Coconut source)



        if _coconut_match_check_2 is False:  #323 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _fuse_inside', _coconut_match_args, _coconut_match_kwargs)  #323 (line in Coconut source)




def _unreversed(parts: T.Any) -> Doc:  #336 (line in Coconut source)
    """The docs in a reversed cons list, concatenated in order."""  #337 (line in Coconut source)
    _coconut_where_docs_0 = (  #339 (line in Coconut source)
        (tuple)(  #344 (line in Coconut source)
        [_coconut_obj[0] for _coconut_obj in  #343 (line in Coconut source)
        (takewhile)(bool,  #342 (line in Coconut source)
        (iterate)(_coconut.operator.itemgetter((1)), parts))]))  #341 (line in Coconut source)


    return reduce(lambda right, left: _Cat(left, right), _coconut_where_docs_0) if _coconut_where_docs_0 else _Empty()  #338 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_unreversed)  #336 (line in Coconut source)


def concatWith(func: _coconut.typing.Callable[[Doc, Doc], Doc], docs: _coconut.typing.Iterable[T.Any]) -> Doc:  #348 (line in Coconut source)
    """
    concatWith :: Foldable t => (Doc ann -> Doc ann -> Doc ann) -> t (Doc ann) -> Doc ann
    """  #351 (line in Coconut source)
    _coconut_where_ds_0 = _builtins.list(map(_doc, docs))  #353 (line in Coconut source)


    return reduce(func, _coconut_where_ds_0) if _coconut_where_ds_0 else _Empty()  #352 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(concatWith)  #348 (line in Coconut source)


@_coconut_tco  #356 (line in Coconut source)
def hsep(docs: _coconut.typing.Iterable[T.Any]) -> Doc:  #356 (line in Coconut source)
    """
    hsep :: [Doc ann] -> Doc ann
    -- docs separated by spaces
    """  #360 (line in Coconut source)
    return _coconut_tail_call_of(concatWith)((_coconut_op_U3c_U2b_U3e), docs)  #361 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(hsep)  #356 (line in Coconut source)


@_coconut_tco  #364 (line in Coconut source)
def vsep(docs: _coconut.typing.Iterable[T.Any]) -> Doc:  #364 (line in Coconut source)
    """
    vsep :: [Doc ann] -> Doc ann
    -- docs separated by lines (spaces when grouped)
    """  #368 (line in Coconut source)
    return _coconut_tail_call_of(concatWith)(_coconut_complex_partial(_cat, {1: line}, 3, ()), docs)  #369 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(vsep)  #364 (line in Coconut source)


@_coconut_tco  #372 (line in Coconut source)
def fillSep(docs: _coconut.typing.Iterable[T.Any]) -> Doc:  #372 (line in Coconut source)
    """
    fillSep :: [Doc ann] -> Doc ann
    -- docs separated by softlines: as many on each line as fit
    """  #376 (line in Coconut source)
    return _coconut_tail_call_of(concatWith)(_coconut_complex_partial(_cat, {1: softline}, 3, ()), docs)  #377 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fillSep)  #372 (line in Coconut source)


@_coconut_tco  #380 (line in Coconut source)
def sep(docs: _coconut.typing.Iterable[T.Any]) -> Doc:  #380 (line in Coconut source)
    """
    sep :: [Doc ann] -> Doc ann
    -- hsep if it fits, else vsep
    """  #384 (line in Coconut source)
    return _coconut_tail_call_of((group))(vsep(docs))  #385 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(sep)  #380 (line in Coconut source)


@_coconut_tco  #388 (line in Coconut source)
def hcat(docs: _coconut.typing.Iterable[T.Any]) -> Doc:  #388 (line in Coconut source)
    """
    hcat :: [Doc ann] -> Doc ann
    """  #391 (line in Coconut source)
    return _coconut_tail_call_of(concatWith)(_Cat, docs)  #392 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(hcat)  #388 (line in Coconut source)


@_coconut_tco  #395 (line in Coconut source)
def vcat(docs: _coconut.typing.Iterable[T.Any]) -> Doc:  #395 (line in Coconut source)
    """
    vcat :: [Doc ann] -> Doc ann
    -- docs separated by line's (nothing when grouped)
    """  #399 (line in Coconut source)
    return _coconut_tail_call_of(concatWith)(_coconut_complex_partial(_cat, {1: line_}, 3, ()), docs)  #400 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(vcat)  #395 (line in Coconut source)


@_coconut_tco  #403 (line in Coconut source)
def fillCat(docs: _coconut.typing.Iterable[T.Any]) -> Doc:  #403 (line in Coconut source)
    """
    fillCat :: [Doc ann] -> Doc ann
    """  #406 (line in Coconut source)
    return _coconut_tail_call_of(concatWith)(_coconut_complex_partial(_cat, {1: softline_}, 3, ()), docs)  #407 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fillCat)  #403 (line in Coconut source)


@_coconut_tco  #410 (line in Coconut source)
def cat(docs: _coconut.typing.Iterable[T.Any]) -> Doc:  #410 (line in Coconut source)
    """
    cat :: [Doc ann] -> Doc ann
    -- hcat if it fits, else vcat
    """  #414 (line in Coconut source)
    return _coconut_tail_call_of((group))(vcat(docs))  #415 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(cat)  #410 (line in Coconut source)


def punctuate(p: T.Any, docs: _coconut.typing.Iterable[T.Any]) -> T.List[Doc]:  #418 (line in Coconut source)
    """
    punctuate :: Doc ann -> [Doc ann] -> [Doc ann]
    -- p appended to every doc but the last
    """  #422 (line in Coconut source)
    _coconut_where_ds_1 = _builtins.list(map(_doc, docs))  #424 (line in Coconut source)


    return [_cat(d, p) if i < len(_coconut_where_ds_1) - 1 else d for i, d in enumerate(_coconut_where_ds_1)]  #423 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(punctuate)  #418 (line in Coconut source)


@_coconut_tco  #427 (line in Coconut source)
def enclose(l: T.Any, r: T.Any, doc: T.Any) -> Doc:  #427 (line in Coconut source)
    """
    enclose :: Doc ann -> Doc ann -> Doc ann -> Doc ann
    """  #430 (line in Coconut source)
    return _coconut_tail_call_of(_cat)(l, doc, r)  #431 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(enclose)  #427 (line in Coconut source)


@_coconut_tco  #434 (line in Coconut source)
def surround(doc: T.Any, l: T.Any, r: T.Any) -> Doc:  #434 (line in Coconut source)
    """
    surround :: Doc ann -> Doc ann -> Doc ann -> Doc ann
    """  #437 (line in Coconut source)
    return _coconut_tail_call_of(_cat)(l, doc, r)  #438 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(surround)  #434 (line in Coconut source)


@_coconut_tco  #441 (line in Coconut source)
def encloseSep(l: T.Any, r: T.Any, s: T.Any, docs: _coconut.typing.Iterable[T.Any]) -> Doc:  #441 (line in Coconut source)
    """
    encloseSep :: Doc ann -> Doc ann -> Doc ann -> [Doc ann] -> Doc ann
    -- docs between l and r, with s before every doc but the first:
    --  "[1, 2, 3]" on one line, or with the separators lined up
    """  #446 (line in Coconut source)
    ds = _builtins.list(docs)  #447 (line in Coconut source)
    if len(ds) <= 1:  #448 (line in Coconut source)
        return _coconut_tail_call_of(_cat)(l, hcat(ds), r)  #449 (line in Coconut source)
    return _coconut_tail_call_of(_cat)(  #450 (line in Coconut source)
        cat((_cat(sep_, d) for sep_, d in zip((l,) + (s,) * (len(ds) - 1), ds))), r)  #451 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(encloseSep)  #441 (line in Coconut source)


@_coconut_tco  #455 (line in Coconut source)
def list(docs: _coconut.typing.Iterable[T.Any]) -> Doc:  #455 (line in Coconut source)
    """
    list :: [Doc ann] -> Doc ann
    -- [a, b, c] on one line, or one item per line with leading commas
    """  #459 (line in Coconut source)
    return _coconut_tail_call_of((group))(encloseSep(flatAlt("[ ", "["), flatAlt(" ]", "]"), ", ", docs))  #460 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(list)  #455 (line in Coconut source)


@_coconut_tco  #463 (line in Coconut source)
def tupled(docs: _coconut.typing.Iterable[T.Any]) -> Doc:  #463 (line in Coconut source)
    """
    tupled :: [Doc ann] -> Doc ann
    -- (a, b, c) on one line, or one item per line with leading commas
    """  #467 (line in Coconut source)
    return _coconut_tail_call_of((group))(encloseSep(flatAlt("( ", "("), flatAlt(" )", ")"), ", ", docs))  #468 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(tupled)  #463 (line in Coconut source)


def plural(one: T.Any, many: T.Any, n: int) -> T.Any:  #471 (line in Coconut source)
    """
    plural :: (Num amount, Eq amount) => doc -> doc -> amount -> doc
    """  #474 (line in Coconut source)
    return one if n == 1 else many  #475 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(plural)  #471 (line in Coconut source)


@_coconut_tco  #478 (line in Coconut source)
def squotes(doc: T.Any) -> Doc:  #478 (line in Coconut source)
    return _coconut_tail_call_of(enclose)("'", "'", doc)  #478 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(squotes)  #478 (line in Coconut source)


@_coconut_tco  #479 (line in Coconut source)
def dquotes(doc: T.Any) -> Doc:  #479 (line in Coconut source)
    return _coconut_tail_call_of(enclose)('"', '"', doc)  #479 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(dquotes)  #479 (line in Coconut source)


@_coconut_tco  #480 (line in Coconut source)
def parens(doc: T.Any) -> Doc:  #480 (line in Coconut source)
    return _coconut_tail_call_of(enclose)("(", ")", doc)  #480 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(parens)  #480 (line in Coconut source)


@_coconut_tco  #481 (line in Coconut source)
def angles(doc: T.Any) -> Doc:  #481 (line in Coconut source)
    return _coconut_tail_call_of(enclose)("<", ">", doc)  #481 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(angles)  #481 (line in Coconut source)


@_coconut_tco  #482 (line in Coconut source)
def brackets(doc: T.Any) -> Doc:  #482 (line in Coconut source)
    return _coconut_tail_call_of(enclose)("[", "]", doc)  #482 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(brackets)  #482 (line in Coconut source)


@_coconut_tco  #483 (line in Coconut source)
def braces(doc: T.Any) -> Doc:  #483 (line in Coconut source)
    return _coconut_tail_call_of(enclose)("{", "}", doc)  #483 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(braces)  #483 (line in Coconut source)


lparen, rparen, langle, rangle, lbracket, rbracket, lbrace, rbrace = map(  #486 (line in Coconut source)
    _Text, "()<>[]{}")  #487 (line in Coconut source)
squote, dquote, semi, colon, comma, space, dot, slash, backslash, equals, pipe = map(  #489 (line in Coconut source)
    _Text, "'\";:, ./\\=|")  #490 (line in Coconut source)


# Annotations:


def annotate(ann: T.Any, doc: T.Any) -> Doc:  #497 (line in Coconut source)
    """
    annotate :: ann -> Doc ann -> Doc ann
    """  #500 (line in Coconut source)
    return _Annotated(ann, _doc(doc))  #501 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(annotate)  #497 (line in Coconut source)


def alterAnnotations(func: _coconut.typing.Callable[[T.Any], _coconut.typing.Sequence[T.Any]], doc: T.Any) -> Doc:  #504 (line in Coconut source)
    """
    alterAnnotations :: (ann -> [ann']) -> Doc ann -> Doc ann'
    """  #507 (line in Coconut source)
    return _Alter(func, _doc(doc))  #508 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(alterAnnotations)  #504 (line in Coconut source)


@_coconut_tco  #511 (line in Coconut source)
def unAnnotate(doc: T.Any) -> Doc:  #511 (line in Coconut source)
    """
    unAnnotate :: Doc ann -> Doc xxx
    """  #514 (line in Coconut source)
    return _coconut_tail_call_of(alterAnnotations)(const(()), doc)  #515 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(unAnnotate)  #511 (line in Coconut source)


@_coconut_tco  #518 (line in Coconut source)
def reAnnotate(func: _coconut.typing.Callable[[T.Any], T.Any], doc: T.Any) -> Doc:  #518 (line in Coconut source)
    """
    reAnnotate :: (ann -> ann') -> Doc ann -> Doc ann'
    """  #521 (line in Coconut source)
    return _coconut_tail_call_of(alterAnnotations)(lambda a: (func(a),), doc)  #522 (line in Coconut source)


# Layout:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(reAnnotate)  #518 (line in Coconut source)


class _coconut_union_PageWidth(_coconut.union_base):  #528 (line in Coconut source)
    """
    data PageWidth = AvailablePerLine Int Double | Unbounded
    """  #531 (line in Coconut source)
    __slots__ = ()  #528 (line in Coconut source)
    if TYPE_CHECKING:  #528 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[AvailablePerLine], _coconut.typing.Type[Unbounded]], ...]]'  #528 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_PageWidth]]'  #528 (line in Coconut source)
    else:  #528 (line in Coconut source)
        _coconut_union_variants = ('AvailablePerLine', 'Unbounded')  #528 (line in Coconut source)
if not TYPE_CHECKING: _coconut_union_PageWidth = _coconut.class_named(_coconut_py_str('PageWidth'))(_coconut_union_PageWidth)  #528 (line in Coconut source)
class AvailablePerLine(_coconut_union_PageWidth, _coconut.NamedTuple("AvailablePerLine", [("lineLength", 'int'), ("ribbonFraction", 'float')]), _coconut.union_variant):  #532 (line in Coconut source)
    __slots__ = ()  #532 (line in Coconut source)
    _coconut_is_data = True  #532 (line in Coconut source)
    __match_args__ = ('lineLength', 'ribbonFraction')  #532 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #532 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #532 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #532 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #532 (line in Coconut source)
    def __eq__(self, other):  #532 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #532 (line in Coconut source)
    def __hash__(self):  #532 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #532 (line in Coconut source)
    if not TYPE_CHECKING:  #532 (line in Coconut source)
        lineLength: int  #532 (line in Coconut source)
        ribbonFraction: float  #532 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #532 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #532 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #532 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #532 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #532 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (lineLength, ribbonFraction,) = _coconut.data_field_getters(2)  #532 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #532 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('lineLength', 'ribbonFraction'))  #532 (line in Coconut source)
class Unbounded(_coconut_union_PageWidth, _coconut.collections.namedtuple("Unbounded", ()), _coconut.union_variant):  #533 (line in Coconut source)
    __slots__ = ()  #533 (line in Coconut source)
    _coconut_is_data = True  #533 (line in Coconut source)
    __match_args__ = ()  #533 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #533 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #533 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #533 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #533 (line in Coconut source)
    def __eq__(self, other):  #533 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #533 (line in Coconut source)
    def __hash__(self):  #533 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #533 (line in Coconut source)
    if not TYPE_CHECKING:  #533 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #533 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #533 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #533 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #533 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #533 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #533 (line in Coconut source)



if TYPE_CHECKING:  #528 (line in Coconut source)
    PageWidth: _coconut.typing.TypeAlias = AvailablePerLine | Unbounded  #528 (line in Coconut source)
else:  #528 (line in Coconut source)
    _coconut_union_PageWidth.__union_variants__ = (AvailablePerLine, Unbounded)  #528 (line in Coconut source)
    _coconut_union_PageWidth.__union__ = _coconut_union_PageWidth  #528 (line in Coconut source)
    PageWidth = _coconut_union_PageWidth  #528 (line in Coconut source)

class LayoutOptions(_coconut.NamedTuple("LayoutOptions", [("layoutPageWidth", 'PageWidth')])):  #536 (line in Coconut source)
    __slots__ = ()  #536 (line in Coconut source)
    _coconut_is_data = True  #536 (line in Coconut source)
    __match_args__ = ('layoutPageWidth',)  #536 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #536 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #536 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #536 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #536 (line in Coconut source)
    def __eq__(self, other):  #536 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #536 (line in Coconut source)
    def __hash__(self):  #536 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #536 (line in Coconut source)
    if not TYPE_CHECKING:  #536 (line in Coconut source)
        layoutPageWidth: PageWidth  #536 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #536 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #536 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #536 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #536 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #536 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (layoutPageWidth,) = _coconut.data_field_getters(1)  #536 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #536 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('layoutPageWidth',))  #536 (line in Coconut source)

#: defaultLayoutOptions :: LayoutOptions
#: -- 80 columns
defaultLayoutOptions: LayoutOptions = LayoutOptions(AvailablePerLine(80, 1.0))  #540 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #540 (line in Coconut source)


class _coconut_union_SimpleDoc(_coconut.union_base):  #543 (line in Coconut source)
    """
    the elements of a SimpleDocStream, which here is a tuple of them
    """  #546 (line in Coconut source)
    __slots__ = ()  #543 (line in Coconut source)
    if TYPE_CHECKING:  #543 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[SText], _coconut.typing.Type[SLine], _coconut.typing.Type[SAnnPush], _coconut.typing.Type[SAnnPop]], ...]]'  #543 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_SimpleDoc]]'  #543 (line in Coconut source)
    else:  #543 (line in Coconut source)
        _coconut_union_variants = ('SText', 'SLine', 'SAnnPush', 'SAnnPop')  #543 (line in Coconut source)
if not TYPE_CHECKING: _coconut_union_SimpleDoc = _coconut.class_named(_coconut_py_str('SimpleDoc'))(_coconut_union_SimpleDoc)  #543 (line in Coconut source)
class SText(_coconut_union_SimpleDoc, _coconut.NamedTuple("SText", [("text", 'str')]), _coconut.union_variant):  #547 (line in Coconut source)
    __slots__ = ()  #547 (line in Coconut source)
    _coconut_is_data = True  #547 (line in Coconut source)
    __match_args__ = ('text',)  #547 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #547 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #547 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #547 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #547 (line in Coconut source)
    def __eq__(self, other):  #547 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #547 (line in Coconut source)
    def __hash__(self):  #547 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #547 (line in Coconut source)
    if not TYPE_CHECKING:  #547 (line in Coconut source)
        text: str  #547 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #547 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #547 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #547 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #547 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #547 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (text,) = _coconut.data_field_getters(1)  #547 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #547 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('text',))  #547 (line in Coconut source)
class SLine(_coconut_union_SimpleDoc, _coconut.NamedTuple("SLine", [("indent", 'int')]), _coconut.union_variant):  #548 (line in Coconut source)
    __slots__ = ()  #548 (line in Coconut source)
    _coconut_is_data = True  #548 (line in Coconut source)
    __match_args__ = ('indent',)  #548 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #548 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #548 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #548 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #548 (line in Coconut source)
    def __eq__(self, other):  #548 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #548 (line in Coconut source)
    def __hash__(self):  #548 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #548 (line in Coconut source)
    if not TYPE_CHECKING:  #548 (line in Coconut source)
        indent: int  #548 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #548 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #548 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #548 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #548 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #548 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (indent,) = _coconut.data_field_getters(1)  #548 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #548 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('indent',))  #548 (line in Coconut source)
class SAnnPush(_coconut_union_SimpleDoc, _coconut.NamedTuple("SAnnPush", [("ann", 'T.Any')]), _coconut.union_variant):  #549 (line in Coconut source)
    __slots__ = ()  #549 (line in Coconut source)
    _coconut_is_data = True  #549 (line in Coconut source)
    __match_args__ = ('ann',)  #549 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #549 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #549 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #549 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #549 (line in Coconut source)
    def __eq__(self, other):  #549 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #549 (line in Coconut source)
    def __hash__(self):  #549 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #549 (line in Coconut source)
    if not TYPE_CHECKING:  #549 (line in Coconut source)
        ann: T.Any  #549 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #549 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #549 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #549 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #549 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #549 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (ann,) = _coconut.data_field_getters(1)  #549 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #549 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('ann',))  #549 (line in Coconut source)
class SAnnPop(_coconut_union_SimpleDoc, _coconut.collections.namedtuple("SAnnPop", ()), _coconut.union_variant):  #550 (line in Coconut source)
    __slots__ = ()  #550 (line in Coconut source)
    _coconut_is_data = True  #550 (line in Coconut source)
    __match_args__ = ()  #550 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #550 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #550 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #550 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #550 (line in Coconut source)
    def __eq__(self, other):  #550 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #550 (line in Coconut source)
    def __hash__(self):  #550 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #550 (line in Coconut source)
    if not TYPE_CHECKING:  #550 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #550 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #550 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #550 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #550 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #550 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #550 (line in Coconut source)



if TYPE_CHECKING:  #543 (line in Coconut source)
    SimpleDoc: _coconut.typing.TypeAlias = SText | SLine | SAnnPush | SAnnPop  #543 (line in Coconut source)
else:  #543 (line in Coconut source)
    _coconut_union_SimpleDoc.__union_variants__ = (SText, SLine, SAnnPush, SAnnPop)  #543 (line in Coconut source)
    _coconut_union_SimpleDoc.__union__ = _coconut_union_SimpleDoc  #543 (line in Coconut source)
    SimpleDoc = _coconut_union_SimpleDoc  #543 (line in Coconut source)

if TYPE_CHECKING:  #553 (line in Coconut source)
    SimpleDocStream = _coconut.TypeAliasType("SimpleDocStream", 'T.Tuple[SimpleDoc, ...]')  # type: _coconut.typing.TypeAlias  #553 (line in Coconut source)
else:  #553 (line in Coconut source)
    SimpleDocStream = _coconut_type_alias('SimpleDocStream', 'T.Tuple[SimpleDoc, ...]', _coconut.globals())  #553 (line in Coconut source)



# The engine's stack is a linked list (item, rest) of these:
class _Item(_coconut.NamedTuple("_Item", [("indent", 'int'), ("flat", 'bool'), ("alter", '_coconut.typing.Callable[[T.Any], _coconut.typing.Sequence[T.Any]]'), ("doc", 'Doc')])):  #557 (line in Coconut source)
    __slots__ = ()  #557 (line in Coconut source)
    _coconut_is_data = True  #557 (line in Coconut source)
    __match_args__ = ('indent', 'flat', 'alter', 'doc')  #557 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #557 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #557 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #557 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #557 (line in Coconut source)
    def __eq__(self, other):  #557 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #557 (line in Coconut source)
    def __hash__(self):  #557 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #557 (line in Coconut source)
    if not TYPE_CHECKING:  #557 (line in Coconut source)
        indent: int  #557 (line in Coconut source)
        flat: bool  #557 (line in Coconut source)
        alter: _coconut.typing.Callable[[T.Any], _coconut.typing.Sequence[T.Any]]  #557 (line in Coconut source)
        doc: Doc  #557 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #557 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #557 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #557 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #557 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #557 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (indent, flat, alter, doc,) = _coconut.data_field_getters(4)  #557 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #557 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('indent', 'flat', 'alter', 'doc'))  #557 (line in Coconut source)
class _Undo(_coconut.NamedTuple("_Undo", [("count", 'int')])):  #558 (line in Coconut source)
    __slots__ = ()  #558 (line in Coconut source)
    _coconut_is_data = True  #558 (line in Coconut source)
    __match_args__ = ('count',)  #558 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #558 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #558 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #558 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #558 (line in Coconut source)
    def __eq__(self, other):  #558 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #558 (line in Coconut source)
    def __hash__(self):  #558 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #558 (line in Coconut source)
    if not TYPE_CHECKING:  #558 (line in Coconut source)
        count: int  #558 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #558 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #558 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #558 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #558 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #558 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (count,) = _coconut.data_field_getters(1)  #558 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #558 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('count',))  #558 (line in Coconut source)


def _single(ann: T.Any) -> _coconut.typing.Sequence[T.Any]:  #561 (line in Coconut source)
    return (ann,)  #561 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_single)  #561 (line in Coconut source)


class _Page(_coconut.NamedTuple("_Page", [("width", 'PageWidth'), ("smart", 'bool')])):  #564 (line in Coconut source)
    """What to lay out for: a page width, and whether layoutSmart is looking past the current line."""  #565 (line in Coconut source)


    __slots__ = ()  #564 (line in Coconut source)
    _coconut_is_data = True  #564 (line in Coconut source)
    __match_args__ = ('width', 'smart')  #564 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #564 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #564 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #564 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #564 (line in Coconut source)
    def __eq__(self, other):  #564 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #564 (line in Coconut source)
    def __hash__(self):  #564 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #564 (line in Coconut source)
    if not TYPE_CHECKING:  #564 (line in Coconut source)
        width: PageWidth  #564 (line in Coconut source)
        smart: bool  #564 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #564 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #564 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #564 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #564 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #564 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (width, smart,) = _coconut.data_field_getters(2)  #564 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #564 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('width', 'smart'))  #564 (line in Coconut source)

def _limit(page: _Page, nl: int) -> float:  #568 (line in Coconut source)
    """The last column the current line may reach."""  #569 (line in Coconut source)
    _coconut_case_match_to_1 = page.width  #570 (line in Coconut source)
    _coconut_case_match_check_1 = False  # type: _coconut.bool  #571 (line in Coconut source)
    if TYPE_CHECKING:  #571 (line in Coconut source)
        _coconut_match_set_name_w = _coconut.unmatched  #571 (line in Coconut source)
        _coconut_match_set_name_r = _coconut.unmatched  #571 (line in Coconut source)
        w = _coconut.unmatched  #571 (line in Coconut source)
        r = _coconut.unmatched  #571 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_1, AvailablePerLine):  #571 (line in Coconut source)
        _coconut_match_temp_41 = _coconut_case_match_to_1 if _coconut_type(_coconut_case_match_to_1) is AvailablePerLine and _coconut.len(_coconut_case_match_to_1) == 2 else _coconut_match_data_fields(_coconut_case_match_to_1, AvailablePerLine, 'AvailablePerLine', 2)  #571 (line in Coconut source)
        if _coconut_match_temp_41 is not None:  #571 (line in Coconut source)
            _coconut_match_set_name_w = _coconut_match_temp_41[0]  #571 (line in Coconut source)
            _coconut_match_set_name_r = _coconut_match_temp_41[1]  #571 (line in Coconut source)
            _coconut_case_match_check_1 = True  #571 (line in Coconut source)
    if _coconut_case_match_check_1:  #571 (line in Coconut source)
        w = _coconut_match_set_name_w  #571 (line in Coconut source)
        r = _coconut_match_set_name_r  #571 (line in Coconut source)
    if _coconut_case_match_check_1 is True:  #571 (line in Coconut source)
        return min(w, nl + max(0, min(w, _math.floor(w * r))))  #572 (line in Coconut source)
    if _coconut_case_match_check_1 is False:  #573 (line in Coconut source)
        return _math.inf  #574 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_limit)  #568 (line in Coconut source)


@_coconut_tco  #577 (line in Coconut source)
def _layout(page: _coconut.typing.Optional[_Page], doc: Doc) -> SimpleDocStream:  #577 (line in Coconut source)
    # page is None for layoutCompact
    return _coconut_tail_call_of((_fix_trailing))(_best(page, 0, 0, (_Item(0, False, _single, doc), ()), ()))  #579 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_layout)  #577 (line in Coconut source)


@_coconut_tco  #582 (line in Coconut source)
def _best(page: _coconut.typing.Optional[_Page], nl: int, cc: int, stack: T.Any, out: T.Any) -> T.Any:  #582 (line in Coconut source)
    """Lay out the items on stack, consing the elements onto out (reversed)."""  #583 (line in Coconut source)
    while True:  #582 (line in Coconut source)
        if not stack:  #584 (line in Coconut source)
            return out  #585 (line in Coconut source)
        top, rest = stack  #586 (line in Coconut source)
        if (_coconut.isinstance)(top, _Undo):  #587 (line in Coconut source)
            try:  #588 (line in Coconut source)
                _coconut_tre_check_0 = _best is _coconut_recursive_func_2  #588 (line in Coconut source)
            except _coconut.NameError:  #588 (line in Coconut source)
                _coconut_tre_check_0 = False  #588 (line in Coconut source)
            if not TYPE_CHECKING and _coconut_tre_check_0:  #588 (line in Coconut source)
                (page, nl, cc, stack, out,) = (page, nl, cc, rest, _cons_n(SAnnPop(), top.count, out),)  #588 (line in Coconut source)
                continue  #588 (line in Coconut source)
            else:  #588 (line in Coconut source)
                return _coconut_tail_call_of(_best)(page, nl, cc, rest, _cons_n(SAnnPop(), top.count, out))  #588 (line in Coconut source)

        return _coconut_tail_call_of(_best_item)(page, nl, cc, top, rest, out)  #589 (line in Coconut source)
        return None  #582 (line in Coconut source)


_coconut_recursive_func_2 = _best  #582 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_best)  #582 (line in Coconut source)


@_coconut_tco  #592 (line in Coconut source)
def _cons_n(x: T.Any, n: int, out: T.Any) -> T.Any:  #592 (line in Coconut source)
    while True:  #592 (line in Coconut source)
        if n == 0:  #593 (line in Coconut source)
            return out  #593 (line in Coconut source)
        try:  #593 (line in Coconut source)
            _coconut_tre_check_0 = _cons_n is _coconut_recursive_func_3  #593 (line in Coconut source)
        except _coconut.NameError:  #593 (line in Coconut source)
            _coconut_tre_check_0 = False  #593 (line in Coconut source)
        if not TYPE_CHECKING and _coconut_tre_check_0:  #593 (line in Coconut source)
            (x, n, out,) = (x, n - 1, (x, out),)  #593 (line in Coconut source)
            continue  #593 (line in Coconut source)
        else:  #593 (line in Coconut source)
            return _coconut_tail_call_of(_cons_n)(x, n - 1, (x, out))  #593 (line in Coconut source)
        return None  #592 (line in Coconut source)


_coconut_recursive_func_3 = _cons_n  #592 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_cons_n)  #592 (line in Coconut source)


def _push(item: _Item, doc: T.Any, rest: T.Any) -> T.Any:  #597 (line in Coconut source)
    return (item._replace(doc=doc), rest)  #597 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_push)  #597 (line in Coconut source)


@_coconut_tco  #600 (line in Coconut source)
def _best_item(  #600 (line in Coconut source)
    page: _coconut.typing.Optional[_Page],  #601 (line in Coconut source)
    nl: int,  #602 (line in Coconut source)
    cc: int,  #603 (line in Coconut source)
    item: _Item,  #604 (line in Coconut source)
    rest: T.Any,  #605 (line in Coconut source)
    out: T.Any  #606 (line in Coconut source)
    ) -> T.Any:  #607 (line in Coconut source)
    i, flat, alter, doc = item  #608 (line in Coconut source)
    _coconut_case_match_to_2 = doc  #609 (line in Coconut source)
    _coconut_case_match_check_2 = False  # type: _coconut.bool  #610 (line in Coconut source)
    if TYPE_CHECKING:  #610 (line in Coconut source)
        _coconut_case_match_to_2_orig = _coconut_case_match_to_2  #610 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_2, _Empty):  #610 (line in Coconut source)
        _coconut_match_temp_42 = _coconut_case_match_to_2 if _coconut_type(_coconut_case_match_to_2) is _Empty and _coconut.len(_coconut_case_match_to_2) == 0 else _coconut_match_data_fields(_coconut_case_match_to_2, _Empty, '_Empty', 0)  #610 (line in Coconut source)
        if _coconut_match_temp_42 is not None:  #610 (line in Coconut source)
            _coconut_case_match_check_2 = True  #610 (line in Coconut source)
    if _coconut_case_match_check_2 is True:  #610 (line in Coconut source)
        return _coconut_tail_call_of(_best)(page, nl, cc, rest, out)  #611 (line in Coconut source)
    if _coconut_case_match_check_2 is False:  #612 (line in Coconut source)
        if TYPE_CHECKING:  #612 (line in Coconut source)
            _coconut_case_match_to_2 = _coconut_case_match_to_2_orig  #612 (line in Coconut source)
            _coconut_match_set_name_t = _coconut.unmatched  #612 (line in Coconut source)
            t = _coconut.unmatched  #612 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_2, _Text):  #612 (line in Coconut source)
            _coconut_match_temp_43 = _coconut_case_match_to_2 if _coconut_type(_coconut_case_match_to_2) is _Text and _coconut.len(_coconut_case_match_to_2) == 1 else _coconut_match_data_fields(_coconut_case_match_to_2, _Text, '_Text', 1)  #612 (line in Coconut source)
            if _coconut_match_temp_43 is not None:  #612 (line in Coconut source)
                _coconut_match_set_name_t = _coconut_match_temp_43[0]  #612 (line in Coconut source)
                _coconut_case_match_check_2 = True  #612 (line in Coconut source)
        if _coconut_case_match_check_2:  #612 (line in Coconut source)
            t = _coconut_match_set_name_t  #612 (line in Coconut source)
        if _coconut_case_match_check_2 is True:  #612 (line in Coconut source)
            return _coconut_tail_call_of(_best)(page, nl, cc + len(t), rest, (SText(t), out))  #613 (line in Coconut source)
    if _coconut_case_match_check_2 is False:  #614 (line in Coconut source)
        if TYPE_CHECKING:  #614 (line in Coconut source)
            _coconut_case_match_to_2 = _coconut_case_match_to_2_orig  #614 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_2, _Line):  #614 (line in Coconut source)
            _coconut_match_temp_44 = _coconut_case_match_to_2 if _coconut_type(_coconut_case_match_to_2) is _Line and _coconut.len(_coconut_case_match_to_2) == 0 else _coconut_match_data_fields(_coconut_case_match_to_2, _Line, '_Line', 0)  #614 (line in Coconut source)
            if _coconut_match_temp_44 is not None:  #614 (line in Coconut source)
                _coconut_case_match_check_2 = True  #614 (line in Coconut source)
        if _coconut_case_match_check_2 and not (not flat):  #614 (line in Coconut source)
            _coconut_case_match_check_2 = False  #614 (line in Coconut source)

        if _coconut_case_match_check_2 is True:  #614 (line in Coconut source)
            if TYPE_CHECKING:  #614 (line in Coconut source)
                assert not flat  #614 (line in Coconut source)
            return _coconut_tail_call_of(_best)(page, i, i, rest, (SLine(i), out))  #615 (line in Coconut source)
    if _coconut_case_match_check_2 is False:  #616 (line in Coconut source)
        if TYPE_CHECKING:  #616 (line in Coconut source)
            _coconut_case_match_to_2 = _coconut_case_match_to_2_orig  #616 (line in Coconut source)
            _coconut_match_set_name_default = _coconut.unmatched  #616 (line in Coconut source)
            _coconut_match_set_name_flat_doc = _coconut.unmatched  #616 (line in Coconut source)
            default = _coconut.unmatched  #616 (line in Coconut source)
            flat_doc = _coconut.unmatched  #616 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_2, _FlatAlt):  #616 (line in Coconut source)
            _coconut_match_temp_45 = _coconut_case_match_to_2 if _coconut_type(_coconut_case_match_to_2) is _FlatAlt and _coconut.len(_coconut_case_match_to_2) == 2 else _coconut_match_data_fields(_coconut_case_match_to_2, _FlatAlt, '_FlatAlt', 2)  #616 (line in Coconut source)
            if _coconut_match_temp_45 is not None:  #616 (line in Coconut source)
                _coconut_match_set_name_default = _coconut_match_temp_45[0]  #616 (line in Coconut source)
                _coconut_match_set_name_flat_doc = _coconut_match_temp_45[1]  #616 (line in Coconut source)
                _coconut_case_match_check_2 = True  #616 (line in Coconut source)
        if _coconut_case_match_check_2:  #616 (line in Coconut source)
            default = _coconut_match_set_name_default  #616 (line in Coconut source)
            flat_doc = _coconut_match_set_name_flat_doc  #616 (line in Coconut source)
        if _coconut_case_match_check_2 is True:  #616 (line in Coconut source)
            return _coconut_tail_call_of(_best)(  #617 (line in Coconut source)
                page, nl, cc, _push(item, flat_doc if flat else default, rest), out)  #618 (line in Coconut source)
    if _coconut_case_match_check_2 is False:  #620 (line in Coconut source)
        if TYPE_CHECKING:  #620 (line in Coconut source)
            _coconut_case_match_to_2 = _coconut_case_match_to_2_orig  #620 (line in Coconut source)
            _coconut_match_set_name_left = _coconut.unmatched  #620 (line in Coconut source)
            _coconut_match_set_name_right = _coconut.unmatched  #620 (line in Coconut source)
            left = _coconut.unmatched  #620 (line in Coconut source)
            right = _coconut.unmatched  #620 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_2, _Cat):  #620 (line in Coconut source)
            _coconut_match_temp_46 = _coconut_case_match_to_2 if _coconut_type(_coconut_case_match_to_2) is _Cat and _coconut.len(_coconut_case_match_to_2) == 2 else _coconut_match_data_fields(_coconut_case_match_to_2, _Cat, '_Cat', 2)  #620 (line in Coconut source)
            if _coconut_match_temp_46 is not None:  #620 (line in Coconut source)
                _coconut_match_set_name_left = _coconut_match_temp_46[0]  #620 (line in Coconut source)
                _coconut_match_set_name_right = _coconut_match_temp_46[1]  #620 (line in Coconut source)
                _coconut_case_match_check_2 = True  #620 (line in Coconut source)
        if _coconut_case_match_check_2:  #620 (line in Coconut source)
            left = _coconut_match_set_name_left  #620 (line in Coconut source)
            right = _coconut_match_set_name_right  #620 (line in Coconut source)
        if _coconut_case_match_check_2 is True:  #620 (line in Coconut source)
            return _coconut_tail_call_of(_best)(page, nl, cc, _push(item, left, _push(item, right, rest)), out)  #621 (line in Coconut source)
    if _coconut_case_match_check_2 is False:  #622 (line in Coconut source)
        if TYPE_CHECKING:  #622 (line in Coconut source)
            _coconut_case_match_to_2 = _coconut_case_match_to_2_orig  #622 (line in Coconut source)
            _coconut_match_set_name_j = _coconut.unmatched  #622 (line in Coconut source)
            _coconut_match_set_name_nested = _coconut.unmatched  #622 (line in Coconut source)
            j = _coconut.unmatched  #622 (line in Coconut source)
            nested = _coconut.unmatched  #622 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_2, _Nest):  #622 (line in Coconut source)
            _coconut_match_temp_47 = _coconut_case_match_to_2 if _coconut_type(_coconut_case_match_to_2) is _Nest and _coconut.len(_coconut_case_match_to_2) == 2 else _coconut_match_data_fields(_coconut_case_match_to_2, _Nest, '_Nest', 2)  #622 (line in Coconut source)
            if _coconut_match_temp_47 is not None:  #622 (line in Coconut source)
                _coconut_match_set_name_j = _coconut_match_temp_47[0]  #622 (line in Coconut source)
                _coconut_match_set_name_nested = _coconut_match_temp_47[1]  #622 (line in Coconut source)
                _coconut_case_match_check_2 = True  #622 (line in Coconut source)
        if _coconut_case_match_check_2:  #622 (line in Coconut source)
            j = _coconut_match_set_name_j  #622 (line in Coconut source)
            nested = _coconut_match_set_name_nested  #622 (line in Coconut source)
        if _coconut_case_match_check_2 is True:  #622 (line in Coconut source)
            return _coconut_tail_call_of(_best)(  #623 (line in Coconut source)
                page,  #624 (line in Coconut source)
                nl,  #625 (line in Coconut source)
                cc,  #626 (line in Coconut source)
                (_Item(i if page is None else i + j, flat, alter, nested), rest),  #627 (line in Coconut source)
                out)  #628 (line in Coconut source)
    if _coconut_case_match_check_2 is False:  #630 (line in Coconut source)
        if TYPE_CHECKING:  #630 (line in Coconut source)
            _coconut_case_match_to_2 = _coconut_case_match_to_2_orig  #630 (line in Coconut source)
            _coconut_match_set_name_x = _coconut.unmatched  #630 (line in Coconut source)
            _coconut_match_set_name_y = _coconut.unmatched  #630 (line in Coconut source)
            x = _coconut.unmatched  #630 (line in Coconut source)
            y = _coconut.unmatched  #630 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_2, _Union):  #630 (line in Coconut source)
            _coconut_match_temp_48 = _coconut_case_match_to_2 if _coconut_type(_coconut_case_match_to_2) is _Union and _coconut.len(_coconut_case_match_to_2) == 2 else _coconut_match_data_fields(_coconut_case_match_to_2, _Union, '_Union', 2)  #630 (line in Coconut source)
            if _coconut_match_temp_48 is not None:  #630 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_48[0]  #630 (line in Coconut source)
                _coconut_match_set_name_y = _coconut_match_temp_48[1]  #630 (line in Coconut source)
                _coconut_case_match_check_2 = True  #630 (line in Coconut source)
        if _coconut_case_match_check_2:  #630 (line in Coconut source)
            x = _coconut_match_set_name_x  #630 (line in Coconut source)
            y = _coconut_match_set_name_y  #630 (line in Coconut source)
        if _coconut_case_match_check_2 is True:  #630 (line in Coconut source)
            return _coconut_tail_call_of(_best)(  #631 (line in Coconut source)
                page,  #632 (line in Coconut source)
                nl,  #633 (line in Coconut source)
                cc,  #634 (line in Coconut source)
                _push(item, x, rest) if flat else _choose(  #635 (line in Coconut source)
                    page, nl, cc, item, x, y, rest),  #636 (line in Coconut source)
                out)  #638 (line in Coconut source)
    if _coconut_case_match_check_2 is False:  #640 (line in Coconut source)
        if TYPE_CHECKING:  #640 (line in Coconut source)
            _coconut_case_match_to_2 = _coconut_case_match_to_2_orig  #640 (line in Coconut source)
            _coconut_match_set_name_at_column = _coconut.unmatched  #640 (line in Coconut source)
            at_column = _coconut.unmatched  #640 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_2, _Column):  #640 (line in Coconut source)
            _coconut_match_temp_49 = _coconut_case_match_to_2 if _coconut_type(_coconut_case_match_to_2) is _Column and _coconut.len(_coconut_case_match_to_2) == 1 else _coconut_match_data_fields(_coconut_case_match_to_2, _Column, '_Column', 1)  #640 (line in Coconut source)
            if _coconut_match_temp_49 is not None:  #640 (line in Coconut source)
                _coconut_match_set_name_at_column = _coconut_match_temp_49[0]  #640 (line in Coconut source)
                _coconut_case_match_check_2 = True  #640 (line in Coconut source)
        if _coconut_case_match_check_2:  #640 (line in Coconut source)
            at_column = _coconut_match_set_name_at_column  #640 (line in Coconut source)
        if _coconut_case_match_check_2 is True:  #640 (line in Coconut source)
            return _coconut_tail_call_of(_best)(page, nl, cc, _push(item, at_column(cc), rest), out)  #641 (line in Coconut source)
    if _coconut_case_match_check_2 is False:  #642 (line in Coconut source)
        if TYPE_CHECKING:  #642 (line in Coconut source)
            _coconut_case_match_to_2 = _coconut_case_match_to_2_orig  #642 (line in Coconut source)
            _coconut_match_set_name_at_nesting = _coconut.unmatched  #642 (line in Coconut source)
            at_nesting = _coconut.unmatched  #642 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_2, _Nesting):  #642 (line in Coconut source)
            _coconut_match_temp_50 = _coconut_case_match_to_2 if _coconut_type(_coconut_case_match_to_2) is _Nesting and _coconut.len(_coconut_case_match_to_2) == 1 else _coconut_match_data_fields(_coconut_case_match_to_2, _Nesting, '_Nesting', 1)  #642 (line in Coconut source)
            if _coconut_match_temp_50 is not None:  #642 (line in Coconut source)
                _coconut_match_set_name_at_nesting = _coconut_match_temp_50[0]  #642 (line in Coconut source)
                _coconut_case_match_check_2 = True  #642 (line in Coconut source)
        if _coconut_case_match_check_2:  #642 (line in Coconut source)
            at_nesting = _coconut_match_set_name_at_nesting  #642 (line in Coconut source)
        if _coconut_case_match_check_2 is True:  #642 (line in Coconut source)
            return _coconut_tail_call_of(_best)(page, nl, cc, _push(item, at_nesting(i), rest), out)  #643 (line in Coconut source)
    if _coconut_case_match_check_2 is False:  #644 (line in Coconut source)
        if TYPE_CHECKING:  #644 (line in Coconut source)
            _coconut_case_match_to_2 = _coconut_case_match_to_2_orig  #644 (line in Coconut source)
            _coconut_match_set_name_at_width = _coconut.unmatched  #644 (line in Coconut source)
            at_width = _coconut.unmatched  #644 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_2, _WithPageWidth):  #644 (line in Coconut source)
            _coconut_match_temp_51 = _coconut_case_match_to_2 if _coconut_type(_coconut_case_match_to_2) is _WithPageWidth and _coconut.len(_coconut_case_match_to_2) == 1 else _coconut_match_data_fields(_coconut_case_match_to_2, _WithPageWidth, '_WithPageWidth', 1)  #644 (line in Coconut source)
            if _coconut_match_temp_51 is not None:  #644 (line in Coconut source)
                _coconut_match_set_name_at_width = _coconut_match_temp_51[0]  #644 (line in Coconut source)
                _coconut_case_match_check_2 = True  #644 (line in Coconut source)
        if _coconut_case_match_check_2:  #644 (line in Coconut source)
            at_width = _coconut_match_set_name_at_width  #644 (line in Coconut source)
        if _coconut_case_match_check_2 is True:  #644 (line in Coconut source)
            return _coconut_tail_call_of(_best)(  #645 (line in Coconut source)
                page,  #646 (line in Coconut source)
                nl,  #647 (line in Coconut source)
                cc,  #648 (line in Coconut source)
                _push(  #649 (line in Coconut source)
                    item, at_width(page.width if page is not None else Unbounded()), rest),  #650 (line in Coconut source)
                out)  #652 (line in Coconut source)
    if _coconut_case_match_check_2 is False:  #654 (line in Coconut source)
        if TYPE_CHECKING:  #654 (line in Coconut source)
            _coconut_case_match_to_2 = _coconut_case_match_to_2_orig  #654 (line in Coconut source)
            _coconut_match_set_name_ann = _coconut.unmatched  #654 (line in Coconut source)
            _coconut_match_set_name_annotated = _coconut.unmatched  #654 (line in Coconut source)
            ann = _coconut.unmatched  #654 (line in Coconut source)
            annotated = _coconut.unmatched  #654 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_2, _Annotated):  #654 (line in Coconut source)
            _coconut_match_temp_52 = _coconut_case_match_to_2 if _coconut_type(_coconut_case_match_to_2) is _Annotated and _coconut.len(_coconut_case_match_to_2) == 2 else _coconut_match_data_fields(_coconut_case_match_to_2, _Annotated, '_Annotated', 2)  #654 (line in Coconut source)
            if _coconut_match_temp_52 is not None:  #654 (line in Coconut source)
                _coconut_match_set_name_ann = _coconut_match_temp_52[0]  #654 (line in Coconut source)
                _coconut_match_set_name_annotated = _coconut_match_temp_52[1]  #654 (line in Coconut source)
                _coconut_case_match_check_2 = True  #654 (line in Coconut source)
        if _coconut_case_match_check_2:  #654 (line in Coconut source)
            ann = _coconut_match_set_name_ann  #654 (line in Coconut source)
            annotated = _coconut_match_set_name_annotated  #654 (line in Coconut source)
        if _coconut_case_match_check_2 is True:  #654 (line in Coconut source)
            _coconut_where_anns_0 = alter(ann)  #662 (line in Coconut source)
            return _coconut_tail_call_of(_best)(  #655 (line in Coconut source)
                page,  #656 (line in Coconut source)
                nl,  #657 (line in Coconut source)
                cc,  #658 (line in Coconut source)
                _push(item, annotated, (_Undo(len(_coconut_where_anns_0)), rest)),  #659 (line in Coconut source)
                reduce(lambda acc, a: (SAnnPush(a), acc), _coconut_where_anns_0, out))  #660 (line in Coconut source)

    if _coconut_case_match_check_2 is False:  #663 (line in Coconut source)
        if TYPE_CHECKING:  #663 (line in Coconut source)
            _coconut_case_match_to_2 = _coconut_case_match_to_2_orig  #663 (line in Coconut source)
            _coconut_match_set_name_func = _coconut.unmatched  #663 (line in Coconut source)
            _coconut_match_set_name_altered = _coconut.unmatched  #663 (line in Coconut source)
            func = _coconut.unmatched  #663 (line in Coconut source)
            altered = _coconut.unmatched  #663 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_2, _Alter):  #663 (line in Coconut source)
            _coconut_match_temp_53 = _coconut_case_match_to_2 if _coconut_type(_coconut_case_match_to_2) is _Alter and _coconut.len(_coconut_case_match_to_2) == 2 else _coconut_match_data_fields(_coconut_case_match_to_2, _Alter, '_Alter', 2)  #663 (line in Coconut source)
            if _coconut_match_temp_53 is not None:  #663 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_match_temp_53[0]  #663 (line in Coconut source)
                _coconut_match_set_name_altered = _coconut_match_temp_53[1]  #663 (line in Coconut source)
                _coconut_case_match_check_2 = True  #663 (line in Coconut source)
        if _coconut_case_match_check_2:  #663 (line in Coconut source)
            func = _coconut_match_set_name_func  #663 (line in Coconut source)
            altered = _coconut_match_set_name_altered  #663 (line in Coconut source)
        if _coconut_case_match_check_2 is True:  #663 (line in Coconut source)
            return _coconut_tail_call_of(_best)(  #664 (line in Coconut source)
                page,  #665 (line in Coconut source)
                nl,  #666 (line in Coconut source)
                cc, (  #667 (line in Coconut source)
                    _Item(i, flat, lambda a: [b for z in func(a) for b in alter(z)], altered),  #669 (line in Coconut source)
                    rest),  #670 (line in Coconut source)
                out)  #672 (line in Coconut source)
    if _coconut_case_match_check_2 is False:  #674 (line in Coconut source)
        raise ValueError(  #675 (line in Coconut source)
            "layout: a document that cannot be flattened was laid out flat")  #676 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_best_item)  #600 (line in Coconut source)


def _choose(  #680 (line in Coconut source)
    page: _coconut.typing.Optional[_Page],  #681 (line in Coconut source)
    nl: int,  #682 (line in Coconut source)
    cc: int,  #683 (line in Coconut source)
    item: _Item,  #684 (line in Coconut source)
    x: Doc,  #685 (line in Coconut source)
    y: Doc,  #686 (line in Coconut source)
    rest: T.Any  #687 (line in Coconut source)
    ) -> T.Any:  #688 (line in Coconut source)
    # x flattened if it (and the rest of its line) fits, else y
    _coconut_where_flat_stack_0 = (_Item(item.indent, True, item.alter, x), rest)  #693 (line in Coconut source)
    _coconut_where_broken_stack_0 = _push(item, y, rest)  #694 (line in Coconut source)
    _coconut_where_min_nesting_0 = (  #695 (line in Coconut source)
        min(cc, (cc if (__coconut_none_coalesce_0__ := _first_indent(page, nl, cc, _coconut_where_broken_stack_0)) is None else __coconut_none_coalesce_0__))  #696 (line in Coconut source)
        if page and page.smart  #697 (line in Coconut source)
        else None)  #698 (line in Coconut source)


    return _coconut_where_flat_stack_0 if page is not None and _fits(  #690 (line in Coconut source)
        page, _limit(page, nl), _coconut_where_min_nesting_0, ((cc, _coconut_where_flat_stack_0), ())) else _coconut_where_broken_stack_0  #691 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_choose)  #680 (line in Coconut source)


@_coconut_tco  #702 (line in Coconut source)
def _first_indent(page: _Page, nl: int, cc: int, stack: T.Any) -> _coconut.typing.Optional[int]:  #702 (line in Coconut source)
    """The indentation of the line break that stack starts with, if it starts with one."""  #703 (line in Coconut source)
    while True:  #702 (line in Coconut source)
        if not stack:  #704 (line in Coconut source)
            return None  #705 (line in Coconut source)
        top, rest = stack  #706 (line in Coconut source)
        if (_coconut.isinstance)(top, _Undo):  #707 (line in Coconut source)
            try:  #708 (line in Coconut source)
                _coconut_tre_check_0 = _first_indent is _coconut_recursive_func_4  #708 (line in Coconut source)
            except _coconut.NameError:  #708 (line in Coconut source)
                _coconut_tre_check_0 = False  #708 (line in Coconut source)
            if not TYPE_CHECKING and _coconut_tre_check_0:  #708 (line in Coconut source)
                (page, nl, cc, stack,) = (page, nl, cc, rest,)  #708 (line in Coconut source)
                continue  #708 (line in Coconut source)
            else:  #708 (line in Coconut source)
                return _coconut_tail_call_of(_first_indent)(page, nl, cc, rest)  #708 (line in Coconut source)

        _coconut_case_match_to_3 = top.doc  #709 (line in Coconut source)
        _coconut_case_match_check_3 = False  # type: _coconut.bool  #710 (line in Coconut source)
        if TYPE_CHECKING:  #710 (line in Coconut source)
            _coconut_case_match_to_3_orig = _coconut_case_match_to_3  #710 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_3, _Line):  #710 (line in Coconut source)
            _coconut_match_temp_54 = _coconut_case_match_to_3 if _coconut_type(_coconut_case_match_to_3) is _Line and _coconut.len(_coconut_case_match_to_3) == 0 else _coconut_match_data_fields(_coconut_case_match_to_3, _Line, '_Line', 0)  #710 (line in Coconut source)
            if _coconut_match_temp_54 is not None:  #710 (line in Coconut source)
                _coconut_case_match_check_3 = True  #710 (line in Coconut source)
        if _coconut_case_match_check_3 and not (not top.flat):  #710 (line in Coconut source)
            _coconut_case_match_check_3 = False  #710 (line in Coconut source)

        if _coconut_case_match_check_3 is True:  #710 (line in Coconut source)
            if TYPE_CHECKING:  #710 (line in Coconut source)
                assert not top.flat  #710 (line in Coconut source)
            return top.indent  #711 (line in Coconut source)
        if _coconut_case_match_check_3 is False:  #712 (line in Coconut source)
            if TYPE_CHECKING:  #712 (line in Coconut source)
                _coconut_case_match_to_3 = _coconut_case_match_to_3_orig  #712 (line in Coconut source)
            _coconut_case_match_check_3 = True  #712 (line in Coconut source)
            if _coconut_case_match_check_3:  #712 (line in Coconut source)
                _coconut_case_match_check_3 = False  #712 (line in Coconut source)
                if not _coconut_case_match_check_3:  #712 (line in Coconut source)
                    if _coconut.isinstance(_coconut_case_match_to_3, _Text):  #712 (line in Coconut source)
                        _coconut_match_temp_55 = _coconut_case_match_to_3 if _coconut_type(_coconut_case_match_to_3) is _Text and _coconut.len(_coconut_case_match_to_3) == 1 else _coconut_match_data_fields(_coconut_case_match_to_3, _Text, '_Text', 1)  #712 (line in Coconut source)
                        if _coconut_match_temp_55 is not None:  #712 (line in Coconut source)
                            _coconut_case_match_check_3 = True  #712 (line in Coconut source)

                if not _coconut_case_match_check_3:  #712 (line in Coconut source)
                    if _coconut.isinstance(_coconut_case_match_to_3, _Line):  #712 (line in Coconut source)
                        _coconut_match_temp_56 = _coconut_case_match_to_3 if _coconut_type(_coconut_case_match_to_3) is _Line and _coconut.len(_coconut_case_match_to_3) == 0 else _coconut_match_data_fields(_coconut_case_match_to_3, _Line, '_Line', 0)  #712 (line in Coconut source)
                        if _coconut_match_temp_56 is not None:  #712 (line in Coconut source)
                            _coconut_case_match_check_3 = True  #712 (line in Coconut source)

                if not _coconut_case_match_check_3:  #712 (line in Coconut source)
                    if _coconut.isinstance(_coconut_case_match_to_3, _Fail):  #712 (line in Coconut source)
                        _coconut_match_temp_57 = _coconut_case_match_to_3 if _coconut_type(_coconut_case_match_to_3) is _Fail and _coconut.len(_coconut_case_match_to_3) == 0 else _coconut_match_data_fields(_coconut_case_match_to_3, _Fail, '_Fail', 0)  #712 (line in Coconut source)
                        if _coconut_match_temp_57 is not None:  #712 (line in Coconut source)
                            _coconut_case_match_check_3 = True  #712 (line in Coconut source)

            if _coconut_case_match_check_3 is True:  #712 (line in Coconut source)
                return None  #713 (line in Coconut source)
        if _coconut_case_match_check_3 is False:  #714 (line in Coconut source)
            if TYPE_CHECKING:  #714 (line in Coconut source)
                _coconut_case_match_to_3 = _coconut_case_match_to_3_orig  #714 (line in Coconut source)
                _coconut_match_set_name_left = _coconut.unmatched  #714 (line in Coconut source)
                _coconut_match_set_name_right = _coconut.unmatched  #714 (line in Coconut source)
                left = _coconut.unmatched  #714 (line in Coconut source)
                right = _coconut.unmatched  #714 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_3, _Cat):  #714 (line in Coconut source)
                _coconut_match_temp_58 = _coconut_case_match_to_3 if _coconut_type(_coconut_case_match_to_3) is _Cat and _coconut.len(_coconut_case_match_to_3) == 2 else _coconut_match_data_fields(_coconut_case_match_to_3, _Cat, '_Cat', 2)  #714 (line in Coconut source)
                if _coconut_match_temp_58 is not None:  #714 (line in Coconut source)
                    _coconut_match_set_name_left = _coconut_match_temp_58[0]  #714 (line in Coconut source)
                    _coconut_match_set_name_right = _coconut_match_temp_58[1]  #714 (line in Coconut source)
                    _coconut_case_match_check_3 = True  #714 (line in Coconut source)
            if _coconut_case_match_check_3:  #714 (line in Coconut source)
                left = _coconut_match_set_name_left  #714 (line in Coconut source)
                right = _coconut_match_set_name_right  #714 (line in Coconut source)
            if _coconut_case_match_check_3 is True:  #714 (line in Coconut source)
                try:  #715 (line in Coconut source)
                    _coconut_tre_check_0 = _first_indent is _coconut_recursive_func_4  #715 (line in Coconut source)
                except _coconut.NameError:  #715 (line in Coconut source)
                    _coconut_tre_check_0 = False  #715 (line in Coconut source)
                if not TYPE_CHECKING and _coconut_tre_check_0:  #715 (line in Coconut source)
                    (page, nl, cc, stack,) = (page, nl, cc, _push(top, left, _push(top, right, rest)),)  #715 (line in Coconut source)
                    continue  #715 (line in Coconut source)
                else:  #715 (line in Coconut source)
                    return _coconut_tail_call_of(_first_indent)(page, nl, cc, _push(top, left, _push(top, right, rest)))  #715 (line in Coconut source)

        if _coconut_case_match_check_3 is False:  #716 (line in Coconut source)
            if TYPE_CHECKING:  #716 (line in Coconut source)
                _coconut_case_match_to_3 = _coconut_case_match_to_3_orig  #716 (line in Coconut source)
                _coconut_match_set_name_j = _coconut.unmatched  #716 (line in Coconut source)
                _coconut_match_set_name_nested = _coconut.unmatched  #716 (line in Coconut source)
                j = _coconut.unmatched  #716 (line in Coconut source)
                nested = _coconut.unmatched  #716 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_3, _Nest):  #716 (line in Coconut source)
                _coconut_match_temp_59 = _coconut_case_match_to_3 if _coconut_type(_coconut_case_match_to_3) is _Nest and _coconut.len(_coconut_case_match_to_3) == 2 else _coconut_match_data_fields(_coconut_case_match_to_3, _Nest, '_Nest', 2)  #716 (line in Coconut source)
                if _coconut_match_temp_59 is not None:  #716 (line in Coconut source)
                    _coconut_match_set_name_j = _coconut_match_temp_59[0]  #716 (line in Coconut source)
                    _coconut_match_set_name_nested = _coconut_match_temp_59[1]  #716 (line in Coconut source)
                    _coconut_case_match_check_3 = True  #716 (line in Coconut source)
            if _coconut_case_match_check_3:  #716 (line in Coconut source)
                j = _coconut_match_set_name_j  #716 (line in Coconut source)
                nested = _coconut_match_set_name_nested  #716 (line in Coconut source)
            if _coconut_case_match_check_3 is True:  #716 (line in Coconut source)
                try:  #717 (line in Coconut source)
                    _coconut_tre_check_0 = _first_indent is _coconut_recursive_func_4  #717 (line in Coconut source)
                except _coconut.NameError:  #717 (line in Coconut source)
                    _coconut_tre_check_0 = False  #717 (line in Coconut source)
                if not TYPE_CHECKING and _coconut_tre_check_0:  #717 (line in Coconut source)
                    (page, nl, cc, stack,) = (  #717 (line in Coconut source)
                        page, nl, cc, (top._replace(indent=top.indent + j, doc=nested), rest),)  #718 (line in Coconut source)
                    continue  #717 (line in Coconut source)
                else:  #717 (line in Coconut source)
                    return _coconut_tail_call_of(_first_indent)(  #717 (line in Coconut source)
                        page, nl, cc, (top._replace(indent=top.indent + j, doc=nested), rest))  #718 (line in Coconut source)

        if _coconut_case_match_check_3 is False:  #720 (line in Coconut source)
            if TYPE_CHECKING:  #720 (line in Coconut source)
                _coconut_case_match_to_3 = _coconut_case_match_to_3_orig  #720 (line in Coconut source)
                _coconut_match_set_name_x = _coconut.unmatched  #720 (line in Coconut source)
                _coconut_match_set_name_y = _coconut.unmatched  #720 (line in Coconut source)
                x = _coconut.unmatched  #720 (line in Coconut source)
                y = _coconut.unmatched  #720 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_3, _Union):  #720 (line in Coconut source)
                _coconut_match_temp_60 = _coconut_case_match_to_3 if _coconut_type(_coconut_case_match_to_3) is _Union and _coconut.len(_coconut_case_match_to_3) == 2 else _coconut_match_data_fields(_coconut_case_match_to_3, _Union, '_Union', 2)  #720 (line in Coconut source)
                if _coconut_match_temp_60 is not None:  #720 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_60[0]  #720 (line in Coconut source)
                    _coconut_match_set_name_y = _coconut_match_temp_60[1]  #720 (line in Coconut source)
                    _coconut_case_match_check_3 = True  #720 (line in Coconut source)
            if _coconut_case_match_check_3:  #720 (line in Coconut source)
                x = _coconut_match_set_name_x  #720 (line in Coconut source)
                y = _coconut_match_set_name_y  #720 (line in Coconut source)
            if _coconut_case_match_check_3 is True:  #720 (line in Coconut source)
                try:  #721 (line in Coconut source)
                    _coconut_tre_check_0 = _first_indent is _coconut_recursive_func_4  #721 (line in Coconut source)
                except _coconut.NameError:  #721 (line in Coconut source)
                    _coconut_tre_check_0 = False  #721 (line in Coconut source)
                if not TYPE_CHECKING and _coconut_tre_check_0:  #721 (line in Coconut source)
                    (page, nl, cc, stack,) = (  #721 (line in Coconut source)
                        page,  #722 (line in Coconut source)
                        nl,  #723 (line in Coconut source)
                        cc,  #724 (line in Coconut source)
                        _push(top, x, rest) if top.flat else _choose(  #725 (line in Coconut source)
                            page, nl, cc, top, x, y, rest),)  #726 (line in Coconut source)
                    continue  #721 (line in Coconut source)
                else:  #721 (line in Coconut source)
                    return _coconut_tail_call_of(_first_indent)(  #721 (line in Coconut source)
                        page,  #722 (line in Coconut source)
                        nl,  #723 (line in Coconut source)
                        cc,  #724 (line in Coconut source)
                        _push(top, x, rest) if top.flat else _choose(  #725 (line in Coconut source)
                            page, nl, cc, top, x, y, rest))  #726 (line in Coconut source)

        if _coconut_case_match_check_3 is False:  #729 (line in Coconut source)
            next_doc = _child(page, cc, top)  #730 (line in Coconut source)
            try:  #731 (line in Coconut source)
                _coconut_tre_check_0 = _first_indent is _coconut_recursive_func_4  #731 (line in Coconut source)
            except _coconut.NameError:  #731 (line in Coconut source)
                _coconut_tre_check_0 = False  #731 (line in Coconut source)
            if not TYPE_CHECKING and _coconut_tre_check_0:  #731 (line in Coconut source)
                (page, nl, cc, stack,) = (  #731 (line in Coconut source)
                    page, nl, cc, rest if next_doc is None else _push(top, next_doc, rest),)  #732 (line in Coconut source)
                continue  #731 (line in Coconut source)
            else:  #731 (line in Coconut source)
                return _coconut_tail_call_of(_first_indent)(  #731 (line in Coconut source)
                    page, nl, cc, rest if next_doc is None else _push(top, next_doc, rest))  #732 (line in Coconut source)

        return None  #702 (line in Coconut source)

_coconut_recursive_func_4 = _first_indent  #702 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_first_indent)  #702 (line in Coconut source)


@_coconut_tco  #736 (line in Coconut source)
def _fits(page: _Page, limit: float, min_nesting: _coconut.typing.Optional[int], states: T.Any) -> bool:  #736 (line in Coconut source)
    """
    Whether one of the states, (column, stack), reaches the end of its line
    (or of the document) by the column limit, or for layoutSmart, the end of
    the lines indented by more than min_nesting that follow it. A choice in
    break mode adds both of its alternatives, the flat one first.
    """  #742 (line in Coconut source)
    while True:  #736 (line in Coconut source)
        if not states:  #743 (line in Coconut source)
            return False  #744 (line in Coconut source)
        (cc, stack), others = states  #745 (line in Coconut source)
        if cc > limit:  #746 (line in Coconut source)
            try:  #747 (line in Coconut source)
                _coconut_tre_check_0 = _fits is _coconut_recursive_func_5  #747 (line in Coconut source)
            except _coconut.NameError:  #747 (line in Coconut source)
                _coconut_tre_check_0 = False  #747 (line in Coconut source)
            if not TYPE_CHECKING and _coconut_tre_check_0:  #747 (line in Coconut source)
                (page, limit, min_nesting, states,) = (page, limit, min_nesting, others,)  #747 (line in Coconut source)
                continue  #747 (line in Coconut source)
            else:  #747 (line in Coconut source)
                return _coconut_tail_call_of(_fits)(page, limit, min_nesting, others)  #747 (line in Coconut source)

        if not stack:  #748 (line in Coconut source)
            return True  #749 (line in Coconut source)
        top, rest = stack  #750 (line in Coconut source)
        if (_coconut.isinstance)(top, _Undo):  #751 (line in Coconut source)
            try:  #752 (line in Coconut source)
                _coconut_tre_check_0 = _fits is _coconut_recursive_func_5  #752 (line in Coconut source)
            except _coconut.NameError:  #752 (line in Coconut source)
                _coconut_tre_check_0 = False  #752 (line in Coconut source)
            if not TYPE_CHECKING and _coconut_tre_check_0:  #752 (line in Coconut source)
                (page, limit, min_nesting, states,) = (page, limit, min_nesting, ((cc, rest), others),)  #752 (line in Coconut source)
                continue  #752 (line in Coconut source)
            else:  #752 (line in Coconut source)
                return _coconut_tail_call_of(_fits)(page, limit, min_nesting, ((cc, rest), others))  #752 (line in Coconut source)

        return _coconut_tail_call_of(_fits_item)(page, limit, min_nesting, cc, top, rest, others)  #753 (line in Coconut source)
        return None  #736 (line in Coconut source)


_coconut_recursive_func_5 = _fits  #736 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_fits)  #736 (line in Coconut source)


@_coconut_tco  #756 (line in Coconut source)
def _child(page: _Page, cc: int, item: _Item) -> T.Any:  #756 (line in Coconut source)
    _coconut_case_match_to_4 = item.doc  #756 (line in Coconut source)
    # the one doc that a doc of one of these kinds stands for, or None
    _coconut_case_match_check_4 = False  # type: _coconut.bool  #758 (line in Coconut source)
    if TYPE_CHECKING:  #758 (line in Coconut source)
        _coconut_case_match_to_4_orig = _coconut_case_match_to_4  #758 (line in Coconut source)
        _coconut_match_set_name_default = _coconut.unmatched  #758 (line in Coconut source)
        _coconut_match_set_name_flat_doc = _coconut.unmatched  #758 (line in Coconut source)
        default = _coconut.unmatched  #758 (line in Coconut source)
        flat_doc = _coconut.unmatched  #758 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_4, _FlatAlt):  #758 (line in Coconut source)
        _coconut_match_temp_61 = _coconut_case_match_to_4 if _coconut_type(_coconut_case_match_to_4) is _FlatAlt and _coconut.len(_coconut_case_match_to_4) == 2 else _coconut_match_data_fields(_coconut_case_match_to_4, _FlatAlt, '_FlatAlt', 2)  #758 (line in Coconut source)
        if _coconut_match_temp_61 is not None:  #758 (line in Coconut source)
            _coconut_match_set_name_default = _coconut_match_temp_61[0]  #758 (line in Coconut source)
            _coconut_match_set_name_flat_doc = _coconut_match_temp_61[1]  #758 (line in Coconut source)
            _coconut_case_match_check_4 = True  #758 (line in Coconut source)
    if _coconut_case_match_check_4:  #758 (line in Coconut source)
        default = _coconut_match_set_name_default  #758 (line in Coconut source)
        flat_doc = _coconut_match_set_name_flat_doc  #758 (line in Coconut source)
    if _coconut_case_match_check_4 is True:  #758 (line in Coconut source)
        return flat_doc if item.flat else default  #759 (line in Coconut source)
    if _coconut_case_match_check_4 is False:  #760 (line in Coconut source)
        if TYPE_CHECKING:  #760 (line in Coconut source)
            _coconut_case_match_to_4 = _coconut_case_match_to_4_orig  #760 (line in Coconut source)
            _coconut_match_set_name_nested = _coconut.unmatched  #760 (line in Coconut source)
            nested = _coconut.unmatched  #760 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_4, _Nest):  #760 (line in Coconut source)
            _coconut_match_temp_62 = _coconut_case_match_to_4 if _coconut_type(_coconut_case_match_to_4) is _Nest and _coconut.len(_coconut_case_match_to_4) == 2 else _coconut_match_data_fields(_coconut_case_match_to_4, _Nest, '_Nest', 2)  #760 (line in Coconut source)
            if _coconut_match_temp_62 is not None:  #760 (line in Coconut source)
                _coconut_match_set_name_nested = _coconut_match_temp_62[1]  #760 (line in Coconut source)
                _coconut_case_match_check_4 = True  #760 (line in Coconut source)
        if _coconut_case_match_check_4:  #760 (line in Coconut source)
            nested = _coconut_match_set_name_nested  #760 (line in Coconut source)
        if _coconut_case_match_check_4 is True:  #760 (line in Coconut source)
            return nested  #761 (line in Coconut source)
    if _coconut_case_match_check_4 is False:  #762 (line in Coconut source)
        if TYPE_CHECKING:  #762 (line in Coconut source)
            _coconut_case_match_to_4 = _coconut_case_match_to_4_orig  #762 (line in Coconut source)
            _coconut_match_set_name_at_column = _coconut.unmatched  #762 (line in Coconut source)
            at_column = _coconut.unmatched  #762 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_4, _Column):  #762 (line in Coconut source)
            _coconut_match_temp_63 = _coconut_case_match_to_4 if _coconut_type(_coconut_case_match_to_4) is _Column and _coconut.len(_coconut_case_match_to_4) == 1 else _coconut_match_data_fields(_coconut_case_match_to_4, _Column, '_Column', 1)  #762 (line in Coconut source)
            if _coconut_match_temp_63 is not None:  #762 (line in Coconut source)
                _coconut_match_set_name_at_column = _coconut_match_temp_63[0]  #762 (line in Coconut source)
                _coconut_case_match_check_4 = True  #762 (line in Coconut source)
        if _coconut_case_match_check_4:  #762 (line in Coconut source)
            at_column = _coconut_match_set_name_at_column  #762 (line in Coconut source)
        if _coconut_case_match_check_4 is True:  #762 (line in Coconut source)
            return _coconut_tail_call_of(at_column)(cc)  #763 (line in Coconut source)
    if _coconut_case_match_check_4 is False:  #764 (line in Coconut source)
        if TYPE_CHECKING:  #764 (line in Coconut source)
            _coconut_case_match_to_4 = _coconut_case_match_to_4_orig  #764 (line in Coconut source)
            _coconut_match_set_name_at_nesting = _coconut.unmatched  #764 (line in Coconut source)
            at_nesting = _coconut.unmatched  #764 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_4, _Nesting):  #764 (line in Coconut source)
            _coconut_match_temp_64 = _coconut_case_match_to_4 if _coconut_type(_coconut_case_match_to_4) is _Nesting and _coconut.len(_coconut_case_match_to_4) == 1 else _coconut_match_data_fields(_coconut_case_match_to_4, _Nesting, '_Nesting', 1)  #764 (line in Coconut source)
            if _coconut_match_temp_64 is not None:  #764 (line in Coconut source)
                _coconut_match_set_name_at_nesting = _coconut_match_temp_64[0]  #764 (line in Coconut source)
                _coconut_case_match_check_4 = True  #764 (line in Coconut source)
        if _coconut_case_match_check_4:  #764 (line in Coconut source)
            at_nesting = _coconut_match_set_name_at_nesting  #764 (line in Coconut source)
        if _coconut_case_match_check_4 is True:  #764 (line in Coconut source)
            return _coconut_tail_call_of(at_nesting)(item.indent)  #765 (line in Coconut source)
    if _coconut_case_match_check_4 is False:  #766 (line in Coconut source)
        if TYPE_CHECKING:  #766 (line in Coconut source)
            _coconut_case_match_to_4 = _coconut_case_match_to_4_orig  #766 (line in Coconut source)
            _coconut_match_set_name_at_width = _coconut.unmatched  #766 (line in Coconut source)
            at_width = _coconut.unmatched  #766 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_4, _WithPageWidth):  #766 (line in Coconut source)
            _coconut_match_temp_65 = _coconut_case_match_to_4 if _coconut_type(_coconut_case_match_to_4) is _WithPageWidth and _coconut.len(_coconut_case_match_to_4) == 1 else _coconut_match_data_fields(_coconut_case_match_to_4, _WithPageWidth, '_WithPageWidth', 1)  #766 (line in Coconut source)
            if _coconut_match_temp_65 is not None:  #766 (line in Coconut source)
                _coconut_match_set_name_at_width = _coconut_match_temp_65[0]  #766 (line in Coconut source)
                _coconut_case_match_check_4 = True  #766 (line in Coconut source)
        if _coconut_case_match_check_4:  #766 (line in Coconut source)
            at_width = _coconut_match_set_name_at_width  #766 (line in Coconut source)
        if _coconut_case_match_check_4 is True:  #766 (line in Coconut source)
            return _coconut_tail_call_of(at_width)(page.width)  #767 (line in Coconut source)
    if _coconut_case_match_check_4 is False:  #768 (line in Coconut source)
        if TYPE_CHECKING:  #768 (line in Coconut source)
            _coconut_case_match_to_4 = _coconut_case_match_to_4_orig  #768 (line in Coconut source)
            _coconut_match_set_name_annotated = _coconut.unmatched  #768 (line in Coconut source)
            annotated = _coconut.unmatched  #768 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_4, _Annotated):  #768 (line in Coconut source)
            _coconut_match_temp_66 = _coconut_case_match_to_4 if _coconut_type(_coconut_case_match_to_4) is _Annotated and _coconut.len(_coconut_case_match_to_4) == 2 else _coconut_match_data_fields(_coconut_case_match_to_4, _Annotated, '_Annotated', 2)  #768 (line in Coconut source)
            if _coconut_match_temp_66 is not None:  #768 (line in Coconut source)
                _coconut_match_set_name_annotated = _coconut_match_temp_66[1]  #768 (line in Coconut source)
                _coconut_case_match_check_4 = True  #768 (line in Coconut source)
        if _coconut_case_match_check_4:  #768 (line in Coconut source)
            annotated = _coconut_match_set_name_annotated  #768 (line in Coconut source)
        if _coconut_case_match_check_4 is True:  #768 (line in Coconut source)
            return annotated  #769 (line in Coconut source)
    if _coconut_case_match_check_4 is False:  #770 (line in Coconut source)
        if TYPE_CHECKING:  #770 (line in Coconut source)
            _coconut_case_match_to_4 = _coconut_case_match_to_4_orig  #770 (line in Coconut source)
            _coconut_match_set_name_altered = _coconut.unmatched  #770 (line in Coconut source)
            altered = _coconut.unmatched  #770 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_4, _Alter):  #770 (line in Coconut source)
            _coconut_match_temp_67 = _coconut_case_match_to_4 if _coconut_type(_coconut_case_match_to_4) is _Alter and _coconut.len(_coconut_case_match_to_4) == 2 else _coconut_match_data_fields(_coconut_case_match_to_4, _Alter, '_Alter', 2)  #770 (line in Coconut source)
            if _coconut_match_temp_67 is not None:  #770 (line in Coconut source)
                _coconut_match_set_name_altered = _coconut_match_temp_67[1]  #770 (line in Coconut source)
                _coconut_case_match_check_4 = True  #770 (line in Coconut source)
        if _coconut_case_match_check_4:  #770 (line in Coconut source)
            altered = _coconut_match_set_name_altered  #770 (line in Coconut source)
        if _coconut_case_match_check_4 is True:  #770 (line in Coconut source)
            return altered  #771 (line in Coconut source)
    return None  #773 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_child)  #756 (line in Coconut source)


def _line_length(width: PageWidth) -> float:  #776 (line in Coconut source)
    return (width.lineLength if (_coconut.isinstance)(width, AvailablePerLine) else _math.inf)  #777 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_line_length)  #776 (line in Coconut source)


@_coconut_tco  #781 (line in Coconut source)
def _fits_item(  #781 (line in Coconut source)
    page: _Page,  #782 (line in Coconut source)
    limit: float,  #783 (line in Coconut source)
    min_nesting: _coconut.typing.Optional[int],  #784 (line in Coconut source)
    cc: int,  #785 (line in Coconut source)
    item: _Item,  #786 (line in Coconut source)
    rest: T.Any,  #787 (line in Coconut source)
    others: T.Any  #788 (line in Coconut source)
    ) -> bool:  #789 (line in Coconut source)
    i, flat, _, doc = item  #790 (line in Coconut source)
    next_doc: T.Any = _child(page, cc, item)  #791 (line in Coconut source)
    _coconut_case_match_to_5 = doc  #792 (line in Coconut source)
    _coconut_case_match_check_5 = False  # type: _coconut.bool  #793 (line in Coconut source)
    if TYPE_CHECKING:  #793 (line in Coconut source)
        _coconut_case_match_to_5_orig = _coconut_case_match_to_5  #793 (line in Coconut source)
        _coconut_match_set_name_t = _coconut.unmatched  #793 (line in Coconut source)
        t = _coconut.unmatched  #793 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_5, _Text):  #793 (line in Coconut source)
        _coconut_match_temp_68 = _coconut_case_match_to_5 if _coconut_type(_coconut_case_match_to_5) is _Text and _coconut.len(_coconut_case_match_to_5) == 1 else _coconut_match_data_fields(_coconut_case_match_to_5, _Text, '_Text', 1)  #793 (line in Coconut source)
        if _coconut_match_temp_68 is not None:  #793 (line in Coconut source)
            _coconut_match_set_name_t = _coconut_match_temp_68[0]  #793 (line in Coconut source)
            _coconut_case_match_check_5 = True  #793 (line in Coconut source)
    if _coconut_case_match_check_5:  #793 (line in Coconut source)
        t = _coconut_match_set_name_t  #793 (line in Coconut source)
    if _coconut_case_match_check_5 is True:  #793 (line in Coconut source)
        return _coconut_tail_call_of(_fits)(page, limit, min_nesting, ((cc + len(t), rest), others))  #794 (line in Coconut source)
    if _coconut_case_match_check_5 is False:  #795 (line in Coconut source)
        if not TYPE_CHECKING:  #795 (line in Coconut source)
            _coconut_case_fact_1 = _coconut.isinstance(_coconut_case_match_to_5, _Line)  #795 (line in Coconut source)
        if TYPE_CHECKING or _coconut_case_fact_1:  #795 (line in Coconut source)
            if TYPE_CHECKING:  #795 (line in Coconut source)
                _coconut_case_match_to_5 = _coconut_case_match_to_5_orig  #795 (line in Coconut source)
            if (not TYPE_CHECKING or _coconut.isinstance(_coconut_case_match_to_5, _Line)):  #795 (line in Coconut source)
                _coconut_match_temp_69 = _coconut_case_match_to_5 if _coconut_type(_coconut_case_match_to_5) is _Line and _coconut.len(_coconut_case_match_to_5) == 0 else _coconut_match_data_fields(_coconut_case_match_to_5, _Line, '_Line', 0)  #795 (line in Coconut source)
                if _coconut_match_temp_69 is not None:  #795 (line in Coconut source)
                    _coconut_case_match_check_5 = True  #795 (line in Coconut source)
            if _coconut_case_match_check_5 and not (flat):  #795 (line in Coconut source)
                _coconut_case_match_check_5 = False  #795 (line in Coconut source)
                if not TYPE_CHECKING:  #795 (line in Coconut source)
                    _coconut_case_fact_1 = _coconut.isinstance(_coconut_case_match_to_5, _Line)  #795 (line in Coconut source)

        if _coconut_case_match_check_5 is True:  #795 (line in Coconut source)
            if TYPE_CHECKING:  #795 (line in Coconut source)
                assert flat  #795 (line in Coconut source)
            return _coconut_tail_call_of(_fits)(page, limit, min_nesting, others)  #796 (line in Coconut source)
    if _coconut_case_match_check_5 is False:  #797 (line in Coconut source)
        if TYPE_CHECKING or _coconut_case_fact_1:  #797 (line in Coconut source)
            if TYPE_CHECKING:  #797 (line in Coconut source)
                _coconut_case_match_to_5 = _coconut_case_match_to_5_orig  #797 (line in Coconut source)
            if (not TYPE_CHECKING or _coconut.isinstance(_coconut_case_match_to_5, _Line)):  #797 (line in Coconut source)
                _coconut_match_temp_70 = _coconut_case_match_to_5 if _coconut_type(_coconut_case_match_to_5) is _Line and _coconut.len(_coconut_case_match_to_5) == 0 else _coconut_match_data_fields(_coconut_case_match_to_5, _Line, '_Line', 0)  #797 (line in Coconut source)
                if _coconut_match_temp_70 is not None:  #797 (line in Coconut source)
                    _coconut_case_match_check_5 = True  #797 (line in Coconut source)
            if _coconut_case_match_check_5 and not (min_nesting is not None and i > min_nesting):  #797 (line in Coconut source)
                _coconut_case_match_check_5 = False  #797 (line in Coconut source)
                if not TYPE_CHECKING:  #797 (line in Coconut source)
                    _coconut_case_fact_1 = _coconut.isinstance(_coconut_case_match_to_5, _Line)  #797 (line in Coconut source)
        # (the choices made on the line that fits are settled, so its other alternatives are dropped)
        if _coconut_case_match_check_5 is True:  #797 (line in Coconut source)
            if TYPE_CHECKING:  #797 (line in Coconut source)
                assert min_nesting is not None and i > min_nesting  #797 (line in Coconut source)

            return _coconut_tail_call_of(_fits)(page, _line_length(page.width), min_nesting, ((i, rest), ()))  #799 (line in Coconut source)
    if _coconut_case_match_check_5 is False:  #800 (line in Coconut source)
        if TYPE_CHECKING or _coconut_case_fact_1:  #800 (line in Coconut source)
            if TYPE_CHECKING:  #800 (line in Coconut source)
                _coconut_case_match_to_5 = _coconut_case_match_to_5_orig  #800 (line in Coconut source)
            if (not TYPE_CHECKING or _coconut.isinstance(_coconut_case_match_to_5, _Line)):  #800 (line in Coconut source)
                _coconut_match_temp_71 = _coconut_case_match_to_5 if _coconut_type(_coconut_case_match_to_5) is _Line and _coconut.len(_coconut_case_match_to_5) == 0 else _coconut_match_data_fields(_coconut_case_match_to_5, _Line, '_Line', 0)  #800 (line in Coconut source)
                if _coconut_match_temp_71 is not None:  #800 (line in Coconut source)
                    _coconut_case_match_check_5 = True  #800 (line in Coconut source)
        if _coconut_case_match_check_5 is True:  #800 (line in Coconut source)
            return True  #801 (line in Coconut source)
    if _coconut_case_match_check_5 is False:  #802 (line in Coconut source)
        if TYPE_CHECKING:  #802 (line in Coconut source)
            _coconut_case_match_to_5 = _coconut_case_match_to_5_orig  #802 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_5, _Fail):  #802 (line in Coconut source)
            _coconut_match_temp_72 = _coconut_case_match_to_5 if _coconut_type(_coconut_case_match_to_5) is _Fail and _coconut.len(_coconut_case_match_to_5) == 0 else _coconut_match_data_fields(_coconut_case_match_to_5, _Fail, '_Fail', 0)  #802 (line in Coconut source)
            if _coconut_match_temp_72 is not None:  #802 (line in Coconut source)
                _coconut_case_match_check_5 = True  #802 (line in Coconut source)
        if _coconut_case_match_check_5 is True:  #802 (line in Coconut source)
            return _coconut_tail_call_of(_fits)(page, limit, min_nesting, others)  #803 (line in Coconut source)
    if _coconut_case_match_check_5 is False:  #804 (line in Coconut source)
        if TYPE_CHECKING:  #804 (line in Coconut source)
            _coconut_case_match_to_5 = _coconut_case_match_to_5_orig  #804 (line in Coconut source)
            _coconut_match_set_name_left = _coconut.unmatched  #804 (line in Coconut source)
            _coconut_match_set_name_right = _coconut.unmatched  #804 (line in Coconut source)
            left = _coconut.unmatched  #804 (line in Coconut source)
            right = _coconut.unmatched  #804 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_5, _Cat):  #804 (line in Coconut source)
            _coconut_match_temp_73 = _coconut_case_match_to_5 if _coconut_type(_coconut_case_match_to_5) is _Cat and _coconut.len(_coconut_case_match_to_5) == 2 else _coconut_match_data_fields(_coconut_case_match_to_5, _Cat, '_Cat', 2)  #804 (line in Coconut source)
            if _coconut_match_temp_73 is not None:  #804 (line in Coconut source)
                _coconut_match_set_name_left = _coconut_match_temp_73[0]  #804 (line in Coconut source)
                _coconut_match_set_name_right = _coconut_match_temp_73[1]  #804 (line in Coconut source)
                _coconut_case_match_check_5 = True  #804 (line in Coconut source)
        if _coconut_case_match_check_5:  #804 (line in Coconut source)
            left = _coconut_match_set_name_left  #804 (line in Coconut source)
            right = _coconut_match_set_name_right  #804 (line in Coconut source)
        if _coconut_case_match_check_5 is True:  #804 (line in Coconut source)
            return _coconut_tail_call_of(_fits)(  #805 (line in Coconut source)
                page,  #806 (line in Coconut source)
                limit,  #807 (line in Coconut source)
                min_nesting,  #808 (line in Coconut source)
                ((cc, _push(item, left, _push(item, right, rest))), others))  #809 (line in Coconut source)
    if _coconut_case_match_check_5 is False:  #811 (line in Coconut source)
        if TYPE_CHECKING:  #811 (line in Coconut source)
            _coconut_case_match_to_5 = _coconut_case_match_to_5_orig  #811 (line in Coconut source)
            assert not _coconut.isinstance(doc, (_Text, _Line, _Fail, _Cat))  #811 (line in Coconut source)
            _coconut_match_set_name_j = _coconut.unmatched  #811 (line in Coconut source)
            j = _coconut.unmatched  #811 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_5, _Nest):  #811 (line in Coconut source)
            _coconut_match_temp_74 = _coconut_case_match_to_5 if _coconut_type(_coconut_case_match_to_5) is _Nest and _coconut.len(_coconut_case_match_to_5) == 2 else _coconut_match_data_fields(_coconut_case_match_to_5, _Nest, '_Nest', 2)  #811 (line in Coconut source)
            if _coconut_match_temp_74 is not None:  #811 (line in Coconut source)
                _coconut_match_set_name_j = _coconut_match_temp_74[0]  #811 (line in Coconut source)
                _coconut_case_match_check_5 = True  #811 (line in Coconut source)
        if _coconut_case_match_check_5:  #811 (line in Coconut source)
            j = _coconut_match_set_name_j  #811 (line in Coconut source)
        if _coconut_case_match_check_5 is True:  #811 (line in Coconut source)
            if TYPE_CHECKING:  #811 (line in Coconut source)
                assert _coconut.isinstance(doc, _Nest)  #811 (line in Coconut source)
            return _coconut_tail_call_of(_fits)(  #812 (line in Coconut source)
                page,  #813 (line in Coconut source)
                limit,  #814 (line in Coconut source)
                min_nesting,  #815 (line in Coconut source)
                ((cc, (item._replace(indent=i + j, doc=next_doc), rest)), others))  #816 (line in Coconut source)
    if _coconut_case_match_check_5 is False:  #818 (line in Coconut source)
        if TYPE_CHECKING:  #818 (line in Coconut source)
            _coconut_case_match_to_5 = _coconut_case_match_to_5_orig  #818 (line in Coconut source)
            assert not _coconut.isinstance(doc, _Nest)  #818 (line in Coconut source)
            _coconut_match_set_name_x = _coconut.unmatched  #818 (line in Coconut source)
            _coconut_match_set_name_y = _coconut.unmatched  #818 (line in Coconut source)
            x = _coconut.unmatched  #818 (line in Coconut source)
            y = _coconut.unmatched  #818 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_5, _Union):  #818 (line in Coconut source)
            _coconut_match_temp_75 = _coconut_case_match_to_5 if _coconut_type(_coconut_case_match_to_5) is _Union and _coconut.len(_coconut_case_match_to_5) == 2 else _coconut_match_data_fields(_coconut_case_match_to_5, _Union, '_Union', 2)  #818 (line in Coconut source)
            if _coconut_match_temp_75 is not None:  #818 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_75[0]  #818 (line in Coconut source)
                _coconut_match_set_name_y = _coconut_match_temp_75[1]  #818 (line in Coconut source)
                _coconut_case_match_check_5 = True  #818 (line in Coconut source)
        if _coconut_case_match_check_5:  #818 (line in Coconut source)
            x = _coconut_match_set_name_x  #818 (line in Coconut source)
            y = _coconut_match_set_name_y  #818 (line in Coconut source)
        if _coconut_case_match_check_5 is True:  #818 (line in Coconut source)
            if TYPE_CHECKING:  #818 (line in Coconut source)
                assert _coconut.isinstance(doc, _Union)  #818 (line in Coconut source)
            return _coconut_tail_call_of(_fits)(  #819 (line in Coconut source)
                page,  #820 (line in Coconut source)
                limit,  #821 (line in Coconut source)
                min_nesting, (  #822 (line in Coconut source)
                    (cc, (item._replace(flat=True, doc=x), rest)),  #824 (line in Coconut source)
                    others if flat else ((cc, _push(item, y, rest)), others)))  #825 (line in Coconut source)
    if _coconut_case_match_check_5 is False:  #828 (line in Coconut source)
        if TYPE_CHECKING:  #828 (line in Coconut source)
            _coconut_case_match_to_5 = _coconut_case_match_to_5_orig  #828 (line in Coconut source)
        _coconut_case_match_check_5 = True  #828 (line in Coconut source)
        if _coconut_case_match_check_5 and not (next_doc is not None):  #828 (line in Coconut source)
            _coconut_case_match_check_5 = False  #828 (line in Coconut source)

        if _coconut_case_match_check_5 is True:  #828 (line in Coconut source)
            if TYPE_CHECKING:  #828 (line in Coconut source)
                assert next_doc is not None  #828 (line in Coconut source)
            return _coconut_tail_call_of(_fits)(  #829 (line in Coconut source)
                page, limit, min_nesting, ((cc, _push(item, next_doc, rest)), others))  #830 (line in Coconut source)
    if _coconut_case_match_check_5 is False:  #832 (line in Coconut source)
        return _coconut_tail_call_of(_fits)(page, limit, min_nesting, ((cc, rest), others))  #833 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_fits_item)  #781 (line in Coconut source)


def _fix_trailing(out: T.Any) -> SimpleDocStream:  #836 (line in Coconut source)
    # out as a tuple in order, dropping the indentation of empty lines
    _coconut_where_elems_0 = ((tuple)([_coconut_obj[0] for _coconut_obj in (takewhile)(bool, (iterate)(_coconut.operator.itemgetter((1)), out))]))[::-1]  #844 (line in Coconut source)


    return tuple(  #838 (line in Coconut source)
        (SLine(0) if (_coconut.isinstance)(x, SLine) and (  #839 (line in Coconut source)
            after is None or (_coconut.isinstance)(after, SLine)  #840 (line in Coconut source)
        ) else x  #841 (line in Coconut source)
        for x, after in zip(_coconut_where_elems_0, _coconut_where_elems_0[1:] + (None,))))  #842 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_fix_trailing)  #836 (line in Coconut source)


@_coconut_tco  #847 (line in Coconut source)
def layoutPretty(options: LayoutOptions, doc: T.Any) -> SimpleDocStream:  #847 (line in Coconut source)
    """
    layoutPretty :: LayoutOptions -> Doc ann -> SimpleDocStream ann
    -- a group goes on one line if it, and the rest of the line after it,
    --  fits in the page width (and the ribbon: lineLength * ribbonFraction
    --  non-indentation characters)
    """  #853 (line in Coconut source)
    return _coconut_tail_call_of(_layout)(_Page(options.layoutPageWidth, False), _doc(doc))  #854 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(layoutPretty)  #847 (line in Coconut source)


@_coconut_tco  #857 (line in Coconut source)
def layoutSmart(options: LayoutOptions, doc: T.Any) -> SimpleDocStream:  #857 (line in Coconut source)
    """
    layoutSmart :: LayoutOptions -> Doc ann -> SimpleDocStream ann
    -- layoutPretty, but a group only goes on one line if the lines after it
    --  that are indented further than it also fit, which breaks earlier
    --  rather than overflowing later
    """  #863 (line in Coconut source)
    return _coconut_tail_call_of(_layout)(_Page(options.layoutPageWidth, True), _doc(doc))  #864 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(layoutSmart)  #857 (line in Coconut source)


@_coconut_tco  #867 (line in Coconut source)
def layoutCompact(doc: T.Any) -> SimpleDocStream:  #867 (line in Coconut source)
    """
    layoutCompact :: Doc ann -> SimpleDocStream ann
    -- every group broken and no indentation: fast, for output read by programs
    """  #871 (line in Coconut source)
    return _coconut_tail_call_of(_layout)(None, _doc(doc))  #872 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(layoutCompact)  #867 (line in Coconut source)


def _annotation_kept(kept: T.Any, elem: SimpleDoc) -> T.Any:  #875 (line in Coconut source)
    """For alterAnnotationsS: whether each annotation that's open is kept (innermost first, as a cons list)."""  #876 (line in Coconut source)
    _coconut_case_match_to_6 = elem  #877 (line in Coconut source)
    _coconut_case_match_check_6 = False  # type: _coconut.bool  #878 (line in Coconut source)
    if TYPE_CHECKING:  #878 (line in Coconut source)
        _coconut_case_match_to_6_orig = _coconut_case_match_to_6  #878 (line in Coconut source)
        _coconut_match_set_name_ann = _coconut.unmatched  #878 (line in Coconut source)
        ann = _coconut.unmatched  #878 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_6, SAnnPush):  #878 (line in Coconut source)
        _coconut_match_temp_76 = _coconut_case_match_to_6 if _coconut_type(_coconut_case_match_to_6) is SAnnPush and _coconut.len(_coconut_case_match_to_6) == 1 else _coconut_match_data_fields(_coconut_case_match_to_6, SAnnPush, 'SAnnPush', 1)  #878 (line in Coconut source)
        if _coconut_match_temp_76 is not None:  #878 (line in Coconut source)
            _coconut_match_set_name_ann = _coconut_match_temp_76[0]  #878 (line in Coconut source)
            _coconut_case_match_check_6 = True  #878 (line in Coconut source)
    if _coconut_case_match_check_6:  #878 (line in Coconut source)
        ann = _coconut_match_set_name_ann  #878 (line in Coconut source)
    if _coconut_case_match_check_6 is True:  #878 (line in Coconut source)
        return (bool(ann), kept)  #878 (line in Coconut source)
    if _coconut_case_match_check_6 is False:  #879 (line in Coconut source)
        if TYPE_CHECKING:  #879 (line in Coconut source)
            _coconut_case_match_to_6 = _coconut_case_match_to_6_orig  #879 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_6, SAnnPop):  #879 (line in Coconut source)
            _coconut_match_temp_77 = _coconut_case_match_to_6 if _coconut_type(_coconut_case_match_to_6) is SAnnPop and _coconut.len(_coconut_case_match_to_6) == 0 else _coconut_match_data_fields(_coconut_case_match_to_6, SAnnPop, 'SAnnPop', 0)  #879 (line in Coconut source)
            if _coconut_match_temp_77 is not None:  #879 (line in Coconut source)
                _coconut_case_match_check_6 = True  #879 (line in Coconut source)
        if _coconut_case_match_check_6 is True:  #879 (line in Coconut source)
            return kept[1]  #879 (line in Coconut source)
    return kept  #880 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_annotation_kept)  #875 (line in Coconut source)


def alterAnnotationsS(  #883 (line in Coconut source)
    func: _coconut.typing.Callable[[T.Any], Maybe[T.Any]],  #884 (line in Coconut source)
    stream: SimpleDocStream  #885 (line in Coconut source)
    ) -> SimpleDocStream:  #886 (line in Coconut source)
    """
    alterAnnotationsS :: (ann -> Maybe ann') -> SimpleDocStream ann -> SimpleDocStream ann'
    """  #889 (line in Coconut source)
    _coconut_where_altered_0 = [  #899 (line in Coconut source)
        SAnnPush(func(elem.ann)) if (_coconut.isinstance)(elem, SAnnPush) else elem  #900 (line in Coconut source)
        for elem in stream]  #901 (line in Coconut source)


    return tuple(  #890 (line in Coconut source)
        (SAnnPush(elem.ann.x) if (_coconut.isinstance)(elem, SAnnPush) else elem  #891 (line in Coconut source)
        for elem, kept in zip(_coconut_where_altered_0, scan(_annotation_kept, _coconut_where_altered_0, ()))  #892 (line in Coconut source)
        if (  #893 (line in Coconut source)
            kept[0]  #894 (line in Coconut source)
            if (_coconut.isinstance)(elem, SAnnPop)  #895 (line in Coconut source)
            else not (_coconut.isinstance)(elem, SAnnPush) or bool(elem.ann))))  #896 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(alterAnnotationsS)  #883 (line in Coconut source)


@_coconut_tco  #905 (line in Coconut source)
def reAnnotateS(func: _coconut.typing.Callable[[T.Any], T.Any], stream: SimpleDocStream) -> SimpleDocStream:  #905 (line in Coconut source)
    """
    reAnnotateS :: (ann -> ann') -> SimpleDocStream ann -> SimpleDocStream ann'
    """  #908 (line in Coconut source)
    return _coconut_tail_call_of(alterAnnotationsS)(_coconut_base_compose(func, (Just, 0, False)), stream)  #909 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(reAnnotateS)  #905 (line in Coconut source)


@_coconut_tco  #912 (line in Coconut source)
def unAnnotateS(stream: SimpleDocStream) -> SimpleDocStream:  #912 (line in Coconut source)
    """
    unAnnotateS :: SimpleDocStream ann -> SimpleDocStream xxx
    """  #915 (line in Coconut source)
    return _coconut_tail_call_of(alterAnnotationsS)(const(nothing), stream)  #916 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(unAnnotateS)  #912 (line in Coconut source)


def removeTrailingWhitespace(stream: SimpleDocStream) -> SimpleDocStream:  #919 (line in Coconut source)
    """
    removeTrailingWhitespace :: SimpleDocStream ann -> SimpleDocStream ann
    -- except inside of annotations
    """  #923 (line in Coconut source)
    _coconut_where_kept_0, _coconut_where___0, _coconut_where___0 = reduce(_trim, reversed(stream), ((), True, 0))  #925 (line in Coconut source)
    _coconut_where_out_0 = (  #926 (line in Coconut source)
        (tuple)(  #931 (line in Coconut source)
        [_coconut_obj[0] for _coconut_obj in  #930 (line in Coconut source)
        (takewhile)(bool,  #929 (line in Coconut source)
        (iterate)(_coconut.operator.itemgetter((1)), _coconut_where_kept_0))]))  #928 (line in Coconut source)


    return _coconut_where_out_0  #924 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(removeTrailingWhitespace)  #919 (line in Coconut source)


def _trim(state: (_coconut.typing.Tuple[T.Any, bool, int]), elem: SimpleDoc) -> (_coconut.typing.Tuple[T.Any, bool, int]):  #935 (line in Coconut source)
    """
    Goes back through a stream, with what's kept of the rest of it (as a cons
    list), whether nothing but whitespace is left on the line, and how many
    annotations are open.
    """  #940 (line in Coconut source)
    rest, at_end, depth = state  #941 (line in Coconut source)
    _coconut_case_match_to_7 = elem  #942 (line in Coconut source)
    _coconut_case_match_check_7 = False  # type: _coconut.bool  #943 (line in Coconut source)
    if TYPE_CHECKING:  #943 (line in Coconut source)
        _coconut_case_match_to_7_orig = _coconut_case_match_to_7  #943 (line in Coconut source)
        _coconut_match_set_name_text = _coconut.unmatched  #943 (line in Coconut source)
        text = _coconut.unmatched  #943 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_7, SText):  #943 (line in Coconut source)
        _coconut_match_temp_78 = _coconut_case_match_to_7 if _coconut_type(_coconut_case_match_to_7) is SText and _coconut.len(_coconut_case_match_to_7) == 1 else _coconut_match_data_fields(_coconut_case_match_to_7, SText, 'SText', 1)  #943 (line in Coconut source)
        if _coconut_match_temp_78 is not None:  #943 (line in Coconut source)
            _coconut_match_set_name_text = _coconut_match_temp_78[0]  #943 (line in Coconut source)
            _coconut_case_match_check_7 = True  #943 (line in Coconut source)
    if _coconut_case_match_check_7:  #943 (line in Coconut source)
        text = _coconut_match_set_name_text  #943 (line in Coconut source)
    if _coconut_case_match_check_7 and not (at_end and depth == 0):  #943 (line in Coconut source)
        _coconut_case_match_check_7 = False  #943 (line in Coconut source)

    if _coconut_case_match_check_7 is True:  #943 (line in Coconut source)
        if TYPE_CHECKING:  #943 (line in Coconut source)
            assert at_end and depth == 0  #943 (line in Coconut source)
        trimmed = text.rstrip(" ")  #944 (line in Coconut source)
        return (  #945 (line in Coconut source)
            ((SText(trimmed), rest), False, depth)  #946 (line in Coconut source)
            if trimmed  #947 (line in Coconut source)
            else (rest, True, depth))  #948 (line in Coconut source)
    if _coconut_case_match_check_7 is False:  #950 (line in Coconut source)
        if TYPE_CHECKING:  #950 (line in Coconut source)
            _coconut_case_match_to_7 = _coconut_case_match_to_7_orig  #950 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_7, SText):  #950 (line in Coconut source)
            _coconut_match_temp_79 = _coconut_case_match_to_7 if _coconut_type(_coconut_case_match_to_7) is SText and _coconut.len(_coconut_case_match_to_7) == 1 else _coconut_match_data_fields(_coconut_case_match_to_7, SText, 'SText', 1)  #950 (line in Coconut source)
            if _coconut_match_temp_79 is not None:  #950 (line in Coconut source)
                _coconut_case_match_check_7 = True  #950 (line in Coconut source)
        if _coconut_case_match_check_7 is True:  #950 (line in Coconut source)
            if TYPE_CHECKING:  #950 (line in Coconut source)
                assert _coconut.isinstance(elem, SText)  #950 (line in Coconut source)
            return ((elem, rest), False, depth)  #951 (line in Coconut source)
    if _coconut_case_match_check_7 is False:  #952 (line in Coconut source)
        if TYPE_CHECKING:  #952 (line in Coconut source)
            _coconut_case_match_to_7 = _coconut_case_match_to_7_orig  #952 (line in Coconut source)
            assert not _coconut.isinstance(elem, SText)  #952 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_7, SLine):  #952 (line in Coconut source)
            _coconut_match_temp_80 = _coconut_case_match_to_7 if _coconut_type(_coconut_case_match_to_7) is SLine and _coconut.len(_coconut_case_match_to_7) == 1 else _coconut_match_data_fields(_coconut_case_match_to_7, SLine, 'SLine', 1)  #952 (line in Coconut source)
            if _coconut_match_temp_80 is not None:  #952 (line in Coconut source)
                _coconut_case_match_check_7 = True  #952 (line in Coconut source)
        if _coconut_case_match_check_7 is True:  #952 (line in Coconut source)
            if TYPE_CHECKING:  #952 (line in Coconut source)
                assert _coconut.isinstance(elem, SLine)  #952 (line in Coconut source)
            return ((SLine(0) if at_end and depth == 0 else elem, rest), True, depth)  #953 (line in Coconut source)
    if _coconut_case_match_check_7 is False:  #954 (line in Coconut source)
        if TYPE_CHECKING:  #954 (line in Coconut source)
            _coconut_case_match_to_7 = _coconut_case_match_to_7_orig  #954 (line in Coconut source)
            assert not _coconut.isinstance(elem, SLine)  #954 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_7, SAnnPop):  #954 (line in Coconut source)
            _coconut_match_temp_81 = _coconut_case_match_to_7 if _coconut_type(_coconut_case_match_to_7) is SAnnPop and _coconut.len(_coconut_case_match_to_7) == 0 else _coconut_match_data_fields(_coconut_case_match_to_7, SAnnPop, 'SAnnPop', 0)  #954 (line in Coconut source)
            if _coconut_match_temp_81 is not None:  #954 (line in Coconut source)
                _coconut_case_match_check_7 = True  #954 (line in Coconut source)
        if _coconut_case_match_check_7 is True:  #954 (line in Coconut source)
            if TYPE_CHECKING:  #954 (line in Coconut source)
                assert _coconut.isinstance(elem, SAnnPop)  #954 (line in Coconut source)
            return ((elem, rest), at_end, depth + 1)  #955 (line in Coconut source)
    if _coconut_case_match_check_7 is False:  #956 (line in Coconut source)
        if TYPE_CHECKING:  #956 (line in Coconut source)
            _coconut_case_match_to_7 = _coconut_case_match_to_7_orig  #956 (line in Coconut source)
            assert not _coconut.isinstance(elem, SAnnPop)  #956 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_7, SAnnPush):  #956 (line in Coconut source)
            _coconut_match_temp_82 = _coconut_case_match_to_7 if _coconut_type(_coconut_case_match_to_7) is SAnnPush and _coconut.len(_coconut_case_match_to_7) == 1 else _coconut_match_data_fields(_coconut_case_match_to_7, SAnnPush, 'SAnnPush', 1)  #956 (line in Coconut source)
            if _coconut_match_temp_82 is not None:  #956 (line in Coconut source)
                _coconut_case_match_check_7 = True  #956 (line in Coconut source)
        if _coconut_case_match_check_7 is True:  #956 (line in Coconut source)
            if TYPE_CHECKING:  #956 (line in Coconut source)
                assert _coconut.isinstance(elem, SAnnPush)  #956 (line in Coconut source)
            return ((elem, rest), False, depth - 1)  #957 (line in Coconut source)


    if _coconut_case_match_check_7 is False:  #942 (line in Coconut source)
        if TYPE_CHECKING:  #942 (line in Coconut source)
            _coconut_case_match_to_7 = _coconut_case_match_to_7_orig  #942 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_7, SText) or _coconut.isinstance(_coconut_case_match_to_7, SLine) or _coconut.isinstance(_coconut_case_match_to_7, SAnnPop) or _coconut.isinstance(_coconut_case_match_to_7, SAnnPush):  #942 (line in Coconut source)
                _coconut.match_already_handled()  #942 (line in Coconut source)
            else:  #942 (line in Coconut source)
                _coconut.match_must_be_total(_coconut_case_match_to_7)  #942 (line in Coconut source)
                _coconut.match_unhandled(_coconut_case_match_to_7)  #942 (line in Coconut source)
            assert not _coconut.isinstance(elem, SAnnPush)  #942 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_trim)  #935 (line in Coconut source)


def _render(x: SimpleDoc) -> str:  #960 (line in Coconut source)
    _coconut_case_match_to_8 = x  #961 (line in Coconut source)
    _coconut_case_match_check_8 = False  # type: _coconut.bool  #962 (line in Coconut source)
    if TYPE_CHECKING:  #962 (line in Coconut source)
        _coconut_case_match_to_8_orig = _coconut_case_match_to_8  #962 (line in Coconut source)
        _coconut_match_set_name_t = _coconut.unmatched  #962 (line in Coconut source)
        t = _coconut.unmatched  #962 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_8, SText):  #962 (line in Coconut source)
        _coconut_match_temp_83 = _coconut_case_match_to_8 if _coconut_type(_coconut_case_match_to_8) is SText and _coconut.len(_coconut_case_match_to_8) == 1 else _coconut_match_data_fields(_coconut_case_match_to_8, SText, 'SText', 1)  #962 (line in Coconut source)
        if _coconut_match_temp_83 is not None:  #962 (line in Coconut source)
            _coconut_match_set_name_t = _coconut_match_temp_83[0]  #962 (line in Coconut source)
            _coconut_case_match_check_8 = True  #962 (line in Coconut source)
    if _coconut_case_match_check_8:  #962 (line in Coconut source)
        t = _coconut_match_set_name_t  #962 (line in Coconut source)
    if _coconut_case_match_check_8 is True:  #962 (line in Coconut source)
        return t  #963 (line in Coconut source)
    if _coconut_case_match_check_8 is False:  #964 (line in Coconut source)
        if TYPE_CHECKING:  #964 (line in Coconut source)
            _coconut_case_match_to_8 = _coconut_case_match_to_8_orig  #964 (line in Coconut source)
            _coconut_match_set_name_i = _coconut.unmatched  #964 (line in Coconut source)
            i = _coconut.unmatched  #964 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_8, SLine):  #964 (line in Coconut source)
            _coconut_match_temp_84 = _coconut_case_match_to_8 if _coconut_type(_coconut_case_match_to_8) is SLine and _coconut.len(_coconut_case_match_to_8) == 1 else _coconut_match_data_fields(_coconut_case_match_to_8, SLine, 'SLine', 1)  #964 (line in Coconut source)
            if _coconut_match_temp_84 is not None:  #964 (line in Coconut source)
                _coconut_match_set_name_i = _coconut_match_temp_84[0]  #964 (line in Coconut source)
                _coconut_case_match_check_8 = True  #964 (line in Coconut source)
        if _coconut_case_match_check_8:  #964 (line in Coconut source)
            i = _coconut_match_set_name_i  #964 (line in Coconut source)
        if _coconut_case_match_check_8 is True:  #964 (line in Coconut source)
            return "\n" + " " * i  #965 (line in Coconut source)
    if _coconut_case_match_check_8 is False:  #966 (line in Coconut source)
        return ""  #967 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_render)  #960 (line in Coconut source)


def renderString(stream: SimpleDocStream) -> str:  #970 (line in Coconut source)
    """
    renderString :: SimpleDocStream ann -> String
    -- (Prettyprinter.Render.String) annotations are dropped
    """  #974 (line in Coconut source)
    return (  #975 (line in Coconut source)
        "".join(  #978 (line in Coconut source)
        (map)(_render, stream)))  #977 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(renderString)  #970 (line in Coconut source)


renderStrict = renderString  #982 (line in Coconut source)


@_coconut_tco  #985 (line in Coconut source)
def putDoc(doc: T.Any) -> IO[Unit]:  #985 (line in Coconut source)
    """
    putDoc :: Doc AnsiStyle -> IO ()
    -- (Prettyprinter.Util) print doc with the default options
    """  #989 (line in Coconut source)
    return _coconut_tail_call_of(putStr)(str(_doc(doc)))  #990 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(putDoc)  #985 (line in Coconut source)


__all__ = [  #993 (line in Coconut source)
    "Doc",  #994 (line in Coconut source)
    "pretty",  #995 (line in Coconut source)
    "viaShow",  #996 (line in Coconut source)
    "unsafeViaShow",  #997 (line in Coconut source)
    "emptyDoc",  #998 (line in Coconut source)
    "hardline",  #999 (line in Coconut source)
    "line",  #1000 (line in Coconut source)
    "line_",  #1001 (line in Coconut source)
    "softline",  #1002 (line in Coconut source)
    "softline_",  #1003 (line in Coconut source)
    "group",  #1004 (line in Coconut source)
    "flatAlt",  #1005 (line in Coconut source)
    "nest",  #1006 (line in Coconut source)
    "column",  #1007 (line in Coconut source)
    "nesting",  #1008 (line in Coconut source)
    "pageWidth",  #1009 (line in Coconut source)
    "align",  #1010 (line in Coconut source)
    "hang",  #1011 (line in Coconut source)
    "indent",  #1012 (line in Coconut source)
    "spaces",  #1013 (line in Coconut source)
    "width",  #1014 (line in Coconut source)
    "fill",  #1015 (line in Coconut source)
    "fillBreak", "_coconut_op_U3c_U2b_U3e",  #1016 (line in Coconut source)
    "concatWith",  #1018 (line in Coconut source)
    "hsep",  #1019 (line in Coconut source)
    "vsep",  #1020 (line in Coconut source)
    "fillSep",  #1021 (line in Coconut source)
    "sep",  #1022 (line in Coconut source)
    "hcat",  #1023 (line in Coconut source)
    "vcat",  #1024 (line in Coconut source)
    "fillCat",  #1025 (line in Coconut source)
    "cat",  #1026 (line in Coconut source)
    "punctuate",  #1027 (line in Coconut source)
    "enclose",  #1028 (line in Coconut source)
    "surround",  #1029 (line in Coconut source)
    "encloseSep",  #1030 (line in Coconut source)
    "list",  #1031 (line in Coconut source)
    "tupled",  #1032 (line in Coconut source)
    "plural",  #1033 (line in Coconut source)
    "squotes",  #1034 (line in Coconut source)
    "dquotes",  #1035 (line in Coconut source)
    "parens",  #1036 (line in Coconut source)
    "angles",  #1037 (line in Coconut source)
    "brackets",  #1038 (line in Coconut source)
    "braces",  #1039 (line in Coconut source)
    "lparen",  #1040 (line in Coconut source)
    "rparen",  #1041 (line in Coconut source)
    "langle",  #1042 (line in Coconut source)
    "rangle",  #1043 (line in Coconut source)
    "lbracket",  #1044 (line in Coconut source)
    "rbracket",  #1045 (line in Coconut source)
    "lbrace",  #1046 (line in Coconut source)
    "rbrace",  #1047 (line in Coconut source)
    "squote",  #1048 (line in Coconut source)
    "dquote",  #1049 (line in Coconut source)
    "semi",  #1050 (line in Coconut source)
    "colon",  #1051 (line in Coconut source)
    "comma",  #1052 (line in Coconut source)
    "space",  #1053 (line in Coconut source)
    "dot",  #1054 (line in Coconut source)
    "slash",  #1055 (line in Coconut source)
    "backslash",  #1056 (line in Coconut source)
    "equals",  #1057 (line in Coconut source)
    "pipe",  #1058 (line in Coconut source)
    "annotate",  #1059 (line in Coconut source)
    "alterAnnotations",  #1060 (line in Coconut source)
    "unAnnotate",  #1061 (line in Coconut source)
    "reAnnotate",  #1062 (line in Coconut source)
    "PageWidth",  #1063 (line in Coconut source)
    "AvailablePerLine",  #1064 (line in Coconut source)
    "Unbounded",  #1065 (line in Coconut source)
    "LayoutOptions",  #1066 (line in Coconut source)
    "defaultLayoutOptions",  #1067 (line in Coconut source)
    "SimpleDoc",  #1068 (line in Coconut source)
    "SimpleDocStream",  #1069 (line in Coconut source)
    "SText",  #1070 (line in Coconut source)
    "SLine",  #1071 (line in Coconut source)
    "SAnnPush",  #1072 (line in Coconut source)
    "SAnnPop",  #1073 (line in Coconut source)
    "layoutPretty",  #1074 (line in Coconut source)
    "layoutSmart",  #1075 (line in Coconut source)
    "layoutCompact",  #1076 (line in Coconut source)
    "renderString",  #1077 (line in Coconut source)
    "renderStrict",  #1078 (line in Coconut source)
    "putDoc",  #1079 (line in Coconut source)
    "alterAnnotationsS",  #1080 (line in Coconut source)
    "reAnnotateS",  #1081 (line in Coconut source)
    "unAnnotateS",  #1082 (line in Coconut source)
    "removeTrailingWhitespace",  #1083 (line in Coconut source)
    "FusionDepth",  #1084 (line in Coconut source)
    "Shallow",  #1085 (line in Coconut source)
    "Deep",  #1086 (line in Coconut source)
    "fuse"]  #1087 (line in Coconut source)
