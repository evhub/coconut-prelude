#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xdd1e19f9

# Compiled with Coconut version 3.3.1-post_dev12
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
_coconut_header_info = ('3.3.1-post_dev12', '39', True)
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
from __coconut__ import _coconut_tail_call_of, _coconut_tco, _coconut_async_yield_from, _coconut_async_gen_return, _coconut_returning_async_gen, _namedtuple_of, _coconut, _coconut_Expected, _coconut_MatchError, _coconut_SupportsAdd, _coconut_SupportsMinus, _coconut_SupportsMul, _coconut_SupportsPow, _coconut_SupportsTruediv, _coconut_SupportsFloordiv, _coconut_SupportsMod, _coconut_SupportsAnd, _coconut_SupportsXor, _coconut_SupportsOr, _coconut_SupportsLshift, _coconut_SupportsRshift, _coconut_SupportsMatmul, _coconut_SupportsInv, _coconut_iter_getitem, _coconut_base_compose, _coconut_forward_compose, _coconut_back_compose, _coconut_forward_star_compose, _coconut_back_star_compose, _coconut_forward_dubstar_compose, _coconut_back_dubstar_compose, _coconut_pipe, _coconut_star_pipe, _coconut_dubstar_pipe, _coconut_back_pipe, _coconut_back_star_pipe, _coconut_back_dubstar_pipe, _coconut_none_pipe, _coconut_none_star_pipe, _coconut_none_dubstar_pipe, _coconut_bool_and, _coconut_bool_or, _coconut_none_coalesce, _coconut_minus, _coconut_map, _coconut_partial, _coconut_lambda_partial, _coconut_builtin_partial, _coconut_left_section, _coconut_complex_partial, _coconut_get_function_match_error, _coconut_base_pattern_func, _coconut_addpattern, _coconut_sentinel, _coconut_assert, _coconut_raise, _coconut_mark_as_match, _coconut_mark_new_as_match, _coconut_gen_return, _coconut_returning_gen, _coconut_reiterable, _coconut_self_match_types, _coconut_self_match, _coconut_tuple_getitem, _coconut_tuple_len, _coconut_all_fields, _coconut_dict_merge, _coconut_exec, _coconut_comma_op, _coconut_chain_op, _coconut_data_reduce, _coconut_arr_concat_op, _coconut_mk_anon_namedtuple, _coconut_mk_dict, _coconut_matmul, _coconut_py_str, _coconut_flatten, _coconut_multiset, _coconut_frozendict, _coconut_back_none_pipe, _coconut_back_none_star_pipe, _coconut_back_none_dubstar_pipe, _coconut_forward_none_compose, _coconut_back_none_compose, _coconut_forward_none_star_compose, _coconut_back_none_star_compose, _coconut_forward_none_dubstar_compose, _coconut_back_none_dubstar_compose, _coconut_call_or_coefficient, _coconut_in, _coconut_not_in, _coconut_attritemgetter, _coconut_if_op, _coconut_CoconutWarning, _coconut_lazy_module, _coconut_lazy_get, _coconut_type, _coconut_assert_msg, _coconut_eager_thunk, _coconut_update, _coconut_updater, _coconut_update_target, _coconut_match_signature, _coconut_implicit_lambda, _coconut_lazy_annotate_def, _coconut_lazy_annotate_namespace, _coconut_type_alias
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

from prelude.base.types import Just  #35 (line in Coconut source)
from prelude.base.types import nothing  #35 (line in Coconut source)
from prelude.base.show import show  #36 (line in Coconut source)
from prelude.base.io import IO  #37 (line in Coconut source)
from prelude.base.io import putStr  #37 (line in Coconut source)
from prelude.base.classes import _is_plain_tuple  #38 (line in Coconut source)


# Docs:


class _coconut_union_Doc(_coconut.union_base):  #44 (line in Coconut source)
    """
    data Doc ann
    """  #47 (line in Coconut source)
    __slots__ = ()  #44 (line in Coconut source)
    if TYPE_CHECKING:  #44 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[_Fail], _coconut.typing.Type[_Empty], _coconut.typing.Type[_Text], _coconut.typing.Type[_Line], _coconut.typing.Type[_FlatAlt], _coconut.typing.Type[_Cat], _coconut.typing.Type[_Nest], _coconut.typing.Type[_Union], _coconut.typing.Type[_Column], _coconut.typing.Type[_Nesting], _coconut.typing.Type[_WithPageWidth], _coconut.typing.Type[_Annotated], _coconut.typing.Type[_Alter]], ...]]'  #44 (line in Coconut source)
    else:  #44 (line in Coconut source)
        _coconut_union_variants = ('_Fail', '_Empty', '_Text', '_Line', '_FlatAlt', '_Cat', '_Nest', '_Union', '_Column', '_Nesting', '_WithPageWidth', '_Annotated', '_Alter')  #44 (line in Coconut source)

    @_coconut_tco  #63 (line in Coconut source)
    def __mappend__(self: Doc, other: T.Any) -> Doc:  # pyright: ignore[reportGeneralTypeIssues]  #63 (line in Coconut source)
        return _coconut_tail_call_of(_Cat)(self, _doc(other))  #63 (line in Coconut source)


    @staticmethod  #65 (line in Coconut source)
    @_coconut_tco  #66 (line in Coconut source)
    def __mempty__() -> Doc:  #66 (line in Coconut source)
        return _coconut_tail_call_of(_Empty)()  #66 (line in Coconut source)


    @_coconut_tco  # type: ignore[override]  #68 (line in Coconut source)
    def __add__(self: Doc, other: T.Any) -> Doc:  # pyright: ignore[reportGeneralTypeIssues]  # type: ignore[override]  #68 (line in Coconut source)
        return _coconut_tail_call_of(_Cat)(self, _doc(other))  # type: ignore[override]  #68 (line in Coconut source)


    @_coconut_tco  #70 (line in Coconut source)
    def __radd__(self: Doc, other: T.Any) -> Doc:  # pyright: ignore[reportGeneralTypeIssues]  #70 (line in Coconut source)
        return _coconut_tail_call_of(_Cat)(_doc(other), self)  #70 (line in Coconut source)


    @_coconut_tco  #72 (line in Coconut source)
    def __fmap__(self: Doc, func: _coconut.typing.Callable[[T.Any], T.Any]) -> Doc:  # pyright: ignore[reportGeneralTypeIssues]  #72 (line in Coconut source)
        return _coconut_tail_call_of(reAnnotate)(func, self)  #72 (line in Coconut source)


    @_coconut_tco  #74 (line in Coconut source)
    def __str__(self: Doc) -> str:  # pyright: ignore[reportGeneralTypeIssues]  #74 (line in Coconut source)
        return _coconut_tail_call_of(renderString)(layoutPretty(defaultLayoutOptions, self))  #74 (line in Coconut source)


    def __show__(self: Doc) -> str:  # pyright: ignore[reportGeneralTypeIssues]  #76 (line in Coconut source)
        return str(self)  #76 (line in Coconut source)



_coconut_union_Doc.__name__ = _coconut_union_Doc.__qualname__ = _coconut_py_str('Doc')  #44 (line in Coconut source)
class _Fail(_coconut_union_Doc, _coconut.collections.namedtuple("_Fail", ()), _coconut.union_variant):  #48 (line in Coconut source)
    __slots__ = ()  #48 (line in Coconut source)
    _coconut_is_data = True  #48 (line in Coconut source)
    __match_args__ = ()  #48 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #48 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #48 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #48 (line in Coconut source)
    def __eq__(self, other):  #48 (line in Coconut source)
        return self.__class__ is other.__class__ and _coconut.tuple.__eq__(self, other)  #48 (line in Coconut source)
    def __hash__(self):  #48 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #48 (line in Coconut source)
    if not TYPE_CHECKING:  #48 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #48 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #48 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #48 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #48 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #48 (line in Coconut source)

class _Empty(_coconut_union_Doc, _coconut.collections.namedtuple("_Empty", ()), _coconut.union_variant):  #49 (line in Coconut source)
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

class _Text(_coconut_union_Doc, _coconut.typing.NamedTuple("_Text", [("text", 'str')]), _coconut.union_variant):  #50 (line in Coconut source)
    __slots__ = ()  #50 (line in Coconut source)
    _coconut_is_data = True  #50 (line in Coconut source)
    __match_args__ = ('text',)  #50 (line in Coconut source)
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
        if _coconut.namedtuple_fields_use_overrides: (text,) = _coconut.data_field_getters(1)  #50 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #50 (line in Coconut source)

class _Line(_coconut_union_Doc, _coconut.collections.namedtuple("_Line", ()), _coconut.union_variant):  #51 (line in Coconut source)
    __slots__ = ()  #51 (line in Coconut source)
    _coconut_is_data = True  #51 (line in Coconut source)
    __match_args__ = ()  #51 (line in Coconut source)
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
        __reduce__ = _coconut_data_reduce  #51 (line in Coconut source)

class _FlatAlt(_coconut_union_Doc, _coconut.typing.NamedTuple("_FlatAlt", [("default", 'T.Any'), ("flat", 'T.Any')]), _coconut.union_variant):  #52 (line in Coconut source)
    __slots__ = ()  #52 (line in Coconut source)
    _coconut_is_data = True  #52 (line in Coconut source)
    __match_args__ = ('default', 'flat')  #52 (line in Coconut source)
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
        if _coconut.namedtuple_fields_use_overrides: (default, flat,) = _coconut.data_field_getters(2)  #52 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #52 (line in Coconut source)

class _Cat(_coconut_union_Doc, _coconut.typing.NamedTuple("_Cat", [("left", 'T.Any'), ("right", 'T.Any')]), _coconut.union_variant):  #53 (line in Coconut source)
    __slots__ = ()  #53 (line in Coconut source)
    _coconut_is_data = True  #53 (line in Coconut source)
    __match_args__ = ('left', 'right')  #53 (line in Coconut source)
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
        if _coconut.namedtuple_fields_use_overrides: (left, right,) = _coconut.data_field_getters(2)  #53 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #53 (line in Coconut source)

class _Nest(_coconut_union_Doc, _coconut.typing.NamedTuple("_Nest", [("indent", 'int'), ("doc", 'T.Any')]), _coconut.union_variant):  #54 (line in Coconut source)
    __slots__ = ()  #54 (line in Coconut source)
    _coconut_is_data = True  #54 (line in Coconut source)
    __match_args__ = ('indent', 'doc')  #54 (line in Coconut source)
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
        if _coconut.namedtuple_fields_use_overrides: (indent, doc,) = _coconut.data_field_getters(2)  #54 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #54 (line in Coconut source)

class _Union(_coconut_union_Doc, _coconut.typing.NamedTuple("_Union", [("flat", 'T.Any'), ("broken", 'T.Any')]), _coconut.union_variant):  #55 (line in Coconut source)
    __slots__ = ()  #55 (line in Coconut source)
    _coconut_is_data = True  #55 (line in Coconut source)
    __match_args__ = ('flat', 'broken')  #55 (line in Coconut source)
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
        if _coconut.namedtuple_fields_use_overrides: (flat, broken,) = _coconut.data_field_getters(2)  #55 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #55 (line in Coconut source)

class _Column(_coconut_union_Doc, _coconut.typing.NamedTuple("_Column", [("func", '_coconut.typing.Callable[[int], T.Any]')]), _coconut.union_variant):  #56 (line in Coconut source)
    __slots__ = ()  #56 (line in Coconut source)
    _coconut_is_data = True  #56 (line in Coconut source)
    __match_args__ = ('func',)  #56 (line in Coconut source)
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
        if _coconut.namedtuple_fields_use_overrides: (func,) = _coconut.data_field_getters(1)  #56 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #56 (line in Coconut source)

class _Nesting(_coconut_union_Doc, _coconut.typing.NamedTuple("_Nesting", [("func", '_coconut.typing.Callable[[int], T.Any]')]), _coconut.union_variant):  #57 (line in Coconut source)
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

class _WithPageWidth(_coconut_union_Doc, _coconut.typing.NamedTuple("_WithPageWidth", [("func", '_coconut.typing.Callable[[T.Any], T.Any]')]), _coconut.union_variant):  #58 (line in Coconut source)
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

class _Annotated(_coconut_union_Doc, _coconut.typing.NamedTuple("_Annotated", [("ann", 'T.Any'), ("doc", 'T.Any')]), _coconut.union_variant):  #59 (line in Coconut source)
    __slots__ = ()  #59 (line in Coconut source)
    _coconut_is_data = True  #59 (line in Coconut source)
    __match_args__ = ('ann', 'doc')  #59 (line in Coconut source)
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
        if _coconut.namedtuple_fields_use_overrides: (ann, doc,) = _coconut.data_field_getters(2)  #59 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #59 (line in Coconut source)

class _Alter(_coconut_union_Doc, _coconut.typing.NamedTuple("_Alter", [("func", '_coconut.typing.Callable[[T.Any], _coconut.typing.Sequence[T.Any]]'), ("doc", 'T.Any')]), _coconut.union_variant):  #60 (line in Coconut source)
    __slots__ = ()  #60 (line in Coconut source)
    _coconut_is_data = True  #60 (line in Coconut source)
    __match_args__ = ('func', 'doc')  #60 (line in Coconut source)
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
        if _coconut.namedtuple_fields_use_overrides: (func, doc,) = _coconut.data_field_getters(2)  #60 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #60 (line in Coconut source)


if TYPE_CHECKING:  #44 (line in Coconut source)
    Doc = _Fail | _Empty | _Text | _Line | _FlatAlt | _Cat | _Nest | _Union | _Column | _Nesting | _WithPageWidth | _Annotated | _Alter  #44 (line in Coconut source)
else:  #44 (line in Coconut source)
    _coconut_union_Doc.__union_variants__ = (_Fail, _Empty, _Text, _Line, _FlatAlt, _Cat, _Nest, _Union, _Column, _Nesting, _WithPageWidth, _Annotated, _Alter)  #44 (line in Coconut source)
    Doc = _coconut_union_Doc  #44 (line in Coconut source)

@_coconut_tco  #79 (line in Coconut source)
def _doc(x: T.Any) -> Doc:  #79 (line in Coconut source)
    if (isinstance)(x, Doc):  #79 (line in Coconut source)
        return x  #79 (line in Coconut source)
    return _coconut_tail_call_of(pretty)(x)  #79 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_doc)  #79 (line in Coconut source)


def _cat(*docs: T.Any) -> Doc:  #82 (line in Coconut source)
    return ((reduce)(_Cat, (map)(_doc, docs)))  #82 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_cat)  #82 (line in Coconut source)


@_coconut_tco  #89 (line in Coconut source)
def _text(s: str) -> Doc:  #89 (line in Coconut source)
    if s:  #89 (line in Coconut source)
        return _coconut_tail_call_of(_Text)(s)  #89 (line in Coconut source)
    return _coconut_tail_call_of(_Empty)()  #89 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_text)  #89 (line in Coconut source)


@_coconut_tco  #92 (line in Coconut source)
def pretty(x: T.Any) -> Doc:  #92 (line in Coconut source)
    """
    pretty :: Pretty a => a -> Doc ann
    -- strs (split into lines), numbers, bools, None as (), lists (with
    --  list), tuples (with tupled), Maybe (Nothing is emptyDoc), and Docs;
    --  overridden by the __pretty__ method
    """  #98 (line in Coconut source)
    while True:  #92 (line in Coconut source)
        if (hasattr)(x, "__pretty__"):  #99 (line in Coconut source)
            return _coconut_tail_call_of(x.__pretty__)()  #100 (line in Coconut source)
        if (isinstance)(x, Doc):  #101 (line in Coconut source)
            return x  #102 (line in Coconut source)
        _coconut_case_match_to_0 = x  #103 (line in Coconut source)
        _coconut_case_match_check_0 = False  # type: _coconut.bool  #104 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_0, str):  #104 (line in Coconut source)
            _coconut_match_temp_0 = _coconut_self_match(str, _coconut_case_match_to_0)  # type: _coconut.bool  #104 (line in Coconut source)
            _coconut_case_match_check_0 = True  #104 (line in Coconut source)
        if _coconut_case_match_check_0:  #104 (line in Coconut source)
            _coconut_case_match_check_0 = False  #104 (line in Coconut source)
            if not _coconut_case_match_check_0:  #104 (line in Coconut source)
                if _coconut_match_temp_0:  #104 (line in Coconut source)
                    _coconut_case_match_check_0 = True  #104 (line in Coconut source)

            if not _coconut_case_match_check_0:  #104 (line in Coconut source)
                if not _coconut_match_temp_0:  #104 (line in Coconut source)
                    _coconut_match_temp_1 = _coconut.getattr(str, '__match_args__', ())  # type: _coconut.typing.Any  #104 (line in Coconut source)
                    if not _coconut.isinstance(_coconut_match_temp_1, _coconut.tuple):  #104 (line in Coconut source)
                        raise _coconut.TypeError("str.__match_args__ must be a tuple")  #104 (line in Coconut source)
                    if _coconut.len(_coconut_match_temp_1) < 0:  #104 (line in Coconut source)
                        raise _coconut.TypeError("too many positional args in class match (pattern requires 0; 'str' only supports %s)" % (_coconut.len(_coconut_match_temp_1),))  #104 (line in Coconut source)
                    _coconut_case_match_check_0 = True  #104 (line in Coconut source)


        if _coconut_case_match_check_0 is True:  #104 (line in Coconut source)
            return _coconut_tail_call_of((vsep))((map)(_text, x.split("\n")))  #105 (line in Coconut source)
        if _coconut_case_match_check_0 is False:  #110 (line in Coconut source)
            _coconut_case_match_check_0 = True  #110 (line in Coconut source)
            if _coconut_case_match_check_0:  #110 (line in Coconut source)
                _coconut_case_match_check_0 = False  #110 (line in Coconut source)
                if not _coconut_case_match_check_0:  #110 (line in Coconut source)
                    if _coconut.isinstance(_coconut_case_match_to_0, bool):  #110 (line in Coconut source)
                        _coconut_match_temp_2 = _coconut_self_match(bool, _coconut_case_match_to_0)  # type: _coconut.bool  #110 (line in Coconut source)
                        _coconut_case_match_check_0 = True  #110 (line in Coconut source)
                    if _coconut_case_match_check_0:  #110 (line in Coconut source)
                        _coconut_case_match_check_0 = False  #110 (line in Coconut source)
                        if not _coconut_case_match_check_0:  #110 (line in Coconut source)
                            if _coconut_match_temp_2:  #110 (line in Coconut source)
                                _coconut_case_match_check_0 = True  #110 (line in Coconut source)

                        if not _coconut_case_match_check_0:  #110 (line in Coconut source)
                            if not _coconut_match_temp_2:  #110 (line in Coconut source)
                                _coconut_match_temp_3 = _coconut.getattr(bool, '__match_args__', ())  # type: _coconut.typing.Any  #110 (line in Coconut source)
                                if not _coconut.isinstance(_coconut_match_temp_3, _coconut.tuple):  #110 (line in Coconut source)
                                    raise _coconut.TypeError("bool.__match_args__ must be a tuple")  #110 (line in Coconut source)
                                if _coconut.len(_coconut_match_temp_3) < 0:  #110 (line in Coconut source)
                                    raise _coconut.TypeError("too many positional args in class match (pattern requires 0; 'bool' only supports %s)" % (_coconut.len(_coconut_match_temp_3),))  #110 (line in Coconut source)
                                _coconut_case_match_check_0 = True  #110 (line in Coconut source)



                if not _coconut_case_match_check_0:  #110 (line in Coconut source)
                    if _coconut.isinstance(_coconut_case_match_to_0, int):  #110 (line in Coconut source)
                        _coconut_match_temp_4 = _coconut_self_match(int, _coconut_case_match_to_0)  # type: _coconut.bool  #110 (line in Coconut source)
                        _coconut_case_match_check_0 = True  #110 (line in Coconut source)
                    if _coconut_case_match_check_0:  #110 (line in Coconut source)
                        _coconut_case_match_check_0 = False  #110 (line in Coconut source)
                        if not _coconut_case_match_check_0:  #110 (line in Coconut source)
                            if _coconut_match_temp_4:  #110 (line in Coconut source)
                                _coconut_case_match_check_0 = True  #110 (line in Coconut source)

                        if not _coconut_case_match_check_0:  #110 (line in Coconut source)
                            if not _coconut_match_temp_4:  #110 (line in Coconut source)
                                _coconut_match_temp_5 = _coconut.getattr(int, '__match_args__', ())  # type: _coconut.typing.Any  #110 (line in Coconut source)
                                if not _coconut.isinstance(_coconut_match_temp_5, _coconut.tuple):  #110 (line in Coconut source)
                                    raise _coconut.TypeError("int.__match_args__ must be a tuple")  #110 (line in Coconut source)
                                if _coconut.len(_coconut_match_temp_5) < 0:  #110 (line in Coconut source)
                                    raise _coconut.TypeError("too many positional args in class match (pattern requires 0; 'int' only supports %s)" % (_coconut.len(_coconut_match_temp_5),))  #110 (line in Coconut source)
                                _coconut_case_match_check_0 = True  #110 (line in Coconut source)



                if not _coconut_case_match_check_0:  #110 (line in Coconut source)
                    if _coconut.isinstance(_coconut_case_match_to_0, float):  #110 (line in Coconut source)
                        _coconut_match_temp_6 = _coconut_self_match(float, _coconut_case_match_to_0)  # type: _coconut.bool  #110 (line in Coconut source)
                        _coconut_case_match_check_0 = True  #110 (line in Coconut source)
                    if _coconut_case_match_check_0:  #110 (line in Coconut source)
                        _coconut_case_match_check_0 = False  #110 (line in Coconut source)
                        if not _coconut_case_match_check_0:  #110 (line in Coconut source)
                            if _coconut_match_temp_6:  #110 (line in Coconut source)
                                _coconut_case_match_check_0 = True  #110 (line in Coconut source)

                        if not _coconut_case_match_check_0:  #110 (line in Coconut source)
                            if not _coconut_match_temp_6:  #110 (line in Coconut source)
                                _coconut_match_temp_7 = _coconut.getattr(float, '__match_args__', ())  # type: _coconut.typing.Any  #110 (line in Coconut source)
                                if not _coconut.isinstance(_coconut_match_temp_7, _coconut.tuple):  #110 (line in Coconut source)
                                    raise _coconut.TypeError("float.__match_args__ must be a tuple")  #110 (line in Coconut source)
                                if _coconut.len(_coconut_match_temp_7) < 0:  #110 (line in Coconut source)
                                    raise _coconut.TypeError("too many positional args in class match (pattern requires 0; 'float' only supports %s)" % (_coconut.len(_coconut_match_temp_7),))  #110 (line in Coconut source)
                                _coconut_case_match_check_0 = True  #110 (line in Coconut source)




            if _coconut_case_match_check_0 is True:  #110 (line in Coconut source)
                return _coconut_tail_call_of(_Text)(show(x))  #111 (line in Coconut source)
        if _coconut_case_match_check_0 is False:  #112 (line in Coconut source)
            if _coconut_case_match_to_0 is None:  #112 (line in Coconut source)
                _coconut_case_match_check_0 = True  #112 (line in Coconut source)
            if _coconut_case_match_check_0 is True:  #112 (line in Coconut source)
                return _coconut_tail_call_of(_Text)("()")  #113 (line in Coconut source)
        if _coconut_case_match_check_0 is False:  #114 (line in Coconut source)
            if TYPE_CHECKING:  #114 (line in Coconut source)
                y = _coconut_sentinel  #114 (line in Coconut source)
            _coconut_match_temp_8 = Just  #114 (line in Coconut source)
            if (TYPE_CHECKING or _coconut.isinstance(_coconut_case_match_to_0, _coconut_match_temp_8)):  #114 (line in Coconut source)
                _coconut_match_temp_9 = _coconut.getattr(_coconut_match_temp_8, "_coconut_is_data", False) or not TYPE_CHECKING and _coconut.isinstance(_coconut_match_temp_8, _coconut.tuple) and _coconut.all(_coconut.getattr(_coconut_x, "_coconut_is_data", False) for _coconut_x in _coconut_match_temp_8)  #114 (line in Coconut source)
                _coconut_case_match_check_0 = True  #114 (line in Coconut source)
            if _coconut_case_match_check_0:  #114 (line in Coconut source)
                _coconut_case_match_check_0 = False  #114 (line in Coconut source)
                if not _coconut_case_match_check_0 and not TYPE_CHECKING:  #114 (line in Coconut source)
                    _coconut_match_set_name_y = _coconut_sentinel  #114 (line in Coconut source)
                    if _coconut_match_temp_9:  #114 (line in Coconut source)
                        if TYPE_CHECKING:  #114 (line in Coconut source)
                            _coconut_match_temp_10 = _coconut_case_match_to_0  #114 (line in Coconut source)
                        else:  #114 (line in Coconut source)
                            _coconut_match_temp_10 = _coconut_tuple_getitem(_coconut_case_match_to_0, _coconut_all_fields)  #114 (line in Coconut source)
                        if _coconut.len(_coconut_match_temp_10) >= 1:  #114 (line in Coconut source)
                            _coconut_match_set_name_y = _coconut_match_temp_10[0]  #114 (line in Coconut source)
                            _coconut_match_temp_11 = (_coconut.len(_coconut_match_temp_10) <= 1 if _coconut.len(_coconut.getattr(_coconut_case_match_to_0, "__match_args__")) <= 1 else _coconut.len(_coconut_match_temp_10) <= _coconut.len(_coconut.getattr(_coconut_case_match_to_0, "__match_args__")) and _coconut.all(i in _coconut.getattr(_coconut_case_match_to_0, "_coconut_data_defaults", {}) and _coconut_match_temp_10[i] == _coconut.getattr(_coconut_case_match_to_0, "_coconut_data_defaults", {})[i] for i in _coconut.range(1, _coconut.len(_coconut.getattr(_coconut_case_match_to_0, "__match_args__"))))) if _coconut.hasattr(_coconut_case_match_to_0, "__match_args__") else _coconut.len(_coconut_match_temp_10) == 1  #114 (line in Coconut source)
                            if _coconut_match_temp_11:  #114 (line in Coconut source)
                                _coconut_case_match_check_0 = True  #114 (line in Coconut source)
                    if _coconut_case_match_check_0:  #114 (line in Coconut source)
                        if _coconut_match_set_name_y is not _coconut_sentinel:  #114 (line in Coconut source)
                            y = _coconut_match_set_name_y  #114 (line in Coconut source)

                if not _coconut_case_match_check_0:  #114 (line in Coconut source)
                    if not _coconut_match_temp_9:  #114 (line in Coconut source)
                        if TYPE_CHECKING:  #114 (line in Coconut source)
                            assert _coconut.isinstance(_coconut_case_match_to_0, Just)  #114 (line in Coconut source)
                            _coconut_match_temp_12 = _coconut_self_match(Just, _coconut_case_match_to_0)  # type: _coconut.bool  #114 (line in Coconut source)
                        else:  #114 (line in Coconut source)
                            _coconut_match_temp_12 = _coconut_self_match(Just, _coconut_case_match_to_0)  # type: _coconut.bool  #114 (line in Coconut source)
                        _coconut_case_match_check_0 = True  #114 (line in Coconut source)
                    if _coconut_case_match_check_0:  #114 (line in Coconut source)
                        _coconut_case_match_check_0 = False  #114 (line in Coconut source)
                        if not _coconut_case_match_check_0 and not TYPE_CHECKING:  #114 (line in Coconut source)
                            _coconut_match_set_name_y = _coconut_sentinel  #114 (line in Coconut source)
                            if _coconut_match_temp_12:  #114 (line in Coconut source)
                                _coconut_match_set_name_y = _coconut_case_match_to_0  #114 (line in Coconut source)
                                _coconut_case_match_check_0 = True  #114 (line in Coconut source)
                            if _coconut_case_match_check_0:  #114 (line in Coconut source)
                                if _coconut_match_set_name_y is not _coconut_sentinel:  #114 (line in Coconut source)
                                    y = _coconut_match_set_name_y  #114 (line in Coconut source)

                        if not _coconut_case_match_check_0:  #114 (line in Coconut source)
                            _coconut_match_set_name_y = _coconut_sentinel  #114 (line in Coconut source)
                            if not _coconut_match_temp_12:  #114 (line in Coconut source)
                                _coconut_match_temp_13 = _coconut.getattr(Just, '__match_args__', ())  # type: _coconut.typing.Any  #114 (line in Coconut source)
                                if not _coconut.isinstance(_coconut_match_temp_13, _coconut.tuple):  #114 (line in Coconut source)
                                    raise _coconut.TypeError("Just.__match_args__ must be a tuple")  #114 (line in Coconut source)
                                if _coconut.len(_coconut_match_temp_13) < 1:  #114 (line in Coconut source)
                                    raise _coconut.TypeError("too many positional args in class match (pattern requires 1; 'Just' only supports %s)" % (_coconut.len(_coconut_match_temp_13),))  #114 (line in Coconut source)
                                _coconut_match_temp_14 = _coconut.getattr(_coconut_case_match_to_0, _coconut_match_temp_13[0], _coconut_sentinel)  #114 (line in Coconut source)
                                if _coconut_match_temp_14 is not _coconut_sentinel:  #114 (line in Coconut source)
                                    _coconut_match_set_name_y = _coconut_match_temp_14  #114 (line in Coconut source)
                                    _coconut_case_match_check_0 = True  #114 (line in Coconut source)
                            if _coconut_case_match_check_0:  #114 (line in Coconut source)
                                if _coconut_match_set_name_y is not _coconut_sentinel:  #114 (line in Coconut source)
                                    y = _coconut_match_set_name_y  #114 (line in Coconut source)




            if _coconut_case_match_check_0 is True:  #114 (line in Coconut source)
                try:  #115 (line in Coconut source)
                    _coconut_tre_check_0 = pretty is _coconut_recursive_func_0  #115 (line in Coconut source)
                except _coconut.NameError:  #115 (line in Coconut source)
                    _coconut_tre_check_0 = False  #115 (line in Coconut source)
                if _coconut_tre_check_0:  #115 (line in Coconut source)
                    (x,) = (y,)  #115 (line in Coconut source)
                    continue  #115 (line in Coconut source)
                else:  #115 (line in Coconut source)
                    return _coconut_tail_call_of(pretty)(y)  #115 (line in Coconut source)

        if _coconut_case_match_check_0 is False:  #116 (line in Coconut source)
            _coconut_case_match_check_0 = True  #116 (line in Coconut source)
            if _coconut_case_match_check_0 and not (x == nothing):  #116 (line in Coconut source)
                _coconut_case_match_check_0 = False  #116 (line in Coconut source)
            if _coconut_case_match_check_0 is True:  #116 (line in Coconut source)
                if TYPE_CHECKING:  #116 (line in Coconut source)
                    assert x == nothing  #116 (line in Coconut source)
                return _coconut_tail_call_of(_Empty)()  #117 (line in Coconut source)
        if _coconut_case_match_check_0 is False:  #118 (line in Coconut source)
            _coconut_case_match_check_0 = True  #118 (line in Coconut source)
            if _coconut_case_match_check_0 and not (_is_plain_tuple(x)):  #118 (line in Coconut source)
                _coconut_case_match_check_0 = False  #118 (line in Coconut source)
            if _coconut_case_match_check_0 is True:  #118 (line in Coconut source)
                if TYPE_CHECKING:  #118 (line in Coconut source)
                    assert _is_plain_tuple(x)  #118 (line in Coconut source)
                return _coconut_tail_call_of((tupled))((map)(pretty, x))  #119 (line in Coconut source)
        if _coconut_case_match_check_0 is False:  #124 (line in Coconut source)
            _coconut_match_temp_15 = _builtins.list  #124 (line in Coconut source)
            if (TYPE_CHECKING or _coconut.isinstance(_coconut_case_match_to_0, _coconut_match_temp_15)):  #124 (line in Coconut source)
                _coconut_match_temp_16 = _coconut.getattr(_coconut_match_temp_15, "_coconut_is_data", False) or not TYPE_CHECKING and _coconut.isinstance(_coconut_match_temp_15, _coconut.tuple) and _coconut.all(_coconut.getattr(_coconut_x, "_coconut_is_data", False) for _coconut_x in _coconut_match_temp_15)  #124 (line in Coconut source)
                _coconut_case_match_check_0 = True  #124 (line in Coconut source)
            if _coconut_case_match_check_0:  #124 (line in Coconut source)
                _coconut_case_match_check_0 = False  #124 (line in Coconut source)
                if not _coconut_case_match_check_0 and not TYPE_CHECKING:  #124 (line in Coconut source)
                    if _coconut_match_temp_16:  #124 (line in Coconut source)
                        _coconut_match_temp_17 = (_coconut_tuple_len(_coconut_case_match_to_0) <= 0 if _coconut.len(_coconut.getattr(_coconut_case_match_to_0, "__match_args__")) <= 0 else _coconut_tuple_len(_coconut_case_match_to_0) <= _coconut.len(_coconut.getattr(_coconut_case_match_to_0, "__match_args__")) and _coconut.all(i in _coconut.getattr(_coconut_case_match_to_0, "_coconut_data_defaults", {}) and _coconut_tuple_getitem(_coconut_case_match_to_0, i) == _coconut.getattr(_coconut_case_match_to_0, "_coconut_data_defaults", {})[i] for i in _coconut.range(0, _coconut.len(_coconut.getattr(_coconut_case_match_to_0, "__match_args__"))))) if _coconut.hasattr(_coconut_case_match_to_0, "__match_args__") else _coconut_tuple_len(_coconut_case_match_to_0) == 0  #124 (line in Coconut source)
                        if _coconut_match_temp_17:  #124 (line in Coconut source)
                            _coconut_case_match_check_0 = True  #124 (line in Coconut source)

                if not _coconut_case_match_check_0:  #124 (line in Coconut source)
                    if not _coconut_match_temp_16:  #124 (line in Coconut source)
                        if TYPE_CHECKING:  #124 (line in Coconut source)
                            assert _coconut.isinstance(_coconut_case_match_to_0, _builtins.list)  #124 (line in Coconut source)
                            _coconut_match_temp_18 = _coconut_self_match(_builtins.list, _coconut_case_match_to_0)  # type: _coconut.bool  #124 (line in Coconut source)
                        else:  #124 (line in Coconut source)
                            _coconut_match_temp_18 = _coconut_self_match(_builtins.list, _coconut_case_match_to_0)  # type: _coconut.bool  #124 (line in Coconut source)
                        _coconut_case_match_check_0 = True  #124 (line in Coconut source)
                    if _coconut_case_match_check_0:  #124 (line in Coconut source)
                        _coconut_case_match_check_0 = False  #124 (line in Coconut source)
                        if not _coconut_case_match_check_0 and not TYPE_CHECKING:  #124 (line in Coconut source)
                            if _coconut_match_temp_18:  #124 (line in Coconut source)
                                _coconut_case_match_check_0 = True  #124 (line in Coconut source)

                        if not _coconut_case_match_check_0:  #124 (line in Coconut source)
                            if not _coconut_match_temp_18:  #124 (line in Coconut source)
                                _coconut_match_temp_19 = _coconut.getattr(_builtins.list, '__match_args__', ())  # type: _coconut.typing.Any  #124 (line in Coconut source)
                                if not _coconut.isinstance(_coconut_match_temp_19, _coconut.tuple):  #124 (line in Coconut source)
                                    raise _coconut.TypeError("_builtins.list.__match_args__ must be a tuple")  #124 (line in Coconut source)
                                if _coconut.len(_coconut_match_temp_19) < 0:  #124 (line in Coconut source)
                                    raise _coconut.TypeError("too many positional args in class match (pattern requires 0; '_builtins.list' only supports %s)" % (_coconut.len(_coconut_match_temp_19),))  #124 (line in Coconut source)
                                _coconut_case_match_check_0 = True  #124 (line in Coconut source)




            if _coconut_case_match_check_0 is True:  #124 (line in Coconut source)
                return _coconut_tail_call_of((align))((list)((map)(pretty, x)))  #125 (line in Coconut source)
        if _coconut_case_match_check_0 is False:  #131 (line in Coconut source)
            raise TypeError("no Pretty instance for {_coconut_format_0}".format(_coconut_format_0=(type(x).__name__)))  #132 (line in Coconut source)
        return None  #92 (line in Coconut source)

_coconut_recursive_func_0 = pretty  #92 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(pretty)  #92 (line in Coconut source)


@_coconut_tco  #135 (line in Coconut source)
def viaShow(x: T.Any) -> Doc:  #135 (line in Coconut source)
    """
    viaShow :: Show a => a -> Doc ann
    """  #138 (line in Coconut source)
    return _coconut_tail_call_of(pretty)(show(x))  #139 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(viaShow)  #135 (line in Coconut source)


unsafeViaShow = viaShow  #142 (line in Coconut source)

#: emptyDoc :: Doc ann
emptyDoc: Doc = _Empty()  #145 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #145 (line in Coconut source)

#: hardline :: Doc ann
#: -- a line break that is never flattened
hardline: Doc = _Line()  #149 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #149 (line in Coconut source)

#: line :: Doc ann
#: -- a line break, or a space when flattened
line: Doc = _FlatAlt(_Line(), _Text(" "))  #153 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #153 (line in Coconut source)

#: line' :: Doc ann
#: -- a line break, or nothing when flattened
line_: Doc = _FlatAlt(_Line(), _Empty())  #157 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #157 (line in Coconut source)

#: softline :: Doc ann
#: -- a space if the rest fits on the line, else a line break
softline: Doc = _Union(_Text(" "), _Line())  #161 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #161 (line in Coconut source)

#: softline' :: Doc ann
softline_: Doc = _Union(_Empty(), _Line())  #164 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #164 (line in Coconut source)


@_coconut_tco  #167 (line in Coconut source)
def group(doc: T.Any) -> Doc:  #167 (line in Coconut source)
    """
    group :: Doc ann -> Doc ann
    -- doc on one line (flattened) if it fits, else doc as is
    """  #171 (line in Coconut source)
    return _coconut_tail_call_of(_Union)(_doc(doc), _doc(doc))  #172 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(group)  #167 (line in Coconut source)


@_coconut_tco  #175 (line in Coconut source)
def flatAlt(default: T.Any, flat: T.Any) -> Doc:  #175 (line in Coconut source)
    """
    flatAlt :: Doc ann -> Doc ann -> Doc ann
    -- default, or flat when flattened by group
    """  #179 (line in Coconut source)
    return _coconut_tail_call_of(_FlatAlt)(_doc(default), _doc(flat))  #180 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(flatAlt)  #175 (line in Coconut source)


@_coconut_tco  #183 (line in Coconut source)
def nest(i: int, doc: T.Any) -> Doc:  #183 (line in Coconut source)
    """
    nest :: Int -> Doc ann -> Doc ann
    -- doc with its line breaks indented by i more
    """  #187 (line in Coconut source)
    if i == 0:  #188 (line in Coconut source)
        return _coconut_tail_call_of(_doc)(doc)  #188 (line in Coconut source)
    return _coconut_tail_call_of(_Nest)(i, _doc(doc))  #188 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(nest)  #183 (line in Coconut source)


@_coconut_tco  #191 (line in Coconut source)
def column(func: _coconut.typing.Callable[[int], T.Any]) -> Doc:  #191 (line in Coconut source)
    """
    column :: (Int -> Doc ann) -> Doc ann
    -- the doc for the current column
    """  #195 (line in Coconut source)
    return _coconut_tail_call_of(_Column)(_coconut_base_compose(func, (_doc, 0, False)))  #196 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(column)  #191 (line in Coconut source)


@_coconut_tco  #199 (line in Coconut source)
def nesting(func: _coconut.typing.Callable[[int], T.Any]) -> Doc:  #199 (line in Coconut source)
    """
    nesting :: (Int -> Doc ann) -> Doc ann
    -- the doc for the current nesting level
    """  #203 (line in Coconut source)
    return _coconut_tail_call_of(_Nesting)(_coconut_base_compose(func, (_doc, 0, False)))  #204 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(nesting)  #199 (line in Coconut source)


@_coconut_tco  #207 (line in Coconut source)
def pageWidth(func: _coconut.typing.Callable[[T.Any], T.Any]) -> Doc:  #207 (line in Coconut source)
    """
    pageWidth :: (PageWidth -> Doc ann) -> Doc ann
    """  #210 (line in Coconut source)
    return _coconut_tail_call_of(_WithPageWidth)(_coconut_base_compose(func, (_doc, 0, False)))  #211 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(pageWidth)  #207 (line in Coconut source)


@_coconut_tco  #214 (line in Coconut source)
def align(doc: T.Any) -> Doc:  #214 (line in Coconut source)
    """
    align :: Doc ann -> Doc ann
    -- doc with its nesting level set to the current column
    """  #218 (line in Coconut source)
    return _coconut_tail_call_of(column)(lambda k: nesting(lambda i: nest(k - i, doc)))  #219 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(align)  #214 (line in Coconut source)


@_coconut_tco  #222 (line in Coconut source)
def hang(i: int, doc: T.Any) -> Doc:  #222 (line in Coconut source)
    """
    hang :: Int -> Doc ann -> Doc ann
    -- doc aligned, with every line but the first indented by i
    """  #226 (line in Coconut source)
    return _coconut_tail_call_of(align)(nest(i, doc))  #227 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(hang)  #222 (line in Coconut source)


@_coconut_tco  #230 (line in Coconut source)
def indent(i: int, doc: T.Any) -> Doc:  #230 (line in Coconut source)
    """
    indent :: Int -> Doc ann -> Doc ann
    -- doc indented by i, starting at the current column
    """  #234 (line in Coconut source)
    return _coconut_tail_call_of(hang)(i, _cat(spaces(i), doc))  #235 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(indent)  #230 (line in Coconut source)


@_coconut_tco  #238 (line in Coconut source)
def spaces(n: int) -> Doc:  #238 (line in Coconut source)
    """
    -- (the prettyprinter Util's spaces) n spaces
    """  #241 (line in Coconut source)
    return _coconut_tail_call_of(_text)(" " * n)  #242 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(spaces)  #238 (line in Coconut source)


@_coconut_tco  #245 (line in Coconut source)
def width(doc: T.Any, func: _coconut.typing.Callable[[int], T.Any]) -> Doc:  #245 (line in Coconut source)
    """
    width :: Doc ann -> (Int -> Doc ann) -> Doc ann
    -- doc, followed by func of the width doc took up
    """  #249 (line in Coconut source)
    return _coconut_tail_call_of(column)(lambda start: _cat(doc, column(lambda end: func(end - start))))  #250 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(width)  #245 (line in Coconut source)


@_coconut_tco  #253 (line in Coconut source)
def fill(n: int, doc: T.Any) -> Doc:  #253 (line in Coconut source)
    """
    fill :: Int -> Doc ann -> Doc ann
    -- doc, padded with spaces to width n
    """  #257 (line in Coconut source)
    return _coconut_tail_call_of(width)(doc, lambda w: spaces(n - w))  #258 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fill)  #253 (line in Coconut source)


@_coconut_tco  #261 (line in Coconut source)
def fillBreak(n: int, doc: T.Any) -> Doc:  #261 (line in Coconut source)
    """
    fillBreak :: Int -> Doc ann -> Doc ann
    -- like fill, but with a line break (to indentation n) when doc is wider
    """  #265 (line in Coconut source)
    return _coconut_tail_call_of(width)(doc, lambda w: nest(n, line_) if w > n else spaces(n - w))  #266 (line in Coconut source)


# Combining docs:




if not TYPE_CHECKING: _coconut_lazy_annotate_def(fillBreak)  #261 (line in Coconut source)


@_coconut_tco  #275 (line in Coconut source)
def _coconut_op_U3c_U2b_U3e(x, y):  #275 (line in Coconut source)
    """
    (<+>) :: Doc ann -> Doc ann -> Doc ann
    -- x and y with a space between them
    """  #279 (line in Coconut source)
    return _coconut_tail_call_of(_cat)(x, " ", y)  #280 (line in Coconut source)



def concatWith(func: _coconut.typing.Callable[[Doc, Doc], Doc], docs: _coconut.typing.Iterable[T.Any]) -> Doc:  #283 (line in Coconut source)
    """
    concatWith :: Foldable t => (Doc ann -> Doc ann -> Doc ann) -> t (Doc ann) -> Doc ann
    """  #286 (line in Coconut source)
    _coconut_where_ds_0 = _builtins.list(map(_doc, docs))  #288 (line in Coconut source)


    return reduce(func, _coconut_where_ds_0) if _coconut_where_ds_0 else _Empty()  #287 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(concatWith)  #283 (line in Coconut source)


@_coconut_tco  #287 (line in Coconut source)
def hsep(docs: _coconut.typing.Iterable[T.Any]) -> Doc:  #291 (line in Coconut source)
    """
    hsep :: [Doc ann] -> Doc ann
    -- docs separated by spaces
    """  #295 (line in Coconut source)
    return _coconut_tail_call_of(concatWith)((_coconut_op_U3c_U2b_U3e), docs)  #296 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(hsep)  #291 (line in Coconut source)


@_coconut_tco  #299 (line in Coconut source)
def vsep(docs: _coconut.typing.Iterable[T.Any]) -> Doc:  #299 (line in Coconut source)
    """
    vsep :: [Doc ann] -> Doc ann
    -- docs separated by lines (spaces when grouped)
    """  #303 (line in Coconut source)
    return _coconut_tail_call_of(concatWith)(_coconut_complex_partial(_cat, {1: line}, 3, ()), docs)  #304 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(vsep)  #299 (line in Coconut source)


@_coconut_tco  #307 (line in Coconut source)
def fillSep(docs: _coconut.typing.Iterable[T.Any]) -> Doc:  #307 (line in Coconut source)
    """
    fillSep :: [Doc ann] -> Doc ann
    -- docs separated by softlines: as many on each line as fit
    """  #311 (line in Coconut source)
    return _coconut_tail_call_of(concatWith)(_coconut_complex_partial(_cat, {1: softline}, 3, ()), docs)  #312 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fillSep)  #307 (line in Coconut source)


@_coconut_tco  #315 (line in Coconut source)
def sep(docs: _coconut.typing.Iterable[T.Any]) -> Doc:  #315 (line in Coconut source)
    """
    sep :: [Doc ann] -> Doc ann
    -- hsep if it fits, else vsep
    """  #319 (line in Coconut source)
    return _coconut_tail_call_of((group))(vsep(docs))  #320 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(sep)  #315 (line in Coconut source)


@_coconut_tco  #323 (line in Coconut source)
def hcat(docs: _coconut.typing.Iterable[T.Any]) -> Doc:  #323 (line in Coconut source)
    """
    hcat :: [Doc ann] -> Doc ann
    """  #326 (line in Coconut source)
    return _coconut_tail_call_of(concatWith)(_Cat, docs)  #327 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(hcat)  #323 (line in Coconut source)


@_coconut_tco  #330 (line in Coconut source)
def vcat(docs: _coconut.typing.Iterable[T.Any]) -> Doc:  #330 (line in Coconut source)
    """
    vcat :: [Doc ann] -> Doc ann
    -- docs separated by line's (nothing when grouped)
    """  #334 (line in Coconut source)
    return _coconut_tail_call_of(concatWith)(_coconut_complex_partial(_cat, {1: line_}, 3, ()), docs)  #335 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(vcat)  #330 (line in Coconut source)


@_coconut_tco  #338 (line in Coconut source)
def fillCat(docs: _coconut.typing.Iterable[T.Any]) -> Doc:  #338 (line in Coconut source)
    """
    fillCat :: [Doc ann] -> Doc ann
    """  #341 (line in Coconut source)
    return _coconut_tail_call_of(concatWith)(_coconut_complex_partial(_cat, {1: softline_}, 3, ()), docs)  #342 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fillCat)  #338 (line in Coconut source)


@_coconut_tco  #345 (line in Coconut source)
def cat(docs: _coconut.typing.Iterable[T.Any]) -> Doc:  #345 (line in Coconut source)
    """
    cat :: [Doc ann] -> Doc ann
    -- hcat if it fits, else vcat
    """  #349 (line in Coconut source)
    return _coconut_tail_call_of((group))(vcat(docs))  #350 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(cat)  #345 (line in Coconut source)


def punctuate(p: T.Any, docs: _coconut.typing.Iterable[T.Any]) -> T.List[Doc]:  #353 (line in Coconut source)
    """
    punctuate :: Doc ann -> [Doc ann] -> [Doc ann]
    -- p appended to every doc but the last
    """  #357 (line in Coconut source)
    _coconut_where_ds_1 = _builtins.list(map(_doc, docs))  #359 (line in Coconut source)


    return [_cat(d, p) if i < len(_coconut_where_ds_1) - 1 else d for i, d in enumerate(_coconut_where_ds_1)]  #358 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(punctuate)  #353 (line in Coconut source)


@_coconut_tco  #358 (line in Coconut source)
def enclose(l: T.Any, r: T.Any, doc: T.Any) -> Doc:  #362 (line in Coconut source)
    """
    enclose :: Doc ann -> Doc ann -> Doc ann -> Doc ann
    """  #365 (line in Coconut source)
    return _coconut_tail_call_of(_cat)(l, doc, r)  #366 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(enclose)  #362 (line in Coconut source)


@_coconut_tco  #369 (line in Coconut source)
def surround(doc: T.Any, l: T.Any, r: T.Any) -> Doc:  #369 (line in Coconut source)
    """
    surround :: Doc ann -> Doc ann -> Doc ann -> Doc ann
    """  #372 (line in Coconut source)
    return _coconut_tail_call_of(_cat)(l, doc, r)  #373 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(surround)  #369 (line in Coconut source)


@_coconut_tco  #376 (line in Coconut source)
def encloseSep(l: T.Any, r: T.Any, s: T.Any, docs: _coconut.typing.Iterable[T.Any]) -> Doc:  #376 (line in Coconut source)
    """
    encloseSep :: Doc ann -> Doc ann -> Doc ann -> [Doc ann] -> Doc ann
    -- docs between l and r, with s before every doc but the first:
    --  "[1, 2, 3]" on one line, or with the separators lined up
    """  #381 (line in Coconut source)
    ds = _builtins.list(docs)  #382 (line in Coconut source)
    if len(ds) <= 1:  #383 (line in Coconut source)
        return _coconut_tail_call_of(_cat)(l, hcat(ds), r)  #384 (line in Coconut source)
    return _coconut_tail_call_of(_cat)(cat((_cat(sep_, d) for sep_, d in zip((l,) + (s,) * (len(ds) - 1), ds))), r)  #385 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(encloseSep)  #376 (line in Coconut source)


@_coconut_tco  #388 (line in Coconut source)
def list(docs: _coconut.typing.Iterable[T.Any]) -> Doc:  #388 (line in Coconut source)
    """
    list :: [Doc ann] -> Doc ann
    -- [a, b, c] on one line, or one item per line with leading commas
    """  #392 (line in Coconut source)
    return _coconut_tail_call_of((group))(encloseSep(flatAlt("[ ", "["), flatAlt(" ]", "]"), ", ", docs))  #393 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(list)  #388 (line in Coconut source)


@_coconut_tco  #396 (line in Coconut source)
def tupled(docs: _coconut.typing.Iterable[T.Any]) -> Doc:  #396 (line in Coconut source)
    """
    tupled :: [Doc ann] -> Doc ann
    -- (a, b, c) on one line, or one item per line with leading commas
    """  #400 (line in Coconut source)
    return _coconut_tail_call_of((group))(encloseSep(flatAlt("( ", "("), flatAlt(" )", ")"), ", ", docs))  #401 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(tupled)  #396 (line in Coconut source)


def plural(one: T.Any, many: T.Any, n: int) -> T.Any:  #404 (line in Coconut source)
    """
    plural :: (Num amount, Eq amount) => doc -> doc -> amount -> doc
    """  #407 (line in Coconut source)
    return one if n == 1 else many  #408 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(plural)  #404 (line in Coconut source)


@_coconut_tco  #411 (line in Coconut source)
def squotes(doc: T.Any) -> Doc:  #411 (line in Coconut source)
    return _coconut_tail_call_of(enclose)("'", "'", doc)  #411 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(squotes)  #411 (line in Coconut source)


@_coconut_tco  #412 (line in Coconut source)
def dquotes(doc: T.Any) -> Doc:  #412 (line in Coconut source)
    return _coconut_tail_call_of(enclose)('"', '"', doc)  #412 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(dquotes)  #412 (line in Coconut source)


@_coconut_tco  #413 (line in Coconut source)
def parens(doc: T.Any) -> Doc:  #413 (line in Coconut source)
    return _coconut_tail_call_of(enclose)("(", ")", doc)  #413 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(parens)  #413 (line in Coconut source)


@_coconut_tco  #414 (line in Coconut source)
def angles(doc: T.Any) -> Doc:  #414 (line in Coconut source)
    return _coconut_tail_call_of(enclose)("<", ">", doc)  #414 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(angles)  #414 (line in Coconut source)


@_coconut_tco  #415 (line in Coconut source)
def brackets(doc: T.Any) -> Doc:  #415 (line in Coconut source)
    return _coconut_tail_call_of(enclose)("[", "]", doc)  #415 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(brackets)  #415 (line in Coconut source)


@_coconut_tco  #416 (line in Coconut source)
def braces(doc: T.Any) -> Doc:  #416 (line in Coconut source)
    return _coconut_tail_call_of(enclose)("{", "}", doc)  #416 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(braces)  #416 (line in Coconut source)


lparen, rparen, langle, rangle, lbracket, rbracket, lbrace, rbrace = map(_Text, "()<>[]{}")  #419 (line in Coconut source)
squote, dquote, semi, colon, comma, space, dot, slash, backslash, equals, pipe = map(_Text, "'\";:, ./\\=|")  #420 (line in Coconut source)


# Annotations:


@_coconut_tco  #426 (line in Coconut source)
def annotate(ann: T.Any, doc: T.Any) -> Doc:  #426 (line in Coconut source)
    """
    annotate :: ann -> Doc ann -> Doc ann
    """  #429 (line in Coconut source)
    return _coconut_tail_call_of(_Annotated)(ann, _doc(doc))  #430 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(annotate)  #426 (line in Coconut source)


@_coconut_tco  #433 (line in Coconut source)
def alterAnnotations(func: _coconut.typing.Callable[[T.Any], _coconut.typing.Sequence[T.Any]], doc: T.Any) -> Doc:  #433 (line in Coconut source)
    """
    alterAnnotations :: (ann -> [ann']) -> Doc ann -> Doc ann'
    """  #436 (line in Coconut source)
    return _coconut_tail_call_of(_Alter)(func, _doc(doc))  #437 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(alterAnnotations)  #433 (line in Coconut source)


@_coconut_tco  #440 (line in Coconut source)
def unAnnotate(doc: T.Any) -> Doc:  #440 (line in Coconut source)
    """
    unAnnotate :: Doc ann -> Doc xxx
    """  #443 (line in Coconut source)
    return _coconut_tail_call_of(alterAnnotations)(const(()), doc)  #444 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(unAnnotate)  #440 (line in Coconut source)


@_coconut_tco  #447 (line in Coconut source)
def reAnnotate(func: _coconut.typing.Callable[[T.Any], T.Any], doc: T.Any) -> Doc:  #447 (line in Coconut source)
    """
    reAnnotate :: (ann -> ann') -> Doc ann -> Doc ann'
    """  #450 (line in Coconut source)
    return _coconut_tail_call_of(alterAnnotations)(lambda a: (func(a),), doc)  #451 (line in Coconut source)


# Layout:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(reAnnotate)  #447 (line in Coconut source)


class _coconut_union_PageWidth(_coconut.union_base):  #457 (line in Coconut source)
    """
    data PageWidth = AvailablePerLine Int Double | Unbounded
    """  #460 (line in Coconut source)
    __slots__ = ()  #457 (line in Coconut source)
    if TYPE_CHECKING:  #457 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[AvailablePerLine], _coconut.typing.Type[Unbounded]], ...]]'  #457 (line in Coconut source)
    else:  #457 (line in Coconut source)
        _coconut_union_variants = ('AvailablePerLine', 'Unbounded')  #457 (line in Coconut source)
_coconut_union_PageWidth.__name__ = _coconut_union_PageWidth.__qualname__ = _coconut_py_str('PageWidth')  #457 (line in Coconut source)
class AvailablePerLine(_coconut_union_PageWidth, _coconut.typing.NamedTuple("AvailablePerLine", [("lineLength", 'int'), ("ribbonFraction", 'float')]), _coconut.union_variant):  #461 (line in Coconut source)
    __slots__ = ()  #461 (line in Coconut source)
    _coconut_is_data = True  #461 (line in Coconut source)
    __match_args__ = ('lineLength', 'ribbonFraction')  #461 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #461 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #461 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #461 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #461 (line in Coconut source)
    def __eq__(self, other):  #461 (line in Coconut source)
        return self.__class__ is other.__class__ and _coconut.tuple.__eq__(self, other)  #461 (line in Coconut source)
    def __hash__(self):  #461 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #461 (line in Coconut source)
    if not TYPE_CHECKING:  #461 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #461 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #461 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #461 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #461 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (lineLength, ribbonFraction,) = _coconut.data_field_getters(2)  #461 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #461 (line in Coconut source)

class Unbounded(_coconut_union_PageWidth, _coconut.collections.namedtuple("Unbounded", ()), _coconut.union_variant):  #462 (line in Coconut source)
    __slots__ = ()  #462 (line in Coconut source)
    _coconut_is_data = True  #462 (line in Coconut source)
    __match_args__ = ()  #462 (line in Coconut source)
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
        __reduce__ = _coconut_data_reduce  #462 (line in Coconut source)



if TYPE_CHECKING:  #457 (line in Coconut source)
    PageWidth = AvailablePerLine | Unbounded  #457 (line in Coconut source)
else:  #457 (line in Coconut source)
    _coconut_union_PageWidth.__union_variants__ = (AvailablePerLine, Unbounded)  #457 (line in Coconut source)
    PageWidth = _coconut_union_PageWidth  #457 (line in Coconut source)

class LayoutOptions(_coconut.typing.NamedTuple("LayoutOptions", [("layoutPageWidth", 'PageWidth')])):  #465 (line in Coconut source)
    __slots__ = ()  #465 (line in Coconut source)
    _coconut_is_data = True  #465 (line in Coconut source)
    __match_args__ = ('layoutPageWidth',)  #465 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #465 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #465 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #465 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #465 (line in Coconut source)
    def __eq__(self, other):  #465 (line in Coconut source)
        return self.__class__ is other.__class__ and _coconut.tuple.__eq__(self, other)  #465 (line in Coconut source)
    def __hash__(self):  #465 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #465 (line in Coconut source)
    if not TYPE_CHECKING:  #465 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #465 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #465 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #465 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #465 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (layoutPageWidth,) = _coconut.data_field_getters(1)  #465 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #465 (line in Coconut source)


#: defaultLayoutOptions :: LayoutOptions
#: -- 80 columns
defaultLayoutOptions: LayoutOptions = LayoutOptions(AvailablePerLine(80, 1.0))  #469 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #469 (line in Coconut source)


class _coconut_union_SimpleDoc(_coconut.union_base):  #472 (line in Coconut source)
    """
    the elements of a SimpleDocStream, which here is a tuple of them
    """  #475 (line in Coconut source)
    __slots__ = ()  #472 (line in Coconut source)
    if TYPE_CHECKING:  #472 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[SText], _coconut.typing.Type[SLine], _coconut.typing.Type[SAnnPush], _coconut.typing.Type[SAnnPop]], ...]]'  #472 (line in Coconut source)
    else:  #472 (line in Coconut source)
        _coconut_union_variants = ('SText', 'SLine', 'SAnnPush', 'SAnnPop')  #472 (line in Coconut source)
_coconut_union_SimpleDoc.__name__ = _coconut_union_SimpleDoc.__qualname__ = _coconut_py_str('SimpleDoc')  #472 (line in Coconut source)
class SText(_coconut_union_SimpleDoc, _coconut.typing.NamedTuple("SText", [("text", 'str')]), _coconut.union_variant):  #476 (line in Coconut source)
    __slots__ = ()  #476 (line in Coconut source)
    _coconut_is_data = True  #476 (line in Coconut source)
    __match_args__ = ('text',)  #476 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #476 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #476 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #476 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #476 (line in Coconut source)
    def __eq__(self, other):  #476 (line in Coconut source)
        return self.__class__ is other.__class__ and _coconut.tuple.__eq__(self, other)  #476 (line in Coconut source)
    def __hash__(self):  #476 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #476 (line in Coconut source)
    if not TYPE_CHECKING:  #476 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #476 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #476 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #476 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #476 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (text,) = _coconut.data_field_getters(1)  #476 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #476 (line in Coconut source)

class SLine(_coconut_union_SimpleDoc, _coconut.typing.NamedTuple("SLine", [("indent", 'int')]), _coconut.union_variant):  #477 (line in Coconut source)
    __slots__ = ()  #477 (line in Coconut source)
    _coconut_is_data = True  #477 (line in Coconut source)
    __match_args__ = ('indent',)  #477 (line in Coconut source)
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
        if _coconut.namedtuple_fields_use_overrides: (indent,) = _coconut.data_field_getters(1)  #477 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #477 (line in Coconut source)

class SAnnPush(_coconut_union_SimpleDoc, _coconut.typing.NamedTuple("SAnnPush", [("ann", 'T.Any')]), _coconut.union_variant):  #478 (line in Coconut source)
    __slots__ = ()  #478 (line in Coconut source)
    _coconut_is_data = True  #478 (line in Coconut source)
    __match_args__ = ('ann',)  #478 (line in Coconut source)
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
        if _coconut.namedtuple_fields_use_overrides: (ann,) = _coconut.data_field_getters(1)  #478 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #478 (line in Coconut source)

class SAnnPop(_coconut_union_SimpleDoc, _coconut.collections.namedtuple("SAnnPop", ()), _coconut.union_variant):  #479 (line in Coconut source)
    __slots__ = ()  #479 (line in Coconut source)
    _coconut_is_data = True  #479 (line in Coconut source)
    __match_args__ = ()  #479 (line in Coconut source)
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
        __reduce__ = _coconut_data_reduce  #479 (line in Coconut source)



if TYPE_CHECKING:  #472 (line in Coconut source)
    SimpleDoc = SText | SLine | SAnnPush | SAnnPop  #472 (line in Coconut source)
else:  #472 (line in Coconut source)
    _coconut_union_SimpleDoc.__union_variants__ = (SText, SLine, SAnnPush, SAnnPop)  #472 (line in Coconut source)
    SimpleDoc = _coconut_union_SimpleDoc  #472 (line in Coconut source)

if TYPE_CHECKING:  #482 (line in Coconut source)
    SimpleDocStream: _coconut.typing.TypeAlias = 'T.Tuple[SimpleDoc, ...]'  #482 (line in Coconut source)
else:  #482 (line in Coconut source)
    SimpleDocStream = _coconut_type_alias('SimpleDocStream', 'T.Tuple[SimpleDoc, ...]', _coconut.globals())  #482 (line in Coconut source)



# The engine's stack is a linked list (item, rest) of these:
class _Item(_coconut.typing.NamedTuple("_Item", [("indent", 'int'), ("flat", 'bool'), ("alter", '_coconut.typing.Callable[[T.Any], _coconut.typing.Sequence[T.Any]]'), ("doc", 'Doc')])):  #486 (line in Coconut source)
    __slots__ = ()  #486 (line in Coconut source)
    _coconut_is_data = True  #486 (line in Coconut source)
    __match_args__ = ('indent', 'flat', 'alter', 'doc')  #486 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #486 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #486 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #486 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #486 (line in Coconut source)
    def __eq__(self, other):  #486 (line in Coconut source)
        return self.__class__ is other.__class__ and _coconut.tuple.__eq__(self, other)  #486 (line in Coconut source)
    def __hash__(self):  #486 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #486 (line in Coconut source)
    if not TYPE_CHECKING:  #486 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #486 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #486 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #486 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #486 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (indent, flat, alter, doc,) = _coconut.data_field_getters(4)  #486 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #486 (line in Coconut source)

class _Undo(_coconut.typing.NamedTuple("_Undo", [("count", 'int')])):  #487 (line in Coconut source)
    __slots__ = ()  #487 (line in Coconut source)
    _coconut_is_data = True  #487 (line in Coconut source)
    __match_args__ = ('count',)  #487 (line in Coconut source)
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
        if _coconut.namedtuple_fields_use_overrides: (count,) = _coconut.data_field_getters(1)  #487 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #487 (line in Coconut source)



def _single(ann: T.Any) -> _coconut.typing.Sequence[T.Any]:  #490 (line in Coconut source)
    return (ann,)  #490 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_single)  #490 (line in Coconut source)


def _limit(page: _coconut.typing.Optional[PageWidth], nl: int) -> float:  #493 (line in Coconut source)
    """The last column the current line may reach."""  #494 (line in Coconut source)
    _coconut_case_match_to_1 = page  #495 (line in Coconut source)
    _coconut_case_match_check_1 = False  # type: _coconut.bool  #496 (line in Coconut source)
    if TYPE_CHECKING:  #496 (line in Coconut source)
        w = _coconut_sentinel  #496 (line in Coconut source)
        r = _coconut_sentinel  #496 (line in Coconut source)
    _coconut_match_temp_20 = AvailablePerLine  #496 (line in Coconut source)
    if (TYPE_CHECKING or _coconut.isinstance(_coconut_case_match_to_1, _coconut_match_temp_20)):  #496 (line in Coconut source)
        _coconut_match_temp_21 = _coconut.getattr(_coconut_match_temp_20, "_coconut_is_data", False) or not TYPE_CHECKING and _coconut.isinstance(_coconut_match_temp_20, _coconut.tuple) and _coconut.all(_coconut.getattr(_coconut_x, "_coconut_is_data", False) for _coconut_x in _coconut_match_temp_20)  #496 (line in Coconut source)
        _coconut_case_match_check_1 = True  #496 (line in Coconut source)
    if _coconut_case_match_check_1:  #496 (line in Coconut source)
        _coconut_case_match_check_1 = False  #496 (line in Coconut source)
        if not _coconut_case_match_check_1:  #496 (line in Coconut source)
            _coconut_match_set_name_w = _coconut_sentinel  #496 (line in Coconut source)
            _coconut_match_set_name_r = _coconut_sentinel  #496 (line in Coconut source)
            if _coconut_match_temp_21:  #496 (line in Coconut source)
                if TYPE_CHECKING:  #496 (line in Coconut source)
                    assert _coconut.isinstance(_coconut_case_match_to_1, AvailablePerLine)  #496 (line in Coconut source)
                    _coconut_match_temp_22 = _coconut_case_match_to_1  #496 (line in Coconut source)
                else:  #496 (line in Coconut source)
                    _coconut_match_temp_22 = _coconut_tuple_getitem(_coconut_case_match_to_1, _coconut_all_fields)  #496 (line in Coconut source)
                if _coconut.len(_coconut_match_temp_22) >= 2:  #496 (line in Coconut source)
                    _coconut_match_set_name_w = _coconut_match_temp_22[0]  #496 (line in Coconut source)
                    _coconut_match_set_name_r = _coconut_match_temp_22[1]  #496 (line in Coconut source)
                    _coconut_match_temp_23 = (_coconut.len(_coconut_match_temp_22) <= 2 if _coconut.len(_coconut.getattr(_coconut_case_match_to_1, "__match_args__")) <= 2 else _coconut.len(_coconut_match_temp_22) <= _coconut.len(_coconut.getattr(_coconut_case_match_to_1, "__match_args__")) and _coconut.all(i in _coconut.getattr(_coconut_case_match_to_1, "_coconut_data_defaults", {}) and _coconut_match_temp_22[i] == _coconut.getattr(_coconut_case_match_to_1, "_coconut_data_defaults", {})[i] for i in _coconut.range(2, _coconut.len(_coconut.getattr(_coconut_case_match_to_1, "__match_args__"))))) if _coconut.hasattr(_coconut_case_match_to_1, "__match_args__") else _coconut.len(_coconut_match_temp_22) == 2  #496 (line in Coconut source)
                    if _coconut_match_temp_23:  #496 (line in Coconut source)
                        _coconut_case_match_check_1 = True  #496 (line in Coconut source)
            if _coconut_case_match_check_1:  #496 (line in Coconut source)
                if _coconut_match_set_name_w is not _coconut_sentinel:  #496 (line in Coconut source)
                    w = _coconut_match_set_name_w  #496 (line in Coconut source)
                if _coconut_match_set_name_r is not _coconut_sentinel:  #496 (line in Coconut source)
                    r = _coconut_match_set_name_r  #496 (line in Coconut source)

        if not _coconut_case_match_check_1 and not TYPE_CHECKING:  #496 (line in Coconut source)
            if not _coconut_match_temp_21:  #496 (line in Coconut source)
                _coconut_match_temp_24 = _coconut_self_match(AvailablePerLine, _coconut_case_match_to_1)  # type: _coconut.bool  #496 (line in Coconut source)
                _coconut_case_match_check_1 = True  #496 (line in Coconut source)
            if _coconut_case_match_check_1:  #496 (line in Coconut source)
                _coconut_case_match_check_1 = False  #496 (line in Coconut source)
                if not _coconut_case_match_check_1 and not TYPE_CHECKING:  #496 (line in Coconut source)
                    if _coconut_match_temp_24:  #496 (line in Coconut source)
                        raise _coconut.TypeError("too many positional args in class match (pattern requires 2; 'AvailablePerLine' only supports 1)")  #496 (line in Coconut source)
                        _coconut_case_match_check_1 = True  #496 (line in Coconut source)

                if not _coconut_case_match_check_1:  #496 (line in Coconut source)
                    _coconut_match_set_name_w = _coconut_sentinel  #496 (line in Coconut source)
                    _coconut_match_set_name_r = _coconut_sentinel  #496 (line in Coconut source)
                    if not _coconut_match_temp_24:  #496 (line in Coconut source)
                        _coconut_match_temp_25 = _coconut.getattr(AvailablePerLine, '__match_args__', ())  # type: _coconut.typing.Any  #496 (line in Coconut source)
                        if not _coconut.isinstance(_coconut_match_temp_25, _coconut.tuple):  #496 (line in Coconut source)
                            raise _coconut.TypeError("AvailablePerLine.__match_args__ must be a tuple")  #496 (line in Coconut source)
                        if _coconut.len(_coconut_match_temp_25) < 2:  #496 (line in Coconut source)
                            raise _coconut.TypeError("too many positional args in class match (pattern requires 2; 'AvailablePerLine' only supports %s)" % (_coconut.len(_coconut_match_temp_25),))  #496 (line in Coconut source)
                        _coconut_match_temp_26 = _coconut.getattr(_coconut_case_match_to_1, _coconut_match_temp_25[0], _coconut_sentinel)  #496 (line in Coconut source)
                        _coconut_match_temp_27 = _coconut.getattr(_coconut_case_match_to_1, _coconut_match_temp_25[1], _coconut_sentinel)  #496 (line in Coconut source)
                        if (_coconut_match_temp_26 is not _coconut_sentinel) and (_coconut_match_temp_27 is not _coconut_sentinel):  #496 (line in Coconut source)
                            _coconut_match_set_name_w = _coconut_match_temp_26  #496 (line in Coconut source)
                            _coconut_match_set_name_r = _coconut_match_temp_27  #496 (line in Coconut source)
                            _coconut_case_match_check_1 = True  #496 (line in Coconut source)
                    if _coconut_case_match_check_1:  #496 (line in Coconut source)
                        if _coconut_match_set_name_w is not _coconut_sentinel:  #496 (line in Coconut source)
                            w = _coconut_match_set_name_w  #496 (line in Coconut source)
                        if _coconut_match_set_name_r is not _coconut_sentinel:  #496 (line in Coconut source)
                            r = _coconut_match_set_name_r  #496 (line in Coconut source)




    if _coconut_case_match_check_1 is True:  #496 (line in Coconut source)
        return min(w, nl + max(0, min(w, _math.floor(w * r))))  #497 (line in Coconut source)
    if _coconut_case_match_check_1 is False:  #498 (line in Coconut source)
        return _math.inf  #499 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_limit)  #493 (line in Coconut source)


@_coconut_tco  #502 (line in Coconut source)
def _layout(page: _coconut.typing.Optional[PageWidth], doc: Doc) -> SimpleDocStream:  #502 (line in Coconut source)
# page is None for layoutCompact
    return _coconut_tail_call_of((_fix_trailing))(_best(page, 0, 0, (_Item(0, False, _single, doc), ()), ()))  #504 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_layout)  #502 (line in Coconut source)


@_coconut_tco  #507 (line in Coconut source)
def _best(page: _coconut.typing.Optional[PageWidth], nl: int, cc: int, stack: T.Any, out: T.Any) -> T.Any:  #507 (line in Coconut source)
    """Lay out the items on stack, consing the elements onto out (reversed)."""  #508 (line in Coconut source)
    while True:  #507 (line in Coconut source)
        if not stack:  #509 (line in Coconut source)
            return out  #510 (line in Coconut source)
        top, rest = stack  #511 (line in Coconut source)
        if (isinstance)(top, _Undo):  #512 (line in Coconut source)
            try:  #513 (line in Coconut source)
                _coconut_tre_check_0 = _best is _coconut_recursive_func_1  #513 (line in Coconut source)
            except _coconut.NameError:  #513 (line in Coconut source)
                _coconut_tre_check_0 = False  #513 (line in Coconut source)
            if _coconut_tre_check_0:  #513 (line in Coconut source)
                (page, nl, cc, stack, out,) = (page, nl, cc, rest, _cons_n(SAnnPop(), top.count, out),)  #513 (line in Coconut source)
                continue  #513 (line in Coconut source)
            else:  #513 (line in Coconut source)
                return _coconut_tail_call_of(_best)(page, nl, cc, rest, _cons_n(SAnnPop(), top.count, out))  #513 (line in Coconut source)

        return _coconut_tail_call_of(_best_item)(page, nl, cc, top, rest, out)  #514 (line in Coconut source)
        return None  #507 (line in Coconut source)


_coconut_recursive_func_1 = _best  #507 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_best)  #507 (line in Coconut source)


@_coconut_tco  #517 (line in Coconut source)
def _cons_n(x: T.Any, n: int, out: T.Any) -> T.Any:  #517 (line in Coconut source)
    while True:  #517 (line in Coconut source)
        if n == 0:  #517 (line in Coconut source)
            return out  #517 (line in Coconut source)
        try:  #517 (line in Coconut source)
            _coconut_tre_check_0 = _cons_n is _coconut_recursive_func_2  #517 (line in Coconut source)
        except _coconut.NameError:  #517 (line in Coconut source)
            _coconut_tre_check_0 = False  #517 (line in Coconut source)
        if _coconut_tre_check_0:  #517 (line in Coconut source)
            (x, n, out,) = (x, n - 1, (x, out),)  #517 (line in Coconut source)
            continue  #517 (line in Coconut source)
        else:  #517 (line in Coconut source)
            return _coconut_tail_call_of(_cons_n)(x, n - 1, (x, out))  #517 (line in Coconut source)
        return None  #517 (line in Coconut source)


_coconut_recursive_func_2 = _cons_n  #517 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_cons_n)  #517 (line in Coconut source)


def _push(item: _Item, doc: T.Any, rest: T.Any) -> T.Any:  #520 (line in Coconut source)
    return (item._replace(doc=doc), rest)  #520 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_push)  #520 (line in Coconut source)


@_coconut_tco  #523 (line in Coconut source)
def _best_item(page: _coconut.typing.Optional[PageWidth], nl: int, cc: int, item: _Item, rest: T.Any, out: T.Any) -> T.Any:  #523 (line in Coconut source)
    i, flat, alter, doc = item  #524 (line in Coconut source)
    _coconut_case_match_to_2 = doc  #525 (line in Coconut source)
    _coconut_case_match_check_2 = False  # type: _coconut.bool  #526 (line in Coconut source)
    _coconut_match_temp_28 = _Empty  #526 (line in Coconut source)
    if (TYPE_CHECKING or _coconut.isinstance(_coconut_case_match_to_2, _coconut_match_temp_28)):  #526 (line in Coconut source)
        _coconut_match_temp_29 = _coconut.getattr(_coconut_match_temp_28, "_coconut_is_data", False) or not TYPE_CHECKING and _coconut.isinstance(_coconut_match_temp_28, _coconut.tuple) and _coconut.all(_coconut.getattr(_coconut_x, "_coconut_is_data", False) for _coconut_x in _coconut_match_temp_28)  #526 (line in Coconut source)
        _coconut_case_match_check_2 = True  #526 (line in Coconut source)
    if _coconut_case_match_check_2:  #526 (line in Coconut source)
        _coconut_case_match_check_2 = False  #526 (line in Coconut source)
        if not _coconut_case_match_check_2:  #526 (line in Coconut source)
            if _coconut_match_temp_29:  #526 (line in Coconut source)
                if TYPE_CHECKING:  #526 (line in Coconut source)
                    assert _coconut.isinstance(_coconut_case_match_to_2, _Empty)  #526 (line in Coconut source)
                _coconut_match_temp_30 = (_coconut_tuple_len(_coconut_case_match_to_2) <= 0 if _coconut.len(_coconut.getattr(_coconut_case_match_to_2, "__match_args__")) <= 0 else _coconut_tuple_len(_coconut_case_match_to_2) <= _coconut.len(_coconut.getattr(_coconut_case_match_to_2, "__match_args__")) and _coconut.all(i in _coconut.getattr(_coconut_case_match_to_2, "_coconut_data_defaults", {}) and _coconut_tuple_getitem(_coconut_case_match_to_2, i) == _coconut.getattr(_coconut_case_match_to_2, "_coconut_data_defaults", {})[i] for i in _coconut.range(0, _coconut.len(_coconut.getattr(_coconut_case_match_to_2, "__match_args__"))))) if _coconut.hasattr(_coconut_case_match_to_2, "__match_args__") else _coconut_tuple_len(_coconut_case_match_to_2) == 0  #526 (line in Coconut source)
                if _coconut_match_temp_30:  #526 (line in Coconut source)
                    _coconut_case_match_check_2 = True  #526 (line in Coconut source)

        if not _coconut_case_match_check_2 and not TYPE_CHECKING:  #526 (line in Coconut source)
            if not _coconut_match_temp_29:  #526 (line in Coconut source)
                _coconut_match_temp_31 = _coconut_self_match(_Empty, _coconut_case_match_to_2)  # type: _coconut.bool  #526 (line in Coconut source)
                _coconut_case_match_check_2 = True  #526 (line in Coconut source)
            if _coconut_case_match_check_2:  #526 (line in Coconut source)
                _coconut_case_match_check_2 = False  #526 (line in Coconut source)
                if not _coconut_case_match_check_2 and not TYPE_CHECKING:  #526 (line in Coconut source)
                    if _coconut_match_temp_31:  #526 (line in Coconut source)
                        _coconut_case_match_check_2 = True  #526 (line in Coconut source)

                if not _coconut_case_match_check_2:  #526 (line in Coconut source)
                    if not _coconut_match_temp_31:  #526 (line in Coconut source)
                        _coconut_match_temp_32 = _coconut.getattr(_Empty, '__match_args__', ())  # type: _coconut.typing.Any  #526 (line in Coconut source)
                        if not _coconut.isinstance(_coconut_match_temp_32, _coconut.tuple):  #526 (line in Coconut source)
                            raise _coconut.TypeError("_Empty.__match_args__ must be a tuple")  #526 (line in Coconut source)
                        if _coconut.len(_coconut_match_temp_32) < 0:  #526 (line in Coconut source)
                            raise _coconut.TypeError("too many positional args in class match (pattern requires 0; '_Empty' only supports %s)" % (_coconut.len(_coconut_match_temp_32),))  #526 (line in Coconut source)
                        _coconut_case_match_check_2 = True  #526 (line in Coconut source)




    if _coconut_case_match_check_2 is True:  #526 (line in Coconut source)
        return _coconut_tail_call_of(_best)(page, nl, cc, rest, out)  #527 (line in Coconut source)
    if _coconut_case_match_check_2 is False:  #528 (line in Coconut source)
        if TYPE_CHECKING:  #528 (line in Coconut source)
            t = _coconut_sentinel  #528 (line in Coconut source)
        _coconut_match_temp_33 = _Text  #528 (line in Coconut source)
        if (TYPE_CHECKING or _coconut.isinstance(_coconut_case_match_to_2, _coconut_match_temp_33)):  #528 (line in Coconut source)
            _coconut_match_temp_34 = _coconut.getattr(_coconut_match_temp_33, "_coconut_is_data", False) or not TYPE_CHECKING and _coconut.isinstance(_coconut_match_temp_33, _coconut.tuple) and _coconut.all(_coconut.getattr(_coconut_x, "_coconut_is_data", False) for _coconut_x in _coconut_match_temp_33)  #528 (line in Coconut source)
            _coconut_case_match_check_2 = True  #528 (line in Coconut source)
        if _coconut_case_match_check_2:  #528 (line in Coconut source)
            _coconut_case_match_check_2 = False  #528 (line in Coconut source)
            if not _coconut_case_match_check_2:  #528 (line in Coconut source)
                _coconut_match_set_name_t = _coconut_sentinel  #528 (line in Coconut source)
                if _coconut_match_temp_34:  #528 (line in Coconut source)
                    if TYPE_CHECKING:  #528 (line in Coconut source)
                        assert _coconut.isinstance(_coconut_case_match_to_2, _Text)  #528 (line in Coconut source)
                        _coconut_match_temp_35 = _coconut_case_match_to_2  #528 (line in Coconut source)
                    else:  #528 (line in Coconut source)
                        _coconut_match_temp_35 = _coconut_tuple_getitem(_coconut_case_match_to_2, _coconut_all_fields)  #528 (line in Coconut source)
                    if _coconut.len(_coconut_match_temp_35) >= 1:  #528 (line in Coconut source)
                        _coconut_match_set_name_t = _coconut_match_temp_35[0]  #528 (line in Coconut source)
                        _coconut_match_temp_36 = (_coconut.len(_coconut_match_temp_35) <= 1 if _coconut.len(_coconut.getattr(_coconut_case_match_to_2, "__match_args__")) <= 1 else _coconut.len(_coconut_match_temp_35) <= _coconut.len(_coconut.getattr(_coconut_case_match_to_2, "__match_args__")) and _coconut.all(i in _coconut.getattr(_coconut_case_match_to_2, "_coconut_data_defaults", {}) and _coconut_match_temp_35[i] == _coconut.getattr(_coconut_case_match_to_2, "_coconut_data_defaults", {})[i] for i in _coconut.range(1, _coconut.len(_coconut.getattr(_coconut_case_match_to_2, "__match_args__"))))) if _coconut.hasattr(_coconut_case_match_to_2, "__match_args__") else _coconut.len(_coconut_match_temp_35) == 1  #528 (line in Coconut source)
                        if _coconut_match_temp_36:  #528 (line in Coconut source)
                            _coconut_case_match_check_2 = True  #528 (line in Coconut source)
                if _coconut_case_match_check_2:  #528 (line in Coconut source)
                    if _coconut_match_set_name_t is not _coconut_sentinel:  #528 (line in Coconut source)
                        t = _coconut_match_set_name_t  #528 (line in Coconut source)

            if not _coconut_case_match_check_2 and not TYPE_CHECKING:  #528 (line in Coconut source)
                if not _coconut_match_temp_34:  #528 (line in Coconut source)
                    _coconut_match_temp_37 = _coconut_self_match(_Text, _coconut_case_match_to_2)  # type: _coconut.bool  #528 (line in Coconut source)
                    _coconut_case_match_check_2 = True  #528 (line in Coconut source)
                if _coconut_case_match_check_2:  #528 (line in Coconut source)
                    _coconut_case_match_check_2 = False  #528 (line in Coconut source)
                    if not _coconut_case_match_check_2 and not TYPE_CHECKING:  #528 (line in Coconut source)
                        _coconut_match_set_name_t = _coconut_sentinel  #528 (line in Coconut source)
                        if _coconut_match_temp_37:  #528 (line in Coconut source)
                            _coconut_match_set_name_t = _coconut_case_match_to_2  #528 (line in Coconut source)
                            _coconut_case_match_check_2 = True  #528 (line in Coconut source)
                        if _coconut_case_match_check_2:  #528 (line in Coconut source)
                            if _coconut_match_set_name_t is not _coconut_sentinel:  #528 (line in Coconut source)
                                t = _coconut_match_set_name_t  #528 (line in Coconut source)

                    if not _coconut_case_match_check_2:  #528 (line in Coconut source)
                        _coconut_match_set_name_t = _coconut_sentinel  #528 (line in Coconut source)
                        if not _coconut_match_temp_37:  #528 (line in Coconut source)
                            _coconut_match_temp_38 = _coconut.getattr(_Text, '__match_args__', ())  # type: _coconut.typing.Any  #528 (line in Coconut source)
                            if not _coconut.isinstance(_coconut_match_temp_38, _coconut.tuple):  #528 (line in Coconut source)
                                raise _coconut.TypeError("_Text.__match_args__ must be a tuple")  #528 (line in Coconut source)
                            if _coconut.len(_coconut_match_temp_38) < 1:  #528 (line in Coconut source)
                                raise _coconut.TypeError("too many positional args in class match (pattern requires 1; '_Text' only supports %s)" % (_coconut.len(_coconut_match_temp_38),))  #528 (line in Coconut source)
                            _coconut_match_temp_39 = _coconut.getattr(_coconut_case_match_to_2, _coconut_match_temp_38[0], _coconut_sentinel)  #528 (line in Coconut source)
                            if _coconut_match_temp_39 is not _coconut_sentinel:  #528 (line in Coconut source)
                                _coconut_match_set_name_t = _coconut_match_temp_39  #528 (line in Coconut source)
                                _coconut_case_match_check_2 = True  #528 (line in Coconut source)
                        if _coconut_case_match_check_2:  #528 (line in Coconut source)
                            if _coconut_match_set_name_t is not _coconut_sentinel:  #528 (line in Coconut source)
                                t = _coconut_match_set_name_t  #528 (line in Coconut source)




        if _coconut_case_match_check_2 is True:  #528 (line in Coconut source)
            return _coconut_tail_call_of(_best)(page, nl, cc + len(t), rest, (SText(t), out))  #529 (line in Coconut source)
    if _coconut_case_match_check_2 is False:  #530 (line in Coconut source)
        _coconut_match_temp_40 = _Line  #530 (line in Coconut source)
        if (TYPE_CHECKING or _coconut.isinstance(_coconut_case_match_to_2, _coconut_match_temp_40)):  #530 (line in Coconut source)
            _coconut_match_temp_41 = _coconut.getattr(_coconut_match_temp_40, "_coconut_is_data", False) or not TYPE_CHECKING and _coconut.isinstance(_coconut_match_temp_40, _coconut.tuple) and _coconut.all(_coconut.getattr(_coconut_x, "_coconut_is_data", False) for _coconut_x in _coconut_match_temp_40)  #530 (line in Coconut source)
            _coconut_case_match_check_2 = True  #530 (line in Coconut source)
        if _coconut_case_match_check_2:  #530 (line in Coconut source)
            _coconut_case_match_check_2 = False  #530 (line in Coconut source)
            if not _coconut_case_match_check_2:  #530 (line in Coconut source)
                if _coconut_match_temp_41:  #530 (line in Coconut source)
                    if TYPE_CHECKING:  #530 (line in Coconut source)
                        assert _coconut.isinstance(_coconut_case_match_to_2, _Line)  #530 (line in Coconut source)
                    _coconut_match_temp_42 = (_coconut_tuple_len(_coconut_case_match_to_2) <= 0 if _coconut.len(_coconut.getattr(_coconut_case_match_to_2, "__match_args__")) <= 0 else _coconut_tuple_len(_coconut_case_match_to_2) <= _coconut.len(_coconut.getattr(_coconut_case_match_to_2, "__match_args__")) and _coconut.all(i in _coconut.getattr(_coconut_case_match_to_2, "_coconut_data_defaults", {}) and _coconut_tuple_getitem(_coconut_case_match_to_2, i) == _coconut.getattr(_coconut_case_match_to_2, "_coconut_data_defaults", {})[i] for i in _coconut.range(0, _coconut.len(_coconut.getattr(_coconut_case_match_to_2, "__match_args__"))))) if _coconut.hasattr(_coconut_case_match_to_2, "__match_args__") else _coconut_tuple_len(_coconut_case_match_to_2) == 0  #530 (line in Coconut source)
                    if _coconut_match_temp_42:  #530 (line in Coconut source)
                        _coconut_case_match_check_2 = True  #530 (line in Coconut source)

            if not _coconut_case_match_check_2 and not TYPE_CHECKING:  #530 (line in Coconut source)
                if not _coconut_match_temp_41:  #530 (line in Coconut source)
                    _coconut_match_temp_43 = _coconut_self_match(_Line, _coconut_case_match_to_2)  # type: _coconut.bool  #530 (line in Coconut source)
                    _coconut_case_match_check_2 = True  #530 (line in Coconut source)
                if _coconut_case_match_check_2:  #530 (line in Coconut source)
                    _coconut_case_match_check_2 = False  #530 (line in Coconut source)
                    if not _coconut_case_match_check_2 and not TYPE_CHECKING:  #530 (line in Coconut source)
                        if _coconut_match_temp_43:  #530 (line in Coconut source)
                            _coconut_case_match_check_2 = True  #530 (line in Coconut source)

                    if not _coconut_case_match_check_2:  #530 (line in Coconut source)
                        if not _coconut_match_temp_43:  #530 (line in Coconut source)
                            _coconut_match_temp_44 = _coconut.getattr(_Line, '__match_args__', ())  # type: _coconut.typing.Any  #530 (line in Coconut source)
                            if not _coconut.isinstance(_coconut_match_temp_44, _coconut.tuple):  #530 (line in Coconut source)
                                raise _coconut.TypeError("_Line.__match_args__ must be a tuple")  #530 (line in Coconut source)
                            if _coconut.len(_coconut_match_temp_44) < 0:  #530 (line in Coconut source)
                                raise _coconut.TypeError("too many positional args in class match (pattern requires 0; '_Line' only supports %s)" % (_coconut.len(_coconut_match_temp_44),))  #530 (line in Coconut source)
                            _coconut_case_match_check_2 = True  #530 (line in Coconut source)




        if _coconut_case_match_check_2 and not (not flat):  #530 (line in Coconut source)
            _coconut_case_match_check_2 = False  #530 (line in Coconut source)
        if _coconut_case_match_check_2 is True:  #530 (line in Coconut source)
            if TYPE_CHECKING:  #530 (line in Coconut source)
                assert not flat  #530 (line in Coconut source)
            return _coconut_tail_call_of(_best)(page, i, i, rest, (SLine(i), out))  #531 (line in Coconut source)
    if _coconut_case_match_check_2 is False:  #532 (line in Coconut source)
        if TYPE_CHECKING:  #532 (line in Coconut source)
            default = _coconut_sentinel  #532 (line in Coconut source)
            flat_doc = _coconut_sentinel  #532 (line in Coconut source)
        _coconut_match_temp_45 = _FlatAlt  #532 (line in Coconut source)
        if (TYPE_CHECKING or _coconut.isinstance(_coconut_case_match_to_2, _coconut_match_temp_45)):  #532 (line in Coconut source)
            _coconut_match_temp_46 = _coconut.getattr(_coconut_match_temp_45, "_coconut_is_data", False) or not TYPE_CHECKING and _coconut.isinstance(_coconut_match_temp_45, _coconut.tuple) and _coconut.all(_coconut.getattr(_coconut_x, "_coconut_is_data", False) for _coconut_x in _coconut_match_temp_45)  #532 (line in Coconut source)
            _coconut_case_match_check_2 = True  #532 (line in Coconut source)
        if _coconut_case_match_check_2:  #532 (line in Coconut source)
            _coconut_case_match_check_2 = False  #532 (line in Coconut source)
            if not _coconut_case_match_check_2:  #532 (line in Coconut source)
                _coconut_match_set_name_default = _coconut_sentinel  #532 (line in Coconut source)
                _coconut_match_set_name_flat_doc = _coconut_sentinel  #532 (line in Coconut source)
                if _coconut_match_temp_46:  #532 (line in Coconut source)
                    if TYPE_CHECKING:  #532 (line in Coconut source)
                        assert _coconut.isinstance(_coconut_case_match_to_2, _FlatAlt)  #532 (line in Coconut source)
                        _coconut_match_temp_47 = _coconut_case_match_to_2  #532 (line in Coconut source)
                    else:  #532 (line in Coconut source)
                        _coconut_match_temp_47 = _coconut_tuple_getitem(_coconut_case_match_to_2, _coconut_all_fields)  #532 (line in Coconut source)
                    if _coconut.len(_coconut_match_temp_47) >= 2:  #532 (line in Coconut source)
                        _coconut_match_set_name_default = _coconut_match_temp_47[0]  #532 (line in Coconut source)
                        _coconut_match_set_name_flat_doc = _coconut_match_temp_47[1]  #532 (line in Coconut source)
                        _coconut_match_temp_48 = (_coconut.len(_coconut_match_temp_47) <= 2 if _coconut.len(_coconut.getattr(_coconut_case_match_to_2, "__match_args__")) <= 2 else _coconut.len(_coconut_match_temp_47) <= _coconut.len(_coconut.getattr(_coconut_case_match_to_2, "__match_args__")) and _coconut.all(i in _coconut.getattr(_coconut_case_match_to_2, "_coconut_data_defaults", {}) and _coconut_match_temp_47[i] == _coconut.getattr(_coconut_case_match_to_2, "_coconut_data_defaults", {})[i] for i in _coconut.range(2, _coconut.len(_coconut.getattr(_coconut_case_match_to_2, "__match_args__"))))) if _coconut.hasattr(_coconut_case_match_to_2, "__match_args__") else _coconut.len(_coconut_match_temp_47) == 2  #532 (line in Coconut source)
                        if _coconut_match_temp_48:  #532 (line in Coconut source)
                            _coconut_case_match_check_2 = True  #532 (line in Coconut source)
                if _coconut_case_match_check_2:  #532 (line in Coconut source)
                    if _coconut_match_set_name_default is not _coconut_sentinel:  #532 (line in Coconut source)
                        default = _coconut_match_set_name_default  #532 (line in Coconut source)
                    if _coconut_match_set_name_flat_doc is not _coconut_sentinel:  #532 (line in Coconut source)
                        flat_doc = _coconut_match_set_name_flat_doc  #532 (line in Coconut source)

            if not _coconut_case_match_check_2 and not TYPE_CHECKING:  #532 (line in Coconut source)
                if not _coconut_match_temp_46:  #532 (line in Coconut source)
                    _coconut_match_temp_49 = _coconut_self_match(_FlatAlt, _coconut_case_match_to_2)  # type: _coconut.bool  #532 (line in Coconut source)
                    _coconut_case_match_check_2 = True  #532 (line in Coconut source)
                if _coconut_case_match_check_2:  #532 (line in Coconut source)
                    _coconut_case_match_check_2 = False  #532 (line in Coconut source)
                    if not _coconut_case_match_check_2 and not TYPE_CHECKING:  #532 (line in Coconut source)
                        if _coconut_match_temp_49:  #532 (line in Coconut source)
                            raise _coconut.TypeError("too many positional args in class match (pattern requires 2; '_FlatAlt' only supports 1)")  #532 (line in Coconut source)
                            _coconut_case_match_check_2 = True  #532 (line in Coconut source)

                    if not _coconut_case_match_check_2:  #532 (line in Coconut source)
                        _coconut_match_set_name_default = _coconut_sentinel  #532 (line in Coconut source)
                        _coconut_match_set_name_flat_doc = _coconut_sentinel  #532 (line in Coconut source)
                        if not _coconut_match_temp_49:  #532 (line in Coconut source)
                            _coconut_match_temp_50 = _coconut.getattr(_FlatAlt, '__match_args__', ())  # type: _coconut.typing.Any  #532 (line in Coconut source)
                            if not _coconut.isinstance(_coconut_match_temp_50, _coconut.tuple):  #532 (line in Coconut source)
                                raise _coconut.TypeError("_FlatAlt.__match_args__ must be a tuple")  #532 (line in Coconut source)
                            if _coconut.len(_coconut_match_temp_50) < 2:  #532 (line in Coconut source)
                                raise _coconut.TypeError("too many positional args in class match (pattern requires 2; '_FlatAlt' only supports %s)" % (_coconut.len(_coconut_match_temp_50),))  #532 (line in Coconut source)
                            _coconut_match_temp_51 = _coconut.getattr(_coconut_case_match_to_2, _coconut_match_temp_50[0], _coconut_sentinel)  #532 (line in Coconut source)
                            _coconut_match_temp_52 = _coconut.getattr(_coconut_case_match_to_2, _coconut_match_temp_50[1], _coconut_sentinel)  #532 (line in Coconut source)
                            if (_coconut_match_temp_51 is not _coconut_sentinel) and (_coconut_match_temp_52 is not _coconut_sentinel):  #532 (line in Coconut source)
                                _coconut_match_set_name_default = _coconut_match_temp_51  #532 (line in Coconut source)
                                _coconut_match_set_name_flat_doc = _coconut_match_temp_52  #532 (line in Coconut source)
                                _coconut_case_match_check_2 = True  #532 (line in Coconut source)
                        if _coconut_case_match_check_2:  #532 (line in Coconut source)
                            if _coconut_match_set_name_default is not _coconut_sentinel:  #532 (line in Coconut source)
                                default = _coconut_match_set_name_default  #532 (line in Coconut source)
                            if _coconut_match_set_name_flat_doc is not _coconut_sentinel:  #532 (line in Coconut source)
                                flat_doc = _coconut_match_set_name_flat_doc  #532 (line in Coconut source)




        if _coconut_case_match_check_2 is True:  #532 (line in Coconut source)
            return _coconut_tail_call_of(_best)(page, nl, cc, _push(item, flat_doc if flat else default, rest), out)  #533 (line in Coconut source)
    if _coconut_case_match_check_2 is False:  #534 (line in Coconut source)
        if TYPE_CHECKING:  #534 (line in Coconut source)
            left = _coconut_sentinel  #534 (line in Coconut source)
            right = _coconut_sentinel  #534 (line in Coconut source)
        _coconut_match_temp_53 = _Cat  #534 (line in Coconut source)
        if (TYPE_CHECKING or _coconut.isinstance(_coconut_case_match_to_2, _coconut_match_temp_53)):  #534 (line in Coconut source)
            _coconut_match_temp_54 = _coconut.getattr(_coconut_match_temp_53, "_coconut_is_data", False) or not TYPE_CHECKING and _coconut.isinstance(_coconut_match_temp_53, _coconut.tuple) and _coconut.all(_coconut.getattr(_coconut_x, "_coconut_is_data", False) for _coconut_x in _coconut_match_temp_53)  #534 (line in Coconut source)
            _coconut_case_match_check_2 = True  #534 (line in Coconut source)
        if _coconut_case_match_check_2:  #534 (line in Coconut source)
            _coconut_case_match_check_2 = False  #534 (line in Coconut source)
            if not _coconut_case_match_check_2:  #534 (line in Coconut source)
                _coconut_match_set_name_left = _coconut_sentinel  #534 (line in Coconut source)
                _coconut_match_set_name_right = _coconut_sentinel  #534 (line in Coconut source)
                if _coconut_match_temp_54:  #534 (line in Coconut source)
                    if TYPE_CHECKING:  #534 (line in Coconut source)
                        assert _coconut.isinstance(_coconut_case_match_to_2, _Cat)  #534 (line in Coconut source)
                        _coconut_match_temp_55 = _coconut_case_match_to_2  #534 (line in Coconut source)
                    else:  #534 (line in Coconut source)
                        _coconut_match_temp_55 = _coconut_tuple_getitem(_coconut_case_match_to_2, _coconut_all_fields)  #534 (line in Coconut source)
                    if _coconut.len(_coconut_match_temp_55) >= 2:  #534 (line in Coconut source)
                        _coconut_match_set_name_left = _coconut_match_temp_55[0]  #534 (line in Coconut source)
                        _coconut_match_set_name_right = _coconut_match_temp_55[1]  #534 (line in Coconut source)
                        _coconut_match_temp_56 = (_coconut.len(_coconut_match_temp_55) <= 2 if _coconut.len(_coconut.getattr(_coconut_case_match_to_2, "__match_args__")) <= 2 else _coconut.len(_coconut_match_temp_55) <= _coconut.len(_coconut.getattr(_coconut_case_match_to_2, "__match_args__")) and _coconut.all(i in _coconut.getattr(_coconut_case_match_to_2, "_coconut_data_defaults", {}) and _coconut_match_temp_55[i] == _coconut.getattr(_coconut_case_match_to_2, "_coconut_data_defaults", {})[i] for i in _coconut.range(2, _coconut.len(_coconut.getattr(_coconut_case_match_to_2, "__match_args__"))))) if _coconut.hasattr(_coconut_case_match_to_2, "__match_args__") else _coconut.len(_coconut_match_temp_55) == 2  #534 (line in Coconut source)
                        if _coconut_match_temp_56:  #534 (line in Coconut source)
                            _coconut_case_match_check_2 = True  #534 (line in Coconut source)
                if _coconut_case_match_check_2:  #534 (line in Coconut source)
                    if _coconut_match_set_name_left is not _coconut_sentinel:  #534 (line in Coconut source)
                        left = _coconut_match_set_name_left  #534 (line in Coconut source)
                    if _coconut_match_set_name_right is not _coconut_sentinel:  #534 (line in Coconut source)
                        right = _coconut_match_set_name_right  #534 (line in Coconut source)

            if not _coconut_case_match_check_2 and not TYPE_CHECKING:  #534 (line in Coconut source)
                if not _coconut_match_temp_54:  #534 (line in Coconut source)
                    _coconut_match_temp_57 = _coconut_self_match(_Cat, _coconut_case_match_to_2)  # type: _coconut.bool  #534 (line in Coconut source)
                    _coconut_case_match_check_2 = True  #534 (line in Coconut source)
                if _coconut_case_match_check_2:  #534 (line in Coconut source)
                    _coconut_case_match_check_2 = False  #534 (line in Coconut source)
                    if not _coconut_case_match_check_2 and not TYPE_CHECKING:  #534 (line in Coconut source)
                        if _coconut_match_temp_57:  #534 (line in Coconut source)
                            raise _coconut.TypeError("too many positional args in class match (pattern requires 2; '_Cat' only supports 1)")  #534 (line in Coconut source)
                            _coconut_case_match_check_2 = True  #534 (line in Coconut source)

                    if not _coconut_case_match_check_2:  #534 (line in Coconut source)
                        _coconut_match_set_name_left = _coconut_sentinel  #534 (line in Coconut source)
                        _coconut_match_set_name_right = _coconut_sentinel  #534 (line in Coconut source)
                        if not _coconut_match_temp_57:  #534 (line in Coconut source)
                            _coconut_match_temp_58 = _coconut.getattr(_Cat, '__match_args__', ())  # type: _coconut.typing.Any  #534 (line in Coconut source)
                            if not _coconut.isinstance(_coconut_match_temp_58, _coconut.tuple):  #534 (line in Coconut source)
                                raise _coconut.TypeError("_Cat.__match_args__ must be a tuple")  #534 (line in Coconut source)
                            if _coconut.len(_coconut_match_temp_58) < 2:  #534 (line in Coconut source)
                                raise _coconut.TypeError("too many positional args in class match (pattern requires 2; '_Cat' only supports %s)" % (_coconut.len(_coconut_match_temp_58),))  #534 (line in Coconut source)
                            _coconut_match_temp_59 = _coconut.getattr(_coconut_case_match_to_2, _coconut_match_temp_58[0], _coconut_sentinel)  #534 (line in Coconut source)
                            _coconut_match_temp_60 = _coconut.getattr(_coconut_case_match_to_2, _coconut_match_temp_58[1], _coconut_sentinel)  #534 (line in Coconut source)
                            if (_coconut_match_temp_59 is not _coconut_sentinel) and (_coconut_match_temp_60 is not _coconut_sentinel):  #534 (line in Coconut source)
                                _coconut_match_set_name_left = _coconut_match_temp_59  #534 (line in Coconut source)
                                _coconut_match_set_name_right = _coconut_match_temp_60  #534 (line in Coconut source)
                                _coconut_case_match_check_2 = True  #534 (line in Coconut source)
                        if _coconut_case_match_check_2:  #534 (line in Coconut source)
                            if _coconut_match_set_name_left is not _coconut_sentinel:  #534 (line in Coconut source)
                                left = _coconut_match_set_name_left  #534 (line in Coconut source)
                            if _coconut_match_set_name_right is not _coconut_sentinel:  #534 (line in Coconut source)
                                right = _coconut_match_set_name_right  #534 (line in Coconut source)




        if _coconut_case_match_check_2 is True:  #534 (line in Coconut source)
            return _coconut_tail_call_of(_best)(page, nl, cc, _push(item, left, _push(item, right, rest)), out)  #535 (line in Coconut source)
    if _coconut_case_match_check_2 is False:  #536 (line in Coconut source)
        if TYPE_CHECKING:  #536 (line in Coconut source)
            j = _coconut_sentinel  #536 (line in Coconut source)
            nested = _coconut_sentinel  #536 (line in Coconut source)
        _coconut_match_temp_61 = _Nest  #536 (line in Coconut source)
        if (TYPE_CHECKING or _coconut.isinstance(_coconut_case_match_to_2, _coconut_match_temp_61)):  #536 (line in Coconut source)
            _coconut_match_temp_62 = _coconut.getattr(_coconut_match_temp_61, "_coconut_is_data", False) or not TYPE_CHECKING and _coconut.isinstance(_coconut_match_temp_61, _coconut.tuple) and _coconut.all(_coconut.getattr(_coconut_x, "_coconut_is_data", False) for _coconut_x in _coconut_match_temp_61)  #536 (line in Coconut source)
            _coconut_case_match_check_2 = True  #536 (line in Coconut source)
        if _coconut_case_match_check_2:  #536 (line in Coconut source)
            _coconut_case_match_check_2 = False  #536 (line in Coconut source)
            if not _coconut_case_match_check_2:  #536 (line in Coconut source)
                _coconut_match_set_name_j = _coconut_sentinel  #536 (line in Coconut source)
                _coconut_match_set_name_nested = _coconut_sentinel  #536 (line in Coconut source)
                if _coconut_match_temp_62:  #536 (line in Coconut source)
                    if TYPE_CHECKING:  #536 (line in Coconut source)
                        assert _coconut.isinstance(_coconut_case_match_to_2, _Nest)  #536 (line in Coconut source)
                        _coconut_match_temp_63 = _coconut_case_match_to_2  #536 (line in Coconut source)
                    else:  #536 (line in Coconut source)
                        _coconut_match_temp_63 = _coconut_tuple_getitem(_coconut_case_match_to_2, _coconut_all_fields)  #536 (line in Coconut source)
                    if _coconut.len(_coconut_match_temp_63) >= 2:  #536 (line in Coconut source)
                        _coconut_match_set_name_j = _coconut_match_temp_63[0]  #536 (line in Coconut source)
                        _coconut_match_set_name_nested = _coconut_match_temp_63[1]  #536 (line in Coconut source)
                        _coconut_match_temp_64 = (_coconut.len(_coconut_match_temp_63) <= 2 if _coconut.len(_coconut.getattr(_coconut_case_match_to_2, "__match_args__")) <= 2 else _coconut.len(_coconut_match_temp_63) <= _coconut.len(_coconut.getattr(_coconut_case_match_to_2, "__match_args__")) and _coconut.all(i in _coconut.getattr(_coconut_case_match_to_2, "_coconut_data_defaults", {}) and _coconut_match_temp_63[i] == _coconut.getattr(_coconut_case_match_to_2, "_coconut_data_defaults", {})[i] for i in _coconut.range(2, _coconut.len(_coconut.getattr(_coconut_case_match_to_2, "__match_args__"))))) if _coconut.hasattr(_coconut_case_match_to_2, "__match_args__") else _coconut.len(_coconut_match_temp_63) == 2  #536 (line in Coconut source)
                        if _coconut_match_temp_64:  #536 (line in Coconut source)
                            _coconut_case_match_check_2 = True  #536 (line in Coconut source)
                if _coconut_case_match_check_2:  #536 (line in Coconut source)
                    if _coconut_match_set_name_j is not _coconut_sentinel:  #536 (line in Coconut source)
                        j = _coconut_match_set_name_j  #536 (line in Coconut source)
                    if _coconut_match_set_name_nested is not _coconut_sentinel:  #536 (line in Coconut source)
                        nested = _coconut_match_set_name_nested  #536 (line in Coconut source)

            if not _coconut_case_match_check_2 and not TYPE_CHECKING:  #536 (line in Coconut source)
                if not _coconut_match_temp_62:  #536 (line in Coconut source)
                    _coconut_match_temp_65 = _coconut_self_match(_Nest, _coconut_case_match_to_2)  # type: _coconut.bool  #536 (line in Coconut source)
                    _coconut_case_match_check_2 = True  #536 (line in Coconut source)
                if _coconut_case_match_check_2:  #536 (line in Coconut source)
                    _coconut_case_match_check_2 = False  #536 (line in Coconut source)
                    if not _coconut_case_match_check_2 and not TYPE_CHECKING:  #536 (line in Coconut source)
                        if _coconut_match_temp_65:  #536 (line in Coconut source)
                            raise _coconut.TypeError("too many positional args in class match (pattern requires 2; '_Nest' only supports 1)")  #536 (line in Coconut source)
                            _coconut_case_match_check_2 = True  #536 (line in Coconut source)

                    if not _coconut_case_match_check_2:  #536 (line in Coconut source)
                        _coconut_match_set_name_j = _coconut_sentinel  #536 (line in Coconut source)
                        _coconut_match_set_name_nested = _coconut_sentinel  #536 (line in Coconut source)
                        if not _coconut_match_temp_65:  #536 (line in Coconut source)
                            _coconut_match_temp_66 = _coconut.getattr(_Nest, '__match_args__', ())  # type: _coconut.typing.Any  #536 (line in Coconut source)
                            if not _coconut.isinstance(_coconut_match_temp_66, _coconut.tuple):  #536 (line in Coconut source)
                                raise _coconut.TypeError("_Nest.__match_args__ must be a tuple")  #536 (line in Coconut source)
                            if _coconut.len(_coconut_match_temp_66) < 2:  #536 (line in Coconut source)
                                raise _coconut.TypeError("too many positional args in class match (pattern requires 2; '_Nest' only supports %s)" % (_coconut.len(_coconut_match_temp_66),))  #536 (line in Coconut source)
                            _coconut_match_temp_67 = _coconut.getattr(_coconut_case_match_to_2, _coconut_match_temp_66[0], _coconut_sentinel)  #536 (line in Coconut source)
                            _coconut_match_temp_68 = _coconut.getattr(_coconut_case_match_to_2, _coconut_match_temp_66[1], _coconut_sentinel)  #536 (line in Coconut source)
                            if (_coconut_match_temp_67 is not _coconut_sentinel) and (_coconut_match_temp_68 is not _coconut_sentinel):  #536 (line in Coconut source)
                                _coconut_match_set_name_j = _coconut_match_temp_67  #536 (line in Coconut source)
                                _coconut_match_set_name_nested = _coconut_match_temp_68  #536 (line in Coconut source)
                                _coconut_case_match_check_2 = True  #536 (line in Coconut source)
                        if _coconut_case_match_check_2:  #536 (line in Coconut source)
                            if _coconut_match_set_name_j is not _coconut_sentinel:  #536 (line in Coconut source)
                                j = _coconut_match_set_name_j  #536 (line in Coconut source)
                            if _coconut_match_set_name_nested is not _coconut_sentinel:  #536 (line in Coconut source)
                                nested = _coconut_match_set_name_nested  #536 (line in Coconut source)




        if _coconut_case_match_check_2 is True:  #536 (line in Coconut source)
            return _coconut_tail_call_of(_best)(page, nl, cc, (_Item(i if page is None else i + j, flat, alter, nested), rest), out)  #537 (line in Coconut source)
    if _coconut_case_match_check_2 is False:  #538 (line in Coconut source)
        if TYPE_CHECKING:  #538 (line in Coconut source)
            x = _coconut_sentinel  #538 (line in Coconut source)
            y = _coconut_sentinel  #538 (line in Coconut source)
        _coconut_match_temp_69 = _Union  #538 (line in Coconut source)
        if (TYPE_CHECKING or _coconut.isinstance(_coconut_case_match_to_2, _coconut_match_temp_69)):  #538 (line in Coconut source)
            _coconut_match_temp_70 = _coconut.getattr(_coconut_match_temp_69, "_coconut_is_data", False) or not TYPE_CHECKING and _coconut.isinstance(_coconut_match_temp_69, _coconut.tuple) and _coconut.all(_coconut.getattr(_coconut_x, "_coconut_is_data", False) for _coconut_x in _coconut_match_temp_69)  #538 (line in Coconut source)
            _coconut_case_match_check_2 = True  #538 (line in Coconut source)
        if _coconut_case_match_check_2:  #538 (line in Coconut source)
            _coconut_case_match_check_2 = False  #538 (line in Coconut source)
            if not _coconut_case_match_check_2:  #538 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  #538 (line in Coconut source)
                _coconut_match_set_name_y = _coconut_sentinel  #538 (line in Coconut source)
                if _coconut_match_temp_70:  #538 (line in Coconut source)
                    if TYPE_CHECKING:  #538 (line in Coconut source)
                        assert _coconut.isinstance(_coconut_case_match_to_2, _Union)  #538 (line in Coconut source)
                        _coconut_match_temp_71 = _coconut_case_match_to_2  #538 (line in Coconut source)
                    else:  #538 (line in Coconut source)
                        _coconut_match_temp_71 = _coconut_tuple_getitem(_coconut_case_match_to_2, _coconut_all_fields)  #538 (line in Coconut source)
                    if _coconut.len(_coconut_match_temp_71) >= 2:  #538 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_71[0]  #538 (line in Coconut source)
                        _coconut_match_set_name_y = _coconut_match_temp_71[1]  #538 (line in Coconut source)
                        _coconut_match_temp_72 = (_coconut.len(_coconut_match_temp_71) <= 2 if _coconut.len(_coconut.getattr(_coconut_case_match_to_2, "__match_args__")) <= 2 else _coconut.len(_coconut_match_temp_71) <= _coconut.len(_coconut.getattr(_coconut_case_match_to_2, "__match_args__")) and _coconut.all(i in _coconut.getattr(_coconut_case_match_to_2, "_coconut_data_defaults", {}) and _coconut_match_temp_71[i] == _coconut.getattr(_coconut_case_match_to_2, "_coconut_data_defaults", {})[i] for i in _coconut.range(2, _coconut.len(_coconut.getattr(_coconut_case_match_to_2, "__match_args__"))))) if _coconut.hasattr(_coconut_case_match_to_2, "__match_args__") else _coconut.len(_coconut_match_temp_71) == 2  #538 (line in Coconut source)
                        if _coconut_match_temp_72:  #538 (line in Coconut source)
                            _coconut_case_match_check_2 = True  #538 (line in Coconut source)
                if _coconut_case_match_check_2:  #538 (line in Coconut source)
                    if _coconut_match_set_name_x is not _coconut_sentinel:  #538 (line in Coconut source)
                        x = _coconut_match_set_name_x  #538 (line in Coconut source)
                    if _coconut_match_set_name_y is not _coconut_sentinel:  #538 (line in Coconut source)
                        y = _coconut_match_set_name_y  #538 (line in Coconut source)

            if not _coconut_case_match_check_2 and not TYPE_CHECKING:  #538 (line in Coconut source)
                if not _coconut_match_temp_70:  #538 (line in Coconut source)
                    _coconut_match_temp_73 = _coconut_self_match(_Union, _coconut_case_match_to_2)  # type: _coconut.bool  #538 (line in Coconut source)
                    _coconut_case_match_check_2 = True  #538 (line in Coconut source)
                if _coconut_case_match_check_2:  #538 (line in Coconut source)
                    _coconut_case_match_check_2 = False  #538 (line in Coconut source)
                    if not _coconut_case_match_check_2 and not TYPE_CHECKING:  #538 (line in Coconut source)
                        if _coconut_match_temp_73:  #538 (line in Coconut source)
                            raise _coconut.TypeError("too many positional args in class match (pattern requires 2; '_Union' only supports 1)")  #538 (line in Coconut source)
                            _coconut_case_match_check_2 = True  #538 (line in Coconut source)

                    if not _coconut_case_match_check_2:  #538 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_sentinel  #538 (line in Coconut source)
                        _coconut_match_set_name_y = _coconut_sentinel  #538 (line in Coconut source)
                        if not _coconut_match_temp_73:  #538 (line in Coconut source)
                            _coconut_match_temp_74 = _coconut.getattr(_Union, '__match_args__', ())  # type: _coconut.typing.Any  #538 (line in Coconut source)
                            if not _coconut.isinstance(_coconut_match_temp_74, _coconut.tuple):  #538 (line in Coconut source)
                                raise _coconut.TypeError("_Union.__match_args__ must be a tuple")  #538 (line in Coconut source)
                            if _coconut.len(_coconut_match_temp_74) < 2:  #538 (line in Coconut source)
                                raise _coconut.TypeError("too many positional args in class match (pattern requires 2; '_Union' only supports %s)" % (_coconut.len(_coconut_match_temp_74),))  #538 (line in Coconut source)
                            _coconut_match_temp_75 = _coconut.getattr(_coconut_case_match_to_2, _coconut_match_temp_74[0], _coconut_sentinel)  #538 (line in Coconut source)
                            _coconut_match_temp_76 = _coconut.getattr(_coconut_case_match_to_2, _coconut_match_temp_74[1], _coconut_sentinel)  #538 (line in Coconut source)
                            if (_coconut_match_temp_75 is not _coconut_sentinel) and (_coconut_match_temp_76 is not _coconut_sentinel):  #538 (line in Coconut source)
                                _coconut_match_set_name_x = _coconut_match_temp_75  #538 (line in Coconut source)
                                _coconut_match_set_name_y = _coconut_match_temp_76  #538 (line in Coconut source)
                                _coconut_case_match_check_2 = True  #538 (line in Coconut source)
                        if _coconut_case_match_check_2:  #538 (line in Coconut source)
                            if _coconut_match_set_name_x is not _coconut_sentinel:  #538 (line in Coconut source)
                                x = _coconut_match_set_name_x  #538 (line in Coconut source)
                            if _coconut_match_set_name_y is not _coconut_sentinel:  #538 (line in Coconut source)
                                y = _coconut_match_set_name_y  #538 (line in Coconut source)




        if _coconut_case_match_check_2 is True:  #538 (line in Coconut source)
            return _coconut_tail_call_of(_best)(page, nl, cc, _push(item, x, rest) if flat else _choose(page, nl, cc, item, x, y, rest), out)  #539 (line in Coconut source)
    if _coconut_case_match_check_2 is False:  #540 (line in Coconut source)
        if TYPE_CHECKING:  #540 (line in Coconut source)
            at_column = _coconut_sentinel  #540 (line in Coconut source)
        _coconut_match_temp_77 = _Column  #540 (line in Coconut source)
        if (TYPE_CHECKING or _coconut.isinstance(_coconut_case_match_to_2, _coconut_match_temp_77)):  #540 (line in Coconut source)
            _coconut_match_temp_78 = _coconut.getattr(_coconut_match_temp_77, "_coconut_is_data", False) or not TYPE_CHECKING and _coconut.isinstance(_coconut_match_temp_77, _coconut.tuple) and _coconut.all(_coconut.getattr(_coconut_x, "_coconut_is_data", False) for _coconut_x in _coconut_match_temp_77)  #540 (line in Coconut source)
            _coconut_case_match_check_2 = True  #540 (line in Coconut source)
        if _coconut_case_match_check_2:  #540 (line in Coconut source)
            _coconut_case_match_check_2 = False  #540 (line in Coconut source)
            if not _coconut_case_match_check_2:  #540 (line in Coconut source)
                _coconut_match_set_name_at_column = _coconut_sentinel  #540 (line in Coconut source)
                if _coconut_match_temp_78:  #540 (line in Coconut source)
                    if TYPE_CHECKING:  #540 (line in Coconut source)
                        assert _coconut.isinstance(_coconut_case_match_to_2, _Column)  #540 (line in Coconut source)
                        _coconut_match_temp_79 = _coconut_case_match_to_2  #540 (line in Coconut source)
                    else:  #540 (line in Coconut source)
                        _coconut_match_temp_79 = _coconut_tuple_getitem(_coconut_case_match_to_2, _coconut_all_fields)  #540 (line in Coconut source)
                    if _coconut.len(_coconut_match_temp_79) >= 1:  #540 (line in Coconut source)
                        _coconut_match_set_name_at_column = _coconut_match_temp_79[0]  #540 (line in Coconut source)
                        _coconut_match_temp_80 = (_coconut.len(_coconut_match_temp_79) <= 1 if _coconut.len(_coconut.getattr(_coconut_case_match_to_2, "__match_args__")) <= 1 else _coconut.len(_coconut_match_temp_79) <= _coconut.len(_coconut.getattr(_coconut_case_match_to_2, "__match_args__")) and _coconut.all(i in _coconut.getattr(_coconut_case_match_to_2, "_coconut_data_defaults", {}) and _coconut_match_temp_79[i] == _coconut.getattr(_coconut_case_match_to_2, "_coconut_data_defaults", {})[i] for i in _coconut.range(1, _coconut.len(_coconut.getattr(_coconut_case_match_to_2, "__match_args__"))))) if _coconut.hasattr(_coconut_case_match_to_2, "__match_args__") else _coconut.len(_coconut_match_temp_79) == 1  #540 (line in Coconut source)
                        if _coconut_match_temp_80:  #540 (line in Coconut source)
                            _coconut_case_match_check_2 = True  #540 (line in Coconut source)
                if _coconut_case_match_check_2:  #540 (line in Coconut source)
                    if _coconut_match_set_name_at_column is not _coconut_sentinel:  #540 (line in Coconut source)
                        at_column = _coconut_match_set_name_at_column  #540 (line in Coconut source)

            if not _coconut_case_match_check_2 and not TYPE_CHECKING:  #540 (line in Coconut source)
                if not _coconut_match_temp_78:  #540 (line in Coconut source)
                    _coconut_match_temp_81 = _coconut_self_match(_Column, _coconut_case_match_to_2)  # type: _coconut.bool  #540 (line in Coconut source)
                    _coconut_case_match_check_2 = True  #540 (line in Coconut source)
                if _coconut_case_match_check_2:  #540 (line in Coconut source)
                    _coconut_case_match_check_2 = False  #540 (line in Coconut source)
                    if not _coconut_case_match_check_2 and not TYPE_CHECKING:  #540 (line in Coconut source)
                        _coconut_match_set_name_at_column = _coconut_sentinel  #540 (line in Coconut source)
                        if _coconut_match_temp_81:  #540 (line in Coconut source)
                            _coconut_match_set_name_at_column = _coconut_case_match_to_2  #540 (line in Coconut source)
                            _coconut_case_match_check_2 = True  #540 (line in Coconut source)
                        if _coconut_case_match_check_2:  #540 (line in Coconut source)
                            if _coconut_match_set_name_at_column is not _coconut_sentinel:  #540 (line in Coconut source)
                                at_column = _coconut_match_set_name_at_column  #540 (line in Coconut source)

                    if not _coconut_case_match_check_2:  #540 (line in Coconut source)
                        _coconut_match_set_name_at_column = _coconut_sentinel  #540 (line in Coconut source)
                        if not _coconut_match_temp_81:  #540 (line in Coconut source)
                            _coconut_match_temp_82 = _coconut.getattr(_Column, '__match_args__', ())  # type: _coconut.typing.Any  #540 (line in Coconut source)
                            if not _coconut.isinstance(_coconut_match_temp_82, _coconut.tuple):  #540 (line in Coconut source)
                                raise _coconut.TypeError("_Column.__match_args__ must be a tuple")  #540 (line in Coconut source)
                            if _coconut.len(_coconut_match_temp_82) < 1:  #540 (line in Coconut source)
                                raise _coconut.TypeError("too many positional args in class match (pattern requires 1; '_Column' only supports %s)" % (_coconut.len(_coconut_match_temp_82),))  #540 (line in Coconut source)
                            _coconut_match_temp_83 = _coconut.getattr(_coconut_case_match_to_2, _coconut_match_temp_82[0], _coconut_sentinel)  #540 (line in Coconut source)
                            if _coconut_match_temp_83 is not _coconut_sentinel:  #540 (line in Coconut source)
                                _coconut_match_set_name_at_column = _coconut_match_temp_83  #540 (line in Coconut source)
                                _coconut_case_match_check_2 = True  #540 (line in Coconut source)
                        if _coconut_case_match_check_2:  #540 (line in Coconut source)
                            if _coconut_match_set_name_at_column is not _coconut_sentinel:  #540 (line in Coconut source)
                                at_column = _coconut_match_set_name_at_column  #540 (line in Coconut source)




        if _coconut_case_match_check_2 is True:  #540 (line in Coconut source)
            return _coconut_tail_call_of(_best)(page, nl, cc, _push(item, at_column(cc), rest), out)  #541 (line in Coconut source)
    if _coconut_case_match_check_2 is False:  #542 (line in Coconut source)
        if TYPE_CHECKING:  #542 (line in Coconut source)
            at_nesting = _coconut_sentinel  #542 (line in Coconut source)
        _coconut_match_temp_84 = _Nesting  #542 (line in Coconut source)
        if (TYPE_CHECKING or _coconut.isinstance(_coconut_case_match_to_2, _coconut_match_temp_84)):  #542 (line in Coconut source)
            _coconut_match_temp_85 = _coconut.getattr(_coconut_match_temp_84, "_coconut_is_data", False) or not TYPE_CHECKING and _coconut.isinstance(_coconut_match_temp_84, _coconut.tuple) and _coconut.all(_coconut.getattr(_coconut_x, "_coconut_is_data", False) for _coconut_x in _coconut_match_temp_84)  #542 (line in Coconut source)
            _coconut_case_match_check_2 = True  #542 (line in Coconut source)
        if _coconut_case_match_check_2:  #542 (line in Coconut source)
            _coconut_case_match_check_2 = False  #542 (line in Coconut source)
            if not _coconut_case_match_check_2:  #542 (line in Coconut source)
                _coconut_match_set_name_at_nesting = _coconut_sentinel  #542 (line in Coconut source)
                if _coconut_match_temp_85:  #542 (line in Coconut source)
                    if TYPE_CHECKING:  #542 (line in Coconut source)
                        assert _coconut.isinstance(_coconut_case_match_to_2, _Nesting)  #542 (line in Coconut source)
                        _coconut_match_temp_86 = _coconut_case_match_to_2  #542 (line in Coconut source)
                    else:  #542 (line in Coconut source)
                        _coconut_match_temp_86 = _coconut_tuple_getitem(_coconut_case_match_to_2, _coconut_all_fields)  #542 (line in Coconut source)
                    if _coconut.len(_coconut_match_temp_86) >= 1:  #542 (line in Coconut source)
                        _coconut_match_set_name_at_nesting = _coconut_match_temp_86[0]  #542 (line in Coconut source)
                        _coconut_match_temp_87 = (_coconut.len(_coconut_match_temp_86) <= 1 if _coconut.len(_coconut.getattr(_coconut_case_match_to_2, "__match_args__")) <= 1 else _coconut.len(_coconut_match_temp_86) <= _coconut.len(_coconut.getattr(_coconut_case_match_to_2, "__match_args__")) and _coconut.all(i in _coconut.getattr(_coconut_case_match_to_2, "_coconut_data_defaults", {}) and _coconut_match_temp_86[i] == _coconut.getattr(_coconut_case_match_to_2, "_coconut_data_defaults", {})[i] for i in _coconut.range(1, _coconut.len(_coconut.getattr(_coconut_case_match_to_2, "__match_args__"))))) if _coconut.hasattr(_coconut_case_match_to_2, "__match_args__") else _coconut.len(_coconut_match_temp_86) == 1  #542 (line in Coconut source)
                        if _coconut_match_temp_87:  #542 (line in Coconut source)
                            _coconut_case_match_check_2 = True  #542 (line in Coconut source)
                if _coconut_case_match_check_2:  #542 (line in Coconut source)
                    if _coconut_match_set_name_at_nesting is not _coconut_sentinel:  #542 (line in Coconut source)
                        at_nesting = _coconut_match_set_name_at_nesting  #542 (line in Coconut source)

            if not _coconut_case_match_check_2 and not TYPE_CHECKING:  #542 (line in Coconut source)
                if not _coconut_match_temp_85:  #542 (line in Coconut source)
                    _coconut_match_temp_88 = _coconut_self_match(_Nesting, _coconut_case_match_to_2)  # type: _coconut.bool  #542 (line in Coconut source)
                    _coconut_case_match_check_2 = True  #542 (line in Coconut source)
                if _coconut_case_match_check_2:  #542 (line in Coconut source)
                    _coconut_case_match_check_2 = False  #542 (line in Coconut source)
                    if not _coconut_case_match_check_2 and not TYPE_CHECKING:  #542 (line in Coconut source)
                        _coconut_match_set_name_at_nesting = _coconut_sentinel  #542 (line in Coconut source)
                        if _coconut_match_temp_88:  #542 (line in Coconut source)
                            _coconut_match_set_name_at_nesting = _coconut_case_match_to_2  #542 (line in Coconut source)
                            _coconut_case_match_check_2 = True  #542 (line in Coconut source)
                        if _coconut_case_match_check_2:  #542 (line in Coconut source)
                            if _coconut_match_set_name_at_nesting is not _coconut_sentinel:  #542 (line in Coconut source)
                                at_nesting = _coconut_match_set_name_at_nesting  #542 (line in Coconut source)

                    if not _coconut_case_match_check_2:  #542 (line in Coconut source)
                        _coconut_match_set_name_at_nesting = _coconut_sentinel  #542 (line in Coconut source)
                        if not _coconut_match_temp_88:  #542 (line in Coconut source)
                            _coconut_match_temp_89 = _coconut.getattr(_Nesting, '__match_args__', ())  # type: _coconut.typing.Any  #542 (line in Coconut source)
                            if not _coconut.isinstance(_coconut_match_temp_89, _coconut.tuple):  #542 (line in Coconut source)
                                raise _coconut.TypeError("_Nesting.__match_args__ must be a tuple")  #542 (line in Coconut source)
                            if _coconut.len(_coconut_match_temp_89) < 1:  #542 (line in Coconut source)
                                raise _coconut.TypeError("too many positional args in class match (pattern requires 1; '_Nesting' only supports %s)" % (_coconut.len(_coconut_match_temp_89),))  #542 (line in Coconut source)
                            _coconut_match_temp_90 = _coconut.getattr(_coconut_case_match_to_2, _coconut_match_temp_89[0], _coconut_sentinel)  #542 (line in Coconut source)
                            if _coconut_match_temp_90 is not _coconut_sentinel:  #542 (line in Coconut source)
                                _coconut_match_set_name_at_nesting = _coconut_match_temp_90  #542 (line in Coconut source)
                                _coconut_case_match_check_2 = True  #542 (line in Coconut source)
                        if _coconut_case_match_check_2:  #542 (line in Coconut source)
                            if _coconut_match_set_name_at_nesting is not _coconut_sentinel:  #542 (line in Coconut source)
                                at_nesting = _coconut_match_set_name_at_nesting  #542 (line in Coconut source)




        if _coconut_case_match_check_2 is True:  #542 (line in Coconut source)
            return _coconut_tail_call_of(_best)(page, nl, cc, _push(item, at_nesting(i), rest), out)  #543 (line in Coconut source)
    if _coconut_case_match_check_2 is False:  #544 (line in Coconut source)
        if TYPE_CHECKING:  #544 (line in Coconut source)
            at_width = _coconut_sentinel  #544 (line in Coconut source)
        _coconut_match_temp_91 = _WithPageWidth  #544 (line in Coconut source)
        if (TYPE_CHECKING or _coconut.isinstance(_coconut_case_match_to_2, _coconut_match_temp_91)):  #544 (line in Coconut source)
            _coconut_match_temp_92 = _coconut.getattr(_coconut_match_temp_91, "_coconut_is_data", False) or not TYPE_CHECKING and _coconut.isinstance(_coconut_match_temp_91, _coconut.tuple) and _coconut.all(_coconut.getattr(_coconut_x, "_coconut_is_data", False) for _coconut_x in _coconut_match_temp_91)  #544 (line in Coconut source)
            _coconut_case_match_check_2 = True  #544 (line in Coconut source)
        if _coconut_case_match_check_2:  #544 (line in Coconut source)
            _coconut_case_match_check_2 = False  #544 (line in Coconut source)
            if not _coconut_case_match_check_2:  #544 (line in Coconut source)
                _coconut_match_set_name_at_width = _coconut_sentinel  #544 (line in Coconut source)
                if _coconut_match_temp_92:  #544 (line in Coconut source)
                    if TYPE_CHECKING:  #544 (line in Coconut source)
                        assert _coconut.isinstance(_coconut_case_match_to_2, _WithPageWidth)  #544 (line in Coconut source)
                        _coconut_match_temp_93 = _coconut_case_match_to_2  #544 (line in Coconut source)
                    else:  #544 (line in Coconut source)
                        _coconut_match_temp_93 = _coconut_tuple_getitem(_coconut_case_match_to_2, _coconut_all_fields)  #544 (line in Coconut source)
                    if _coconut.len(_coconut_match_temp_93) >= 1:  #544 (line in Coconut source)
                        _coconut_match_set_name_at_width = _coconut_match_temp_93[0]  #544 (line in Coconut source)
                        _coconut_match_temp_94 = (_coconut.len(_coconut_match_temp_93) <= 1 if _coconut.len(_coconut.getattr(_coconut_case_match_to_2, "__match_args__")) <= 1 else _coconut.len(_coconut_match_temp_93) <= _coconut.len(_coconut.getattr(_coconut_case_match_to_2, "__match_args__")) and _coconut.all(i in _coconut.getattr(_coconut_case_match_to_2, "_coconut_data_defaults", {}) and _coconut_match_temp_93[i] == _coconut.getattr(_coconut_case_match_to_2, "_coconut_data_defaults", {})[i] for i in _coconut.range(1, _coconut.len(_coconut.getattr(_coconut_case_match_to_2, "__match_args__"))))) if _coconut.hasattr(_coconut_case_match_to_2, "__match_args__") else _coconut.len(_coconut_match_temp_93) == 1  #544 (line in Coconut source)
                        if _coconut_match_temp_94:  #544 (line in Coconut source)
                            _coconut_case_match_check_2 = True  #544 (line in Coconut source)
                if _coconut_case_match_check_2:  #544 (line in Coconut source)
                    if _coconut_match_set_name_at_width is not _coconut_sentinel:  #544 (line in Coconut source)
                        at_width = _coconut_match_set_name_at_width  #544 (line in Coconut source)

            if not _coconut_case_match_check_2 and not TYPE_CHECKING:  #544 (line in Coconut source)
                if not _coconut_match_temp_92:  #544 (line in Coconut source)
                    _coconut_match_temp_95 = _coconut_self_match(_WithPageWidth, _coconut_case_match_to_2)  # type: _coconut.bool  #544 (line in Coconut source)
                    _coconut_case_match_check_2 = True  #544 (line in Coconut source)
                if _coconut_case_match_check_2:  #544 (line in Coconut source)
                    _coconut_case_match_check_2 = False  #544 (line in Coconut source)
                    if not _coconut_case_match_check_2 and not TYPE_CHECKING:  #544 (line in Coconut source)
                        _coconut_match_set_name_at_width = _coconut_sentinel  #544 (line in Coconut source)
                        if _coconut_match_temp_95:  #544 (line in Coconut source)
                            _coconut_match_set_name_at_width = _coconut_case_match_to_2  #544 (line in Coconut source)
                            _coconut_case_match_check_2 = True  #544 (line in Coconut source)
                        if _coconut_case_match_check_2:  #544 (line in Coconut source)
                            if _coconut_match_set_name_at_width is not _coconut_sentinel:  #544 (line in Coconut source)
                                at_width = _coconut_match_set_name_at_width  #544 (line in Coconut source)

                    if not _coconut_case_match_check_2:  #544 (line in Coconut source)
                        _coconut_match_set_name_at_width = _coconut_sentinel  #544 (line in Coconut source)
                        if not _coconut_match_temp_95:  #544 (line in Coconut source)
                            _coconut_match_temp_96 = _coconut.getattr(_WithPageWidth, '__match_args__', ())  # type: _coconut.typing.Any  #544 (line in Coconut source)
                            if not _coconut.isinstance(_coconut_match_temp_96, _coconut.tuple):  #544 (line in Coconut source)
                                raise _coconut.TypeError("_WithPageWidth.__match_args__ must be a tuple")  #544 (line in Coconut source)
                            if _coconut.len(_coconut_match_temp_96) < 1:  #544 (line in Coconut source)
                                raise _coconut.TypeError("too many positional args in class match (pattern requires 1; '_WithPageWidth' only supports %s)" % (_coconut.len(_coconut_match_temp_96),))  #544 (line in Coconut source)
                            _coconut_match_temp_97 = _coconut.getattr(_coconut_case_match_to_2, _coconut_match_temp_96[0], _coconut_sentinel)  #544 (line in Coconut source)
                            if _coconut_match_temp_97 is not _coconut_sentinel:  #544 (line in Coconut source)
                                _coconut_match_set_name_at_width = _coconut_match_temp_97  #544 (line in Coconut source)
                                _coconut_case_match_check_2 = True  #544 (line in Coconut source)
                        if _coconut_case_match_check_2:  #544 (line in Coconut source)
                            if _coconut_match_set_name_at_width is not _coconut_sentinel:  #544 (line in Coconut source)
                                at_width = _coconut_match_set_name_at_width  #544 (line in Coconut source)




        if _coconut_case_match_check_2 is True:  #544 (line in Coconut source)
            return _coconut_tail_call_of(_best)(page, nl, cc, _push(item, at_width((Unbounded() if page is None else page)), rest), out)  #545 (line in Coconut source)
    if _coconut_case_match_check_2 is False:  #546 (line in Coconut source)
        if TYPE_CHECKING:  #546 (line in Coconut source)
            ann = _coconut_sentinel  #546 (line in Coconut source)
            annotated = _coconut_sentinel  #546 (line in Coconut source)
        _coconut_match_temp_98 = _Annotated  #546 (line in Coconut source)
        if (TYPE_CHECKING or _coconut.isinstance(_coconut_case_match_to_2, _coconut_match_temp_98)):  #546 (line in Coconut source)
            _coconut_match_temp_99 = _coconut.getattr(_coconut_match_temp_98, "_coconut_is_data", False) or not TYPE_CHECKING and _coconut.isinstance(_coconut_match_temp_98, _coconut.tuple) and _coconut.all(_coconut.getattr(_coconut_x, "_coconut_is_data", False) for _coconut_x in _coconut_match_temp_98)  #546 (line in Coconut source)
            _coconut_case_match_check_2 = True  #546 (line in Coconut source)
        if _coconut_case_match_check_2:  #546 (line in Coconut source)
            _coconut_case_match_check_2 = False  #546 (line in Coconut source)
            if not _coconut_case_match_check_2:  #546 (line in Coconut source)
                _coconut_match_set_name_ann = _coconut_sentinel  #546 (line in Coconut source)
                _coconut_match_set_name_annotated = _coconut_sentinel  #546 (line in Coconut source)
                if _coconut_match_temp_99:  #546 (line in Coconut source)
                    if TYPE_CHECKING:  #546 (line in Coconut source)
                        assert _coconut.isinstance(_coconut_case_match_to_2, _Annotated)  #546 (line in Coconut source)
                        _coconut_match_temp_100 = _coconut_case_match_to_2  #546 (line in Coconut source)
                    else:  #546 (line in Coconut source)
                        _coconut_match_temp_100 = _coconut_tuple_getitem(_coconut_case_match_to_2, _coconut_all_fields)  #546 (line in Coconut source)
                    if _coconut.len(_coconut_match_temp_100) >= 2:  #546 (line in Coconut source)
                        _coconut_match_set_name_ann = _coconut_match_temp_100[0]  #546 (line in Coconut source)
                        _coconut_match_set_name_annotated = _coconut_match_temp_100[1]  #546 (line in Coconut source)
                        _coconut_match_temp_101 = (_coconut.len(_coconut_match_temp_100) <= 2 if _coconut.len(_coconut.getattr(_coconut_case_match_to_2, "__match_args__")) <= 2 else _coconut.len(_coconut_match_temp_100) <= _coconut.len(_coconut.getattr(_coconut_case_match_to_2, "__match_args__")) and _coconut.all(i in _coconut.getattr(_coconut_case_match_to_2, "_coconut_data_defaults", {}) and _coconut_match_temp_100[i] == _coconut.getattr(_coconut_case_match_to_2, "_coconut_data_defaults", {})[i] for i in _coconut.range(2, _coconut.len(_coconut.getattr(_coconut_case_match_to_2, "__match_args__"))))) if _coconut.hasattr(_coconut_case_match_to_2, "__match_args__") else _coconut.len(_coconut_match_temp_100) == 2  #546 (line in Coconut source)
                        if _coconut_match_temp_101:  #546 (line in Coconut source)
                            _coconut_case_match_check_2 = True  #546 (line in Coconut source)
                if _coconut_case_match_check_2:  #546 (line in Coconut source)
                    if _coconut_match_set_name_ann is not _coconut_sentinel:  #546 (line in Coconut source)
                        ann = _coconut_match_set_name_ann  #546 (line in Coconut source)
                    if _coconut_match_set_name_annotated is not _coconut_sentinel:  #546 (line in Coconut source)
                        annotated = _coconut_match_set_name_annotated  #546 (line in Coconut source)

            if not _coconut_case_match_check_2 and not TYPE_CHECKING:  #546 (line in Coconut source)
                if not _coconut_match_temp_99:  #546 (line in Coconut source)
                    _coconut_match_temp_102 = _coconut_self_match(_Annotated, _coconut_case_match_to_2)  # type: _coconut.bool  #546 (line in Coconut source)
                    _coconut_case_match_check_2 = True  #546 (line in Coconut source)
                if _coconut_case_match_check_2:  #546 (line in Coconut source)
                    _coconut_case_match_check_2 = False  #546 (line in Coconut source)
                    if not _coconut_case_match_check_2 and not TYPE_CHECKING:  #546 (line in Coconut source)
                        if _coconut_match_temp_102:  #546 (line in Coconut source)
                            raise _coconut.TypeError("too many positional args in class match (pattern requires 2; '_Annotated' only supports 1)")  #546 (line in Coconut source)
                            _coconut_case_match_check_2 = True  #546 (line in Coconut source)

                    if not _coconut_case_match_check_2:  #546 (line in Coconut source)
                        _coconut_match_set_name_ann = _coconut_sentinel  #546 (line in Coconut source)
                        _coconut_match_set_name_annotated = _coconut_sentinel  #546 (line in Coconut source)
                        if not _coconut_match_temp_102:  #546 (line in Coconut source)
                            _coconut_match_temp_103 = _coconut.getattr(_Annotated, '__match_args__', ())  # type: _coconut.typing.Any  #546 (line in Coconut source)
                            if not _coconut.isinstance(_coconut_match_temp_103, _coconut.tuple):  #546 (line in Coconut source)
                                raise _coconut.TypeError("_Annotated.__match_args__ must be a tuple")  #546 (line in Coconut source)
                            if _coconut.len(_coconut_match_temp_103) < 2:  #546 (line in Coconut source)
                                raise _coconut.TypeError("too many positional args in class match (pattern requires 2; '_Annotated' only supports %s)" % (_coconut.len(_coconut_match_temp_103),))  #546 (line in Coconut source)
                            _coconut_match_temp_104 = _coconut.getattr(_coconut_case_match_to_2, _coconut_match_temp_103[0], _coconut_sentinel)  #546 (line in Coconut source)
                            _coconut_match_temp_105 = _coconut.getattr(_coconut_case_match_to_2, _coconut_match_temp_103[1], _coconut_sentinel)  #546 (line in Coconut source)
                            if (_coconut_match_temp_104 is not _coconut_sentinel) and (_coconut_match_temp_105 is not _coconut_sentinel):  #546 (line in Coconut source)
                                _coconut_match_set_name_ann = _coconut_match_temp_104  #546 (line in Coconut source)
                                _coconut_match_set_name_annotated = _coconut_match_temp_105  #546 (line in Coconut source)
                                _coconut_case_match_check_2 = True  #546 (line in Coconut source)
                        if _coconut_case_match_check_2:  #546 (line in Coconut source)
                            if _coconut_match_set_name_ann is not _coconut_sentinel:  #546 (line in Coconut source)
                                ann = _coconut_match_set_name_ann  #546 (line in Coconut source)
                            if _coconut_match_set_name_annotated is not _coconut_sentinel:  #546 (line in Coconut source)
                                annotated = _coconut_match_set_name_annotated  #546 (line in Coconut source)




        if _coconut_case_match_check_2 is True:  #546 (line in Coconut source)
            _coconut_where_anns_0 = alter(ann)  #548 (line in Coconut source)
            return _best(page, nl, cc, _push(item, annotated, (_Undo(len(_coconut_where_anns_0)), rest)), reduce(lambda acc, a: (SAnnPush(a), acc), _coconut_where_anns_0, out))  #547 (line in Coconut source)

    if _coconut_case_match_check_2 is False:  #549 (line in Coconut source)
        if TYPE_CHECKING:  #549 (line in Coconut source)
            func = _coconut_sentinel  #549 (line in Coconut source)
            altered = _coconut_sentinel  #549 (line in Coconut source)
        _coconut_match_temp_106 = _Alter  #549 (line in Coconut source)
        if (TYPE_CHECKING or _coconut.isinstance(_coconut_case_match_to_2, _coconut_match_temp_106)):  #549 (line in Coconut source)
            _coconut_match_temp_107 = _coconut.getattr(_coconut_match_temp_106, "_coconut_is_data", False) or not TYPE_CHECKING and _coconut.isinstance(_coconut_match_temp_106, _coconut.tuple) and _coconut.all(_coconut.getattr(_coconut_x, "_coconut_is_data", False) for _coconut_x in _coconut_match_temp_106)  #549 (line in Coconut source)
            _coconut_case_match_check_2 = True  #549 (line in Coconut source)
        if _coconut_case_match_check_2:  #549 (line in Coconut source)
            _coconut_case_match_check_2 = False  #549 (line in Coconut source)
            if not _coconut_case_match_check_2:  #549 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_sentinel  #549 (line in Coconut source)
                _coconut_match_set_name_altered = _coconut_sentinel  #549 (line in Coconut source)
                if _coconut_match_temp_107:  #549 (line in Coconut source)
                    if TYPE_CHECKING:  #549 (line in Coconut source)
                        assert _coconut.isinstance(_coconut_case_match_to_2, _Alter)  #549 (line in Coconut source)
                        _coconut_match_temp_108 = _coconut_case_match_to_2  #549 (line in Coconut source)
                    else:  #549 (line in Coconut source)
                        _coconut_match_temp_108 = _coconut_tuple_getitem(_coconut_case_match_to_2, _coconut_all_fields)  #549 (line in Coconut source)
                    if _coconut.len(_coconut_match_temp_108) >= 2:  #549 (line in Coconut source)
                        _coconut_match_set_name_func = _coconut_match_temp_108[0]  #549 (line in Coconut source)
                        _coconut_match_set_name_altered = _coconut_match_temp_108[1]  #549 (line in Coconut source)
                        _coconut_match_temp_109 = (_coconut.len(_coconut_match_temp_108) <= 2 if _coconut.len(_coconut.getattr(_coconut_case_match_to_2, "__match_args__")) <= 2 else _coconut.len(_coconut_match_temp_108) <= _coconut.len(_coconut.getattr(_coconut_case_match_to_2, "__match_args__")) and _coconut.all(i in _coconut.getattr(_coconut_case_match_to_2, "_coconut_data_defaults", {}) and _coconut_match_temp_108[i] == _coconut.getattr(_coconut_case_match_to_2, "_coconut_data_defaults", {})[i] for i in _coconut.range(2, _coconut.len(_coconut.getattr(_coconut_case_match_to_2, "__match_args__"))))) if _coconut.hasattr(_coconut_case_match_to_2, "__match_args__") else _coconut.len(_coconut_match_temp_108) == 2  #549 (line in Coconut source)
                        if _coconut_match_temp_109:  #549 (line in Coconut source)
                            _coconut_case_match_check_2 = True  #549 (line in Coconut source)
                if _coconut_case_match_check_2:  #549 (line in Coconut source)
                    if _coconut_match_set_name_func is not _coconut_sentinel:  #549 (line in Coconut source)
                        func = _coconut_match_set_name_func  #549 (line in Coconut source)
                    if _coconut_match_set_name_altered is not _coconut_sentinel:  #549 (line in Coconut source)
                        altered = _coconut_match_set_name_altered  #549 (line in Coconut source)

            if not _coconut_case_match_check_2 and not TYPE_CHECKING:  #549 (line in Coconut source)
                if not _coconut_match_temp_107:  #549 (line in Coconut source)
                    _coconut_match_temp_110 = _coconut_self_match(_Alter, _coconut_case_match_to_2)  # type: _coconut.bool  #549 (line in Coconut source)
                    _coconut_case_match_check_2 = True  #549 (line in Coconut source)
                if _coconut_case_match_check_2:  #549 (line in Coconut source)
                    _coconut_case_match_check_2 = False  #549 (line in Coconut source)
                    if not _coconut_case_match_check_2 and not TYPE_CHECKING:  #549 (line in Coconut source)
                        if _coconut_match_temp_110:  #549 (line in Coconut source)
                            raise _coconut.TypeError("too many positional args in class match (pattern requires 2; '_Alter' only supports 1)")  #549 (line in Coconut source)
                            _coconut_case_match_check_2 = True  #549 (line in Coconut source)

                    if not _coconut_case_match_check_2:  #549 (line in Coconut source)
                        _coconut_match_set_name_func = _coconut_sentinel  #549 (line in Coconut source)
                        _coconut_match_set_name_altered = _coconut_sentinel  #549 (line in Coconut source)
                        if not _coconut_match_temp_110:  #549 (line in Coconut source)
                            _coconut_match_temp_111 = _coconut.getattr(_Alter, '__match_args__', ())  # type: _coconut.typing.Any  #549 (line in Coconut source)
                            if not _coconut.isinstance(_coconut_match_temp_111, _coconut.tuple):  #549 (line in Coconut source)
                                raise _coconut.TypeError("_Alter.__match_args__ must be a tuple")  #549 (line in Coconut source)
                            if _coconut.len(_coconut_match_temp_111) < 2:  #549 (line in Coconut source)
                                raise _coconut.TypeError("too many positional args in class match (pattern requires 2; '_Alter' only supports %s)" % (_coconut.len(_coconut_match_temp_111),))  #549 (line in Coconut source)
                            _coconut_match_temp_112 = _coconut.getattr(_coconut_case_match_to_2, _coconut_match_temp_111[0], _coconut_sentinel)  #549 (line in Coconut source)
                            _coconut_match_temp_113 = _coconut.getattr(_coconut_case_match_to_2, _coconut_match_temp_111[1], _coconut_sentinel)  #549 (line in Coconut source)
                            if (_coconut_match_temp_112 is not _coconut_sentinel) and (_coconut_match_temp_113 is not _coconut_sentinel):  #549 (line in Coconut source)
                                _coconut_match_set_name_func = _coconut_match_temp_112  #549 (line in Coconut source)
                                _coconut_match_set_name_altered = _coconut_match_temp_113  #549 (line in Coconut source)
                                _coconut_case_match_check_2 = True  #549 (line in Coconut source)
                        if _coconut_case_match_check_2:  #549 (line in Coconut source)
                            if _coconut_match_set_name_func is not _coconut_sentinel:  #549 (line in Coconut source)
                                func = _coconut_match_set_name_func  #549 (line in Coconut source)
                            if _coconut_match_set_name_altered is not _coconut_sentinel:  #549 (line in Coconut source)
                                altered = _coconut_match_set_name_altered  #549 (line in Coconut source)




        if _coconut_case_match_check_2 is True:  #549 (line in Coconut source)
            return _coconut_tail_call_of(_best)(page, nl, cc, (_Item(i, flat, lambda a: [b for z in func(a) for b in alter(z)], altered), rest), out)  #550 (line in Coconut source)
    if _coconut_case_match_check_2 is False:  #553 (line in Coconut source)
        raise ValueError("layout: a document that cannot be flattened was laid out flat")  #554 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_best_item)  #523 (line in Coconut source)


def _choose(page: _coconut.typing.Optional[PageWidth], nl: int, cc: int, item: _Item, x: Doc, y: Doc, rest: T.Any) -> T.Any:  #557 (line in Coconut source)
# x flattened if it (and the rest of its line) fits, else y
    _coconut_where_flat_stack_0 = (_Item(item.indent, True, item.alter, x), rest)  #560 (line in Coconut source)


    return _coconut_where_flat_stack_0 if page is not None and _fits(page, _limit(page, nl), ((cc, _coconut_where_flat_stack_0), ())) else _push(item, y, rest)  #559 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_choose)  #557 (line in Coconut source)


@_coconut_tco  #559 (line in Coconut source)
def _fits(page: PageWidth, limit: float, states: T.Any) -> bool:  #563 (line in Coconut source)
    """
    Whether one of the states, (column, stack), reaches the end of its line
    (or of the document) by the column limit. A choice in break mode adds
    both of its alternatives, the flat one first.
    """  #568 (line in Coconut source)
    while True:  #563 (line in Coconut source)
        if not states:  #569 (line in Coconut source)
            return False  #570 (line in Coconut source)
        (cc, stack), others = states  #571 (line in Coconut source)
        if cc > limit:  #572 (line in Coconut source)
            try:  #573 (line in Coconut source)
                _coconut_tre_check_0 = _fits is _coconut_recursive_func_3  #573 (line in Coconut source)
            except _coconut.NameError:  #573 (line in Coconut source)
                _coconut_tre_check_0 = False  #573 (line in Coconut source)
            if _coconut_tre_check_0:  #573 (line in Coconut source)
                (page, limit, states,) = (page, limit, others,)  #573 (line in Coconut source)
                continue  #573 (line in Coconut source)
            else:  #573 (line in Coconut source)
                return _coconut_tail_call_of(_fits)(page, limit, others)  #573 (line in Coconut source)

        if not stack:  #574 (line in Coconut source)
            return True  #575 (line in Coconut source)
        top, rest = stack  #576 (line in Coconut source)
        if (isinstance)(top, _Undo):  #577 (line in Coconut source)
            try:  #578 (line in Coconut source)
                _coconut_tre_check_0 = _fits is _coconut_recursive_func_3  #578 (line in Coconut source)
            except _coconut.NameError:  #578 (line in Coconut source)
                _coconut_tre_check_0 = False  #578 (line in Coconut source)
            if _coconut_tre_check_0:  #578 (line in Coconut source)
                (page, limit, states,) = (page, limit, ((cc, rest), others),)  #578 (line in Coconut source)
                continue  #578 (line in Coconut source)
            else:  #578 (line in Coconut source)
                return _coconut_tail_call_of(_fits)(page, limit, ((cc, rest), others))  #578 (line in Coconut source)

        return _coconut_tail_call_of(_fits_item)(page, limit, cc, top, rest, others)  #579 (line in Coconut source)
        return None  #563 (line in Coconut source)


_coconut_recursive_func_3 = _fits  #563 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_fits)  #563 (line in Coconut source)


@_coconut_tco  #582 (line in Coconut source)
def _child(page: PageWidth, cc: int, item: _Item) -> T.Any:  #582 (line in Coconut source)
    _coconut_case_match_to_3 = item.doc  #582 (line in Coconut source)
    _coconut_case_match_check_3 = False  # type: _coconut.bool  #584 (line in Coconut source)
    if TYPE_CHECKING:  #584 (line in Coconut source)
        default = _coconut_sentinel  #584 (line in Coconut source)
        flat_doc = _coconut_sentinel  #584 (line in Coconut source)
    _coconut_match_temp_114 = _FlatAlt  #584 (line in Coconut source)
    if (TYPE_CHECKING or _coconut.isinstance(_coconut_case_match_to_3, _coconut_match_temp_114)):  #584 (line in Coconut source)
        _coconut_match_temp_115 = _coconut.getattr(_coconut_match_temp_114, "_coconut_is_data", False) or not TYPE_CHECKING and _coconut.isinstance(_coconut_match_temp_114, _coconut.tuple) and _coconut.all(_coconut.getattr(_coconut_x, "_coconut_is_data", False) for _coconut_x in _coconut_match_temp_114)  #584 (line in Coconut source)
        _coconut_case_match_check_3 = True  #584 (line in Coconut source)
    if _coconut_case_match_check_3:  #584 (line in Coconut source)
        _coconut_case_match_check_3 = False  #584 (line in Coconut source)
        if not _coconut_case_match_check_3:  #584 (line in Coconut source)
            _coconut_match_set_name_default = _coconut_sentinel  #584 (line in Coconut source)
            _coconut_match_set_name_flat_doc = _coconut_sentinel  #584 (line in Coconut source)
            if _coconut_match_temp_115:  #584 (line in Coconut source)
                if TYPE_CHECKING:  #584 (line in Coconut source)
                    assert _coconut.isinstance(_coconut_case_match_to_3, _FlatAlt)  #584 (line in Coconut source)
                    _coconut_match_temp_116 = _coconut_case_match_to_3  #584 (line in Coconut source)
                else:  #584 (line in Coconut source)
                    _coconut_match_temp_116 = _coconut_tuple_getitem(_coconut_case_match_to_3, _coconut_all_fields)  #584 (line in Coconut source)
                if _coconut.len(_coconut_match_temp_116) >= 2:  #584 (line in Coconut source)
                    _coconut_match_set_name_default = _coconut_match_temp_116[0]  #584 (line in Coconut source)
                    _coconut_match_set_name_flat_doc = _coconut_match_temp_116[1]  #584 (line in Coconut source)
                    _coconut_match_temp_117 = (_coconut.len(_coconut_match_temp_116) <= 2 if _coconut.len(_coconut.getattr(_coconut_case_match_to_3, "__match_args__")) <= 2 else _coconut.len(_coconut_match_temp_116) <= _coconut.len(_coconut.getattr(_coconut_case_match_to_3, "__match_args__")) and _coconut.all(i in _coconut.getattr(_coconut_case_match_to_3, "_coconut_data_defaults", {}) and _coconut_match_temp_116[i] == _coconut.getattr(_coconut_case_match_to_3, "_coconut_data_defaults", {})[i] for i in _coconut.range(2, _coconut.len(_coconut.getattr(_coconut_case_match_to_3, "__match_args__"))))) if _coconut.hasattr(_coconut_case_match_to_3, "__match_args__") else _coconut.len(_coconut_match_temp_116) == 2  #584 (line in Coconut source)
                    if _coconut_match_temp_117:  #584 (line in Coconut source)
                        _coconut_case_match_check_3 = True  #584 (line in Coconut source)
            if _coconut_case_match_check_3:  #584 (line in Coconut source)
                if _coconut_match_set_name_default is not _coconut_sentinel:  #584 (line in Coconut source)
                    default = _coconut_match_set_name_default  #584 (line in Coconut source)
                if _coconut_match_set_name_flat_doc is not _coconut_sentinel:  #584 (line in Coconut source)
                    flat_doc = _coconut_match_set_name_flat_doc  #584 (line in Coconut source)

        if not _coconut_case_match_check_3 and not TYPE_CHECKING:  #584 (line in Coconut source)
            if not _coconut_match_temp_115:  #584 (line in Coconut source)
                _coconut_match_temp_118 = _coconut_self_match(_FlatAlt, _coconut_case_match_to_3)  # type: _coconut.bool  #584 (line in Coconut source)
                _coconut_case_match_check_3 = True  #584 (line in Coconut source)
            if _coconut_case_match_check_3:  #584 (line in Coconut source)
                _coconut_case_match_check_3 = False  #584 (line in Coconut source)
                if not _coconut_case_match_check_3 and not TYPE_CHECKING:  #584 (line in Coconut source)
                    if _coconut_match_temp_118:  #584 (line in Coconut source)
                        raise _coconut.TypeError("too many positional args in class match (pattern requires 2; '_FlatAlt' only supports 1)")  #584 (line in Coconut source)
                        _coconut_case_match_check_3 = True  #584 (line in Coconut source)

                if not _coconut_case_match_check_3:  #584 (line in Coconut source)
                    _coconut_match_set_name_default = _coconut_sentinel  #584 (line in Coconut source)
                    _coconut_match_set_name_flat_doc = _coconut_sentinel  #584 (line in Coconut source)
                    if not _coconut_match_temp_118:  #584 (line in Coconut source)
                        _coconut_match_temp_119 = _coconut.getattr(_FlatAlt, '__match_args__', ())  # type: _coconut.typing.Any  #584 (line in Coconut source)
                        if not _coconut.isinstance(_coconut_match_temp_119, _coconut.tuple):  #584 (line in Coconut source)
                            raise _coconut.TypeError("_FlatAlt.__match_args__ must be a tuple")  #584 (line in Coconut source)
                        if _coconut.len(_coconut_match_temp_119) < 2:  #584 (line in Coconut source)
                            raise _coconut.TypeError("too many positional args in class match (pattern requires 2; '_FlatAlt' only supports %s)" % (_coconut.len(_coconut_match_temp_119),))  #584 (line in Coconut source)
                        _coconut_match_temp_120 = _coconut.getattr(_coconut_case_match_to_3, _coconut_match_temp_119[0], _coconut_sentinel)  #584 (line in Coconut source)
                        _coconut_match_temp_121 = _coconut.getattr(_coconut_case_match_to_3, _coconut_match_temp_119[1], _coconut_sentinel)  #584 (line in Coconut source)
                        if (_coconut_match_temp_120 is not _coconut_sentinel) and (_coconut_match_temp_121 is not _coconut_sentinel):  #584 (line in Coconut source)
                            _coconut_match_set_name_default = _coconut_match_temp_120  #584 (line in Coconut source)
                            _coconut_match_set_name_flat_doc = _coconut_match_temp_121  #584 (line in Coconut source)
                            _coconut_case_match_check_3 = True  #584 (line in Coconut source)
                    if _coconut_case_match_check_3:  #584 (line in Coconut source)
                        if _coconut_match_set_name_default is not _coconut_sentinel:  #584 (line in Coconut source)
                            default = _coconut_match_set_name_default  #584 (line in Coconut source)
                        if _coconut_match_set_name_flat_doc is not _coconut_sentinel:  #584 (line in Coconut source)
                            flat_doc = _coconut_match_set_name_flat_doc  #584 (line in Coconut source)




    if _coconut_case_match_check_3 is True:  #584 (line in Coconut source)
        return flat_doc if item.flat else default  #585 (line in Coconut source)
    if _coconut_case_match_check_3 is False:  #586 (line in Coconut source)
        if TYPE_CHECKING:  #586 (line in Coconut source)
            nested = _coconut_sentinel  #586 (line in Coconut source)
        _coconut_match_temp_122 = _Nest  #586 (line in Coconut source)
        if (TYPE_CHECKING or _coconut.isinstance(_coconut_case_match_to_3, _coconut_match_temp_122)):  #586 (line in Coconut source)
            _coconut_match_temp_123 = _coconut.getattr(_coconut_match_temp_122, "_coconut_is_data", False) or not TYPE_CHECKING and _coconut.isinstance(_coconut_match_temp_122, _coconut.tuple) and _coconut.all(_coconut.getattr(_coconut_x, "_coconut_is_data", False) for _coconut_x in _coconut_match_temp_122)  #586 (line in Coconut source)
            _coconut_case_match_check_3 = True  #586 (line in Coconut source)
        if _coconut_case_match_check_3:  #586 (line in Coconut source)
            _coconut_case_match_check_3 = False  #586 (line in Coconut source)
            if not _coconut_case_match_check_3:  #586 (line in Coconut source)
                _coconut_match_set_name_nested = _coconut_sentinel  #586 (line in Coconut source)
                if _coconut_match_temp_123:  #586 (line in Coconut source)
                    if TYPE_CHECKING:  #586 (line in Coconut source)
                        assert _coconut.isinstance(_coconut_case_match_to_3, _Nest)  #586 (line in Coconut source)
                        _coconut_match_temp_124 = _coconut_case_match_to_3  #586 (line in Coconut source)
                    else:  #586 (line in Coconut source)
                        _coconut_match_temp_124 = _coconut_tuple_getitem(_coconut_case_match_to_3, _coconut_all_fields)  #586 (line in Coconut source)
                    if _coconut.len(_coconut_match_temp_124) >= 2:  #586 (line in Coconut source)
                        _coconut_match_set_name_nested = _coconut_match_temp_124[1]  #586 (line in Coconut source)
                        _coconut_match_temp_125 = (_coconut.len(_coconut_match_temp_124) <= 2 if _coconut.len(_coconut.getattr(_coconut_case_match_to_3, "__match_args__")) <= 2 else _coconut.len(_coconut_match_temp_124) <= _coconut.len(_coconut.getattr(_coconut_case_match_to_3, "__match_args__")) and _coconut.all(i in _coconut.getattr(_coconut_case_match_to_3, "_coconut_data_defaults", {}) and _coconut_match_temp_124[i] == _coconut.getattr(_coconut_case_match_to_3, "_coconut_data_defaults", {})[i] for i in _coconut.range(2, _coconut.len(_coconut.getattr(_coconut_case_match_to_3, "__match_args__"))))) if _coconut.hasattr(_coconut_case_match_to_3, "__match_args__") else _coconut.len(_coconut_match_temp_124) == 2  #586 (line in Coconut source)
                        if _coconut_match_temp_125:  #586 (line in Coconut source)
                            _coconut_case_match_check_3 = True  #586 (line in Coconut source)
                if _coconut_case_match_check_3:  #586 (line in Coconut source)
                    if _coconut_match_set_name_nested is not _coconut_sentinel:  #586 (line in Coconut source)
                        nested = _coconut_match_set_name_nested  #586 (line in Coconut source)

            if not _coconut_case_match_check_3 and not TYPE_CHECKING:  #586 (line in Coconut source)
                if not _coconut_match_temp_123:  #586 (line in Coconut source)
                    _coconut_match_temp_126 = _coconut_self_match(_Nest, _coconut_case_match_to_3)  # type: _coconut.bool  #586 (line in Coconut source)
                    _coconut_case_match_check_3 = True  #586 (line in Coconut source)
                if _coconut_case_match_check_3:  #586 (line in Coconut source)
                    _coconut_case_match_check_3 = False  #586 (line in Coconut source)
                    if not _coconut_case_match_check_3 and not TYPE_CHECKING:  #586 (line in Coconut source)
                        if _coconut_match_temp_126:  #586 (line in Coconut source)
                            raise _coconut.TypeError("too many positional args in class match (pattern requires 2; '_Nest' only supports 1)")  #586 (line in Coconut source)
                            _coconut_case_match_check_3 = True  #586 (line in Coconut source)

                    if not _coconut_case_match_check_3:  #586 (line in Coconut source)
                        _coconut_match_set_name_nested = _coconut_sentinel  #586 (line in Coconut source)
                        if not _coconut_match_temp_126:  #586 (line in Coconut source)
                            _coconut_match_temp_127 = _coconut.getattr(_Nest, '__match_args__', ())  # type: _coconut.typing.Any  #586 (line in Coconut source)
                            if not _coconut.isinstance(_coconut_match_temp_127, _coconut.tuple):  #586 (line in Coconut source)
                                raise _coconut.TypeError("_Nest.__match_args__ must be a tuple")  #586 (line in Coconut source)
                            if _coconut.len(_coconut_match_temp_127) < 2:  #586 (line in Coconut source)
                                raise _coconut.TypeError("too many positional args in class match (pattern requires 2; '_Nest' only supports %s)" % (_coconut.len(_coconut_match_temp_127),))  #586 (line in Coconut source)
                            _coconut_match_temp_128 = _coconut.getattr(_coconut_case_match_to_3, _coconut_match_temp_127[0], _coconut_sentinel)  #586 (line in Coconut source)
                            _coconut_match_temp_129 = _coconut.getattr(_coconut_case_match_to_3, _coconut_match_temp_127[1], _coconut_sentinel)  #586 (line in Coconut source)
                            if (_coconut_match_temp_128 is not _coconut_sentinel) and (_coconut_match_temp_129 is not _coconut_sentinel):  #586 (line in Coconut source)
                                _coconut_match_set_name_nested = _coconut_match_temp_129  #586 (line in Coconut source)
                                _coconut_case_match_check_3 = True  #586 (line in Coconut source)
                        if _coconut_case_match_check_3:  #586 (line in Coconut source)
                            if _coconut_match_set_name_nested is not _coconut_sentinel:  #586 (line in Coconut source)
                                nested = _coconut_match_set_name_nested  #586 (line in Coconut source)




        if _coconut_case_match_check_3 is True:  #586 (line in Coconut source)
            return nested  #587 (line in Coconut source)
    if _coconut_case_match_check_3 is False:  #588 (line in Coconut source)
        if TYPE_CHECKING:  #588 (line in Coconut source)
            at_column = _coconut_sentinel  #588 (line in Coconut source)
        _coconut_match_temp_130 = _Column  #588 (line in Coconut source)
        if (TYPE_CHECKING or _coconut.isinstance(_coconut_case_match_to_3, _coconut_match_temp_130)):  #588 (line in Coconut source)
            _coconut_match_temp_131 = _coconut.getattr(_coconut_match_temp_130, "_coconut_is_data", False) or not TYPE_CHECKING and _coconut.isinstance(_coconut_match_temp_130, _coconut.tuple) and _coconut.all(_coconut.getattr(_coconut_x, "_coconut_is_data", False) for _coconut_x in _coconut_match_temp_130)  #588 (line in Coconut source)
            _coconut_case_match_check_3 = True  #588 (line in Coconut source)
        if _coconut_case_match_check_3:  #588 (line in Coconut source)
            _coconut_case_match_check_3 = False  #588 (line in Coconut source)
            if not _coconut_case_match_check_3:  #588 (line in Coconut source)
                _coconut_match_set_name_at_column = _coconut_sentinel  #588 (line in Coconut source)
                if _coconut_match_temp_131:  #588 (line in Coconut source)
                    if TYPE_CHECKING:  #588 (line in Coconut source)
                        assert _coconut.isinstance(_coconut_case_match_to_3, _Column)  #588 (line in Coconut source)
                        _coconut_match_temp_132 = _coconut_case_match_to_3  #588 (line in Coconut source)
                    else:  #588 (line in Coconut source)
                        _coconut_match_temp_132 = _coconut_tuple_getitem(_coconut_case_match_to_3, _coconut_all_fields)  #588 (line in Coconut source)
                    if _coconut.len(_coconut_match_temp_132) >= 1:  #588 (line in Coconut source)
                        _coconut_match_set_name_at_column = _coconut_match_temp_132[0]  #588 (line in Coconut source)
                        _coconut_match_temp_133 = (_coconut.len(_coconut_match_temp_132) <= 1 if _coconut.len(_coconut.getattr(_coconut_case_match_to_3, "__match_args__")) <= 1 else _coconut.len(_coconut_match_temp_132) <= _coconut.len(_coconut.getattr(_coconut_case_match_to_3, "__match_args__")) and _coconut.all(i in _coconut.getattr(_coconut_case_match_to_3, "_coconut_data_defaults", {}) and _coconut_match_temp_132[i] == _coconut.getattr(_coconut_case_match_to_3, "_coconut_data_defaults", {})[i] for i in _coconut.range(1, _coconut.len(_coconut.getattr(_coconut_case_match_to_3, "__match_args__"))))) if _coconut.hasattr(_coconut_case_match_to_3, "__match_args__") else _coconut.len(_coconut_match_temp_132) == 1  #588 (line in Coconut source)
                        if _coconut_match_temp_133:  #588 (line in Coconut source)
                            _coconut_case_match_check_3 = True  #588 (line in Coconut source)
                if _coconut_case_match_check_3:  #588 (line in Coconut source)
                    if _coconut_match_set_name_at_column is not _coconut_sentinel:  #588 (line in Coconut source)
                        at_column = _coconut_match_set_name_at_column  #588 (line in Coconut source)

            if not _coconut_case_match_check_3 and not TYPE_CHECKING:  #588 (line in Coconut source)
                if not _coconut_match_temp_131:  #588 (line in Coconut source)
                    _coconut_match_temp_134 = _coconut_self_match(_Column, _coconut_case_match_to_3)  # type: _coconut.bool  #588 (line in Coconut source)
                    _coconut_case_match_check_3 = True  #588 (line in Coconut source)
                if _coconut_case_match_check_3:  #588 (line in Coconut source)
                    _coconut_case_match_check_3 = False  #588 (line in Coconut source)
                    if not _coconut_case_match_check_3 and not TYPE_CHECKING:  #588 (line in Coconut source)
                        _coconut_match_set_name_at_column = _coconut_sentinel  #588 (line in Coconut source)
                        if _coconut_match_temp_134:  #588 (line in Coconut source)
                            _coconut_match_set_name_at_column = _coconut_case_match_to_3  #588 (line in Coconut source)
                            _coconut_case_match_check_3 = True  #588 (line in Coconut source)
                        if _coconut_case_match_check_3:  #588 (line in Coconut source)
                            if _coconut_match_set_name_at_column is not _coconut_sentinel:  #588 (line in Coconut source)
                                at_column = _coconut_match_set_name_at_column  #588 (line in Coconut source)

                    if not _coconut_case_match_check_3:  #588 (line in Coconut source)
                        _coconut_match_set_name_at_column = _coconut_sentinel  #588 (line in Coconut source)
                        if not _coconut_match_temp_134:  #588 (line in Coconut source)
                            _coconut_match_temp_135 = _coconut.getattr(_Column, '__match_args__', ())  # type: _coconut.typing.Any  #588 (line in Coconut source)
                            if not _coconut.isinstance(_coconut_match_temp_135, _coconut.tuple):  #588 (line in Coconut source)
                                raise _coconut.TypeError("_Column.__match_args__ must be a tuple")  #588 (line in Coconut source)
                            if _coconut.len(_coconut_match_temp_135) < 1:  #588 (line in Coconut source)
                                raise _coconut.TypeError("too many positional args in class match (pattern requires 1; '_Column' only supports %s)" % (_coconut.len(_coconut_match_temp_135),))  #588 (line in Coconut source)
                            _coconut_match_temp_136 = _coconut.getattr(_coconut_case_match_to_3, _coconut_match_temp_135[0], _coconut_sentinel)  #588 (line in Coconut source)
                            if _coconut_match_temp_136 is not _coconut_sentinel:  #588 (line in Coconut source)
                                _coconut_match_set_name_at_column = _coconut_match_temp_136  #588 (line in Coconut source)
                                _coconut_case_match_check_3 = True  #588 (line in Coconut source)
                        if _coconut_case_match_check_3:  #588 (line in Coconut source)
                            if _coconut_match_set_name_at_column is not _coconut_sentinel:  #588 (line in Coconut source)
                                at_column = _coconut_match_set_name_at_column  #588 (line in Coconut source)




        if _coconut_case_match_check_3 is True:  #588 (line in Coconut source)
            return _coconut_tail_call_of(at_column)(cc)  #589 (line in Coconut source)
    if _coconut_case_match_check_3 is False:  #590 (line in Coconut source)
        if TYPE_CHECKING:  #590 (line in Coconut source)
            at_nesting = _coconut_sentinel  #590 (line in Coconut source)
        _coconut_match_temp_137 = _Nesting  #590 (line in Coconut source)
        if (TYPE_CHECKING or _coconut.isinstance(_coconut_case_match_to_3, _coconut_match_temp_137)):  #590 (line in Coconut source)
            _coconut_match_temp_138 = _coconut.getattr(_coconut_match_temp_137, "_coconut_is_data", False) or not TYPE_CHECKING and _coconut.isinstance(_coconut_match_temp_137, _coconut.tuple) and _coconut.all(_coconut.getattr(_coconut_x, "_coconut_is_data", False) for _coconut_x in _coconut_match_temp_137)  #590 (line in Coconut source)
            _coconut_case_match_check_3 = True  #590 (line in Coconut source)
        if _coconut_case_match_check_3:  #590 (line in Coconut source)
            _coconut_case_match_check_3 = False  #590 (line in Coconut source)
            if not _coconut_case_match_check_3:  #590 (line in Coconut source)
                _coconut_match_set_name_at_nesting = _coconut_sentinel  #590 (line in Coconut source)
                if _coconut_match_temp_138:  #590 (line in Coconut source)
                    if TYPE_CHECKING:  #590 (line in Coconut source)
                        assert _coconut.isinstance(_coconut_case_match_to_3, _Nesting)  #590 (line in Coconut source)
                        _coconut_match_temp_139 = _coconut_case_match_to_3  #590 (line in Coconut source)
                    else:  #590 (line in Coconut source)
                        _coconut_match_temp_139 = _coconut_tuple_getitem(_coconut_case_match_to_3, _coconut_all_fields)  #590 (line in Coconut source)
                    if _coconut.len(_coconut_match_temp_139) >= 1:  #590 (line in Coconut source)
                        _coconut_match_set_name_at_nesting = _coconut_match_temp_139[0]  #590 (line in Coconut source)
                        _coconut_match_temp_140 = (_coconut.len(_coconut_match_temp_139) <= 1 if _coconut.len(_coconut.getattr(_coconut_case_match_to_3, "__match_args__")) <= 1 else _coconut.len(_coconut_match_temp_139) <= _coconut.len(_coconut.getattr(_coconut_case_match_to_3, "__match_args__")) and _coconut.all(i in _coconut.getattr(_coconut_case_match_to_3, "_coconut_data_defaults", {}) and _coconut_match_temp_139[i] == _coconut.getattr(_coconut_case_match_to_3, "_coconut_data_defaults", {})[i] for i in _coconut.range(1, _coconut.len(_coconut.getattr(_coconut_case_match_to_3, "__match_args__"))))) if _coconut.hasattr(_coconut_case_match_to_3, "__match_args__") else _coconut.len(_coconut_match_temp_139) == 1  #590 (line in Coconut source)
                        if _coconut_match_temp_140:  #590 (line in Coconut source)
                            _coconut_case_match_check_3 = True  #590 (line in Coconut source)
                if _coconut_case_match_check_3:  #590 (line in Coconut source)
                    if _coconut_match_set_name_at_nesting is not _coconut_sentinel:  #590 (line in Coconut source)
                        at_nesting = _coconut_match_set_name_at_nesting  #590 (line in Coconut source)

            if not _coconut_case_match_check_3 and not TYPE_CHECKING:  #590 (line in Coconut source)
                if not _coconut_match_temp_138:  #590 (line in Coconut source)
                    _coconut_match_temp_141 = _coconut_self_match(_Nesting, _coconut_case_match_to_3)  # type: _coconut.bool  #590 (line in Coconut source)
                    _coconut_case_match_check_3 = True  #590 (line in Coconut source)
                if _coconut_case_match_check_3:  #590 (line in Coconut source)
                    _coconut_case_match_check_3 = False  #590 (line in Coconut source)
                    if not _coconut_case_match_check_3 and not TYPE_CHECKING:  #590 (line in Coconut source)
                        _coconut_match_set_name_at_nesting = _coconut_sentinel  #590 (line in Coconut source)
                        if _coconut_match_temp_141:  #590 (line in Coconut source)
                            _coconut_match_set_name_at_nesting = _coconut_case_match_to_3  #590 (line in Coconut source)
                            _coconut_case_match_check_3 = True  #590 (line in Coconut source)
                        if _coconut_case_match_check_3:  #590 (line in Coconut source)
                            if _coconut_match_set_name_at_nesting is not _coconut_sentinel:  #590 (line in Coconut source)
                                at_nesting = _coconut_match_set_name_at_nesting  #590 (line in Coconut source)

                    if not _coconut_case_match_check_3:  #590 (line in Coconut source)
                        _coconut_match_set_name_at_nesting = _coconut_sentinel  #590 (line in Coconut source)
                        if not _coconut_match_temp_141:  #590 (line in Coconut source)
                            _coconut_match_temp_142 = _coconut.getattr(_Nesting, '__match_args__', ())  # type: _coconut.typing.Any  #590 (line in Coconut source)
                            if not _coconut.isinstance(_coconut_match_temp_142, _coconut.tuple):  #590 (line in Coconut source)
                                raise _coconut.TypeError("_Nesting.__match_args__ must be a tuple")  #590 (line in Coconut source)
                            if _coconut.len(_coconut_match_temp_142) < 1:  #590 (line in Coconut source)
                                raise _coconut.TypeError("too many positional args in class match (pattern requires 1; '_Nesting' only supports %s)" % (_coconut.len(_coconut_match_temp_142),))  #590 (line in Coconut source)
                            _coconut_match_temp_143 = _coconut.getattr(_coconut_case_match_to_3, _coconut_match_temp_142[0], _coconut_sentinel)  #590 (line in Coconut source)
                            if _coconut_match_temp_143 is not _coconut_sentinel:  #590 (line in Coconut source)
                                _coconut_match_set_name_at_nesting = _coconut_match_temp_143  #590 (line in Coconut source)
                                _coconut_case_match_check_3 = True  #590 (line in Coconut source)
                        if _coconut_case_match_check_3:  #590 (line in Coconut source)
                            if _coconut_match_set_name_at_nesting is not _coconut_sentinel:  #590 (line in Coconut source)
                                at_nesting = _coconut_match_set_name_at_nesting  #590 (line in Coconut source)




        if _coconut_case_match_check_3 is True:  #590 (line in Coconut source)
            return _coconut_tail_call_of(at_nesting)(item.indent)  #591 (line in Coconut source)
    if _coconut_case_match_check_3 is False:  #592 (line in Coconut source)
        if TYPE_CHECKING:  #592 (line in Coconut source)
            at_width = _coconut_sentinel  #592 (line in Coconut source)
        _coconut_match_temp_144 = _WithPageWidth  #592 (line in Coconut source)
        if (TYPE_CHECKING or _coconut.isinstance(_coconut_case_match_to_3, _coconut_match_temp_144)):  #592 (line in Coconut source)
            _coconut_match_temp_145 = _coconut.getattr(_coconut_match_temp_144, "_coconut_is_data", False) or not TYPE_CHECKING and _coconut.isinstance(_coconut_match_temp_144, _coconut.tuple) and _coconut.all(_coconut.getattr(_coconut_x, "_coconut_is_data", False) for _coconut_x in _coconut_match_temp_144)  #592 (line in Coconut source)
            _coconut_case_match_check_3 = True  #592 (line in Coconut source)
        if _coconut_case_match_check_3:  #592 (line in Coconut source)
            _coconut_case_match_check_3 = False  #592 (line in Coconut source)
            if not _coconut_case_match_check_3:  #592 (line in Coconut source)
                _coconut_match_set_name_at_width = _coconut_sentinel  #592 (line in Coconut source)
                if _coconut_match_temp_145:  #592 (line in Coconut source)
                    if TYPE_CHECKING:  #592 (line in Coconut source)
                        assert _coconut.isinstance(_coconut_case_match_to_3, _WithPageWidth)  #592 (line in Coconut source)
                        _coconut_match_temp_146 = _coconut_case_match_to_3  #592 (line in Coconut source)
                    else:  #592 (line in Coconut source)
                        _coconut_match_temp_146 = _coconut_tuple_getitem(_coconut_case_match_to_3, _coconut_all_fields)  #592 (line in Coconut source)
                    if _coconut.len(_coconut_match_temp_146) >= 1:  #592 (line in Coconut source)
                        _coconut_match_set_name_at_width = _coconut_match_temp_146[0]  #592 (line in Coconut source)
                        _coconut_match_temp_147 = (_coconut.len(_coconut_match_temp_146) <= 1 if _coconut.len(_coconut.getattr(_coconut_case_match_to_3, "__match_args__")) <= 1 else _coconut.len(_coconut_match_temp_146) <= _coconut.len(_coconut.getattr(_coconut_case_match_to_3, "__match_args__")) and _coconut.all(i in _coconut.getattr(_coconut_case_match_to_3, "_coconut_data_defaults", {}) and _coconut_match_temp_146[i] == _coconut.getattr(_coconut_case_match_to_3, "_coconut_data_defaults", {})[i] for i in _coconut.range(1, _coconut.len(_coconut.getattr(_coconut_case_match_to_3, "__match_args__"))))) if _coconut.hasattr(_coconut_case_match_to_3, "__match_args__") else _coconut.len(_coconut_match_temp_146) == 1  #592 (line in Coconut source)
                        if _coconut_match_temp_147:  #592 (line in Coconut source)
                            _coconut_case_match_check_3 = True  #592 (line in Coconut source)
                if _coconut_case_match_check_3:  #592 (line in Coconut source)
                    if _coconut_match_set_name_at_width is not _coconut_sentinel:  #592 (line in Coconut source)
                        at_width = _coconut_match_set_name_at_width  #592 (line in Coconut source)

            if not _coconut_case_match_check_3 and not TYPE_CHECKING:  #592 (line in Coconut source)
                if not _coconut_match_temp_145:  #592 (line in Coconut source)
                    _coconut_match_temp_148 = _coconut_self_match(_WithPageWidth, _coconut_case_match_to_3)  # type: _coconut.bool  #592 (line in Coconut source)
                    _coconut_case_match_check_3 = True  #592 (line in Coconut source)
                if _coconut_case_match_check_3:  #592 (line in Coconut source)
                    _coconut_case_match_check_3 = False  #592 (line in Coconut source)
                    if not _coconut_case_match_check_3 and not TYPE_CHECKING:  #592 (line in Coconut source)
                        _coconut_match_set_name_at_width = _coconut_sentinel  #592 (line in Coconut source)
                        if _coconut_match_temp_148:  #592 (line in Coconut source)
                            _coconut_match_set_name_at_width = _coconut_case_match_to_3  #592 (line in Coconut source)
                            _coconut_case_match_check_3 = True  #592 (line in Coconut source)
                        if _coconut_case_match_check_3:  #592 (line in Coconut source)
                            if _coconut_match_set_name_at_width is not _coconut_sentinel:  #592 (line in Coconut source)
                                at_width = _coconut_match_set_name_at_width  #592 (line in Coconut source)

                    if not _coconut_case_match_check_3:  #592 (line in Coconut source)
                        _coconut_match_set_name_at_width = _coconut_sentinel  #592 (line in Coconut source)
                        if not _coconut_match_temp_148:  #592 (line in Coconut source)
                            _coconut_match_temp_149 = _coconut.getattr(_WithPageWidth, '__match_args__', ())  # type: _coconut.typing.Any  #592 (line in Coconut source)
                            if not _coconut.isinstance(_coconut_match_temp_149, _coconut.tuple):  #592 (line in Coconut source)
                                raise _coconut.TypeError("_WithPageWidth.__match_args__ must be a tuple")  #592 (line in Coconut source)
                            if _coconut.len(_coconut_match_temp_149) < 1:  #592 (line in Coconut source)
                                raise _coconut.TypeError("too many positional args in class match (pattern requires 1; '_WithPageWidth' only supports %s)" % (_coconut.len(_coconut_match_temp_149),))  #592 (line in Coconut source)
                            _coconut_match_temp_150 = _coconut.getattr(_coconut_case_match_to_3, _coconut_match_temp_149[0], _coconut_sentinel)  #592 (line in Coconut source)
                            if _coconut_match_temp_150 is not _coconut_sentinel:  #592 (line in Coconut source)
                                _coconut_match_set_name_at_width = _coconut_match_temp_150  #592 (line in Coconut source)
                                _coconut_case_match_check_3 = True  #592 (line in Coconut source)
                        if _coconut_case_match_check_3:  #592 (line in Coconut source)
                            if _coconut_match_set_name_at_width is not _coconut_sentinel:  #592 (line in Coconut source)
                                at_width = _coconut_match_set_name_at_width  #592 (line in Coconut source)




        if _coconut_case_match_check_3 is True:  #592 (line in Coconut source)
            return _coconut_tail_call_of(at_width)(page)  #593 (line in Coconut source)
    if _coconut_case_match_check_3 is False:  #594 (line in Coconut source)
        if TYPE_CHECKING:  #594 (line in Coconut source)
            annotated = _coconut_sentinel  #594 (line in Coconut source)
        _coconut_match_temp_151 = _Annotated  #594 (line in Coconut source)
        if (TYPE_CHECKING or _coconut.isinstance(_coconut_case_match_to_3, _coconut_match_temp_151)):  #594 (line in Coconut source)
            _coconut_match_temp_152 = _coconut.getattr(_coconut_match_temp_151, "_coconut_is_data", False) or not TYPE_CHECKING and _coconut.isinstance(_coconut_match_temp_151, _coconut.tuple) and _coconut.all(_coconut.getattr(_coconut_x, "_coconut_is_data", False) for _coconut_x in _coconut_match_temp_151)  #594 (line in Coconut source)
            _coconut_case_match_check_3 = True  #594 (line in Coconut source)
        if _coconut_case_match_check_3:  #594 (line in Coconut source)
            _coconut_case_match_check_3 = False  #594 (line in Coconut source)
            if not _coconut_case_match_check_3:  #594 (line in Coconut source)
                _coconut_match_set_name_annotated = _coconut_sentinel  #594 (line in Coconut source)
                if _coconut_match_temp_152:  #594 (line in Coconut source)
                    if TYPE_CHECKING:  #594 (line in Coconut source)
                        assert _coconut.isinstance(_coconut_case_match_to_3, _Annotated)  #594 (line in Coconut source)
                        _coconut_match_temp_153 = _coconut_case_match_to_3  #594 (line in Coconut source)
                    else:  #594 (line in Coconut source)
                        _coconut_match_temp_153 = _coconut_tuple_getitem(_coconut_case_match_to_3, _coconut_all_fields)  #594 (line in Coconut source)
                    if _coconut.len(_coconut_match_temp_153) >= 2:  #594 (line in Coconut source)
                        _coconut_match_set_name_annotated = _coconut_match_temp_153[1]  #594 (line in Coconut source)
                        _coconut_match_temp_154 = (_coconut.len(_coconut_match_temp_153) <= 2 if _coconut.len(_coconut.getattr(_coconut_case_match_to_3, "__match_args__")) <= 2 else _coconut.len(_coconut_match_temp_153) <= _coconut.len(_coconut.getattr(_coconut_case_match_to_3, "__match_args__")) and _coconut.all(i in _coconut.getattr(_coconut_case_match_to_3, "_coconut_data_defaults", {}) and _coconut_match_temp_153[i] == _coconut.getattr(_coconut_case_match_to_3, "_coconut_data_defaults", {})[i] for i in _coconut.range(2, _coconut.len(_coconut.getattr(_coconut_case_match_to_3, "__match_args__"))))) if _coconut.hasattr(_coconut_case_match_to_3, "__match_args__") else _coconut.len(_coconut_match_temp_153) == 2  #594 (line in Coconut source)
                        if _coconut_match_temp_154:  #594 (line in Coconut source)
                            _coconut_case_match_check_3 = True  #594 (line in Coconut source)
                if _coconut_case_match_check_3:  #594 (line in Coconut source)
                    if _coconut_match_set_name_annotated is not _coconut_sentinel:  #594 (line in Coconut source)
                        annotated = _coconut_match_set_name_annotated  #594 (line in Coconut source)

            if not _coconut_case_match_check_3 and not TYPE_CHECKING:  #594 (line in Coconut source)
                if not _coconut_match_temp_152:  #594 (line in Coconut source)
                    _coconut_match_temp_155 = _coconut_self_match(_Annotated, _coconut_case_match_to_3)  # type: _coconut.bool  #594 (line in Coconut source)
                    _coconut_case_match_check_3 = True  #594 (line in Coconut source)
                if _coconut_case_match_check_3:  #594 (line in Coconut source)
                    _coconut_case_match_check_3 = False  #594 (line in Coconut source)
                    if not _coconut_case_match_check_3 and not TYPE_CHECKING:  #594 (line in Coconut source)
                        if _coconut_match_temp_155:  #594 (line in Coconut source)
                            raise _coconut.TypeError("too many positional args in class match (pattern requires 2; '_Annotated' only supports 1)")  #594 (line in Coconut source)
                            _coconut_case_match_check_3 = True  #594 (line in Coconut source)

                    if not _coconut_case_match_check_3:  #594 (line in Coconut source)
                        _coconut_match_set_name_annotated = _coconut_sentinel  #594 (line in Coconut source)
                        if not _coconut_match_temp_155:  #594 (line in Coconut source)
                            _coconut_match_temp_156 = _coconut.getattr(_Annotated, '__match_args__', ())  # type: _coconut.typing.Any  #594 (line in Coconut source)
                            if not _coconut.isinstance(_coconut_match_temp_156, _coconut.tuple):  #594 (line in Coconut source)
                                raise _coconut.TypeError("_Annotated.__match_args__ must be a tuple")  #594 (line in Coconut source)
                            if _coconut.len(_coconut_match_temp_156) < 2:  #594 (line in Coconut source)
                                raise _coconut.TypeError("too many positional args in class match (pattern requires 2; '_Annotated' only supports %s)" % (_coconut.len(_coconut_match_temp_156),))  #594 (line in Coconut source)
                            _coconut_match_temp_157 = _coconut.getattr(_coconut_case_match_to_3, _coconut_match_temp_156[0], _coconut_sentinel)  #594 (line in Coconut source)
                            _coconut_match_temp_158 = _coconut.getattr(_coconut_case_match_to_3, _coconut_match_temp_156[1], _coconut_sentinel)  #594 (line in Coconut source)
                            if (_coconut_match_temp_157 is not _coconut_sentinel) and (_coconut_match_temp_158 is not _coconut_sentinel):  #594 (line in Coconut source)
                                _coconut_match_set_name_annotated = _coconut_match_temp_158  #594 (line in Coconut source)
                                _coconut_case_match_check_3 = True  #594 (line in Coconut source)
                        if _coconut_case_match_check_3:  #594 (line in Coconut source)
                            if _coconut_match_set_name_annotated is not _coconut_sentinel:  #594 (line in Coconut source)
                                annotated = _coconut_match_set_name_annotated  #594 (line in Coconut source)




        if _coconut_case_match_check_3 is True:  #594 (line in Coconut source)
            return annotated  #595 (line in Coconut source)
    if _coconut_case_match_check_3 is False:  #596 (line in Coconut source)
        if TYPE_CHECKING:  #596 (line in Coconut source)
            altered = _coconut_sentinel  #596 (line in Coconut source)
        _coconut_match_temp_159 = _Alter  #596 (line in Coconut source)
        if (TYPE_CHECKING or _coconut.isinstance(_coconut_case_match_to_3, _coconut_match_temp_159)):  #596 (line in Coconut source)
            _coconut_match_temp_160 = _coconut.getattr(_coconut_match_temp_159, "_coconut_is_data", False) or not TYPE_CHECKING and _coconut.isinstance(_coconut_match_temp_159, _coconut.tuple) and _coconut.all(_coconut.getattr(_coconut_x, "_coconut_is_data", False) for _coconut_x in _coconut_match_temp_159)  #596 (line in Coconut source)
            _coconut_case_match_check_3 = True  #596 (line in Coconut source)
        if _coconut_case_match_check_3:  #596 (line in Coconut source)
            _coconut_case_match_check_3 = False  #596 (line in Coconut source)
            if not _coconut_case_match_check_3:  #596 (line in Coconut source)
                _coconut_match_set_name_altered = _coconut_sentinel  #596 (line in Coconut source)
                if _coconut_match_temp_160:  #596 (line in Coconut source)
                    if TYPE_CHECKING:  #596 (line in Coconut source)
                        assert _coconut.isinstance(_coconut_case_match_to_3, _Alter)  #596 (line in Coconut source)
                        _coconut_match_temp_161 = _coconut_case_match_to_3  #596 (line in Coconut source)
                    else:  #596 (line in Coconut source)
                        _coconut_match_temp_161 = _coconut_tuple_getitem(_coconut_case_match_to_3, _coconut_all_fields)  #596 (line in Coconut source)
                    if _coconut.len(_coconut_match_temp_161) >= 2:  #596 (line in Coconut source)
                        _coconut_match_set_name_altered = _coconut_match_temp_161[1]  #596 (line in Coconut source)
                        _coconut_match_temp_162 = (_coconut.len(_coconut_match_temp_161) <= 2 if _coconut.len(_coconut.getattr(_coconut_case_match_to_3, "__match_args__")) <= 2 else _coconut.len(_coconut_match_temp_161) <= _coconut.len(_coconut.getattr(_coconut_case_match_to_3, "__match_args__")) and _coconut.all(i in _coconut.getattr(_coconut_case_match_to_3, "_coconut_data_defaults", {}) and _coconut_match_temp_161[i] == _coconut.getattr(_coconut_case_match_to_3, "_coconut_data_defaults", {})[i] for i in _coconut.range(2, _coconut.len(_coconut.getattr(_coconut_case_match_to_3, "__match_args__"))))) if _coconut.hasattr(_coconut_case_match_to_3, "__match_args__") else _coconut.len(_coconut_match_temp_161) == 2  #596 (line in Coconut source)
                        if _coconut_match_temp_162:  #596 (line in Coconut source)
                            _coconut_case_match_check_3 = True  #596 (line in Coconut source)
                if _coconut_case_match_check_3:  #596 (line in Coconut source)
                    if _coconut_match_set_name_altered is not _coconut_sentinel:  #596 (line in Coconut source)
                        altered = _coconut_match_set_name_altered  #596 (line in Coconut source)

            if not _coconut_case_match_check_3 and not TYPE_CHECKING:  #596 (line in Coconut source)
                if not _coconut_match_temp_160:  #596 (line in Coconut source)
                    _coconut_match_temp_163 = _coconut_self_match(_Alter, _coconut_case_match_to_3)  # type: _coconut.bool  #596 (line in Coconut source)
                    _coconut_case_match_check_3 = True  #596 (line in Coconut source)
                if _coconut_case_match_check_3:  #596 (line in Coconut source)
                    _coconut_case_match_check_3 = False  #596 (line in Coconut source)
                    if not _coconut_case_match_check_3 and not TYPE_CHECKING:  #596 (line in Coconut source)
                        if _coconut_match_temp_163:  #596 (line in Coconut source)
                            raise _coconut.TypeError("too many positional args in class match (pattern requires 2; '_Alter' only supports 1)")  #596 (line in Coconut source)
                            _coconut_case_match_check_3 = True  #596 (line in Coconut source)

                    if not _coconut_case_match_check_3:  #596 (line in Coconut source)
                        _coconut_match_set_name_altered = _coconut_sentinel  #596 (line in Coconut source)
                        if not _coconut_match_temp_163:  #596 (line in Coconut source)
                            _coconut_match_temp_164 = _coconut.getattr(_Alter, '__match_args__', ())  # type: _coconut.typing.Any  #596 (line in Coconut source)
                            if not _coconut.isinstance(_coconut_match_temp_164, _coconut.tuple):  #596 (line in Coconut source)
                                raise _coconut.TypeError("_Alter.__match_args__ must be a tuple")  #596 (line in Coconut source)
                            if _coconut.len(_coconut_match_temp_164) < 2:  #596 (line in Coconut source)
                                raise _coconut.TypeError("too many positional args in class match (pattern requires 2; '_Alter' only supports %s)" % (_coconut.len(_coconut_match_temp_164),))  #596 (line in Coconut source)
                            _coconut_match_temp_165 = _coconut.getattr(_coconut_case_match_to_3, _coconut_match_temp_164[0], _coconut_sentinel)  #596 (line in Coconut source)
                            _coconut_match_temp_166 = _coconut.getattr(_coconut_case_match_to_3, _coconut_match_temp_164[1], _coconut_sentinel)  #596 (line in Coconut source)
                            if (_coconut_match_temp_165 is not _coconut_sentinel) and (_coconut_match_temp_166 is not _coconut_sentinel):  #596 (line in Coconut source)
                                _coconut_match_set_name_altered = _coconut_match_temp_166  #596 (line in Coconut source)
                                _coconut_case_match_check_3 = True  #596 (line in Coconut source)
                        if _coconut_case_match_check_3:  #596 (line in Coconut source)
                            if _coconut_match_set_name_altered is not _coconut_sentinel:  #596 (line in Coconut source)
                                altered = _coconut_match_set_name_altered  #596 (line in Coconut source)




        if _coconut_case_match_check_3 is True:  #596 (line in Coconut source)
            return altered  #597 (line in Coconut source)
    return None  #599 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_child)  #582 (line in Coconut source)


@_coconut_tco  #602 (line in Coconut source)
def _fits_item(page: PageWidth, limit: float, cc: int, item: _Item, rest: T.Any, others: T.Any) -> bool:  #602 (line in Coconut source)
    i, flat, _, doc = item  #603 (line in Coconut source)
    next_doc: T.Any = _child(page, cc, item)  #604 (line in Coconut source)
    _coconut_case_match_to_4 = doc  #605 (line in Coconut source)
    _coconut_case_match_check_4 = False  # type: _coconut.bool  #606 (line in Coconut source)
    if TYPE_CHECKING:  #606 (line in Coconut source)
        t = _coconut_sentinel  #606 (line in Coconut source)
    _coconut_match_temp_167 = _Text  #606 (line in Coconut source)
    if (TYPE_CHECKING or _coconut.isinstance(_coconut_case_match_to_4, _coconut_match_temp_167)):  #606 (line in Coconut source)
        _coconut_match_temp_168 = _coconut.getattr(_coconut_match_temp_167, "_coconut_is_data", False) or not TYPE_CHECKING and _coconut.isinstance(_coconut_match_temp_167, _coconut.tuple) and _coconut.all(_coconut.getattr(_coconut_x, "_coconut_is_data", False) for _coconut_x in _coconut_match_temp_167)  #606 (line in Coconut source)
        _coconut_case_match_check_4 = True  #606 (line in Coconut source)
    if _coconut_case_match_check_4:  #606 (line in Coconut source)
        _coconut_case_match_check_4 = False  #606 (line in Coconut source)
        if not _coconut_case_match_check_4:  #606 (line in Coconut source)
            _coconut_match_set_name_t = _coconut_sentinel  #606 (line in Coconut source)
            if _coconut_match_temp_168:  #606 (line in Coconut source)
                if TYPE_CHECKING:  #606 (line in Coconut source)
                    assert _coconut.isinstance(_coconut_case_match_to_4, _Text)  #606 (line in Coconut source)
                    _coconut_match_temp_169 = _coconut_case_match_to_4  #606 (line in Coconut source)
                else:  #606 (line in Coconut source)
                    _coconut_match_temp_169 = _coconut_tuple_getitem(_coconut_case_match_to_4, _coconut_all_fields)  #606 (line in Coconut source)
                if _coconut.len(_coconut_match_temp_169) >= 1:  #606 (line in Coconut source)
                    _coconut_match_set_name_t = _coconut_match_temp_169[0]  #606 (line in Coconut source)
                    _coconut_match_temp_170 = (_coconut.len(_coconut_match_temp_169) <= 1 if _coconut.len(_coconut.getattr(_coconut_case_match_to_4, "__match_args__")) <= 1 else _coconut.len(_coconut_match_temp_169) <= _coconut.len(_coconut.getattr(_coconut_case_match_to_4, "__match_args__")) and _coconut.all(i in _coconut.getattr(_coconut_case_match_to_4, "_coconut_data_defaults", {}) and _coconut_match_temp_169[i] == _coconut.getattr(_coconut_case_match_to_4, "_coconut_data_defaults", {})[i] for i in _coconut.range(1, _coconut.len(_coconut.getattr(_coconut_case_match_to_4, "__match_args__"))))) if _coconut.hasattr(_coconut_case_match_to_4, "__match_args__") else _coconut.len(_coconut_match_temp_169) == 1  #606 (line in Coconut source)
                    if _coconut_match_temp_170:  #606 (line in Coconut source)
                        _coconut_case_match_check_4 = True  #606 (line in Coconut source)
            if _coconut_case_match_check_4:  #606 (line in Coconut source)
                if _coconut_match_set_name_t is not _coconut_sentinel:  #606 (line in Coconut source)
                    t = _coconut_match_set_name_t  #606 (line in Coconut source)

        if not _coconut_case_match_check_4 and not TYPE_CHECKING:  #606 (line in Coconut source)
            if not _coconut_match_temp_168:  #606 (line in Coconut source)
                _coconut_match_temp_171 = _coconut_self_match(_Text, _coconut_case_match_to_4)  # type: _coconut.bool  #606 (line in Coconut source)
                _coconut_case_match_check_4 = True  #606 (line in Coconut source)
            if _coconut_case_match_check_4:  #606 (line in Coconut source)
                _coconut_case_match_check_4 = False  #606 (line in Coconut source)
                if not _coconut_case_match_check_4 and not TYPE_CHECKING:  #606 (line in Coconut source)
                    _coconut_match_set_name_t = _coconut_sentinel  #606 (line in Coconut source)
                    if _coconut_match_temp_171:  #606 (line in Coconut source)
                        _coconut_match_set_name_t = _coconut_case_match_to_4  #606 (line in Coconut source)
                        _coconut_case_match_check_4 = True  #606 (line in Coconut source)
                    if _coconut_case_match_check_4:  #606 (line in Coconut source)
                        if _coconut_match_set_name_t is not _coconut_sentinel:  #606 (line in Coconut source)
                            t = _coconut_match_set_name_t  #606 (line in Coconut source)

                if not _coconut_case_match_check_4:  #606 (line in Coconut source)
                    _coconut_match_set_name_t = _coconut_sentinel  #606 (line in Coconut source)
                    if not _coconut_match_temp_171:  #606 (line in Coconut source)
                        _coconut_match_temp_172 = _coconut.getattr(_Text, '__match_args__', ())  # type: _coconut.typing.Any  #606 (line in Coconut source)
                        if not _coconut.isinstance(_coconut_match_temp_172, _coconut.tuple):  #606 (line in Coconut source)
                            raise _coconut.TypeError("_Text.__match_args__ must be a tuple")  #606 (line in Coconut source)
                        if _coconut.len(_coconut_match_temp_172) < 1:  #606 (line in Coconut source)
                            raise _coconut.TypeError("too many positional args in class match (pattern requires 1; '_Text' only supports %s)" % (_coconut.len(_coconut_match_temp_172),))  #606 (line in Coconut source)
                        _coconut_match_temp_173 = _coconut.getattr(_coconut_case_match_to_4, _coconut_match_temp_172[0], _coconut_sentinel)  #606 (line in Coconut source)
                        if _coconut_match_temp_173 is not _coconut_sentinel:  #606 (line in Coconut source)
                            _coconut_match_set_name_t = _coconut_match_temp_173  #606 (line in Coconut source)
                            _coconut_case_match_check_4 = True  #606 (line in Coconut source)
                    if _coconut_case_match_check_4:  #606 (line in Coconut source)
                        if _coconut_match_set_name_t is not _coconut_sentinel:  #606 (line in Coconut source)
                            t = _coconut_match_set_name_t  #606 (line in Coconut source)




    if _coconut_case_match_check_4 is True:  #606 (line in Coconut source)
        return _coconut_tail_call_of(_fits)(page, limit, ((cc + len(t), rest), others))  #607 (line in Coconut source)
    if _coconut_case_match_check_4 is False:  #608 (line in Coconut source)
        _coconut_match_temp_174 = _Line  #608 (line in Coconut source)
        if (TYPE_CHECKING or _coconut.isinstance(_coconut_case_match_to_4, _coconut_match_temp_174)):  #608 (line in Coconut source)
            _coconut_match_temp_175 = _coconut.getattr(_coconut_match_temp_174, "_coconut_is_data", False) or not TYPE_CHECKING and _coconut.isinstance(_coconut_match_temp_174, _coconut.tuple) and _coconut.all(_coconut.getattr(_coconut_x, "_coconut_is_data", False) for _coconut_x in _coconut_match_temp_174)  #608 (line in Coconut source)
            _coconut_case_match_check_4 = True  #608 (line in Coconut source)
        if _coconut_case_match_check_4:  #608 (line in Coconut source)
            _coconut_case_match_check_4 = False  #608 (line in Coconut source)
            if not _coconut_case_match_check_4:  #608 (line in Coconut source)
                if _coconut_match_temp_175:  #608 (line in Coconut source)
                    if TYPE_CHECKING:  #608 (line in Coconut source)
                        assert _coconut.isinstance(_coconut_case_match_to_4, _Line)  #608 (line in Coconut source)
                    _coconut_match_temp_176 = (_coconut_tuple_len(_coconut_case_match_to_4) <= 0 if _coconut.len(_coconut.getattr(_coconut_case_match_to_4, "__match_args__")) <= 0 else _coconut_tuple_len(_coconut_case_match_to_4) <= _coconut.len(_coconut.getattr(_coconut_case_match_to_4, "__match_args__")) and _coconut.all(i in _coconut.getattr(_coconut_case_match_to_4, "_coconut_data_defaults", {}) and _coconut_tuple_getitem(_coconut_case_match_to_4, i) == _coconut.getattr(_coconut_case_match_to_4, "_coconut_data_defaults", {})[i] for i in _coconut.range(0, _coconut.len(_coconut.getattr(_coconut_case_match_to_4, "__match_args__"))))) if _coconut.hasattr(_coconut_case_match_to_4, "__match_args__") else _coconut_tuple_len(_coconut_case_match_to_4) == 0  #608 (line in Coconut source)
                    if _coconut_match_temp_176:  #608 (line in Coconut source)
                        _coconut_case_match_check_4 = True  #608 (line in Coconut source)

            if not _coconut_case_match_check_4 and not TYPE_CHECKING:  #608 (line in Coconut source)
                if not _coconut_match_temp_175:  #608 (line in Coconut source)
                    _coconut_match_temp_177 = _coconut_self_match(_Line, _coconut_case_match_to_4)  # type: _coconut.bool  #608 (line in Coconut source)
                    _coconut_case_match_check_4 = True  #608 (line in Coconut source)
                if _coconut_case_match_check_4:  #608 (line in Coconut source)
                    _coconut_case_match_check_4 = False  #608 (line in Coconut source)
                    if not _coconut_case_match_check_4 and not TYPE_CHECKING:  #608 (line in Coconut source)
                        if _coconut_match_temp_177:  #608 (line in Coconut source)
                            _coconut_case_match_check_4 = True  #608 (line in Coconut source)

                    if not _coconut_case_match_check_4:  #608 (line in Coconut source)
                        if not _coconut_match_temp_177:  #608 (line in Coconut source)
                            _coconut_match_temp_178 = _coconut.getattr(_Line, '__match_args__', ())  # type: _coconut.typing.Any  #608 (line in Coconut source)
                            if not _coconut.isinstance(_coconut_match_temp_178, _coconut.tuple):  #608 (line in Coconut source)
                                raise _coconut.TypeError("_Line.__match_args__ must be a tuple")  #608 (line in Coconut source)
                            if _coconut.len(_coconut_match_temp_178) < 0:  #608 (line in Coconut source)
                                raise _coconut.TypeError("too many positional args in class match (pattern requires 0; '_Line' only supports %s)" % (_coconut.len(_coconut_match_temp_178),))  #608 (line in Coconut source)
                            _coconut_case_match_check_4 = True  #608 (line in Coconut source)




        if _coconut_case_match_check_4 is True:  #608 (line in Coconut source)
            return not flat or _fits(page, limit, others)  #609 (line in Coconut source)
    if _coconut_case_match_check_4 is False:  #610 (line in Coconut source)
        _coconut_match_temp_179 = _Fail  #610 (line in Coconut source)
        if (TYPE_CHECKING or _coconut.isinstance(_coconut_case_match_to_4, _coconut_match_temp_179)):  #610 (line in Coconut source)
            _coconut_match_temp_180 = _coconut.getattr(_coconut_match_temp_179, "_coconut_is_data", False) or not TYPE_CHECKING and _coconut.isinstance(_coconut_match_temp_179, _coconut.tuple) and _coconut.all(_coconut.getattr(_coconut_x, "_coconut_is_data", False) for _coconut_x in _coconut_match_temp_179)  #610 (line in Coconut source)
            _coconut_case_match_check_4 = True  #610 (line in Coconut source)
        if _coconut_case_match_check_4:  #610 (line in Coconut source)
            _coconut_case_match_check_4 = False  #610 (line in Coconut source)
            if not _coconut_case_match_check_4:  #610 (line in Coconut source)
                if _coconut_match_temp_180:  #610 (line in Coconut source)
                    if TYPE_CHECKING:  #610 (line in Coconut source)
                        assert _coconut.isinstance(_coconut_case_match_to_4, _Fail)  #610 (line in Coconut source)
                    _coconut_match_temp_181 = (_coconut_tuple_len(_coconut_case_match_to_4) <= 0 if _coconut.len(_coconut.getattr(_coconut_case_match_to_4, "__match_args__")) <= 0 else _coconut_tuple_len(_coconut_case_match_to_4) <= _coconut.len(_coconut.getattr(_coconut_case_match_to_4, "__match_args__")) and _coconut.all(i in _coconut.getattr(_coconut_case_match_to_4, "_coconut_data_defaults", {}) and _coconut_tuple_getitem(_coconut_case_match_to_4, i) == _coconut.getattr(_coconut_case_match_to_4, "_coconut_data_defaults", {})[i] for i in _coconut.range(0, _coconut.len(_coconut.getattr(_coconut_case_match_to_4, "__match_args__"))))) if _coconut.hasattr(_coconut_case_match_to_4, "__match_args__") else _coconut_tuple_len(_coconut_case_match_to_4) == 0  #610 (line in Coconut source)
                    if _coconut_match_temp_181:  #610 (line in Coconut source)
                        _coconut_case_match_check_4 = True  #610 (line in Coconut source)

            if not _coconut_case_match_check_4 and not TYPE_CHECKING:  #610 (line in Coconut source)
                if not _coconut_match_temp_180:  #610 (line in Coconut source)
                    _coconut_match_temp_182 = _coconut_self_match(_Fail, _coconut_case_match_to_4)  # type: _coconut.bool  #610 (line in Coconut source)
                    _coconut_case_match_check_4 = True  #610 (line in Coconut source)
                if _coconut_case_match_check_4:  #610 (line in Coconut source)
                    _coconut_case_match_check_4 = False  #610 (line in Coconut source)
                    if not _coconut_case_match_check_4 and not TYPE_CHECKING:  #610 (line in Coconut source)
                        if _coconut_match_temp_182:  #610 (line in Coconut source)
                            _coconut_case_match_check_4 = True  #610 (line in Coconut source)

                    if not _coconut_case_match_check_4:  #610 (line in Coconut source)
                        if not _coconut_match_temp_182:  #610 (line in Coconut source)
                            _coconut_match_temp_183 = _coconut.getattr(_Fail, '__match_args__', ())  # type: _coconut.typing.Any  #610 (line in Coconut source)
                            if not _coconut.isinstance(_coconut_match_temp_183, _coconut.tuple):  #610 (line in Coconut source)
                                raise _coconut.TypeError("_Fail.__match_args__ must be a tuple")  #610 (line in Coconut source)
                            if _coconut.len(_coconut_match_temp_183) < 0:  #610 (line in Coconut source)
                                raise _coconut.TypeError("too many positional args in class match (pattern requires 0; '_Fail' only supports %s)" % (_coconut.len(_coconut_match_temp_183),))  #610 (line in Coconut source)
                            _coconut_case_match_check_4 = True  #610 (line in Coconut source)




        if _coconut_case_match_check_4 is True:  #610 (line in Coconut source)
            return _coconut_tail_call_of(_fits)(page, limit, others)  #611 (line in Coconut source)
    if _coconut_case_match_check_4 is False:  #612 (line in Coconut source)
        if TYPE_CHECKING:  #612 (line in Coconut source)
            left = _coconut_sentinel  #612 (line in Coconut source)
            right = _coconut_sentinel  #612 (line in Coconut source)
        _coconut_match_temp_184 = _Cat  #612 (line in Coconut source)
        if (TYPE_CHECKING or _coconut.isinstance(_coconut_case_match_to_4, _coconut_match_temp_184)):  #612 (line in Coconut source)
            _coconut_match_temp_185 = _coconut.getattr(_coconut_match_temp_184, "_coconut_is_data", False) or not TYPE_CHECKING and _coconut.isinstance(_coconut_match_temp_184, _coconut.tuple) and _coconut.all(_coconut.getattr(_coconut_x, "_coconut_is_data", False) for _coconut_x in _coconut_match_temp_184)  #612 (line in Coconut source)
            _coconut_case_match_check_4 = True  #612 (line in Coconut source)
        if _coconut_case_match_check_4:  #612 (line in Coconut source)
            _coconut_case_match_check_4 = False  #612 (line in Coconut source)
            if not _coconut_case_match_check_4:  #612 (line in Coconut source)
                _coconut_match_set_name_left = _coconut_sentinel  #612 (line in Coconut source)
                _coconut_match_set_name_right = _coconut_sentinel  #612 (line in Coconut source)
                if _coconut_match_temp_185:  #612 (line in Coconut source)
                    if TYPE_CHECKING:  #612 (line in Coconut source)
                        assert _coconut.isinstance(_coconut_case_match_to_4, _Cat)  #612 (line in Coconut source)
                        _coconut_match_temp_186 = _coconut_case_match_to_4  #612 (line in Coconut source)
                    else:  #612 (line in Coconut source)
                        _coconut_match_temp_186 = _coconut_tuple_getitem(_coconut_case_match_to_4, _coconut_all_fields)  #612 (line in Coconut source)
                    if _coconut.len(_coconut_match_temp_186) >= 2:  #612 (line in Coconut source)
                        _coconut_match_set_name_left = _coconut_match_temp_186[0]  #612 (line in Coconut source)
                        _coconut_match_set_name_right = _coconut_match_temp_186[1]  #612 (line in Coconut source)
                        _coconut_match_temp_187 = (_coconut.len(_coconut_match_temp_186) <= 2 if _coconut.len(_coconut.getattr(_coconut_case_match_to_4, "__match_args__")) <= 2 else _coconut.len(_coconut_match_temp_186) <= _coconut.len(_coconut.getattr(_coconut_case_match_to_4, "__match_args__")) and _coconut.all(i in _coconut.getattr(_coconut_case_match_to_4, "_coconut_data_defaults", {}) and _coconut_match_temp_186[i] == _coconut.getattr(_coconut_case_match_to_4, "_coconut_data_defaults", {})[i] for i in _coconut.range(2, _coconut.len(_coconut.getattr(_coconut_case_match_to_4, "__match_args__"))))) if _coconut.hasattr(_coconut_case_match_to_4, "__match_args__") else _coconut.len(_coconut_match_temp_186) == 2  #612 (line in Coconut source)
                        if _coconut_match_temp_187:  #612 (line in Coconut source)
                            _coconut_case_match_check_4 = True  #612 (line in Coconut source)
                if _coconut_case_match_check_4:  #612 (line in Coconut source)
                    if _coconut_match_set_name_left is not _coconut_sentinel:  #612 (line in Coconut source)
                        left = _coconut_match_set_name_left  #612 (line in Coconut source)
                    if _coconut_match_set_name_right is not _coconut_sentinel:  #612 (line in Coconut source)
                        right = _coconut_match_set_name_right  #612 (line in Coconut source)

            if not _coconut_case_match_check_4 and not TYPE_CHECKING:  #612 (line in Coconut source)
                if not _coconut_match_temp_185:  #612 (line in Coconut source)
                    _coconut_match_temp_188 = _coconut_self_match(_Cat, _coconut_case_match_to_4)  # type: _coconut.bool  #612 (line in Coconut source)
                    _coconut_case_match_check_4 = True  #612 (line in Coconut source)
                if _coconut_case_match_check_4:  #612 (line in Coconut source)
                    _coconut_case_match_check_4 = False  #612 (line in Coconut source)
                    if not _coconut_case_match_check_4 and not TYPE_CHECKING:  #612 (line in Coconut source)
                        if _coconut_match_temp_188:  #612 (line in Coconut source)
                            raise _coconut.TypeError("too many positional args in class match (pattern requires 2; '_Cat' only supports 1)")  #612 (line in Coconut source)
                            _coconut_case_match_check_4 = True  #612 (line in Coconut source)

                    if not _coconut_case_match_check_4:  #612 (line in Coconut source)
                        _coconut_match_set_name_left = _coconut_sentinel  #612 (line in Coconut source)
                        _coconut_match_set_name_right = _coconut_sentinel  #612 (line in Coconut source)
                        if not _coconut_match_temp_188:  #612 (line in Coconut source)
                            _coconut_match_temp_189 = _coconut.getattr(_Cat, '__match_args__', ())  # type: _coconut.typing.Any  #612 (line in Coconut source)
                            if not _coconut.isinstance(_coconut_match_temp_189, _coconut.tuple):  #612 (line in Coconut source)
                                raise _coconut.TypeError("_Cat.__match_args__ must be a tuple")  #612 (line in Coconut source)
                            if _coconut.len(_coconut_match_temp_189) < 2:  #612 (line in Coconut source)
                                raise _coconut.TypeError("too many positional args in class match (pattern requires 2; '_Cat' only supports %s)" % (_coconut.len(_coconut_match_temp_189),))  #612 (line in Coconut source)
                            _coconut_match_temp_190 = _coconut.getattr(_coconut_case_match_to_4, _coconut_match_temp_189[0], _coconut_sentinel)  #612 (line in Coconut source)
                            _coconut_match_temp_191 = _coconut.getattr(_coconut_case_match_to_4, _coconut_match_temp_189[1], _coconut_sentinel)  #612 (line in Coconut source)
                            if (_coconut_match_temp_190 is not _coconut_sentinel) and (_coconut_match_temp_191 is not _coconut_sentinel):  #612 (line in Coconut source)
                                _coconut_match_set_name_left = _coconut_match_temp_190  #612 (line in Coconut source)
                                _coconut_match_set_name_right = _coconut_match_temp_191  #612 (line in Coconut source)
                                _coconut_case_match_check_4 = True  #612 (line in Coconut source)
                        if _coconut_case_match_check_4:  #612 (line in Coconut source)
                            if _coconut_match_set_name_left is not _coconut_sentinel:  #612 (line in Coconut source)
                                left = _coconut_match_set_name_left  #612 (line in Coconut source)
                            if _coconut_match_set_name_right is not _coconut_sentinel:  #612 (line in Coconut source)
                                right = _coconut_match_set_name_right  #612 (line in Coconut source)




        if _coconut_case_match_check_4 is True:  #612 (line in Coconut source)
            return _coconut_tail_call_of(_fits)(page, limit, ((cc, _push(item, left, _push(item, right, rest))), others))  #613 (line in Coconut source)
    if _coconut_case_match_check_4 is False:  #614 (line in Coconut source)
        if TYPE_CHECKING:  #614 (line in Coconut source)
            j = _coconut_sentinel  #614 (line in Coconut source)
        _coconut_match_temp_192 = _Nest  #614 (line in Coconut source)
        if (TYPE_CHECKING or _coconut.isinstance(_coconut_case_match_to_4, _coconut_match_temp_192)):  #614 (line in Coconut source)
            _coconut_match_temp_193 = _coconut.getattr(_coconut_match_temp_192, "_coconut_is_data", False) or not TYPE_CHECKING and _coconut.isinstance(_coconut_match_temp_192, _coconut.tuple) and _coconut.all(_coconut.getattr(_coconut_x, "_coconut_is_data", False) for _coconut_x in _coconut_match_temp_192)  #614 (line in Coconut source)
            _coconut_case_match_check_4 = True  #614 (line in Coconut source)
        if _coconut_case_match_check_4:  #614 (line in Coconut source)
            _coconut_case_match_check_4 = False  #614 (line in Coconut source)
            if not _coconut_case_match_check_4:  #614 (line in Coconut source)
                _coconut_match_set_name_j = _coconut_sentinel  #614 (line in Coconut source)
                if _coconut_match_temp_193:  #614 (line in Coconut source)
                    if TYPE_CHECKING:  #614 (line in Coconut source)
                        assert _coconut.isinstance(_coconut_case_match_to_4, _Nest)  #614 (line in Coconut source)
                        _coconut_match_temp_194 = _coconut_case_match_to_4  #614 (line in Coconut source)
                    else:  #614 (line in Coconut source)
                        _coconut_match_temp_194 = _coconut_tuple_getitem(_coconut_case_match_to_4, _coconut_all_fields)  #614 (line in Coconut source)
                    if _coconut.len(_coconut_match_temp_194) >= 2:  #614 (line in Coconut source)
                        _coconut_match_set_name_j = _coconut_match_temp_194[0]  #614 (line in Coconut source)
                        _coconut_match_temp_195 = (_coconut.len(_coconut_match_temp_194) <= 2 if _coconut.len(_coconut.getattr(_coconut_case_match_to_4, "__match_args__")) <= 2 else _coconut.len(_coconut_match_temp_194) <= _coconut.len(_coconut.getattr(_coconut_case_match_to_4, "__match_args__")) and _coconut.all(i in _coconut.getattr(_coconut_case_match_to_4, "_coconut_data_defaults", {}) and _coconut_match_temp_194[i] == _coconut.getattr(_coconut_case_match_to_4, "_coconut_data_defaults", {})[i] for i in _coconut.range(2, _coconut.len(_coconut.getattr(_coconut_case_match_to_4, "__match_args__"))))) if _coconut.hasattr(_coconut_case_match_to_4, "__match_args__") else _coconut.len(_coconut_match_temp_194) == 2  #614 (line in Coconut source)
                        if _coconut_match_temp_195:  #614 (line in Coconut source)
                            _coconut_case_match_check_4 = True  #614 (line in Coconut source)
                if _coconut_case_match_check_4:  #614 (line in Coconut source)
                    if _coconut_match_set_name_j is not _coconut_sentinel:  #614 (line in Coconut source)
                        j = _coconut_match_set_name_j  #614 (line in Coconut source)

            if not _coconut_case_match_check_4 and not TYPE_CHECKING:  #614 (line in Coconut source)
                if not _coconut_match_temp_193:  #614 (line in Coconut source)
                    _coconut_match_temp_196 = _coconut_self_match(_Nest, _coconut_case_match_to_4)  # type: _coconut.bool  #614 (line in Coconut source)
                    _coconut_case_match_check_4 = True  #614 (line in Coconut source)
                if _coconut_case_match_check_4:  #614 (line in Coconut source)
                    _coconut_case_match_check_4 = False  #614 (line in Coconut source)
                    if not _coconut_case_match_check_4 and not TYPE_CHECKING:  #614 (line in Coconut source)
                        if _coconut_match_temp_196:  #614 (line in Coconut source)
                            raise _coconut.TypeError("too many positional args in class match (pattern requires 2; '_Nest' only supports 1)")  #614 (line in Coconut source)
                            _coconut_case_match_check_4 = True  #614 (line in Coconut source)

                    if not _coconut_case_match_check_4:  #614 (line in Coconut source)
                        _coconut_match_set_name_j = _coconut_sentinel  #614 (line in Coconut source)
                        if not _coconut_match_temp_196:  #614 (line in Coconut source)
                            _coconut_match_temp_197 = _coconut.getattr(_Nest, '__match_args__', ())  # type: _coconut.typing.Any  #614 (line in Coconut source)
                            if not _coconut.isinstance(_coconut_match_temp_197, _coconut.tuple):  #614 (line in Coconut source)
                                raise _coconut.TypeError("_Nest.__match_args__ must be a tuple")  #614 (line in Coconut source)
                            if _coconut.len(_coconut_match_temp_197) < 2:  #614 (line in Coconut source)
                                raise _coconut.TypeError("too many positional args in class match (pattern requires 2; '_Nest' only supports %s)" % (_coconut.len(_coconut_match_temp_197),))  #614 (line in Coconut source)
                            _coconut_match_temp_198 = _coconut.getattr(_coconut_case_match_to_4, _coconut_match_temp_197[0], _coconut_sentinel)  #614 (line in Coconut source)
                            _coconut_match_temp_199 = _coconut.getattr(_coconut_case_match_to_4, _coconut_match_temp_197[1], _coconut_sentinel)  #614 (line in Coconut source)
                            if (_coconut_match_temp_198 is not _coconut_sentinel) and (_coconut_match_temp_199 is not _coconut_sentinel):  #614 (line in Coconut source)
                                _coconut_match_set_name_j = _coconut_match_temp_198  #614 (line in Coconut source)
                                _coconut_case_match_check_4 = True  #614 (line in Coconut source)
                        if _coconut_case_match_check_4:  #614 (line in Coconut source)
                            if _coconut_match_set_name_j is not _coconut_sentinel:  #614 (line in Coconut source)
                                j = _coconut_match_set_name_j  #614 (line in Coconut source)




        if _coconut_case_match_check_4 is True:  #614 (line in Coconut source)
            return _coconut_tail_call_of(_fits)(page, limit, ((cc, (item._replace(indent=i + j, doc=next_doc), rest)), others))  #615 (line in Coconut source)
    if _coconut_case_match_check_4 is False:  #616 (line in Coconut source)
        if TYPE_CHECKING:  #616 (line in Coconut source)
            x = _coconut_sentinel  #616 (line in Coconut source)
            y = _coconut_sentinel  #616 (line in Coconut source)
        _coconut_match_temp_200 = _Union  #616 (line in Coconut source)
        if (TYPE_CHECKING or _coconut.isinstance(_coconut_case_match_to_4, _coconut_match_temp_200)):  #616 (line in Coconut source)
            _coconut_match_temp_201 = _coconut.getattr(_coconut_match_temp_200, "_coconut_is_data", False) or not TYPE_CHECKING and _coconut.isinstance(_coconut_match_temp_200, _coconut.tuple) and _coconut.all(_coconut.getattr(_coconut_x, "_coconut_is_data", False) for _coconut_x in _coconut_match_temp_200)  #616 (line in Coconut source)
            _coconut_case_match_check_4 = True  #616 (line in Coconut source)
        if _coconut_case_match_check_4:  #616 (line in Coconut source)
            _coconut_case_match_check_4 = False  #616 (line in Coconut source)
            if not _coconut_case_match_check_4:  #616 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  #616 (line in Coconut source)
                _coconut_match_set_name_y = _coconut_sentinel  #616 (line in Coconut source)
                if _coconut_match_temp_201:  #616 (line in Coconut source)
                    if TYPE_CHECKING:  #616 (line in Coconut source)
                        assert _coconut.isinstance(_coconut_case_match_to_4, _Union)  #616 (line in Coconut source)
                        _coconut_match_temp_202 = _coconut_case_match_to_4  #616 (line in Coconut source)
                    else:  #616 (line in Coconut source)
                        _coconut_match_temp_202 = _coconut_tuple_getitem(_coconut_case_match_to_4, _coconut_all_fields)  #616 (line in Coconut source)
                    if _coconut.len(_coconut_match_temp_202) >= 2:  #616 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_202[0]  #616 (line in Coconut source)
                        _coconut_match_set_name_y = _coconut_match_temp_202[1]  #616 (line in Coconut source)
                        _coconut_match_temp_203 = (_coconut.len(_coconut_match_temp_202) <= 2 if _coconut.len(_coconut.getattr(_coconut_case_match_to_4, "__match_args__")) <= 2 else _coconut.len(_coconut_match_temp_202) <= _coconut.len(_coconut.getattr(_coconut_case_match_to_4, "__match_args__")) and _coconut.all(i in _coconut.getattr(_coconut_case_match_to_4, "_coconut_data_defaults", {}) and _coconut_match_temp_202[i] == _coconut.getattr(_coconut_case_match_to_4, "_coconut_data_defaults", {})[i] for i in _coconut.range(2, _coconut.len(_coconut.getattr(_coconut_case_match_to_4, "__match_args__"))))) if _coconut.hasattr(_coconut_case_match_to_4, "__match_args__") else _coconut.len(_coconut_match_temp_202) == 2  #616 (line in Coconut source)
                        if _coconut_match_temp_203:  #616 (line in Coconut source)
                            _coconut_case_match_check_4 = True  #616 (line in Coconut source)
                if _coconut_case_match_check_4:  #616 (line in Coconut source)
                    if _coconut_match_set_name_x is not _coconut_sentinel:  #616 (line in Coconut source)
                        x = _coconut_match_set_name_x  #616 (line in Coconut source)
                    if _coconut_match_set_name_y is not _coconut_sentinel:  #616 (line in Coconut source)
                        y = _coconut_match_set_name_y  #616 (line in Coconut source)

            if not _coconut_case_match_check_4 and not TYPE_CHECKING:  #616 (line in Coconut source)
                if not _coconut_match_temp_201:  #616 (line in Coconut source)
                    _coconut_match_temp_204 = _coconut_self_match(_Union, _coconut_case_match_to_4)  # type: _coconut.bool  #616 (line in Coconut source)
                    _coconut_case_match_check_4 = True  #616 (line in Coconut source)
                if _coconut_case_match_check_4:  #616 (line in Coconut source)
                    _coconut_case_match_check_4 = False  #616 (line in Coconut source)
                    if not _coconut_case_match_check_4 and not TYPE_CHECKING:  #616 (line in Coconut source)
                        if _coconut_match_temp_204:  #616 (line in Coconut source)
                            raise _coconut.TypeError("too many positional args in class match (pattern requires 2; '_Union' only supports 1)")  #616 (line in Coconut source)
                            _coconut_case_match_check_4 = True  #616 (line in Coconut source)

                    if not _coconut_case_match_check_4:  #616 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_sentinel  #616 (line in Coconut source)
                        _coconut_match_set_name_y = _coconut_sentinel  #616 (line in Coconut source)
                        if not _coconut_match_temp_204:  #616 (line in Coconut source)
                            _coconut_match_temp_205 = _coconut.getattr(_Union, '__match_args__', ())  # type: _coconut.typing.Any  #616 (line in Coconut source)
                            if not _coconut.isinstance(_coconut_match_temp_205, _coconut.tuple):  #616 (line in Coconut source)
                                raise _coconut.TypeError("_Union.__match_args__ must be a tuple")  #616 (line in Coconut source)
                            if _coconut.len(_coconut_match_temp_205) < 2:  #616 (line in Coconut source)
                                raise _coconut.TypeError("too many positional args in class match (pattern requires 2; '_Union' only supports %s)" % (_coconut.len(_coconut_match_temp_205),))  #616 (line in Coconut source)
                            _coconut_match_temp_206 = _coconut.getattr(_coconut_case_match_to_4, _coconut_match_temp_205[0], _coconut_sentinel)  #616 (line in Coconut source)
                            _coconut_match_temp_207 = _coconut.getattr(_coconut_case_match_to_4, _coconut_match_temp_205[1], _coconut_sentinel)  #616 (line in Coconut source)
                            if (_coconut_match_temp_206 is not _coconut_sentinel) and (_coconut_match_temp_207 is not _coconut_sentinel):  #616 (line in Coconut source)
                                _coconut_match_set_name_x = _coconut_match_temp_206  #616 (line in Coconut source)
                                _coconut_match_set_name_y = _coconut_match_temp_207  #616 (line in Coconut source)
                                _coconut_case_match_check_4 = True  #616 (line in Coconut source)
                        if _coconut_case_match_check_4:  #616 (line in Coconut source)
                            if _coconut_match_set_name_x is not _coconut_sentinel:  #616 (line in Coconut source)
                                x = _coconut_match_set_name_x  #616 (line in Coconut source)
                            if _coconut_match_set_name_y is not _coconut_sentinel:  #616 (line in Coconut source)
                                y = _coconut_match_set_name_y  #616 (line in Coconut source)




        if _coconut_case_match_check_4 is True:  #616 (line in Coconut source)
            return _coconut_tail_call_of(_fits)(page, limit, ((cc, (item._replace(flat=True, doc=x), rest)), others if flat else ((cc, _push(item, y, rest)), others)))  #617 (line in Coconut source)
    if _coconut_case_match_check_4 is False:  #625 (line in Coconut source)
        _coconut_case_match_check_4 = True  #625 (line in Coconut source)
        if _coconut_case_match_check_4 and not (next_doc is not None):  #625 (line in Coconut source)
            _coconut_case_match_check_4 = False  #625 (line in Coconut source)
        if _coconut_case_match_check_4 is True:  #625 (line in Coconut source)
            if TYPE_CHECKING:  #625 (line in Coconut source)
                assert next_doc is not None  #625 (line in Coconut source)
            return _coconut_tail_call_of(_fits)(page, limit, ((cc, _push(item, next_doc, rest)), others))  #626 (line in Coconut source)
    if _coconut_case_match_check_4 is False:  #627 (line in Coconut source)
        return _coconut_tail_call_of(_fits)(page, limit, ((cc, rest), others))  #628 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_fits_item)  #602 (line in Coconut source)


def _fix_trailing(out: T.Any) -> SimpleDocStream:  #631 (line in Coconut source)
# out as a tuple in order, dropping the indentation of empty lines
    _coconut_where_elems_0 = ((tuple)((map)(_coconut.operator.itemgetter((0)), (takewhile)(bool, (iterate)(_coconut.operator.itemgetter((1)), out)))))[::-1]  #637 (line in Coconut source)


    return tuple((SLine(0) if (isinstance)(x, SLine) and (after is None or (isinstance)(after, SLine)) else x for x, after in zip(_coconut_where_elems_0, _coconut_where_elems_0[1:] + (None,))))  #633 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_fix_trailing)  #631 (line in Coconut source)


@_coconut_tco  #633 (line in Coconut source)
def layoutPretty(options: LayoutOptions, doc: T.Any) -> SimpleDocStream:  #640 (line in Coconut source)
    """
    layoutPretty :: LayoutOptions -> Doc ann -> SimpleDocStream ann
    -- a group goes on one line if it, and the rest of the line after it,
    --  fits in the page width (and the ribbon: lineLength * ribbonFraction
    --  non-indentation characters)
    """  #646 (line in Coconut source)
    return _coconut_tail_call_of(_layout)(options.layoutPageWidth, _doc(doc))  #647 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(layoutPretty)  #640 (line in Coconut source)


layoutSmart = layoutPretty  #650 (line in Coconut source)


@_coconut_tco  #653 (line in Coconut source)
def layoutCompact(doc: T.Any) -> SimpleDocStream:  #653 (line in Coconut source)
    """
    layoutCompact :: Doc ann -> SimpleDocStream ann
    -- every group broken and no indentation: fast, for output read by programs
    """  #657 (line in Coconut source)
    return _coconut_tail_call_of(_layout)(None, _doc(doc))  #658 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(layoutCompact)  #653 (line in Coconut source)


def _render(x: SimpleDoc) -> str:  #661 (line in Coconut source)
    _coconut_case_match_to_5 = x  #662 (line in Coconut source)
    _coconut_case_match_check_5 = False  # type: _coconut.bool  #663 (line in Coconut source)
    if TYPE_CHECKING:  #663 (line in Coconut source)
        t = _coconut_sentinel  #663 (line in Coconut source)
    _coconut_match_temp_208 = SText  #663 (line in Coconut source)
    if (TYPE_CHECKING or _coconut.isinstance(_coconut_case_match_to_5, _coconut_match_temp_208)):  #663 (line in Coconut source)
        _coconut_match_temp_209 = _coconut.getattr(_coconut_match_temp_208, "_coconut_is_data", False) or not TYPE_CHECKING and _coconut.isinstance(_coconut_match_temp_208, _coconut.tuple) and _coconut.all(_coconut.getattr(_coconut_x, "_coconut_is_data", False) for _coconut_x in _coconut_match_temp_208)  #663 (line in Coconut source)
        _coconut_case_match_check_5 = True  #663 (line in Coconut source)
    if _coconut_case_match_check_5:  #663 (line in Coconut source)
        _coconut_case_match_check_5 = False  #663 (line in Coconut source)
        if not _coconut_case_match_check_5:  #663 (line in Coconut source)
            _coconut_match_set_name_t = _coconut_sentinel  #663 (line in Coconut source)
            if _coconut_match_temp_209:  #663 (line in Coconut source)
                if TYPE_CHECKING:  #663 (line in Coconut source)
                    assert _coconut.isinstance(_coconut_case_match_to_5, SText)  #663 (line in Coconut source)
                    _coconut_match_temp_210 = _coconut_case_match_to_5  #663 (line in Coconut source)
                else:  #663 (line in Coconut source)
                    _coconut_match_temp_210 = _coconut_tuple_getitem(_coconut_case_match_to_5, _coconut_all_fields)  #663 (line in Coconut source)
                if _coconut.len(_coconut_match_temp_210) >= 1:  #663 (line in Coconut source)
                    _coconut_match_set_name_t = _coconut_match_temp_210[0]  #663 (line in Coconut source)
                    _coconut_match_temp_211 = (_coconut.len(_coconut_match_temp_210) <= 1 if _coconut.len(_coconut.getattr(_coconut_case_match_to_5, "__match_args__")) <= 1 else _coconut.len(_coconut_match_temp_210) <= _coconut.len(_coconut.getattr(_coconut_case_match_to_5, "__match_args__")) and _coconut.all(i in _coconut.getattr(_coconut_case_match_to_5, "_coconut_data_defaults", {}) and _coconut_match_temp_210[i] == _coconut.getattr(_coconut_case_match_to_5, "_coconut_data_defaults", {})[i] for i in _coconut.range(1, _coconut.len(_coconut.getattr(_coconut_case_match_to_5, "__match_args__"))))) if _coconut.hasattr(_coconut_case_match_to_5, "__match_args__") else _coconut.len(_coconut_match_temp_210) == 1  #663 (line in Coconut source)
                    if _coconut_match_temp_211:  #663 (line in Coconut source)
                        _coconut_case_match_check_5 = True  #663 (line in Coconut source)
            if _coconut_case_match_check_5:  #663 (line in Coconut source)
                if _coconut_match_set_name_t is not _coconut_sentinel:  #663 (line in Coconut source)
                    t = _coconut_match_set_name_t  #663 (line in Coconut source)

        if not _coconut_case_match_check_5 and not TYPE_CHECKING:  #663 (line in Coconut source)
            if not _coconut_match_temp_209:  #663 (line in Coconut source)
                _coconut_match_temp_212 = _coconut_self_match(SText, _coconut_case_match_to_5)  # type: _coconut.bool  #663 (line in Coconut source)
                _coconut_case_match_check_5 = True  #663 (line in Coconut source)
            if _coconut_case_match_check_5:  #663 (line in Coconut source)
                _coconut_case_match_check_5 = False  #663 (line in Coconut source)
                if not _coconut_case_match_check_5 and not TYPE_CHECKING:  #663 (line in Coconut source)
                    _coconut_match_set_name_t = _coconut_sentinel  #663 (line in Coconut source)
                    if _coconut_match_temp_212:  #663 (line in Coconut source)
                        _coconut_match_set_name_t = _coconut_case_match_to_5  #663 (line in Coconut source)
                        _coconut_case_match_check_5 = True  #663 (line in Coconut source)
                    if _coconut_case_match_check_5:  #663 (line in Coconut source)
                        if _coconut_match_set_name_t is not _coconut_sentinel:  #663 (line in Coconut source)
                            t = _coconut_match_set_name_t  #663 (line in Coconut source)

                if not _coconut_case_match_check_5:  #663 (line in Coconut source)
                    _coconut_match_set_name_t = _coconut_sentinel  #663 (line in Coconut source)
                    if not _coconut_match_temp_212:  #663 (line in Coconut source)
                        _coconut_match_temp_213 = _coconut.getattr(SText, '__match_args__', ())  # type: _coconut.typing.Any  #663 (line in Coconut source)
                        if not _coconut.isinstance(_coconut_match_temp_213, _coconut.tuple):  #663 (line in Coconut source)
                            raise _coconut.TypeError("SText.__match_args__ must be a tuple")  #663 (line in Coconut source)
                        if _coconut.len(_coconut_match_temp_213) < 1:  #663 (line in Coconut source)
                            raise _coconut.TypeError("too many positional args in class match (pattern requires 1; 'SText' only supports %s)" % (_coconut.len(_coconut_match_temp_213),))  #663 (line in Coconut source)
                        _coconut_match_temp_214 = _coconut.getattr(_coconut_case_match_to_5, _coconut_match_temp_213[0], _coconut_sentinel)  #663 (line in Coconut source)
                        if _coconut_match_temp_214 is not _coconut_sentinel:  #663 (line in Coconut source)
                            _coconut_match_set_name_t = _coconut_match_temp_214  #663 (line in Coconut source)
                            _coconut_case_match_check_5 = True  #663 (line in Coconut source)
                    if _coconut_case_match_check_5:  #663 (line in Coconut source)
                        if _coconut_match_set_name_t is not _coconut_sentinel:  #663 (line in Coconut source)
                            t = _coconut_match_set_name_t  #663 (line in Coconut source)




    if _coconut_case_match_check_5 is True:  #663 (line in Coconut source)
        return t  #664 (line in Coconut source)
    if _coconut_case_match_check_5 is False:  #665 (line in Coconut source)
        if TYPE_CHECKING:  #665 (line in Coconut source)
            i = _coconut_sentinel  #665 (line in Coconut source)
        _coconut_match_temp_215 = SLine  #665 (line in Coconut source)
        if (TYPE_CHECKING or _coconut.isinstance(_coconut_case_match_to_5, _coconut_match_temp_215)):  #665 (line in Coconut source)
            _coconut_match_temp_216 = _coconut.getattr(_coconut_match_temp_215, "_coconut_is_data", False) or not TYPE_CHECKING and _coconut.isinstance(_coconut_match_temp_215, _coconut.tuple) and _coconut.all(_coconut.getattr(_coconut_x, "_coconut_is_data", False) for _coconut_x in _coconut_match_temp_215)  #665 (line in Coconut source)
            _coconut_case_match_check_5 = True  #665 (line in Coconut source)
        if _coconut_case_match_check_5:  #665 (line in Coconut source)
            _coconut_case_match_check_5 = False  #665 (line in Coconut source)
            if not _coconut_case_match_check_5:  #665 (line in Coconut source)
                _coconut_match_set_name_i = _coconut_sentinel  #665 (line in Coconut source)
                if _coconut_match_temp_216:  #665 (line in Coconut source)
                    if TYPE_CHECKING:  #665 (line in Coconut source)
                        assert _coconut.isinstance(_coconut_case_match_to_5, SLine)  #665 (line in Coconut source)
                        _coconut_match_temp_217 = _coconut_case_match_to_5  #665 (line in Coconut source)
                    else:  #665 (line in Coconut source)
                        _coconut_match_temp_217 = _coconut_tuple_getitem(_coconut_case_match_to_5, _coconut_all_fields)  #665 (line in Coconut source)
                    if _coconut.len(_coconut_match_temp_217) >= 1:  #665 (line in Coconut source)
                        _coconut_match_set_name_i = _coconut_match_temp_217[0]  #665 (line in Coconut source)
                        _coconut_match_temp_218 = (_coconut.len(_coconut_match_temp_217) <= 1 if _coconut.len(_coconut.getattr(_coconut_case_match_to_5, "__match_args__")) <= 1 else _coconut.len(_coconut_match_temp_217) <= _coconut.len(_coconut.getattr(_coconut_case_match_to_5, "__match_args__")) and _coconut.all(i in _coconut.getattr(_coconut_case_match_to_5, "_coconut_data_defaults", {}) and _coconut_match_temp_217[i] == _coconut.getattr(_coconut_case_match_to_5, "_coconut_data_defaults", {})[i] for i in _coconut.range(1, _coconut.len(_coconut.getattr(_coconut_case_match_to_5, "__match_args__"))))) if _coconut.hasattr(_coconut_case_match_to_5, "__match_args__") else _coconut.len(_coconut_match_temp_217) == 1  #665 (line in Coconut source)
                        if _coconut_match_temp_218:  #665 (line in Coconut source)
                            _coconut_case_match_check_5 = True  #665 (line in Coconut source)
                if _coconut_case_match_check_5:  #665 (line in Coconut source)
                    if _coconut_match_set_name_i is not _coconut_sentinel:  #665 (line in Coconut source)
                        i = _coconut_match_set_name_i  #665 (line in Coconut source)

            if not _coconut_case_match_check_5 and not TYPE_CHECKING:  #665 (line in Coconut source)
                if not _coconut_match_temp_216:  #665 (line in Coconut source)
                    _coconut_match_temp_219 = _coconut_self_match(SLine, _coconut_case_match_to_5)  # type: _coconut.bool  #665 (line in Coconut source)
                    _coconut_case_match_check_5 = True  #665 (line in Coconut source)
                if _coconut_case_match_check_5:  #665 (line in Coconut source)
                    _coconut_case_match_check_5 = False  #665 (line in Coconut source)
                    if not _coconut_case_match_check_5 and not TYPE_CHECKING:  #665 (line in Coconut source)
                        _coconut_match_set_name_i = _coconut_sentinel  #665 (line in Coconut source)
                        if _coconut_match_temp_219:  #665 (line in Coconut source)
                            _coconut_match_set_name_i = _coconut_case_match_to_5  #665 (line in Coconut source)
                            _coconut_case_match_check_5 = True  #665 (line in Coconut source)
                        if _coconut_case_match_check_5:  #665 (line in Coconut source)
                            if _coconut_match_set_name_i is not _coconut_sentinel:  #665 (line in Coconut source)
                                i = _coconut_match_set_name_i  #665 (line in Coconut source)

                    if not _coconut_case_match_check_5:  #665 (line in Coconut source)
                        _coconut_match_set_name_i = _coconut_sentinel  #665 (line in Coconut source)
                        if not _coconut_match_temp_219:  #665 (line in Coconut source)
                            _coconut_match_temp_220 = _coconut.getattr(SLine, '__match_args__', ())  # type: _coconut.typing.Any  #665 (line in Coconut source)
                            if not _coconut.isinstance(_coconut_match_temp_220, _coconut.tuple):  #665 (line in Coconut source)
                                raise _coconut.TypeError("SLine.__match_args__ must be a tuple")  #665 (line in Coconut source)
                            if _coconut.len(_coconut_match_temp_220) < 1:  #665 (line in Coconut source)
                                raise _coconut.TypeError("too many positional args in class match (pattern requires 1; 'SLine' only supports %s)" % (_coconut.len(_coconut_match_temp_220),))  #665 (line in Coconut source)
                            _coconut_match_temp_221 = _coconut.getattr(_coconut_case_match_to_5, _coconut_match_temp_220[0], _coconut_sentinel)  #665 (line in Coconut source)
                            if _coconut_match_temp_221 is not _coconut_sentinel:  #665 (line in Coconut source)
                                _coconut_match_set_name_i = _coconut_match_temp_221  #665 (line in Coconut source)
                                _coconut_case_match_check_5 = True  #665 (line in Coconut source)
                        if _coconut_case_match_check_5:  #665 (line in Coconut source)
                            if _coconut_match_set_name_i is not _coconut_sentinel:  #665 (line in Coconut source)
                                i = _coconut_match_set_name_i  #665 (line in Coconut source)




        if _coconut_case_match_check_5 is True:  #665 (line in Coconut source)
            return "\n" + " " * i  #666 (line in Coconut source)
    if _coconut_case_match_check_5 is False:  #667 (line in Coconut source)
        return ""  #668 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_render)  #661 (line in Coconut source)


@_coconut_tco  #671 (line in Coconut source)
def renderString(stream: SimpleDocStream) -> str:  #671 (line in Coconut source)
    """
    renderString :: SimpleDocStream ann -> String
    -- (Prettyprinter.Render.String) annotations are dropped
    """  #675 (line in Coconut source)
    return _coconut_tail_call_of(("".join))((map)(_render, stream))  #676 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(renderString)  #671 (line in Coconut source)


renderStrict = renderString  #683 (line in Coconut source)


@_coconut_tco  #686 (line in Coconut source)
def putDoc(doc: T.Any) -> IO:  #686 (line in Coconut source)
    """
    putDoc :: Doc AnsiStyle -> IO ()
    -- (Prettyprinter.Util) print doc with the default options
    """  #690 (line in Coconut source)
    return _coconut_tail_call_of(putStr)(str(_doc(doc)))  #691 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(putDoc)  #686 (line in Coconut source)


__all__ = ["Doc", "pretty", "viaShow", "unsafeViaShow", "emptyDoc", "hardline", "line", "line_", "softline", "softline_", "group", "flatAlt", "nest", "column", "nesting", "pageWidth", "align", "hang", "indent", "spaces", "width", "fill", "fillBreak", "_coconut_op_U3c_U2b_U3e", "concatWith", "hsep", "vsep", "fillSep", "sep", "hcat", "vcat", "fillCat", "cat", "punctuate", "enclose", "surround", "encloseSep", "list", "tupled", "plural", "squotes", "dquotes", "parens", "angles", "brackets", "braces", "lparen", "rparen", "langle", "rangle", "lbracket", "rbracket", "lbrace", "rbrace", "squote", "dquote", "semi", "colon", "comma", "space", "dot", "slash", "backslash", "equals", "pipe", "annotate", "alterAnnotations", "unAnnotate", "reAnnotate", "PageWidth", "AvailablePerLine", "Unbounded", "LayoutOptions", "defaultLayoutOptions", "SimpleDoc", "SimpleDocStream", "SText", "SLine", "SAnnPush", "SAnnPop", "layoutPretty", "layoutSmart", "layoutCompact", "renderString", "renderStrict", "putDoc"]  #694 (line in Coconut source)
