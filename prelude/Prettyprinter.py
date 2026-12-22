#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xb392578f

# Compiled with Coconut version 3.4.0-post_dev6
# This file was compiled from ../prelude-source/Prettyprinter.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Prettyprinter (the prettyprinter package): Wadler/Leijen-style pretty
printing.

A Doc describes a set of layouts; group(doc) lets doc go on one line when
it fits, and the layout algorithm picks the best layout for a page width:

    import prelude.Prettyprinter as P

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
import os as _coconut_os
_coconut_header_info = ('3.4.0-post_dev6', '39', True)
_coconut_cached__coconut__ = _coconut_sys.modules.get('__coconut__')
_coconut_file_dir = _coconut_os.path.dirname(_coconut_os.path.abspath(__file__))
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
from __coconut__ import _coconut_tail_call_of, _coconut_tco, _coconut_async_yield_from, _coconut_async_gen_return, _coconut_returning_async_gen, _namedtuple_of, _coconut, _coconut_Expected, _coconut_MatchError, _coconut_SupportsAdd, _coconut_SupportsMinus, _coconut_SupportsMul, _coconut_SupportsPow, _coconut_SupportsTruediv, _coconut_SupportsFloordiv, _coconut_SupportsMod, _coconut_SupportsAnd, _coconut_SupportsXor, _coconut_SupportsOr, _coconut_SupportsLshift, _coconut_SupportsRshift, _coconut_SupportsMatmul, _coconut_SupportsInv, _coconut_iter_getitem, _coconut_base_compose, _coconut_forward_compose, _coconut_back_compose, _coconut_forward_star_compose, _coconut_back_star_compose, _coconut_forward_dubstar_compose, _coconut_back_dubstar_compose, _coconut_pipe, _coconut_star_pipe, _coconut_dubstar_pipe, _coconut_back_pipe, _coconut_back_star_pipe, _coconut_back_dubstar_pipe, _coconut_none_pipe, _coconut_none_star_pipe, _coconut_none_dubstar_pipe, _coconut_bool_and, _coconut_bool_or, _coconut_none_coalesce, _coconut_minus, _coconut_map, _coconut_partial, _coconut_lambda_partial, _coconut_builtin_partial, _coconut_left_section, _coconut_complex_partial, _coconut_get_function_match_error, _coconut_base_pattern_func, _coconut_addpattern, _coconut_sentinel, _coconut_assert, _coconut_raise, _coconut_mark_as_match, _coconut_mark_new_as_match, _coconut_gen_return, _coconut_returning_gen, _coconut_reiterable, _coconut_self_match_types, _coconut_self_match, _coconut_caught, _coconut_except_if, _coconut_tuple_getitem, _coconut_tuple_len, _coconut_all_fields, _coconut_dict_merge, _coconut_exec, _coconut_comma_op, _coconut_chain_op, _coconut_data_reduce, _coconut_arr_concat_op, _coconut_mk_anon_namedtuple, _coconut_mk_dict, _coconut_matmul, _coconut_py_str, _coconut_flatten, _coconut_multiset, _coconut_frozendict, _coconut_back_none_pipe, _coconut_back_none_star_pipe, _coconut_back_none_dubstar_pipe, _coconut_forward_none_compose, _coconut_back_none_compose, _coconut_forward_none_star_compose, _coconut_back_none_star_compose, _coconut_forward_none_dubstar_compose, _coconut_back_none_dubstar_compose, _coconut_call_or_coefficient, _coconut_in, _coconut_not_in, _coconut_attritemgetter, _coconut_if_op, _coconut_CoconutWarning, _coconut_lazy_module, _coconut_lazy_get, _coconut_type, _coconut_assert_msg, _coconut_eager_thunk, _coconut_update, _coconut_updater, _coconut_update_target, _coconut_match_signature, _coconut_implicit_lambda, _coconut_lazy_annotate_def, _coconut_lazy_annotate_namespace, _coconut_type_alias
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



import builtins as _builtins  #31 (line in Coconut source)
import math as _math  #32 (line in Coconut source)
if TYPE_CHECKING:  #33 (line in Coconut source)
    import typing as T  #33 (line in Coconut source)
else:  #33 (line in Coconut source)
    try:  #33 (line in Coconut source)
        T = _coconut.typing  #33 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #33 (line in Coconut source)
        raise _coconut.ImportError(_coconut.str(_coconut_imp_err))  #33 (line in Coconut source)

from prelude.base.instances import defines  #35 (line in Coconut source)
from prelude.base.instances import method  #35 (line in Coconut source)
from prelude.base.types import Unit  #36 (line in Coconut source)
from prelude.base.types import Just  #36 (line in Coconut source)
from prelude.base.types import nothing  #36 (line in Coconut source)
from prelude.base.show import show  #37 (line in Coconut source)
from prelude.base.io import IO  #38 (line in Coconut source)
from prelude.base.io import putStr  #38 (line in Coconut source)
from prelude.base.classes import _is_plain_tuple  #39 (line in Coconut source)


# Docs:


class _coconut_union_Doc(_coconut.union_base):  #45 (line in Coconut source)
    """
    data Doc ann
    """  #48 (line in Coconut source)
    __slots__ = ()  #45 (line in Coconut source)
    if TYPE_CHECKING:  #45 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[_Fail], _coconut.typing.Type[_Empty], _coconut.typing.Type[_Text], _coconut.typing.Type[_Line], _coconut.typing.Type[_FlatAlt], _coconut.typing.Type[_Cat], _coconut.typing.Type[_Nest], _coconut.typing.Type[_Union], _coconut.typing.Type[_Column], _coconut.typing.Type[_Nesting], _coconut.typing.Type[_WithPageWidth], _coconut.typing.Type[_Annotated], _coconut.typing.Type[_Alter]], ...]]'  #45 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_Doc]]'  #45 (line in Coconut source)
    else:  #45 (line in Coconut source)
        _coconut_union_variants = ('_Fail', '_Empty', '_Text', '_Line', '_FlatAlt', '_Cat', '_Nest', '_Union', '_Column', '_Nesting', '_WithPageWidth', '_Annotated', '_Alter')  #45 (line in Coconut source)

    @_coconut_tco  #64 (line in Coconut source)
    def __mappend__(self: Doc, other: T.Any) -> Doc:  # pyright: ignore[reportGeneralTypeIssues]  #64 (line in Coconut source)
        return _coconut_tail_call_of(_Cat)(self, _doc(other))  #64 (line in Coconut source)


    @staticmethod  #66 (line in Coconut source)
    @_coconut_tco  #67 (line in Coconut source)
    def __mempty__() -> Doc:  #67 (line in Coconut source)
        return _coconut_tail_call_of(_Empty)()  #67 (line in Coconut source)


    @_coconut_tco  # type: ignore[override]  #69 (line in Coconut source)
    def __add__(self: Doc, other: T.Any) -> Doc:  # pyright: ignore[reportGeneralTypeIssues]  # type: ignore[override]  #69 (line in Coconut source)
        return _coconut_tail_call_of(_Cat)(self, _doc(other))  # type: ignore[override]  #69 (line in Coconut source)


    @_coconut_tco  #71 (line in Coconut source)
    def __radd__(self: Doc, other: T.Any) -> Doc:  # pyright: ignore[reportGeneralTypeIssues]  #71 (line in Coconut source)
        return _coconut_tail_call_of(_Cat)(_doc(other), self)  #71 (line in Coconut source)


    @_coconut_tco  #73 (line in Coconut source)
    def __fmap__(self: Doc, func: _coconut.typing.Callable[[T.Any], T.Any]) -> Doc:  # pyright: ignore[reportGeneralTypeIssues]  #73 (line in Coconut source)
        return _coconut_tail_call_of(reAnnotate)(func, self)  #73 (line in Coconut source)


    @_coconut_tco  #75 (line in Coconut source)
    def __str__(self: Doc) -> str:  # pyright: ignore[reportGeneralTypeIssues]  #75 (line in Coconut source)
        return _coconut_tail_call_of(renderString)(layoutPretty(defaultLayoutOptions, self))  #75 (line in Coconut source)


    def __show__(self: Doc) -> str:  # pyright: ignore[reportGeneralTypeIssues]  #77 (line in Coconut source)
        return str(self)  #77 (line in Coconut source)



_coconut_union_Doc.__name__ = _coconut_union_Doc.__qualname__ = _coconut_py_str('Doc')  #45 (line in Coconut source)
class _Fail(_coconut_union_Doc, _coconut.collections.namedtuple("_Fail", ()), _coconut.union_variant):  #49 (line in Coconut source)
    __slots__ = ()  #49 (line in Coconut source)
    _coconut_is_data = True  #49 (line in Coconut source)
    __match_args__ = ()  #49 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #49 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #49 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #49 (line in Coconut source)
    def __eq__(self, other):  #49 (line in Coconut source)
        return self.__class__ is other.__class__ and _coconut.tuple.__eq__(self, other)  #49 (line in Coconut source)
    def __hash__(self):  #49 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #49 (line in Coconut source)
    if not TYPE_CHECKING:  #49 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #49 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #49 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #49 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #49 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #49 (line in Coconut source)

class _Empty(_coconut_union_Doc, _coconut.collections.namedtuple("_Empty", ()), _coconut.union_variant):  #50 (line in Coconut source)
    __slots__ = ()  #50 (line in Coconut source)
    _coconut_is_data = True  #50 (line in Coconut source)
    __match_args__ = ()  #50 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #50 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #50 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #50 (line in Coconut source)
    def __eq__(self, other):  #50 (line in Coconut source)
        return self.__class__ is other.__class__ and _coconut.tuple.__eq__(self, other)  #50 (line in Coconut source)
    def __hash__(self):  #50 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #50 (line in Coconut source)
    if not TYPE_CHECKING:  #50 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #50 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #50 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #50 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #50 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #50 (line in Coconut source)

class _Text(_coconut_union_Doc, _coconut.typing.NamedTuple("_Text", [("text", 'str')]), _coconut.union_variant):  #51 (line in Coconut source)
    __slots__ = ()  #51 (line in Coconut source)
    _coconut_is_data = True  #51 (line in Coconut source)
    __match_args__ = ('text',)  #51 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #51 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #51 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #51 (line in Coconut source)
    def __eq__(self, other):  #51 (line in Coconut source)
        return self.__class__ is other.__class__ and _coconut.tuple.__eq__(self, other)  #51 (line in Coconut source)
    def __hash__(self):  #51 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #51 (line in Coconut source)
    if not TYPE_CHECKING:  #51 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #51 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #51 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #51 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #51 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (text,) = _coconut.data_field_getters(1)  #51 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #51 (line in Coconut source)

class _Line(_coconut_union_Doc, _coconut.collections.namedtuple("_Line", ()), _coconut.union_variant):  #52 (line in Coconut source)
    __slots__ = ()  #52 (line in Coconut source)
    _coconut_is_data = True  #52 (line in Coconut source)
    __match_args__ = ()  #52 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #52 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #52 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #52 (line in Coconut source)
    def __eq__(self, other):  #52 (line in Coconut source)
        return self.__class__ is other.__class__ and _coconut.tuple.__eq__(self, other)  #52 (line in Coconut source)
    def __hash__(self):  #52 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #52 (line in Coconut source)
    if not TYPE_CHECKING:  #52 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #52 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #52 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #52 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #52 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #52 (line in Coconut source)

class _FlatAlt(_coconut_union_Doc, _coconut.typing.NamedTuple("_FlatAlt", [("default", 'T.Any'), ("flat", 'T.Any')]), _coconut.union_variant):  #53 (line in Coconut source)
    __slots__ = ()  #53 (line in Coconut source)
    _coconut_is_data = True  #53 (line in Coconut source)
    __match_args__ = ('default', 'flat')  #53 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #53 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #53 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #53 (line in Coconut source)
    def __eq__(self, other):  #53 (line in Coconut source)
        return self.__class__ is other.__class__ and _coconut.tuple.__eq__(self, other)  #53 (line in Coconut source)
    def __hash__(self):  #53 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #53 (line in Coconut source)
    if not TYPE_CHECKING:  #53 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #53 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #53 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #53 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #53 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (default, flat,) = _coconut.data_field_getters(2)  #53 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #53 (line in Coconut source)

class _Cat(_coconut_union_Doc, _coconut.typing.NamedTuple("_Cat", [("left", 'T.Any'), ("right", 'T.Any')]), _coconut.union_variant):  #54 (line in Coconut source)
    __slots__ = ()  #54 (line in Coconut source)
    _coconut_is_data = True  #54 (line in Coconut source)
    __match_args__ = ('left', 'right')  #54 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #54 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #54 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #54 (line in Coconut source)
    def __eq__(self, other):  #54 (line in Coconut source)
        return self.__class__ is other.__class__ and _coconut.tuple.__eq__(self, other)  #54 (line in Coconut source)
    def __hash__(self):  #54 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #54 (line in Coconut source)
    if not TYPE_CHECKING:  #54 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #54 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #54 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #54 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #54 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (left, right,) = _coconut.data_field_getters(2)  #54 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #54 (line in Coconut source)

class _Nest(_coconut_union_Doc, _coconut.typing.NamedTuple("_Nest", [("indent", 'int'), ("doc", 'T.Any')]), _coconut.union_variant):  #55 (line in Coconut source)
    __slots__ = ()  #55 (line in Coconut source)
    _coconut_is_data = True  #55 (line in Coconut source)
    __match_args__ = ('indent', 'doc')  #55 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #55 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #55 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #55 (line in Coconut source)
    def __eq__(self, other):  #55 (line in Coconut source)
        return self.__class__ is other.__class__ and _coconut.tuple.__eq__(self, other)  #55 (line in Coconut source)
    def __hash__(self):  #55 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #55 (line in Coconut source)
    if not TYPE_CHECKING:  #55 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #55 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #55 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #55 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #55 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (indent, doc,) = _coconut.data_field_getters(2)  #55 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #55 (line in Coconut source)

class _Union(_coconut_union_Doc, _coconut.typing.NamedTuple("_Union", [("flat", 'T.Any'), ("broken", 'T.Any')]), _coconut.union_variant):  #56 (line in Coconut source)
    __slots__ = ()  #56 (line in Coconut source)
    _coconut_is_data = True  #56 (line in Coconut source)
    __match_args__ = ('flat', 'broken')  #56 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #56 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #56 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #56 (line in Coconut source)
    def __eq__(self, other):  #56 (line in Coconut source)
        return self.__class__ is other.__class__ and _coconut.tuple.__eq__(self, other)  #56 (line in Coconut source)
    def __hash__(self):  #56 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #56 (line in Coconut source)
    if not TYPE_CHECKING:  #56 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #56 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #56 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #56 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #56 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (flat, broken,) = _coconut.data_field_getters(2)  #56 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #56 (line in Coconut source)

class _Column(_coconut_union_Doc, _coconut.typing.NamedTuple("_Column", [("func", '_coconut.typing.Callable[[int], T.Any]')]), _coconut.union_variant):  #57 (line in Coconut source)
    __slots__ = ()  #57 (line in Coconut source)
    _coconut_is_data = True  #57 (line in Coconut source)
    __match_args__ = ('func',)  #57 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #57 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #57 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #57 (line in Coconut source)
    def __eq__(self, other):  #57 (line in Coconut source)
        return self.__class__ is other.__class__ and _coconut.tuple.__eq__(self, other)  #57 (line in Coconut source)
    def __hash__(self):  #57 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #57 (line in Coconut source)
    if not TYPE_CHECKING:  #57 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #57 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #57 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #57 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #57 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (func,) = _coconut.data_field_getters(1)  #57 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #57 (line in Coconut source)

class _Nesting(_coconut_union_Doc, _coconut.typing.NamedTuple("_Nesting", [("func", '_coconut.typing.Callable[[int], T.Any]')]), _coconut.union_variant):  #58 (line in Coconut source)
    __slots__ = ()  #58 (line in Coconut source)
    _coconut_is_data = True  #58 (line in Coconut source)
    __match_args__ = ('func',)  #58 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #58 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #58 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #58 (line in Coconut source)
    def __eq__(self, other):  #58 (line in Coconut source)
        return self.__class__ is other.__class__ and _coconut.tuple.__eq__(self, other)  #58 (line in Coconut source)
    def __hash__(self):  #58 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #58 (line in Coconut source)
    if not TYPE_CHECKING:  #58 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #58 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #58 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #58 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #58 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (func,) = _coconut.data_field_getters(1)  #58 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #58 (line in Coconut source)

class _WithPageWidth(_coconut_union_Doc, _coconut.typing.NamedTuple("_WithPageWidth", [("func", '_coconut.typing.Callable[[T.Any], T.Any]')]), _coconut.union_variant):  #59 (line in Coconut source)
    __slots__ = ()  #59 (line in Coconut source)
    _coconut_is_data = True  #59 (line in Coconut source)
    __match_args__ = ('func',)  #59 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #59 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #59 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #59 (line in Coconut source)
    def __eq__(self, other):  #59 (line in Coconut source)
        return self.__class__ is other.__class__ and _coconut.tuple.__eq__(self, other)  #59 (line in Coconut source)
    def __hash__(self):  #59 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #59 (line in Coconut source)
    if not TYPE_CHECKING:  #59 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #59 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #59 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #59 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #59 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (func,) = _coconut.data_field_getters(1)  #59 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #59 (line in Coconut source)

class _Annotated(_coconut_union_Doc, _coconut.typing.NamedTuple("_Annotated", [("ann", 'T.Any'), ("doc", 'T.Any')]), _coconut.union_variant):  #60 (line in Coconut source)
    __slots__ = ()  #60 (line in Coconut source)
    _coconut_is_data = True  #60 (line in Coconut source)
    __match_args__ = ('ann', 'doc')  #60 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #60 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #60 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #60 (line in Coconut source)
    def __eq__(self, other):  #60 (line in Coconut source)
        return self.__class__ is other.__class__ and _coconut.tuple.__eq__(self, other)  #60 (line in Coconut source)
    def __hash__(self):  #60 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #60 (line in Coconut source)
    if not TYPE_CHECKING:  #60 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #60 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #60 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #60 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #60 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (ann, doc,) = _coconut.data_field_getters(2)  #60 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #60 (line in Coconut source)

class _Alter(_coconut_union_Doc, _coconut.typing.NamedTuple("_Alter", [("func", '_coconut.typing.Callable[[T.Any], _coconut.typing.Sequence[T.Any]]'), ("doc", 'T.Any')]), _coconut.union_variant):  #61 (line in Coconut source)
    __slots__ = ()  #61 (line in Coconut source)
    _coconut_is_data = True  #61 (line in Coconut source)
    __match_args__ = ('func', 'doc')  #61 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #61 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #61 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #61 (line in Coconut source)
    def __eq__(self, other):  #61 (line in Coconut source)
        return self.__class__ is other.__class__ and _coconut.tuple.__eq__(self, other)  #61 (line in Coconut source)
    def __hash__(self):  #61 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #61 (line in Coconut source)
    if not TYPE_CHECKING:  #61 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #61 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #61 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #61 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #61 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (func, doc,) = _coconut.data_field_getters(2)  #61 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #61 (line in Coconut source)


if TYPE_CHECKING:  #45 (line in Coconut source)
    Doc = _Fail | _Empty | _Text | _Line | _FlatAlt | _Cat | _Nest | _Union | _Column | _Nesting | _WithPageWidth | _Annotated | _Alter  #45 (line in Coconut source)
else:  #45 (line in Coconut source)
    _coconut_union_Doc.__union_variants__ = (_Fail, _Empty, _Text, _Line, _FlatAlt, _Cat, _Nest, _Union, _Column, _Nesting, _WithPageWidth, _Annotated, _Alter)  #45 (line in Coconut source)
    _coconut_union_Doc.__union__ = _coconut_union_Doc  #45 (line in Coconut source)
    Doc = _coconut_union_Doc  #45 (line in Coconut source)

@_coconut_tco  #80 (line in Coconut source)
def _doc(x: T.Any) -> Doc:  #80 (line in Coconut source)
    if (isinstance)(x, Doc):  #80 (line in Coconut source)
        return x  #80 (line in Coconut source)
    return _coconut_tail_call_of(pretty)(x)  #80 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_doc)  #80 (line in Coconut source)


def _cat(*docs: T.Any) -> Doc:  #83 (line in Coconut source)
    return ((reduce)(_Cat, (map)(_doc, docs)))  #83 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_cat)  #83 (line in Coconut source)


@_coconut_tco  #90 (line in Coconut source)
def _text(s: str) -> Doc:  #90 (line in Coconut source)
    if s:  #90 (line in Coconut source)
        return _coconut_tail_call_of(_Text)(s)  #90 (line in Coconut source)
    return _coconut_tail_call_of(_Empty)()  #90 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_text)  #90 (line in Coconut source)


@_coconut_tco  #93 (line in Coconut source)
def pretty(x: T.Any) -> Doc:  #93 (line in Coconut source)
    """
    pretty :: Pretty a => a -> Doc ann
    -- strs (split into lines), numbers, bools, None as (), lists (with
    --  list), tuples (with tupled), Maybe (Nothing is emptyDoc), and Docs;
    --  overridden by the __pretty__ method
    """  #99 (line in Coconut source)
    while True:  #93 (line in Coconut source)
        if (defines)(x, "__pretty__"):  #100 (line in Coconut source)
            return _coconut_tail_call_of(method(x, "__pretty__"))()  #101 (line in Coconut source)
        if (isinstance)(x, Doc):  #102 (line in Coconut source)
            return x  #103 (line in Coconut source)
        _coconut_case_match_to_0 = x  #104 (line in Coconut source)
        _coconut_case_match_check_0 = False  # type: _coconut.bool  #105 (line in Coconut source)
        if TYPE_CHECKING:  #105 (line in Coconut source)
            _coconut_case_match_to_0_orig = _coconut_case_match_to_0  #105 (line in Coconut source)
            _coconut_match_temp_0 = False  # type: _coconut.bool  #105 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_0, str):  #105 (line in Coconut source)
            _coconut_match_temp_0 = _coconut_self_match(str, _coconut_case_match_to_0)  #105 (line in Coconut source)
            _coconut_case_match_check_0 = True  #105 (line in Coconut source)
        if _coconut_case_match_check_0:  #105 (line in Coconut source)
            _coconut_case_match_check_0 = False  #105 (line in Coconut source)
            if not _coconut_case_match_check_0:  #105 (line in Coconut source)
                if _coconut_match_temp_0:  #105 (line in Coconut source)
                    _coconut_case_match_check_0 = True  #105 (line in Coconut source)

            if not _coconut_case_match_check_0:  #105 (line in Coconut source)
                if not _coconut_match_temp_0:  #105 (line in Coconut source)
                    _coconut_case_match_check_0 = True  #105 (line in Coconut source)


        if _coconut_case_match_check_0 is True:  #105 (line in Coconut source)
            return _coconut_tail_call_of((vsep))((map)(_text, x.split("\n")))  #106 (line in Coconut source)
        if _coconut_case_match_check_0 is False:  #111 (line in Coconut source)
            if TYPE_CHECKING:  #111 (line in Coconut source)
                _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #111 (line in Coconut source)
                _coconut_match_temp_1 = False  # type: _coconut.bool  #111 (line in Coconut source)
                _coconut_match_temp_2 = False  # type: _coconut.bool  #111 (line in Coconut source)
                _coconut_match_temp_3 = False  # type: _coconut.bool  #111 (line in Coconut source)
            _coconut_case_match_check_0 = True  #111 (line in Coconut source)
            if _coconut_case_match_check_0:  #111 (line in Coconut source)
                _coconut_case_match_check_0 = False  #111 (line in Coconut source)
                if not _coconut_case_match_check_0:  #111 (line in Coconut source)
                    if _coconut.isinstance(_coconut_case_match_to_0, bool):  #111 (line in Coconut source)
                        _coconut_match_temp_1 = _coconut_self_match(bool, _coconut_case_match_to_0)  #111 (line in Coconut source)
                        _coconut_case_match_check_0 = True  #111 (line in Coconut source)
                    if _coconut_case_match_check_0:  #111 (line in Coconut source)
                        _coconut_case_match_check_0 = False  #111 (line in Coconut source)
                        if not _coconut_case_match_check_0:  #111 (line in Coconut source)
                            if _coconut_match_temp_1:  #111 (line in Coconut source)
                                _coconut_case_match_check_0 = True  #111 (line in Coconut source)

                        if not _coconut_case_match_check_0:  #111 (line in Coconut source)
                            if not _coconut_match_temp_1:  #111 (line in Coconut source)
                                _coconut_case_match_check_0 = True  #111 (line in Coconut source)



                if not _coconut_case_match_check_0:  #111 (line in Coconut source)
                    if _coconut.isinstance(_coconut_case_match_to_0, int):  #111 (line in Coconut source)
                        _coconut_match_temp_2 = _coconut_self_match(int, _coconut_case_match_to_0)  #111 (line in Coconut source)
                        _coconut_case_match_check_0 = True  #111 (line in Coconut source)
                    if _coconut_case_match_check_0:  #111 (line in Coconut source)
                        _coconut_case_match_check_0 = False  #111 (line in Coconut source)
                        if not _coconut_case_match_check_0:  #111 (line in Coconut source)
                            if _coconut_match_temp_2:  #111 (line in Coconut source)
                                _coconut_case_match_check_0 = True  #111 (line in Coconut source)

                        if not _coconut_case_match_check_0:  #111 (line in Coconut source)
                            if not _coconut_match_temp_2:  #111 (line in Coconut source)
                                _coconut_case_match_check_0 = True  #111 (line in Coconut source)



                if not _coconut_case_match_check_0:  #111 (line in Coconut source)
                    if _coconut.isinstance(_coconut_case_match_to_0, float):  #111 (line in Coconut source)
                        _coconut_match_temp_3 = _coconut_self_match(float, _coconut_case_match_to_0)  #111 (line in Coconut source)
                        _coconut_case_match_check_0 = True  #111 (line in Coconut source)
                    if _coconut_case_match_check_0:  #111 (line in Coconut source)
                        _coconut_case_match_check_0 = False  #111 (line in Coconut source)
                        if not _coconut_case_match_check_0:  #111 (line in Coconut source)
                            if _coconut_match_temp_3:  #111 (line in Coconut source)
                                _coconut_case_match_check_0 = True  #111 (line in Coconut source)

                        if not _coconut_case_match_check_0:  #111 (line in Coconut source)
                            if not _coconut_match_temp_3:  #111 (line in Coconut source)
                                _coconut_case_match_check_0 = True  #111 (line in Coconut source)




            if _coconut_case_match_check_0 is True:  #111 (line in Coconut source)
                return _coconut_tail_call_of(_Text)(show(x))  #112 (line in Coconut source)
        if _coconut_case_match_check_0 is False:  #113 (line in Coconut source)
            if TYPE_CHECKING:  #113 (line in Coconut source)
                _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #113 (line in Coconut source)
            if _coconut_case_match_to_0 is None:  #113 (line in Coconut source)
                _coconut_case_match_check_0 = True  #113 (line in Coconut source)
            if _coconut_case_match_check_0 is True:  #113 (line in Coconut source)
                return _coconut_tail_call_of(_Text)("()")  #114 (line in Coconut source)
        if _coconut_case_match_check_0 is False:  #115 (line in Coconut source)
            if TYPE_CHECKING:  #115 (line in Coconut source)
                _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #115 (line in Coconut source)
                _coconut_match_temp_4 = False  # type: _coconut.bool  #115 (line in Coconut source)
                y = _coconut_sentinel  #115 (line in Coconut source)
            _coconut_match_temp_5 = Just  #115 (line in Coconut source)
            if (TYPE_CHECKING or _coconut.isinstance(_coconut_case_match_to_0, _coconut_match_temp_5)):  #115 (line in Coconut source)
                _coconut_match_temp_6 = _coconut.getattr(_coconut_match_temp_5, "_coconut_is_data", False) or not TYPE_CHECKING and _coconut.isinstance(_coconut_match_temp_5, _coconut.tuple) and _coconut.all(_coconut.getattr(_coconut_x, "_coconut_is_data", False) for _coconut_x in _coconut_match_temp_5)  #115 (line in Coconut source)
                _coconut_case_match_check_0 = True  #115 (line in Coconut source)
            if _coconut_case_match_check_0:  #115 (line in Coconut source)
                _coconut_case_match_check_0 = False  #115 (line in Coconut source)
                if not _coconut_case_match_check_0 and not TYPE_CHECKING:  #115 (line in Coconut source)
                    _coconut_match_set_name_y = _coconut_sentinel  #115 (line in Coconut source)
                    if _coconut_match_temp_6:  #115 (line in Coconut source)
                        if TYPE_CHECKING:  #115 (line in Coconut source)
                            _coconut_match_temp_7 = _coconut_case_match_to_0  #115 (line in Coconut source)
                        else:  #115 (line in Coconut source)
                            _coconut_match_temp_7 = _coconut_tuple_getitem(_coconut_case_match_to_0, _coconut_all_fields)  #115 (line in Coconut source)
                        if _coconut.len(_coconut_match_temp_7) >= 1:  #115 (line in Coconut source)
                            _coconut_match_set_name_y = _coconut_match_temp_7[0]  #115 (line in Coconut source)
                            _coconut_match_temp_8 = (_coconut.len(_coconut_match_temp_7) <= 1 if _coconut.len(_coconut.getattr(_coconut_case_match_to_0, "__match_args__")) <= 1 else _coconut.len(_coconut_match_temp_7) <= _coconut.len(_coconut.getattr(_coconut_case_match_to_0, "__match_args__")) and _coconut.all(i in _coconut.getattr(_coconut_case_match_to_0, "_coconut_data_defaults", {}) and _coconut_match_temp_7[i] == _coconut.getattr(_coconut_case_match_to_0, "_coconut_data_defaults", {})[i] for i in _coconut.range(1, _coconut.len(_coconut.getattr(_coconut_case_match_to_0, "__match_args__"))))) if _coconut.hasattr(_coconut_case_match_to_0, "__match_args__") else _coconut.len(_coconut_match_temp_7) == 1  #115 (line in Coconut source)
                            if _coconut_match_temp_8:  #115 (line in Coconut source)
                                _coconut_case_match_check_0 = True  #115 (line in Coconut source)
                    if _coconut_case_match_check_0:  #115 (line in Coconut source)
                        if _coconut_match_set_name_y is not _coconut_sentinel:  #115 (line in Coconut source)
                            y = _coconut_match_set_name_y  #115 (line in Coconut source)

                if not _coconut_case_match_check_0:  #115 (line in Coconut source)
                    if not _coconut_match_temp_6:  #115 (line in Coconut source)
                        if TYPE_CHECKING:  #115 (line in Coconut source)
                            assert _coconut.isinstance(_coconut_case_match_to_0, Just)  #115 (line in Coconut source)
                            _coconut_match_temp_4 = _coconut_self_match(Just, _coconut_case_match_to_0)  #115 (line in Coconut source)
                        else:  #115 (line in Coconut source)
                            _coconut_match_temp_4 = _coconut_self_match(Just, _coconut_case_match_to_0)  #115 (line in Coconut source)
                        _coconut_case_match_check_0 = True  #115 (line in Coconut source)
                    if _coconut_case_match_check_0:  #115 (line in Coconut source)
                        _coconut_case_match_check_0 = False  #115 (line in Coconut source)
                        if not _coconut_case_match_check_0 and not TYPE_CHECKING:  #115 (line in Coconut source)
                            _coconut_match_set_name_y = _coconut_sentinel  #115 (line in Coconut source)
                            if _coconut_match_temp_4:  #115 (line in Coconut source)
                                _coconut_match_set_name_y = _coconut_case_match_to_0  #115 (line in Coconut source)
                                _coconut_case_match_check_0 = True  #115 (line in Coconut source)
                            if _coconut_case_match_check_0:  #115 (line in Coconut source)
                                if _coconut_match_set_name_y is not _coconut_sentinel:  #115 (line in Coconut source)
                                    y = _coconut_match_set_name_y  #115 (line in Coconut source)

                        if not _coconut_case_match_check_0:  #115 (line in Coconut source)
                            _coconut_match_set_name_y = _coconut_sentinel  #115 (line in Coconut source)
                            if not _coconut_match_temp_4:  #115 (line in Coconut source)
                                _coconut_match_temp_9 = _coconut.getattr(Just, '__match_args__', ())  # type: _coconut.typing.Any  #115 (line in Coconut source)
                                if _coconut_type(_coconut_match_temp_9) is not _coconut.tuple:  #115 (line in Coconut source)
                                    raise _coconut.TypeError("Just.__match_args__ must be a tuple")  #115 (line in Coconut source)
                                if _coconut.len(_coconut_match_temp_9) < 1:  #115 (line in Coconut source)
                                    raise _coconut.TypeError("too many positional args in class match (pattern requires 1; 'Just' only supports %s)" % (_coconut.len(_coconut_match_temp_9),))  #115 (line in Coconut source)
                                _coconut_match_temp_10 = _coconut.getattr(_coconut_case_match_to_0, _coconut_match_temp_9[0], _coconut_sentinel)  #115 (line in Coconut source)
                                if _coconut_match_temp_10 is not _coconut_sentinel:  #115 (line in Coconut source)
                                    _coconut_match_set_name_y = _coconut_match_temp_10  #115 (line in Coconut source)
                                    _coconut_case_match_check_0 = True  #115 (line in Coconut source)
                            if _coconut_case_match_check_0:  #115 (line in Coconut source)
                                if _coconut_match_set_name_y is not _coconut_sentinel:  #115 (line in Coconut source)
                                    y = _coconut_match_set_name_y  #115 (line in Coconut source)




            if _coconut_case_match_check_0 is True:  #115 (line in Coconut source)
                try:  #116 (line in Coconut source)
                    _coconut_tre_check_0 = pretty is _coconut_recursive_func_0  #116 (line in Coconut source)
                except _coconut.NameError:  #116 (line in Coconut source)
                    _coconut_tre_check_0 = False  #116 (line in Coconut source)
                if _coconut_tre_check_0:  #116 (line in Coconut source)
                    (x,) = (y,)  #116 (line in Coconut source)
                    continue  #116 (line in Coconut source)
                else:  #116 (line in Coconut source)
                    return _coconut_tail_call_of(pretty)(y)  #116 (line in Coconut source)

        if _coconut_case_match_check_0 is False:  #117 (line in Coconut source)
            if TYPE_CHECKING:  #117 (line in Coconut source)
                _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #117 (line in Coconut source)
            _coconut_case_match_check_0 = True  #117 (line in Coconut source)
            if _coconut_case_match_check_0 and not (x == nothing):  #117 (line in Coconut source)
                _coconut_case_match_check_0 = False  #117 (line in Coconut source)
            if _coconut_case_match_check_0 is True:  #117 (line in Coconut source)
                if TYPE_CHECKING:  #117 (line in Coconut source)
                    assert x == nothing  #117 (line in Coconut source)
                return _coconut_tail_call_of(_Empty)()  #118 (line in Coconut source)
        if _coconut_case_match_check_0 is False:  #119 (line in Coconut source)
            if TYPE_CHECKING:  #119 (line in Coconut source)
                _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #119 (line in Coconut source)
            _coconut_case_match_check_0 = True  #119 (line in Coconut source)
            if _coconut_case_match_check_0 and not (_is_plain_tuple(x)):  #119 (line in Coconut source)
                _coconut_case_match_check_0 = False  #119 (line in Coconut source)
            if _coconut_case_match_check_0 is True:  #119 (line in Coconut source)
                if TYPE_CHECKING:  #119 (line in Coconut source)
                    assert _is_plain_tuple(x)  #119 (line in Coconut source)
                return _coconut_tail_call_of((tupled))((map)(pretty, x))  #120 (line in Coconut source)
        if _coconut_case_match_check_0 is False:  #125 (line in Coconut source)
            if TYPE_CHECKING:  #125 (line in Coconut source)
                _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #125 (line in Coconut source)
                _coconut_match_temp_11 = False  # type: _coconut.bool  #125 (line in Coconut source)
            _coconut_match_temp_12 = _builtins.list  #125 (line in Coconut source)
            if (TYPE_CHECKING or _coconut.isinstance(_coconut_case_match_to_0, _coconut_match_temp_12)):  #125 (line in Coconut source)
                _coconut_match_temp_13 = _coconut.getattr(_coconut_match_temp_12, "_coconut_is_data", False) or not TYPE_CHECKING and _coconut.isinstance(_coconut_match_temp_12, _coconut.tuple) and _coconut.all(_coconut.getattr(_coconut_x, "_coconut_is_data", False) for _coconut_x in _coconut_match_temp_12)  #125 (line in Coconut source)
                _coconut_case_match_check_0 = True  #125 (line in Coconut source)
            if _coconut_case_match_check_0:  #125 (line in Coconut source)
                _coconut_case_match_check_0 = False  #125 (line in Coconut source)
                if not _coconut_case_match_check_0 and not TYPE_CHECKING:  #125 (line in Coconut source)
                    if _coconut_match_temp_13:  #125 (line in Coconut source)
                        _coconut_match_temp_14 = (_coconut_tuple_len(_coconut_case_match_to_0) <= 0 if _coconut.len(_coconut.getattr(_coconut_case_match_to_0, "__match_args__")) <= 0 else _coconut_tuple_len(_coconut_case_match_to_0) <= _coconut.len(_coconut.getattr(_coconut_case_match_to_0, "__match_args__")) and _coconut.all(i in _coconut.getattr(_coconut_case_match_to_0, "_coconut_data_defaults", {}) and _coconut_tuple_getitem(_coconut_case_match_to_0, i) == _coconut.getattr(_coconut_case_match_to_0, "_coconut_data_defaults", {})[i] for i in _coconut.range(0, _coconut.len(_coconut.getattr(_coconut_case_match_to_0, "__match_args__"))))) if _coconut.hasattr(_coconut_case_match_to_0, "__match_args__") else _coconut_tuple_len(_coconut_case_match_to_0) == 0  #125 (line in Coconut source)
                        if _coconut_match_temp_14:  #125 (line in Coconut source)
                            _coconut_case_match_check_0 = True  #125 (line in Coconut source)

                if not _coconut_case_match_check_0:  #125 (line in Coconut source)
                    if not _coconut_match_temp_13:  #125 (line in Coconut source)
                        if TYPE_CHECKING:  #125 (line in Coconut source)
                            assert _coconut.isinstance(_coconut_case_match_to_0, _builtins.list)  #125 (line in Coconut source)
                            _coconut_match_temp_11 = _coconut_self_match(_builtins.list, _coconut_case_match_to_0)  #125 (line in Coconut source)
                        else:  #125 (line in Coconut source)
                            _coconut_match_temp_11 = _coconut_self_match(_builtins.list, _coconut_case_match_to_0)  #125 (line in Coconut source)
                        _coconut_case_match_check_0 = True  #125 (line in Coconut source)
                    if _coconut_case_match_check_0:  #125 (line in Coconut source)
                        _coconut_case_match_check_0 = False  #125 (line in Coconut source)
                        if not _coconut_case_match_check_0 and not TYPE_CHECKING:  #125 (line in Coconut source)
                            if _coconut_match_temp_11:  #125 (line in Coconut source)
                                _coconut_case_match_check_0 = True  #125 (line in Coconut source)

                        if not _coconut_case_match_check_0:  #125 (line in Coconut source)
                            if not _coconut_match_temp_11:  #125 (line in Coconut source)
                                _coconut_case_match_check_0 = True  #125 (line in Coconut source)




            if _coconut_case_match_check_0 is True:  #125 (line in Coconut source)
                return _coconut_tail_call_of((align))((list)((map)(pretty, x)))  #126 (line in Coconut source)
        if _coconut_case_match_check_0 is False:  #132 (line in Coconut source)
            raise TypeError("no Pretty instance for {_coconut_format_0}".format(_coconut_format_0=(type(x).__name__)))  #133 (line in Coconut source)
        return None  #93 (line in Coconut source)

_coconut_recursive_func_0 = pretty  #93 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(pretty)  #93 (line in Coconut source)


@_coconut_tco  #136 (line in Coconut source)
def viaShow(x: T.Any) -> Doc:  #136 (line in Coconut source)
    """
    viaShow :: Show a => a -> Doc ann
    """  #139 (line in Coconut source)
    return _coconut_tail_call_of(pretty)(show(x))  #140 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(viaShow)  #136 (line in Coconut source)


unsafeViaShow = viaShow  #143 (line in Coconut source)

#: emptyDoc :: Doc ann
emptyDoc: Doc = _Empty()  #146 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #146 (line in Coconut source)

#: hardline :: Doc ann
#: -- a line break that is never flattened
hardline: Doc = _Line()  #150 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #150 (line in Coconut source)

#: line :: Doc ann
#: -- a line break, or a space when flattened
line: Doc = _FlatAlt(_Line(), _Text(" "))  #154 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #154 (line in Coconut source)

#: line' :: Doc ann
#: -- a line break, or nothing when flattened
line_: Doc = _FlatAlt(_Line(), _Empty())  #158 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #158 (line in Coconut source)

#: softline :: Doc ann
#: -- a space if the rest fits on the line, else a line break
softline: Doc = _Union(_Text(" "), _Line())  #162 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #162 (line in Coconut source)

#: softline' :: Doc ann
softline_: Doc = _Union(_Empty(), _Line())  #165 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #165 (line in Coconut source)


@_coconut_tco  #168 (line in Coconut source)
def group(doc: T.Any) -> Doc:  #168 (line in Coconut source)
    """
    group :: Doc ann -> Doc ann
    -- doc on one line (flattened) if it fits, else doc as is
    """  #172 (line in Coconut source)
    return _coconut_tail_call_of(_Union)(_doc(doc), _doc(doc))  #173 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(group)  #168 (line in Coconut source)


@_coconut_tco  #176 (line in Coconut source)
def flatAlt(default: T.Any, flat: T.Any) -> Doc:  #176 (line in Coconut source)
    """
    flatAlt :: Doc ann -> Doc ann -> Doc ann
    -- default, or flat when flattened by group
    """  #180 (line in Coconut source)
    return _coconut_tail_call_of(_FlatAlt)(_doc(default), _doc(flat))  #181 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(flatAlt)  #176 (line in Coconut source)


@_coconut_tco  #184 (line in Coconut source)
def nest(i: int, doc: T.Any) -> Doc:  #184 (line in Coconut source)
    """
    nest :: Int -> Doc ann -> Doc ann
    -- doc with its line breaks indented by i more
    """  #188 (line in Coconut source)
    if i == 0:  #189 (line in Coconut source)
        return _coconut_tail_call_of(_doc)(doc)  #189 (line in Coconut source)
    return _coconut_tail_call_of(_Nest)(i, _doc(doc))  #189 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(nest)  #184 (line in Coconut source)


@_coconut_tco  #192 (line in Coconut source)
def column(func: _coconut.typing.Callable[[int], T.Any]) -> Doc:  #192 (line in Coconut source)
    """
    column :: (Int -> Doc ann) -> Doc ann
    -- the doc for the current column
    """  #196 (line in Coconut source)
    return _coconut_tail_call_of(_Column)(_coconut_base_compose(func, (_doc, 0, False)))  #197 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(column)  #192 (line in Coconut source)


@_coconut_tco  #200 (line in Coconut source)
def nesting(func: _coconut.typing.Callable[[int], T.Any]) -> Doc:  #200 (line in Coconut source)
    """
    nesting :: (Int -> Doc ann) -> Doc ann
    -- the doc for the current nesting level
    """  #204 (line in Coconut source)
    return _coconut_tail_call_of(_Nesting)(_coconut_base_compose(func, (_doc, 0, False)))  #205 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(nesting)  #200 (line in Coconut source)


@_coconut_tco  #208 (line in Coconut source)
def pageWidth(func: _coconut.typing.Callable[[T.Any], T.Any]) -> Doc:  #208 (line in Coconut source)
    """
    pageWidth :: (PageWidth -> Doc ann) -> Doc ann
    """  #211 (line in Coconut source)
    return _coconut_tail_call_of(_WithPageWidth)(_coconut_base_compose(func, (_doc, 0, False)))  #212 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(pageWidth)  #208 (line in Coconut source)


@_coconut_tco  #215 (line in Coconut source)
def align(doc: T.Any) -> Doc:  #215 (line in Coconut source)
    """
    align :: Doc ann -> Doc ann
    -- doc with its nesting level set to the current column
    """  #219 (line in Coconut source)
    return _coconut_tail_call_of(column)(lambda k: nesting(lambda i: nest(k - i, doc)))  #220 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(align)  #215 (line in Coconut source)


@_coconut_tco  #223 (line in Coconut source)
def hang(i: int, doc: T.Any) -> Doc:  #223 (line in Coconut source)
    """
    hang :: Int -> Doc ann -> Doc ann
    -- doc aligned, with every line but the first indented by i
    """  #227 (line in Coconut source)
    return _coconut_tail_call_of(align)(nest(i, doc))  #228 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(hang)  #223 (line in Coconut source)


@_coconut_tco  #231 (line in Coconut source)
def indent(i: int, doc: T.Any) -> Doc:  #231 (line in Coconut source)
    """
    indent :: Int -> Doc ann -> Doc ann
    -- doc indented by i, starting at the current column
    """  #235 (line in Coconut source)
    return _coconut_tail_call_of(hang)(i, _cat(spaces(i), doc))  #236 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(indent)  #231 (line in Coconut source)


@_coconut_tco  #239 (line in Coconut source)
def spaces(n: int) -> Doc:  #239 (line in Coconut source)
    """
    -- (the prettyprinter Util's spaces) n spaces
    """  #242 (line in Coconut source)
    return _coconut_tail_call_of(_text)(" " * n)  #243 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(spaces)  #239 (line in Coconut source)


@_coconut_tco  #246 (line in Coconut source)
def width(doc: T.Any, func: _coconut.typing.Callable[[int], T.Any]) -> Doc:  #246 (line in Coconut source)
    """
    width :: Doc ann -> (Int -> Doc ann) -> Doc ann
    -- doc, followed by func of the width doc took up
    """  #250 (line in Coconut source)
    return _coconut_tail_call_of(column)(lambda start: _cat(doc, column(lambda end: func(end - start))))  #251 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(width)  #246 (line in Coconut source)


@_coconut_tco  #254 (line in Coconut source)
def fill(n: int, doc: T.Any) -> Doc:  #254 (line in Coconut source)
    """
    fill :: Int -> Doc ann -> Doc ann
    -- doc, padded with spaces to width n
    """  #258 (line in Coconut source)
    return _coconut_tail_call_of(width)(doc, lambda w: spaces(n - w))  #259 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fill)  #254 (line in Coconut source)


@_coconut_tco  #262 (line in Coconut source)
def fillBreak(n: int, doc: T.Any) -> Doc:  #262 (line in Coconut source)
    """
    fillBreak :: Int -> Doc ann -> Doc ann
    -- like fill, but with a line break (to indentation n) when doc is wider
    """  #266 (line in Coconut source)
    return _coconut_tail_call_of(width)(doc, lambda w: nest(n, line_) if w > n else spaces(n - w))  #267 (line in Coconut source)


# Combining docs:




if not TYPE_CHECKING: _coconut_lazy_annotate_def(fillBreak)  #262 (line in Coconut source)


@_coconut_tco  #276 (line in Coconut source)
def _coconut_op_U3c_U2b_U3e(x, y):  #276 (line in Coconut source)
    """
    (<+>) :: Doc ann -> Doc ann -> Doc ann
    -- x and y with a space between them
    """  #280 (line in Coconut source)
    return _coconut_tail_call_of(_cat)(x, " ", y)  #281 (line in Coconut source)



def concatWith(func: _coconut.typing.Callable[[Doc, Doc], Doc], docs: _coconut.typing.Iterable[T.Any]) -> Doc:  #284 (line in Coconut source)
    """
    concatWith :: Foldable t => (Doc ann -> Doc ann -> Doc ann) -> t (Doc ann) -> Doc ann
    """  #287 (line in Coconut source)
    _coconut_where_ds_0 = _builtins.list(map(_doc, docs))  #289 (line in Coconut source)


    return reduce(func, _coconut_where_ds_0) if _coconut_where_ds_0 else _Empty()  #288 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(concatWith)  #284 (line in Coconut source)


@_coconut_tco  #288 (line in Coconut source)
def hsep(docs: _coconut.typing.Iterable[T.Any]) -> Doc:  #292 (line in Coconut source)
    """
    hsep :: [Doc ann] -> Doc ann
    -- docs separated by spaces
    """  #296 (line in Coconut source)
    return _coconut_tail_call_of(concatWith)((_coconut_op_U3c_U2b_U3e), docs)  #297 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(hsep)  #292 (line in Coconut source)


@_coconut_tco  #300 (line in Coconut source)
def vsep(docs: _coconut.typing.Iterable[T.Any]) -> Doc:  #300 (line in Coconut source)
    """
    vsep :: [Doc ann] -> Doc ann
    -- docs separated by lines (spaces when grouped)
    """  #304 (line in Coconut source)
    return _coconut_tail_call_of(concatWith)(_coconut_complex_partial(_cat, {1: line}, 3, ()), docs)  #305 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(vsep)  #300 (line in Coconut source)


@_coconut_tco  #308 (line in Coconut source)
def fillSep(docs: _coconut.typing.Iterable[T.Any]) -> Doc:  #308 (line in Coconut source)
    """
    fillSep :: [Doc ann] -> Doc ann
    -- docs separated by softlines: as many on each line as fit
    """  #312 (line in Coconut source)
    return _coconut_tail_call_of(concatWith)(_coconut_complex_partial(_cat, {1: softline}, 3, ()), docs)  #313 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fillSep)  #308 (line in Coconut source)


@_coconut_tco  #316 (line in Coconut source)
def sep(docs: _coconut.typing.Iterable[T.Any]) -> Doc:  #316 (line in Coconut source)
    """
    sep :: [Doc ann] -> Doc ann
    -- hsep if it fits, else vsep
    """  #320 (line in Coconut source)
    return _coconut_tail_call_of((group))(vsep(docs))  #321 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(sep)  #316 (line in Coconut source)


@_coconut_tco  #324 (line in Coconut source)
def hcat(docs: _coconut.typing.Iterable[T.Any]) -> Doc:  #324 (line in Coconut source)
    """
    hcat :: [Doc ann] -> Doc ann
    """  #327 (line in Coconut source)
    return _coconut_tail_call_of(concatWith)(_Cat, docs)  #328 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(hcat)  #324 (line in Coconut source)


@_coconut_tco  #331 (line in Coconut source)
def vcat(docs: _coconut.typing.Iterable[T.Any]) -> Doc:  #331 (line in Coconut source)
    """
    vcat :: [Doc ann] -> Doc ann
    -- docs separated by line's (nothing when grouped)
    """  #335 (line in Coconut source)
    return _coconut_tail_call_of(concatWith)(_coconut_complex_partial(_cat, {1: line_}, 3, ()), docs)  #336 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(vcat)  #331 (line in Coconut source)


@_coconut_tco  #339 (line in Coconut source)
def fillCat(docs: _coconut.typing.Iterable[T.Any]) -> Doc:  #339 (line in Coconut source)
    """
    fillCat :: [Doc ann] -> Doc ann
    """  #342 (line in Coconut source)
    return _coconut_tail_call_of(concatWith)(_coconut_complex_partial(_cat, {1: softline_}, 3, ()), docs)  #343 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fillCat)  #339 (line in Coconut source)


@_coconut_tco  #346 (line in Coconut source)
def cat(docs: _coconut.typing.Iterable[T.Any]) -> Doc:  #346 (line in Coconut source)
    """
    cat :: [Doc ann] -> Doc ann
    -- hcat if it fits, else vcat
    """  #350 (line in Coconut source)
    return _coconut_tail_call_of((group))(vcat(docs))  #351 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(cat)  #346 (line in Coconut source)


def punctuate(p: T.Any, docs: _coconut.typing.Iterable[T.Any]) -> T.List[Doc]:  #354 (line in Coconut source)
    """
    punctuate :: Doc ann -> [Doc ann] -> [Doc ann]
    -- p appended to every doc but the last
    """  #358 (line in Coconut source)
    _coconut_where_ds_1 = _builtins.list(map(_doc, docs))  #360 (line in Coconut source)


    return [_cat(d, p) if i < len(_coconut_where_ds_1) - 1 else d for i, d in enumerate(_coconut_where_ds_1)]  #359 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(punctuate)  #354 (line in Coconut source)


@_coconut_tco  #359 (line in Coconut source)
def enclose(l: T.Any, r: T.Any, doc: T.Any) -> Doc:  #363 (line in Coconut source)
    """
    enclose :: Doc ann -> Doc ann -> Doc ann -> Doc ann
    """  #366 (line in Coconut source)
    return _coconut_tail_call_of(_cat)(l, doc, r)  #367 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(enclose)  #363 (line in Coconut source)


@_coconut_tco  #370 (line in Coconut source)
def surround(doc: T.Any, l: T.Any, r: T.Any) -> Doc:  #370 (line in Coconut source)
    """
    surround :: Doc ann -> Doc ann -> Doc ann -> Doc ann
    """  #373 (line in Coconut source)
    return _coconut_tail_call_of(_cat)(l, doc, r)  #374 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(surround)  #370 (line in Coconut source)


@_coconut_tco  #377 (line in Coconut source)
def encloseSep(l: T.Any, r: T.Any, s: T.Any, docs: _coconut.typing.Iterable[T.Any]) -> Doc:  #377 (line in Coconut source)
    """
    encloseSep :: Doc ann -> Doc ann -> Doc ann -> [Doc ann] -> Doc ann
    -- docs between l and r, with s before every doc but the first:
    --  "[1, 2, 3]" on one line, or with the separators lined up
    """  #382 (line in Coconut source)
    ds = _builtins.list(docs)  #383 (line in Coconut source)
    if len(ds) <= 1:  #384 (line in Coconut source)
        return _coconut_tail_call_of(_cat)(l, hcat(ds), r)  #385 (line in Coconut source)
    return _coconut_tail_call_of(_cat)(cat((_cat(sep_, d) for sep_, d in zip((l,) + (s,) * (len(ds) - 1), ds))), r)  #386 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(encloseSep)  #377 (line in Coconut source)


@_coconut_tco  #389 (line in Coconut source)
def list(docs: _coconut.typing.Iterable[T.Any]) -> Doc:  #389 (line in Coconut source)
    """
    list :: [Doc ann] -> Doc ann
    -- [a, b, c] on one line, or one item per line with leading commas
    """  #393 (line in Coconut source)
    return _coconut_tail_call_of((group))(encloseSep(flatAlt("[ ", "["), flatAlt(" ]", "]"), ", ", docs))  #394 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(list)  #389 (line in Coconut source)


@_coconut_tco  #397 (line in Coconut source)
def tupled(docs: _coconut.typing.Iterable[T.Any]) -> Doc:  #397 (line in Coconut source)
    """
    tupled :: [Doc ann] -> Doc ann
    -- (a, b, c) on one line, or one item per line with leading commas
    """  #401 (line in Coconut source)
    return _coconut_tail_call_of((group))(encloseSep(flatAlt("( ", "("), flatAlt(" )", ")"), ", ", docs))  #402 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(tupled)  #397 (line in Coconut source)


def plural(one: T.Any, many: T.Any, n: int) -> T.Any:  #405 (line in Coconut source)
    """
    plural :: (Num amount, Eq amount) => doc -> doc -> amount -> doc
    """  #408 (line in Coconut source)
    return one if n == 1 else many  #409 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(plural)  #405 (line in Coconut source)


@_coconut_tco  #412 (line in Coconut source)
def squotes(doc: T.Any) -> Doc:  #412 (line in Coconut source)
    return _coconut_tail_call_of(enclose)("'", "'", doc)  #412 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(squotes)  #412 (line in Coconut source)


@_coconut_tco  #413 (line in Coconut source)
def dquotes(doc: T.Any) -> Doc:  #413 (line in Coconut source)
    return _coconut_tail_call_of(enclose)('"', '"', doc)  #413 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(dquotes)  #413 (line in Coconut source)


@_coconut_tco  #414 (line in Coconut source)
def parens(doc: T.Any) -> Doc:  #414 (line in Coconut source)
    return _coconut_tail_call_of(enclose)("(", ")", doc)  #414 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(parens)  #414 (line in Coconut source)


@_coconut_tco  #415 (line in Coconut source)
def angles(doc: T.Any) -> Doc:  #415 (line in Coconut source)
    return _coconut_tail_call_of(enclose)("<", ">", doc)  #415 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(angles)  #415 (line in Coconut source)


@_coconut_tco  #416 (line in Coconut source)
def brackets(doc: T.Any) -> Doc:  #416 (line in Coconut source)
    return _coconut_tail_call_of(enclose)("[", "]", doc)  #416 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(brackets)  #416 (line in Coconut source)


@_coconut_tco  #417 (line in Coconut source)
def braces(doc: T.Any) -> Doc:  #417 (line in Coconut source)
    return _coconut_tail_call_of(enclose)("{", "}", doc)  #417 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(braces)  #417 (line in Coconut source)


lparen, rparen, langle, rangle, lbracket, rbracket, lbrace, rbrace = map(_Text, "()<>[]{}")  #420 (line in Coconut source)
squote, dquote, semi, colon, comma, space, dot, slash, backslash, equals, pipe = map(_Text, "'\";:, ./\\=|")  #421 (line in Coconut source)


# Annotations:


@_coconut_tco  #427 (line in Coconut source)
def annotate(ann: T.Any, doc: T.Any) -> Doc:  #427 (line in Coconut source)
    """
    annotate :: ann -> Doc ann -> Doc ann
    """  #430 (line in Coconut source)
    return _coconut_tail_call_of(_Annotated)(ann, _doc(doc))  #431 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(annotate)  #427 (line in Coconut source)


@_coconut_tco  #434 (line in Coconut source)
def alterAnnotations(func: _coconut.typing.Callable[[T.Any], _coconut.typing.Sequence[T.Any]], doc: T.Any) -> Doc:  #434 (line in Coconut source)
    """
    alterAnnotations :: (ann -> [ann']) -> Doc ann -> Doc ann'
    """  #437 (line in Coconut source)
    return _coconut_tail_call_of(_Alter)(func, _doc(doc))  #438 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(alterAnnotations)  #434 (line in Coconut source)


@_coconut_tco  #441 (line in Coconut source)
def unAnnotate(doc: T.Any) -> Doc:  #441 (line in Coconut source)
    """
    unAnnotate :: Doc ann -> Doc xxx
    """  #444 (line in Coconut source)
    return _coconut_tail_call_of(alterAnnotations)(const(()), doc)  #445 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(unAnnotate)  #441 (line in Coconut source)


@_coconut_tco  #448 (line in Coconut source)
def reAnnotate(func: _coconut.typing.Callable[[T.Any], T.Any], doc: T.Any) -> Doc:  #448 (line in Coconut source)
    """
    reAnnotate :: (ann -> ann') -> Doc ann -> Doc ann'
    """  #451 (line in Coconut source)
    return _coconut_tail_call_of(alterAnnotations)(lambda a: (func(a),), doc)  #452 (line in Coconut source)


# Layout:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(reAnnotate)  #448 (line in Coconut source)


class _coconut_union_PageWidth(_coconut.union_base):  #458 (line in Coconut source)
    """
    data PageWidth = AvailablePerLine Int Double | Unbounded
    """  #461 (line in Coconut source)
    __slots__ = ()  #458 (line in Coconut source)
    if TYPE_CHECKING:  #458 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[AvailablePerLine], _coconut.typing.Type[Unbounded]], ...]]'  #458 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_PageWidth]]'  #458 (line in Coconut source)
    else:  #458 (line in Coconut source)
        _coconut_union_variants = ('AvailablePerLine', 'Unbounded')  #458 (line in Coconut source)
_coconut_union_PageWidth.__name__ = _coconut_union_PageWidth.__qualname__ = _coconut_py_str('PageWidth')  #458 (line in Coconut source)
class AvailablePerLine(_coconut_union_PageWidth, _coconut.typing.NamedTuple("AvailablePerLine", [("lineLength", 'int'), ("ribbonFraction", 'float')]), _coconut.union_variant):  #462 (line in Coconut source)
    __slots__ = ()  #462 (line in Coconut source)
    _coconut_is_data = True  #462 (line in Coconut source)
    __match_args__ = ('lineLength', 'ribbonFraction')  #462 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #462 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #462 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #462 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #462 (line in Coconut source)
    def __eq__(self, other):  #462 (line in Coconut source)
        return self.__class__ is other.__class__ and _coconut.tuple.__eq__(self, other)  #462 (line in Coconut source)
    def __hash__(self):  #462 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #462 (line in Coconut source)
    if not TYPE_CHECKING:  #462 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #462 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #462 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #462 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #462 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (lineLength, ribbonFraction,) = _coconut.data_field_getters(2)  #462 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #462 (line in Coconut source)

class Unbounded(_coconut_union_PageWidth, _coconut.collections.namedtuple("Unbounded", ()), _coconut.union_variant):  #463 (line in Coconut source)
    __slots__ = ()  #463 (line in Coconut source)
    _coconut_is_data = True  #463 (line in Coconut source)
    __match_args__ = ()  #463 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #463 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #463 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #463 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #463 (line in Coconut source)
    def __eq__(self, other):  #463 (line in Coconut source)
        return self.__class__ is other.__class__ and _coconut.tuple.__eq__(self, other)  #463 (line in Coconut source)
    def __hash__(self):  #463 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #463 (line in Coconut source)
    if not TYPE_CHECKING:  #463 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #463 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #463 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #463 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #463 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #463 (line in Coconut source)



if TYPE_CHECKING:  #458 (line in Coconut source)
    PageWidth = AvailablePerLine | Unbounded  #458 (line in Coconut source)
else:  #458 (line in Coconut source)
    _coconut_union_PageWidth.__union_variants__ = (AvailablePerLine, Unbounded)  #458 (line in Coconut source)
    _coconut_union_PageWidth.__union__ = _coconut_union_PageWidth  #458 (line in Coconut source)
    PageWidth = _coconut_union_PageWidth  #458 (line in Coconut source)

class LayoutOptions(_coconut.typing.NamedTuple("LayoutOptions", [("layoutPageWidth", 'PageWidth')])):  #466 (line in Coconut source)
    __slots__ = ()  #466 (line in Coconut source)
    _coconut_is_data = True  #466 (line in Coconut source)
    __match_args__ = ('layoutPageWidth',)  #466 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #466 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #466 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #466 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #466 (line in Coconut source)
    def __eq__(self, other):  #466 (line in Coconut source)
        return self.__class__ is other.__class__ and _coconut.tuple.__eq__(self, other)  #466 (line in Coconut source)
    def __hash__(self):  #466 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #466 (line in Coconut source)
    if not TYPE_CHECKING:  #466 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #466 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #466 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #466 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #466 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (layoutPageWidth,) = _coconut.data_field_getters(1)  #466 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #466 (line in Coconut source)


#: defaultLayoutOptions :: LayoutOptions
#: -- 80 columns
defaultLayoutOptions: LayoutOptions = LayoutOptions(AvailablePerLine(80, 1.0))  #470 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #470 (line in Coconut source)


class _coconut_union_SimpleDoc(_coconut.union_base):  #473 (line in Coconut source)
    """
    the elements of a SimpleDocStream, which here is a tuple of them
    """  #476 (line in Coconut source)
    __slots__ = ()  #473 (line in Coconut source)
    if TYPE_CHECKING:  #473 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[SText], _coconut.typing.Type[SLine], _coconut.typing.Type[SAnnPush], _coconut.typing.Type[SAnnPop]], ...]]'  #473 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_SimpleDoc]]'  #473 (line in Coconut source)
    else:  #473 (line in Coconut source)
        _coconut_union_variants = ('SText', 'SLine', 'SAnnPush', 'SAnnPop')  #473 (line in Coconut source)
_coconut_union_SimpleDoc.__name__ = _coconut_union_SimpleDoc.__qualname__ = _coconut_py_str('SimpleDoc')  #473 (line in Coconut source)
class SText(_coconut_union_SimpleDoc, _coconut.typing.NamedTuple("SText", [("text", 'str')]), _coconut.union_variant):  #477 (line in Coconut source)
    __slots__ = ()  #477 (line in Coconut source)
    _coconut_is_data = True  #477 (line in Coconut source)
    __match_args__ = ('text',)  #477 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #477 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #477 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #477 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #477 (line in Coconut source)
    def __eq__(self, other):  #477 (line in Coconut source)
        return self.__class__ is other.__class__ and _coconut.tuple.__eq__(self, other)  #477 (line in Coconut source)
    def __hash__(self):  #477 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #477 (line in Coconut source)
    if not TYPE_CHECKING:  #477 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #477 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #477 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #477 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #477 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (text,) = _coconut.data_field_getters(1)  #477 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #477 (line in Coconut source)

class SLine(_coconut_union_SimpleDoc, _coconut.typing.NamedTuple("SLine", [("indent", 'int')]), _coconut.union_variant):  #478 (line in Coconut source)
    __slots__ = ()  #478 (line in Coconut source)
    _coconut_is_data = True  #478 (line in Coconut source)
    __match_args__ = ('indent',)  #478 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #478 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #478 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #478 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #478 (line in Coconut source)
    def __eq__(self, other):  #478 (line in Coconut source)
        return self.__class__ is other.__class__ and _coconut.tuple.__eq__(self, other)  #478 (line in Coconut source)
    def __hash__(self):  #478 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #478 (line in Coconut source)
    if not TYPE_CHECKING:  #478 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #478 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #478 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #478 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #478 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (indent,) = _coconut.data_field_getters(1)  #478 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #478 (line in Coconut source)

class SAnnPush(_coconut_union_SimpleDoc, _coconut.typing.NamedTuple("SAnnPush", [("ann", 'T.Any')]), _coconut.union_variant):  #479 (line in Coconut source)
    __slots__ = ()  #479 (line in Coconut source)
    _coconut_is_data = True  #479 (line in Coconut source)
    __match_args__ = ('ann',)  #479 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #479 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #479 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #479 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #479 (line in Coconut source)
    def __eq__(self, other):  #479 (line in Coconut source)
        return self.__class__ is other.__class__ and _coconut.tuple.__eq__(self, other)  #479 (line in Coconut source)
    def __hash__(self):  #479 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #479 (line in Coconut source)
    if not TYPE_CHECKING:  #479 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #479 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #479 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #479 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #479 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (ann,) = _coconut.data_field_getters(1)  #479 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #479 (line in Coconut source)

class SAnnPop(_coconut_union_SimpleDoc, _coconut.collections.namedtuple("SAnnPop", ()), _coconut.union_variant):  #480 (line in Coconut source)
    __slots__ = ()  #480 (line in Coconut source)
    _coconut_is_data = True  #480 (line in Coconut source)
    __match_args__ = ()  #480 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #480 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #480 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #480 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #480 (line in Coconut source)
    def __eq__(self, other):  #480 (line in Coconut source)
        return self.__class__ is other.__class__ and _coconut.tuple.__eq__(self, other)  #480 (line in Coconut source)
    def __hash__(self):  #480 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #480 (line in Coconut source)
    if not TYPE_CHECKING:  #480 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #480 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #480 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #480 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #480 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #480 (line in Coconut source)



if TYPE_CHECKING:  #473 (line in Coconut source)
    SimpleDoc = SText | SLine | SAnnPush | SAnnPop  #473 (line in Coconut source)
else:  #473 (line in Coconut source)
    _coconut_union_SimpleDoc.__union_variants__ = (SText, SLine, SAnnPush, SAnnPop)  #473 (line in Coconut source)
    _coconut_union_SimpleDoc.__union__ = _coconut_union_SimpleDoc  #473 (line in Coconut source)
    SimpleDoc = _coconut_union_SimpleDoc  #473 (line in Coconut source)

if TYPE_CHECKING:  #483 (line in Coconut source)
    SimpleDocStream: _coconut.typing.TypeAlias = 'T.Tuple[SimpleDoc, ...]'  #483 (line in Coconut source)
else:  #483 (line in Coconut source)
    SimpleDocStream = _coconut_type_alias('SimpleDocStream', 'T.Tuple[SimpleDoc, ...]', _coconut.globals())  #483 (line in Coconut source)



# The engine's stack is a linked list (item, rest) of these:
class _Item(_coconut.typing.NamedTuple("_Item", [("indent", 'int'), ("flat", 'bool'), ("alter", '_coconut.typing.Callable[[T.Any], _coconut.typing.Sequence[T.Any]]'), ("doc", 'Doc')])):  #487 (line in Coconut source)
    __slots__ = ()  #487 (line in Coconut source)
    _coconut_is_data = True  #487 (line in Coconut source)
    __match_args__ = ('indent', 'flat', 'alter', 'doc')  #487 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #487 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #487 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #487 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #487 (line in Coconut source)
    def __eq__(self, other):  #487 (line in Coconut source)
        return self.__class__ is other.__class__ and _coconut.tuple.__eq__(self, other)  #487 (line in Coconut source)
    def __hash__(self):  #487 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #487 (line in Coconut source)
    if not TYPE_CHECKING:  #487 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #487 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #487 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #487 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #487 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (indent, flat, alter, doc,) = _coconut.data_field_getters(4)  #487 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #487 (line in Coconut source)

class _Undo(_coconut.typing.NamedTuple("_Undo", [("count", 'int')])):  #488 (line in Coconut source)
    __slots__ = ()  #488 (line in Coconut source)
    _coconut_is_data = True  #488 (line in Coconut source)
    __match_args__ = ('count',)  #488 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #488 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #488 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #488 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #488 (line in Coconut source)
    def __eq__(self, other):  #488 (line in Coconut source)
        return self.__class__ is other.__class__ and _coconut.tuple.__eq__(self, other)  #488 (line in Coconut source)
    def __hash__(self):  #488 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #488 (line in Coconut source)
    if not TYPE_CHECKING:  #488 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #488 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #488 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #488 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #488 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (count,) = _coconut.data_field_getters(1)  #488 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #488 (line in Coconut source)



def _single(ann: T.Any) -> _coconut.typing.Sequence[T.Any]:  #491 (line in Coconut source)
    return (ann,)  #491 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_single)  #491 (line in Coconut source)


def _limit(page: _coconut.typing.Optional[PageWidth], nl: int) -> float:  #494 (line in Coconut source)
    """The last column the current line may reach."""  #495 (line in Coconut source)
    _coconut_case_match_to_1 = page  #496 (line in Coconut source)
    _coconut_case_match_check_1 = False  # type: _coconut.bool  #497 (line in Coconut source)
    if TYPE_CHECKING:  #497 (line in Coconut source)
        w = _coconut_sentinel  #497 (line in Coconut source)
        r = _coconut_sentinel  #497 (line in Coconut source)
    _coconut_match_temp_15 = AvailablePerLine  #497 (line in Coconut source)
    if (TYPE_CHECKING or _coconut.isinstance(_coconut_case_match_to_1, _coconut_match_temp_15)):  #497 (line in Coconut source)
        _coconut_match_temp_16 = _coconut.getattr(_coconut_match_temp_15, "_coconut_is_data", False) or not TYPE_CHECKING and _coconut.isinstance(_coconut_match_temp_15, _coconut.tuple) and _coconut.all(_coconut.getattr(_coconut_x, "_coconut_is_data", False) for _coconut_x in _coconut_match_temp_15)  #497 (line in Coconut source)
        _coconut_case_match_check_1 = True  #497 (line in Coconut source)
    if _coconut_case_match_check_1:  #497 (line in Coconut source)
        _coconut_case_match_check_1 = False  #497 (line in Coconut source)
        if not _coconut_case_match_check_1:  #497 (line in Coconut source)
            _coconut_match_set_name_w = _coconut_sentinel  #497 (line in Coconut source)
            _coconut_match_set_name_r = _coconut_sentinel  #497 (line in Coconut source)
            if _coconut_match_temp_16:  #497 (line in Coconut source)
                if TYPE_CHECKING:  #497 (line in Coconut source)
                    assert _coconut.isinstance(_coconut_case_match_to_1, AvailablePerLine)  #497 (line in Coconut source)
                    _coconut_match_temp_17 = _coconut_case_match_to_1  #497 (line in Coconut source)
                else:  #497 (line in Coconut source)
                    _coconut_match_temp_17 = _coconut_tuple_getitem(_coconut_case_match_to_1, _coconut_all_fields)  #497 (line in Coconut source)
                if _coconut.len(_coconut_match_temp_17) >= 2:  #497 (line in Coconut source)
                    _coconut_match_set_name_w = _coconut_match_temp_17[0]  #497 (line in Coconut source)
                    _coconut_match_set_name_r = _coconut_match_temp_17[1]  #497 (line in Coconut source)
                    _coconut_match_temp_18 = (_coconut.len(_coconut_match_temp_17) <= 2 if _coconut.len(_coconut.getattr(_coconut_case_match_to_1, "__match_args__")) <= 2 else _coconut.len(_coconut_match_temp_17) <= _coconut.len(_coconut.getattr(_coconut_case_match_to_1, "__match_args__")) and _coconut.all(i in _coconut.getattr(_coconut_case_match_to_1, "_coconut_data_defaults", {}) and _coconut_match_temp_17[i] == _coconut.getattr(_coconut_case_match_to_1, "_coconut_data_defaults", {})[i] for i in _coconut.range(2, _coconut.len(_coconut.getattr(_coconut_case_match_to_1, "__match_args__"))))) if _coconut.hasattr(_coconut_case_match_to_1, "__match_args__") else _coconut.len(_coconut_match_temp_17) == 2  #497 (line in Coconut source)
                    if _coconut_match_temp_18:  #497 (line in Coconut source)
                        _coconut_case_match_check_1 = True  #497 (line in Coconut source)
            if _coconut_case_match_check_1:  #497 (line in Coconut source)
                if _coconut_match_set_name_w is not _coconut_sentinel:  #497 (line in Coconut source)
                    w = _coconut_match_set_name_w  #497 (line in Coconut source)
                if _coconut_match_set_name_r is not _coconut_sentinel:  #497 (line in Coconut source)
                    r = _coconut_match_set_name_r  #497 (line in Coconut source)

        if not _coconut_case_match_check_1 and not TYPE_CHECKING:  #497 (line in Coconut source)
            if not _coconut_match_temp_16:  #497 (line in Coconut source)
                _coconut_match_temp_19 = _coconut_self_match(AvailablePerLine, _coconut_case_match_to_1)  #497 (line in Coconut source)
                _coconut_case_match_check_1 = True  #497 (line in Coconut source)
            if _coconut_case_match_check_1:  #497 (line in Coconut source)
                _coconut_case_match_check_1 = False  #497 (line in Coconut source)
                if not _coconut_case_match_check_1 and not TYPE_CHECKING:  #497 (line in Coconut source)
                    if _coconut_match_temp_19:  #497 (line in Coconut source)
                        raise _coconut.TypeError("too many positional args in class match (pattern requires 2; 'AvailablePerLine' only supports 1)")  #497 (line in Coconut source)
                        _coconut_case_match_check_1 = True  #497 (line in Coconut source)

                if not _coconut_case_match_check_1:  #497 (line in Coconut source)
                    _coconut_match_set_name_w = _coconut_sentinel  #497 (line in Coconut source)
                    _coconut_match_set_name_r = _coconut_sentinel  #497 (line in Coconut source)
                    if not _coconut_match_temp_19:  #497 (line in Coconut source)
                        _coconut_match_temp_20 = _coconut.getattr(AvailablePerLine, '__match_args__', ())  # type: _coconut.typing.Any  #497 (line in Coconut source)
                        if _coconut_type(_coconut_match_temp_20) is not _coconut.tuple:  #497 (line in Coconut source)
                            raise _coconut.TypeError("AvailablePerLine.__match_args__ must be a tuple")  #497 (line in Coconut source)
                        if _coconut.len(_coconut_match_temp_20) < 2:  #497 (line in Coconut source)
                            raise _coconut.TypeError("too many positional args in class match (pattern requires 2; 'AvailablePerLine' only supports %s)" % (_coconut.len(_coconut_match_temp_20),))  #497 (line in Coconut source)
                        _coconut_match_temp_21 = _coconut.getattr(_coconut_case_match_to_1, _coconut_match_temp_20[0], _coconut_sentinel)  #497 (line in Coconut source)
                        _coconut_match_temp_22 = _coconut.getattr(_coconut_case_match_to_1, _coconut_match_temp_20[1], _coconut_sentinel)  #497 (line in Coconut source)
                        if (_coconut_match_temp_21 is not _coconut_sentinel) and (_coconut_match_temp_22 is not _coconut_sentinel):  #497 (line in Coconut source)
                            _coconut_match_set_name_w = _coconut_match_temp_21  #497 (line in Coconut source)
                            _coconut_match_set_name_r = _coconut_match_temp_22  #497 (line in Coconut source)
                            _coconut_case_match_check_1 = True  #497 (line in Coconut source)
                    if _coconut_case_match_check_1:  #497 (line in Coconut source)
                        if _coconut_match_set_name_w is not _coconut_sentinel:  #497 (line in Coconut source)
                            w = _coconut_match_set_name_w  #497 (line in Coconut source)
                        if _coconut_match_set_name_r is not _coconut_sentinel:  #497 (line in Coconut source)
                            r = _coconut_match_set_name_r  #497 (line in Coconut source)




    if _coconut_case_match_check_1 is True:  #497 (line in Coconut source)
        return min(w, nl + max(0, min(w, _math.floor(w * r))))  #498 (line in Coconut source)
    if _coconut_case_match_check_1 is False:  #499 (line in Coconut source)
        return _math.inf  #500 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_limit)  #494 (line in Coconut source)


@_coconut_tco  #503 (line in Coconut source)
def _layout(page: _coconut.typing.Optional[PageWidth], doc: Doc) -> SimpleDocStream:  #503 (line in Coconut source)
# page is None for layoutCompact
    return _coconut_tail_call_of((_fix_trailing))(_best(page, 0, 0, (_Item(0, False, _single, doc), ()), ()))  #505 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_layout)  #503 (line in Coconut source)


@_coconut_tco  #508 (line in Coconut source)
def _best(page: _coconut.typing.Optional[PageWidth], nl: int, cc: int, stack: T.Any, out: T.Any) -> T.Any:  #508 (line in Coconut source)
    """Lay out the items on stack, consing the elements onto out (reversed)."""  #509 (line in Coconut source)
    while True:  #508 (line in Coconut source)
        if not stack:  #510 (line in Coconut source)
            return out  #511 (line in Coconut source)
        top, rest = stack  #512 (line in Coconut source)
        if (isinstance)(top, _Undo):  #513 (line in Coconut source)
            try:  #514 (line in Coconut source)
                _coconut_tre_check_0 = _best is _coconut_recursive_func_1  #514 (line in Coconut source)
            except _coconut.NameError:  #514 (line in Coconut source)
                _coconut_tre_check_0 = False  #514 (line in Coconut source)
            if _coconut_tre_check_0:  #514 (line in Coconut source)
                (page, nl, cc, stack, out,) = (page, nl, cc, rest, _cons_n(SAnnPop(), top.count, out),)  #514 (line in Coconut source)
                continue  #514 (line in Coconut source)
            else:  #514 (line in Coconut source)
                return _coconut_tail_call_of(_best)(page, nl, cc, rest, _cons_n(SAnnPop(), top.count, out))  #514 (line in Coconut source)

        return _coconut_tail_call_of(_best_item)(page, nl, cc, top, rest, out)  #515 (line in Coconut source)
        return None  #508 (line in Coconut source)


_coconut_recursive_func_1 = _best  #508 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_best)  #508 (line in Coconut source)


@_coconut_tco  #518 (line in Coconut source)
def _cons_n(x: T.Any, n: int, out: T.Any) -> T.Any:  #518 (line in Coconut source)
    while True:  #518 (line in Coconut source)
        if n == 0:  #518 (line in Coconut source)
            return out  #518 (line in Coconut source)
        try:  #518 (line in Coconut source)
            _coconut_tre_check_0 = _cons_n is _coconut_recursive_func_2  #518 (line in Coconut source)
        except _coconut.NameError:  #518 (line in Coconut source)
            _coconut_tre_check_0 = False  #518 (line in Coconut source)
        if _coconut_tre_check_0:  #518 (line in Coconut source)
            (x, n, out,) = (x, n - 1, (x, out),)  #518 (line in Coconut source)
            continue  #518 (line in Coconut source)
        else:  #518 (line in Coconut source)
            return _coconut_tail_call_of(_cons_n)(x, n - 1, (x, out))  #518 (line in Coconut source)
        return None  #518 (line in Coconut source)


_coconut_recursive_func_2 = _cons_n  #518 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_cons_n)  #518 (line in Coconut source)


def _push(item: _Item, doc: T.Any, rest: T.Any) -> T.Any:  #521 (line in Coconut source)
    return (item._replace(doc=doc), rest)  #521 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_push)  #521 (line in Coconut source)


@_coconut_tco  #524 (line in Coconut source)
def _best_item(page: _coconut.typing.Optional[PageWidth], nl: int, cc: int, item: _Item, rest: T.Any, out: T.Any) -> T.Any:  #524 (line in Coconut source)
    i, flat, alter, doc = item  #525 (line in Coconut source)
    _coconut_case_match_to_2 = doc  #526 (line in Coconut source)
    _coconut_case_match_check_2 = False  # type: _coconut.bool  #527 (line in Coconut source)
    if TYPE_CHECKING:  #527 (line in Coconut source)
        _coconut_case_match_to_2_orig = _coconut_case_match_to_2  #527 (line in Coconut source)
    _coconut_match_temp_23 = _Empty  #527 (line in Coconut source)
    if (TYPE_CHECKING or _coconut.isinstance(_coconut_case_match_to_2, _coconut_match_temp_23)):  #527 (line in Coconut source)
        _coconut_match_temp_24 = _coconut.getattr(_coconut_match_temp_23, "_coconut_is_data", False) or not TYPE_CHECKING and _coconut.isinstance(_coconut_match_temp_23, _coconut.tuple) and _coconut.all(_coconut.getattr(_coconut_x, "_coconut_is_data", False) for _coconut_x in _coconut_match_temp_23)  #527 (line in Coconut source)
        _coconut_case_match_check_2 = True  #527 (line in Coconut source)
    if _coconut_case_match_check_2:  #527 (line in Coconut source)
        _coconut_case_match_check_2 = False  #527 (line in Coconut source)
        if not _coconut_case_match_check_2:  #527 (line in Coconut source)
            if _coconut_match_temp_24:  #527 (line in Coconut source)
                if TYPE_CHECKING:  #527 (line in Coconut source)
                    assert _coconut.isinstance(_coconut_case_match_to_2, _Empty)  #527 (line in Coconut source)
                _coconut_match_temp_25 = (_coconut_tuple_len(_coconut_case_match_to_2) <= 0 if _coconut.len(_coconut.getattr(_coconut_case_match_to_2, "__match_args__")) <= 0 else _coconut_tuple_len(_coconut_case_match_to_2) <= _coconut.len(_coconut.getattr(_coconut_case_match_to_2, "__match_args__")) and _coconut.all(i in _coconut.getattr(_coconut_case_match_to_2, "_coconut_data_defaults", {}) and _coconut_tuple_getitem(_coconut_case_match_to_2, i) == _coconut.getattr(_coconut_case_match_to_2, "_coconut_data_defaults", {})[i] for i in _coconut.range(0, _coconut.len(_coconut.getattr(_coconut_case_match_to_2, "__match_args__"))))) if _coconut.hasattr(_coconut_case_match_to_2, "__match_args__") else _coconut_tuple_len(_coconut_case_match_to_2) == 0  #527 (line in Coconut source)
                if _coconut_match_temp_25:  #527 (line in Coconut source)
                    _coconut_case_match_check_2 = True  #527 (line in Coconut source)

        if not _coconut_case_match_check_2 and not TYPE_CHECKING:  #527 (line in Coconut source)
            if not _coconut_match_temp_24:  #527 (line in Coconut source)
                _coconut_match_temp_26 = _coconut_self_match(_Empty, _coconut_case_match_to_2)  #527 (line in Coconut source)
                _coconut_case_match_check_2 = True  #527 (line in Coconut source)
            if _coconut_case_match_check_2:  #527 (line in Coconut source)
                _coconut_case_match_check_2 = False  #527 (line in Coconut source)
                if not _coconut_case_match_check_2 and not TYPE_CHECKING:  #527 (line in Coconut source)
                    if _coconut_match_temp_26:  #527 (line in Coconut source)
                        _coconut_case_match_check_2 = True  #527 (line in Coconut source)

                if not _coconut_case_match_check_2:  #527 (line in Coconut source)
                    if not _coconut_match_temp_26:  #527 (line in Coconut source)
                        _coconut_case_match_check_2 = True  #527 (line in Coconut source)




    if _coconut_case_match_check_2 is True:  #527 (line in Coconut source)
        return _coconut_tail_call_of(_best)(page, nl, cc, rest, out)  #528 (line in Coconut source)
    if _coconut_case_match_check_2 is False:  #529 (line in Coconut source)
        if TYPE_CHECKING:  #529 (line in Coconut source)
            _coconut_case_match_to_2 = _coconut_case_match_to_2_orig  #529 (line in Coconut source)
            t = _coconut_sentinel  #529 (line in Coconut source)
        _coconut_match_temp_27 = _Text  #529 (line in Coconut source)
        if (TYPE_CHECKING or _coconut.isinstance(_coconut_case_match_to_2, _coconut_match_temp_27)):  #529 (line in Coconut source)
            _coconut_match_temp_28 = _coconut.getattr(_coconut_match_temp_27, "_coconut_is_data", False) or not TYPE_CHECKING and _coconut.isinstance(_coconut_match_temp_27, _coconut.tuple) and _coconut.all(_coconut.getattr(_coconut_x, "_coconut_is_data", False) for _coconut_x in _coconut_match_temp_27)  #529 (line in Coconut source)
            _coconut_case_match_check_2 = True  #529 (line in Coconut source)
        if _coconut_case_match_check_2:  #529 (line in Coconut source)
            _coconut_case_match_check_2 = False  #529 (line in Coconut source)
            if not _coconut_case_match_check_2:  #529 (line in Coconut source)
                _coconut_match_set_name_t = _coconut_sentinel  #529 (line in Coconut source)
                if _coconut_match_temp_28:  #529 (line in Coconut source)
                    if TYPE_CHECKING:  #529 (line in Coconut source)
                        assert _coconut.isinstance(_coconut_case_match_to_2, _Text)  #529 (line in Coconut source)
                        _coconut_match_temp_29 = _coconut_case_match_to_2  #529 (line in Coconut source)
                    else:  #529 (line in Coconut source)
                        _coconut_match_temp_29 = _coconut_tuple_getitem(_coconut_case_match_to_2, _coconut_all_fields)  #529 (line in Coconut source)
                    if _coconut.len(_coconut_match_temp_29) >= 1:  #529 (line in Coconut source)
                        _coconut_match_set_name_t = _coconut_match_temp_29[0]  #529 (line in Coconut source)
                        _coconut_match_temp_30 = (_coconut.len(_coconut_match_temp_29) <= 1 if _coconut.len(_coconut.getattr(_coconut_case_match_to_2, "__match_args__")) <= 1 else _coconut.len(_coconut_match_temp_29) <= _coconut.len(_coconut.getattr(_coconut_case_match_to_2, "__match_args__")) and _coconut.all(i in _coconut.getattr(_coconut_case_match_to_2, "_coconut_data_defaults", {}) and _coconut_match_temp_29[i] == _coconut.getattr(_coconut_case_match_to_2, "_coconut_data_defaults", {})[i] for i in _coconut.range(1, _coconut.len(_coconut.getattr(_coconut_case_match_to_2, "__match_args__"))))) if _coconut.hasattr(_coconut_case_match_to_2, "__match_args__") else _coconut.len(_coconut_match_temp_29) == 1  #529 (line in Coconut source)
                        if _coconut_match_temp_30:  #529 (line in Coconut source)
                            _coconut_case_match_check_2 = True  #529 (line in Coconut source)
                if _coconut_case_match_check_2:  #529 (line in Coconut source)
                    if _coconut_match_set_name_t is not _coconut_sentinel:  #529 (line in Coconut source)
                        t = _coconut_match_set_name_t  #529 (line in Coconut source)

            if not _coconut_case_match_check_2 and not TYPE_CHECKING:  #529 (line in Coconut source)
                if not _coconut_match_temp_28:  #529 (line in Coconut source)
                    _coconut_match_temp_31 = _coconut_self_match(_Text, _coconut_case_match_to_2)  #529 (line in Coconut source)
                    _coconut_case_match_check_2 = True  #529 (line in Coconut source)
                if _coconut_case_match_check_2:  #529 (line in Coconut source)
                    _coconut_case_match_check_2 = False  #529 (line in Coconut source)
                    if not _coconut_case_match_check_2 and not TYPE_CHECKING:  #529 (line in Coconut source)
                        _coconut_match_set_name_t = _coconut_sentinel  #529 (line in Coconut source)
                        if _coconut_match_temp_31:  #529 (line in Coconut source)
                            _coconut_match_set_name_t = _coconut_case_match_to_2  #529 (line in Coconut source)
                            _coconut_case_match_check_2 = True  #529 (line in Coconut source)
                        if _coconut_case_match_check_2:  #529 (line in Coconut source)
                            if _coconut_match_set_name_t is not _coconut_sentinel:  #529 (line in Coconut source)
                                t = _coconut_match_set_name_t  #529 (line in Coconut source)

                    if not _coconut_case_match_check_2:  #529 (line in Coconut source)
                        _coconut_match_set_name_t = _coconut_sentinel  #529 (line in Coconut source)
                        if not _coconut_match_temp_31:  #529 (line in Coconut source)
                            _coconut_match_temp_32 = _coconut.getattr(_Text, '__match_args__', ())  # type: _coconut.typing.Any  #529 (line in Coconut source)
                            if _coconut_type(_coconut_match_temp_32) is not _coconut.tuple:  #529 (line in Coconut source)
                                raise _coconut.TypeError("_Text.__match_args__ must be a tuple")  #529 (line in Coconut source)
                            if _coconut.len(_coconut_match_temp_32) < 1:  #529 (line in Coconut source)
                                raise _coconut.TypeError("too many positional args in class match (pattern requires 1; '_Text' only supports %s)" % (_coconut.len(_coconut_match_temp_32),))  #529 (line in Coconut source)
                            _coconut_match_temp_33 = _coconut.getattr(_coconut_case_match_to_2, _coconut_match_temp_32[0], _coconut_sentinel)  #529 (line in Coconut source)
                            if _coconut_match_temp_33 is not _coconut_sentinel:  #529 (line in Coconut source)
                                _coconut_match_set_name_t = _coconut_match_temp_33  #529 (line in Coconut source)
                                _coconut_case_match_check_2 = True  #529 (line in Coconut source)
                        if _coconut_case_match_check_2:  #529 (line in Coconut source)
                            if _coconut_match_set_name_t is not _coconut_sentinel:  #529 (line in Coconut source)
                                t = _coconut_match_set_name_t  #529 (line in Coconut source)




        if _coconut_case_match_check_2 is True:  #529 (line in Coconut source)
            return _coconut_tail_call_of(_best)(page, nl, cc + len(t), rest, (SText(t), out))  #530 (line in Coconut source)
    if _coconut_case_match_check_2 is False:  #531 (line in Coconut source)
        if TYPE_CHECKING:  #531 (line in Coconut source)
            _coconut_case_match_to_2 = _coconut_case_match_to_2_orig  #531 (line in Coconut source)
        _coconut_match_temp_34 = _Line  #531 (line in Coconut source)
        if (TYPE_CHECKING or _coconut.isinstance(_coconut_case_match_to_2, _coconut_match_temp_34)):  #531 (line in Coconut source)
            _coconut_match_temp_35 = _coconut.getattr(_coconut_match_temp_34, "_coconut_is_data", False) or not TYPE_CHECKING and _coconut.isinstance(_coconut_match_temp_34, _coconut.tuple) and _coconut.all(_coconut.getattr(_coconut_x, "_coconut_is_data", False) for _coconut_x in _coconut_match_temp_34)  #531 (line in Coconut source)
            _coconut_case_match_check_2 = True  #531 (line in Coconut source)
        if _coconut_case_match_check_2:  #531 (line in Coconut source)
            _coconut_case_match_check_2 = False  #531 (line in Coconut source)
            if not _coconut_case_match_check_2:  #531 (line in Coconut source)
                if _coconut_match_temp_35:  #531 (line in Coconut source)
                    if TYPE_CHECKING:  #531 (line in Coconut source)
                        assert _coconut.isinstance(_coconut_case_match_to_2, _Line)  #531 (line in Coconut source)
                    _coconut_match_temp_36 = (_coconut_tuple_len(_coconut_case_match_to_2) <= 0 if _coconut.len(_coconut.getattr(_coconut_case_match_to_2, "__match_args__")) <= 0 else _coconut_tuple_len(_coconut_case_match_to_2) <= _coconut.len(_coconut.getattr(_coconut_case_match_to_2, "__match_args__")) and _coconut.all(i in _coconut.getattr(_coconut_case_match_to_2, "_coconut_data_defaults", {}) and _coconut_tuple_getitem(_coconut_case_match_to_2, i) == _coconut.getattr(_coconut_case_match_to_2, "_coconut_data_defaults", {})[i] for i in _coconut.range(0, _coconut.len(_coconut.getattr(_coconut_case_match_to_2, "__match_args__"))))) if _coconut.hasattr(_coconut_case_match_to_2, "__match_args__") else _coconut_tuple_len(_coconut_case_match_to_2) == 0  #531 (line in Coconut source)
                    if _coconut_match_temp_36:  #531 (line in Coconut source)
                        _coconut_case_match_check_2 = True  #531 (line in Coconut source)

            if not _coconut_case_match_check_2 and not TYPE_CHECKING:  #531 (line in Coconut source)
                if not _coconut_match_temp_35:  #531 (line in Coconut source)
                    _coconut_match_temp_37 = _coconut_self_match(_Line, _coconut_case_match_to_2)  #531 (line in Coconut source)
                    _coconut_case_match_check_2 = True  #531 (line in Coconut source)
                if _coconut_case_match_check_2:  #531 (line in Coconut source)
                    _coconut_case_match_check_2 = False  #531 (line in Coconut source)
                    if not _coconut_case_match_check_2 and not TYPE_CHECKING:  #531 (line in Coconut source)
                        if _coconut_match_temp_37:  #531 (line in Coconut source)
                            _coconut_case_match_check_2 = True  #531 (line in Coconut source)

                    if not _coconut_case_match_check_2:  #531 (line in Coconut source)
                        if not _coconut_match_temp_37:  #531 (line in Coconut source)
                            _coconut_case_match_check_2 = True  #531 (line in Coconut source)




        if _coconut_case_match_check_2 and not (not flat):  #531 (line in Coconut source)
            _coconut_case_match_check_2 = False  #531 (line in Coconut source)
        if _coconut_case_match_check_2 is True:  #531 (line in Coconut source)
            if TYPE_CHECKING:  #531 (line in Coconut source)
                assert not flat  #531 (line in Coconut source)
            return _coconut_tail_call_of(_best)(page, i, i, rest, (SLine(i), out))  #532 (line in Coconut source)
    if _coconut_case_match_check_2 is False:  #533 (line in Coconut source)
        if TYPE_CHECKING:  #533 (line in Coconut source)
            _coconut_case_match_to_2 = _coconut_case_match_to_2_orig  #533 (line in Coconut source)
            default = _coconut_sentinel  #533 (line in Coconut source)
            flat_doc = _coconut_sentinel  #533 (line in Coconut source)
        _coconut_match_temp_38 = _FlatAlt  #533 (line in Coconut source)
        if (TYPE_CHECKING or _coconut.isinstance(_coconut_case_match_to_2, _coconut_match_temp_38)):  #533 (line in Coconut source)
            _coconut_match_temp_39 = _coconut.getattr(_coconut_match_temp_38, "_coconut_is_data", False) or not TYPE_CHECKING and _coconut.isinstance(_coconut_match_temp_38, _coconut.tuple) and _coconut.all(_coconut.getattr(_coconut_x, "_coconut_is_data", False) for _coconut_x in _coconut_match_temp_38)  #533 (line in Coconut source)
            _coconut_case_match_check_2 = True  #533 (line in Coconut source)
        if _coconut_case_match_check_2:  #533 (line in Coconut source)
            _coconut_case_match_check_2 = False  #533 (line in Coconut source)
            if not _coconut_case_match_check_2:  #533 (line in Coconut source)
                _coconut_match_set_name_default = _coconut_sentinel  #533 (line in Coconut source)
                _coconut_match_set_name_flat_doc = _coconut_sentinel  #533 (line in Coconut source)
                if _coconut_match_temp_39:  #533 (line in Coconut source)
                    if TYPE_CHECKING:  #533 (line in Coconut source)
                        assert _coconut.isinstance(_coconut_case_match_to_2, _FlatAlt)  #533 (line in Coconut source)
                        _coconut_match_temp_40 = _coconut_case_match_to_2  #533 (line in Coconut source)
                    else:  #533 (line in Coconut source)
                        _coconut_match_temp_40 = _coconut_tuple_getitem(_coconut_case_match_to_2, _coconut_all_fields)  #533 (line in Coconut source)
                    if _coconut.len(_coconut_match_temp_40) >= 2:  #533 (line in Coconut source)
                        _coconut_match_set_name_default = _coconut_match_temp_40[0]  #533 (line in Coconut source)
                        _coconut_match_set_name_flat_doc = _coconut_match_temp_40[1]  #533 (line in Coconut source)
                        _coconut_match_temp_41 = (_coconut.len(_coconut_match_temp_40) <= 2 if _coconut.len(_coconut.getattr(_coconut_case_match_to_2, "__match_args__")) <= 2 else _coconut.len(_coconut_match_temp_40) <= _coconut.len(_coconut.getattr(_coconut_case_match_to_2, "__match_args__")) and _coconut.all(i in _coconut.getattr(_coconut_case_match_to_2, "_coconut_data_defaults", {}) and _coconut_match_temp_40[i] == _coconut.getattr(_coconut_case_match_to_2, "_coconut_data_defaults", {})[i] for i in _coconut.range(2, _coconut.len(_coconut.getattr(_coconut_case_match_to_2, "__match_args__"))))) if _coconut.hasattr(_coconut_case_match_to_2, "__match_args__") else _coconut.len(_coconut_match_temp_40) == 2  #533 (line in Coconut source)
                        if _coconut_match_temp_41:  #533 (line in Coconut source)
                            _coconut_case_match_check_2 = True  #533 (line in Coconut source)
                if _coconut_case_match_check_2:  #533 (line in Coconut source)
                    if _coconut_match_set_name_default is not _coconut_sentinel:  #533 (line in Coconut source)
                        default = _coconut_match_set_name_default  #533 (line in Coconut source)
                    if _coconut_match_set_name_flat_doc is not _coconut_sentinel:  #533 (line in Coconut source)
                        flat_doc = _coconut_match_set_name_flat_doc  #533 (line in Coconut source)

            if not _coconut_case_match_check_2 and not TYPE_CHECKING:  #533 (line in Coconut source)
                if not _coconut_match_temp_39:  #533 (line in Coconut source)
                    _coconut_match_temp_42 = _coconut_self_match(_FlatAlt, _coconut_case_match_to_2)  #533 (line in Coconut source)
                    _coconut_case_match_check_2 = True  #533 (line in Coconut source)
                if _coconut_case_match_check_2:  #533 (line in Coconut source)
                    _coconut_case_match_check_2 = False  #533 (line in Coconut source)
                    if not _coconut_case_match_check_2 and not TYPE_CHECKING:  #533 (line in Coconut source)
                        if _coconut_match_temp_42:  #533 (line in Coconut source)
                            raise _coconut.TypeError("too many positional args in class match (pattern requires 2; '_FlatAlt' only supports 1)")  #533 (line in Coconut source)
                            _coconut_case_match_check_2 = True  #533 (line in Coconut source)

                    if not _coconut_case_match_check_2:  #533 (line in Coconut source)
                        _coconut_match_set_name_default = _coconut_sentinel  #533 (line in Coconut source)
                        _coconut_match_set_name_flat_doc = _coconut_sentinel  #533 (line in Coconut source)
                        if not _coconut_match_temp_42:  #533 (line in Coconut source)
                            _coconut_match_temp_43 = _coconut.getattr(_FlatAlt, '__match_args__', ())  # type: _coconut.typing.Any  #533 (line in Coconut source)
                            if _coconut_type(_coconut_match_temp_43) is not _coconut.tuple:  #533 (line in Coconut source)
                                raise _coconut.TypeError("_FlatAlt.__match_args__ must be a tuple")  #533 (line in Coconut source)
                            if _coconut.len(_coconut_match_temp_43) < 2:  #533 (line in Coconut source)
                                raise _coconut.TypeError("too many positional args in class match (pattern requires 2; '_FlatAlt' only supports %s)" % (_coconut.len(_coconut_match_temp_43),))  #533 (line in Coconut source)
                            _coconut_match_temp_44 = _coconut.getattr(_coconut_case_match_to_2, _coconut_match_temp_43[0], _coconut_sentinel)  #533 (line in Coconut source)
                            _coconut_match_temp_45 = _coconut.getattr(_coconut_case_match_to_2, _coconut_match_temp_43[1], _coconut_sentinel)  #533 (line in Coconut source)
                            if (_coconut_match_temp_44 is not _coconut_sentinel) and (_coconut_match_temp_45 is not _coconut_sentinel):  #533 (line in Coconut source)
                                _coconut_match_set_name_default = _coconut_match_temp_44  #533 (line in Coconut source)
                                _coconut_match_set_name_flat_doc = _coconut_match_temp_45  #533 (line in Coconut source)
                                _coconut_case_match_check_2 = True  #533 (line in Coconut source)
                        if _coconut_case_match_check_2:  #533 (line in Coconut source)
                            if _coconut_match_set_name_default is not _coconut_sentinel:  #533 (line in Coconut source)
                                default = _coconut_match_set_name_default  #533 (line in Coconut source)
                            if _coconut_match_set_name_flat_doc is not _coconut_sentinel:  #533 (line in Coconut source)
                                flat_doc = _coconut_match_set_name_flat_doc  #533 (line in Coconut source)




        if _coconut_case_match_check_2 is True:  #533 (line in Coconut source)
            return _coconut_tail_call_of(_best)(page, nl, cc, _push(item, flat_doc if flat else default, rest), out)  #534 (line in Coconut source)
    if _coconut_case_match_check_2 is False:  #535 (line in Coconut source)
        if TYPE_CHECKING:  #535 (line in Coconut source)
            _coconut_case_match_to_2 = _coconut_case_match_to_2_orig  #535 (line in Coconut source)
            left = _coconut_sentinel  #535 (line in Coconut source)
            right = _coconut_sentinel  #535 (line in Coconut source)
        _coconut_match_temp_46 = _Cat  #535 (line in Coconut source)
        if (TYPE_CHECKING or _coconut.isinstance(_coconut_case_match_to_2, _coconut_match_temp_46)):  #535 (line in Coconut source)
            _coconut_match_temp_47 = _coconut.getattr(_coconut_match_temp_46, "_coconut_is_data", False) or not TYPE_CHECKING and _coconut.isinstance(_coconut_match_temp_46, _coconut.tuple) and _coconut.all(_coconut.getattr(_coconut_x, "_coconut_is_data", False) for _coconut_x in _coconut_match_temp_46)  #535 (line in Coconut source)
            _coconut_case_match_check_2 = True  #535 (line in Coconut source)
        if _coconut_case_match_check_2:  #535 (line in Coconut source)
            _coconut_case_match_check_2 = False  #535 (line in Coconut source)
            if not _coconut_case_match_check_2:  #535 (line in Coconut source)
                _coconut_match_set_name_left = _coconut_sentinel  #535 (line in Coconut source)
                _coconut_match_set_name_right = _coconut_sentinel  #535 (line in Coconut source)
                if _coconut_match_temp_47:  #535 (line in Coconut source)
                    if TYPE_CHECKING:  #535 (line in Coconut source)
                        assert _coconut.isinstance(_coconut_case_match_to_2, _Cat)  #535 (line in Coconut source)
                        _coconut_match_temp_48 = _coconut_case_match_to_2  #535 (line in Coconut source)
                    else:  #535 (line in Coconut source)
                        _coconut_match_temp_48 = _coconut_tuple_getitem(_coconut_case_match_to_2, _coconut_all_fields)  #535 (line in Coconut source)
                    if _coconut.len(_coconut_match_temp_48) >= 2:  #535 (line in Coconut source)
                        _coconut_match_set_name_left = _coconut_match_temp_48[0]  #535 (line in Coconut source)
                        _coconut_match_set_name_right = _coconut_match_temp_48[1]  #535 (line in Coconut source)
                        _coconut_match_temp_49 = (_coconut.len(_coconut_match_temp_48) <= 2 if _coconut.len(_coconut.getattr(_coconut_case_match_to_2, "__match_args__")) <= 2 else _coconut.len(_coconut_match_temp_48) <= _coconut.len(_coconut.getattr(_coconut_case_match_to_2, "__match_args__")) and _coconut.all(i in _coconut.getattr(_coconut_case_match_to_2, "_coconut_data_defaults", {}) and _coconut_match_temp_48[i] == _coconut.getattr(_coconut_case_match_to_2, "_coconut_data_defaults", {})[i] for i in _coconut.range(2, _coconut.len(_coconut.getattr(_coconut_case_match_to_2, "__match_args__"))))) if _coconut.hasattr(_coconut_case_match_to_2, "__match_args__") else _coconut.len(_coconut_match_temp_48) == 2  #535 (line in Coconut source)
                        if _coconut_match_temp_49:  #535 (line in Coconut source)
                            _coconut_case_match_check_2 = True  #535 (line in Coconut source)
                if _coconut_case_match_check_2:  #535 (line in Coconut source)
                    if _coconut_match_set_name_left is not _coconut_sentinel:  #535 (line in Coconut source)
                        left = _coconut_match_set_name_left  #535 (line in Coconut source)
                    if _coconut_match_set_name_right is not _coconut_sentinel:  #535 (line in Coconut source)
                        right = _coconut_match_set_name_right  #535 (line in Coconut source)

            if not _coconut_case_match_check_2 and not TYPE_CHECKING:  #535 (line in Coconut source)
                if not _coconut_match_temp_47:  #535 (line in Coconut source)
                    _coconut_match_temp_50 = _coconut_self_match(_Cat, _coconut_case_match_to_2)  #535 (line in Coconut source)
                    _coconut_case_match_check_2 = True  #535 (line in Coconut source)
                if _coconut_case_match_check_2:  #535 (line in Coconut source)
                    _coconut_case_match_check_2 = False  #535 (line in Coconut source)
                    if not _coconut_case_match_check_2 and not TYPE_CHECKING:  #535 (line in Coconut source)
                        if _coconut_match_temp_50:  #535 (line in Coconut source)
                            raise _coconut.TypeError("too many positional args in class match (pattern requires 2; '_Cat' only supports 1)")  #535 (line in Coconut source)
                            _coconut_case_match_check_2 = True  #535 (line in Coconut source)

                    if not _coconut_case_match_check_2:  #535 (line in Coconut source)
                        _coconut_match_set_name_left = _coconut_sentinel  #535 (line in Coconut source)
                        _coconut_match_set_name_right = _coconut_sentinel  #535 (line in Coconut source)
                        if not _coconut_match_temp_50:  #535 (line in Coconut source)
                            _coconut_match_temp_51 = _coconut.getattr(_Cat, '__match_args__', ())  # type: _coconut.typing.Any  #535 (line in Coconut source)
                            if _coconut_type(_coconut_match_temp_51) is not _coconut.tuple:  #535 (line in Coconut source)
                                raise _coconut.TypeError("_Cat.__match_args__ must be a tuple")  #535 (line in Coconut source)
                            if _coconut.len(_coconut_match_temp_51) < 2:  #535 (line in Coconut source)
                                raise _coconut.TypeError("too many positional args in class match (pattern requires 2; '_Cat' only supports %s)" % (_coconut.len(_coconut_match_temp_51),))  #535 (line in Coconut source)
                            _coconut_match_temp_52 = _coconut.getattr(_coconut_case_match_to_2, _coconut_match_temp_51[0], _coconut_sentinel)  #535 (line in Coconut source)
                            _coconut_match_temp_53 = _coconut.getattr(_coconut_case_match_to_2, _coconut_match_temp_51[1], _coconut_sentinel)  #535 (line in Coconut source)
                            if (_coconut_match_temp_52 is not _coconut_sentinel) and (_coconut_match_temp_53 is not _coconut_sentinel):  #535 (line in Coconut source)
                                _coconut_match_set_name_left = _coconut_match_temp_52  #535 (line in Coconut source)
                                _coconut_match_set_name_right = _coconut_match_temp_53  #535 (line in Coconut source)
                                _coconut_case_match_check_2 = True  #535 (line in Coconut source)
                        if _coconut_case_match_check_2:  #535 (line in Coconut source)
                            if _coconut_match_set_name_left is not _coconut_sentinel:  #535 (line in Coconut source)
                                left = _coconut_match_set_name_left  #535 (line in Coconut source)
                            if _coconut_match_set_name_right is not _coconut_sentinel:  #535 (line in Coconut source)
                                right = _coconut_match_set_name_right  #535 (line in Coconut source)




        if _coconut_case_match_check_2 is True:  #535 (line in Coconut source)
            return _coconut_tail_call_of(_best)(page, nl, cc, _push(item, left, _push(item, right, rest)), out)  #536 (line in Coconut source)
    if _coconut_case_match_check_2 is False:  #537 (line in Coconut source)
        if TYPE_CHECKING:  #537 (line in Coconut source)
            _coconut_case_match_to_2 = _coconut_case_match_to_2_orig  #537 (line in Coconut source)
            j = _coconut_sentinel  #537 (line in Coconut source)
            nested = _coconut_sentinel  #537 (line in Coconut source)
        _coconut_match_temp_54 = _Nest  #537 (line in Coconut source)
        if (TYPE_CHECKING or _coconut.isinstance(_coconut_case_match_to_2, _coconut_match_temp_54)):  #537 (line in Coconut source)
            _coconut_match_temp_55 = _coconut.getattr(_coconut_match_temp_54, "_coconut_is_data", False) or not TYPE_CHECKING and _coconut.isinstance(_coconut_match_temp_54, _coconut.tuple) and _coconut.all(_coconut.getattr(_coconut_x, "_coconut_is_data", False) for _coconut_x in _coconut_match_temp_54)  #537 (line in Coconut source)
            _coconut_case_match_check_2 = True  #537 (line in Coconut source)
        if _coconut_case_match_check_2:  #537 (line in Coconut source)
            _coconut_case_match_check_2 = False  #537 (line in Coconut source)
            if not _coconut_case_match_check_2:  #537 (line in Coconut source)
                _coconut_match_set_name_j = _coconut_sentinel  #537 (line in Coconut source)
                _coconut_match_set_name_nested = _coconut_sentinel  #537 (line in Coconut source)
                if _coconut_match_temp_55:  #537 (line in Coconut source)
                    if TYPE_CHECKING:  #537 (line in Coconut source)
                        assert _coconut.isinstance(_coconut_case_match_to_2, _Nest)  #537 (line in Coconut source)
                        _coconut_match_temp_56 = _coconut_case_match_to_2  #537 (line in Coconut source)
                    else:  #537 (line in Coconut source)
                        _coconut_match_temp_56 = _coconut_tuple_getitem(_coconut_case_match_to_2, _coconut_all_fields)  #537 (line in Coconut source)
                    if _coconut.len(_coconut_match_temp_56) >= 2:  #537 (line in Coconut source)
                        _coconut_match_set_name_j = _coconut_match_temp_56[0]  #537 (line in Coconut source)
                        _coconut_match_set_name_nested = _coconut_match_temp_56[1]  #537 (line in Coconut source)
                        _coconut_match_temp_57 = (_coconut.len(_coconut_match_temp_56) <= 2 if _coconut.len(_coconut.getattr(_coconut_case_match_to_2, "__match_args__")) <= 2 else _coconut.len(_coconut_match_temp_56) <= _coconut.len(_coconut.getattr(_coconut_case_match_to_2, "__match_args__")) and _coconut.all(i in _coconut.getattr(_coconut_case_match_to_2, "_coconut_data_defaults", {}) and _coconut_match_temp_56[i] == _coconut.getattr(_coconut_case_match_to_2, "_coconut_data_defaults", {})[i] for i in _coconut.range(2, _coconut.len(_coconut.getattr(_coconut_case_match_to_2, "__match_args__"))))) if _coconut.hasattr(_coconut_case_match_to_2, "__match_args__") else _coconut.len(_coconut_match_temp_56) == 2  #537 (line in Coconut source)
                        if _coconut_match_temp_57:  #537 (line in Coconut source)
                            _coconut_case_match_check_2 = True  #537 (line in Coconut source)
                if _coconut_case_match_check_2:  #537 (line in Coconut source)
                    if _coconut_match_set_name_j is not _coconut_sentinel:  #537 (line in Coconut source)
                        j = _coconut_match_set_name_j  #537 (line in Coconut source)
                    if _coconut_match_set_name_nested is not _coconut_sentinel:  #537 (line in Coconut source)
                        nested = _coconut_match_set_name_nested  #537 (line in Coconut source)

            if not _coconut_case_match_check_2 and not TYPE_CHECKING:  #537 (line in Coconut source)
                if not _coconut_match_temp_55:  #537 (line in Coconut source)
                    _coconut_match_temp_58 = _coconut_self_match(_Nest, _coconut_case_match_to_2)  #537 (line in Coconut source)
                    _coconut_case_match_check_2 = True  #537 (line in Coconut source)
                if _coconut_case_match_check_2:  #537 (line in Coconut source)
                    _coconut_case_match_check_2 = False  #537 (line in Coconut source)
                    if not _coconut_case_match_check_2 and not TYPE_CHECKING:  #537 (line in Coconut source)
                        if _coconut_match_temp_58:  #537 (line in Coconut source)
                            raise _coconut.TypeError("too many positional args in class match (pattern requires 2; '_Nest' only supports 1)")  #537 (line in Coconut source)
                            _coconut_case_match_check_2 = True  #537 (line in Coconut source)

                    if not _coconut_case_match_check_2:  #537 (line in Coconut source)
                        _coconut_match_set_name_j = _coconut_sentinel  #537 (line in Coconut source)
                        _coconut_match_set_name_nested = _coconut_sentinel  #537 (line in Coconut source)
                        if not _coconut_match_temp_58:  #537 (line in Coconut source)
                            _coconut_match_temp_59 = _coconut.getattr(_Nest, '__match_args__', ())  # type: _coconut.typing.Any  #537 (line in Coconut source)
                            if _coconut_type(_coconut_match_temp_59) is not _coconut.tuple:  #537 (line in Coconut source)
                                raise _coconut.TypeError("_Nest.__match_args__ must be a tuple")  #537 (line in Coconut source)
                            if _coconut.len(_coconut_match_temp_59) < 2:  #537 (line in Coconut source)
                                raise _coconut.TypeError("too many positional args in class match (pattern requires 2; '_Nest' only supports %s)" % (_coconut.len(_coconut_match_temp_59),))  #537 (line in Coconut source)
                            _coconut_match_temp_60 = _coconut.getattr(_coconut_case_match_to_2, _coconut_match_temp_59[0], _coconut_sentinel)  #537 (line in Coconut source)
                            _coconut_match_temp_61 = _coconut.getattr(_coconut_case_match_to_2, _coconut_match_temp_59[1], _coconut_sentinel)  #537 (line in Coconut source)
                            if (_coconut_match_temp_60 is not _coconut_sentinel) and (_coconut_match_temp_61 is not _coconut_sentinel):  #537 (line in Coconut source)
                                _coconut_match_set_name_j = _coconut_match_temp_60  #537 (line in Coconut source)
                                _coconut_match_set_name_nested = _coconut_match_temp_61  #537 (line in Coconut source)
                                _coconut_case_match_check_2 = True  #537 (line in Coconut source)
                        if _coconut_case_match_check_2:  #537 (line in Coconut source)
                            if _coconut_match_set_name_j is not _coconut_sentinel:  #537 (line in Coconut source)
                                j = _coconut_match_set_name_j  #537 (line in Coconut source)
                            if _coconut_match_set_name_nested is not _coconut_sentinel:  #537 (line in Coconut source)
                                nested = _coconut_match_set_name_nested  #537 (line in Coconut source)




        if _coconut_case_match_check_2 is True:  #537 (line in Coconut source)
            return _coconut_tail_call_of(_best)(page, nl, cc, (_Item(i if page is None else i + j, flat, alter, nested), rest), out)  #538 (line in Coconut source)
    if _coconut_case_match_check_2 is False:  #539 (line in Coconut source)
        if TYPE_CHECKING:  #539 (line in Coconut source)
            _coconut_case_match_to_2 = _coconut_case_match_to_2_orig  #539 (line in Coconut source)
            x = _coconut_sentinel  #539 (line in Coconut source)
            y = _coconut_sentinel  #539 (line in Coconut source)
        _coconut_match_temp_62 = _Union  #539 (line in Coconut source)
        if (TYPE_CHECKING or _coconut.isinstance(_coconut_case_match_to_2, _coconut_match_temp_62)):  #539 (line in Coconut source)
            _coconut_match_temp_63 = _coconut.getattr(_coconut_match_temp_62, "_coconut_is_data", False) or not TYPE_CHECKING and _coconut.isinstance(_coconut_match_temp_62, _coconut.tuple) and _coconut.all(_coconut.getattr(_coconut_x, "_coconut_is_data", False) for _coconut_x in _coconut_match_temp_62)  #539 (line in Coconut source)
            _coconut_case_match_check_2 = True  #539 (line in Coconut source)
        if _coconut_case_match_check_2:  #539 (line in Coconut source)
            _coconut_case_match_check_2 = False  #539 (line in Coconut source)
            if not _coconut_case_match_check_2:  #539 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  #539 (line in Coconut source)
                _coconut_match_set_name_y = _coconut_sentinel  #539 (line in Coconut source)
                if _coconut_match_temp_63:  #539 (line in Coconut source)
                    if TYPE_CHECKING:  #539 (line in Coconut source)
                        assert _coconut.isinstance(_coconut_case_match_to_2, _Union)  #539 (line in Coconut source)
                        _coconut_match_temp_64 = _coconut_case_match_to_2  #539 (line in Coconut source)
                    else:  #539 (line in Coconut source)
                        _coconut_match_temp_64 = _coconut_tuple_getitem(_coconut_case_match_to_2, _coconut_all_fields)  #539 (line in Coconut source)
                    if _coconut.len(_coconut_match_temp_64) >= 2:  #539 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_64[0]  #539 (line in Coconut source)
                        _coconut_match_set_name_y = _coconut_match_temp_64[1]  #539 (line in Coconut source)
                        _coconut_match_temp_65 = (_coconut.len(_coconut_match_temp_64) <= 2 if _coconut.len(_coconut.getattr(_coconut_case_match_to_2, "__match_args__")) <= 2 else _coconut.len(_coconut_match_temp_64) <= _coconut.len(_coconut.getattr(_coconut_case_match_to_2, "__match_args__")) and _coconut.all(i in _coconut.getattr(_coconut_case_match_to_2, "_coconut_data_defaults", {}) and _coconut_match_temp_64[i] == _coconut.getattr(_coconut_case_match_to_2, "_coconut_data_defaults", {})[i] for i in _coconut.range(2, _coconut.len(_coconut.getattr(_coconut_case_match_to_2, "__match_args__"))))) if _coconut.hasattr(_coconut_case_match_to_2, "__match_args__") else _coconut.len(_coconut_match_temp_64) == 2  #539 (line in Coconut source)
                        if _coconut_match_temp_65:  #539 (line in Coconut source)
                            _coconut_case_match_check_2 = True  #539 (line in Coconut source)
                if _coconut_case_match_check_2:  #539 (line in Coconut source)
                    if _coconut_match_set_name_x is not _coconut_sentinel:  #539 (line in Coconut source)
                        x = _coconut_match_set_name_x  #539 (line in Coconut source)
                    if _coconut_match_set_name_y is not _coconut_sentinel:  #539 (line in Coconut source)
                        y = _coconut_match_set_name_y  #539 (line in Coconut source)

            if not _coconut_case_match_check_2 and not TYPE_CHECKING:  #539 (line in Coconut source)
                if not _coconut_match_temp_63:  #539 (line in Coconut source)
                    _coconut_match_temp_66 = _coconut_self_match(_Union, _coconut_case_match_to_2)  #539 (line in Coconut source)
                    _coconut_case_match_check_2 = True  #539 (line in Coconut source)
                if _coconut_case_match_check_2:  #539 (line in Coconut source)
                    _coconut_case_match_check_2 = False  #539 (line in Coconut source)
                    if not _coconut_case_match_check_2 and not TYPE_CHECKING:  #539 (line in Coconut source)
                        if _coconut_match_temp_66:  #539 (line in Coconut source)
                            raise _coconut.TypeError("too many positional args in class match (pattern requires 2; '_Union' only supports 1)")  #539 (line in Coconut source)
                            _coconut_case_match_check_2 = True  #539 (line in Coconut source)

                    if not _coconut_case_match_check_2:  #539 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_sentinel  #539 (line in Coconut source)
                        _coconut_match_set_name_y = _coconut_sentinel  #539 (line in Coconut source)
                        if not _coconut_match_temp_66:  #539 (line in Coconut source)
                            _coconut_match_temp_67 = _coconut.getattr(_Union, '__match_args__', ())  # type: _coconut.typing.Any  #539 (line in Coconut source)
                            if _coconut_type(_coconut_match_temp_67) is not _coconut.tuple:  #539 (line in Coconut source)
                                raise _coconut.TypeError("_Union.__match_args__ must be a tuple")  #539 (line in Coconut source)
                            if _coconut.len(_coconut_match_temp_67) < 2:  #539 (line in Coconut source)
                                raise _coconut.TypeError("too many positional args in class match (pattern requires 2; '_Union' only supports %s)" % (_coconut.len(_coconut_match_temp_67),))  #539 (line in Coconut source)
                            _coconut_match_temp_68 = _coconut.getattr(_coconut_case_match_to_2, _coconut_match_temp_67[0], _coconut_sentinel)  #539 (line in Coconut source)
                            _coconut_match_temp_69 = _coconut.getattr(_coconut_case_match_to_2, _coconut_match_temp_67[1], _coconut_sentinel)  #539 (line in Coconut source)
                            if (_coconut_match_temp_68 is not _coconut_sentinel) and (_coconut_match_temp_69 is not _coconut_sentinel):  #539 (line in Coconut source)
                                _coconut_match_set_name_x = _coconut_match_temp_68  #539 (line in Coconut source)
                                _coconut_match_set_name_y = _coconut_match_temp_69  #539 (line in Coconut source)
                                _coconut_case_match_check_2 = True  #539 (line in Coconut source)
                        if _coconut_case_match_check_2:  #539 (line in Coconut source)
                            if _coconut_match_set_name_x is not _coconut_sentinel:  #539 (line in Coconut source)
                                x = _coconut_match_set_name_x  #539 (line in Coconut source)
                            if _coconut_match_set_name_y is not _coconut_sentinel:  #539 (line in Coconut source)
                                y = _coconut_match_set_name_y  #539 (line in Coconut source)




        if _coconut_case_match_check_2 is True:  #539 (line in Coconut source)
            return _coconut_tail_call_of(_best)(page, nl, cc, _push(item, x, rest) if flat else _choose(page, nl, cc, item, x, y, rest), out)  #540 (line in Coconut source)
    if _coconut_case_match_check_2 is False:  #541 (line in Coconut source)
        if TYPE_CHECKING:  #541 (line in Coconut source)
            _coconut_case_match_to_2 = _coconut_case_match_to_2_orig  #541 (line in Coconut source)
            at_column = _coconut_sentinel  #541 (line in Coconut source)
        _coconut_match_temp_70 = _Column  #541 (line in Coconut source)
        if (TYPE_CHECKING or _coconut.isinstance(_coconut_case_match_to_2, _coconut_match_temp_70)):  #541 (line in Coconut source)
            _coconut_match_temp_71 = _coconut.getattr(_coconut_match_temp_70, "_coconut_is_data", False) or not TYPE_CHECKING and _coconut.isinstance(_coconut_match_temp_70, _coconut.tuple) and _coconut.all(_coconut.getattr(_coconut_x, "_coconut_is_data", False) for _coconut_x in _coconut_match_temp_70)  #541 (line in Coconut source)
            _coconut_case_match_check_2 = True  #541 (line in Coconut source)
        if _coconut_case_match_check_2:  #541 (line in Coconut source)
            _coconut_case_match_check_2 = False  #541 (line in Coconut source)
            if not _coconut_case_match_check_2:  #541 (line in Coconut source)
                _coconut_match_set_name_at_column = _coconut_sentinel  #541 (line in Coconut source)
                if _coconut_match_temp_71:  #541 (line in Coconut source)
                    if TYPE_CHECKING:  #541 (line in Coconut source)
                        assert _coconut.isinstance(_coconut_case_match_to_2, _Column)  #541 (line in Coconut source)
                        _coconut_match_temp_72 = _coconut_case_match_to_2  #541 (line in Coconut source)
                    else:  #541 (line in Coconut source)
                        _coconut_match_temp_72 = _coconut_tuple_getitem(_coconut_case_match_to_2, _coconut_all_fields)  #541 (line in Coconut source)
                    if _coconut.len(_coconut_match_temp_72) >= 1:  #541 (line in Coconut source)
                        _coconut_match_set_name_at_column = _coconut_match_temp_72[0]  #541 (line in Coconut source)
                        _coconut_match_temp_73 = (_coconut.len(_coconut_match_temp_72) <= 1 if _coconut.len(_coconut.getattr(_coconut_case_match_to_2, "__match_args__")) <= 1 else _coconut.len(_coconut_match_temp_72) <= _coconut.len(_coconut.getattr(_coconut_case_match_to_2, "__match_args__")) and _coconut.all(i in _coconut.getattr(_coconut_case_match_to_2, "_coconut_data_defaults", {}) and _coconut_match_temp_72[i] == _coconut.getattr(_coconut_case_match_to_2, "_coconut_data_defaults", {})[i] for i in _coconut.range(1, _coconut.len(_coconut.getattr(_coconut_case_match_to_2, "__match_args__"))))) if _coconut.hasattr(_coconut_case_match_to_2, "__match_args__") else _coconut.len(_coconut_match_temp_72) == 1  #541 (line in Coconut source)
                        if _coconut_match_temp_73:  #541 (line in Coconut source)
                            _coconut_case_match_check_2 = True  #541 (line in Coconut source)
                if _coconut_case_match_check_2:  #541 (line in Coconut source)
                    if _coconut_match_set_name_at_column is not _coconut_sentinel:  #541 (line in Coconut source)
                        at_column = _coconut_match_set_name_at_column  #541 (line in Coconut source)

            if not _coconut_case_match_check_2 and not TYPE_CHECKING:  #541 (line in Coconut source)
                if not _coconut_match_temp_71:  #541 (line in Coconut source)
                    _coconut_match_temp_74 = _coconut_self_match(_Column, _coconut_case_match_to_2)  #541 (line in Coconut source)
                    _coconut_case_match_check_2 = True  #541 (line in Coconut source)
                if _coconut_case_match_check_2:  #541 (line in Coconut source)
                    _coconut_case_match_check_2 = False  #541 (line in Coconut source)
                    if not _coconut_case_match_check_2 and not TYPE_CHECKING:  #541 (line in Coconut source)
                        _coconut_match_set_name_at_column = _coconut_sentinel  #541 (line in Coconut source)
                        if _coconut_match_temp_74:  #541 (line in Coconut source)
                            _coconut_match_set_name_at_column = _coconut_case_match_to_2  #541 (line in Coconut source)
                            _coconut_case_match_check_2 = True  #541 (line in Coconut source)
                        if _coconut_case_match_check_2:  #541 (line in Coconut source)
                            if _coconut_match_set_name_at_column is not _coconut_sentinel:  #541 (line in Coconut source)
                                at_column = _coconut_match_set_name_at_column  #541 (line in Coconut source)

                    if not _coconut_case_match_check_2:  #541 (line in Coconut source)
                        _coconut_match_set_name_at_column = _coconut_sentinel  #541 (line in Coconut source)
                        if not _coconut_match_temp_74:  #541 (line in Coconut source)
                            _coconut_match_temp_75 = _coconut.getattr(_Column, '__match_args__', ())  # type: _coconut.typing.Any  #541 (line in Coconut source)
                            if _coconut_type(_coconut_match_temp_75) is not _coconut.tuple:  #541 (line in Coconut source)
                                raise _coconut.TypeError("_Column.__match_args__ must be a tuple")  #541 (line in Coconut source)
                            if _coconut.len(_coconut_match_temp_75) < 1:  #541 (line in Coconut source)
                                raise _coconut.TypeError("too many positional args in class match (pattern requires 1; '_Column' only supports %s)" % (_coconut.len(_coconut_match_temp_75),))  #541 (line in Coconut source)
                            _coconut_match_temp_76 = _coconut.getattr(_coconut_case_match_to_2, _coconut_match_temp_75[0], _coconut_sentinel)  #541 (line in Coconut source)
                            if _coconut_match_temp_76 is not _coconut_sentinel:  #541 (line in Coconut source)
                                _coconut_match_set_name_at_column = _coconut_match_temp_76  #541 (line in Coconut source)
                                _coconut_case_match_check_2 = True  #541 (line in Coconut source)
                        if _coconut_case_match_check_2:  #541 (line in Coconut source)
                            if _coconut_match_set_name_at_column is not _coconut_sentinel:  #541 (line in Coconut source)
                                at_column = _coconut_match_set_name_at_column  #541 (line in Coconut source)




        if _coconut_case_match_check_2 is True:  #541 (line in Coconut source)
            return _coconut_tail_call_of(_best)(page, nl, cc, _push(item, at_column(cc), rest), out)  #542 (line in Coconut source)
    if _coconut_case_match_check_2 is False:  #543 (line in Coconut source)
        if TYPE_CHECKING:  #543 (line in Coconut source)
            _coconut_case_match_to_2 = _coconut_case_match_to_2_orig  #543 (line in Coconut source)
            at_nesting = _coconut_sentinel  #543 (line in Coconut source)
        _coconut_match_temp_77 = _Nesting  #543 (line in Coconut source)
        if (TYPE_CHECKING or _coconut.isinstance(_coconut_case_match_to_2, _coconut_match_temp_77)):  #543 (line in Coconut source)
            _coconut_match_temp_78 = _coconut.getattr(_coconut_match_temp_77, "_coconut_is_data", False) or not TYPE_CHECKING and _coconut.isinstance(_coconut_match_temp_77, _coconut.tuple) and _coconut.all(_coconut.getattr(_coconut_x, "_coconut_is_data", False) for _coconut_x in _coconut_match_temp_77)  #543 (line in Coconut source)
            _coconut_case_match_check_2 = True  #543 (line in Coconut source)
        if _coconut_case_match_check_2:  #543 (line in Coconut source)
            _coconut_case_match_check_2 = False  #543 (line in Coconut source)
            if not _coconut_case_match_check_2:  #543 (line in Coconut source)
                _coconut_match_set_name_at_nesting = _coconut_sentinel  #543 (line in Coconut source)
                if _coconut_match_temp_78:  #543 (line in Coconut source)
                    if TYPE_CHECKING:  #543 (line in Coconut source)
                        assert _coconut.isinstance(_coconut_case_match_to_2, _Nesting)  #543 (line in Coconut source)
                        _coconut_match_temp_79 = _coconut_case_match_to_2  #543 (line in Coconut source)
                    else:  #543 (line in Coconut source)
                        _coconut_match_temp_79 = _coconut_tuple_getitem(_coconut_case_match_to_2, _coconut_all_fields)  #543 (line in Coconut source)
                    if _coconut.len(_coconut_match_temp_79) >= 1:  #543 (line in Coconut source)
                        _coconut_match_set_name_at_nesting = _coconut_match_temp_79[0]  #543 (line in Coconut source)
                        _coconut_match_temp_80 = (_coconut.len(_coconut_match_temp_79) <= 1 if _coconut.len(_coconut.getattr(_coconut_case_match_to_2, "__match_args__")) <= 1 else _coconut.len(_coconut_match_temp_79) <= _coconut.len(_coconut.getattr(_coconut_case_match_to_2, "__match_args__")) and _coconut.all(i in _coconut.getattr(_coconut_case_match_to_2, "_coconut_data_defaults", {}) and _coconut_match_temp_79[i] == _coconut.getattr(_coconut_case_match_to_2, "_coconut_data_defaults", {})[i] for i in _coconut.range(1, _coconut.len(_coconut.getattr(_coconut_case_match_to_2, "__match_args__"))))) if _coconut.hasattr(_coconut_case_match_to_2, "__match_args__") else _coconut.len(_coconut_match_temp_79) == 1  #543 (line in Coconut source)
                        if _coconut_match_temp_80:  #543 (line in Coconut source)
                            _coconut_case_match_check_2 = True  #543 (line in Coconut source)
                if _coconut_case_match_check_2:  #543 (line in Coconut source)
                    if _coconut_match_set_name_at_nesting is not _coconut_sentinel:  #543 (line in Coconut source)
                        at_nesting = _coconut_match_set_name_at_nesting  #543 (line in Coconut source)

            if not _coconut_case_match_check_2 and not TYPE_CHECKING:  #543 (line in Coconut source)
                if not _coconut_match_temp_78:  #543 (line in Coconut source)
                    _coconut_match_temp_81 = _coconut_self_match(_Nesting, _coconut_case_match_to_2)  #543 (line in Coconut source)
                    _coconut_case_match_check_2 = True  #543 (line in Coconut source)
                if _coconut_case_match_check_2:  #543 (line in Coconut source)
                    _coconut_case_match_check_2 = False  #543 (line in Coconut source)
                    if not _coconut_case_match_check_2 and not TYPE_CHECKING:  #543 (line in Coconut source)
                        _coconut_match_set_name_at_nesting = _coconut_sentinel  #543 (line in Coconut source)
                        if _coconut_match_temp_81:  #543 (line in Coconut source)
                            _coconut_match_set_name_at_nesting = _coconut_case_match_to_2  #543 (line in Coconut source)
                            _coconut_case_match_check_2 = True  #543 (line in Coconut source)
                        if _coconut_case_match_check_2:  #543 (line in Coconut source)
                            if _coconut_match_set_name_at_nesting is not _coconut_sentinel:  #543 (line in Coconut source)
                                at_nesting = _coconut_match_set_name_at_nesting  #543 (line in Coconut source)

                    if not _coconut_case_match_check_2:  #543 (line in Coconut source)
                        _coconut_match_set_name_at_nesting = _coconut_sentinel  #543 (line in Coconut source)
                        if not _coconut_match_temp_81:  #543 (line in Coconut source)
                            _coconut_match_temp_82 = _coconut.getattr(_Nesting, '__match_args__', ())  # type: _coconut.typing.Any  #543 (line in Coconut source)
                            if _coconut_type(_coconut_match_temp_82) is not _coconut.tuple:  #543 (line in Coconut source)
                                raise _coconut.TypeError("_Nesting.__match_args__ must be a tuple")  #543 (line in Coconut source)
                            if _coconut.len(_coconut_match_temp_82) < 1:  #543 (line in Coconut source)
                                raise _coconut.TypeError("too many positional args in class match (pattern requires 1; '_Nesting' only supports %s)" % (_coconut.len(_coconut_match_temp_82),))  #543 (line in Coconut source)
                            _coconut_match_temp_83 = _coconut.getattr(_coconut_case_match_to_2, _coconut_match_temp_82[0], _coconut_sentinel)  #543 (line in Coconut source)
                            if _coconut_match_temp_83 is not _coconut_sentinel:  #543 (line in Coconut source)
                                _coconut_match_set_name_at_nesting = _coconut_match_temp_83  #543 (line in Coconut source)
                                _coconut_case_match_check_2 = True  #543 (line in Coconut source)
                        if _coconut_case_match_check_2:  #543 (line in Coconut source)
                            if _coconut_match_set_name_at_nesting is not _coconut_sentinel:  #543 (line in Coconut source)
                                at_nesting = _coconut_match_set_name_at_nesting  #543 (line in Coconut source)




        if _coconut_case_match_check_2 is True:  #543 (line in Coconut source)
            return _coconut_tail_call_of(_best)(page, nl, cc, _push(item, at_nesting(i), rest), out)  #544 (line in Coconut source)
    if _coconut_case_match_check_2 is False:  #545 (line in Coconut source)
        if TYPE_CHECKING:  #545 (line in Coconut source)
            _coconut_case_match_to_2 = _coconut_case_match_to_2_orig  #545 (line in Coconut source)
            at_width = _coconut_sentinel  #545 (line in Coconut source)
        _coconut_match_temp_84 = _WithPageWidth  #545 (line in Coconut source)
        if (TYPE_CHECKING or _coconut.isinstance(_coconut_case_match_to_2, _coconut_match_temp_84)):  #545 (line in Coconut source)
            _coconut_match_temp_85 = _coconut.getattr(_coconut_match_temp_84, "_coconut_is_data", False) or not TYPE_CHECKING and _coconut.isinstance(_coconut_match_temp_84, _coconut.tuple) and _coconut.all(_coconut.getattr(_coconut_x, "_coconut_is_data", False) for _coconut_x in _coconut_match_temp_84)  #545 (line in Coconut source)
            _coconut_case_match_check_2 = True  #545 (line in Coconut source)
        if _coconut_case_match_check_2:  #545 (line in Coconut source)
            _coconut_case_match_check_2 = False  #545 (line in Coconut source)
            if not _coconut_case_match_check_2:  #545 (line in Coconut source)
                _coconut_match_set_name_at_width = _coconut_sentinel  #545 (line in Coconut source)
                if _coconut_match_temp_85:  #545 (line in Coconut source)
                    if TYPE_CHECKING:  #545 (line in Coconut source)
                        assert _coconut.isinstance(_coconut_case_match_to_2, _WithPageWidth)  #545 (line in Coconut source)
                        _coconut_match_temp_86 = _coconut_case_match_to_2  #545 (line in Coconut source)
                    else:  #545 (line in Coconut source)
                        _coconut_match_temp_86 = _coconut_tuple_getitem(_coconut_case_match_to_2, _coconut_all_fields)  #545 (line in Coconut source)
                    if _coconut.len(_coconut_match_temp_86) >= 1:  #545 (line in Coconut source)
                        _coconut_match_set_name_at_width = _coconut_match_temp_86[0]  #545 (line in Coconut source)
                        _coconut_match_temp_87 = (_coconut.len(_coconut_match_temp_86) <= 1 if _coconut.len(_coconut.getattr(_coconut_case_match_to_2, "__match_args__")) <= 1 else _coconut.len(_coconut_match_temp_86) <= _coconut.len(_coconut.getattr(_coconut_case_match_to_2, "__match_args__")) and _coconut.all(i in _coconut.getattr(_coconut_case_match_to_2, "_coconut_data_defaults", {}) and _coconut_match_temp_86[i] == _coconut.getattr(_coconut_case_match_to_2, "_coconut_data_defaults", {})[i] for i in _coconut.range(1, _coconut.len(_coconut.getattr(_coconut_case_match_to_2, "__match_args__"))))) if _coconut.hasattr(_coconut_case_match_to_2, "__match_args__") else _coconut.len(_coconut_match_temp_86) == 1  #545 (line in Coconut source)
                        if _coconut_match_temp_87:  #545 (line in Coconut source)
                            _coconut_case_match_check_2 = True  #545 (line in Coconut source)
                if _coconut_case_match_check_2:  #545 (line in Coconut source)
                    if _coconut_match_set_name_at_width is not _coconut_sentinel:  #545 (line in Coconut source)
                        at_width = _coconut_match_set_name_at_width  #545 (line in Coconut source)

            if not _coconut_case_match_check_2 and not TYPE_CHECKING:  #545 (line in Coconut source)
                if not _coconut_match_temp_85:  #545 (line in Coconut source)
                    _coconut_match_temp_88 = _coconut_self_match(_WithPageWidth, _coconut_case_match_to_2)  #545 (line in Coconut source)
                    _coconut_case_match_check_2 = True  #545 (line in Coconut source)
                if _coconut_case_match_check_2:  #545 (line in Coconut source)
                    _coconut_case_match_check_2 = False  #545 (line in Coconut source)
                    if not _coconut_case_match_check_2 and not TYPE_CHECKING:  #545 (line in Coconut source)
                        _coconut_match_set_name_at_width = _coconut_sentinel  #545 (line in Coconut source)
                        if _coconut_match_temp_88:  #545 (line in Coconut source)
                            _coconut_match_set_name_at_width = _coconut_case_match_to_2  #545 (line in Coconut source)
                            _coconut_case_match_check_2 = True  #545 (line in Coconut source)
                        if _coconut_case_match_check_2:  #545 (line in Coconut source)
                            if _coconut_match_set_name_at_width is not _coconut_sentinel:  #545 (line in Coconut source)
                                at_width = _coconut_match_set_name_at_width  #545 (line in Coconut source)

                    if not _coconut_case_match_check_2:  #545 (line in Coconut source)
                        _coconut_match_set_name_at_width = _coconut_sentinel  #545 (line in Coconut source)
                        if not _coconut_match_temp_88:  #545 (line in Coconut source)
                            _coconut_match_temp_89 = _coconut.getattr(_WithPageWidth, '__match_args__', ())  # type: _coconut.typing.Any  #545 (line in Coconut source)
                            if _coconut_type(_coconut_match_temp_89) is not _coconut.tuple:  #545 (line in Coconut source)
                                raise _coconut.TypeError("_WithPageWidth.__match_args__ must be a tuple")  #545 (line in Coconut source)
                            if _coconut.len(_coconut_match_temp_89) < 1:  #545 (line in Coconut source)
                                raise _coconut.TypeError("too many positional args in class match (pattern requires 1; '_WithPageWidth' only supports %s)" % (_coconut.len(_coconut_match_temp_89),))  #545 (line in Coconut source)
                            _coconut_match_temp_90 = _coconut.getattr(_coconut_case_match_to_2, _coconut_match_temp_89[0], _coconut_sentinel)  #545 (line in Coconut source)
                            if _coconut_match_temp_90 is not _coconut_sentinel:  #545 (line in Coconut source)
                                _coconut_match_set_name_at_width = _coconut_match_temp_90  #545 (line in Coconut source)
                                _coconut_case_match_check_2 = True  #545 (line in Coconut source)
                        if _coconut_case_match_check_2:  #545 (line in Coconut source)
                            if _coconut_match_set_name_at_width is not _coconut_sentinel:  #545 (line in Coconut source)
                                at_width = _coconut_match_set_name_at_width  #545 (line in Coconut source)




        if _coconut_case_match_check_2 is True:  #545 (line in Coconut source)
            return _coconut_tail_call_of(_best)(page, nl, cc, _push(item, at_width((Unbounded() if page is None else page)), rest), out)  #546 (line in Coconut source)
    if _coconut_case_match_check_2 is False:  #547 (line in Coconut source)
        if TYPE_CHECKING:  #547 (line in Coconut source)
            _coconut_case_match_to_2 = _coconut_case_match_to_2_orig  #547 (line in Coconut source)
            ann = _coconut_sentinel  #547 (line in Coconut source)
            annotated = _coconut_sentinel  #547 (line in Coconut source)
        _coconut_match_temp_91 = _Annotated  #547 (line in Coconut source)
        if (TYPE_CHECKING or _coconut.isinstance(_coconut_case_match_to_2, _coconut_match_temp_91)):  #547 (line in Coconut source)
            _coconut_match_temp_92 = _coconut.getattr(_coconut_match_temp_91, "_coconut_is_data", False) or not TYPE_CHECKING and _coconut.isinstance(_coconut_match_temp_91, _coconut.tuple) and _coconut.all(_coconut.getattr(_coconut_x, "_coconut_is_data", False) for _coconut_x in _coconut_match_temp_91)  #547 (line in Coconut source)
            _coconut_case_match_check_2 = True  #547 (line in Coconut source)
        if _coconut_case_match_check_2:  #547 (line in Coconut source)
            _coconut_case_match_check_2 = False  #547 (line in Coconut source)
            if not _coconut_case_match_check_2:  #547 (line in Coconut source)
                _coconut_match_set_name_ann = _coconut_sentinel  #547 (line in Coconut source)
                _coconut_match_set_name_annotated = _coconut_sentinel  #547 (line in Coconut source)
                if _coconut_match_temp_92:  #547 (line in Coconut source)
                    if TYPE_CHECKING:  #547 (line in Coconut source)
                        assert _coconut.isinstance(_coconut_case_match_to_2, _Annotated)  #547 (line in Coconut source)
                        _coconut_match_temp_93 = _coconut_case_match_to_2  #547 (line in Coconut source)
                    else:  #547 (line in Coconut source)
                        _coconut_match_temp_93 = _coconut_tuple_getitem(_coconut_case_match_to_2, _coconut_all_fields)  #547 (line in Coconut source)
                    if _coconut.len(_coconut_match_temp_93) >= 2:  #547 (line in Coconut source)
                        _coconut_match_set_name_ann = _coconut_match_temp_93[0]  #547 (line in Coconut source)
                        _coconut_match_set_name_annotated = _coconut_match_temp_93[1]  #547 (line in Coconut source)
                        _coconut_match_temp_94 = (_coconut.len(_coconut_match_temp_93) <= 2 if _coconut.len(_coconut.getattr(_coconut_case_match_to_2, "__match_args__")) <= 2 else _coconut.len(_coconut_match_temp_93) <= _coconut.len(_coconut.getattr(_coconut_case_match_to_2, "__match_args__")) and _coconut.all(i in _coconut.getattr(_coconut_case_match_to_2, "_coconut_data_defaults", {}) and _coconut_match_temp_93[i] == _coconut.getattr(_coconut_case_match_to_2, "_coconut_data_defaults", {})[i] for i in _coconut.range(2, _coconut.len(_coconut.getattr(_coconut_case_match_to_2, "__match_args__"))))) if _coconut.hasattr(_coconut_case_match_to_2, "__match_args__") else _coconut.len(_coconut_match_temp_93) == 2  #547 (line in Coconut source)
                        if _coconut_match_temp_94:  #547 (line in Coconut source)
                            _coconut_case_match_check_2 = True  #547 (line in Coconut source)
                if _coconut_case_match_check_2:  #547 (line in Coconut source)
                    if _coconut_match_set_name_ann is not _coconut_sentinel:  #547 (line in Coconut source)
                        ann = _coconut_match_set_name_ann  #547 (line in Coconut source)
                    if _coconut_match_set_name_annotated is not _coconut_sentinel:  #547 (line in Coconut source)
                        annotated = _coconut_match_set_name_annotated  #547 (line in Coconut source)

            if not _coconut_case_match_check_2 and not TYPE_CHECKING:  #547 (line in Coconut source)
                if not _coconut_match_temp_92:  #547 (line in Coconut source)
                    _coconut_match_temp_95 = _coconut_self_match(_Annotated, _coconut_case_match_to_2)  #547 (line in Coconut source)
                    _coconut_case_match_check_2 = True  #547 (line in Coconut source)
                if _coconut_case_match_check_2:  #547 (line in Coconut source)
                    _coconut_case_match_check_2 = False  #547 (line in Coconut source)
                    if not _coconut_case_match_check_2 and not TYPE_CHECKING:  #547 (line in Coconut source)
                        if _coconut_match_temp_95:  #547 (line in Coconut source)
                            raise _coconut.TypeError("too many positional args in class match (pattern requires 2; '_Annotated' only supports 1)")  #547 (line in Coconut source)
                            _coconut_case_match_check_2 = True  #547 (line in Coconut source)

                    if not _coconut_case_match_check_2:  #547 (line in Coconut source)
                        _coconut_match_set_name_ann = _coconut_sentinel  #547 (line in Coconut source)
                        _coconut_match_set_name_annotated = _coconut_sentinel  #547 (line in Coconut source)
                        if not _coconut_match_temp_95:  #547 (line in Coconut source)
                            _coconut_match_temp_96 = _coconut.getattr(_Annotated, '__match_args__', ())  # type: _coconut.typing.Any  #547 (line in Coconut source)
                            if _coconut_type(_coconut_match_temp_96) is not _coconut.tuple:  #547 (line in Coconut source)
                                raise _coconut.TypeError("_Annotated.__match_args__ must be a tuple")  #547 (line in Coconut source)
                            if _coconut.len(_coconut_match_temp_96) < 2:  #547 (line in Coconut source)
                                raise _coconut.TypeError("too many positional args in class match (pattern requires 2; '_Annotated' only supports %s)" % (_coconut.len(_coconut_match_temp_96),))  #547 (line in Coconut source)
                            _coconut_match_temp_97 = _coconut.getattr(_coconut_case_match_to_2, _coconut_match_temp_96[0], _coconut_sentinel)  #547 (line in Coconut source)
                            _coconut_match_temp_98 = _coconut.getattr(_coconut_case_match_to_2, _coconut_match_temp_96[1], _coconut_sentinel)  #547 (line in Coconut source)
                            if (_coconut_match_temp_97 is not _coconut_sentinel) and (_coconut_match_temp_98 is not _coconut_sentinel):  #547 (line in Coconut source)
                                _coconut_match_set_name_ann = _coconut_match_temp_97  #547 (line in Coconut source)
                                _coconut_match_set_name_annotated = _coconut_match_temp_98  #547 (line in Coconut source)
                                _coconut_case_match_check_2 = True  #547 (line in Coconut source)
                        if _coconut_case_match_check_2:  #547 (line in Coconut source)
                            if _coconut_match_set_name_ann is not _coconut_sentinel:  #547 (line in Coconut source)
                                ann = _coconut_match_set_name_ann  #547 (line in Coconut source)
                            if _coconut_match_set_name_annotated is not _coconut_sentinel:  #547 (line in Coconut source)
                                annotated = _coconut_match_set_name_annotated  #547 (line in Coconut source)




        if _coconut_case_match_check_2 is True:  #547 (line in Coconut source)
            _coconut_where_anns_0 = alter(ann)  #549 (line in Coconut source)
            return _best(page, nl, cc, _push(item, annotated, (_Undo(len(_coconut_where_anns_0)), rest)), reduce(lambda acc, a: (SAnnPush(a), acc), _coconut_where_anns_0, out))  #548 (line in Coconut source)

    if _coconut_case_match_check_2 is False:  #550 (line in Coconut source)
        if TYPE_CHECKING:  #550 (line in Coconut source)
            _coconut_case_match_to_2 = _coconut_case_match_to_2_orig  #550 (line in Coconut source)
            func = _coconut_sentinel  #550 (line in Coconut source)
            altered = _coconut_sentinel  #550 (line in Coconut source)
        _coconut_match_temp_99 = _Alter  #550 (line in Coconut source)
        if (TYPE_CHECKING or _coconut.isinstance(_coconut_case_match_to_2, _coconut_match_temp_99)):  #550 (line in Coconut source)
            _coconut_match_temp_100 = _coconut.getattr(_coconut_match_temp_99, "_coconut_is_data", False) or not TYPE_CHECKING and _coconut.isinstance(_coconut_match_temp_99, _coconut.tuple) and _coconut.all(_coconut.getattr(_coconut_x, "_coconut_is_data", False) for _coconut_x in _coconut_match_temp_99)  #550 (line in Coconut source)
            _coconut_case_match_check_2 = True  #550 (line in Coconut source)
        if _coconut_case_match_check_2:  #550 (line in Coconut source)
            _coconut_case_match_check_2 = False  #550 (line in Coconut source)
            if not _coconut_case_match_check_2:  #550 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_sentinel  #550 (line in Coconut source)
                _coconut_match_set_name_altered = _coconut_sentinel  #550 (line in Coconut source)
                if _coconut_match_temp_100:  #550 (line in Coconut source)
                    if TYPE_CHECKING:  #550 (line in Coconut source)
                        assert _coconut.isinstance(_coconut_case_match_to_2, _Alter)  #550 (line in Coconut source)
                        _coconut_match_temp_101 = _coconut_case_match_to_2  #550 (line in Coconut source)
                    else:  #550 (line in Coconut source)
                        _coconut_match_temp_101 = _coconut_tuple_getitem(_coconut_case_match_to_2, _coconut_all_fields)  #550 (line in Coconut source)
                    if _coconut.len(_coconut_match_temp_101) >= 2:  #550 (line in Coconut source)
                        _coconut_match_set_name_func = _coconut_match_temp_101[0]  #550 (line in Coconut source)
                        _coconut_match_set_name_altered = _coconut_match_temp_101[1]  #550 (line in Coconut source)
                        _coconut_match_temp_102 = (_coconut.len(_coconut_match_temp_101) <= 2 if _coconut.len(_coconut.getattr(_coconut_case_match_to_2, "__match_args__")) <= 2 else _coconut.len(_coconut_match_temp_101) <= _coconut.len(_coconut.getattr(_coconut_case_match_to_2, "__match_args__")) and _coconut.all(i in _coconut.getattr(_coconut_case_match_to_2, "_coconut_data_defaults", {}) and _coconut_match_temp_101[i] == _coconut.getattr(_coconut_case_match_to_2, "_coconut_data_defaults", {})[i] for i in _coconut.range(2, _coconut.len(_coconut.getattr(_coconut_case_match_to_2, "__match_args__"))))) if _coconut.hasattr(_coconut_case_match_to_2, "__match_args__") else _coconut.len(_coconut_match_temp_101) == 2  #550 (line in Coconut source)
                        if _coconut_match_temp_102:  #550 (line in Coconut source)
                            _coconut_case_match_check_2 = True  #550 (line in Coconut source)
                if _coconut_case_match_check_2:  #550 (line in Coconut source)
                    if _coconut_match_set_name_func is not _coconut_sentinel:  #550 (line in Coconut source)
                        func = _coconut_match_set_name_func  #550 (line in Coconut source)
                    if _coconut_match_set_name_altered is not _coconut_sentinel:  #550 (line in Coconut source)
                        altered = _coconut_match_set_name_altered  #550 (line in Coconut source)

            if not _coconut_case_match_check_2 and not TYPE_CHECKING:  #550 (line in Coconut source)
                if not _coconut_match_temp_100:  #550 (line in Coconut source)
                    _coconut_match_temp_103 = _coconut_self_match(_Alter, _coconut_case_match_to_2)  #550 (line in Coconut source)
                    _coconut_case_match_check_2 = True  #550 (line in Coconut source)
                if _coconut_case_match_check_2:  #550 (line in Coconut source)
                    _coconut_case_match_check_2 = False  #550 (line in Coconut source)
                    if not _coconut_case_match_check_2 and not TYPE_CHECKING:  #550 (line in Coconut source)
                        if _coconut_match_temp_103:  #550 (line in Coconut source)
                            raise _coconut.TypeError("too many positional args in class match (pattern requires 2; '_Alter' only supports 1)")  #550 (line in Coconut source)
                            _coconut_case_match_check_2 = True  #550 (line in Coconut source)

                    if not _coconut_case_match_check_2:  #550 (line in Coconut source)
                        _coconut_match_set_name_func = _coconut_sentinel  #550 (line in Coconut source)
                        _coconut_match_set_name_altered = _coconut_sentinel  #550 (line in Coconut source)
                        if not _coconut_match_temp_103:  #550 (line in Coconut source)
                            _coconut_match_temp_104 = _coconut.getattr(_Alter, '__match_args__', ())  # type: _coconut.typing.Any  #550 (line in Coconut source)
                            if _coconut_type(_coconut_match_temp_104) is not _coconut.tuple:  #550 (line in Coconut source)
                                raise _coconut.TypeError("_Alter.__match_args__ must be a tuple")  #550 (line in Coconut source)
                            if _coconut.len(_coconut_match_temp_104) < 2:  #550 (line in Coconut source)
                                raise _coconut.TypeError("too many positional args in class match (pattern requires 2; '_Alter' only supports %s)" % (_coconut.len(_coconut_match_temp_104),))  #550 (line in Coconut source)
                            _coconut_match_temp_105 = _coconut.getattr(_coconut_case_match_to_2, _coconut_match_temp_104[0], _coconut_sentinel)  #550 (line in Coconut source)
                            _coconut_match_temp_106 = _coconut.getattr(_coconut_case_match_to_2, _coconut_match_temp_104[1], _coconut_sentinel)  #550 (line in Coconut source)
                            if (_coconut_match_temp_105 is not _coconut_sentinel) and (_coconut_match_temp_106 is not _coconut_sentinel):  #550 (line in Coconut source)
                                _coconut_match_set_name_func = _coconut_match_temp_105  #550 (line in Coconut source)
                                _coconut_match_set_name_altered = _coconut_match_temp_106  #550 (line in Coconut source)
                                _coconut_case_match_check_2 = True  #550 (line in Coconut source)
                        if _coconut_case_match_check_2:  #550 (line in Coconut source)
                            if _coconut_match_set_name_func is not _coconut_sentinel:  #550 (line in Coconut source)
                                func = _coconut_match_set_name_func  #550 (line in Coconut source)
                            if _coconut_match_set_name_altered is not _coconut_sentinel:  #550 (line in Coconut source)
                                altered = _coconut_match_set_name_altered  #550 (line in Coconut source)




        if _coconut_case_match_check_2 is True:  #550 (line in Coconut source)
            return _coconut_tail_call_of(_best)(page, nl, cc, (_Item(i, flat, lambda a: [b for z in func(a) for b in alter(z)], altered), rest), out)  #551 (line in Coconut source)
    if _coconut_case_match_check_2 is False:  #554 (line in Coconut source)
        raise ValueError("layout: a document that cannot be flattened was laid out flat")  #555 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_best_item)  #524 (line in Coconut source)


def _choose(page: _coconut.typing.Optional[PageWidth], nl: int, cc: int, item: _Item, x: Doc, y: Doc, rest: T.Any) -> T.Any:  #558 (line in Coconut source)
# x flattened if it (and the rest of its line) fits, else y
    _coconut_where_flat_stack_0 = (_Item(item.indent, True, item.alter, x), rest)  #561 (line in Coconut source)


    return _coconut_where_flat_stack_0 if page is not None and _fits(page, _limit(page, nl), ((cc, _coconut_where_flat_stack_0), ())) else _push(item, y, rest)  #560 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_choose)  #558 (line in Coconut source)


@_coconut_tco  #560 (line in Coconut source)
def _fits(page: PageWidth, limit: float, states: T.Any) -> bool:  #564 (line in Coconut source)
    """
    Whether one of the states, (column, stack), reaches the end of its line
    (or of the document) by the column limit. A choice in break mode adds
    both of its alternatives, the flat one first.
    """  #569 (line in Coconut source)
    while True:  #564 (line in Coconut source)
        if not states:  #570 (line in Coconut source)
            return False  #571 (line in Coconut source)
        (cc, stack), others = states  #572 (line in Coconut source)
        if cc > limit:  #573 (line in Coconut source)
            try:  #574 (line in Coconut source)
                _coconut_tre_check_0 = _fits is _coconut_recursive_func_3  #574 (line in Coconut source)
            except _coconut.NameError:  #574 (line in Coconut source)
                _coconut_tre_check_0 = False  #574 (line in Coconut source)
            if _coconut_tre_check_0:  #574 (line in Coconut source)
                (page, limit, states,) = (page, limit, others,)  #574 (line in Coconut source)
                continue  #574 (line in Coconut source)
            else:  #574 (line in Coconut source)
                return _coconut_tail_call_of(_fits)(page, limit, others)  #574 (line in Coconut source)

        if not stack:  #575 (line in Coconut source)
            return True  #576 (line in Coconut source)
        top, rest = stack  #577 (line in Coconut source)
        if (isinstance)(top, _Undo):  #578 (line in Coconut source)
            try:  #579 (line in Coconut source)
                _coconut_tre_check_0 = _fits is _coconut_recursive_func_3  #579 (line in Coconut source)
            except _coconut.NameError:  #579 (line in Coconut source)
                _coconut_tre_check_0 = False  #579 (line in Coconut source)
            if _coconut_tre_check_0:  #579 (line in Coconut source)
                (page, limit, states,) = (page, limit, ((cc, rest), others),)  #579 (line in Coconut source)
                continue  #579 (line in Coconut source)
            else:  #579 (line in Coconut source)
                return _coconut_tail_call_of(_fits)(page, limit, ((cc, rest), others))  #579 (line in Coconut source)

        return _coconut_tail_call_of(_fits_item)(page, limit, cc, top, rest, others)  #580 (line in Coconut source)
        return None  #564 (line in Coconut source)


_coconut_recursive_func_3 = _fits  #564 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_fits)  #564 (line in Coconut source)


@_coconut_tco  #583 (line in Coconut source)
def _child(page: PageWidth, cc: int, item: _Item) -> T.Any:  #583 (line in Coconut source)
    _coconut_case_match_to_3 = item.doc  #583 (line in Coconut source)
    _coconut_case_match_check_3 = False  # type: _coconut.bool  #585 (line in Coconut source)
    if TYPE_CHECKING:  #585 (line in Coconut source)
        _coconut_case_match_to_3_orig = _coconut_case_match_to_3  #585 (line in Coconut source)
        default = _coconut_sentinel  #585 (line in Coconut source)
        flat_doc = _coconut_sentinel  #585 (line in Coconut source)
    _coconut_match_temp_107 = _FlatAlt  #585 (line in Coconut source)
    if (TYPE_CHECKING or _coconut.isinstance(_coconut_case_match_to_3, _coconut_match_temp_107)):  #585 (line in Coconut source)
        _coconut_match_temp_108 = _coconut.getattr(_coconut_match_temp_107, "_coconut_is_data", False) or not TYPE_CHECKING and _coconut.isinstance(_coconut_match_temp_107, _coconut.tuple) and _coconut.all(_coconut.getattr(_coconut_x, "_coconut_is_data", False) for _coconut_x in _coconut_match_temp_107)  #585 (line in Coconut source)
        _coconut_case_match_check_3 = True  #585 (line in Coconut source)
    if _coconut_case_match_check_3:  #585 (line in Coconut source)
        _coconut_case_match_check_3 = False  #585 (line in Coconut source)
        if not _coconut_case_match_check_3:  #585 (line in Coconut source)
            _coconut_match_set_name_default = _coconut_sentinel  #585 (line in Coconut source)
            _coconut_match_set_name_flat_doc = _coconut_sentinel  #585 (line in Coconut source)
            if _coconut_match_temp_108:  #585 (line in Coconut source)
                if TYPE_CHECKING:  #585 (line in Coconut source)
                    assert _coconut.isinstance(_coconut_case_match_to_3, _FlatAlt)  #585 (line in Coconut source)
                    _coconut_match_temp_109 = _coconut_case_match_to_3  #585 (line in Coconut source)
                else:  #585 (line in Coconut source)
                    _coconut_match_temp_109 = _coconut_tuple_getitem(_coconut_case_match_to_3, _coconut_all_fields)  #585 (line in Coconut source)
                if _coconut.len(_coconut_match_temp_109) >= 2:  #585 (line in Coconut source)
                    _coconut_match_set_name_default = _coconut_match_temp_109[0]  #585 (line in Coconut source)
                    _coconut_match_set_name_flat_doc = _coconut_match_temp_109[1]  #585 (line in Coconut source)
                    _coconut_match_temp_110 = (_coconut.len(_coconut_match_temp_109) <= 2 if _coconut.len(_coconut.getattr(_coconut_case_match_to_3, "__match_args__")) <= 2 else _coconut.len(_coconut_match_temp_109) <= _coconut.len(_coconut.getattr(_coconut_case_match_to_3, "__match_args__")) and _coconut.all(i in _coconut.getattr(_coconut_case_match_to_3, "_coconut_data_defaults", {}) and _coconut_match_temp_109[i] == _coconut.getattr(_coconut_case_match_to_3, "_coconut_data_defaults", {})[i] for i in _coconut.range(2, _coconut.len(_coconut.getattr(_coconut_case_match_to_3, "__match_args__"))))) if _coconut.hasattr(_coconut_case_match_to_3, "__match_args__") else _coconut.len(_coconut_match_temp_109) == 2  #585 (line in Coconut source)
                    if _coconut_match_temp_110:  #585 (line in Coconut source)
                        _coconut_case_match_check_3 = True  #585 (line in Coconut source)
            if _coconut_case_match_check_3:  #585 (line in Coconut source)
                if _coconut_match_set_name_default is not _coconut_sentinel:  #585 (line in Coconut source)
                    default = _coconut_match_set_name_default  #585 (line in Coconut source)
                if _coconut_match_set_name_flat_doc is not _coconut_sentinel:  #585 (line in Coconut source)
                    flat_doc = _coconut_match_set_name_flat_doc  #585 (line in Coconut source)

        if not _coconut_case_match_check_3 and not TYPE_CHECKING:  #585 (line in Coconut source)
            if not _coconut_match_temp_108:  #585 (line in Coconut source)
                _coconut_match_temp_111 = _coconut_self_match(_FlatAlt, _coconut_case_match_to_3)  #585 (line in Coconut source)
                _coconut_case_match_check_3 = True  #585 (line in Coconut source)
            if _coconut_case_match_check_3:  #585 (line in Coconut source)
                _coconut_case_match_check_3 = False  #585 (line in Coconut source)
                if not _coconut_case_match_check_3 and not TYPE_CHECKING:  #585 (line in Coconut source)
                    if _coconut_match_temp_111:  #585 (line in Coconut source)
                        raise _coconut.TypeError("too many positional args in class match (pattern requires 2; '_FlatAlt' only supports 1)")  #585 (line in Coconut source)
                        _coconut_case_match_check_3 = True  #585 (line in Coconut source)

                if not _coconut_case_match_check_3:  #585 (line in Coconut source)
                    _coconut_match_set_name_default = _coconut_sentinel  #585 (line in Coconut source)
                    _coconut_match_set_name_flat_doc = _coconut_sentinel  #585 (line in Coconut source)
                    if not _coconut_match_temp_111:  #585 (line in Coconut source)
                        _coconut_match_temp_112 = _coconut.getattr(_FlatAlt, '__match_args__', ())  # type: _coconut.typing.Any  #585 (line in Coconut source)
                        if _coconut_type(_coconut_match_temp_112) is not _coconut.tuple:  #585 (line in Coconut source)
                            raise _coconut.TypeError("_FlatAlt.__match_args__ must be a tuple")  #585 (line in Coconut source)
                        if _coconut.len(_coconut_match_temp_112) < 2:  #585 (line in Coconut source)
                            raise _coconut.TypeError("too many positional args in class match (pattern requires 2; '_FlatAlt' only supports %s)" % (_coconut.len(_coconut_match_temp_112),))  #585 (line in Coconut source)
                        _coconut_match_temp_113 = _coconut.getattr(_coconut_case_match_to_3, _coconut_match_temp_112[0], _coconut_sentinel)  #585 (line in Coconut source)
                        _coconut_match_temp_114 = _coconut.getattr(_coconut_case_match_to_3, _coconut_match_temp_112[1], _coconut_sentinel)  #585 (line in Coconut source)
                        if (_coconut_match_temp_113 is not _coconut_sentinel) and (_coconut_match_temp_114 is not _coconut_sentinel):  #585 (line in Coconut source)
                            _coconut_match_set_name_default = _coconut_match_temp_113  #585 (line in Coconut source)
                            _coconut_match_set_name_flat_doc = _coconut_match_temp_114  #585 (line in Coconut source)
                            _coconut_case_match_check_3 = True  #585 (line in Coconut source)
                    if _coconut_case_match_check_3:  #585 (line in Coconut source)
                        if _coconut_match_set_name_default is not _coconut_sentinel:  #585 (line in Coconut source)
                            default = _coconut_match_set_name_default  #585 (line in Coconut source)
                        if _coconut_match_set_name_flat_doc is not _coconut_sentinel:  #585 (line in Coconut source)
                            flat_doc = _coconut_match_set_name_flat_doc  #585 (line in Coconut source)




    if _coconut_case_match_check_3 is True:  #585 (line in Coconut source)
        return flat_doc if item.flat else default  #586 (line in Coconut source)
    if _coconut_case_match_check_3 is False:  #587 (line in Coconut source)
        if TYPE_CHECKING:  #587 (line in Coconut source)
            _coconut_case_match_to_3 = _coconut_case_match_to_3_orig  #587 (line in Coconut source)
            nested = _coconut_sentinel  #587 (line in Coconut source)
        _coconut_match_temp_115 = _Nest  #587 (line in Coconut source)
        if (TYPE_CHECKING or _coconut.isinstance(_coconut_case_match_to_3, _coconut_match_temp_115)):  #587 (line in Coconut source)
            _coconut_match_temp_116 = _coconut.getattr(_coconut_match_temp_115, "_coconut_is_data", False) or not TYPE_CHECKING and _coconut.isinstance(_coconut_match_temp_115, _coconut.tuple) and _coconut.all(_coconut.getattr(_coconut_x, "_coconut_is_data", False) for _coconut_x in _coconut_match_temp_115)  #587 (line in Coconut source)
            _coconut_case_match_check_3 = True  #587 (line in Coconut source)
        if _coconut_case_match_check_3:  #587 (line in Coconut source)
            _coconut_case_match_check_3 = False  #587 (line in Coconut source)
            if not _coconut_case_match_check_3:  #587 (line in Coconut source)
                _coconut_match_set_name_nested = _coconut_sentinel  #587 (line in Coconut source)
                if _coconut_match_temp_116:  #587 (line in Coconut source)
                    if TYPE_CHECKING:  #587 (line in Coconut source)
                        assert _coconut.isinstance(_coconut_case_match_to_3, _Nest)  #587 (line in Coconut source)
                        _coconut_match_temp_117 = _coconut_case_match_to_3  #587 (line in Coconut source)
                    else:  #587 (line in Coconut source)
                        _coconut_match_temp_117 = _coconut_tuple_getitem(_coconut_case_match_to_3, _coconut_all_fields)  #587 (line in Coconut source)
                    if _coconut.len(_coconut_match_temp_117) >= 2:  #587 (line in Coconut source)
                        _coconut_match_set_name_nested = _coconut_match_temp_117[1]  #587 (line in Coconut source)
                        _coconut_match_temp_118 = (_coconut.len(_coconut_match_temp_117) <= 2 if _coconut.len(_coconut.getattr(_coconut_case_match_to_3, "__match_args__")) <= 2 else _coconut.len(_coconut_match_temp_117) <= _coconut.len(_coconut.getattr(_coconut_case_match_to_3, "__match_args__")) and _coconut.all(i in _coconut.getattr(_coconut_case_match_to_3, "_coconut_data_defaults", {}) and _coconut_match_temp_117[i] == _coconut.getattr(_coconut_case_match_to_3, "_coconut_data_defaults", {})[i] for i in _coconut.range(2, _coconut.len(_coconut.getattr(_coconut_case_match_to_3, "__match_args__"))))) if _coconut.hasattr(_coconut_case_match_to_3, "__match_args__") else _coconut.len(_coconut_match_temp_117) == 2  #587 (line in Coconut source)
                        if _coconut_match_temp_118:  #587 (line in Coconut source)
                            _coconut_case_match_check_3 = True  #587 (line in Coconut source)
                if _coconut_case_match_check_3:  #587 (line in Coconut source)
                    if _coconut_match_set_name_nested is not _coconut_sentinel:  #587 (line in Coconut source)
                        nested = _coconut_match_set_name_nested  #587 (line in Coconut source)

            if not _coconut_case_match_check_3 and not TYPE_CHECKING:  #587 (line in Coconut source)
                if not _coconut_match_temp_116:  #587 (line in Coconut source)
                    _coconut_match_temp_119 = _coconut_self_match(_Nest, _coconut_case_match_to_3)  #587 (line in Coconut source)
                    _coconut_case_match_check_3 = True  #587 (line in Coconut source)
                if _coconut_case_match_check_3:  #587 (line in Coconut source)
                    _coconut_case_match_check_3 = False  #587 (line in Coconut source)
                    if not _coconut_case_match_check_3 and not TYPE_CHECKING:  #587 (line in Coconut source)
                        if _coconut_match_temp_119:  #587 (line in Coconut source)
                            raise _coconut.TypeError("too many positional args in class match (pattern requires 2; '_Nest' only supports 1)")  #587 (line in Coconut source)
                            _coconut_case_match_check_3 = True  #587 (line in Coconut source)

                    if not _coconut_case_match_check_3:  #587 (line in Coconut source)
                        _coconut_match_set_name_nested = _coconut_sentinel  #587 (line in Coconut source)
                        if not _coconut_match_temp_119:  #587 (line in Coconut source)
                            _coconut_match_temp_120 = _coconut.getattr(_Nest, '__match_args__', ())  # type: _coconut.typing.Any  #587 (line in Coconut source)
                            if _coconut_type(_coconut_match_temp_120) is not _coconut.tuple:  #587 (line in Coconut source)
                                raise _coconut.TypeError("_Nest.__match_args__ must be a tuple")  #587 (line in Coconut source)
                            if _coconut.len(_coconut_match_temp_120) < 2:  #587 (line in Coconut source)
                                raise _coconut.TypeError("too many positional args in class match (pattern requires 2; '_Nest' only supports %s)" % (_coconut.len(_coconut_match_temp_120),))  #587 (line in Coconut source)
                            _coconut_match_temp_121 = _coconut.getattr(_coconut_case_match_to_3, _coconut_match_temp_120[0], _coconut_sentinel)  #587 (line in Coconut source)
                            _coconut_match_temp_122 = _coconut.getattr(_coconut_case_match_to_3, _coconut_match_temp_120[1], _coconut_sentinel)  #587 (line in Coconut source)
                            if (_coconut_match_temp_121 is not _coconut_sentinel) and (_coconut_match_temp_122 is not _coconut_sentinel):  #587 (line in Coconut source)
                                _coconut_match_set_name_nested = _coconut_match_temp_122  #587 (line in Coconut source)
                                _coconut_case_match_check_3 = True  #587 (line in Coconut source)
                        if _coconut_case_match_check_3:  #587 (line in Coconut source)
                            if _coconut_match_set_name_nested is not _coconut_sentinel:  #587 (line in Coconut source)
                                nested = _coconut_match_set_name_nested  #587 (line in Coconut source)




        if _coconut_case_match_check_3 is True:  #587 (line in Coconut source)
            return nested  #588 (line in Coconut source)
    if _coconut_case_match_check_3 is False:  #589 (line in Coconut source)
        if TYPE_CHECKING:  #589 (line in Coconut source)
            _coconut_case_match_to_3 = _coconut_case_match_to_3_orig  #589 (line in Coconut source)
            at_column = _coconut_sentinel  #589 (line in Coconut source)
        _coconut_match_temp_123 = _Column  #589 (line in Coconut source)
        if (TYPE_CHECKING or _coconut.isinstance(_coconut_case_match_to_3, _coconut_match_temp_123)):  #589 (line in Coconut source)
            _coconut_match_temp_124 = _coconut.getattr(_coconut_match_temp_123, "_coconut_is_data", False) or not TYPE_CHECKING and _coconut.isinstance(_coconut_match_temp_123, _coconut.tuple) and _coconut.all(_coconut.getattr(_coconut_x, "_coconut_is_data", False) for _coconut_x in _coconut_match_temp_123)  #589 (line in Coconut source)
            _coconut_case_match_check_3 = True  #589 (line in Coconut source)
        if _coconut_case_match_check_3:  #589 (line in Coconut source)
            _coconut_case_match_check_3 = False  #589 (line in Coconut source)
            if not _coconut_case_match_check_3:  #589 (line in Coconut source)
                _coconut_match_set_name_at_column = _coconut_sentinel  #589 (line in Coconut source)
                if _coconut_match_temp_124:  #589 (line in Coconut source)
                    if TYPE_CHECKING:  #589 (line in Coconut source)
                        assert _coconut.isinstance(_coconut_case_match_to_3, _Column)  #589 (line in Coconut source)
                        _coconut_match_temp_125 = _coconut_case_match_to_3  #589 (line in Coconut source)
                    else:  #589 (line in Coconut source)
                        _coconut_match_temp_125 = _coconut_tuple_getitem(_coconut_case_match_to_3, _coconut_all_fields)  #589 (line in Coconut source)
                    if _coconut.len(_coconut_match_temp_125) >= 1:  #589 (line in Coconut source)
                        _coconut_match_set_name_at_column = _coconut_match_temp_125[0]  #589 (line in Coconut source)
                        _coconut_match_temp_126 = (_coconut.len(_coconut_match_temp_125) <= 1 if _coconut.len(_coconut.getattr(_coconut_case_match_to_3, "__match_args__")) <= 1 else _coconut.len(_coconut_match_temp_125) <= _coconut.len(_coconut.getattr(_coconut_case_match_to_3, "__match_args__")) and _coconut.all(i in _coconut.getattr(_coconut_case_match_to_3, "_coconut_data_defaults", {}) and _coconut_match_temp_125[i] == _coconut.getattr(_coconut_case_match_to_3, "_coconut_data_defaults", {})[i] for i in _coconut.range(1, _coconut.len(_coconut.getattr(_coconut_case_match_to_3, "__match_args__"))))) if _coconut.hasattr(_coconut_case_match_to_3, "__match_args__") else _coconut.len(_coconut_match_temp_125) == 1  #589 (line in Coconut source)
                        if _coconut_match_temp_126:  #589 (line in Coconut source)
                            _coconut_case_match_check_3 = True  #589 (line in Coconut source)
                if _coconut_case_match_check_3:  #589 (line in Coconut source)
                    if _coconut_match_set_name_at_column is not _coconut_sentinel:  #589 (line in Coconut source)
                        at_column = _coconut_match_set_name_at_column  #589 (line in Coconut source)

            if not _coconut_case_match_check_3 and not TYPE_CHECKING:  #589 (line in Coconut source)
                if not _coconut_match_temp_124:  #589 (line in Coconut source)
                    _coconut_match_temp_127 = _coconut_self_match(_Column, _coconut_case_match_to_3)  #589 (line in Coconut source)
                    _coconut_case_match_check_3 = True  #589 (line in Coconut source)
                if _coconut_case_match_check_3:  #589 (line in Coconut source)
                    _coconut_case_match_check_3 = False  #589 (line in Coconut source)
                    if not _coconut_case_match_check_3 and not TYPE_CHECKING:  #589 (line in Coconut source)
                        _coconut_match_set_name_at_column = _coconut_sentinel  #589 (line in Coconut source)
                        if _coconut_match_temp_127:  #589 (line in Coconut source)
                            _coconut_match_set_name_at_column = _coconut_case_match_to_3  #589 (line in Coconut source)
                            _coconut_case_match_check_3 = True  #589 (line in Coconut source)
                        if _coconut_case_match_check_3:  #589 (line in Coconut source)
                            if _coconut_match_set_name_at_column is not _coconut_sentinel:  #589 (line in Coconut source)
                                at_column = _coconut_match_set_name_at_column  #589 (line in Coconut source)

                    if not _coconut_case_match_check_3:  #589 (line in Coconut source)
                        _coconut_match_set_name_at_column = _coconut_sentinel  #589 (line in Coconut source)
                        if not _coconut_match_temp_127:  #589 (line in Coconut source)
                            _coconut_match_temp_128 = _coconut.getattr(_Column, '__match_args__', ())  # type: _coconut.typing.Any  #589 (line in Coconut source)
                            if _coconut_type(_coconut_match_temp_128) is not _coconut.tuple:  #589 (line in Coconut source)
                                raise _coconut.TypeError("_Column.__match_args__ must be a tuple")  #589 (line in Coconut source)
                            if _coconut.len(_coconut_match_temp_128) < 1:  #589 (line in Coconut source)
                                raise _coconut.TypeError("too many positional args in class match (pattern requires 1; '_Column' only supports %s)" % (_coconut.len(_coconut_match_temp_128),))  #589 (line in Coconut source)
                            _coconut_match_temp_129 = _coconut.getattr(_coconut_case_match_to_3, _coconut_match_temp_128[0], _coconut_sentinel)  #589 (line in Coconut source)
                            if _coconut_match_temp_129 is not _coconut_sentinel:  #589 (line in Coconut source)
                                _coconut_match_set_name_at_column = _coconut_match_temp_129  #589 (line in Coconut source)
                                _coconut_case_match_check_3 = True  #589 (line in Coconut source)
                        if _coconut_case_match_check_3:  #589 (line in Coconut source)
                            if _coconut_match_set_name_at_column is not _coconut_sentinel:  #589 (line in Coconut source)
                                at_column = _coconut_match_set_name_at_column  #589 (line in Coconut source)




        if _coconut_case_match_check_3 is True:  #589 (line in Coconut source)
            return _coconut_tail_call_of(at_column)(cc)  #590 (line in Coconut source)
    if _coconut_case_match_check_3 is False:  #591 (line in Coconut source)
        if TYPE_CHECKING:  #591 (line in Coconut source)
            _coconut_case_match_to_3 = _coconut_case_match_to_3_orig  #591 (line in Coconut source)
            at_nesting = _coconut_sentinel  #591 (line in Coconut source)
        _coconut_match_temp_130 = _Nesting  #591 (line in Coconut source)
        if (TYPE_CHECKING or _coconut.isinstance(_coconut_case_match_to_3, _coconut_match_temp_130)):  #591 (line in Coconut source)
            _coconut_match_temp_131 = _coconut.getattr(_coconut_match_temp_130, "_coconut_is_data", False) or not TYPE_CHECKING and _coconut.isinstance(_coconut_match_temp_130, _coconut.tuple) and _coconut.all(_coconut.getattr(_coconut_x, "_coconut_is_data", False) for _coconut_x in _coconut_match_temp_130)  #591 (line in Coconut source)
            _coconut_case_match_check_3 = True  #591 (line in Coconut source)
        if _coconut_case_match_check_3:  #591 (line in Coconut source)
            _coconut_case_match_check_3 = False  #591 (line in Coconut source)
            if not _coconut_case_match_check_3:  #591 (line in Coconut source)
                _coconut_match_set_name_at_nesting = _coconut_sentinel  #591 (line in Coconut source)
                if _coconut_match_temp_131:  #591 (line in Coconut source)
                    if TYPE_CHECKING:  #591 (line in Coconut source)
                        assert _coconut.isinstance(_coconut_case_match_to_3, _Nesting)  #591 (line in Coconut source)
                        _coconut_match_temp_132 = _coconut_case_match_to_3  #591 (line in Coconut source)
                    else:  #591 (line in Coconut source)
                        _coconut_match_temp_132 = _coconut_tuple_getitem(_coconut_case_match_to_3, _coconut_all_fields)  #591 (line in Coconut source)
                    if _coconut.len(_coconut_match_temp_132) >= 1:  #591 (line in Coconut source)
                        _coconut_match_set_name_at_nesting = _coconut_match_temp_132[0]  #591 (line in Coconut source)
                        _coconut_match_temp_133 = (_coconut.len(_coconut_match_temp_132) <= 1 if _coconut.len(_coconut.getattr(_coconut_case_match_to_3, "__match_args__")) <= 1 else _coconut.len(_coconut_match_temp_132) <= _coconut.len(_coconut.getattr(_coconut_case_match_to_3, "__match_args__")) and _coconut.all(i in _coconut.getattr(_coconut_case_match_to_3, "_coconut_data_defaults", {}) and _coconut_match_temp_132[i] == _coconut.getattr(_coconut_case_match_to_3, "_coconut_data_defaults", {})[i] for i in _coconut.range(1, _coconut.len(_coconut.getattr(_coconut_case_match_to_3, "__match_args__"))))) if _coconut.hasattr(_coconut_case_match_to_3, "__match_args__") else _coconut.len(_coconut_match_temp_132) == 1  #591 (line in Coconut source)
                        if _coconut_match_temp_133:  #591 (line in Coconut source)
                            _coconut_case_match_check_3 = True  #591 (line in Coconut source)
                if _coconut_case_match_check_3:  #591 (line in Coconut source)
                    if _coconut_match_set_name_at_nesting is not _coconut_sentinel:  #591 (line in Coconut source)
                        at_nesting = _coconut_match_set_name_at_nesting  #591 (line in Coconut source)

            if not _coconut_case_match_check_3 and not TYPE_CHECKING:  #591 (line in Coconut source)
                if not _coconut_match_temp_131:  #591 (line in Coconut source)
                    _coconut_match_temp_134 = _coconut_self_match(_Nesting, _coconut_case_match_to_3)  #591 (line in Coconut source)
                    _coconut_case_match_check_3 = True  #591 (line in Coconut source)
                if _coconut_case_match_check_3:  #591 (line in Coconut source)
                    _coconut_case_match_check_3 = False  #591 (line in Coconut source)
                    if not _coconut_case_match_check_3 and not TYPE_CHECKING:  #591 (line in Coconut source)
                        _coconut_match_set_name_at_nesting = _coconut_sentinel  #591 (line in Coconut source)
                        if _coconut_match_temp_134:  #591 (line in Coconut source)
                            _coconut_match_set_name_at_nesting = _coconut_case_match_to_3  #591 (line in Coconut source)
                            _coconut_case_match_check_3 = True  #591 (line in Coconut source)
                        if _coconut_case_match_check_3:  #591 (line in Coconut source)
                            if _coconut_match_set_name_at_nesting is not _coconut_sentinel:  #591 (line in Coconut source)
                                at_nesting = _coconut_match_set_name_at_nesting  #591 (line in Coconut source)

                    if not _coconut_case_match_check_3:  #591 (line in Coconut source)
                        _coconut_match_set_name_at_nesting = _coconut_sentinel  #591 (line in Coconut source)
                        if not _coconut_match_temp_134:  #591 (line in Coconut source)
                            _coconut_match_temp_135 = _coconut.getattr(_Nesting, '__match_args__', ())  # type: _coconut.typing.Any  #591 (line in Coconut source)
                            if _coconut_type(_coconut_match_temp_135) is not _coconut.tuple:  #591 (line in Coconut source)
                                raise _coconut.TypeError("_Nesting.__match_args__ must be a tuple")  #591 (line in Coconut source)
                            if _coconut.len(_coconut_match_temp_135) < 1:  #591 (line in Coconut source)
                                raise _coconut.TypeError("too many positional args in class match (pattern requires 1; '_Nesting' only supports %s)" % (_coconut.len(_coconut_match_temp_135),))  #591 (line in Coconut source)
                            _coconut_match_temp_136 = _coconut.getattr(_coconut_case_match_to_3, _coconut_match_temp_135[0], _coconut_sentinel)  #591 (line in Coconut source)
                            if _coconut_match_temp_136 is not _coconut_sentinel:  #591 (line in Coconut source)
                                _coconut_match_set_name_at_nesting = _coconut_match_temp_136  #591 (line in Coconut source)
                                _coconut_case_match_check_3 = True  #591 (line in Coconut source)
                        if _coconut_case_match_check_3:  #591 (line in Coconut source)
                            if _coconut_match_set_name_at_nesting is not _coconut_sentinel:  #591 (line in Coconut source)
                                at_nesting = _coconut_match_set_name_at_nesting  #591 (line in Coconut source)




        if _coconut_case_match_check_3 is True:  #591 (line in Coconut source)
            return _coconut_tail_call_of(at_nesting)(item.indent)  #592 (line in Coconut source)
    if _coconut_case_match_check_3 is False:  #593 (line in Coconut source)
        if TYPE_CHECKING:  #593 (line in Coconut source)
            _coconut_case_match_to_3 = _coconut_case_match_to_3_orig  #593 (line in Coconut source)
            at_width = _coconut_sentinel  #593 (line in Coconut source)
        _coconut_match_temp_137 = _WithPageWidth  #593 (line in Coconut source)
        if (TYPE_CHECKING or _coconut.isinstance(_coconut_case_match_to_3, _coconut_match_temp_137)):  #593 (line in Coconut source)
            _coconut_match_temp_138 = _coconut.getattr(_coconut_match_temp_137, "_coconut_is_data", False) or not TYPE_CHECKING and _coconut.isinstance(_coconut_match_temp_137, _coconut.tuple) and _coconut.all(_coconut.getattr(_coconut_x, "_coconut_is_data", False) for _coconut_x in _coconut_match_temp_137)  #593 (line in Coconut source)
            _coconut_case_match_check_3 = True  #593 (line in Coconut source)
        if _coconut_case_match_check_3:  #593 (line in Coconut source)
            _coconut_case_match_check_3 = False  #593 (line in Coconut source)
            if not _coconut_case_match_check_3:  #593 (line in Coconut source)
                _coconut_match_set_name_at_width = _coconut_sentinel  #593 (line in Coconut source)
                if _coconut_match_temp_138:  #593 (line in Coconut source)
                    if TYPE_CHECKING:  #593 (line in Coconut source)
                        assert _coconut.isinstance(_coconut_case_match_to_3, _WithPageWidth)  #593 (line in Coconut source)
                        _coconut_match_temp_139 = _coconut_case_match_to_3  #593 (line in Coconut source)
                    else:  #593 (line in Coconut source)
                        _coconut_match_temp_139 = _coconut_tuple_getitem(_coconut_case_match_to_3, _coconut_all_fields)  #593 (line in Coconut source)
                    if _coconut.len(_coconut_match_temp_139) >= 1:  #593 (line in Coconut source)
                        _coconut_match_set_name_at_width = _coconut_match_temp_139[0]  #593 (line in Coconut source)
                        _coconut_match_temp_140 = (_coconut.len(_coconut_match_temp_139) <= 1 if _coconut.len(_coconut.getattr(_coconut_case_match_to_3, "__match_args__")) <= 1 else _coconut.len(_coconut_match_temp_139) <= _coconut.len(_coconut.getattr(_coconut_case_match_to_3, "__match_args__")) and _coconut.all(i in _coconut.getattr(_coconut_case_match_to_3, "_coconut_data_defaults", {}) and _coconut_match_temp_139[i] == _coconut.getattr(_coconut_case_match_to_3, "_coconut_data_defaults", {})[i] for i in _coconut.range(1, _coconut.len(_coconut.getattr(_coconut_case_match_to_3, "__match_args__"))))) if _coconut.hasattr(_coconut_case_match_to_3, "__match_args__") else _coconut.len(_coconut_match_temp_139) == 1  #593 (line in Coconut source)
                        if _coconut_match_temp_140:  #593 (line in Coconut source)
                            _coconut_case_match_check_3 = True  #593 (line in Coconut source)
                if _coconut_case_match_check_3:  #593 (line in Coconut source)
                    if _coconut_match_set_name_at_width is not _coconut_sentinel:  #593 (line in Coconut source)
                        at_width = _coconut_match_set_name_at_width  #593 (line in Coconut source)

            if not _coconut_case_match_check_3 and not TYPE_CHECKING:  #593 (line in Coconut source)
                if not _coconut_match_temp_138:  #593 (line in Coconut source)
                    _coconut_match_temp_141 = _coconut_self_match(_WithPageWidth, _coconut_case_match_to_3)  #593 (line in Coconut source)
                    _coconut_case_match_check_3 = True  #593 (line in Coconut source)
                if _coconut_case_match_check_3:  #593 (line in Coconut source)
                    _coconut_case_match_check_3 = False  #593 (line in Coconut source)
                    if not _coconut_case_match_check_3 and not TYPE_CHECKING:  #593 (line in Coconut source)
                        _coconut_match_set_name_at_width = _coconut_sentinel  #593 (line in Coconut source)
                        if _coconut_match_temp_141:  #593 (line in Coconut source)
                            _coconut_match_set_name_at_width = _coconut_case_match_to_3  #593 (line in Coconut source)
                            _coconut_case_match_check_3 = True  #593 (line in Coconut source)
                        if _coconut_case_match_check_3:  #593 (line in Coconut source)
                            if _coconut_match_set_name_at_width is not _coconut_sentinel:  #593 (line in Coconut source)
                                at_width = _coconut_match_set_name_at_width  #593 (line in Coconut source)

                    if not _coconut_case_match_check_3:  #593 (line in Coconut source)
                        _coconut_match_set_name_at_width = _coconut_sentinel  #593 (line in Coconut source)
                        if not _coconut_match_temp_141:  #593 (line in Coconut source)
                            _coconut_match_temp_142 = _coconut.getattr(_WithPageWidth, '__match_args__', ())  # type: _coconut.typing.Any  #593 (line in Coconut source)
                            if _coconut_type(_coconut_match_temp_142) is not _coconut.tuple:  #593 (line in Coconut source)
                                raise _coconut.TypeError("_WithPageWidth.__match_args__ must be a tuple")  #593 (line in Coconut source)
                            if _coconut.len(_coconut_match_temp_142) < 1:  #593 (line in Coconut source)
                                raise _coconut.TypeError("too many positional args in class match (pattern requires 1; '_WithPageWidth' only supports %s)" % (_coconut.len(_coconut_match_temp_142),))  #593 (line in Coconut source)
                            _coconut_match_temp_143 = _coconut.getattr(_coconut_case_match_to_3, _coconut_match_temp_142[0], _coconut_sentinel)  #593 (line in Coconut source)
                            if _coconut_match_temp_143 is not _coconut_sentinel:  #593 (line in Coconut source)
                                _coconut_match_set_name_at_width = _coconut_match_temp_143  #593 (line in Coconut source)
                                _coconut_case_match_check_3 = True  #593 (line in Coconut source)
                        if _coconut_case_match_check_3:  #593 (line in Coconut source)
                            if _coconut_match_set_name_at_width is not _coconut_sentinel:  #593 (line in Coconut source)
                                at_width = _coconut_match_set_name_at_width  #593 (line in Coconut source)




        if _coconut_case_match_check_3 is True:  #593 (line in Coconut source)
            return _coconut_tail_call_of(at_width)(page)  #594 (line in Coconut source)
    if _coconut_case_match_check_3 is False:  #595 (line in Coconut source)
        if TYPE_CHECKING:  #595 (line in Coconut source)
            _coconut_case_match_to_3 = _coconut_case_match_to_3_orig  #595 (line in Coconut source)
            annotated = _coconut_sentinel  #595 (line in Coconut source)
        _coconut_match_temp_144 = _Annotated  #595 (line in Coconut source)
        if (TYPE_CHECKING or _coconut.isinstance(_coconut_case_match_to_3, _coconut_match_temp_144)):  #595 (line in Coconut source)
            _coconut_match_temp_145 = _coconut.getattr(_coconut_match_temp_144, "_coconut_is_data", False) or not TYPE_CHECKING and _coconut.isinstance(_coconut_match_temp_144, _coconut.tuple) and _coconut.all(_coconut.getattr(_coconut_x, "_coconut_is_data", False) for _coconut_x in _coconut_match_temp_144)  #595 (line in Coconut source)
            _coconut_case_match_check_3 = True  #595 (line in Coconut source)
        if _coconut_case_match_check_3:  #595 (line in Coconut source)
            _coconut_case_match_check_3 = False  #595 (line in Coconut source)
            if not _coconut_case_match_check_3:  #595 (line in Coconut source)
                _coconut_match_set_name_annotated = _coconut_sentinel  #595 (line in Coconut source)
                if _coconut_match_temp_145:  #595 (line in Coconut source)
                    if TYPE_CHECKING:  #595 (line in Coconut source)
                        assert _coconut.isinstance(_coconut_case_match_to_3, _Annotated)  #595 (line in Coconut source)
                        _coconut_match_temp_146 = _coconut_case_match_to_3  #595 (line in Coconut source)
                    else:  #595 (line in Coconut source)
                        _coconut_match_temp_146 = _coconut_tuple_getitem(_coconut_case_match_to_3, _coconut_all_fields)  #595 (line in Coconut source)
                    if _coconut.len(_coconut_match_temp_146) >= 2:  #595 (line in Coconut source)
                        _coconut_match_set_name_annotated = _coconut_match_temp_146[1]  #595 (line in Coconut source)
                        _coconut_match_temp_147 = (_coconut.len(_coconut_match_temp_146) <= 2 if _coconut.len(_coconut.getattr(_coconut_case_match_to_3, "__match_args__")) <= 2 else _coconut.len(_coconut_match_temp_146) <= _coconut.len(_coconut.getattr(_coconut_case_match_to_3, "__match_args__")) and _coconut.all(i in _coconut.getattr(_coconut_case_match_to_3, "_coconut_data_defaults", {}) and _coconut_match_temp_146[i] == _coconut.getattr(_coconut_case_match_to_3, "_coconut_data_defaults", {})[i] for i in _coconut.range(2, _coconut.len(_coconut.getattr(_coconut_case_match_to_3, "__match_args__"))))) if _coconut.hasattr(_coconut_case_match_to_3, "__match_args__") else _coconut.len(_coconut_match_temp_146) == 2  #595 (line in Coconut source)
                        if _coconut_match_temp_147:  #595 (line in Coconut source)
                            _coconut_case_match_check_3 = True  #595 (line in Coconut source)
                if _coconut_case_match_check_3:  #595 (line in Coconut source)
                    if _coconut_match_set_name_annotated is not _coconut_sentinel:  #595 (line in Coconut source)
                        annotated = _coconut_match_set_name_annotated  #595 (line in Coconut source)

            if not _coconut_case_match_check_3 and not TYPE_CHECKING:  #595 (line in Coconut source)
                if not _coconut_match_temp_145:  #595 (line in Coconut source)
                    _coconut_match_temp_148 = _coconut_self_match(_Annotated, _coconut_case_match_to_3)  #595 (line in Coconut source)
                    _coconut_case_match_check_3 = True  #595 (line in Coconut source)
                if _coconut_case_match_check_3:  #595 (line in Coconut source)
                    _coconut_case_match_check_3 = False  #595 (line in Coconut source)
                    if not _coconut_case_match_check_3 and not TYPE_CHECKING:  #595 (line in Coconut source)
                        if _coconut_match_temp_148:  #595 (line in Coconut source)
                            raise _coconut.TypeError("too many positional args in class match (pattern requires 2; '_Annotated' only supports 1)")  #595 (line in Coconut source)
                            _coconut_case_match_check_3 = True  #595 (line in Coconut source)

                    if not _coconut_case_match_check_3:  #595 (line in Coconut source)
                        _coconut_match_set_name_annotated = _coconut_sentinel  #595 (line in Coconut source)
                        if not _coconut_match_temp_148:  #595 (line in Coconut source)
                            _coconut_match_temp_149 = _coconut.getattr(_Annotated, '__match_args__', ())  # type: _coconut.typing.Any  #595 (line in Coconut source)
                            if _coconut_type(_coconut_match_temp_149) is not _coconut.tuple:  #595 (line in Coconut source)
                                raise _coconut.TypeError("_Annotated.__match_args__ must be a tuple")  #595 (line in Coconut source)
                            if _coconut.len(_coconut_match_temp_149) < 2:  #595 (line in Coconut source)
                                raise _coconut.TypeError("too many positional args in class match (pattern requires 2; '_Annotated' only supports %s)" % (_coconut.len(_coconut_match_temp_149),))  #595 (line in Coconut source)
                            _coconut_match_temp_150 = _coconut.getattr(_coconut_case_match_to_3, _coconut_match_temp_149[0], _coconut_sentinel)  #595 (line in Coconut source)
                            _coconut_match_temp_151 = _coconut.getattr(_coconut_case_match_to_3, _coconut_match_temp_149[1], _coconut_sentinel)  #595 (line in Coconut source)
                            if (_coconut_match_temp_150 is not _coconut_sentinel) and (_coconut_match_temp_151 is not _coconut_sentinel):  #595 (line in Coconut source)
                                _coconut_match_set_name_annotated = _coconut_match_temp_151  #595 (line in Coconut source)
                                _coconut_case_match_check_3 = True  #595 (line in Coconut source)
                        if _coconut_case_match_check_3:  #595 (line in Coconut source)
                            if _coconut_match_set_name_annotated is not _coconut_sentinel:  #595 (line in Coconut source)
                                annotated = _coconut_match_set_name_annotated  #595 (line in Coconut source)




        if _coconut_case_match_check_3 is True:  #595 (line in Coconut source)
            return annotated  #596 (line in Coconut source)
    if _coconut_case_match_check_3 is False:  #597 (line in Coconut source)
        if TYPE_CHECKING:  #597 (line in Coconut source)
            _coconut_case_match_to_3 = _coconut_case_match_to_3_orig  #597 (line in Coconut source)
            altered = _coconut_sentinel  #597 (line in Coconut source)
        _coconut_match_temp_152 = _Alter  #597 (line in Coconut source)
        if (TYPE_CHECKING or _coconut.isinstance(_coconut_case_match_to_3, _coconut_match_temp_152)):  #597 (line in Coconut source)
            _coconut_match_temp_153 = _coconut.getattr(_coconut_match_temp_152, "_coconut_is_data", False) or not TYPE_CHECKING and _coconut.isinstance(_coconut_match_temp_152, _coconut.tuple) and _coconut.all(_coconut.getattr(_coconut_x, "_coconut_is_data", False) for _coconut_x in _coconut_match_temp_152)  #597 (line in Coconut source)
            _coconut_case_match_check_3 = True  #597 (line in Coconut source)
        if _coconut_case_match_check_3:  #597 (line in Coconut source)
            _coconut_case_match_check_3 = False  #597 (line in Coconut source)
            if not _coconut_case_match_check_3:  #597 (line in Coconut source)
                _coconut_match_set_name_altered = _coconut_sentinel  #597 (line in Coconut source)
                if _coconut_match_temp_153:  #597 (line in Coconut source)
                    if TYPE_CHECKING:  #597 (line in Coconut source)
                        assert _coconut.isinstance(_coconut_case_match_to_3, _Alter)  #597 (line in Coconut source)
                        _coconut_match_temp_154 = _coconut_case_match_to_3  #597 (line in Coconut source)
                    else:  #597 (line in Coconut source)
                        _coconut_match_temp_154 = _coconut_tuple_getitem(_coconut_case_match_to_3, _coconut_all_fields)  #597 (line in Coconut source)
                    if _coconut.len(_coconut_match_temp_154) >= 2:  #597 (line in Coconut source)
                        _coconut_match_set_name_altered = _coconut_match_temp_154[1]  #597 (line in Coconut source)
                        _coconut_match_temp_155 = (_coconut.len(_coconut_match_temp_154) <= 2 if _coconut.len(_coconut.getattr(_coconut_case_match_to_3, "__match_args__")) <= 2 else _coconut.len(_coconut_match_temp_154) <= _coconut.len(_coconut.getattr(_coconut_case_match_to_3, "__match_args__")) and _coconut.all(i in _coconut.getattr(_coconut_case_match_to_3, "_coconut_data_defaults", {}) and _coconut_match_temp_154[i] == _coconut.getattr(_coconut_case_match_to_3, "_coconut_data_defaults", {})[i] for i in _coconut.range(2, _coconut.len(_coconut.getattr(_coconut_case_match_to_3, "__match_args__"))))) if _coconut.hasattr(_coconut_case_match_to_3, "__match_args__") else _coconut.len(_coconut_match_temp_154) == 2  #597 (line in Coconut source)
                        if _coconut_match_temp_155:  #597 (line in Coconut source)
                            _coconut_case_match_check_3 = True  #597 (line in Coconut source)
                if _coconut_case_match_check_3:  #597 (line in Coconut source)
                    if _coconut_match_set_name_altered is not _coconut_sentinel:  #597 (line in Coconut source)
                        altered = _coconut_match_set_name_altered  #597 (line in Coconut source)

            if not _coconut_case_match_check_3 and not TYPE_CHECKING:  #597 (line in Coconut source)
                if not _coconut_match_temp_153:  #597 (line in Coconut source)
                    _coconut_match_temp_156 = _coconut_self_match(_Alter, _coconut_case_match_to_3)  #597 (line in Coconut source)
                    _coconut_case_match_check_3 = True  #597 (line in Coconut source)
                if _coconut_case_match_check_3:  #597 (line in Coconut source)
                    _coconut_case_match_check_3 = False  #597 (line in Coconut source)
                    if not _coconut_case_match_check_3 and not TYPE_CHECKING:  #597 (line in Coconut source)
                        if _coconut_match_temp_156:  #597 (line in Coconut source)
                            raise _coconut.TypeError("too many positional args in class match (pattern requires 2; '_Alter' only supports 1)")  #597 (line in Coconut source)
                            _coconut_case_match_check_3 = True  #597 (line in Coconut source)

                    if not _coconut_case_match_check_3:  #597 (line in Coconut source)
                        _coconut_match_set_name_altered = _coconut_sentinel  #597 (line in Coconut source)
                        if not _coconut_match_temp_156:  #597 (line in Coconut source)
                            _coconut_match_temp_157 = _coconut.getattr(_Alter, '__match_args__', ())  # type: _coconut.typing.Any  #597 (line in Coconut source)
                            if _coconut_type(_coconut_match_temp_157) is not _coconut.tuple:  #597 (line in Coconut source)
                                raise _coconut.TypeError("_Alter.__match_args__ must be a tuple")  #597 (line in Coconut source)
                            if _coconut.len(_coconut_match_temp_157) < 2:  #597 (line in Coconut source)
                                raise _coconut.TypeError("too many positional args in class match (pattern requires 2; '_Alter' only supports %s)" % (_coconut.len(_coconut_match_temp_157),))  #597 (line in Coconut source)
                            _coconut_match_temp_158 = _coconut.getattr(_coconut_case_match_to_3, _coconut_match_temp_157[0], _coconut_sentinel)  #597 (line in Coconut source)
                            _coconut_match_temp_159 = _coconut.getattr(_coconut_case_match_to_3, _coconut_match_temp_157[1], _coconut_sentinel)  #597 (line in Coconut source)
                            if (_coconut_match_temp_158 is not _coconut_sentinel) and (_coconut_match_temp_159 is not _coconut_sentinel):  #597 (line in Coconut source)
                                _coconut_match_set_name_altered = _coconut_match_temp_159  #597 (line in Coconut source)
                                _coconut_case_match_check_3 = True  #597 (line in Coconut source)
                        if _coconut_case_match_check_3:  #597 (line in Coconut source)
                            if _coconut_match_set_name_altered is not _coconut_sentinel:  #597 (line in Coconut source)
                                altered = _coconut_match_set_name_altered  #597 (line in Coconut source)




        if _coconut_case_match_check_3 is True:  #597 (line in Coconut source)
            return altered  #598 (line in Coconut source)
    return None  #600 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_child)  #583 (line in Coconut source)


@_coconut_tco  #603 (line in Coconut source)
def _fits_item(page: PageWidth, limit: float, cc: int, item: _Item, rest: T.Any, others: T.Any) -> bool:  #603 (line in Coconut source)
    i, flat, _, doc = item  #604 (line in Coconut source)
    next_doc: T.Any = _child(page, cc, item)  #605 (line in Coconut source)
    _coconut_case_match_to_4 = doc  #606 (line in Coconut source)
    _coconut_case_match_check_4 = False  # type: _coconut.bool  #607 (line in Coconut source)
    if TYPE_CHECKING:  #607 (line in Coconut source)
        _coconut_case_match_to_4_orig = _coconut_case_match_to_4  #607 (line in Coconut source)
        t = _coconut_sentinel  #607 (line in Coconut source)
    _coconut_match_temp_160 = _Text  #607 (line in Coconut source)
    if (TYPE_CHECKING or _coconut.isinstance(_coconut_case_match_to_4, _coconut_match_temp_160)):  #607 (line in Coconut source)
        _coconut_match_temp_161 = _coconut.getattr(_coconut_match_temp_160, "_coconut_is_data", False) or not TYPE_CHECKING and _coconut.isinstance(_coconut_match_temp_160, _coconut.tuple) and _coconut.all(_coconut.getattr(_coconut_x, "_coconut_is_data", False) for _coconut_x in _coconut_match_temp_160)  #607 (line in Coconut source)
        _coconut_case_match_check_4 = True  #607 (line in Coconut source)
    if _coconut_case_match_check_4:  #607 (line in Coconut source)
        _coconut_case_match_check_4 = False  #607 (line in Coconut source)
        if not _coconut_case_match_check_4:  #607 (line in Coconut source)
            _coconut_match_set_name_t = _coconut_sentinel  #607 (line in Coconut source)
            if _coconut_match_temp_161:  #607 (line in Coconut source)
                if TYPE_CHECKING:  #607 (line in Coconut source)
                    assert _coconut.isinstance(_coconut_case_match_to_4, _Text)  #607 (line in Coconut source)
                    _coconut_match_temp_162 = _coconut_case_match_to_4  #607 (line in Coconut source)
                else:  #607 (line in Coconut source)
                    _coconut_match_temp_162 = _coconut_tuple_getitem(_coconut_case_match_to_4, _coconut_all_fields)  #607 (line in Coconut source)
                if _coconut.len(_coconut_match_temp_162) >= 1:  #607 (line in Coconut source)
                    _coconut_match_set_name_t = _coconut_match_temp_162[0]  #607 (line in Coconut source)
                    _coconut_match_temp_163 = (_coconut.len(_coconut_match_temp_162) <= 1 if _coconut.len(_coconut.getattr(_coconut_case_match_to_4, "__match_args__")) <= 1 else _coconut.len(_coconut_match_temp_162) <= _coconut.len(_coconut.getattr(_coconut_case_match_to_4, "__match_args__")) and _coconut.all(i in _coconut.getattr(_coconut_case_match_to_4, "_coconut_data_defaults", {}) and _coconut_match_temp_162[i] == _coconut.getattr(_coconut_case_match_to_4, "_coconut_data_defaults", {})[i] for i in _coconut.range(1, _coconut.len(_coconut.getattr(_coconut_case_match_to_4, "__match_args__"))))) if _coconut.hasattr(_coconut_case_match_to_4, "__match_args__") else _coconut.len(_coconut_match_temp_162) == 1  #607 (line in Coconut source)
                    if _coconut_match_temp_163:  #607 (line in Coconut source)
                        _coconut_case_match_check_4 = True  #607 (line in Coconut source)
            if _coconut_case_match_check_4:  #607 (line in Coconut source)
                if _coconut_match_set_name_t is not _coconut_sentinel:  #607 (line in Coconut source)
                    t = _coconut_match_set_name_t  #607 (line in Coconut source)

        if not _coconut_case_match_check_4 and not TYPE_CHECKING:  #607 (line in Coconut source)
            if not _coconut_match_temp_161:  #607 (line in Coconut source)
                _coconut_match_temp_164 = _coconut_self_match(_Text, _coconut_case_match_to_4)  #607 (line in Coconut source)
                _coconut_case_match_check_4 = True  #607 (line in Coconut source)
            if _coconut_case_match_check_4:  #607 (line in Coconut source)
                _coconut_case_match_check_4 = False  #607 (line in Coconut source)
                if not _coconut_case_match_check_4 and not TYPE_CHECKING:  #607 (line in Coconut source)
                    _coconut_match_set_name_t = _coconut_sentinel  #607 (line in Coconut source)
                    if _coconut_match_temp_164:  #607 (line in Coconut source)
                        _coconut_match_set_name_t = _coconut_case_match_to_4  #607 (line in Coconut source)
                        _coconut_case_match_check_4 = True  #607 (line in Coconut source)
                    if _coconut_case_match_check_4:  #607 (line in Coconut source)
                        if _coconut_match_set_name_t is not _coconut_sentinel:  #607 (line in Coconut source)
                            t = _coconut_match_set_name_t  #607 (line in Coconut source)

                if not _coconut_case_match_check_4:  #607 (line in Coconut source)
                    _coconut_match_set_name_t = _coconut_sentinel  #607 (line in Coconut source)
                    if not _coconut_match_temp_164:  #607 (line in Coconut source)
                        _coconut_match_temp_165 = _coconut.getattr(_Text, '__match_args__', ())  # type: _coconut.typing.Any  #607 (line in Coconut source)
                        if _coconut_type(_coconut_match_temp_165) is not _coconut.tuple:  #607 (line in Coconut source)
                            raise _coconut.TypeError("_Text.__match_args__ must be a tuple")  #607 (line in Coconut source)
                        if _coconut.len(_coconut_match_temp_165) < 1:  #607 (line in Coconut source)
                            raise _coconut.TypeError("too many positional args in class match (pattern requires 1; '_Text' only supports %s)" % (_coconut.len(_coconut_match_temp_165),))  #607 (line in Coconut source)
                        _coconut_match_temp_166 = _coconut.getattr(_coconut_case_match_to_4, _coconut_match_temp_165[0], _coconut_sentinel)  #607 (line in Coconut source)
                        if _coconut_match_temp_166 is not _coconut_sentinel:  #607 (line in Coconut source)
                            _coconut_match_set_name_t = _coconut_match_temp_166  #607 (line in Coconut source)
                            _coconut_case_match_check_4 = True  #607 (line in Coconut source)
                    if _coconut_case_match_check_4:  #607 (line in Coconut source)
                        if _coconut_match_set_name_t is not _coconut_sentinel:  #607 (line in Coconut source)
                            t = _coconut_match_set_name_t  #607 (line in Coconut source)




    if _coconut_case_match_check_4 is True:  #607 (line in Coconut source)
        return _coconut_tail_call_of(_fits)(page, limit, ((cc + len(t), rest), others))  #608 (line in Coconut source)
    if _coconut_case_match_check_4 is False:  #609 (line in Coconut source)
        if TYPE_CHECKING:  #609 (line in Coconut source)
            _coconut_case_match_to_4 = _coconut_case_match_to_4_orig  #609 (line in Coconut source)
        _coconut_match_temp_167 = _Line  #609 (line in Coconut source)
        if (TYPE_CHECKING or _coconut.isinstance(_coconut_case_match_to_4, _coconut_match_temp_167)):  #609 (line in Coconut source)
            _coconut_match_temp_168 = _coconut.getattr(_coconut_match_temp_167, "_coconut_is_data", False) or not TYPE_CHECKING and _coconut.isinstance(_coconut_match_temp_167, _coconut.tuple) and _coconut.all(_coconut.getattr(_coconut_x, "_coconut_is_data", False) for _coconut_x in _coconut_match_temp_167)  #609 (line in Coconut source)
            _coconut_case_match_check_4 = True  #609 (line in Coconut source)
        if _coconut_case_match_check_4:  #609 (line in Coconut source)
            _coconut_case_match_check_4 = False  #609 (line in Coconut source)
            if not _coconut_case_match_check_4:  #609 (line in Coconut source)
                if _coconut_match_temp_168:  #609 (line in Coconut source)
                    if TYPE_CHECKING:  #609 (line in Coconut source)
                        assert _coconut.isinstance(_coconut_case_match_to_4, _Line)  #609 (line in Coconut source)
                    _coconut_match_temp_169 = (_coconut_tuple_len(_coconut_case_match_to_4) <= 0 if _coconut.len(_coconut.getattr(_coconut_case_match_to_4, "__match_args__")) <= 0 else _coconut_tuple_len(_coconut_case_match_to_4) <= _coconut.len(_coconut.getattr(_coconut_case_match_to_4, "__match_args__")) and _coconut.all(i in _coconut.getattr(_coconut_case_match_to_4, "_coconut_data_defaults", {}) and _coconut_tuple_getitem(_coconut_case_match_to_4, i) == _coconut.getattr(_coconut_case_match_to_4, "_coconut_data_defaults", {})[i] for i in _coconut.range(0, _coconut.len(_coconut.getattr(_coconut_case_match_to_4, "__match_args__"))))) if _coconut.hasattr(_coconut_case_match_to_4, "__match_args__") else _coconut_tuple_len(_coconut_case_match_to_4) == 0  #609 (line in Coconut source)
                    if _coconut_match_temp_169:  #609 (line in Coconut source)
                        _coconut_case_match_check_4 = True  #609 (line in Coconut source)

            if not _coconut_case_match_check_4 and not TYPE_CHECKING:  #609 (line in Coconut source)
                if not _coconut_match_temp_168:  #609 (line in Coconut source)
                    _coconut_match_temp_170 = _coconut_self_match(_Line, _coconut_case_match_to_4)  #609 (line in Coconut source)
                    _coconut_case_match_check_4 = True  #609 (line in Coconut source)
                if _coconut_case_match_check_4:  #609 (line in Coconut source)
                    _coconut_case_match_check_4 = False  #609 (line in Coconut source)
                    if not _coconut_case_match_check_4 and not TYPE_CHECKING:  #609 (line in Coconut source)
                        if _coconut_match_temp_170:  #609 (line in Coconut source)
                            _coconut_case_match_check_4 = True  #609 (line in Coconut source)

                    if not _coconut_case_match_check_4:  #609 (line in Coconut source)
                        if not _coconut_match_temp_170:  #609 (line in Coconut source)
                            _coconut_case_match_check_4 = True  #609 (line in Coconut source)




        if _coconut_case_match_check_4 is True:  #609 (line in Coconut source)
            return not flat or _fits(page, limit, others)  #610 (line in Coconut source)
    if _coconut_case_match_check_4 is False:  #611 (line in Coconut source)
        if TYPE_CHECKING:  #611 (line in Coconut source)
            _coconut_case_match_to_4 = _coconut_case_match_to_4_orig  #611 (line in Coconut source)
        _coconut_match_temp_171 = _Fail  #611 (line in Coconut source)
        if (TYPE_CHECKING or _coconut.isinstance(_coconut_case_match_to_4, _coconut_match_temp_171)):  #611 (line in Coconut source)
            _coconut_match_temp_172 = _coconut.getattr(_coconut_match_temp_171, "_coconut_is_data", False) or not TYPE_CHECKING and _coconut.isinstance(_coconut_match_temp_171, _coconut.tuple) and _coconut.all(_coconut.getattr(_coconut_x, "_coconut_is_data", False) for _coconut_x in _coconut_match_temp_171)  #611 (line in Coconut source)
            _coconut_case_match_check_4 = True  #611 (line in Coconut source)
        if _coconut_case_match_check_4:  #611 (line in Coconut source)
            _coconut_case_match_check_4 = False  #611 (line in Coconut source)
            if not _coconut_case_match_check_4:  #611 (line in Coconut source)
                if _coconut_match_temp_172:  #611 (line in Coconut source)
                    if TYPE_CHECKING:  #611 (line in Coconut source)
                        assert _coconut.isinstance(_coconut_case_match_to_4, _Fail)  #611 (line in Coconut source)
                    _coconut_match_temp_173 = (_coconut_tuple_len(_coconut_case_match_to_4) <= 0 if _coconut.len(_coconut.getattr(_coconut_case_match_to_4, "__match_args__")) <= 0 else _coconut_tuple_len(_coconut_case_match_to_4) <= _coconut.len(_coconut.getattr(_coconut_case_match_to_4, "__match_args__")) and _coconut.all(i in _coconut.getattr(_coconut_case_match_to_4, "_coconut_data_defaults", {}) and _coconut_tuple_getitem(_coconut_case_match_to_4, i) == _coconut.getattr(_coconut_case_match_to_4, "_coconut_data_defaults", {})[i] for i in _coconut.range(0, _coconut.len(_coconut.getattr(_coconut_case_match_to_4, "__match_args__"))))) if _coconut.hasattr(_coconut_case_match_to_4, "__match_args__") else _coconut_tuple_len(_coconut_case_match_to_4) == 0  #611 (line in Coconut source)
                    if _coconut_match_temp_173:  #611 (line in Coconut source)
                        _coconut_case_match_check_4 = True  #611 (line in Coconut source)

            if not _coconut_case_match_check_4 and not TYPE_CHECKING:  #611 (line in Coconut source)
                if not _coconut_match_temp_172:  #611 (line in Coconut source)
                    _coconut_match_temp_174 = _coconut_self_match(_Fail, _coconut_case_match_to_4)  #611 (line in Coconut source)
                    _coconut_case_match_check_4 = True  #611 (line in Coconut source)
                if _coconut_case_match_check_4:  #611 (line in Coconut source)
                    _coconut_case_match_check_4 = False  #611 (line in Coconut source)
                    if not _coconut_case_match_check_4 and not TYPE_CHECKING:  #611 (line in Coconut source)
                        if _coconut_match_temp_174:  #611 (line in Coconut source)
                            _coconut_case_match_check_4 = True  #611 (line in Coconut source)

                    if not _coconut_case_match_check_4:  #611 (line in Coconut source)
                        if not _coconut_match_temp_174:  #611 (line in Coconut source)
                            _coconut_case_match_check_4 = True  #611 (line in Coconut source)




        if _coconut_case_match_check_4 is True:  #611 (line in Coconut source)
            return _coconut_tail_call_of(_fits)(page, limit, others)  #612 (line in Coconut source)
    if _coconut_case_match_check_4 is False:  #613 (line in Coconut source)
        if TYPE_CHECKING:  #613 (line in Coconut source)
            _coconut_case_match_to_4 = _coconut_case_match_to_4_orig  #613 (line in Coconut source)
            left = _coconut_sentinel  #613 (line in Coconut source)
            right = _coconut_sentinel  #613 (line in Coconut source)
        _coconut_match_temp_175 = _Cat  #613 (line in Coconut source)
        if (TYPE_CHECKING or _coconut.isinstance(_coconut_case_match_to_4, _coconut_match_temp_175)):  #613 (line in Coconut source)
            _coconut_match_temp_176 = _coconut.getattr(_coconut_match_temp_175, "_coconut_is_data", False) or not TYPE_CHECKING and _coconut.isinstance(_coconut_match_temp_175, _coconut.tuple) and _coconut.all(_coconut.getattr(_coconut_x, "_coconut_is_data", False) for _coconut_x in _coconut_match_temp_175)  #613 (line in Coconut source)
            _coconut_case_match_check_4 = True  #613 (line in Coconut source)
        if _coconut_case_match_check_4:  #613 (line in Coconut source)
            _coconut_case_match_check_4 = False  #613 (line in Coconut source)
            if not _coconut_case_match_check_4:  #613 (line in Coconut source)
                _coconut_match_set_name_left = _coconut_sentinel  #613 (line in Coconut source)
                _coconut_match_set_name_right = _coconut_sentinel  #613 (line in Coconut source)
                if _coconut_match_temp_176:  #613 (line in Coconut source)
                    if TYPE_CHECKING:  #613 (line in Coconut source)
                        assert _coconut.isinstance(_coconut_case_match_to_4, _Cat)  #613 (line in Coconut source)
                        _coconut_match_temp_177 = _coconut_case_match_to_4  #613 (line in Coconut source)
                    else:  #613 (line in Coconut source)
                        _coconut_match_temp_177 = _coconut_tuple_getitem(_coconut_case_match_to_4, _coconut_all_fields)  #613 (line in Coconut source)
                    if _coconut.len(_coconut_match_temp_177) >= 2:  #613 (line in Coconut source)
                        _coconut_match_set_name_left = _coconut_match_temp_177[0]  #613 (line in Coconut source)
                        _coconut_match_set_name_right = _coconut_match_temp_177[1]  #613 (line in Coconut source)
                        _coconut_match_temp_178 = (_coconut.len(_coconut_match_temp_177) <= 2 if _coconut.len(_coconut.getattr(_coconut_case_match_to_4, "__match_args__")) <= 2 else _coconut.len(_coconut_match_temp_177) <= _coconut.len(_coconut.getattr(_coconut_case_match_to_4, "__match_args__")) and _coconut.all(i in _coconut.getattr(_coconut_case_match_to_4, "_coconut_data_defaults", {}) and _coconut_match_temp_177[i] == _coconut.getattr(_coconut_case_match_to_4, "_coconut_data_defaults", {})[i] for i in _coconut.range(2, _coconut.len(_coconut.getattr(_coconut_case_match_to_4, "__match_args__"))))) if _coconut.hasattr(_coconut_case_match_to_4, "__match_args__") else _coconut.len(_coconut_match_temp_177) == 2  #613 (line in Coconut source)
                        if _coconut_match_temp_178:  #613 (line in Coconut source)
                            _coconut_case_match_check_4 = True  #613 (line in Coconut source)
                if _coconut_case_match_check_4:  #613 (line in Coconut source)
                    if _coconut_match_set_name_left is not _coconut_sentinel:  #613 (line in Coconut source)
                        left = _coconut_match_set_name_left  #613 (line in Coconut source)
                    if _coconut_match_set_name_right is not _coconut_sentinel:  #613 (line in Coconut source)
                        right = _coconut_match_set_name_right  #613 (line in Coconut source)

            if not _coconut_case_match_check_4 and not TYPE_CHECKING:  #613 (line in Coconut source)
                if not _coconut_match_temp_176:  #613 (line in Coconut source)
                    _coconut_match_temp_179 = _coconut_self_match(_Cat, _coconut_case_match_to_4)  #613 (line in Coconut source)
                    _coconut_case_match_check_4 = True  #613 (line in Coconut source)
                if _coconut_case_match_check_4:  #613 (line in Coconut source)
                    _coconut_case_match_check_4 = False  #613 (line in Coconut source)
                    if not _coconut_case_match_check_4 and not TYPE_CHECKING:  #613 (line in Coconut source)
                        if _coconut_match_temp_179:  #613 (line in Coconut source)
                            raise _coconut.TypeError("too many positional args in class match (pattern requires 2; '_Cat' only supports 1)")  #613 (line in Coconut source)
                            _coconut_case_match_check_4 = True  #613 (line in Coconut source)

                    if not _coconut_case_match_check_4:  #613 (line in Coconut source)
                        _coconut_match_set_name_left = _coconut_sentinel  #613 (line in Coconut source)
                        _coconut_match_set_name_right = _coconut_sentinel  #613 (line in Coconut source)
                        if not _coconut_match_temp_179:  #613 (line in Coconut source)
                            _coconut_match_temp_180 = _coconut.getattr(_Cat, '__match_args__', ())  # type: _coconut.typing.Any  #613 (line in Coconut source)
                            if _coconut_type(_coconut_match_temp_180) is not _coconut.tuple:  #613 (line in Coconut source)
                                raise _coconut.TypeError("_Cat.__match_args__ must be a tuple")  #613 (line in Coconut source)
                            if _coconut.len(_coconut_match_temp_180) < 2:  #613 (line in Coconut source)
                                raise _coconut.TypeError("too many positional args in class match (pattern requires 2; '_Cat' only supports %s)" % (_coconut.len(_coconut_match_temp_180),))  #613 (line in Coconut source)
                            _coconut_match_temp_181 = _coconut.getattr(_coconut_case_match_to_4, _coconut_match_temp_180[0], _coconut_sentinel)  #613 (line in Coconut source)
                            _coconut_match_temp_182 = _coconut.getattr(_coconut_case_match_to_4, _coconut_match_temp_180[1], _coconut_sentinel)  #613 (line in Coconut source)
                            if (_coconut_match_temp_181 is not _coconut_sentinel) and (_coconut_match_temp_182 is not _coconut_sentinel):  #613 (line in Coconut source)
                                _coconut_match_set_name_left = _coconut_match_temp_181  #613 (line in Coconut source)
                                _coconut_match_set_name_right = _coconut_match_temp_182  #613 (line in Coconut source)
                                _coconut_case_match_check_4 = True  #613 (line in Coconut source)
                        if _coconut_case_match_check_4:  #613 (line in Coconut source)
                            if _coconut_match_set_name_left is not _coconut_sentinel:  #613 (line in Coconut source)
                                left = _coconut_match_set_name_left  #613 (line in Coconut source)
                            if _coconut_match_set_name_right is not _coconut_sentinel:  #613 (line in Coconut source)
                                right = _coconut_match_set_name_right  #613 (line in Coconut source)




        if _coconut_case_match_check_4 is True:  #613 (line in Coconut source)
            return _coconut_tail_call_of(_fits)(page, limit, ((cc, _push(item, left, _push(item, right, rest))), others))  #614 (line in Coconut source)
    if _coconut_case_match_check_4 is False:  #615 (line in Coconut source)
        if TYPE_CHECKING:  #615 (line in Coconut source)
            _coconut_case_match_to_4 = _coconut_case_match_to_4_orig  #615 (line in Coconut source)
            j = _coconut_sentinel  #615 (line in Coconut source)
        _coconut_match_temp_183 = _Nest  #615 (line in Coconut source)
        if (TYPE_CHECKING or _coconut.isinstance(_coconut_case_match_to_4, _coconut_match_temp_183)):  #615 (line in Coconut source)
            _coconut_match_temp_184 = _coconut.getattr(_coconut_match_temp_183, "_coconut_is_data", False) or not TYPE_CHECKING and _coconut.isinstance(_coconut_match_temp_183, _coconut.tuple) and _coconut.all(_coconut.getattr(_coconut_x, "_coconut_is_data", False) for _coconut_x in _coconut_match_temp_183)  #615 (line in Coconut source)
            _coconut_case_match_check_4 = True  #615 (line in Coconut source)
        if _coconut_case_match_check_4:  #615 (line in Coconut source)
            _coconut_case_match_check_4 = False  #615 (line in Coconut source)
            if not _coconut_case_match_check_4:  #615 (line in Coconut source)
                _coconut_match_set_name_j = _coconut_sentinel  #615 (line in Coconut source)
                if _coconut_match_temp_184:  #615 (line in Coconut source)
                    if TYPE_CHECKING:  #615 (line in Coconut source)
                        assert _coconut.isinstance(_coconut_case_match_to_4, _Nest)  #615 (line in Coconut source)
                        _coconut_match_temp_185 = _coconut_case_match_to_4  #615 (line in Coconut source)
                    else:  #615 (line in Coconut source)
                        _coconut_match_temp_185 = _coconut_tuple_getitem(_coconut_case_match_to_4, _coconut_all_fields)  #615 (line in Coconut source)
                    if _coconut.len(_coconut_match_temp_185) >= 2:  #615 (line in Coconut source)
                        _coconut_match_set_name_j = _coconut_match_temp_185[0]  #615 (line in Coconut source)
                        _coconut_match_temp_186 = (_coconut.len(_coconut_match_temp_185) <= 2 if _coconut.len(_coconut.getattr(_coconut_case_match_to_4, "__match_args__")) <= 2 else _coconut.len(_coconut_match_temp_185) <= _coconut.len(_coconut.getattr(_coconut_case_match_to_4, "__match_args__")) and _coconut.all(i in _coconut.getattr(_coconut_case_match_to_4, "_coconut_data_defaults", {}) and _coconut_match_temp_185[i] == _coconut.getattr(_coconut_case_match_to_4, "_coconut_data_defaults", {})[i] for i in _coconut.range(2, _coconut.len(_coconut.getattr(_coconut_case_match_to_4, "__match_args__"))))) if _coconut.hasattr(_coconut_case_match_to_4, "__match_args__") else _coconut.len(_coconut_match_temp_185) == 2  #615 (line in Coconut source)
                        if _coconut_match_temp_186:  #615 (line in Coconut source)
                            _coconut_case_match_check_4 = True  #615 (line in Coconut source)
                if _coconut_case_match_check_4:  #615 (line in Coconut source)
                    if _coconut_match_set_name_j is not _coconut_sentinel:  #615 (line in Coconut source)
                        j = _coconut_match_set_name_j  #615 (line in Coconut source)

            if not _coconut_case_match_check_4 and not TYPE_CHECKING:  #615 (line in Coconut source)
                if not _coconut_match_temp_184:  #615 (line in Coconut source)
                    _coconut_match_temp_187 = _coconut_self_match(_Nest, _coconut_case_match_to_4)  #615 (line in Coconut source)
                    _coconut_case_match_check_4 = True  #615 (line in Coconut source)
                if _coconut_case_match_check_4:  #615 (line in Coconut source)
                    _coconut_case_match_check_4 = False  #615 (line in Coconut source)
                    if not _coconut_case_match_check_4 and not TYPE_CHECKING:  #615 (line in Coconut source)
                        if _coconut_match_temp_187:  #615 (line in Coconut source)
                            raise _coconut.TypeError("too many positional args in class match (pattern requires 2; '_Nest' only supports 1)")  #615 (line in Coconut source)
                            _coconut_case_match_check_4 = True  #615 (line in Coconut source)

                    if not _coconut_case_match_check_4:  #615 (line in Coconut source)
                        _coconut_match_set_name_j = _coconut_sentinel  #615 (line in Coconut source)
                        if not _coconut_match_temp_187:  #615 (line in Coconut source)
                            _coconut_match_temp_188 = _coconut.getattr(_Nest, '__match_args__', ())  # type: _coconut.typing.Any  #615 (line in Coconut source)
                            if _coconut_type(_coconut_match_temp_188) is not _coconut.tuple:  #615 (line in Coconut source)
                                raise _coconut.TypeError("_Nest.__match_args__ must be a tuple")  #615 (line in Coconut source)
                            if _coconut.len(_coconut_match_temp_188) < 2:  #615 (line in Coconut source)
                                raise _coconut.TypeError("too many positional args in class match (pattern requires 2; '_Nest' only supports %s)" % (_coconut.len(_coconut_match_temp_188),))  #615 (line in Coconut source)
                            _coconut_match_temp_189 = _coconut.getattr(_coconut_case_match_to_4, _coconut_match_temp_188[0], _coconut_sentinel)  #615 (line in Coconut source)
                            _coconut_match_temp_190 = _coconut.getattr(_coconut_case_match_to_4, _coconut_match_temp_188[1], _coconut_sentinel)  #615 (line in Coconut source)
                            if (_coconut_match_temp_189 is not _coconut_sentinel) and (_coconut_match_temp_190 is not _coconut_sentinel):  #615 (line in Coconut source)
                                _coconut_match_set_name_j = _coconut_match_temp_189  #615 (line in Coconut source)
                                _coconut_case_match_check_4 = True  #615 (line in Coconut source)
                        if _coconut_case_match_check_4:  #615 (line in Coconut source)
                            if _coconut_match_set_name_j is not _coconut_sentinel:  #615 (line in Coconut source)
                                j = _coconut_match_set_name_j  #615 (line in Coconut source)




        if _coconut_case_match_check_4 is True:  #615 (line in Coconut source)
            return _coconut_tail_call_of(_fits)(page, limit, ((cc, (item._replace(indent=i + j, doc=next_doc), rest)), others))  #616 (line in Coconut source)
    if _coconut_case_match_check_4 is False:  #617 (line in Coconut source)
        if TYPE_CHECKING:  #617 (line in Coconut source)
            _coconut_case_match_to_4 = _coconut_case_match_to_4_orig  #617 (line in Coconut source)
            x = _coconut_sentinel  #617 (line in Coconut source)
            y = _coconut_sentinel  #617 (line in Coconut source)
        _coconut_match_temp_191 = _Union  #617 (line in Coconut source)
        if (TYPE_CHECKING or _coconut.isinstance(_coconut_case_match_to_4, _coconut_match_temp_191)):  #617 (line in Coconut source)
            _coconut_match_temp_192 = _coconut.getattr(_coconut_match_temp_191, "_coconut_is_data", False) or not TYPE_CHECKING and _coconut.isinstance(_coconut_match_temp_191, _coconut.tuple) and _coconut.all(_coconut.getattr(_coconut_x, "_coconut_is_data", False) for _coconut_x in _coconut_match_temp_191)  #617 (line in Coconut source)
            _coconut_case_match_check_4 = True  #617 (line in Coconut source)
        if _coconut_case_match_check_4:  #617 (line in Coconut source)
            _coconut_case_match_check_4 = False  #617 (line in Coconut source)
            if not _coconut_case_match_check_4:  #617 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  #617 (line in Coconut source)
                _coconut_match_set_name_y = _coconut_sentinel  #617 (line in Coconut source)
                if _coconut_match_temp_192:  #617 (line in Coconut source)
                    if TYPE_CHECKING:  #617 (line in Coconut source)
                        assert _coconut.isinstance(_coconut_case_match_to_4, _Union)  #617 (line in Coconut source)
                        _coconut_match_temp_193 = _coconut_case_match_to_4  #617 (line in Coconut source)
                    else:  #617 (line in Coconut source)
                        _coconut_match_temp_193 = _coconut_tuple_getitem(_coconut_case_match_to_4, _coconut_all_fields)  #617 (line in Coconut source)
                    if _coconut.len(_coconut_match_temp_193) >= 2:  #617 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_193[0]  #617 (line in Coconut source)
                        _coconut_match_set_name_y = _coconut_match_temp_193[1]  #617 (line in Coconut source)
                        _coconut_match_temp_194 = (_coconut.len(_coconut_match_temp_193) <= 2 if _coconut.len(_coconut.getattr(_coconut_case_match_to_4, "__match_args__")) <= 2 else _coconut.len(_coconut_match_temp_193) <= _coconut.len(_coconut.getattr(_coconut_case_match_to_4, "__match_args__")) and _coconut.all(i in _coconut.getattr(_coconut_case_match_to_4, "_coconut_data_defaults", {}) and _coconut_match_temp_193[i] == _coconut.getattr(_coconut_case_match_to_4, "_coconut_data_defaults", {})[i] for i in _coconut.range(2, _coconut.len(_coconut.getattr(_coconut_case_match_to_4, "__match_args__"))))) if _coconut.hasattr(_coconut_case_match_to_4, "__match_args__") else _coconut.len(_coconut_match_temp_193) == 2  #617 (line in Coconut source)
                        if _coconut_match_temp_194:  #617 (line in Coconut source)
                            _coconut_case_match_check_4 = True  #617 (line in Coconut source)
                if _coconut_case_match_check_4:  #617 (line in Coconut source)
                    if _coconut_match_set_name_x is not _coconut_sentinel:  #617 (line in Coconut source)
                        x = _coconut_match_set_name_x  #617 (line in Coconut source)
                    if _coconut_match_set_name_y is not _coconut_sentinel:  #617 (line in Coconut source)
                        y = _coconut_match_set_name_y  #617 (line in Coconut source)

            if not _coconut_case_match_check_4 and not TYPE_CHECKING:  #617 (line in Coconut source)
                if not _coconut_match_temp_192:  #617 (line in Coconut source)
                    _coconut_match_temp_195 = _coconut_self_match(_Union, _coconut_case_match_to_4)  #617 (line in Coconut source)
                    _coconut_case_match_check_4 = True  #617 (line in Coconut source)
                if _coconut_case_match_check_4:  #617 (line in Coconut source)
                    _coconut_case_match_check_4 = False  #617 (line in Coconut source)
                    if not _coconut_case_match_check_4 and not TYPE_CHECKING:  #617 (line in Coconut source)
                        if _coconut_match_temp_195:  #617 (line in Coconut source)
                            raise _coconut.TypeError("too many positional args in class match (pattern requires 2; '_Union' only supports 1)")  #617 (line in Coconut source)
                            _coconut_case_match_check_4 = True  #617 (line in Coconut source)

                    if not _coconut_case_match_check_4:  #617 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_sentinel  #617 (line in Coconut source)
                        _coconut_match_set_name_y = _coconut_sentinel  #617 (line in Coconut source)
                        if not _coconut_match_temp_195:  #617 (line in Coconut source)
                            _coconut_match_temp_196 = _coconut.getattr(_Union, '__match_args__', ())  # type: _coconut.typing.Any  #617 (line in Coconut source)
                            if _coconut_type(_coconut_match_temp_196) is not _coconut.tuple:  #617 (line in Coconut source)
                                raise _coconut.TypeError("_Union.__match_args__ must be a tuple")  #617 (line in Coconut source)
                            if _coconut.len(_coconut_match_temp_196) < 2:  #617 (line in Coconut source)
                                raise _coconut.TypeError("too many positional args in class match (pattern requires 2; '_Union' only supports %s)" % (_coconut.len(_coconut_match_temp_196),))  #617 (line in Coconut source)
                            _coconut_match_temp_197 = _coconut.getattr(_coconut_case_match_to_4, _coconut_match_temp_196[0], _coconut_sentinel)  #617 (line in Coconut source)
                            _coconut_match_temp_198 = _coconut.getattr(_coconut_case_match_to_4, _coconut_match_temp_196[1], _coconut_sentinel)  #617 (line in Coconut source)
                            if (_coconut_match_temp_197 is not _coconut_sentinel) and (_coconut_match_temp_198 is not _coconut_sentinel):  #617 (line in Coconut source)
                                _coconut_match_set_name_x = _coconut_match_temp_197  #617 (line in Coconut source)
                                _coconut_match_set_name_y = _coconut_match_temp_198  #617 (line in Coconut source)
                                _coconut_case_match_check_4 = True  #617 (line in Coconut source)
                        if _coconut_case_match_check_4:  #617 (line in Coconut source)
                            if _coconut_match_set_name_x is not _coconut_sentinel:  #617 (line in Coconut source)
                                x = _coconut_match_set_name_x  #617 (line in Coconut source)
                            if _coconut_match_set_name_y is not _coconut_sentinel:  #617 (line in Coconut source)
                                y = _coconut_match_set_name_y  #617 (line in Coconut source)




        if _coconut_case_match_check_4 is True:  #617 (line in Coconut source)
            return _coconut_tail_call_of(_fits)(page, limit, ((cc, (item._replace(flat=True, doc=x), rest)), others if flat else ((cc, _push(item, y, rest)), others)))  #618 (line in Coconut source)
    if _coconut_case_match_check_4 is False:  #626 (line in Coconut source)
        if TYPE_CHECKING:  #626 (line in Coconut source)
            _coconut_case_match_to_4 = _coconut_case_match_to_4_orig  #626 (line in Coconut source)
        _coconut_case_match_check_4 = True  #626 (line in Coconut source)
        if _coconut_case_match_check_4 and not (next_doc is not None):  #626 (line in Coconut source)
            _coconut_case_match_check_4 = False  #626 (line in Coconut source)
        if _coconut_case_match_check_4 is True:  #626 (line in Coconut source)
            if TYPE_CHECKING:  #626 (line in Coconut source)
                assert next_doc is not None  #626 (line in Coconut source)
            return _coconut_tail_call_of(_fits)(page, limit, ((cc, _push(item, next_doc, rest)), others))  #627 (line in Coconut source)
    if _coconut_case_match_check_4 is False:  #628 (line in Coconut source)
        return _coconut_tail_call_of(_fits)(page, limit, ((cc, rest), others))  #629 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_fits_item)  #603 (line in Coconut source)


def _fix_trailing(out: T.Any) -> SimpleDocStream:  #632 (line in Coconut source)
# out as a tuple in order, dropping the indentation of empty lines
    _coconut_where_elems_0 = ((tuple)((map)(_coconut.operator.itemgetter((0)), (takewhile)(bool, (iterate)(_coconut.operator.itemgetter((1)), out)))))[::-1]  #638 (line in Coconut source)


    return tuple((SLine(0) if (isinstance)(x, SLine) and (after is None or (isinstance)(after, SLine)) else x for x, after in zip(_coconut_where_elems_0, _coconut_where_elems_0[1:] + (None,))))  #634 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_fix_trailing)  #632 (line in Coconut source)


@_coconut_tco  #634 (line in Coconut source)
def layoutPretty(options: LayoutOptions, doc: T.Any) -> SimpleDocStream:  #641 (line in Coconut source)
    """
    layoutPretty :: LayoutOptions -> Doc ann -> SimpleDocStream ann
    -- a group goes on one line if it, and the rest of the line after it,
    --  fits in the page width (and the ribbon: lineLength * ribbonFraction
    --  non-indentation characters)
    """  #647 (line in Coconut source)
    return _coconut_tail_call_of(_layout)(options.layoutPageWidth, _doc(doc))  #648 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(layoutPretty)  #641 (line in Coconut source)


layoutSmart = layoutPretty  #651 (line in Coconut source)


@_coconut_tco  #654 (line in Coconut source)
def layoutCompact(doc: T.Any) -> SimpleDocStream:  #654 (line in Coconut source)
    """
    layoutCompact :: Doc ann -> SimpleDocStream ann
    -- every group broken and no indentation: fast, for output read by programs
    """  #658 (line in Coconut source)
    return _coconut_tail_call_of(_layout)(None, _doc(doc))  #659 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(layoutCompact)  #654 (line in Coconut source)


def _render(x: SimpleDoc) -> str:  #662 (line in Coconut source)
    _coconut_case_match_to_5 = x  #663 (line in Coconut source)
    _coconut_case_match_check_5 = False  # type: _coconut.bool  #664 (line in Coconut source)
    if TYPE_CHECKING:  #664 (line in Coconut source)
        _coconut_case_match_to_5_orig = _coconut_case_match_to_5  #664 (line in Coconut source)
        t = _coconut_sentinel  #664 (line in Coconut source)
    _coconut_match_temp_199 = SText  #664 (line in Coconut source)
    if (TYPE_CHECKING or _coconut.isinstance(_coconut_case_match_to_5, _coconut_match_temp_199)):  #664 (line in Coconut source)
        _coconut_match_temp_200 = _coconut.getattr(_coconut_match_temp_199, "_coconut_is_data", False) or not TYPE_CHECKING and _coconut.isinstance(_coconut_match_temp_199, _coconut.tuple) and _coconut.all(_coconut.getattr(_coconut_x, "_coconut_is_data", False) for _coconut_x in _coconut_match_temp_199)  #664 (line in Coconut source)
        _coconut_case_match_check_5 = True  #664 (line in Coconut source)
    if _coconut_case_match_check_5:  #664 (line in Coconut source)
        _coconut_case_match_check_5 = False  #664 (line in Coconut source)
        if not _coconut_case_match_check_5:  #664 (line in Coconut source)
            _coconut_match_set_name_t = _coconut_sentinel  #664 (line in Coconut source)
            if _coconut_match_temp_200:  #664 (line in Coconut source)
                if TYPE_CHECKING:  #664 (line in Coconut source)
                    assert _coconut.isinstance(_coconut_case_match_to_5, SText)  #664 (line in Coconut source)
                    _coconut_match_temp_201 = _coconut_case_match_to_5  #664 (line in Coconut source)
                else:  #664 (line in Coconut source)
                    _coconut_match_temp_201 = _coconut_tuple_getitem(_coconut_case_match_to_5, _coconut_all_fields)  #664 (line in Coconut source)
                if _coconut.len(_coconut_match_temp_201) >= 1:  #664 (line in Coconut source)
                    _coconut_match_set_name_t = _coconut_match_temp_201[0]  #664 (line in Coconut source)
                    _coconut_match_temp_202 = (_coconut.len(_coconut_match_temp_201) <= 1 if _coconut.len(_coconut.getattr(_coconut_case_match_to_5, "__match_args__")) <= 1 else _coconut.len(_coconut_match_temp_201) <= _coconut.len(_coconut.getattr(_coconut_case_match_to_5, "__match_args__")) and _coconut.all(i in _coconut.getattr(_coconut_case_match_to_5, "_coconut_data_defaults", {}) and _coconut_match_temp_201[i] == _coconut.getattr(_coconut_case_match_to_5, "_coconut_data_defaults", {})[i] for i in _coconut.range(1, _coconut.len(_coconut.getattr(_coconut_case_match_to_5, "__match_args__"))))) if _coconut.hasattr(_coconut_case_match_to_5, "__match_args__") else _coconut.len(_coconut_match_temp_201) == 1  #664 (line in Coconut source)
                    if _coconut_match_temp_202:  #664 (line in Coconut source)
                        _coconut_case_match_check_5 = True  #664 (line in Coconut source)
            if _coconut_case_match_check_5:  #664 (line in Coconut source)
                if _coconut_match_set_name_t is not _coconut_sentinel:  #664 (line in Coconut source)
                    t = _coconut_match_set_name_t  #664 (line in Coconut source)

        if not _coconut_case_match_check_5 and not TYPE_CHECKING:  #664 (line in Coconut source)
            if not _coconut_match_temp_200:  #664 (line in Coconut source)
                _coconut_match_temp_203 = _coconut_self_match(SText, _coconut_case_match_to_5)  #664 (line in Coconut source)
                _coconut_case_match_check_5 = True  #664 (line in Coconut source)
            if _coconut_case_match_check_5:  #664 (line in Coconut source)
                _coconut_case_match_check_5 = False  #664 (line in Coconut source)
                if not _coconut_case_match_check_5 and not TYPE_CHECKING:  #664 (line in Coconut source)
                    _coconut_match_set_name_t = _coconut_sentinel  #664 (line in Coconut source)
                    if _coconut_match_temp_203:  #664 (line in Coconut source)
                        _coconut_match_set_name_t = _coconut_case_match_to_5  #664 (line in Coconut source)
                        _coconut_case_match_check_5 = True  #664 (line in Coconut source)
                    if _coconut_case_match_check_5:  #664 (line in Coconut source)
                        if _coconut_match_set_name_t is not _coconut_sentinel:  #664 (line in Coconut source)
                            t = _coconut_match_set_name_t  #664 (line in Coconut source)

                if not _coconut_case_match_check_5:  #664 (line in Coconut source)
                    _coconut_match_set_name_t = _coconut_sentinel  #664 (line in Coconut source)
                    if not _coconut_match_temp_203:  #664 (line in Coconut source)
                        _coconut_match_temp_204 = _coconut.getattr(SText, '__match_args__', ())  # type: _coconut.typing.Any  #664 (line in Coconut source)
                        if _coconut_type(_coconut_match_temp_204) is not _coconut.tuple:  #664 (line in Coconut source)
                            raise _coconut.TypeError("SText.__match_args__ must be a tuple")  #664 (line in Coconut source)
                        if _coconut.len(_coconut_match_temp_204) < 1:  #664 (line in Coconut source)
                            raise _coconut.TypeError("too many positional args in class match (pattern requires 1; 'SText' only supports %s)" % (_coconut.len(_coconut_match_temp_204),))  #664 (line in Coconut source)
                        _coconut_match_temp_205 = _coconut.getattr(_coconut_case_match_to_5, _coconut_match_temp_204[0], _coconut_sentinel)  #664 (line in Coconut source)
                        if _coconut_match_temp_205 is not _coconut_sentinel:  #664 (line in Coconut source)
                            _coconut_match_set_name_t = _coconut_match_temp_205  #664 (line in Coconut source)
                            _coconut_case_match_check_5 = True  #664 (line in Coconut source)
                    if _coconut_case_match_check_5:  #664 (line in Coconut source)
                        if _coconut_match_set_name_t is not _coconut_sentinel:  #664 (line in Coconut source)
                            t = _coconut_match_set_name_t  #664 (line in Coconut source)




    if _coconut_case_match_check_5 is True:  #664 (line in Coconut source)
        return t  #665 (line in Coconut source)
    if _coconut_case_match_check_5 is False:  #666 (line in Coconut source)
        if TYPE_CHECKING:  #666 (line in Coconut source)
            _coconut_case_match_to_5 = _coconut_case_match_to_5_orig  #666 (line in Coconut source)
            i = _coconut_sentinel  #666 (line in Coconut source)
        _coconut_match_temp_206 = SLine  #666 (line in Coconut source)
        if (TYPE_CHECKING or _coconut.isinstance(_coconut_case_match_to_5, _coconut_match_temp_206)):  #666 (line in Coconut source)
            _coconut_match_temp_207 = _coconut.getattr(_coconut_match_temp_206, "_coconut_is_data", False) or not TYPE_CHECKING and _coconut.isinstance(_coconut_match_temp_206, _coconut.tuple) and _coconut.all(_coconut.getattr(_coconut_x, "_coconut_is_data", False) for _coconut_x in _coconut_match_temp_206)  #666 (line in Coconut source)
            _coconut_case_match_check_5 = True  #666 (line in Coconut source)
        if _coconut_case_match_check_5:  #666 (line in Coconut source)
            _coconut_case_match_check_5 = False  #666 (line in Coconut source)
            if not _coconut_case_match_check_5:  #666 (line in Coconut source)
                _coconut_match_set_name_i = _coconut_sentinel  #666 (line in Coconut source)
                if _coconut_match_temp_207:  #666 (line in Coconut source)
                    if TYPE_CHECKING:  #666 (line in Coconut source)
                        assert _coconut.isinstance(_coconut_case_match_to_5, SLine)  #666 (line in Coconut source)
                        _coconut_match_temp_208 = _coconut_case_match_to_5  #666 (line in Coconut source)
                    else:  #666 (line in Coconut source)
                        _coconut_match_temp_208 = _coconut_tuple_getitem(_coconut_case_match_to_5, _coconut_all_fields)  #666 (line in Coconut source)
                    if _coconut.len(_coconut_match_temp_208) >= 1:  #666 (line in Coconut source)
                        _coconut_match_set_name_i = _coconut_match_temp_208[0]  #666 (line in Coconut source)
                        _coconut_match_temp_209 = (_coconut.len(_coconut_match_temp_208) <= 1 if _coconut.len(_coconut.getattr(_coconut_case_match_to_5, "__match_args__")) <= 1 else _coconut.len(_coconut_match_temp_208) <= _coconut.len(_coconut.getattr(_coconut_case_match_to_5, "__match_args__")) and _coconut.all(i in _coconut.getattr(_coconut_case_match_to_5, "_coconut_data_defaults", {}) and _coconut_match_temp_208[i] == _coconut.getattr(_coconut_case_match_to_5, "_coconut_data_defaults", {})[i] for i in _coconut.range(1, _coconut.len(_coconut.getattr(_coconut_case_match_to_5, "__match_args__"))))) if _coconut.hasattr(_coconut_case_match_to_5, "__match_args__") else _coconut.len(_coconut_match_temp_208) == 1  #666 (line in Coconut source)
                        if _coconut_match_temp_209:  #666 (line in Coconut source)
                            _coconut_case_match_check_5 = True  #666 (line in Coconut source)
                if _coconut_case_match_check_5:  #666 (line in Coconut source)
                    if _coconut_match_set_name_i is not _coconut_sentinel:  #666 (line in Coconut source)
                        i = _coconut_match_set_name_i  #666 (line in Coconut source)

            if not _coconut_case_match_check_5 and not TYPE_CHECKING:  #666 (line in Coconut source)
                if not _coconut_match_temp_207:  #666 (line in Coconut source)
                    _coconut_match_temp_210 = _coconut_self_match(SLine, _coconut_case_match_to_5)  #666 (line in Coconut source)
                    _coconut_case_match_check_5 = True  #666 (line in Coconut source)
                if _coconut_case_match_check_5:  #666 (line in Coconut source)
                    _coconut_case_match_check_5 = False  #666 (line in Coconut source)
                    if not _coconut_case_match_check_5 and not TYPE_CHECKING:  #666 (line in Coconut source)
                        _coconut_match_set_name_i = _coconut_sentinel  #666 (line in Coconut source)
                        if _coconut_match_temp_210:  #666 (line in Coconut source)
                            _coconut_match_set_name_i = _coconut_case_match_to_5  #666 (line in Coconut source)
                            _coconut_case_match_check_5 = True  #666 (line in Coconut source)
                        if _coconut_case_match_check_5:  #666 (line in Coconut source)
                            if _coconut_match_set_name_i is not _coconut_sentinel:  #666 (line in Coconut source)
                                i = _coconut_match_set_name_i  #666 (line in Coconut source)

                    if not _coconut_case_match_check_5:  #666 (line in Coconut source)
                        _coconut_match_set_name_i = _coconut_sentinel  #666 (line in Coconut source)
                        if not _coconut_match_temp_210:  #666 (line in Coconut source)
                            _coconut_match_temp_211 = _coconut.getattr(SLine, '__match_args__', ())  # type: _coconut.typing.Any  #666 (line in Coconut source)
                            if _coconut_type(_coconut_match_temp_211) is not _coconut.tuple:  #666 (line in Coconut source)
                                raise _coconut.TypeError("SLine.__match_args__ must be a tuple")  #666 (line in Coconut source)
                            if _coconut.len(_coconut_match_temp_211) < 1:  #666 (line in Coconut source)
                                raise _coconut.TypeError("too many positional args in class match (pattern requires 1; 'SLine' only supports %s)" % (_coconut.len(_coconut_match_temp_211),))  #666 (line in Coconut source)
                            _coconut_match_temp_212 = _coconut.getattr(_coconut_case_match_to_5, _coconut_match_temp_211[0], _coconut_sentinel)  #666 (line in Coconut source)
                            if _coconut_match_temp_212 is not _coconut_sentinel:  #666 (line in Coconut source)
                                _coconut_match_set_name_i = _coconut_match_temp_212  #666 (line in Coconut source)
                                _coconut_case_match_check_5 = True  #666 (line in Coconut source)
                        if _coconut_case_match_check_5:  #666 (line in Coconut source)
                            if _coconut_match_set_name_i is not _coconut_sentinel:  #666 (line in Coconut source)
                                i = _coconut_match_set_name_i  #666 (line in Coconut source)




        if _coconut_case_match_check_5 is True:  #666 (line in Coconut source)
            return "\n" + " " * i  #667 (line in Coconut source)
    if _coconut_case_match_check_5 is False:  #668 (line in Coconut source)
        return ""  #669 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_render)  #662 (line in Coconut source)


@_coconut_tco  #672 (line in Coconut source)
def renderString(stream: SimpleDocStream) -> str:  #672 (line in Coconut source)
    """
    renderString :: SimpleDocStream ann -> String
    -- (Prettyprinter.Render.String) annotations are dropped
    """  #676 (line in Coconut source)
    return _coconut_tail_call_of(("".join))((map)(_render, stream))  #677 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(renderString)  #672 (line in Coconut source)


renderStrict = renderString  #684 (line in Coconut source)


@_coconut_tco  #687 (line in Coconut source)
def putDoc(doc: T.Any) -> IO[Unit]:  #687 (line in Coconut source)
    """
    putDoc :: Doc AnsiStyle -> IO ()
    -- (Prettyprinter.Util) print doc with the default options
    """  #691 (line in Coconut source)
    return _coconut_tail_call_of(putStr)(str(_doc(doc)))  #692 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(putDoc)  #687 (line in Coconut source)


__all__ = ["Doc", "pretty", "viaShow", "unsafeViaShow", "emptyDoc", "hardline", "line", "line_", "softline", "softline_", "group", "flatAlt", "nest", "column", "nesting", "pageWidth", "align", "hang", "indent", "spaces", "width", "fill", "fillBreak", "_coconut_op_U3c_U2b_U3e", "concatWith", "hsep", "vsep", "fillSep", "sep", "hcat", "vcat", "fillCat", "cat", "punctuate", "enclose", "surround", "encloseSep", "list", "tupled", "plural", "squotes", "dquotes", "parens", "angles", "brackets", "braces", "lparen", "rparen", "langle", "rangle", "lbracket", "rbracket", "lbrace", "rbrace", "squote", "dquote", "semi", "colon", "comma", "space", "dot", "slash", "backslash", "equals", "pipe", "annotate", "alterAnnotations", "unAnnotate", "reAnnotate", "PageWidth", "AvailablePerLine", "Unbounded", "LayoutOptions", "defaultLayoutOptions", "SimpleDoc", "SimpleDocStream", "SText", "SLine", "SAnnPush", "SAnnPop", "layoutPretty", "layoutSmart", "layoutCompact", "renderString", "renderStrict", "putDoc"]  #695 (line in Coconut source)
