#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x84bce709

# Compiled with Coconut version 3.4.0-post_dev141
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
    _coconut_header_info = ('3.4.0-post_dev141', '39', True)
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

@_coconut_tco  #81 (line in Coconut source)
def _doc(x: T.Any) -> Doc:  #81 (line in Coconut source)
    if (_coconut.isinstance)(x, Doc):  #81 (line in Coconut source)
        return x  #81 (line in Coconut source)
    return _coconut_tail_call_of(pretty)(x)  #81 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_doc)  #81 (line in Coconut source)


def _cat(*docs: T.Any) -> Doc:  #84 (line in Coconut source)
    return ((reduce)(_Cat,  #87 (line in Coconut source)
        (map)(_doc, docs)))  #86 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_cat)  #84 (line in Coconut source)


def _text(s: str) -> Doc:  #91 (line in Coconut source)
    return _Text(s) if s else _Empty()  #91 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_text)  #91 (line in Coconut source)


@_coconut_tco  #94 (line in Coconut source)
def pretty(x: T.Any) -> Doc:  #94 (line in Coconut source)
    """
    pretty :: Pretty a => a -> Doc ann
    -- strs (split into lines), numbers, bools, None as (), lists (with
    --  list), tuples (with tupled), Maybe (Nothing is emptyDoc), and Docs;
    --  overridden by the __pretty__ method
    """  #100 (line in Coconut source)
    while True:  #94 (line in Coconut source)
        if (defines)(x, "__pretty__"):  #101 (line in Coconut source)
            return _coconut_tail_call_of(method(x, "__pretty__"))()  #102 (line in Coconut source)
        if (_coconut.isinstance)(x, Doc):  #103 (line in Coconut source)
            return x  #104 (line in Coconut source)
        _coconut_case_match_to_0 = x  #105 (line in Coconut source)
        _coconut_case_match_check_0 = False  # type: _coconut.bool  #106 (line in Coconut source)
        if TYPE_CHECKING:  #106 (line in Coconut source)
            _coconut_case_match_to_0_orig = _coconut_case_match_to_0  #106 (line in Coconut source)
        if (_coconut.isinstance(_coconut_case_match_to_0, str)) and ((str is _coconut.str or _coconut_match_fields(_coconut_case_match_to_0, str, 'str', 0) is not None)):  #106 (line in Coconut source)
            _coconut_case_match_check_0 = True  #106 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #106 (line in Coconut source)
            if TYPE_CHECKING:  #106 (line in Coconut source)
                assert _coconut.isinstance(x, str)  #106 (line in Coconut source)
            return _coconut_tail_call_of((vsep))(  #107 (line in Coconut source)
                (map)(_text,  #109 (line in Coconut source)
                x.split("\n")))  #108 (line in Coconut source)
        if _coconut_case_match_check_0 is False:  #112 (line in Coconut source)
            if TYPE_CHECKING:  #112 (line in Coconut source)
                _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #112 (line in Coconut source)
                assert not _coconut.isinstance(x, str)  #112 (line in Coconut source)
            _coconut_case_match_check_0 = True  #112 (line in Coconut source)
            if _coconut_case_match_check_0:  #112 (line in Coconut source)
                _coconut_case_match_check_0 = False  #112 (line in Coconut source)
                if not _coconut_case_match_check_0:  #112 (line in Coconut source)
                    if (_coconut.isinstance(_coconut_case_match_to_0, bool)) and ((bool is _coconut.bool or _coconut_match_fields(_coconut_case_match_to_0, bool, 'bool', 0) is not None)):  #112 (line in Coconut source)
                        _coconut_case_match_check_0 = True  #112 (line in Coconut source)

                if not _coconut_case_match_check_0:  #112 (line in Coconut source)
                    if (_coconut.isinstance(_coconut_case_match_to_0, int)) and ((int is _coconut.int or _coconut_match_fields(_coconut_case_match_to_0, int, 'int', 0) is not None)):  #112 (line in Coconut source)
                        _coconut_case_match_check_0 = True  #112 (line in Coconut source)

                if not _coconut_case_match_check_0:  #112 (line in Coconut source)
                    if (_coconut.isinstance(_coconut_case_match_to_0, float)) and ((float is _coconut.float or _coconut_match_fields(_coconut_case_match_to_0, float, 'float', 0) is not None)):  #112 (line in Coconut source)
                        _coconut_case_match_check_0 = True  #112 (line in Coconut source)

            if _coconut_case_match_check_0 is True:  #112 (line in Coconut source)
                if TYPE_CHECKING:  #112 (line in Coconut source)
                    assert _coconut.isinstance(x, (bool, int, float))  #112 (line in Coconut source)
                return _Text(show(x))  #113 (line in Coconut source)
        if _coconut_case_match_check_0 is False:  #114 (line in Coconut source)
            if TYPE_CHECKING:  #114 (line in Coconut source)
                _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #114 (line in Coconut source)
            if _coconut_case_match_to_0 is None:  #114 (line in Coconut source)
                _coconut_case_match_check_0 = True  #114 (line in Coconut source)
            if _coconut_case_match_check_0 is True:  #114 (line in Coconut source)
                return _Text("()")  #115 (line in Coconut source)
        if _coconut_case_match_check_0 is False:  #116 (line in Coconut source)
            if TYPE_CHECKING:  #116 (line in Coconut source)
                _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #116 (line in Coconut source)
                _coconut_match_set_name_y = _coconut.unmatched  #116 (line in Coconut source)
                y = _coconut.unmatched  #116 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_0, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just)):  #116 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_fields(_coconut_case_match_to_0, Just, 'Just', 1)  # type: _coconut_matched_fields  #116 (line in Coconut source)
                if _coconut_match_temp_0 is not None:  #116 (line in Coconut source)
                    _coconut_match_set_name_y = _coconut_match_temp_0[0]  #116 (line in Coconut source)
                    _coconut_case_match_check_0 = True  #116 (line in Coconut source)
            if _coconut_case_match_check_0:  #116 (line in Coconut source)
                y = _coconut_match_set_name_y  #116 (line in Coconut source)
            if _coconut_case_match_check_0 is True:  #116 (line in Coconut source)
                try:  #117 (line in Coconut source)
                    _coconut_tre_check_0 = pretty is _coconut_recursive_func_0  #117 (line in Coconut source)
                except _coconut.NameError:  #117 (line in Coconut source)
                    _coconut_tre_check_0 = False  #117 (line in Coconut source)
                if not TYPE_CHECKING and _coconut_tre_check_0:  #117 (line in Coconut source)
                    (x,) = (y,)  #117 (line in Coconut source)
                    continue  #117 (line in Coconut source)
                else:  #117 (line in Coconut source)
                    return _coconut_tail_call_of(pretty)(y)  #117 (line in Coconut source)

        if _coconut_case_match_check_0 is False:  #118 (line in Coconut source)
            if TYPE_CHECKING:  #118 (line in Coconut source)
                _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #118 (line in Coconut source)
                assert not _coconut.isinstance(x, (bool, int, float, _coconut.unhandled_data_type(Just, 1)[0] or Just)) and x is not None  #118 (line in Coconut source)
            _coconut_case_match_check_0 = True  #118 (line in Coconut source)
            if _coconut_case_match_check_0 and not (x == nothing):  #118 (line in Coconut source)
                _coconut_case_match_check_0 = False  #118 (line in Coconut source)

            if _coconut_case_match_check_0 is True:  #118 (line in Coconut source)
                if TYPE_CHECKING:  #118 (line in Coconut source)
                    assert x == nothing  #118 (line in Coconut source)
                return _Empty()  #119 (line in Coconut source)
        if _coconut_case_match_check_0 is False:  #120 (line in Coconut source)
            if TYPE_CHECKING:  #120 (line in Coconut source)
                _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #120 (line in Coconut source)
            _coconut_case_match_check_0 = True  #120 (line in Coconut source)
            if _coconut_case_match_check_0 and not (_is_plain_tuple(x)):  #120 (line in Coconut source)
                _coconut_case_match_check_0 = False  #120 (line in Coconut source)

            if _coconut_case_match_check_0 is True:  #120 (line in Coconut source)
                if TYPE_CHECKING:  #120 (line in Coconut source)
                    assert _is_plain_tuple(x)  #120 (line in Coconut source)
                return _coconut_tail_call_of((tupled))(  #121 (line in Coconut source)
                    (map)(pretty, x))  #123 (line in Coconut source)
        if _coconut_case_match_check_0 is False:  #126 (line in Coconut source)
            if TYPE_CHECKING:  #126 (line in Coconut source)
                _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #126 (line in Coconut source)
            if _coconut_isinstance(_coconut_case_match_to_0, _builtins.list):  #126 (line in Coconut source)
                _coconut_match_temp_1 = _coconut_match_fields(_coconut_case_match_to_0, _builtins.list, '_builtins.list', 0)  # type: _coconut_matched_fields  #126 (line in Coconut source)
                if _coconut_match_temp_1 is not None:  #126 (line in Coconut source)
                    _coconut_case_match_check_0 = True  #126 (line in Coconut source)
            if _coconut_case_match_check_0 is True:  #126 (line in Coconut source)
                if TYPE_CHECKING:  #126 (line in Coconut source)
                    assert _coconut.isinstance(x, _builtins.list)  #126 (line in Coconut source)
                return _coconut_tail_call_of((align))(  #127 (line in Coconut source)
                    (list)(  #130 (line in Coconut source)
                    (map)(pretty, x)))  #129 (line in Coconut source)
        if _coconut_case_match_check_0 is False:  #133 (line in Coconut source)
            if TYPE_CHECKING:  #133 (line in Coconut source)
                assert not _coconut.isinstance(x, _coconut.unhandled_data_type(_builtins.list, 0)[0] or _builtins.list)  #133 (line in Coconut source)
            raise TypeError(f"no Pretty instance for {type(x).__name__}")  #134 (line in Coconut source)
        return None  #94 (line in Coconut source)

_coconut_recursive_func_0 = pretty  #94 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(pretty)  #94 (line in Coconut source)


@_coconut_tco  #137 (line in Coconut source)
def viaShow(x: T.Any) -> Doc:  #137 (line in Coconut source)
    """
    viaShow :: Show a => a -> Doc ann
    """  #140 (line in Coconut source)
    return _coconut_tail_call_of(pretty)(show(x))  #141 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(viaShow)  #137 (line in Coconut source)


unsafeViaShow = viaShow  #144 (line in Coconut source)

#: emptyDoc :: Doc ann
emptyDoc: Doc = _Empty()  #147 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #147 (line in Coconut source)

#: hardline :: Doc ann
#: -- a line break that is never flattened
hardline: Doc = _Line()  #151 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #151 (line in Coconut source)

#: line :: Doc ann
#: -- a line break, or a space when flattened
line: Doc = _FlatAlt(_Line(), _Text(" "))  #155 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #155 (line in Coconut source)

#: line' :: Doc ann
#: -- a line break, or nothing when flattened
line_: Doc = _FlatAlt(_Line(), _Empty())  #159 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #159 (line in Coconut source)

#: softline :: Doc ann
#: -- a space if the rest fits on the line, else a line break
softline: Doc = _Union(_Text(" "), _Line())  #163 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #163 (line in Coconut source)

#: softline' :: Doc ann
softline_: Doc = _Union(_Empty(), _Line())  #166 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #166 (line in Coconut source)


def group(doc: T.Any) -> Doc:  #169 (line in Coconut source)
    """
    group :: Doc ann -> Doc ann
    -- doc on one line (flattened) if it fits, else doc as is
    """  #173 (line in Coconut source)
    return _Union(_doc(doc), _doc(doc))  #174 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(group)  #169 (line in Coconut source)


def flatAlt(default: T.Any, flat: T.Any) -> Doc:  #177 (line in Coconut source)
    """
    flatAlt :: Doc ann -> Doc ann -> Doc ann
    -- default, or flat when flattened by group
    """  #181 (line in Coconut source)
    return _FlatAlt(_doc(default), _doc(flat))  #182 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(flatAlt)  #177 (line in Coconut source)


@_coconut_tco  #185 (line in Coconut source)
def nest(i: int, doc: T.Any) -> Doc:  #185 (line in Coconut source)
    """
    nest :: Int -> Doc ann -> Doc ann
    -- doc with its line breaks indented by i more
    """  #189 (line in Coconut source)
    if i == 0:  #190 (line in Coconut source)
        return _coconut_tail_call_of(_doc)(doc)  #190 (line in Coconut source)
    return _Nest(i, _doc(doc))  #190 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(nest)  #185 (line in Coconut source)


def column(func: _coconut.typing.Callable[[int], T.Any]) -> Doc:  #193 (line in Coconut source)
    """
    column :: (Int -> Doc ann) -> Doc ann
    -- the doc for the current column
    """  #197 (line in Coconut source)
    return _Column(_coconut_base_compose(func, (_doc, 0, False)))  #198 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(column)  #193 (line in Coconut source)


def nesting(func: _coconut.typing.Callable[[int], T.Any]) -> Doc:  #201 (line in Coconut source)
    """
    nesting :: (Int -> Doc ann) -> Doc ann
    -- the doc for the current nesting level
    """  #205 (line in Coconut source)
    return _Nesting(_coconut_base_compose(func, (_doc, 0, False)))  #206 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(nesting)  #201 (line in Coconut source)


def pageWidth(func: _coconut.typing.Callable[[T.Any], T.Any]) -> Doc:  #209 (line in Coconut source)
    """
    pageWidth :: (PageWidth -> Doc ann) -> Doc ann
    """  #212 (line in Coconut source)
    return _WithPageWidth(_coconut_base_compose(func, (_doc, 0, False)))  #213 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(pageWidth)  #209 (line in Coconut source)


@_coconut_tco  #216 (line in Coconut source)
def align(doc: T.Any) -> Doc:  #216 (line in Coconut source)
    """
    align :: Doc ann -> Doc ann
    -- doc with its nesting level set to the current column
    """  #220 (line in Coconut source)
    return _coconut_tail_call_of(column)(lambda k: nesting(lambda i: nest(k - i, doc)))  #221 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(align)  #216 (line in Coconut source)


@_coconut_tco  #224 (line in Coconut source)
def hang(i: int, doc: T.Any) -> Doc:  #224 (line in Coconut source)
    """
    hang :: Int -> Doc ann -> Doc ann
    -- doc aligned, with every line but the first indented by i
    """  #228 (line in Coconut source)
    return _coconut_tail_call_of(align)(nest(i, doc))  #229 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(hang)  #224 (line in Coconut source)


@_coconut_tco  #232 (line in Coconut source)
def indent(i: int, doc: T.Any) -> Doc:  #232 (line in Coconut source)
    """
    indent :: Int -> Doc ann -> Doc ann
    -- doc indented by i, starting at the current column
    """  #236 (line in Coconut source)
    return _coconut_tail_call_of(hang)(i, _cat(spaces(i), doc))  #237 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(indent)  #232 (line in Coconut source)


@_coconut_tco  #240 (line in Coconut source)
def spaces(n: int) -> Doc:  #240 (line in Coconut source)
    """
    -- (the prettyprinter Util's spaces) n spaces
    """  #243 (line in Coconut source)
    return _coconut_tail_call_of(_text)(" " * n)  #244 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(spaces)  #240 (line in Coconut source)


@_coconut_tco  #247 (line in Coconut source)
def width(doc: T.Any, func: _coconut.typing.Callable[[int], T.Any]) -> Doc:  #247 (line in Coconut source)
    """
    width :: Doc ann -> (Int -> Doc ann) -> Doc ann
    -- doc, followed by func of the width doc took up
    """  #251 (line in Coconut source)
    return _coconut_tail_call_of(column)(lambda start: _cat(doc, column(lambda end: func(end - start))))  #252 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(width)  #247 (line in Coconut source)


@_coconut_tco  #255 (line in Coconut source)
def fill(n: int, doc: T.Any) -> Doc:  #255 (line in Coconut source)
    """
    fill :: Int -> Doc ann -> Doc ann
    -- doc, padded with spaces to width n
    """  #259 (line in Coconut source)
    return _coconut_tail_call_of(width)(doc, lambda w: spaces(n - w))  #260 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fill)  #255 (line in Coconut source)


@_coconut_tco  #263 (line in Coconut source)
def fillBreak(n: int, doc: T.Any) -> Doc:  #263 (line in Coconut source)
    """
    fillBreak :: Int -> Doc ann -> Doc ann
    -- like fill, but with a line break (to indentation n) when doc is wider
    """  #267 (line in Coconut source)
    return _coconut_tail_call_of(width)(doc, lambda w: nest(n, line_) if w > n else spaces(n - w))  #268 (line in Coconut source)


# Combining docs:




if not TYPE_CHECKING: _coconut_lazy_annotate_def(fillBreak)  #263 (line in Coconut source)


@_coconut_tco  #277 (line in Coconut source)
def _coconut_op_U3c_U2b_U3e(x, y):  #277 (line in Coconut source)
    """
    (<+>) :: Doc ann -> Doc ann -> Doc ann
    -- x and y with a space between them
    """  #281 (line in Coconut source)
    return _coconut_tail_call_of(_cat)(x, " ", y)  #282 (line in Coconut source)



class _coconut_union_FusionDepth(_coconut.union_base):  #285 (line in Coconut source)
    """
    data FusionDepth = Shallow | Deep
    """  #288 (line in Coconut source)
    __slots__ = ()  #285 (line in Coconut source)
    if TYPE_CHECKING:  #285 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[Shallow], _coconut.typing.Type[Deep]], ...]]'  #285 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_FusionDepth]]'  #285 (line in Coconut source)
    else:  #285 (line in Coconut source)
        _coconut_union_variants = ('Shallow', 'Deep')  #285 (line in Coconut source)
if not TYPE_CHECKING: _coconut_union_FusionDepth = _coconut.class_named(_coconut_py_str('FusionDepth'))(_coconut_union_FusionDepth)  #285 (line in Coconut source)
class Shallow(_coconut_union_FusionDepth, _coconut.collections.namedtuple("Shallow", ()), _coconut.union_variant):  #289 (line in Coconut source)
    __slots__ = ()  #289 (line in Coconut source)
    _coconut_is_data = True  #289 (line in Coconut source)
    __match_args__ = ()  #289 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #289 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #289 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #289 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #289 (line in Coconut source)
    def __eq__(self, other):  #289 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #289 (line in Coconut source)
    def __hash__(self):  #289 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #289 (line in Coconut source)
    if not TYPE_CHECKING:  #289 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #289 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #289 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #289 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #289 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #289 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #289 (line in Coconut source)

class Deep(_coconut_union_FusionDepth, _coconut.collections.namedtuple("Deep", ()), _coconut.union_variant):  #290 (line in Coconut source)
    __slots__ = ()  #290 (line in Coconut source)
    _coconut_is_data = True  #290 (line in Coconut source)
    __match_args__ = ()  #290 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #290 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #290 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #290 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #290 (line in Coconut source)
    def __eq__(self, other):  #290 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #290 (line in Coconut source)
    def __hash__(self):  #290 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #290 (line in Coconut source)
    if not TYPE_CHECKING:  #290 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #290 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #290 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #290 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #290 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #290 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #290 (line in Coconut source)



if TYPE_CHECKING:  #285 (line in Coconut source)
    FusionDepth: _coconut.typing.TypeAlias = Shallow | Deep  #285 (line in Coconut source)
else:  #285 (line in Coconut source)
    _coconut_union_FusionDepth.__union_variants__ = (Shallow, Deep)  #285 (line in Coconut source)
    _coconut_union_FusionDepth.__union__ = _coconut_union_FusionDepth  #285 (line in Coconut source)
    FusionDepth = _coconut_union_FusionDepth  #285 (line in Coconut source)

@_coconut_tco  #293 (line in Coconut source)
def fuse(depth: FusionDepth, doc: T.Any) -> Doc:  #293 (line in Coconut source)
    """
    fuse :: FusionDepth -> Doc ann -> Doc ann
    -- joins texts that are next to each other, which makes no difference to
    --  the layout (Deep also looks inside of what isn't concatenated)
    """  #298 (line in Coconut source)
    return _coconut_tail_call_of((_unreversed))(_fuse_parts(depth, (_doc(doc), ()), ()))  #299 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fuse)  #293 (line in Coconut source)


if TYPE_CHECKING:  #302 (line in Coconut source)
    @_coconut_tco  #302 (line in Coconut source)
    def _fuse_parts(depth: FusionDepth, stack: T.Any, out: T.Any) -> T.Any:  #302 (line in Coconut source)
        """Goes through a stack of docs in order, adding them to out (reversed)."""  #302 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_0() -> None:  #302 (line in Coconut source)
            if _coconut.isinstance(stack, _coconut.tuple) and _coconut.len(stack) == 0 or _coconut.isinstance(stack, _coconut.tuple) and _coconut.len(stack) == 2:  #302 (line in Coconut source)
                pass  #302 (line in Coconut source)
            else:  #302 (line in Coconut source)
                _coconut.match_must_be_total(_coconut.tuple_leftover(stack, stack if not _coconut.isinstance(stack, _coconut.tuple) else _coconut.typing.cast(_coconut.typing.NoReturn, None)))  #302 (line in Coconut source)
        _coconut.must_not_be_text(_coconut.matched_text((stack,)))  #305 (line in Coconut source)
        if _coconut.isinstance(stack, _coconut.abc.Sequence) and not _coconut.isinstance(stack, (_coconut.str, _coconut.bytes)) and _coconut.len(stack) == 0:  #305 (line in Coconut source)
            return out  #305 (line in Coconut source)
        _coconut.must_not_be_text(_coconut.matched_text((stack,)))  #306 (line in Coconut source)
        if _coconut.isinstance(stack, _coconut.abc.Sequence) and not _coconut.isinstance(stack, (_coconut.str, _coconut.bytes)) and _coconut.len(stack) == 2 and _coconut.bool():  #306 (line in Coconut source)
            _coconut_case_item_0 = stack[0]  # pyright: ignore[reportGeneralTypeIssues]  #306 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_0, _Empty)  #306 (line in Coconut source)
            _coconut_case_rest_0 = stack[1]  # pyright: ignore[reportGeneralTypeIssues]  #306 (line in Coconut source)
            return _fuse_parts(depth, _coconut_case_rest_0, out)  #306 (line in Coconut source)
        _coconut.must_not_be_text(_coconut.matched_text((stack,)))  #307 (line in Coconut source)
        if _coconut.isinstance(stack, _coconut.abc.Sequence) and not _coconut.isinstance(stack, (_coconut.str, _coconut.bytes)) and _coconut.len(stack) == 2 and _coconut.bool():  #307 (line in Coconut source)
            _coconut_case_item_1 = stack[0]  # pyright: ignore[reportGeneralTypeIssues]  #307 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_1, _Cat)  #307 (line in Coconut source)
            left = _coconut_case_item_1.left  #307 (line in Coconut source)
            right = _coconut_case_item_1.right  #307 (line in Coconut source)
            _coconut_case_rest_1 = stack[1]  # pyright: ignore[reportGeneralTypeIssues]  #307 (line in Coconut source)
            return _fuse_parts(  #307 (line in Coconut source)
                depth, (left, (right, _coconut_case_rest_1)), out)  #308 (line in Coconut source)
        _coconut.must_not_be_text(_coconut.matched_text((stack,)))  #310 (line in Coconut source)
        _coconut_case_item_2 = stack  #310 (line in Coconut source)
        _coconut.must_not_be_text(_coconut.matched_text((out,)))  #310 (line in Coconut source)
        _coconut_case_item_3 = out  #310 (line in Coconut source)
        if _coconut.bool():  #310 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_2, _coconut.abc.Sequence) and not _coconut.isinstance(_coconut_case_item_2, (_coconut.str, _coconut.bytes))  #310 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_2) == 2  #310 (line in Coconut source)
            _coconut_case_item_4 = _coconut_case_item_2[0]  # pyright: ignore[reportGeneralTypeIssues]  #310 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_4, _Text)  #310 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_3, _coconut.abc.Sequence) and not _coconut.isinstance(_coconut_case_item_3, (_coconut.str, _coconut.bytes))  #310 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_3) == 2  #310 (line in Coconut source)
            _coconut_case_item_5 = _coconut_case_item_3[0]  # pyright: ignore[reportGeneralTypeIssues]  #310 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_5, _Text)  #310 (line in Coconut source)
            b = _coconut_case_item_4.text  #310 (line in Coconut source)
            _coconut_case_rest_2 = _coconut_case_item_2[1]  # pyright: ignore[reportGeneralTypeIssues]  #310 (line in Coconut source)
            a = _coconut_case_item_5.text  #310 (line in Coconut source)
            _coconut_case_out_0 = _coconut_case_item_3[1]  # pyright: ignore[reportGeneralTypeIssues]  #310 (line in Coconut source)
            return _fuse_parts(  #310 (line in Coconut source)
                depth, _coconut_case_rest_2, (_Text(a + b), _coconut_case_out_0))  #311 (line in Coconut source)
        _coconut.must_not_be_text(_coconut.matched_text((stack,)))  #313 (line in Coconut source)
        if _coconut.isinstance(stack, _coconut.abc.Sequence) and not _coconut.isinstance(stack, (_coconut.str, _coconut.bytes)) and _coconut.len(stack) == 2:  #313 (line in Coconut source)
            part = _coconut_case_out_1 = _coconut_sentinel  #313 (line in Coconut source)
            _coconut_case_rest_3 = stack[1]  # pyright: ignore[reportGeneralTypeIssues]  #313 (line in Coconut source)
            return _fuse_parts(  #313 (line in Coconut source)
                depth, _coconut_case_rest_3, (_fuse_inside(part) if (_coconut.isinstance)(depth, Deep) else part, _coconut_case_out_1))  #314 (line in Coconut source)


        raise _coconut.NotImplementedError  #302 (line in Coconut source)
else:  #302 (line in Coconut source)
    @_coconut_tco  #302 (line in Coconut source)
    @_coconut_match_params('2 depth, stack, out', {"depth": 'FusionDepth', "stack": 'T.Any', "out": 'T.Any', "return": 'T.Any'})  #302 (line in Coconut source)
    def _fuse_parts(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #302 (line in Coconut source)
        """Goes through a stack of docs in order, adding them to out (reversed)."""  #302 (line in Coconut source)
        while True:  #302 (line in Coconut source)

            _coconut_match_check_0 = False  # type: _coconut.bool  #302 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #302 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #302 (line in Coconut source)
            _coconut_match_kwargs_store = _coconut_match_kwargs  #302 (line in Coconut source)
            if not _coconut_match_check_0:  #305 (line in Coconut source)
                if not TYPE_CHECKING:  #305 (line in Coconut source)
                    _coconut_case_fact_0 = (_coconut.len(_coconut_match_args[1]) if (_coconut.isinstance(_coconut_match_args[1], _coconut.tuple) or _coconut.isinstance(_coconut_match_args[1], _coconut.list) or _coconut.isinstance(_coconut_match_args[1], _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_args[1], "ndim", 1) != 0)) else -1) if 2 <= _coconut_match_args_len <= 3 else -1  #305 (line in Coconut source)
                if TYPE_CHECKING or _coconut_case_fact_0 == 0:  #305 (line in Coconut source)
                    _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #305 (line in Coconut source)
                    if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 2) != ("out" in _coconut_match_kwargs)):  #305 (line in Coconut source)
                        _coconut_match_temp_2 = _coconut_match_args[1]  #305 (line in Coconut source)
                        _coconut_match_temp_3 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("out")  #305 (line in Coconut source)
                        if ((_coconut.isinstance(_coconut_match_temp_2, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_2, _coconut.list) or _coconut.isinstance(_coconut_match_temp_2, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_2, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_2) == 0):  #305 (line in Coconut source)
                            _coconut_match_set_name_out = _coconut_match_temp_3  #305 (line in Coconut source)
                            if not _coconut_match_kwargs:  #305 (line in Coconut source)
                                _coconut_match_check_0 = True  #305 (line in Coconut source)
                    if _coconut_match_check_0:  #305 (line in Coconut source)
                        out = _coconut_match_set_name_out  #305 (line in Coconut source)
                        if _coconut_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_2, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_2, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_2, _coconut.str_like_types)):  #305 (line in Coconut source)
                            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case(_, (), out)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #305 (line in Coconut source)

                        return out  #305 (line in Coconut source)

            if not _coconut_match_check_0:  #306 (line in Coconut source)
                if TYPE_CHECKING or _coconut_case_fact_0 == 2:  #306 (line in Coconut source)
                    _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #306 (line in Coconut source)
                    if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ("depth" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 2) != ("out" in _coconut_match_kwargs)):  #306 (line in Coconut source)
                        _coconut_match_set_name_depth = _coconut_match_args[0]  #306 (line in Coconut source)
                        _coconut_match_temp_4 = _coconut_match_args[1]  #306 (line in Coconut source)
                        _coconut_match_temp_5 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("out")  #306 (line in Coconut source)
                        if ((_coconut.isinstance(_coconut_match_temp_4, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_4, _coconut.list) or _coconut.isinstance(_coconut_match_temp_4, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_4, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_4) == 2):  #306 (line in Coconut source)
                            _coconut_match_temp_6 = _coconut_match_temp_4[0]  #306 (line in Coconut source)
                            _coconut_match_set_name_rest = _coconut_match_temp_4[1]  #306 (line in Coconut source)
                            _coconut_match_set_name_out = _coconut_match_temp_5  #306 (line in Coconut source)
                            if _coconut.isinstance(_coconut_match_temp_6, _Empty):  #306 (line in Coconut source)
                                _coconut_match_temp_7 = _coconut_match_temp_6 if _coconut_type(_coconut_match_temp_6) is _Empty and _coconut.len(_coconut_match_temp_6) == 0 else _coconut_match_data_fields(_coconut_match_temp_6, _Empty, '_Empty', 0)  #306 (line in Coconut source)
                                if _coconut_match_temp_7 is not None:  #306 (line in Coconut source)
                                    if not _coconut_match_kwargs:  #306 (line in Coconut source)
                                        _coconut_match_check_0 = True  #306 (line in Coconut source)
                    if _coconut_match_check_0:  #306 (line in Coconut source)
                        depth = _coconut_match_set_name_depth  #306 (line in Coconut source)
                        rest = _coconut_match_set_name_rest  #306 (line in Coconut source)
                        out = _coconut_match_set_name_out  #306 (line in Coconut source)
                        if _coconut_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_4, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_4, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_4, _coconut.str_like_types)):  #306 (line in Coconut source)
                            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case(depth, (_Empty(), rest), out)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #306 (line in Coconut source)

                        try:  #306 (line in Coconut source)
                            _coconut_tre_check_0 = _fuse_parts is _coconut_recursive_func_1  #306 (line in Coconut source)
                        except _coconut.NameError:  #306 (line in Coconut source)
                            _coconut_tre_check_0 = False  #306 (line in Coconut source)
                        if not TYPE_CHECKING and _coconut_tre_check_0:  #306 (line in Coconut source)
                            (_coconut_match_args, _coconut_match_kwargs,) = (depth, rest, out,), {}  #306 (line in Coconut source)
                            continue  #306 (line in Coconut source)
                        else:  #306 (line in Coconut source)
                            return _coconut_tail_call_of(_fuse_parts)(depth, rest, out)  #306 (line in Coconut source)


            if not _coconut_match_check_0:  #307 (line in Coconut source)
                if TYPE_CHECKING or _coconut_case_fact_0 == 2:  #307 (line in Coconut source)
                    _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #307 (line in Coconut source)
                    if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ("depth" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 2) != ("out" in _coconut_match_kwargs)):  #307 (line in Coconut source)
                        _coconut_match_set_name_depth = _coconut_match_args[0]  #307 (line in Coconut source)
                        _coconut_match_temp_8 = _coconut_match_args[1]  #307 (line in Coconut source)
                        _coconut_match_temp_9 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("out")  #307 (line in Coconut source)
                        if ((_coconut.isinstance(_coconut_match_temp_8, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_8, _coconut.list) or _coconut.isinstance(_coconut_match_temp_8, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_8, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_8) == 2):  #307 (line in Coconut source)
                            _coconut_match_temp_10 = _coconut_match_temp_8[0]  #307 (line in Coconut source)
                            _coconut_match_set_name_rest = _coconut_match_temp_8[1]  #307 (line in Coconut source)
                            _coconut_match_set_name_out = _coconut_match_temp_9  #307 (line in Coconut source)
                            if _coconut.isinstance(_coconut_match_temp_10, _Cat):  #307 (line in Coconut source)
                                _coconut_match_temp_11 = _coconut_match_temp_10 if _coconut_type(_coconut_match_temp_10) is _Cat and _coconut.len(_coconut_match_temp_10) == 2 else _coconut_match_data_fields(_coconut_match_temp_10, _Cat, '_Cat', 2)  #307 (line in Coconut source)
                                if _coconut_match_temp_11 is not None:  #307 (line in Coconut source)
                                    _coconut_match_set_name_left = _coconut_match_temp_11[0]  #307 (line in Coconut source)
                                    _coconut_match_set_name_right = _coconut_match_temp_11[1]  #307 (line in Coconut source)
                                    if not _coconut_match_kwargs:  #307 (line in Coconut source)
                                        _coconut_match_check_0 = True  #307 (line in Coconut source)
                    if _coconut_match_check_0:  #307 (line in Coconut source)
                        depth = _coconut_match_set_name_depth  #307 (line in Coconut source)
                        left = _coconut_match_set_name_left  #307 (line in Coconut source)
                        right = _coconut_match_set_name_right  #307 (line in Coconut source)
                        rest = _coconut_match_set_name_rest  #307 (line in Coconut source)
                        out = _coconut_match_set_name_out  #307 (line in Coconut source)
                        if _coconut_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_8, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_8, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_8, _coconut.str_like_types)):  #307 (line in Coconut source)
                            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case(depth, (_Cat(left, right), rest), out)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #307 (line in Coconut source)

                        try:  #307 (line in Coconut source)
                            _coconut_tre_check_0 = _fuse_parts is _coconut_recursive_func_1  #307 (line in Coconut source)
                        except _coconut.NameError:  #307 (line in Coconut source)
                            _coconut_tre_check_0 = False  #307 (line in Coconut source)
                        if not TYPE_CHECKING and _coconut_tre_check_0:  #307 (line in Coconut source)
                            (_coconut_match_args, _coconut_match_kwargs,) = (depth, (left, (right, rest)), out,), {}  #307 (line in Coconut source)
                            continue  #307 (line in Coconut source)
                        else:  #307 (line in Coconut source)
                            return _coconut_tail_call_of(_fuse_parts)(  #307 (line in Coconut source)
                                depth, (left, (right, rest)), out)  #308 (line in Coconut source)


            if not _coconut_match_check_0:  #310 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #310 (line in Coconut source)
                if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("depth" not in _coconut_match_kwargs):  #310 (line in Coconut source)
                    _coconut_match_set_name_depth = _coconut_match_args[0]  #310 (line in Coconut source)
                    _coconut_match_temp_12 = _coconut_match_args[1]  #310 (line in Coconut source)
                    _coconut_match_temp_13 = _coconut_match_args[2]  #310 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_12, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_12, _coconut.list) or _coconut.isinstance(_coconut_match_temp_12, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_12, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_12) == 2) and ((_coconut.isinstance(_coconut_match_temp_13, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_13, _coconut.list) or _coconut.isinstance(_coconut_match_temp_13, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_13, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_13) == 2):  #310 (line in Coconut source)
                        _coconut_match_temp_14 = _coconut_match_temp_12[0]  #310 (line in Coconut source)
                        _coconut_match_set_name_rest = _coconut_match_temp_12[1]  #310 (line in Coconut source)
                        _coconut_match_temp_15 = _coconut_match_temp_13[0]  #310 (line in Coconut source)
                        _coconut_match_set_name_out = _coconut_match_temp_13[1]  #310 (line in Coconut source)
                        if (_coconut.isinstance(_coconut_match_temp_14, _Text)) and (_coconut.isinstance(_coconut_match_temp_15, _Text)):  #310 (line in Coconut source)
                            _coconut_match_temp_16 = _coconut_match_temp_14 if _coconut_type(_coconut_match_temp_14) is _Text and _coconut.len(_coconut_match_temp_14) == 1 else _coconut_match_data_fields(_coconut_match_temp_14, _Text, '_Text', 1)  #310 (line in Coconut source)
                            _coconut_match_temp_17 = _coconut_match_temp_15 if _coconut_type(_coconut_match_temp_15) is _Text and _coconut.len(_coconut_match_temp_15) == 1 else _coconut_match_data_fields(_coconut_match_temp_15, _Text, '_Text', 1)  #310 (line in Coconut source)
                            if (_coconut_match_temp_16 is not None) and (_coconut_match_temp_17 is not None):  #310 (line in Coconut source)
                                _coconut_match_set_name_b = _coconut_match_temp_16[0]  #310 (line in Coconut source)
                                _coconut_match_set_name_a = _coconut_match_temp_17[0]  #310 (line in Coconut source)
                                if not _coconut_match_kwargs:  #310 (line in Coconut source)
                                    _coconut_match_check_0 = True  #310 (line in Coconut source)
                if _coconut_match_check_0:  #310 (line in Coconut source)
                    depth = _coconut_match_set_name_depth  #310 (line in Coconut source)
                    b = _coconut_match_set_name_b  #310 (line in Coconut source)
                    rest = _coconut_match_set_name_rest  #310 (line in Coconut source)
                    a = _coconut_match_set_name_a  #310 (line in Coconut source)
                    out = _coconut_match_set_name_out  #310 (line in Coconut source)
                    if _coconut_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_12, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_12, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_12, _coconut.str_like_types) or not (_coconut.isinstance(_coconut_match_temp_13, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_13, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_13, _coconut.str_like_types)):  #310 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case(depth, (_Text(b), rest), (_Text(a), out))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #310 (line in Coconut source)

                    try:  #310 (line in Coconut source)
                        _coconut_tre_check_0 = _fuse_parts is _coconut_recursive_func_1  #310 (line in Coconut source)
                    except _coconut.NameError:  #310 (line in Coconut source)
                        _coconut_tre_check_0 = False  #310 (line in Coconut source)
                    if not TYPE_CHECKING and _coconut_tre_check_0:  #310 (line in Coconut source)
                        (_coconut_match_args, _coconut_match_kwargs,) = (  #310 (line in Coconut source)
                            depth, rest, (_Text(a + b), out),), {}  #311 (line in Coconut source)
                        continue  #310 (line in Coconut source)
                    else:  #310 (line in Coconut source)
                        return _coconut_tail_call_of(_fuse_parts)(  #310 (line in Coconut source)
                            depth, rest, (_Text(a + b), out))  #311 (line in Coconut source)


            if not _coconut_match_check_0:  #313 (line in Coconut source)
                if TYPE_CHECKING or _coconut_case_fact_0 == 2:  #313 (line in Coconut source)
                    _coconut_match_kwargs = _coconut_match_kwargs_store  #313 (line in Coconut source)
                    if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ("depth" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 2) != ("out" in _coconut_match_kwargs)):  #313 (line in Coconut source)
                        _coconut_match_set_name_depth = _coconut_match_args[0]  #313 (line in Coconut source)
                        _coconut_match_temp_18 = _coconut_match_args[1]  #313 (line in Coconut source)
                        _coconut_match_temp_19 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("out")  #313 (line in Coconut source)
                        if ((_coconut.isinstance(_coconut_match_temp_18, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_18, _coconut.list) or _coconut.isinstance(_coconut_match_temp_18, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_18, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_18) == 2):  #313 (line in Coconut source)
                            _coconut_match_set_name_part = _coconut_match_temp_18[0]  #313 (line in Coconut source)
                            _coconut_match_set_name_rest = _coconut_match_temp_18[1]  #313 (line in Coconut source)
                            _coconut_match_set_name_out = _coconut_match_temp_19  #313 (line in Coconut source)
                            if not _coconut_match_kwargs:  #313 (line in Coconut source)
                                _coconut_match_check_0 = True  #313 (line in Coconut source)
                    if _coconut_match_check_0:  #313 (line in Coconut source)
                        depth = _coconut_match_set_name_depth  #313 (line in Coconut source)
                        part = _coconut_match_set_name_part  #313 (line in Coconut source)
                        rest = _coconut_match_set_name_rest  #313 (line in Coconut source)
                        out = _coconut_match_set_name_out  #313 (line in Coconut source)
                        if _coconut_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_18, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_18, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_18, _coconut.str_like_types)):  #313 (line in Coconut source)
                            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case(depth, (part, rest), out)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #313 (line in Coconut source)

                        try:  #313 (line in Coconut source)
                            _coconut_tre_check_0 = _fuse_parts is _coconut_recursive_func_1  #313 (line in Coconut source)
                        except _coconut.NameError:  #313 (line in Coconut source)
                            _coconut_tre_check_0 = False  #313 (line in Coconut source)
                        if not TYPE_CHECKING and _coconut_tre_check_0:  #313 (line in Coconut source)
                            (_coconut_match_args, _coconut_match_kwargs,) = (  #313 (line in Coconut source)
                                depth, rest, (_fuse_inside(part) if (_coconut.isinstance)(depth, Deep) else part, out),), {}  #314 (line in Coconut source)
                            continue  #313 (line in Coconut source)
                        else:  #313 (line in Coconut source)
                            return _coconut_tail_call_of(_fuse_parts)(  #313 (line in Coconut source)
                                depth, rest, (_fuse_inside(part) if (_coconut.isinstance)(depth, Deep) else part, out))  #314 (line in Coconut source)




            if _coconut_match_check_0 is False:  #302 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def _fuse_parts', _coconut_match_args, _coconut_match_kwargs)  #302 (line in Coconut source)
            return None  #302 (line in Coconut source)

    _coconut_recursive_func_1 = _fuse_parts  #302 (line in Coconut source)



if TYPE_CHECKING:  #318 (line in Coconut source)
    def _fuse_inside(doc: Doc) -> Doc:  #318 (line in Coconut source)

        if _coconut.isinstance(doc, _Nest):  #320 (line in Coconut source)
            i = doc.indent  #320 (line in Coconut source)
            _coconut_case_doc_0 = doc.doc  #320 (line in Coconut source)
            return _Nest(i, fuse(Deep(), _coconut_case_doc_0))  #320 (line in Coconut source)
        if _coconut.isinstance(doc, _FlatAlt):  #321 (line in Coconut source)
            default = doc.default  #321 (line in Coconut source)
            _coconut_case_flat_0 = doc.flat  #321 (line in Coconut source)
            return _FlatAlt(fuse(Deep(), default), fuse(Deep(), _coconut_case_flat_0))  #321 (line in Coconut source)
        if _coconut.isinstance(doc, _Union):  #322 (line in Coconut source)
            _coconut_case_flat_1 = doc.flat  #322 (line in Coconut source)
            broken = doc.broken  #322 (line in Coconut source)
            return _Union(fuse(Deep(), _coconut_case_flat_1), fuse(Deep(), broken))  #322 (line in Coconut source)
        if _coconut.isinstance(doc, _Annotated):  #323 (line in Coconut source)
            ann = doc.ann  #323 (line in Coconut source)
            _coconut_case_doc_1 = doc.doc  #323 (line in Coconut source)
            return _Annotated(ann, fuse(Deep(), _coconut_case_doc_1))  #323 (line in Coconut source)
        if _coconut.isinstance(doc, _Alter):  #324 (line in Coconut source)
            _coconut_case_func_0 = doc.func  #324 (line in Coconut source)
            _coconut_case_doc_2 = doc.doc  #324 (line in Coconut source)
            return _Alter(_coconut_case_func_0, fuse(Deep(), _coconut_case_doc_2))  #324 (line in Coconut source)
        if _coconut.isinstance(doc, _Column):  #325 (line in Coconut source)
            _coconut_case_func_1 = doc.func  #325 (line in Coconut source)
            return _Column(_coconut_base_compose(_coconut_case_func_1, (_coconut_partial(fuse, Deep()), 0, False)))  #325 (line in Coconut source)
        if _coconut.isinstance(doc, _Nesting):  #326 (line in Coconut source)
            _coconut_case_func_2 = doc.func  #326 (line in Coconut source)
            return _Nesting(_coconut_base_compose(_coconut_case_func_2, (_coconut_partial(fuse, Deep()), 0, False)))  #326 (line in Coconut source)
        if _coconut.isinstance(doc, _WithPageWidth):  #327 (line in Coconut source)
            _coconut_case_func_3 = doc.func  #327 (line in Coconut source)
            return _WithPageWidth(_coconut_base_compose(_coconut_case_func_3, (_coconut_partial(fuse, Deep()), 0, False)))  #327 (line in Coconut source)
        return doc  #328 (line in Coconut source)


else:  #318 (line in Coconut source)
    @_coconut_match_params('0 doc', {"doc": 'Doc', "return": 'Doc'})  #318 (line in Coconut source)
    def _fuse_inside(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #318 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #318 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #318 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #318 (line in Coconut source)
        if not _coconut_match_check_1:  #320 (line in Coconut source)
            if _coconut_match_args_len == 1:  #320 (line in Coconut source)
                _coconut_match_temp_20 = _coconut_match_args[0]  #320 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_20, _Nest):  #320 (line in Coconut source)
                    _coconut_match_temp_21 = _coconut_match_temp_20 if _coconut_type(_coconut_match_temp_20) is _Nest and _coconut.len(_coconut_match_temp_20) == 2 else _coconut_match_data_fields(_coconut_match_temp_20, _Nest, '_Nest', 2)  #320 (line in Coconut source)
                    if _coconut_match_temp_21 is not None:  #320 (line in Coconut source)
                        _coconut_match_set_name_i = _coconut_match_temp_21[0]  #320 (line in Coconut source)
                        _coconut_match_set_name_doc = _coconut_match_temp_21[1]  #320 (line in Coconut source)
                        if not _coconut_match_kwargs:  #320 (line in Coconut source)
                            _coconut_match_check_1 = True  #320 (line in Coconut source)
            if _coconut_match_check_1:  #320 (line in Coconut source)
                i = _coconut_match_set_name_i  #320 (line in Coconut source)
                doc = _coconut_match_set_name_doc  #320 (line in Coconut source)

                return _Nest(i, fuse(Deep(), doc))  #320 (line in Coconut source)

        if not _coconut_match_check_1:  #321 (line in Coconut source)
            if _coconut_match_args_len == 1:  #321 (line in Coconut source)
                _coconut_match_temp_22 = _coconut_match_args[0]  #321 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_22, _FlatAlt):  #321 (line in Coconut source)
                    _coconut_match_temp_23 = _coconut_match_temp_22 if _coconut_type(_coconut_match_temp_22) is _FlatAlt and _coconut.len(_coconut_match_temp_22) == 2 else _coconut_match_data_fields(_coconut_match_temp_22, _FlatAlt, '_FlatAlt', 2)  #321 (line in Coconut source)
                    if _coconut_match_temp_23 is not None:  #321 (line in Coconut source)
                        _coconut_match_set_name_default = _coconut_match_temp_23[0]  #321 (line in Coconut source)
                        _coconut_match_set_name_flat = _coconut_match_temp_23[1]  #321 (line in Coconut source)
                        if not _coconut_match_kwargs:  #321 (line in Coconut source)
                            _coconut_match_check_1 = True  #321 (line in Coconut source)
            if _coconut_match_check_1:  #321 (line in Coconut source)
                default = _coconut_match_set_name_default  #321 (line in Coconut source)
                flat = _coconut_match_set_name_flat  #321 (line in Coconut source)

                return _FlatAlt(fuse(Deep(), default), fuse(Deep(), flat))  #321 (line in Coconut source)

        if not _coconut_match_check_1:  #322 (line in Coconut source)
            if _coconut_match_args_len == 1:  #322 (line in Coconut source)
                _coconut_match_temp_24 = _coconut_match_args[0]  #322 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_24, _Union):  #322 (line in Coconut source)
                    _coconut_match_temp_25 = _coconut_match_temp_24 if _coconut_type(_coconut_match_temp_24) is _Union and _coconut.len(_coconut_match_temp_24) == 2 else _coconut_match_data_fields(_coconut_match_temp_24, _Union, '_Union', 2)  #322 (line in Coconut source)
                    if _coconut_match_temp_25 is not None:  #322 (line in Coconut source)
                        _coconut_match_set_name_flat = _coconut_match_temp_25[0]  #322 (line in Coconut source)
                        _coconut_match_set_name_broken = _coconut_match_temp_25[1]  #322 (line in Coconut source)
                        if not _coconut_match_kwargs:  #322 (line in Coconut source)
                            _coconut_match_check_1 = True  #322 (line in Coconut source)
            if _coconut_match_check_1:  #322 (line in Coconut source)
                flat = _coconut_match_set_name_flat  #322 (line in Coconut source)
                broken = _coconut_match_set_name_broken  #322 (line in Coconut source)

                return _Union(fuse(Deep(), flat), fuse(Deep(), broken))  #322 (line in Coconut source)

        if not _coconut_match_check_1:  #323 (line in Coconut source)
            if _coconut_match_args_len == 1:  #323 (line in Coconut source)
                _coconut_match_temp_26 = _coconut_match_args[0]  #323 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_26, _Annotated):  #323 (line in Coconut source)
                    _coconut_match_temp_27 = _coconut_match_temp_26 if _coconut_type(_coconut_match_temp_26) is _Annotated and _coconut.len(_coconut_match_temp_26) == 2 else _coconut_match_data_fields(_coconut_match_temp_26, _Annotated, '_Annotated', 2)  #323 (line in Coconut source)
                    if _coconut_match_temp_27 is not None:  #323 (line in Coconut source)
                        _coconut_match_set_name_ann = _coconut_match_temp_27[0]  #323 (line in Coconut source)
                        _coconut_match_set_name_doc = _coconut_match_temp_27[1]  #323 (line in Coconut source)
                        if not _coconut_match_kwargs:  #323 (line in Coconut source)
                            _coconut_match_check_1 = True  #323 (line in Coconut source)
            if _coconut_match_check_1:  #323 (line in Coconut source)
                ann = _coconut_match_set_name_ann  #323 (line in Coconut source)
                doc = _coconut_match_set_name_doc  #323 (line in Coconut source)

                return _Annotated(ann, fuse(Deep(), doc))  #323 (line in Coconut source)

        if not _coconut_match_check_1:  #324 (line in Coconut source)
            if _coconut_match_args_len == 1:  #324 (line in Coconut source)
                _coconut_match_temp_28 = _coconut_match_args[0]  #324 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_28, _Alter):  #324 (line in Coconut source)
                    _coconut_match_temp_29 = _coconut_match_temp_28 if _coconut_type(_coconut_match_temp_28) is _Alter and _coconut.len(_coconut_match_temp_28) == 2 else _coconut_match_data_fields(_coconut_match_temp_28, _Alter, '_Alter', 2)  #324 (line in Coconut source)
                    if _coconut_match_temp_29 is not None:  #324 (line in Coconut source)
                        _coconut_match_set_name_func = _coconut_match_temp_29[0]  #324 (line in Coconut source)
                        _coconut_match_set_name_doc = _coconut_match_temp_29[1]  #324 (line in Coconut source)
                        if not _coconut_match_kwargs:  #324 (line in Coconut source)
                            _coconut_match_check_1 = True  #324 (line in Coconut source)
            if _coconut_match_check_1:  #324 (line in Coconut source)
                func = _coconut_match_set_name_func  #324 (line in Coconut source)
                doc = _coconut_match_set_name_doc  #324 (line in Coconut source)

                return _Alter(func, fuse(Deep(), doc))  #324 (line in Coconut source)

        if not _coconut_match_check_1:  #325 (line in Coconut source)
            if _coconut_match_args_len == 1:  #325 (line in Coconut source)
                _coconut_match_temp_30 = _coconut_match_args[0]  #325 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_30, _Column):  #325 (line in Coconut source)
                    _coconut_match_temp_31 = _coconut_match_temp_30 if _coconut_type(_coconut_match_temp_30) is _Column and _coconut.len(_coconut_match_temp_30) == 1 else _coconut_match_data_fields(_coconut_match_temp_30, _Column, '_Column', 1)  #325 (line in Coconut source)
                    if _coconut_match_temp_31 is not None:  #325 (line in Coconut source)
                        _coconut_match_set_name_func = _coconut_match_temp_31[0]  #325 (line in Coconut source)
                        if not _coconut_match_kwargs:  #325 (line in Coconut source)
                            _coconut_match_check_1 = True  #325 (line in Coconut source)
            if _coconut_match_check_1:  #325 (line in Coconut source)
                func = _coconut_match_set_name_func  #325 (line in Coconut source)

                return _Column(_coconut_base_compose(func, (_coconut_partial(fuse, Deep()), 0, False)))  #325 (line in Coconut source)

        if not _coconut_match_check_1:  #326 (line in Coconut source)
            if _coconut_match_args_len == 1:  #326 (line in Coconut source)
                _coconut_match_temp_32 = _coconut_match_args[0]  #326 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_32, _Nesting):  #326 (line in Coconut source)
                    _coconut_match_temp_33 = _coconut_match_temp_32 if _coconut_type(_coconut_match_temp_32) is _Nesting and _coconut.len(_coconut_match_temp_32) == 1 else _coconut_match_data_fields(_coconut_match_temp_32, _Nesting, '_Nesting', 1)  #326 (line in Coconut source)
                    if _coconut_match_temp_33 is not None:  #326 (line in Coconut source)
                        _coconut_match_set_name_func = _coconut_match_temp_33[0]  #326 (line in Coconut source)
                        if not _coconut_match_kwargs:  #326 (line in Coconut source)
                            _coconut_match_check_1 = True  #326 (line in Coconut source)
            if _coconut_match_check_1:  #326 (line in Coconut source)
                func = _coconut_match_set_name_func  #326 (line in Coconut source)

                return _Nesting(_coconut_base_compose(func, (_coconut_partial(fuse, Deep()), 0, False)))  #326 (line in Coconut source)

        if not _coconut_match_check_1:  #327 (line in Coconut source)
            if _coconut_match_args_len == 1:  #327 (line in Coconut source)
                _coconut_match_temp_34 = _coconut_match_args[0]  #327 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_34, _WithPageWidth):  #327 (line in Coconut source)
                    _coconut_match_temp_35 = _coconut_match_temp_34 if _coconut_type(_coconut_match_temp_34) is _WithPageWidth and _coconut.len(_coconut_match_temp_34) == 1 else _coconut_match_data_fields(_coconut_match_temp_34, _WithPageWidth, '_WithPageWidth', 1)  #327 (line in Coconut source)
                    if _coconut_match_temp_35 is not None:  #327 (line in Coconut source)
                        _coconut_match_set_name_func = _coconut_match_temp_35[0]  #327 (line in Coconut source)
                        if not _coconut_match_kwargs:  #327 (line in Coconut source)
                            _coconut_match_check_1 = True  #327 (line in Coconut source)
            if _coconut_match_check_1:  #327 (line in Coconut source)
                func = _coconut_match_set_name_func  #327 (line in Coconut source)

                return _WithPageWidth(_coconut_base_compose(func, (_coconut_partial(fuse, Deep()), 0, False)))  #327 (line in Coconut source)

        if not _coconut_match_check_1:  #328 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("doc" in _coconut_match_kwargs)):  #328 (line in Coconut source)
                _coconut_match_temp_36 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("doc")  #328 (line in Coconut source)
                _coconut_match_set_name_doc = _coconut_match_temp_36  #328 (line in Coconut source)
                if not _coconut_match_kwargs:  #328 (line in Coconut source)
                    _coconut_match_check_1 = True  #328 (line in Coconut source)
            if _coconut_match_check_1:  #328 (line in Coconut source)
                doc = _coconut_match_set_name_doc  #328 (line in Coconut source)

                return doc  #328 (line in Coconut source)



        if _coconut_match_check_1 is False:  #318 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _fuse_inside', _coconut_match_args, _coconut_match_kwargs)  #318 (line in Coconut source)




def _unreversed(parts: T.Any) -> Doc:  #331 (line in Coconut source)
    """The docs in a reversed cons list, concatenated in order."""  #332 (line in Coconut source)
    _coconut_where_docs_0 = (  #334 (line in Coconut source)
        (tuple)(  #339 (line in Coconut source)
        [_coconut_obj[0] for _coconut_obj in  #338 (line in Coconut source)
        (takewhile)(bool,  #337 (line in Coconut source)
        (iterate)(_coconut.operator.itemgetter((1)), parts))]))  #336 (line in Coconut source)


    return reduce(lambda right, left: _Cat(left, right), _coconut_where_docs_0) if _coconut_where_docs_0 else _Empty()  #333 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_unreversed)  #331 (line in Coconut source)


def concatWith(func: _coconut.typing.Callable[[Doc, Doc], Doc], docs: _coconut.typing.Iterable[T.Any]) -> Doc:  #343 (line in Coconut source)
    """
    concatWith :: Foldable t => (Doc ann -> Doc ann -> Doc ann) -> t (Doc ann) -> Doc ann
    """  #346 (line in Coconut source)
    _coconut_where_ds_0 = _builtins.list(map(_doc, docs))  #348 (line in Coconut source)


    return reduce(func, _coconut_where_ds_0) if _coconut_where_ds_0 else _Empty()  #347 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(concatWith)  #343 (line in Coconut source)


@_coconut_tco  #351 (line in Coconut source)
def hsep(docs: _coconut.typing.Iterable[T.Any]) -> Doc:  #351 (line in Coconut source)
    """
    hsep :: [Doc ann] -> Doc ann
    -- docs separated by spaces
    """  #355 (line in Coconut source)
    return _coconut_tail_call_of(concatWith)((_coconut_op_U3c_U2b_U3e), docs)  #356 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(hsep)  #351 (line in Coconut source)


@_coconut_tco  #359 (line in Coconut source)
def vsep(docs: _coconut.typing.Iterable[T.Any]) -> Doc:  #359 (line in Coconut source)
    """
    vsep :: [Doc ann] -> Doc ann
    -- docs separated by lines (spaces when grouped)
    """  #363 (line in Coconut source)
    return _coconut_tail_call_of(concatWith)(_coconut_complex_partial(_cat, {1: line}, 3, ()), docs)  #364 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(vsep)  #359 (line in Coconut source)


@_coconut_tco  #367 (line in Coconut source)
def fillSep(docs: _coconut.typing.Iterable[T.Any]) -> Doc:  #367 (line in Coconut source)
    """
    fillSep :: [Doc ann] -> Doc ann
    -- docs separated by softlines: as many on each line as fit
    """  #371 (line in Coconut source)
    return _coconut_tail_call_of(concatWith)(_coconut_complex_partial(_cat, {1: softline}, 3, ()), docs)  #372 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fillSep)  #367 (line in Coconut source)


@_coconut_tco  #375 (line in Coconut source)
def sep(docs: _coconut.typing.Iterable[T.Any]) -> Doc:  #375 (line in Coconut source)
    """
    sep :: [Doc ann] -> Doc ann
    -- hsep if it fits, else vsep
    """  #379 (line in Coconut source)
    return _coconut_tail_call_of((group))(vsep(docs))  #380 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(sep)  #375 (line in Coconut source)


@_coconut_tco  #383 (line in Coconut source)
def hcat(docs: _coconut.typing.Iterable[T.Any]) -> Doc:  #383 (line in Coconut source)
    """
    hcat :: [Doc ann] -> Doc ann
    """  #386 (line in Coconut source)
    return _coconut_tail_call_of(concatWith)(_Cat, docs)  #387 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(hcat)  #383 (line in Coconut source)


@_coconut_tco  #390 (line in Coconut source)
def vcat(docs: _coconut.typing.Iterable[T.Any]) -> Doc:  #390 (line in Coconut source)
    """
    vcat :: [Doc ann] -> Doc ann
    -- docs separated by line's (nothing when grouped)
    """  #394 (line in Coconut source)
    return _coconut_tail_call_of(concatWith)(_coconut_complex_partial(_cat, {1: line_}, 3, ()), docs)  #395 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(vcat)  #390 (line in Coconut source)


@_coconut_tco  #398 (line in Coconut source)
def fillCat(docs: _coconut.typing.Iterable[T.Any]) -> Doc:  #398 (line in Coconut source)
    """
    fillCat :: [Doc ann] -> Doc ann
    """  #401 (line in Coconut source)
    return _coconut_tail_call_of(concatWith)(_coconut_complex_partial(_cat, {1: softline_}, 3, ()), docs)  #402 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fillCat)  #398 (line in Coconut source)


@_coconut_tco  #405 (line in Coconut source)
def cat(docs: _coconut.typing.Iterable[T.Any]) -> Doc:  #405 (line in Coconut source)
    """
    cat :: [Doc ann] -> Doc ann
    -- hcat if it fits, else vcat
    """  #409 (line in Coconut source)
    return _coconut_tail_call_of((group))(vcat(docs))  #410 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(cat)  #405 (line in Coconut source)


def punctuate(p: T.Any, docs: _coconut.typing.Iterable[T.Any]) -> T.List[Doc]:  #413 (line in Coconut source)
    """
    punctuate :: Doc ann -> [Doc ann] -> [Doc ann]
    -- p appended to every doc but the last
    """  #417 (line in Coconut source)
    _coconut_where_ds_1 = _builtins.list(map(_doc, docs))  #419 (line in Coconut source)


    return [_cat(d, p) if i < len(_coconut_where_ds_1) - 1 else d for i, d in enumerate(_coconut_where_ds_1)]  #418 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(punctuate)  #413 (line in Coconut source)


@_coconut_tco  #422 (line in Coconut source)
def enclose(l: T.Any, r: T.Any, doc: T.Any) -> Doc:  #422 (line in Coconut source)
    """
    enclose :: Doc ann -> Doc ann -> Doc ann -> Doc ann
    """  #425 (line in Coconut source)
    return _coconut_tail_call_of(_cat)(l, doc, r)  #426 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(enclose)  #422 (line in Coconut source)


@_coconut_tco  #429 (line in Coconut source)
def surround(doc: T.Any, l: T.Any, r: T.Any) -> Doc:  #429 (line in Coconut source)
    """
    surround :: Doc ann -> Doc ann -> Doc ann -> Doc ann
    """  #432 (line in Coconut source)
    return _coconut_tail_call_of(_cat)(l, doc, r)  #433 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(surround)  #429 (line in Coconut source)


@_coconut_tco  #436 (line in Coconut source)
def encloseSep(l: T.Any, r: T.Any, s: T.Any, docs: _coconut.typing.Iterable[T.Any]) -> Doc:  #436 (line in Coconut source)
    """
    encloseSep :: Doc ann -> Doc ann -> Doc ann -> [Doc ann] -> Doc ann
    -- docs between l and r, with s before every doc but the first:
    --  "[1, 2, 3]" on one line, or with the separators lined up
    """  #441 (line in Coconut source)
    ds = _builtins.list(docs)  #442 (line in Coconut source)
    if len(ds) <= 1:  #443 (line in Coconut source)
        return _coconut_tail_call_of(_cat)(l, hcat(ds), r)  #444 (line in Coconut source)
    return _coconut_tail_call_of(_cat)(  #445 (line in Coconut source)
        cat((_cat(sep_, d) for sep_, d in zip((l,) + (s,) * (len(ds) - 1), ds))), r)  #446 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(encloseSep)  #436 (line in Coconut source)


@_coconut_tco  #450 (line in Coconut source)
def list(docs: _coconut.typing.Iterable[T.Any]) -> Doc:  #450 (line in Coconut source)
    """
    list :: [Doc ann] -> Doc ann
    -- [a, b, c] on one line, or one item per line with leading commas
    """  #454 (line in Coconut source)
    return _coconut_tail_call_of((group))(encloseSep(flatAlt("[ ", "["), flatAlt(" ]", "]"), ", ", docs))  #455 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(list)  #450 (line in Coconut source)


@_coconut_tco  #458 (line in Coconut source)
def tupled(docs: _coconut.typing.Iterable[T.Any]) -> Doc:  #458 (line in Coconut source)
    """
    tupled :: [Doc ann] -> Doc ann
    -- (a, b, c) on one line, or one item per line with leading commas
    """  #462 (line in Coconut source)
    return _coconut_tail_call_of((group))(encloseSep(flatAlt("( ", "("), flatAlt(" )", ")"), ", ", docs))  #463 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(tupled)  #458 (line in Coconut source)


def plural(one: T.Any, many: T.Any, n: int) -> T.Any:  #466 (line in Coconut source)
    """
    plural :: (Num amount, Eq amount) => doc -> doc -> amount -> doc
    """  #469 (line in Coconut source)
    return one if n == 1 else many  #470 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(plural)  #466 (line in Coconut source)


@_coconut_tco  #473 (line in Coconut source)
def squotes(doc: T.Any) -> Doc:  #473 (line in Coconut source)
    return _coconut_tail_call_of(enclose)("'", "'", doc)  #473 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(squotes)  #473 (line in Coconut source)


@_coconut_tco  #474 (line in Coconut source)
def dquotes(doc: T.Any) -> Doc:  #474 (line in Coconut source)
    return _coconut_tail_call_of(enclose)('"', '"', doc)  #474 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(dquotes)  #474 (line in Coconut source)


@_coconut_tco  #475 (line in Coconut source)
def parens(doc: T.Any) -> Doc:  #475 (line in Coconut source)
    return _coconut_tail_call_of(enclose)("(", ")", doc)  #475 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(parens)  #475 (line in Coconut source)


@_coconut_tco  #476 (line in Coconut source)
def angles(doc: T.Any) -> Doc:  #476 (line in Coconut source)
    return _coconut_tail_call_of(enclose)("<", ">", doc)  #476 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(angles)  #476 (line in Coconut source)


@_coconut_tco  #477 (line in Coconut source)
def brackets(doc: T.Any) -> Doc:  #477 (line in Coconut source)
    return _coconut_tail_call_of(enclose)("[", "]", doc)  #477 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(brackets)  #477 (line in Coconut source)


@_coconut_tco  #478 (line in Coconut source)
def braces(doc: T.Any) -> Doc:  #478 (line in Coconut source)
    return _coconut_tail_call_of(enclose)("{", "}", doc)  #478 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(braces)  #478 (line in Coconut source)


lparen, rparen, langle, rangle, lbracket, rbracket, lbrace, rbrace = map(  #481 (line in Coconut source)
    _Text, "()<>[]{}")  #482 (line in Coconut source)
squote, dquote, semi, colon, comma, space, dot, slash, backslash, equals, pipe = map(  #484 (line in Coconut source)
    _Text, "'\";:, ./\\=|")  #485 (line in Coconut source)


# Annotations:


def annotate(ann: T.Any, doc: T.Any) -> Doc:  #492 (line in Coconut source)
    """
    annotate :: ann -> Doc ann -> Doc ann
    """  #495 (line in Coconut source)
    return _Annotated(ann, _doc(doc))  #496 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(annotate)  #492 (line in Coconut source)


def alterAnnotations(func: _coconut.typing.Callable[[T.Any], _coconut.typing.Sequence[T.Any]], doc: T.Any) -> Doc:  #499 (line in Coconut source)
    """
    alterAnnotations :: (ann -> [ann']) -> Doc ann -> Doc ann'
    """  #502 (line in Coconut source)
    return _Alter(func, _doc(doc))  #503 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(alterAnnotations)  #499 (line in Coconut source)


@_coconut_tco  #506 (line in Coconut source)
def unAnnotate(doc: T.Any) -> Doc:  #506 (line in Coconut source)
    """
    unAnnotate :: Doc ann -> Doc xxx
    """  #509 (line in Coconut source)
    return _coconut_tail_call_of(alterAnnotations)(const(()), doc)  #510 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(unAnnotate)  #506 (line in Coconut source)


@_coconut_tco  #513 (line in Coconut source)
def reAnnotate(func: _coconut.typing.Callable[[T.Any], T.Any], doc: T.Any) -> Doc:  #513 (line in Coconut source)
    """
    reAnnotate :: (ann -> ann') -> Doc ann -> Doc ann'
    """  #516 (line in Coconut source)
    return _coconut_tail_call_of(alterAnnotations)(lambda a: (func(a),), doc)  #517 (line in Coconut source)


# Layout:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(reAnnotate)  #513 (line in Coconut source)


class _coconut_union_PageWidth(_coconut.union_base):  #523 (line in Coconut source)
    """
    data PageWidth = AvailablePerLine Int Double | Unbounded
    """  #526 (line in Coconut source)
    __slots__ = ()  #523 (line in Coconut source)
    if TYPE_CHECKING:  #523 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[AvailablePerLine], _coconut.typing.Type[Unbounded]], ...]]'  #523 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_PageWidth]]'  #523 (line in Coconut source)
    else:  #523 (line in Coconut source)
        _coconut_union_variants = ('AvailablePerLine', 'Unbounded')  #523 (line in Coconut source)
if not TYPE_CHECKING: _coconut_union_PageWidth = _coconut.class_named(_coconut_py_str('PageWidth'))(_coconut_union_PageWidth)  #523 (line in Coconut source)
class AvailablePerLine(_coconut_union_PageWidth, _coconut.NamedTuple("AvailablePerLine", [("lineLength", 'int'), ("ribbonFraction", 'float')]), _coconut.union_variant):  #527 (line in Coconut source)
    __slots__ = ()  #527 (line in Coconut source)
    _coconut_is_data = True  #527 (line in Coconut source)
    __match_args__ = ('lineLength', 'ribbonFraction')  #527 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #527 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #527 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #527 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #527 (line in Coconut source)
    def __eq__(self, other):  #527 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #527 (line in Coconut source)
    def __hash__(self):  #527 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #527 (line in Coconut source)
    if not TYPE_CHECKING:  #527 (line in Coconut source)
        lineLength: int  #527 (line in Coconut source)
        ribbonFraction: float  #527 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #527 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #527 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #527 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #527 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #527 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (lineLength, ribbonFraction,) = _coconut.data_field_getters(2)  #527 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #527 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('lineLength', 'ribbonFraction'))  #527 (line in Coconut source)
class Unbounded(_coconut_union_PageWidth, _coconut.collections.namedtuple("Unbounded", ()), _coconut.union_variant):  #528 (line in Coconut source)
    __slots__ = ()  #528 (line in Coconut source)
    _coconut_is_data = True  #528 (line in Coconut source)
    __match_args__ = ()  #528 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #528 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #528 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #528 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #528 (line in Coconut source)
    def __eq__(self, other):  #528 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #528 (line in Coconut source)
    def __hash__(self):  #528 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #528 (line in Coconut source)
    if not TYPE_CHECKING:  #528 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #528 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #528 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #528 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #528 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #528 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #528 (line in Coconut source)



if TYPE_CHECKING:  #523 (line in Coconut source)
    PageWidth: _coconut.typing.TypeAlias = AvailablePerLine | Unbounded  #523 (line in Coconut source)
else:  #523 (line in Coconut source)
    _coconut_union_PageWidth.__union_variants__ = (AvailablePerLine, Unbounded)  #523 (line in Coconut source)
    _coconut_union_PageWidth.__union__ = _coconut_union_PageWidth  #523 (line in Coconut source)
    PageWidth = _coconut_union_PageWidth  #523 (line in Coconut source)

class LayoutOptions(_coconut.NamedTuple("LayoutOptions", [("layoutPageWidth", 'PageWidth')])):  #531 (line in Coconut source)
    __slots__ = ()  #531 (line in Coconut source)
    _coconut_is_data = True  #531 (line in Coconut source)
    __match_args__ = ('layoutPageWidth',)  #531 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #531 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #531 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #531 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #531 (line in Coconut source)
    def __eq__(self, other):  #531 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #531 (line in Coconut source)
    def __hash__(self):  #531 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #531 (line in Coconut source)
    if not TYPE_CHECKING:  #531 (line in Coconut source)
        layoutPageWidth: PageWidth  #531 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #531 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #531 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #531 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #531 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #531 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (layoutPageWidth,) = _coconut.data_field_getters(1)  #531 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #531 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('layoutPageWidth',))  #531 (line in Coconut source)

#: defaultLayoutOptions :: LayoutOptions
#: -- 80 columns
defaultLayoutOptions: LayoutOptions = LayoutOptions(AvailablePerLine(80, 1.0))  #535 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #535 (line in Coconut source)


class _coconut_union_SimpleDoc(_coconut.union_base):  #538 (line in Coconut source)
    """
    the elements of a SimpleDocStream, which here is a tuple of them
    """  #541 (line in Coconut source)
    __slots__ = ()  #538 (line in Coconut source)
    if TYPE_CHECKING:  #538 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[SText], _coconut.typing.Type[SLine], _coconut.typing.Type[SAnnPush], _coconut.typing.Type[SAnnPop]], ...]]'  #538 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_SimpleDoc]]'  #538 (line in Coconut source)
    else:  #538 (line in Coconut source)
        _coconut_union_variants = ('SText', 'SLine', 'SAnnPush', 'SAnnPop')  #538 (line in Coconut source)
if not TYPE_CHECKING: _coconut_union_SimpleDoc = _coconut.class_named(_coconut_py_str('SimpleDoc'))(_coconut_union_SimpleDoc)  #538 (line in Coconut source)
class SText(_coconut_union_SimpleDoc, _coconut.NamedTuple("SText", [("text", 'str')]), _coconut.union_variant):  #542 (line in Coconut source)
    __slots__ = ()  #542 (line in Coconut source)
    _coconut_is_data = True  #542 (line in Coconut source)
    __match_args__ = ('text',)  #542 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #542 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #542 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #542 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #542 (line in Coconut source)
    def __eq__(self, other):  #542 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #542 (line in Coconut source)
    def __hash__(self):  #542 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #542 (line in Coconut source)
    if not TYPE_CHECKING:  #542 (line in Coconut source)
        text: str  #542 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #542 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #542 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #542 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #542 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #542 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (text,) = _coconut.data_field_getters(1)  #542 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #542 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('text',))  #542 (line in Coconut source)
class SLine(_coconut_union_SimpleDoc, _coconut.NamedTuple("SLine", [("indent", 'int')]), _coconut.union_variant):  #543 (line in Coconut source)
    __slots__ = ()  #543 (line in Coconut source)
    _coconut_is_data = True  #543 (line in Coconut source)
    __match_args__ = ('indent',)  #543 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #543 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #543 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #543 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #543 (line in Coconut source)
    def __eq__(self, other):  #543 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #543 (line in Coconut source)
    def __hash__(self):  #543 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #543 (line in Coconut source)
    if not TYPE_CHECKING:  #543 (line in Coconut source)
        indent: int  #543 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #543 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #543 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #543 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #543 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #543 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (indent,) = _coconut.data_field_getters(1)  #543 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #543 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('indent',))  #543 (line in Coconut source)
class SAnnPush(_coconut_union_SimpleDoc, _coconut.NamedTuple("SAnnPush", [("ann", 'T.Any')]), _coconut.union_variant):  #544 (line in Coconut source)
    __slots__ = ()  #544 (line in Coconut source)
    _coconut_is_data = True  #544 (line in Coconut source)
    __match_args__ = ('ann',)  #544 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #544 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #544 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #544 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #544 (line in Coconut source)
    def __eq__(self, other):  #544 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #544 (line in Coconut source)
    def __hash__(self):  #544 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #544 (line in Coconut source)
    if not TYPE_CHECKING:  #544 (line in Coconut source)
        ann: T.Any  #544 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #544 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #544 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #544 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #544 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #544 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (ann,) = _coconut.data_field_getters(1)  #544 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #544 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('ann',))  #544 (line in Coconut source)
class SAnnPop(_coconut_union_SimpleDoc, _coconut.collections.namedtuple("SAnnPop", ()), _coconut.union_variant):  #545 (line in Coconut source)
    __slots__ = ()  #545 (line in Coconut source)
    _coconut_is_data = True  #545 (line in Coconut source)
    __match_args__ = ()  #545 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #545 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #545 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #545 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #545 (line in Coconut source)
    def __eq__(self, other):  #545 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #545 (line in Coconut source)
    def __hash__(self):  #545 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #545 (line in Coconut source)
    if not TYPE_CHECKING:  #545 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #545 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #545 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #545 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #545 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #545 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #545 (line in Coconut source)



if TYPE_CHECKING:  #538 (line in Coconut source)
    SimpleDoc: _coconut.typing.TypeAlias = SText | SLine | SAnnPush | SAnnPop  #538 (line in Coconut source)
else:  #538 (line in Coconut source)
    _coconut_union_SimpleDoc.__union_variants__ = (SText, SLine, SAnnPush, SAnnPop)  #538 (line in Coconut source)
    _coconut_union_SimpleDoc.__union__ = _coconut_union_SimpleDoc  #538 (line in Coconut source)
    SimpleDoc = _coconut_union_SimpleDoc  #538 (line in Coconut source)

if TYPE_CHECKING:  #548 (line in Coconut source)
    SimpleDocStream = _coconut.TypeAliasType("SimpleDocStream", 'T.Tuple[SimpleDoc, ...]')  # type: _coconut.typing.TypeAlias  #548 (line in Coconut source)
else:  #548 (line in Coconut source)
    SimpleDocStream = _coconut_type_alias('SimpleDocStream', 'T.Tuple[SimpleDoc, ...]', _coconut.globals())  #548 (line in Coconut source)



# The engine's stack is a linked list (item, rest) of these:
class _Item(_coconut.NamedTuple("_Item", [("indent", 'int'), ("flat", 'bool'), ("alter", '_coconut.typing.Callable[[T.Any], _coconut.typing.Sequence[T.Any]]'), ("doc", 'Doc')])):  #552 (line in Coconut source)
    __slots__ = ()  #552 (line in Coconut source)
    _coconut_is_data = True  #552 (line in Coconut source)
    __match_args__ = ('indent', 'flat', 'alter', 'doc')  #552 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #552 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #552 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #552 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #552 (line in Coconut source)
    def __eq__(self, other):  #552 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #552 (line in Coconut source)
    def __hash__(self):  #552 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #552 (line in Coconut source)
    if not TYPE_CHECKING:  #552 (line in Coconut source)
        indent: int  #552 (line in Coconut source)
        flat: bool  #552 (line in Coconut source)
        alter: _coconut.typing.Callable[[T.Any], _coconut.typing.Sequence[T.Any]]  #552 (line in Coconut source)
        doc: Doc  #552 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #552 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #552 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #552 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #552 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #552 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (indent, flat, alter, doc,) = _coconut.data_field_getters(4)  #552 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #552 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('indent', 'flat', 'alter', 'doc'))  #552 (line in Coconut source)
class _Undo(_coconut.NamedTuple("_Undo", [("count", 'int')])):  #553 (line in Coconut source)
    __slots__ = ()  #553 (line in Coconut source)
    _coconut_is_data = True  #553 (line in Coconut source)
    __match_args__ = ('count',)  #553 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #553 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #553 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #553 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #553 (line in Coconut source)
    def __eq__(self, other):  #553 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #553 (line in Coconut source)
    def __hash__(self):  #553 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #553 (line in Coconut source)
    if not TYPE_CHECKING:  #553 (line in Coconut source)
        count: int  #553 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #553 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #553 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #553 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #553 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #553 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (count,) = _coconut.data_field_getters(1)  #553 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #553 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('count',))  #553 (line in Coconut source)


def _single(ann: T.Any) -> _coconut.typing.Sequence[T.Any]:  #556 (line in Coconut source)
    return (ann,)  #556 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_single)  #556 (line in Coconut source)


class _Page(_coconut.NamedTuple("_Page", [("width", 'PageWidth'), ("smart", 'bool')])):  #559 (line in Coconut source)
    """What to lay out for: a page width, and whether layoutSmart is looking past the current line."""  #560 (line in Coconut source)


    __slots__ = ()  #559 (line in Coconut source)
    _coconut_is_data = True  #559 (line in Coconut source)
    __match_args__ = ('width', 'smart')  #559 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #559 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #559 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #559 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #559 (line in Coconut source)
    def __eq__(self, other):  #559 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #559 (line in Coconut source)
    def __hash__(self):  #559 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #559 (line in Coconut source)
    if not TYPE_CHECKING:  #559 (line in Coconut source)
        width: PageWidth  #559 (line in Coconut source)
        smart: bool  #559 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #559 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #559 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #559 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #559 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #559 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (width, smart,) = _coconut.data_field_getters(2)  #559 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #559 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('width', 'smart'))  #559 (line in Coconut source)

def _limit(page: _Page, nl: int) -> float:  #563 (line in Coconut source)
    """The last column the current line may reach."""  #564 (line in Coconut source)
    _coconut_case_match_to_1 = page.width  #565 (line in Coconut source)
    _coconut_case_match_check_1 = False  # type: _coconut.bool  #566 (line in Coconut source)
    if TYPE_CHECKING:  #566 (line in Coconut source)
        _coconut_match_set_name_w = _coconut.unmatched  #566 (line in Coconut source)
        _coconut_match_set_name_r = _coconut.unmatched  #566 (line in Coconut source)
        w = _coconut.unmatched  #566 (line in Coconut source)
        r = _coconut.unmatched  #566 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_1, AvailablePerLine):  #566 (line in Coconut source)
        _coconut_match_temp_37 = _coconut_case_match_to_1 if _coconut_type(_coconut_case_match_to_1) is AvailablePerLine and _coconut.len(_coconut_case_match_to_1) == 2 else _coconut_match_data_fields(_coconut_case_match_to_1, AvailablePerLine, 'AvailablePerLine', 2)  #566 (line in Coconut source)
        if _coconut_match_temp_37 is not None:  #566 (line in Coconut source)
            _coconut_match_set_name_w = _coconut_match_temp_37[0]  #566 (line in Coconut source)
            _coconut_match_set_name_r = _coconut_match_temp_37[1]  #566 (line in Coconut source)
            _coconut_case_match_check_1 = True  #566 (line in Coconut source)
    if _coconut_case_match_check_1:  #566 (line in Coconut source)
        w = _coconut_match_set_name_w  #566 (line in Coconut source)
        r = _coconut_match_set_name_r  #566 (line in Coconut source)
    if _coconut_case_match_check_1 is True:  #566 (line in Coconut source)
        return min(w, nl + max(0, min(w, _math.floor(w * r))))  #567 (line in Coconut source)
    if _coconut_case_match_check_1 is False:  #568 (line in Coconut source)
        return _math.inf  #569 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_limit)  #563 (line in Coconut source)


@_coconut_tco  #572 (line in Coconut source)
def _layout(page: _coconut.typing.Optional[_Page], doc: Doc) -> SimpleDocStream:  #572 (line in Coconut source)
    # page is None for layoutCompact
    return _coconut_tail_call_of((_fix_trailing))(_best(page, 0, 0, (_Item(0, False, _single, doc), ()), ()))  #574 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_layout)  #572 (line in Coconut source)


@_coconut_tco  #577 (line in Coconut source)
def _best(page: _coconut.typing.Optional[_Page], nl: int, cc: int, stack: T.Any, out: T.Any) -> T.Any:  #577 (line in Coconut source)
    """Lay out the items on stack, consing the elements onto out (reversed)."""  #578 (line in Coconut source)
    while True:  #577 (line in Coconut source)
        if not stack:  #579 (line in Coconut source)
            return out  #580 (line in Coconut source)
        top, rest = stack  #581 (line in Coconut source)
        if (_coconut.isinstance)(top, _Undo):  #582 (line in Coconut source)
            try:  #583 (line in Coconut source)
                _coconut_tre_check_0 = _best is _coconut_recursive_func_2  #583 (line in Coconut source)
            except _coconut.NameError:  #583 (line in Coconut source)
                _coconut_tre_check_0 = False  #583 (line in Coconut source)
            if not TYPE_CHECKING and _coconut_tre_check_0:  #583 (line in Coconut source)
                (page, nl, cc, stack, out,) = (page, nl, cc, rest, _cons_n(SAnnPop(), top.count, out),)  #583 (line in Coconut source)
                continue  #583 (line in Coconut source)
            else:  #583 (line in Coconut source)
                return _coconut_tail_call_of(_best)(page, nl, cc, rest, _cons_n(SAnnPop(), top.count, out))  #583 (line in Coconut source)

        return _coconut_tail_call_of(_best_item)(page, nl, cc, top, rest, out)  #584 (line in Coconut source)
        return None  #577 (line in Coconut source)


_coconut_recursive_func_2 = _best  #577 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_best)  #577 (line in Coconut source)


@_coconut_tco  #587 (line in Coconut source)
def _cons_n(x: T.Any, n: int, out: T.Any) -> T.Any:  #587 (line in Coconut source)
    while True:  #587 (line in Coconut source)
        if n == 0:  #588 (line in Coconut source)
            return out  #588 (line in Coconut source)
        try:  #588 (line in Coconut source)
            _coconut_tre_check_0 = _cons_n is _coconut_recursive_func_3  #588 (line in Coconut source)
        except _coconut.NameError:  #588 (line in Coconut source)
            _coconut_tre_check_0 = False  #588 (line in Coconut source)
        if not TYPE_CHECKING and _coconut_tre_check_0:  #588 (line in Coconut source)
            (x, n, out,) = (x, n - 1, (x, out),)  #588 (line in Coconut source)
            continue  #588 (line in Coconut source)
        else:  #588 (line in Coconut source)
            return _coconut_tail_call_of(_cons_n)(x, n - 1, (x, out))  #588 (line in Coconut source)
        return None  #587 (line in Coconut source)


_coconut_recursive_func_3 = _cons_n  #587 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_cons_n)  #587 (line in Coconut source)


def _push(item: _Item, doc: T.Any, rest: T.Any) -> T.Any:  #592 (line in Coconut source)
    return (item._replace(doc=doc), rest)  #592 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_push)  #592 (line in Coconut source)


@_coconut_tco  #595 (line in Coconut source)
def _best_item(  #595 (line in Coconut source)
    page: _coconut.typing.Optional[_Page],  #596 (line in Coconut source)
    nl: int,  #597 (line in Coconut source)
    cc: int,  #598 (line in Coconut source)
    item: _Item,  #599 (line in Coconut source)
    rest: T.Any,  #600 (line in Coconut source)
    out: T.Any  #601 (line in Coconut source)
    ) -> T.Any:  #602 (line in Coconut source)
    i, flat, alter, doc = item  #603 (line in Coconut source)
    _coconut_case_match_to_2 = doc  #604 (line in Coconut source)
    _coconut_case_match_check_2 = False  # type: _coconut.bool  #605 (line in Coconut source)
    if TYPE_CHECKING:  #605 (line in Coconut source)
        _coconut_case_match_to_2_orig = _coconut_case_match_to_2  #605 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_2, _Empty):  #605 (line in Coconut source)
        _coconut_match_temp_38 = _coconut_case_match_to_2 if _coconut_type(_coconut_case_match_to_2) is _Empty and _coconut.len(_coconut_case_match_to_2) == 0 else _coconut_match_data_fields(_coconut_case_match_to_2, _Empty, '_Empty', 0)  #605 (line in Coconut source)
        if _coconut_match_temp_38 is not None:  #605 (line in Coconut source)
            _coconut_case_match_check_2 = True  #605 (line in Coconut source)
    if _coconut_case_match_check_2 is True:  #605 (line in Coconut source)
        return _coconut_tail_call_of(_best)(page, nl, cc, rest, out)  #606 (line in Coconut source)
    if _coconut_case_match_check_2 is False:  #607 (line in Coconut source)
        if TYPE_CHECKING:  #607 (line in Coconut source)
            _coconut_case_match_to_2 = _coconut_case_match_to_2_orig  #607 (line in Coconut source)
            _coconut_match_set_name_t = _coconut.unmatched  #607 (line in Coconut source)
            t = _coconut.unmatched  #607 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_2, _Text):  #607 (line in Coconut source)
            _coconut_match_temp_39 = _coconut_case_match_to_2 if _coconut_type(_coconut_case_match_to_2) is _Text and _coconut.len(_coconut_case_match_to_2) == 1 else _coconut_match_data_fields(_coconut_case_match_to_2, _Text, '_Text', 1)  #607 (line in Coconut source)
            if _coconut_match_temp_39 is not None:  #607 (line in Coconut source)
                _coconut_match_set_name_t = _coconut_match_temp_39[0]  #607 (line in Coconut source)
                _coconut_case_match_check_2 = True  #607 (line in Coconut source)
        if _coconut_case_match_check_2:  #607 (line in Coconut source)
            t = _coconut_match_set_name_t  #607 (line in Coconut source)
        if _coconut_case_match_check_2 is True:  #607 (line in Coconut source)
            return _coconut_tail_call_of(_best)(page, nl, cc + len(t), rest, (SText(t), out))  #608 (line in Coconut source)
    if _coconut_case_match_check_2 is False:  #609 (line in Coconut source)
        if TYPE_CHECKING:  #609 (line in Coconut source)
            _coconut_case_match_to_2 = _coconut_case_match_to_2_orig  #609 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_2, _Line):  #609 (line in Coconut source)
            _coconut_match_temp_40 = _coconut_case_match_to_2 if _coconut_type(_coconut_case_match_to_2) is _Line and _coconut.len(_coconut_case_match_to_2) == 0 else _coconut_match_data_fields(_coconut_case_match_to_2, _Line, '_Line', 0)  #609 (line in Coconut source)
            if _coconut_match_temp_40 is not None:  #609 (line in Coconut source)
                _coconut_case_match_check_2 = True  #609 (line in Coconut source)
        if _coconut_case_match_check_2 and not (not flat):  #609 (line in Coconut source)
            _coconut_case_match_check_2 = False  #609 (line in Coconut source)

        if _coconut_case_match_check_2 is True:  #609 (line in Coconut source)
            if TYPE_CHECKING:  #609 (line in Coconut source)
                assert not flat  #609 (line in Coconut source)
            return _coconut_tail_call_of(_best)(page, i, i, rest, (SLine(i), out))  #610 (line in Coconut source)
    if _coconut_case_match_check_2 is False:  #611 (line in Coconut source)
        if TYPE_CHECKING:  #611 (line in Coconut source)
            _coconut_case_match_to_2 = _coconut_case_match_to_2_orig  #611 (line in Coconut source)
            _coconut_match_set_name_default = _coconut.unmatched  #611 (line in Coconut source)
            _coconut_match_set_name_flat_doc = _coconut.unmatched  #611 (line in Coconut source)
            default = _coconut.unmatched  #611 (line in Coconut source)
            flat_doc = _coconut.unmatched  #611 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_2, _FlatAlt):  #611 (line in Coconut source)
            _coconut_match_temp_41 = _coconut_case_match_to_2 if _coconut_type(_coconut_case_match_to_2) is _FlatAlt and _coconut.len(_coconut_case_match_to_2) == 2 else _coconut_match_data_fields(_coconut_case_match_to_2, _FlatAlt, '_FlatAlt', 2)  #611 (line in Coconut source)
            if _coconut_match_temp_41 is not None:  #611 (line in Coconut source)
                _coconut_match_set_name_default = _coconut_match_temp_41[0]  #611 (line in Coconut source)
                _coconut_match_set_name_flat_doc = _coconut_match_temp_41[1]  #611 (line in Coconut source)
                _coconut_case_match_check_2 = True  #611 (line in Coconut source)
        if _coconut_case_match_check_2:  #611 (line in Coconut source)
            default = _coconut_match_set_name_default  #611 (line in Coconut source)
            flat_doc = _coconut_match_set_name_flat_doc  #611 (line in Coconut source)
        if _coconut_case_match_check_2 is True:  #611 (line in Coconut source)
            return _coconut_tail_call_of(_best)(  #612 (line in Coconut source)
                page, nl, cc, _push(item, flat_doc if flat else default, rest), out)  #613 (line in Coconut source)
    if _coconut_case_match_check_2 is False:  #615 (line in Coconut source)
        if TYPE_CHECKING:  #615 (line in Coconut source)
            _coconut_case_match_to_2 = _coconut_case_match_to_2_orig  #615 (line in Coconut source)
            _coconut_match_set_name_left = _coconut.unmatched  #615 (line in Coconut source)
            _coconut_match_set_name_right = _coconut.unmatched  #615 (line in Coconut source)
            left = _coconut.unmatched  #615 (line in Coconut source)
            right = _coconut.unmatched  #615 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_2, _Cat):  #615 (line in Coconut source)
            _coconut_match_temp_42 = _coconut_case_match_to_2 if _coconut_type(_coconut_case_match_to_2) is _Cat and _coconut.len(_coconut_case_match_to_2) == 2 else _coconut_match_data_fields(_coconut_case_match_to_2, _Cat, '_Cat', 2)  #615 (line in Coconut source)
            if _coconut_match_temp_42 is not None:  #615 (line in Coconut source)
                _coconut_match_set_name_left = _coconut_match_temp_42[0]  #615 (line in Coconut source)
                _coconut_match_set_name_right = _coconut_match_temp_42[1]  #615 (line in Coconut source)
                _coconut_case_match_check_2 = True  #615 (line in Coconut source)
        if _coconut_case_match_check_2:  #615 (line in Coconut source)
            left = _coconut_match_set_name_left  #615 (line in Coconut source)
            right = _coconut_match_set_name_right  #615 (line in Coconut source)
        if _coconut_case_match_check_2 is True:  #615 (line in Coconut source)
            return _coconut_tail_call_of(_best)(page, nl, cc, _push(item, left, _push(item, right, rest)), out)  #616 (line in Coconut source)
    if _coconut_case_match_check_2 is False:  #617 (line in Coconut source)
        if TYPE_CHECKING:  #617 (line in Coconut source)
            _coconut_case_match_to_2 = _coconut_case_match_to_2_orig  #617 (line in Coconut source)
            _coconut_match_set_name_j = _coconut.unmatched  #617 (line in Coconut source)
            _coconut_match_set_name_nested = _coconut.unmatched  #617 (line in Coconut source)
            j = _coconut.unmatched  #617 (line in Coconut source)
            nested = _coconut.unmatched  #617 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_2, _Nest):  #617 (line in Coconut source)
            _coconut_match_temp_43 = _coconut_case_match_to_2 if _coconut_type(_coconut_case_match_to_2) is _Nest and _coconut.len(_coconut_case_match_to_2) == 2 else _coconut_match_data_fields(_coconut_case_match_to_2, _Nest, '_Nest', 2)  #617 (line in Coconut source)
            if _coconut_match_temp_43 is not None:  #617 (line in Coconut source)
                _coconut_match_set_name_j = _coconut_match_temp_43[0]  #617 (line in Coconut source)
                _coconut_match_set_name_nested = _coconut_match_temp_43[1]  #617 (line in Coconut source)
                _coconut_case_match_check_2 = True  #617 (line in Coconut source)
        if _coconut_case_match_check_2:  #617 (line in Coconut source)
            j = _coconut_match_set_name_j  #617 (line in Coconut source)
            nested = _coconut_match_set_name_nested  #617 (line in Coconut source)
        if _coconut_case_match_check_2 is True:  #617 (line in Coconut source)
            return _coconut_tail_call_of(_best)(  #618 (line in Coconut source)
                page,  #619 (line in Coconut source)
                nl,  #620 (line in Coconut source)
                cc,  #621 (line in Coconut source)
                (_Item(i if page is None else i + j, flat, alter, nested), rest),  #622 (line in Coconut source)
                out)  #623 (line in Coconut source)
    if _coconut_case_match_check_2 is False:  #625 (line in Coconut source)
        if TYPE_CHECKING:  #625 (line in Coconut source)
            _coconut_case_match_to_2 = _coconut_case_match_to_2_orig  #625 (line in Coconut source)
            _coconut_match_set_name_x = _coconut.unmatched  #625 (line in Coconut source)
            _coconut_match_set_name_y = _coconut.unmatched  #625 (line in Coconut source)
            x = _coconut.unmatched  #625 (line in Coconut source)
            y = _coconut.unmatched  #625 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_2, _Union):  #625 (line in Coconut source)
            _coconut_match_temp_44 = _coconut_case_match_to_2 if _coconut_type(_coconut_case_match_to_2) is _Union and _coconut.len(_coconut_case_match_to_2) == 2 else _coconut_match_data_fields(_coconut_case_match_to_2, _Union, '_Union', 2)  #625 (line in Coconut source)
            if _coconut_match_temp_44 is not None:  #625 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_44[0]  #625 (line in Coconut source)
                _coconut_match_set_name_y = _coconut_match_temp_44[1]  #625 (line in Coconut source)
                _coconut_case_match_check_2 = True  #625 (line in Coconut source)
        if _coconut_case_match_check_2:  #625 (line in Coconut source)
            x = _coconut_match_set_name_x  #625 (line in Coconut source)
            y = _coconut_match_set_name_y  #625 (line in Coconut source)
        if _coconut_case_match_check_2 is True:  #625 (line in Coconut source)
            return _coconut_tail_call_of(_best)(  #626 (line in Coconut source)
                page,  #627 (line in Coconut source)
                nl,  #628 (line in Coconut source)
                cc,  #629 (line in Coconut source)
                _push(item, x, rest) if flat else _choose(  #630 (line in Coconut source)
                    page, nl, cc, item, x, y, rest),  #631 (line in Coconut source)
                out)  #633 (line in Coconut source)
    if _coconut_case_match_check_2 is False:  #635 (line in Coconut source)
        if TYPE_CHECKING:  #635 (line in Coconut source)
            _coconut_case_match_to_2 = _coconut_case_match_to_2_orig  #635 (line in Coconut source)
            _coconut_match_set_name_at_column = _coconut.unmatched  #635 (line in Coconut source)
            at_column = _coconut.unmatched  #635 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_2, _Column):  #635 (line in Coconut source)
            _coconut_match_temp_45 = _coconut_case_match_to_2 if _coconut_type(_coconut_case_match_to_2) is _Column and _coconut.len(_coconut_case_match_to_2) == 1 else _coconut_match_data_fields(_coconut_case_match_to_2, _Column, '_Column', 1)  #635 (line in Coconut source)
            if _coconut_match_temp_45 is not None:  #635 (line in Coconut source)
                _coconut_match_set_name_at_column = _coconut_match_temp_45[0]  #635 (line in Coconut source)
                _coconut_case_match_check_2 = True  #635 (line in Coconut source)
        if _coconut_case_match_check_2:  #635 (line in Coconut source)
            at_column = _coconut_match_set_name_at_column  #635 (line in Coconut source)
        if _coconut_case_match_check_2 is True:  #635 (line in Coconut source)
            return _coconut_tail_call_of(_best)(page, nl, cc, _push(item, at_column(cc), rest), out)  #636 (line in Coconut source)
    if _coconut_case_match_check_2 is False:  #637 (line in Coconut source)
        if TYPE_CHECKING:  #637 (line in Coconut source)
            _coconut_case_match_to_2 = _coconut_case_match_to_2_orig  #637 (line in Coconut source)
            _coconut_match_set_name_at_nesting = _coconut.unmatched  #637 (line in Coconut source)
            at_nesting = _coconut.unmatched  #637 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_2, _Nesting):  #637 (line in Coconut source)
            _coconut_match_temp_46 = _coconut_case_match_to_2 if _coconut_type(_coconut_case_match_to_2) is _Nesting and _coconut.len(_coconut_case_match_to_2) == 1 else _coconut_match_data_fields(_coconut_case_match_to_2, _Nesting, '_Nesting', 1)  #637 (line in Coconut source)
            if _coconut_match_temp_46 is not None:  #637 (line in Coconut source)
                _coconut_match_set_name_at_nesting = _coconut_match_temp_46[0]  #637 (line in Coconut source)
                _coconut_case_match_check_2 = True  #637 (line in Coconut source)
        if _coconut_case_match_check_2:  #637 (line in Coconut source)
            at_nesting = _coconut_match_set_name_at_nesting  #637 (line in Coconut source)
        if _coconut_case_match_check_2 is True:  #637 (line in Coconut source)
            return _coconut_tail_call_of(_best)(page, nl, cc, _push(item, at_nesting(i), rest), out)  #638 (line in Coconut source)
    if _coconut_case_match_check_2 is False:  #639 (line in Coconut source)
        if TYPE_CHECKING:  #639 (line in Coconut source)
            _coconut_case_match_to_2 = _coconut_case_match_to_2_orig  #639 (line in Coconut source)
            _coconut_match_set_name_at_width = _coconut.unmatched  #639 (line in Coconut source)
            at_width = _coconut.unmatched  #639 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_2, _WithPageWidth):  #639 (line in Coconut source)
            _coconut_match_temp_47 = _coconut_case_match_to_2 if _coconut_type(_coconut_case_match_to_2) is _WithPageWidth and _coconut.len(_coconut_case_match_to_2) == 1 else _coconut_match_data_fields(_coconut_case_match_to_2, _WithPageWidth, '_WithPageWidth', 1)  #639 (line in Coconut source)
            if _coconut_match_temp_47 is not None:  #639 (line in Coconut source)
                _coconut_match_set_name_at_width = _coconut_match_temp_47[0]  #639 (line in Coconut source)
                _coconut_case_match_check_2 = True  #639 (line in Coconut source)
        if _coconut_case_match_check_2:  #639 (line in Coconut source)
            at_width = _coconut_match_set_name_at_width  #639 (line in Coconut source)
        if _coconut_case_match_check_2 is True:  #639 (line in Coconut source)
            return _coconut_tail_call_of(_best)(  #640 (line in Coconut source)
                page,  #641 (line in Coconut source)
                nl,  #642 (line in Coconut source)
                cc,  #643 (line in Coconut source)
                _push(  #644 (line in Coconut source)
                    item, at_width(page.width if page is not None else Unbounded()), rest),  #645 (line in Coconut source)
                out)  #647 (line in Coconut source)
    if _coconut_case_match_check_2 is False:  #649 (line in Coconut source)
        if TYPE_CHECKING:  #649 (line in Coconut source)
            _coconut_case_match_to_2 = _coconut_case_match_to_2_orig  #649 (line in Coconut source)
            _coconut_match_set_name_ann = _coconut.unmatched  #649 (line in Coconut source)
            _coconut_match_set_name_annotated = _coconut.unmatched  #649 (line in Coconut source)
            ann = _coconut.unmatched  #649 (line in Coconut source)
            annotated = _coconut.unmatched  #649 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_2, _Annotated):  #649 (line in Coconut source)
            _coconut_match_temp_48 = _coconut_case_match_to_2 if _coconut_type(_coconut_case_match_to_2) is _Annotated and _coconut.len(_coconut_case_match_to_2) == 2 else _coconut_match_data_fields(_coconut_case_match_to_2, _Annotated, '_Annotated', 2)  #649 (line in Coconut source)
            if _coconut_match_temp_48 is not None:  #649 (line in Coconut source)
                _coconut_match_set_name_ann = _coconut_match_temp_48[0]  #649 (line in Coconut source)
                _coconut_match_set_name_annotated = _coconut_match_temp_48[1]  #649 (line in Coconut source)
                _coconut_case_match_check_2 = True  #649 (line in Coconut source)
        if _coconut_case_match_check_2:  #649 (line in Coconut source)
            ann = _coconut_match_set_name_ann  #649 (line in Coconut source)
            annotated = _coconut_match_set_name_annotated  #649 (line in Coconut source)
        if _coconut_case_match_check_2 is True:  #649 (line in Coconut source)
            _coconut_where_anns_0 = alter(ann)  #657 (line in Coconut source)
            return _coconut_tail_call_of(_best)(  #650 (line in Coconut source)
                page,  #651 (line in Coconut source)
                nl,  #652 (line in Coconut source)
                cc,  #653 (line in Coconut source)
                _push(item, annotated, (_Undo(len(_coconut_where_anns_0)), rest)),  #654 (line in Coconut source)
                reduce(lambda acc, a: (SAnnPush(a), acc), _coconut_where_anns_0, out))  #655 (line in Coconut source)

    if _coconut_case_match_check_2 is False:  #658 (line in Coconut source)
        if TYPE_CHECKING:  #658 (line in Coconut source)
            _coconut_case_match_to_2 = _coconut_case_match_to_2_orig  #658 (line in Coconut source)
            _coconut_match_set_name_func = _coconut.unmatched  #658 (line in Coconut source)
            _coconut_match_set_name_altered = _coconut.unmatched  #658 (line in Coconut source)
            func = _coconut.unmatched  #658 (line in Coconut source)
            altered = _coconut.unmatched  #658 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_2, _Alter):  #658 (line in Coconut source)
            _coconut_match_temp_49 = _coconut_case_match_to_2 if _coconut_type(_coconut_case_match_to_2) is _Alter and _coconut.len(_coconut_case_match_to_2) == 2 else _coconut_match_data_fields(_coconut_case_match_to_2, _Alter, '_Alter', 2)  #658 (line in Coconut source)
            if _coconut_match_temp_49 is not None:  #658 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_match_temp_49[0]  #658 (line in Coconut source)
                _coconut_match_set_name_altered = _coconut_match_temp_49[1]  #658 (line in Coconut source)
                _coconut_case_match_check_2 = True  #658 (line in Coconut source)
        if _coconut_case_match_check_2:  #658 (line in Coconut source)
            func = _coconut_match_set_name_func  #658 (line in Coconut source)
            altered = _coconut_match_set_name_altered  #658 (line in Coconut source)
        if _coconut_case_match_check_2 is True:  #658 (line in Coconut source)
            return _coconut_tail_call_of(_best)(  #659 (line in Coconut source)
                page,  #660 (line in Coconut source)
                nl,  #661 (line in Coconut source)
                cc, (  #662 (line in Coconut source)
                    _Item(i, flat, lambda a: [b for z in func(a) for b in alter(z)], altered),  #664 (line in Coconut source)
                    rest),  #665 (line in Coconut source)
                out)  #667 (line in Coconut source)
    if _coconut_case_match_check_2 is False:  #669 (line in Coconut source)
        raise ValueError(  #670 (line in Coconut source)
            "layout: a document that cannot be flattened was laid out flat")  #671 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_best_item)  #595 (line in Coconut source)


def _choose(  #675 (line in Coconut source)
    page: _coconut.typing.Optional[_Page],  #676 (line in Coconut source)
    nl: int,  #677 (line in Coconut source)
    cc: int,  #678 (line in Coconut source)
    item: _Item,  #679 (line in Coconut source)
    x: Doc,  #680 (line in Coconut source)
    y: Doc,  #681 (line in Coconut source)
    rest: T.Any  #682 (line in Coconut source)
    ) -> T.Any:  #683 (line in Coconut source)
    # x flattened if it (and the rest of its line) fits, else y
    _coconut_where_flat_stack_0 = (_Item(item.indent, True, item.alter, x), rest)  #688 (line in Coconut source)
    _coconut_where_broken_stack_0 = _push(item, y, rest)  #689 (line in Coconut source)
    _coconut_where_min_nesting_0 = (  #690 (line in Coconut source)
        min(cc, (cc if (__coconut_none_coalesce_0__ := _first_indent(page, nl, cc, _coconut_where_broken_stack_0)) is None else __coconut_none_coalesce_0__))  #691 (line in Coconut source)
        if page and page.smart  #692 (line in Coconut source)
        else None)  #693 (line in Coconut source)


    return _coconut_where_flat_stack_0 if page is not None and _fits(  #685 (line in Coconut source)
        page, _limit(page, nl), _coconut_where_min_nesting_0, ((cc, _coconut_where_flat_stack_0), ())) else _coconut_where_broken_stack_0  #686 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_choose)  #675 (line in Coconut source)


@_coconut_tco  #697 (line in Coconut source)
def _first_indent(page: _Page, nl: int, cc: int, stack: T.Any) -> _coconut.typing.Optional[int]:  #697 (line in Coconut source)
    """The indentation of the line break that stack starts with, if it starts with one."""  #698 (line in Coconut source)
    while True:  #697 (line in Coconut source)
        if not stack:  #699 (line in Coconut source)
            return None  #700 (line in Coconut source)
        top, rest = stack  #701 (line in Coconut source)
        if (_coconut.isinstance)(top, _Undo):  #702 (line in Coconut source)
            try:  #703 (line in Coconut source)
                _coconut_tre_check_0 = _first_indent is _coconut_recursive_func_4  #703 (line in Coconut source)
            except _coconut.NameError:  #703 (line in Coconut source)
                _coconut_tre_check_0 = False  #703 (line in Coconut source)
            if not TYPE_CHECKING and _coconut_tre_check_0:  #703 (line in Coconut source)
                (page, nl, cc, stack,) = (page, nl, cc, rest,)  #703 (line in Coconut source)
                continue  #703 (line in Coconut source)
            else:  #703 (line in Coconut source)
                return _coconut_tail_call_of(_first_indent)(page, nl, cc, rest)  #703 (line in Coconut source)

        _coconut_case_match_to_3 = top.doc  #704 (line in Coconut source)
        _coconut_case_match_check_3 = False  # type: _coconut.bool  #705 (line in Coconut source)
        if TYPE_CHECKING:  #705 (line in Coconut source)
            _coconut_case_match_to_3_orig = _coconut_case_match_to_3  #705 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_3, _Line):  #705 (line in Coconut source)
            _coconut_match_temp_50 = _coconut_case_match_to_3 if _coconut_type(_coconut_case_match_to_3) is _Line and _coconut.len(_coconut_case_match_to_3) == 0 else _coconut_match_data_fields(_coconut_case_match_to_3, _Line, '_Line', 0)  #705 (line in Coconut source)
            if _coconut_match_temp_50 is not None:  #705 (line in Coconut source)
                _coconut_case_match_check_3 = True  #705 (line in Coconut source)
        if _coconut_case_match_check_3 and not (not top.flat):  #705 (line in Coconut source)
            _coconut_case_match_check_3 = False  #705 (line in Coconut source)

        if _coconut_case_match_check_3 is True:  #705 (line in Coconut source)
            if TYPE_CHECKING:  #705 (line in Coconut source)
                assert not top.flat  #705 (line in Coconut source)
            return top.indent  #706 (line in Coconut source)
        if _coconut_case_match_check_3 is False:  #707 (line in Coconut source)
            if TYPE_CHECKING:  #707 (line in Coconut source)
                _coconut_case_match_to_3 = _coconut_case_match_to_3_orig  #707 (line in Coconut source)
            _coconut_case_match_check_3 = True  #707 (line in Coconut source)
            if _coconut_case_match_check_3:  #707 (line in Coconut source)
                _coconut_case_match_check_3 = False  #707 (line in Coconut source)
                if not _coconut_case_match_check_3:  #707 (line in Coconut source)
                    if _coconut.isinstance(_coconut_case_match_to_3, _Text):  #707 (line in Coconut source)
                        _coconut_match_temp_51 = _coconut_case_match_to_3 if _coconut_type(_coconut_case_match_to_3) is _Text and _coconut.len(_coconut_case_match_to_3) == 1 else _coconut_match_data_fields(_coconut_case_match_to_3, _Text, '_Text', 1)  #707 (line in Coconut source)
                        if _coconut_match_temp_51 is not None:  #707 (line in Coconut source)
                            _coconut_case_match_check_3 = True  #707 (line in Coconut source)

                if not _coconut_case_match_check_3:  #707 (line in Coconut source)
                    if _coconut.isinstance(_coconut_case_match_to_3, _Line):  #707 (line in Coconut source)
                        _coconut_match_temp_52 = _coconut_case_match_to_3 if _coconut_type(_coconut_case_match_to_3) is _Line and _coconut.len(_coconut_case_match_to_3) == 0 else _coconut_match_data_fields(_coconut_case_match_to_3, _Line, '_Line', 0)  #707 (line in Coconut source)
                        if _coconut_match_temp_52 is not None:  #707 (line in Coconut source)
                            _coconut_case_match_check_3 = True  #707 (line in Coconut source)

                if not _coconut_case_match_check_3:  #707 (line in Coconut source)
                    if _coconut.isinstance(_coconut_case_match_to_3, _Fail):  #707 (line in Coconut source)
                        _coconut_match_temp_53 = _coconut_case_match_to_3 if _coconut_type(_coconut_case_match_to_3) is _Fail and _coconut.len(_coconut_case_match_to_3) == 0 else _coconut_match_data_fields(_coconut_case_match_to_3, _Fail, '_Fail', 0)  #707 (line in Coconut source)
                        if _coconut_match_temp_53 is not None:  #707 (line in Coconut source)
                            _coconut_case_match_check_3 = True  #707 (line in Coconut source)

            if _coconut_case_match_check_3 is True:  #707 (line in Coconut source)
                return None  #708 (line in Coconut source)
        if _coconut_case_match_check_3 is False:  #709 (line in Coconut source)
            if TYPE_CHECKING:  #709 (line in Coconut source)
                _coconut_case_match_to_3 = _coconut_case_match_to_3_orig  #709 (line in Coconut source)
                _coconut_match_set_name_left = _coconut.unmatched  #709 (line in Coconut source)
                _coconut_match_set_name_right = _coconut.unmatched  #709 (line in Coconut source)
                left = _coconut.unmatched  #709 (line in Coconut source)
                right = _coconut.unmatched  #709 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_3, _Cat):  #709 (line in Coconut source)
                _coconut_match_temp_54 = _coconut_case_match_to_3 if _coconut_type(_coconut_case_match_to_3) is _Cat and _coconut.len(_coconut_case_match_to_3) == 2 else _coconut_match_data_fields(_coconut_case_match_to_3, _Cat, '_Cat', 2)  #709 (line in Coconut source)
                if _coconut_match_temp_54 is not None:  #709 (line in Coconut source)
                    _coconut_match_set_name_left = _coconut_match_temp_54[0]  #709 (line in Coconut source)
                    _coconut_match_set_name_right = _coconut_match_temp_54[1]  #709 (line in Coconut source)
                    _coconut_case_match_check_3 = True  #709 (line in Coconut source)
            if _coconut_case_match_check_3:  #709 (line in Coconut source)
                left = _coconut_match_set_name_left  #709 (line in Coconut source)
                right = _coconut_match_set_name_right  #709 (line in Coconut source)
            if _coconut_case_match_check_3 is True:  #709 (line in Coconut source)
                try:  #710 (line in Coconut source)
                    _coconut_tre_check_0 = _first_indent is _coconut_recursive_func_4  #710 (line in Coconut source)
                except _coconut.NameError:  #710 (line in Coconut source)
                    _coconut_tre_check_0 = False  #710 (line in Coconut source)
                if not TYPE_CHECKING and _coconut_tre_check_0:  #710 (line in Coconut source)
                    (page, nl, cc, stack,) = (page, nl, cc, _push(top, left, _push(top, right, rest)),)  #710 (line in Coconut source)
                    continue  #710 (line in Coconut source)
                else:  #710 (line in Coconut source)
                    return _coconut_tail_call_of(_first_indent)(page, nl, cc, _push(top, left, _push(top, right, rest)))  #710 (line in Coconut source)

        if _coconut_case_match_check_3 is False:  #711 (line in Coconut source)
            if TYPE_CHECKING:  #711 (line in Coconut source)
                _coconut_case_match_to_3 = _coconut_case_match_to_3_orig  #711 (line in Coconut source)
                _coconut_match_set_name_j = _coconut.unmatched  #711 (line in Coconut source)
                _coconut_match_set_name_nested = _coconut.unmatched  #711 (line in Coconut source)
                j = _coconut.unmatched  #711 (line in Coconut source)
                nested = _coconut.unmatched  #711 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_3, _Nest):  #711 (line in Coconut source)
                _coconut_match_temp_55 = _coconut_case_match_to_3 if _coconut_type(_coconut_case_match_to_3) is _Nest and _coconut.len(_coconut_case_match_to_3) == 2 else _coconut_match_data_fields(_coconut_case_match_to_3, _Nest, '_Nest', 2)  #711 (line in Coconut source)
                if _coconut_match_temp_55 is not None:  #711 (line in Coconut source)
                    _coconut_match_set_name_j = _coconut_match_temp_55[0]  #711 (line in Coconut source)
                    _coconut_match_set_name_nested = _coconut_match_temp_55[1]  #711 (line in Coconut source)
                    _coconut_case_match_check_3 = True  #711 (line in Coconut source)
            if _coconut_case_match_check_3:  #711 (line in Coconut source)
                j = _coconut_match_set_name_j  #711 (line in Coconut source)
                nested = _coconut_match_set_name_nested  #711 (line in Coconut source)
            if _coconut_case_match_check_3 is True:  #711 (line in Coconut source)
                try:  #712 (line in Coconut source)
                    _coconut_tre_check_0 = _first_indent is _coconut_recursive_func_4  #712 (line in Coconut source)
                except _coconut.NameError:  #712 (line in Coconut source)
                    _coconut_tre_check_0 = False  #712 (line in Coconut source)
                if not TYPE_CHECKING and _coconut_tre_check_0:  #712 (line in Coconut source)
                    (page, nl, cc, stack,) = (  #712 (line in Coconut source)
                        page, nl, cc, (top._replace(indent=top.indent + j, doc=nested), rest),)  #713 (line in Coconut source)
                    continue  #712 (line in Coconut source)
                else:  #712 (line in Coconut source)
                    return _coconut_tail_call_of(_first_indent)(  #712 (line in Coconut source)
                        page, nl, cc, (top._replace(indent=top.indent + j, doc=nested), rest))  #713 (line in Coconut source)

        if _coconut_case_match_check_3 is False:  #715 (line in Coconut source)
            if TYPE_CHECKING:  #715 (line in Coconut source)
                _coconut_case_match_to_3 = _coconut_case_match_to_3_orig  #715 (line in Coconut source)
                _coconut_match_set_name_x = _coconut.unmatched  #715 (line in Coconut source)
                _coconut_match_set_name_y = _coconut.unmatched  #715 (line in Coconut source)
                x = _coconut.unmatched  #715 (line in Coconut source)
                y = _coconut.unmatched  #715 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_3, _Union):  #715 (line in Coconut source)
                _coconut_match_temp_56 = _coconut_case_match_to_3 if _coconut_type(_coconut_case_match_to_3) is _Union and _coconut.len(_coconut_case_match_to_3) == 2 else _coconut_match_data_fields(_coconut_case_match_to_3, _Union, '_Union', 2)  #715 (line in Coconut source)
                if _coconut_match_temp_56 is not None:  #715 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_56[0]  #715 (line in Coconut source)
                    _coconut_match_set_name_y = _coconut_match_temp_56[1]  #715 (line in Coconut source)
                    _coconut_case_match_check_3 = True  #715 (line in Coconut source)
            if _coconut_case_match_check_3:  #715 (line in Coconut source)
                x = _coconut_match_set_name_x  #715 (line in Coconut source)
                y = _coconut_match_set_name_y  #715 (line in Coconut source)
            if _coconut_case_match_check_3 is True:  #715 (line in Coconut source)
                try:  #716 (line in Coconut source)
                    _coconut_tre_check_0 = _first_indent is _coconut_recursive_func_4  #716 (line in Coconut source)
                except _coconut.NameError:  #716 (line in Coconut source)
                    _coconut_tre_check_0 = False  #716 (line in Coconut source)
                if not TYPE_CHECKING and _coconut_tre_check_0:  #716 (line in Coconut source)
                    (page, nl, cc, stack,) = (  #716 (line in Coconut source)
                        page,  #717 (line in Coconut source)
                        nl,  #718 (line in Coconut source)
                        cc,  #719 (line in Coconut source)
                        _push(top, x, rest) if top.flat else _choose(  #720 (line in Coconut source)
                            page, nl, cc, top, x, y, rest),)  #721 (line in Coconut source)
                    continue  #716 (line in Coconut source)
                else:  #716 (line in Coconut source)
                    return _coconut_tail_call_of(_first_indent)(  #716 (line in Coconut source)
                        page,  #717 (line in Coconut source)
                        nl,  #718 (line in Coconut source)
                        cc,  #719 (line in Coconut source)
                        _push(top, x, rest) if top.flat else _choose(  #720 (line in Coconut source)
                            page, nl, cc, top, x, y, rest))  #721 (line in Coconut source)

        if _coconut_case_match_check_3 is False:  #724 (line in Coconut source)
            next_doc = _child(page, cc, top)  #725 (line in Coconut source)
            try:  #726 (line in Coconut source)
                _coconut_tre_check_0 = _first_indent is _coconut_recursive_func_4  #726 (line in Coconut source)
            except _coconut.NameError:  #726 (line in Coconut source)
                _coconut_tre_check_0 = False  #726 (line in Coconut source)
            if not TYPE_CHECKING and _coconut_tre_check_0:  #726 (line in Coconut source)
                (page, nl, cc, stack,) = (  #726 (line in Coconut source)
                    page, nl, cc, rest if next_doc is None else _push(top, next_doc, rest),)  #727 (line in Coconut source)
                continue  #726 (line in Coconut source)
            else:  #726 (line in Coconut source)
                return _coconut_tail_call_of(_first_indent)(  #726 (line in Coconut source)
                    page, nl, cc, rest if next_doc is None else _push(top, next_doc, rest))  #727 (line in Coconut source)

        return None  #697 (line in Coconut source)

_coconut_recursive_func_4 = _first_indent  #697 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_first_indent)  #697 (line in Coconut source)


@_coconut_tco  #731 (line in Coconut source)
def _fits(page: _Page, limit: float, min_nesting: _coconut.typing.Optional[int], states: T.Any) -> bool:  #731 (line in Coconut source)
    """
    Whether one of the states, (column, stack), reaches the end of its line
    (or of the document) by the column limit, or for layoutSmart, the end of
    the lines indented by more than min_nesting that follow it. A choice in
    break mode adds both of its alternatives, the flat one first.
    """  #737 (line in Coconut source)
    while True:  #731 (line in Coconut source)
        if not states:  #738 (line in Coconut source)
            return False  #739 (line in Coconut source)
        (cc, stack), others = states  #740 (line in Coconut source)
        if cc > limit:  #741 (line in Coconut source)
            try:  #742 (line in Coconut source)
                _coconut_tre_check_0 = _fits is _coconut_recursive_func_5  #742 (line in Coconut source)
            except _coconut.NameError:  #742 (line in Coconut source)
                _coconut_tre_check_0 = False  #742 (line in Coconut source)
            if not TYPE_CHECKING and _coconut_tre_check_0:  #742 (line in Coconut source)
                (page, limit, min_nesting, states,) = (page, limit, min_nesting, others,)  #742 (line in Coconut source)
                continue  #742 (line in Coconut source)
            else:  #742 (line in Coconut source)
                return _coconut_tail_call_of(_fits)(page, limit, min_nesting, others)  #742 (line in Coconut source)

        if not stack:  #743 (line in Coconut source)
            return True  #744 (line in Coconut source)
        top, rest = stack  #745 (line in Coconut source)
        if (_coconut.isinstance)(top, _Undo):  #746 (line in Coconut source)
            try:  #747 (line in Coconut source)
                _coconut_tre_check_0 = _fits is _coconut_recursive_func_5  #747 (line in Coconut source)
            except _coconut.NameError:  #747 (line in Coconut source)
                _coconut_tre_check_0 = False  #747 (line in Coconut source)
            if not TYPE_CHECKING and _coconut_tre_check_0:  #747 (line in Coconut source)
                (page, limit, min_nesting, states,) = (page, limit, min_nesting, ((cc, rest), others),)  #747 (line in Coconut source)
                continue  #747 (line in Coconut source)
            else:  #747 (line in Coconut source)
                return _coconut_tail_call_of(_fits)(page, limit, min_nesting, ((cc, rest), others))  #747 (line in Coconut source)

        return _coconut_tail_call_of(_fits_item)(page, limit, min_nesting, cc, top, rest, others)  #748 (line in Coconut source)
        return None  #731 (line in Coconut source)


_coconut_recursive_func_5 = _fits  #731 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_fits)  #731 (line in Coconut source)


@_coconut_tco  #751 (line in Coconut source)
def _child(page: _Page, cc: int, item: _Item) -> T.Any:  #751 (line in Coconut source)
    _coconut_case_match_to_4 = item.doc  #751 (line in Coconut source)
    # the one doc that a doc of one of these kinds stands for, or None
    _coconut_case_match_check_4 = False  # type: _coconut.bool  #753 (line in Coconut source)
    if TYPE_CHECKING:  #753 (line in Coconut source)
        _coconut_case_match_to_4_orig = _coconut_case_match_to_4  #753 (line in Coconut source)
        _coconut_match_set_name_default = _coconut.unmatched  #753 (line in Coconut source)
        _coconut_match_set_name_flat_doc = _coconut.unmatched  #753 (line in Coconut source)
        default = _coconut.unmatched  #753 (line in Coconut source)
        flat_doc = _coconut.unmatched  #753 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_4, _FlatAlt):  #753 (line in Coconut source)
        _coconut_match_temp_57 = _coconut_case_match_to_4 if _coconut_type(_coconut_case_match_to_4) is _FlatAlt and _coconut.len(_coconut_case_match_to_4) == 2 else _coconut_match_data_fields(_coconut_case_match_to_4, _FlatAlt, '_FlatAlt', 2)  #753 (line in Coconut source)
        if _coconut_match_temp_57 is not None:  #753 (line in Coconut source)
            _coconut_match_set_name_default = _coconut_match_temp_57[0]  #753 (line in Coconut source)
            _coconut_match_set_name_flat_doc = _coconut_match_temp_57[1]  #753 (line in Coconut source)
            _coconut_case_match_check_4 = True  #753 (line in Coconut source)
    if _coconut_case_match_check_4:  #753 (line in Coconut source)
        default = _coconut_match_set_name_default  #753 (line in Coconut source)
        flat_doc = _coconut_match_set_name_flat_doc  #753 (line in Coconut source)
    if _coconut_case_match_check_4 is True:  #753 (line in Coconut source)
        return flat_doc if item.flat else default  #754 (line in Coconut source)
    if _coconut_case_match_check_4 is False:  #755 (line in Coconut source)
        if TYPE_CHECKING:  #755 (line in Coconut source)
            _coconut_case_match_to_4 = _coconut_case_match_to_4_orig  #755 (line in Coconut source)
            _coconut_match_set_name_nested = _coconut.unmatched  #755 (line in Coconut source)
            nested = _coconut.unmatched  #755 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_4, _Nest):  #755 (line in Coconut source)
            _coconut_match_temp_58 = _coconut_case_match_to_4 if _coconut_type(_coconut_case_match_to_4) is _Nest and _coconut.len(_coconut_case_match_to_4) == 2 else _coconut_match_data_fields(_coconut_case_match_to_4, _Nest, '_Nest', 2)  #755 (line in Coconut source)
            if _coconut_match_temp_58 is not None:  #755 (line in Coconut source)
                _coconut_match_set_name_nested = _coconut_match_temp_58[1]  #755 (line in Coconut source)
                _coconut_case_match_check_4 = True  #755 (line in Coconut source)
        if _coconut_case_match_check_4:  #755 (line in Coconut source)
            nested = _coconut_match_set_name_nested  #755 (line in Coconut source)
        if _coconut_case_match_check_4 is True:  #755 (line in Coconut source)
            return nested  #756 (line in Coconut source)
    if _coconut_case_match_check_4 is False:  #757 (line in Coconut source)
        if TYPE_CHECKING:  #757 (line in Coconut source)
            _coconut_case_match_to_4 = _coconut_case_match_to_4_orig  #757 (line in Coconut source)
            _coconut_match_set_name_at_column = _coconut.unmatched  #757 (line in Coconut source)
            at_column = _coconut.unmatched  #757 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_4, _Column):  #757 (line in Coconut source)
            _coconut_match_temp_59 = _coconut_case_match_to_4 if _coconut_type(_coconut_case_match_to_4) is _Column and _coconut.len(_coconut_case_match_to_4) == 1 else _coconut_match_data_fields(_coconut_case_match_to_4, _Column, '_Column', 1)  #757 (line in Coconut source)
            if _coconut_match_temp_59 is not None:  #757 (line in Coconut source)
                _coconut_match_set_name_at_column = _coconut_match_temp_59[0]  #757 (line in Coconut source)
                _coconut_case_match_check_4 = True  #757 (line in Coconut source)
        if _coconut_case_match_check_4:  #757 (line in Coconut source)
            at_column = _coconut_match_set_name_at_column  #757 (line in Coconut source)
        if _coconut_case_match_check_4 is True:  #757 (line in Coconut source)
            return _coconut_tail_call_of(at_column)(cc)  #758 (line in Coconut source)
    if _coconut_case_match_check_4 is False:  #759 (line in Coconut source)
        if TYPE_CHECKING:  #759 (line in Coconut source)
            _coconut_case_match_to_4 = _coconut_case_match_to_4_orig  #759 (line in Coconut source)
            _coconut_match_set_name_at_nesting = _coconut.unmatched  #759 (line in Coconut source)
            at_nesting = _coconut.unmatched  #759 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_4, _Nesting):  #759 (line in Coconut source)
            _coconut_match_temp_60 = _coconut_case_match_to_4 if _coconut_type(_coconut_case_match_to_4) is _Nesting and _coconut.len(_coconut_case_match_to_4) == 1 else _coconut_match_data_fields(_coconut_case_match_to_4, _Nesting, '_Nesting', 1)  #759 (line in Coconut source)
            if _coconut_match_temp_60 is not None:  #759 (line in Coconut source)
                _coconut_match_set_name_at_nesting = _coconut_match_temp_60[0]  #759 (line in Coconut source)
                _coconut_case_match_check_4 = True  #759 (line in Coconut source)
        if _coconut_case_match_check_4:  #759 (line in Coconut source)
            at_nesting = _coconut_match_set_name_at_nesting  #759 (line in Coconut source)
        if _coconut_case_match_check_4 is True:  #759 (line in Coconut source)
            return _coconut_tail_call_of(at_nesting)(item.indent)  #760 (line in Coconut source)
    if _coconut_case_match_check_4 is False:  #761 (line in Coconut source)
        if TYPE_CHECKING:  #761 (line in Coconut source)
            _coconut_case_match_to_4 = _coconut_case_match_to_4_orig  #761 (line in Coconut source)
            _coconut_match_set_name_at_width = _coconut.unmatched  #761 (line in Coconut source)
            at_width = _coconut.unmatched  #761 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_4, _WithPageWidth):  #761 (line in Coconut source)
            _coconut_match_temp_61 = _coconut_case_match_to_4 if _coconut_type(_coconut_case_match_to_4) is _WithPageWidth and _coconut.len(_coconut_case_match_to_4) == 1 else _coconut_match_data_fields(_coconut_case_match_to_4, _WithPageWidth, '_WithPageWidth', 1)  #761 (line in Coconut source)
            if _coconut_match_temp_61 is not None:  #761 (line in Coconut source)
                _coconut_match_set_name_at_width = _coconut_match_temp_61[0]  #761 (line in Coconut source)
                _coconut_case_match_check_4 = True  #761 (line in Coconut source)
        if _coconut_case_match_check_4:  #761 (line in Coconut source)
            at_width = _coconut_match_set_name_at_width  #761 (line in Coconut source)
        if _coconut_case_match_check_4 is True:  #761 (line in Coconut source)
            return _coconut_tail_call_of(at_width)(page.width)  #762 (line in Coconut source)
    if _coconut_case_match_check_4 is False:  #763 (line in Coconut source)
        if TYPE_CHECKING:  #763 (line in Coconut source)
            _coconut_case_match_to_4 = _coconut_case_match_to_4_orig  #763 (line in Coconut source)
            _coconut_match_set_name_annotated = _coconut.unmatched  #763 (line in Coconut source)
            annotated = _coconut.unmatched  #763 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_4, _Annotated):  #763 (line in Coconut source)
            _coconut_match_temp_62 = _coconut_case_match_to_4 if _coconut_type(_coconut_case_match_to_4) is _Annotated and _coconut.len(_coconut_case_match_to_4) == 2 else _coconut_match_data_fields(_coconut_case_match_to_4, _Annotated, '_Annotated', 2)  #763 (line in Coconut source)
            if _coconut_match_temp_62 is not None:  #763 (line in Coconut source)
                _coconut_match_set_name_annotated = _coconut_match_temp_62[1]  #763 (line in Coconut source)
                _coconut_case_match_check_4 = True  #763 (line in Coconut source)
        if _coconut_case_match_check_4:  #763 (line in Coconut source)
            annotated = _coconut_match_set_name_annotated  #763 (line in Coconut source)
        if _coconut_case_match_check_4 is True:  #763 (line in Coconut source)
            return annotated  #764 (line in Coconut source)
    if _coconut_case_match_check_4 is False:  #765 (line in Coconut source)
        if TYPE_CHECKING:  #765 (line in Coconut source)
            _coconut_case_match_to_4 = _coconut_case_match_to_4_orig  #765 (line in Coconut source)
            _coconut_match_set_name_altered = _coconut.unmatched  #765 (line in Coconut source)
            altered = _coconut.unmatched  #765 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_4, _Alter):  #765 (line in Coconut source)
            _coconut_match_temp_63 = _coconut_case_match_to_4 if _coconut_type(_coconut_case_match_to_4) is _Alter and _coconut.len(_coconut_case_match_to_4) == 2 else _coconut_match_data_fields(_coconut_case_match_to_4, _Alter, '_Alter', 2)  #765 (line in Coconut source)
            if _coconut_match_temp_63 is not None:  #765 (line in Coconut source)
                _coconut_match_set_name_altered = _coconut_match_temp_63[1]  #765 (line in Coconut source)
                _coconut_case_match_check_4 = True  #765 (line in Coconut source)
        if _coconut_case_match_check_4:  #765 (line in Coconut source)
            altered = _coconut_match_set_name_altered  #765 (line in Coconut source)
        if _coconut_case_match_check_4 is True:  #765 (line in Coconut source)
            return altered  #766 (line in Coconut source)
    return None  #768 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_child)  #751 (line in Coconut source)


def _line_length(width: PageWidth) -> float:  #771 (line in Coconut source)
    return (width.lineLength if (_coconut.isinstance)(width, AvailablePerLine) else _math.inf)  #772 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_line_length)  #771 (line in Coconut source)


@_coconut_tco  #776 (line in Coconut source)
def _fits_item(  #776 (line in Coconut source)
    page: _Page,  #777 (line in Coconut source)
    limit: float,  #778 (line in Coconut source)
    min_nesting: _coconut.typing.Optional[int],  #779 (line in Coconut source)
    cc: int,  #780 (line in Coconut source)
    item: _Item,  #781 (line in Coconut source)
    rest: T.Any,  #782 (line in Coconut source)
    others: T.Any  #783 (line in Coconut source)
    ) -> bool:  #784 (line in Coconut source)
    i, flat, _, doc = item  #785 (line in Coconut source)
    next_doc: T.Any = _child(page, cc, item)  #786 (line in Coconut source)
    _coconut_case_match_to_5 = doc  #787 (line in Coconut source)
    _coconut_case_match_check_5 = False  # type: _coconut.bool  #788 (line in Coconut source)
    if TYPE_CHECKING:  #788 (line in Coconut source)
        _coconut_case_match_to_5_orig = _coconut_case_match_to_5  #788 (line in Coconut source)
        _coconut_match_set_name_t = _coconut.unmatched  #788 (line in Coconut source)
        t = _coconut.unmatched  #788 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_5, _Text):  #788 (line in Coconut source)
        _coconut_match_temp_64 = _coconut_case_match_to_5 if _coconut_type(_coconut_case_match_to_5) is _Text and _coconut.len(_coconut_case_match_to_5) == 1 else _coconut_match_data_fields(_coconut_case_match_to_5, _Text, '_Text', 1)  #788 (line in Coconut source)
        if _coconut_match_temp_64 is not None:  #788 (line in Coconut source)
            _coconut_match_set_name_t = _coconut_match_temp_64[0]  #788 (line in Coconut source)
            _coconut_case_match_check_5 = True  #788 (line in Coconut source)
    if _coconut_case_match_check_5:  #788 (line in Coconut source)
        t = _coconut_match_set_name_t  #788 (line in Coconut source)
    if _coconut_case_match_check_5 is True:  #788 (line in Coconut source)
        return _coconut_tail_call_of(_fits)(page, limit, min_nesting, ((cc + len(t), rest), others))  #789 (line in Coconut source)
    if _coconut_case_match_check_5 is False:  #790 (line in Coconut source)
        if not TYPE_CHECKING:  #790 (line in Coconut source)
            _coconut_case_fact_1 = _coconut.isinstance(_coconut_case_match_to_5, _Line)  #790 (line in Coconut source)
        if TYPE_CHECKING or _coconut_case_fact_1:  #790 (line in Coconut source)
            if TYPE_CHECKING:  #790 (line in Coconut source)
                _coconut_case_match_to_5 = _coconut_case_match_to_5_orig  #790 (line in Coconut source)
            if (not TYPE_CHECKING or _coconut.isinstance(_coconut_case_match_to_5, _Line)):  #790 (line in Coconut source)
                _coconut_match_temp_65 = _coconut_case_match_to_5 if _coconut_type(_coconut_case_match_to_5) is _Line and _coconut.len(_coconut_case_match_to_5) == 0 else _coconut_match_data_fields(_coconut_case_match_to_5, _Line, '_Line', 0)  #790 (line in Coconut source)
                if _coconut_match_temp_65 is not None:  #790 (line in Coconut source)
                    _coconut_case_match_check_5 = True  #790 (line in Coconut source)
            if _coconut_case_match_check_5 and not (flat):  #790 (line in Coconut source)
                _coconut_case_match_check_5 = False  #790 (line in Coconut source)
                if not TYPE_CHECKING:  #790 (line in Coconut source)
                    _coconut_case_fact_1 = _coconut.isinstance(_coconut_case_match_to_5, _Line)  #790 (line in Coconut source)

        if _coconut_case_match_check_5 is True:  #790 (line in Coconut source)
            if TYPE_CHECKING:  #790 (line in Coconut source)
                assert flat  #790 (line in Coconut source)
            return _coconut_tail_call_of(_fits)(page, limit, min_nesting, others)  #791 (line in Coconut source)
    if _coconut_case_match_check_5 is False:  #792 (line in Coconut source)
        if TYPE_CHECKING or _coconut_case_fact_1:  #792 (line in Coconut source)
            if TYPE_CHECKING:  #792 (line in Coconut source)
                _coconut_case_match_to_5 = _coconut_case_match_to_5_orig  #792 (line in Coconut source)
            if (not TYPE_CHECKING or _coconut.isinstance(_coconut_case_match_to_5, _Line)):  #792 (line in Coconut source)
                _coconut_match_temp_66 = _coconut_case_match_to_5 if _coconut_type(_coconut_case_match_to_5) is _Line and _coconut.len(_coconut_case_match_to_5) == 0 else _coconut_match_data_fields(_coconut_case_match_to_5, _Line, '_Line', 0)  #792 (line in Coconut source)
                if _coconut_match_temp_66 is not None:  #792 (line in Coconut source)
                    _coconut_case_match_check_5 = True  #792 (line in Coconut source)
            if _coconut_case_match_check_5 and not (min_nesting is not None and i > min_nesting):  #792 (line in Coconut source)
                _coconut_case_match_check_5 = False  #792 (line in Coconut source)
                if not TYPE_CHECKING:  #792 (line in Coconut source)
                    _coconut_case_fact_1 = _coconut.isinstance(_coconut_case_match_to_5, _Line)  #792 (line in Coconut source)
        # (the choices made on the line that fits are settled, so its other alternatives are dropped)
        if _coconut_case_match_check_5 is True:  #792 (line in Coconut source)
            if TYPE_CHECKING:  #792 (line in Coconut source)
                assert min_nesting is not None and i > min_nesting  #792 (line in Coconut source)

            return _coconut_tail_call_of(_fits)(page, _line_length(page.width), min_nesting, ((i, rest), ()))  #794 (line in Coconut source)
    if _coconut_case_match_check_5 is False:  #795 (line in Coconut source)
        if TYPE_CHECKING or _coconut_case_fact_1:  #795 (line in Coconut source)
            if TYPE_CHECKING:  #795 (line in Coconut source)
                _coconut_case_match_to_5 = _coconut_case_match_to_5_orig  #795 (line in Coconut source)
            if (not TYPE_CHECKING or _coconut.isinstance(_coconut_case_match_to_5, _Line)):  #795 (line in Coconut source)
                _coconut_match_temp_67 = _coconut_case_match_to_5 if _coconut_type(_coconut_case_match_to_5) is _Line and _coconut.len(_coconut_case_match_to_5) == 0 else _coconut_match_data_fields(_coconut_case_match_to_5, _Line, '_Line', 0)  #795 (line in Coconut source)
                if _coconut_match_temp_67 is not None:  #795 (line in Coconut source)
                    _coconut_case_match_check_5 = True  #795 (line in Coconut source)
        if _coconut_case_match_check_5 is True:  #795 (line in Coconut source)
            return True  #796 (line in Coconut source)
    if _coconut_case_match_check_5 is False:  #797 (line in Coconut source)
        if TYPE_CHECKING:  #797 (line in Coconut source)
            _coconut_case_match_to_5 = _coconut_case_match_to_5_orig  #797 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_5, _Fail):  #797 (line in Coconut source)
            _coconut_match_temp_68 = _coconut_case_match_to_5 if _coconut_type(_coconut_case_match_to_5) is _Fail and _coconut.len(_coconut_case_match_to_5) == 0 else _coconut_match_data_fields(_coconut_case_match_to_5, _Fail, '_Fail', 0)  #797 (line in Coconut source)
            if _coconut_match_temp_68 is not None:  #797 (line in Coconut source)
                _coconut_case_match_check_5 = True  #797 (line in Coconut source)
        if _coconut_case_match_check_5 is True:  #797 (line in Coconut source)
            return _coconut_tail_call_of(_fits)(page, limit, min_nesting, others)  #798 (line in Coconut source)
    if _coconut_case_match_check_5 is False:  #799 (line in Coconut source)
        if TYPE_CHECKING:  #799 (line in Coconut source)
            _coconut_case_match_to_5 = _coconut_case_match_to_5_orig  #799 (line in Coconut source)
            _coconut_match_set_name_left = _coconut.unmatched  #799 (line in Coconut source)
            _coconut_match_set_name_right = _coconut.unmatched  #799 (line in Coconut source)
            left = _coconut.unmatched  #799 (line in Coconut source)
            right = _coconut.unmatched  #799 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_5, _Cat):  #799 (line in Coconut source)
            _coconut_match_temp_69 = _coconut_case_match_to_5 if _coconut_type(_coconut_case_match_to_5) is _Cat and _coconut.len(_coconut_case_match_to_5) == 2 else _coconut_match_data_fields(_coconut_case_match_to_5, _Cat, '_Cat', 2)  #799 (line in Coconut source)
            if _coconut_match_temp_69 is not None:  #799 (line in Coconut source)
                _coconut_match_set_name_left = _coconut_match_temp_69[0]  #799 (line in Coconut source)
                _coconut_match_set_name_right = _coconut_match_temp_69[1]  #799 (line in Coconut source)
                _coconut_case_match_check_5 = True  #799 (line in Coconut source)
        if _coconut_case_match_check_5:  #799 (line in Coconut source)
            left = _coconut_match_set_name_left  #799 (line in Coconut source)
            right = _coconut_match_set_name_right  #799 (line in Coconut source)
        if _coconut_case_match_check_5 is True:  #799 (line in Coconut source)
            return _coconut_tail_call_of(_fits)(  #800 (line in Coconut source)
                page,  #801 (line in Coconut source)
                limit,  #802 (line in Coconut source)
                min_nesting,  #803 (line in Coconut source)
                ((cc, _push(item, left, _push(item, right, rest))), others))  #804 (line in Coconut source)
    if _coconut_case_match_check_5 is False:  #806 (line in Coconut source)
        if TYPE_CHECKING:  #806 (line in Coconut source)
            _coconut_case_match_to_5 = _coconut_case_match_to_5_orig  #806 (line in Coconut source)
            assert not _coconut.isinstance(doc, (_Text, _Line, _Fail, _Cat))  #806 (line in Coconut source)
            _coconut_match_set_name_j = _coconut.unmatched  #806 (line in Coconut source)
            j = _coconut.unmatched  #806 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_5, _Nest):  #806 (line in Coconut source)
            _coconut_match_temp_70 = _coconut_case_match_to_5 if _coconut_type(_coconut_case_match_to_5) is _Nest and _coconut.len(_coconut_case_match_to_5) == 2 else _coconut_match_data_fields(_coconut_case_match_to_5, _Nest, '_Nest', 2)  #806 (line in Coconut source)
            if _coconut_match_temp_70 is not None:  #806 (line in Coconut source)
                _coconut_match_set_name_j = _coconut_match_temp_70[0]  #806 (line in Coconut source)
                _coconut_case_match_check_5 = True  #806 (line in Coconut source)
        if _coconut_case_match_check_5:  #806 (line in Coconut source)
            j = _coconut_match_set_name_j  #806 (line in Coconut source)
        if _coconut_case_match_check_5 is True:  #806 (line in Coconut source)
            if TYPE_CHECKING:  #806 (line in Coconut source)
                assert _coconut.isinstance(doc, _Nest)  #806 (line in Coconut source)
            return _coconut_tail_call_of(_fits)(  #807 (line in Coconut source)
                page,  #808 (line in Coconut source)
                limit,  #809 (line in Coconut source)
                min_nesting,  #810 (line in Coconut source)
                ((cc, (item._replace(indent=i + j, doc=next_doc), rest)), others))  #811 (line in Coconut source)
    if _coconut_case_match_check_5 is False:  #813 (line in Coconut source)
        if TYPE_CHECKING:  #813 (line in Coconut source)
            _coconut_case_match_to_5 = _coconut_case_match_to_5_orig  #813 (line in Coconut source)
            assert not _coconut.isinstance(doc, _Nest)  #813 (line in Coconut source)
            _coconut_match_set_name_x = _coconut.unmatched  #813 (line in Coconut source)
            _coconut_match_set_name_y = _coconut.unmatched  #813 (line in Coconut source)
            x = _coconut.unmatched  #813 (line in Coconut source)
            y = _coconut.unmatched  #813 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_5, _Union):  #813 (line in Coconut source)
            _coconut_match_temp_71 = _coconut_case_match_to_5 if _coconut_type(_coconut_case_match_to_5) is _Union and _coconut.len(_coconut_case_match_to_5) == 2 else _coconut_match_data_fields(_coconut_case_match_to_5, _Union, '_Union', 2)  #813 (line in Coconut source)
            if _coconut_match_temp_71 is not None:  #813 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_71[0]  #813 (line in Coconut source)
                _coconut_match_set_name_y = _coconut_match_temp_71[1]  #813 (line in Coconut source)
                _coconut_case_match_check_5 = True  #813 (line in Coconut source)
        if _coconut_case_match_check_5:  #813 (line in Coconut source)
            x = _coconut_match_set_name_x  #813 (line in Coconut source)
            y = _coconut_match_set_name_y  #813 (line in Coconut source)
        if _coconut_case_match_check_5 is True:  #813 (line in Coconut source)
            if TYPE_CHECKING:  #813 (line in Coconut source)
                assert _coconut.isinstance(doc, _Union)  #813 (line in Coconut source)
            return _coconut_tail_call_of(_fits)(  #814 (line in Coconut source)
                page,  #815 (line in Coconut source)
                limit,  #816 (line in Coconut source)
                min_nesting, (  #817 (line in Coconut source)
                    (cc, (item._replace(flat=True, doc=x), rest)),  #819 (line in Coconut source)
                    others if flat else ((cc, _push(item, y, rest)), others)))  #820 (line in Coconut source)
    if _coconut_case_match_check_5 is False:  #823 (line in Coconut source)
        if TYPE_CHECKING:  #823 (line in Coconut source)
            _coconut_case_match_to_5 = _coconut_case_match_to_5_orig  #823 (line in Coconut source)
        _coconut_case_match_check_5 = True  #823 (line in Coconut source)
        if _coconut_case_match_check_5 and not (next_doc is not None):  #823 (line in Coconut source)
            _coconut_case_match_check_5 = False  #823 (line in Coconut source)

        if _coconut_case_match_check_5 is True:  #823 (line in Coconut source)
            if TYPE_CHECKING:  #823 (line in Coconut source)
                assert next_doc is not None  #823 (line in Coconut source)
            return _coconut_tail_call_of(_fits)(  #824 (line in Coconut source)
                page, limit, min_nesting, ((cc, _push(item, next_doc, rest)), others))  #825 (line in Coconut source)
    if _coconut_case_match_check_5 is False:  #827 (line in Coconut source)
        return _coconut_tail_call_of(_fits)(page, limit, min_nesting, ((cc, rest), others))  #828 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_fits_item)  #776 (line in Coconut source)


def _fix_trailing(out: T.Any) -> SimpleDocStream:  #831 (line in Coconut source)
    # out as a tuple in order, dropping the indentation of empty lines
    _coconut_where_elems_0 = ((tuple)([_coconut_obj[0] for _coconut_obj in (takewhile)(bool, (iterate)(_coconut.operator.itemgetter((1)), out))]))[::-1]  #839 (line in Coconut source)


    return tuple(  #833 (line in Coconut source)
        (SLine(0) if (_coconut.isinstance)(x, SLine) and (  #834 (line in Coconut source)
            after is None or (_coconut.isinstance)(after, SLine)  #835 (line in Coconut source)
        ) else x  #836 (line in Coconut source)
        for x, after in zip(_coconut_where_elems_0, _coconut_where_elems_0[1:] + (None,))))  #837 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_fix_trailing)  #831 (line in Coconut source)


@_coconut_tco  #842 (line in Coconut source)
def layoutPretty(options: LayoutOptions, doc: T.Any) -> SimpleDocStream:  #842 (line in Coconut source)
    """
    layoutPretty :: LayoutOptions -> Doc ann -> SimpleDocStream ann
    -- a group goes on one line if it, and the rest of the line after it,
    --  fits in the page width (and the ribbon: lineLength * ribbonFraction
    --  non-indentation characters)
    """  #848 (line in Coconut source)
    return _coconut_tail_call_of(_layout)(_Page(options.layoutPageWidth, False), _doc(doc))  #849 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(layoutPretty)  #842 (line in Coconut source)


@_coconut_tco  #852 (line in Coconut source)
def layoutSmart(options: LayoutOptions, doc: T.Any) -> SimpleDocStream:  #852 (line in Coconut source)
    """
    layoutSmart :: LayoutOptions -> Doc ann -> SimpleDocStream ann
    -- layoutPretty, but a group only goes on one line if the lines after it
    --  that are indented further than it also fit, which breaks earlier
    --  rather than overflowing later
    """  #858 (line in Coconut source)
    return _coconut_tail_call_of(_layout)(_Page(options.layoutPageWidth, True), _doc(doc))  #859 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(layoutSmart)  #852 (line in Coconut source)


@_coconut_tco  #862 (line in Coconut source)
def layoutCompact(doc: T.Any) -> SimpleDocStream:  #862 (line in Coconut source)
    """
    layoutCompact :: Doc ann -> SimpleDocStream ann
    -- every group broken and no indentation: fast, for output read by programs
    """  #866 (line in Coconut source)
    return _coconut_tail_call_of(_layout)(None, _doc(doc))  #867 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(layoutCompact)  #862 (line in Coconut source)


def _annotation_kept(kept: T.Any, elem: SimpleDoc) -> T.Any:  #870 (line in Coconut source)
    """For alterAnnotationsS: whether each annotation that's open is kept (innermost first, as a cons list)."""  #871 (line in Coconut source)
    _coconut_case_match_to_6 = elem  #872 (line in Coconut source)
    _coconut_case_match_check_6 = False  # type: _coconut.bool  #873 (line in Coconut source)
    if TYPE_CHECKING:  #873 (line in Coconut source)
        _coconut_case_match_to_6_orig = _coconut_case_match_to_6  #873 (line in Coconut source)
        _coconut_match_set_name_ann = _coconut.unmatched  #873 (line in Coconut source)
        ann = _coconut.unmatched  #873 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_6, SAnnPush):  #873 (line in Coconut source)
        _coconut_match_temp_72 = _coconut_case_match_to_6 if _coconut_type(_coconut_case_match_to_6) is SAnnPush and _coconut.len(_coconut_case_match_to_6) == 1 else _coconut_match_data_fields(_coconut_case_match_to_6, SAnnPush, 'SAnnPush', 1)  #873 (line in Coconut source)
        if _coconut_match_temp_72 is not None:  #873 (line in Coconut source)
            _coconut_match_set_name_ann = _coconut_match_temp_72[0]  #873 (line in Coconut source)
            _coconut_case_match_check_6 = True  #873 (line in Coconut source)
    if _coconut_case_match_check_6:  #873 (line in Coconut source)
        ann = _coconut_match_set_name_ann  #873 (line in Coconut source)
    if _coconut_case_match_check_6 is True:  #873 (line in Coconut source)
        return (bool(ann), kept)  #873 (line in Coconut source)
    if _coconut_case_match_check_6 is False:  #874 (line in Coconut source)
        if TYPE_CHECKING:  #874 (line in Coconut source)
            _coconut_case_match_to_6 = _coconut_case_match_to_6_orig  #874 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_6, SAnnPop):  #874 (line in Coconut source)
            _coconut_match_temp_73 = _coconut_case_match_to_6 if _coconut_type(_coconut_case_match_to_6) is SAnnPop and _coconut.len(_coconut_case_match_to_6) == 0 else _coconut_match_data_fields(_coconut_case_match_to_6, SAnnPop, 'SAnnPop', 0)  #874 (line in Coconut source)
            if _coconut_match_temp_73 is not None:  #874 (line in Coconut source)
                _coconut_case_match_check_6 = True  #874 (line in Coconut source)
        if _coconut_case_match_check_6 is True:  #874 (line in Coconut source)
            return kept[1]  #874 (line in Coconut source)
    return kept  #875 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_annotation_kept)  #870 (line in Coconut source)


def alterAnnotationsS(  #878 (line in Coconut source)
    func: _coconut.typing.Callable[[T.Any], Maybe[T.Any]],  #879 (line in Coconut source)
    stream: SimpleDocStream  #880 (line in Coconut source)
    ) -> SimpleDocStream:  #881 (line in Coconut source)
    """
    alterAnnotationsS :: (ann -> Maybe ann') -> SimpleDocStream ann -> SimpleDocStream ann'
    """  #884 (line in Coconut source)
    _coconut_where_altered_0 = [  #894 (line in Coconut source)
        SAnnPush(func(elem.ann)) if (_coconut.isinstance)(elem, SAnnPush) else elem  #895 (line in Coconut source)
        for elem in stream]  #896 (line in Coconut source)


    return tuple(  #885 (line in Coconut source)
        (SAnnPush(elem.ann.x) if (_coconut.isinstance)(elem, SAnnPush) else elem  #886 (line in Coconut source)
        for elem, kept in zip(_coconut_where_altered_0, scan(_annotation_kept, _coconut_where_altered_0, ()))  #887 (line in Coconut source)
        if (  #888 (line in Coconut source)
            kept[0]  #889 (line in Coconut source)
            if (_coconut.isinstance)(elem, SAnnPop)  #890 (line in Coconut source)
            else not (_coconut.isinstance)(elem, SAnnPush) or bool(elem.ann))))  #891 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(alterAnnotationsS)  #878 (line in Coconut source)


@_coconut_tco  #900 (line in Coconut source)
def reAnnotateS(func: _coconut.typing.Callable[[T.Any], T.Any], stream: SimpleDocStream) -> SimpleDocStream:  #900 (line in Coconut source)
    """
    reAnnotateS :: (ann -> ann') -> SimpleDocStream ann -> SimpleDocStream ann'
    """  #903 (line in Coconut source)
    return _coconut_tail_call_of(alterAnnotationsS)(_coconut_base_compose(func, (Just, 0, False)), stream)  #904 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(reAnnotateS)  #900 (line in Coconut source)


@_coconut_tco  #907 (line in Coconut source)
def unAnnotateS(stream: SimpleDocStream) -> SimpleDocStream:  #907 (line in Coconut source)
    """
    unAnnotateS :: SimpleDocStream ann -> SimpleDocStream xxx
    """  #910 (line in Coconut source)
    return _coconut_tail_call_of(alterAnnotationsS)(const(nothing), stream)  #911 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(unAnnotateS)  #907 (line in Coconut source)


def removeTrailingWhitespace(stream: SimpleDocStream) -> SimpleDocStream:  #914 (line in Coconut source)
    """
    removeTrailingWhitespace :: SimpleDocStream ann -> SimpleDocStream ann
    -- except inside of annotations
    """  #918 (line in Coconut source)
    _coconut_where_kept_0, _coconut_where___0, _coconut_where___0 = reduce(_trim, reversed(stream), ((), True, 0))  #920 (line in Coconut source)
    _coconut_where_out_0 = (  #921 (line in Coconut source)
        (tuple)(  #926 (line in Coconut source)
        [_coconut_obj[0] for _coconut_obj in  #925 (line in Coconut source)
        (takewhile)(bool,  #924 (line in Coconut source)
        (iterate)(_coconut.operator.itemgetter((1)), _coconut_where_kept_0))]))  #923 (line in Coconut source)


    return _coconut_where_out_0  #919 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(removeTrailingWhitespace)  #914 (line in Coconut source)


def _trim(state: (_coconut.typing.Tuple[T.Any, bool, int]), elem: SimpleDoc) -> (_coconut.typing.Tuple[T.Any, bool, int]):  #930 (line in Coconut source)
    """
    Goes back through a stream, with what's kept of the rest of it (as a cons
    list), whether nothing but whitespace is left on the line, and how many
    annotations are open.
    """  #935 (line in Coconut source)
    rest, at_end, depth = state  #936 (line in Coconut source)
    _coconut_case_match_to_7 = elem  #937 (line in Coconut source)
    _coconut_case_match_check_7 = False  # type: _coconut.bool  #938 (line in Coconut source)
    if TYPE_CHECKING:  #938 (line in Coconut source)
        _coconut_case_match_to_7_orig = _coconut_case_match_to_7  #938 (line in Coconut source)
        _coconut_match_set_name_text = _coconut.unmatched  #938 (line in Coconut source)
        text = _coconut.unmatched  #938 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_7, SText):  #938 (line in Coconut source)
        _coconut_match_temp_74 = _coconut_case_match_to_7 if _coconut_type(_coconut_case_match_to_7) is SText and _coconut.len(_coconut_case_match_to_7) == 1 else _coconut_match_data_fields(_coconut_case_match_to_7, SText, 'SText', 1)  #938 (line in Coconut source)
        if _coconut_match_temp_74 is not None:  #938 (line in Coconut source)
            _coconut_match_set_name_text = _coconut_match_temp_74[0]  #938 (line in Coconut source)
            _coconut_case_match_check_7 = True  #938 (line in Coconut source)
    if _coconut_case_match_check_7:  #938 (line in Coconut source)
        text = _coconut_match_set_name_text  #938 (line in Coconut source)
    if _coconut_case_match_check_7 and not (at_end and depth == 0):  #938 (line in Coconut source)
        _coconut_case_match_check_7 = False  #938 (line in Coconut source)

    if _coconut_case_match_check_7 is True:  #938 (line in Coconut source)
        if TYPE_CHECKING:  #938 (line in Coconut source)
            assert at_end and depth == 0  #938 (line in Coconut source)
        trimmed = text.rstrip(" ")  #939 (line in Coconut source)
        return (  #940 (line in Coconut source)
            ((SText(trimmed), rest), False, depth)  #941 (line in Coconut source)
            if trimmed  #942 (line in Coconut source)
            else (rest, True, depth))  #943 (line in Coconut source)
    if _coconut_case_match_check_7 is False:  #945 (line in Coconut source)
        if TYPE_CHECKING:  #945 (line in Coconut source)
            _coconut_case_match_to_7 = _coconut_case_match_to_7_orig  #945 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_7, SText):  #945 (line in Coconut source)
            _coconut_match_temp_75 = _coconut_case_match_to_7 if _coconut_type(_coconut_case_match_to_7) is SText and _coconut.len(_coconut_case_match_to_7) == 1 else _coconut_match_data_fields(_coconut_case_match_to_7, SText, 'SText', 1)  #945 (line in Coconut source)
            if _coconut_match_temp_75 is not None:  #945 (line in Coconut source)
                _coconut_case_match_check_7 = True  #945 (line in Coconut source)
        if _coconut_case_match_check_7 is True:  #945 (line in Coconut source)
            if TYPE_CHECKING:  #945 (line in Coconut source)
                assert _coconut.isinstance(elem, SText)  #945 (line in Coconut source)
            return ((elem, rest), False, depth)  #946 (line in Coconut source)
    if _coconut_case_match_check_7 is False:  #947 (line in Coconut source)
        if TYPE_CHECKING:  #947 (line in Coconut source)
            _coconut_case_match_to_7 = _coconut_case_match_to_7_orig  #947 (line in Coconut source)
            assert not _coconut.isinstance(elem, SText)  #947 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_7, SLine):  #947 (line in Coconut source)
            _coconut_match_temp_76 = _coconut_case_match_to_7 if _coconut_type(_coconut_case_match_to_7) is SLine and _coconut.len(_coconut_case_match_to_7) == 1 else _coconut_match_data_fields(_coconut_case_match_to_7, SLine, 'SLine', 1)  #947 (line in Coconut source)
            if _coconut_match_temp_76 is not None:  #947 (line in Coconut source)
                _coconut_case_match_check_7 = True  #947 (line in Coconut source)
        if _coconut_case_match_check_7 is True:  #947 (line in Coconut source)
            if TYPE_CHECKING:  #947 (line in Coconut source)
                assert _coconut.isinstance(elem, SLine)  #947 (line in Coconut source)
            return ((SLine(0) if at_end and depth == 0 else elem, rest), True, depth)  #948 (line in Coconut source)
    if _coconut_case_match_check_7 is False:  #949 (line in Coconut source)
        if TYPE_CHECKING:  #949 (line in Coconut source)
            _coconut_case_match_to_7 = _coconut_case_match_to_7_orig  #949 (line in Coconut source)
            assert not _coconut.isinstance(elem, SLine)  #949 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_7, SAnnPop):  #949 (line in Coconut source)
            _coconut_match_temp_77 = _coconut_case_match_to_7 if _coconut_type(_coconut_case_match_to_7) is SAnnPop and _coconut.len(_coconut_case_match_to_7) == 0 else _coconut_match_data_fields(_coconut_case_match_to_7, SAnnPop, 'SAnnPop', 0)  #949 (line in Coconut source)
            if _coconut_match_temp_77 is not None:  #949 (line in Coconut source)
                _coconut_case_match_check_7 = True  #949 (line in Coconut source)
        if _coconut_case_match_check_7 is True:  #949 (line in Coconut source)
            if TYPE_CHECKING:  #949 (line in Coconut source)
                assert _coconut.isinstance(elem, SAnnPop)  #949 (line in Coconut source)
            return ((elem, rest), at_end, depth + 1)  #950 (line in Coconut source)
    if _coconut_case_match_check_7 is False:  #951 (line in Coconut source)
        if TYPE_CHECKING:  #951 (line in Coconut source)
            _coconut_case_match_to_7 = _coconut_case_match_to_7_orig  #951 (line in Coconut source)
            assert not _coconut.isinstance(elem, SAnnPop)  #951 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_7, SAnnPush):  #951 (line in Coconut source)
            _coconut_match_temp_78 = _coconut_case_match_to_7 if _coconut_type(_coconut_case_match_to_7) is SAnnPush and _coconut.len(_coconut_case_match_to_7) == 1 else _coconut_match_data_fields(_coconut_case_match_to_7, SAnnPush, 'SAnnPush', 1)  #951 (line in Coconut source)
            if _coconut_match_temp_78 is not None:  #951 (line in Coconut source)
                _coconut_case_match_check_7 = True  #951 (line in Coconut source)
        if _coconut_case_match_check_7 is True:  #951 (line in Coconut source)
            if TYPE_CHECKING:  #951 (line in Coconut source)
                assert _coconut.isinstance(elem, SAnnPush)  #951 (line in Coconut source)
            return ((elem, rest), False, depth - 1)  #952 (line in Coconut source)


    if _coconut_case_match_check_7 is False:  #937 (line in Coconut source)
        if TYPE_CHECKING:  #937 (line in Coconut source)
            _coconut_case_match_to_7 = _coconut_case_match_to_7_orig  #937 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_7, SText) or _coconut.isinstance(_coconut_case_match_to_7, SLine) or _coconut.isinstance(_coconut_case_match_to_7, SAnnPop) or _coconut.isinstance(_coconut_case_match_to_7, SAnnPush):  #937 (line in Coconut source)
                _coconut.match_already_handled()  #937 (line in Coconut source)
            else:  #937 (line in Coconut source)
                _coconut.match_must_be_total(_coconut_case_match_to_7)  #937 (line in Coconut source)
                _coconut.match_unhandled(_coconut_case_match_to_7)  #937 (line in Coconut source)
            assert not _coconut.isinstance(elem, SAnnPush)  #937 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_trim)  #930 (line in Coconut source)


def _render(x: SimpleDoc) -> str:  #955 (line in Coconut source)
    _coconut_case_match_to_8 = x  #956 (line in Coconut source)
    _coconut_case_match_check_8 = False  # type: _coconut.bool  #957 (line in Coconut source)
    if TYPE_CHECKING:  #957 (line in Coconut source)
        _coconut_case_match_to_8_orig = _coconut_case_match_to_8  #957 (line in Coconut source)
        _coconut_match_set_name_t = _coconut.unmatched  #957 (line in Coconut source)
        t = _coconut.unmatched  #957 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_8, SText):  #957 (line in Coconut source)
        _coconut_match_temp_79 = _coconut_case_match_to_8 if _coconut_type(_coconut_case_match_to_8) is SText and _coconut.len(_coconut_case_match_to_8) == 1 else _coconut_match_data_fields(_coconut_case_match_to_8, SText, 'SText', 1)  #957 (line in Coconut source)
        if _coconut_match_temp_79 is not None:  #957 (line in Coconut source)
            _coconut_match_set_name_t = _coconut_match_temp_79[0]  #957 (line in Coconut source)
            _coconut_case_match_check_8 = True  #957 (line in Coconut source)
    if _coconut_case_match_check_8:  #957 (line in Coconut source)
        t = _coconut_match_set_name_t  #957 (line in Coconut source)
    if _coconut_case_match_check_8 is True:  #957 (line in Coconut source)
        return t  #958 (line in Coconut source)
    if _coconut_case_match_check_8 is False:  #959 (line in Coconut source)
        if TYPE_CHECKING:  #959 (line in Coconut source)
            _coconut_case_match_to_8 = _coconut_case_match_to_8_orig  #959 (line in Coconut source)
            _coconut_match_set_name_i = _coconut.unmatched  #959 (line in Coconut source)
            i = _coconut.unmatched  #959 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_8, SLine):  #959 (line in Coconut source)
            _coconut_match_temp_80 = _coconut_case_match_to_8 if _coconut_type(_coconut_case_match_to_8) is SLine and _coconut.len(_coconut_case_match_to_8) == 1 else _coconut_match_data_fields(_coconut_case_match_to_8, SLine, 'SLine', 1)  #959 (line in Coconut source)
            if _coconut_match_temp_80 is not None:  #959 (line in Coconut source)
                _coconut_match_set_name_i = _coconut_match_temp_80[0]  #959 (line in Coconut source)
                _coconut_case_match_check_8 = True  #959 (line in Coconut source)
        if _coconut_case_match_check_8:  #959 (line in Coconut source)
            i = _coconut_match_set_name_i  #959 (line in Coconut source)
        if _coconut_case_match_check_8 is True:  #959 (line in Coconut source)
            return "\n" + " " * i  #960 (line in Coconut source)
    if _coconut_case_match_check_8 is False:  #961 (line in Coconut source)
        return ""  #962 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_render)  #955 (line in Coconut source)


def renderString(stream: SimpleDocStream) -> str:  #965 (line in Coconut source)
    """
    renderString :: SimpleDocStream ann -> String
    -- (Prettyprinter.Render.String) annotations are dropped
    """  #969 (line in Coconut source)
    return (  #970 (line in Coconut source)
        "".join(  #973 (line in Coconut source)
        (map)(_render, stream)))  #972 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(renderString)  #965 (line in Coconut source)


renderStrict = renderString  #977 (line in Coconut source)


@_coconut_tco  #980 (line in Coconut source)
def putDoc(doc: T.Any) -> IO[Unit]:  #980 (line in Coconut source)
    """
    putDoc :: Doc AnsiStyle -> IO ()
    -- (Prettyprinter.Util) print doc with the default options
    """  #984 (line in Coconut source)
    return _coconut_tail_call_of(putStr)(str(_doc(doc)))  #985 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(putDoc)  #980 (line in Coconut source)


__all__ = [  #988 (line in Coconut source)
    "Doc",  #989 (line in Coconut source)
    "pretty",  #990 (line in Coconut source)
    "viaShow",  #991 (line in Coconut source)
    "unsafeViaShow",  #992 (line in Coconut source)
    "emptyDoc",  #993 (line in Coconut source)
    "hardline",  #994 (line in Coconut source)
    "line",  #995 (line in Coconut source)
    "line_",  #996 (line in Coconut source)
    "softline",  #997 (line in Coconut source)
    "softline_",  #998 (line in Coconut source)
    "group",  #999 (line in Coconut source)
    "flatAlt",  #1000 (line in Coconut source)
    "nest",  #1001 (line in Coconut source)
    "column",  #1002 (line in Coconut source)
    "nesting",  #1003 (line in Coconut source)
    "pageWidth",  #1004 (line in Coconut source)
    "align",  #1005 (line in Coconut source)
    "hang",  #1006 (line in Coconut source)
    "indent",  #1007 (line in Coconut source)
    "spaces",  #1008 (line in Coconut source)
    "width",  #1009 (line in Coconut source)
    "fill",  #1010 (line in Coconut source)
    "fillBreak", "_coconut_op_U3c_U2b_U3e",  #1011 (line in Coconut source)
    "concatWith",  #1013 (line in Coconut source)
    "hsep",  #1014 (line in Coconut source)
    "vsep",  #1015 (line in Coconut source)
    "fillSep",  #1016 (line in Coconut source)
    "sep",  #1017 (line in Coconut source)
    "hcat",  #1018 (line in Coconut source)
    "vcat",  #1019 (line in Coconut source)
    "fillCat",  #1020 (line in Coconut source)
    "cat",  #1021 (line in Coconut source)
    "punctuate",  #1022 (line in Coconut source)
    "enclose",  #1023 (line in Coconut source)
    "surround",  #1024 (line in Coconut source)
    "encloseSep",  #1025 (line in Coconut source)
    "list",  #1026 (line in Coconut source)
    "tupled",  #1027 (line in Coconut source)
    "plural",  #1028 (line in Coconut source)
    "squotes",  #1029 (line in Coconut source)
    "dquotes",  #1030 (line in Coconut source)
    "parens",  #1031 (line in Coconut source)
    "angles",  #1032 (line in Coconut source)
    "brackets",  #1033 (line in Coconut source)
    "braces",  #1034 (line in Coconut source)
    "lparen",  #1035 (line in Coconut source)
    "rparen",  #1036 (line in Coconut source)
    "langle",  #1037 (line in Coconut source)
    "rangle",  #1038 (line in Coconut source)
    "lbracket",  #1039 (line in Coconut source)
    "rbracket",  #1040 (line in Coconut source)
    "lbrace",  #1041 (line in Coconut source)
    "rbrace",  #1042 (line in Coconut source)
    "squote",  #1043 (line in Coconut source)
    "dquote",  #1044 (line in Coconut source)
    "semi",  #1045 (line in Coconut source)
    "colon",  #1046 (line in Coconut source)
    "comma",  #1047 (line in Coconut source)
    "space",  #1048 (line in Coconut source)
    "dot",  #1049 (line in Coconut source)
    "slash",  #1050 (line in Coconut source)
    "backslash",  #1051 (line in Coconut source)
    "equals",  #1052 (line in Coconut source)
    "pipe",  #1053 (line in Coconut source)
    "annotate",  #1054 (line in Coconut source)
    "alterAnnotations",  #1055 (line in Coconut source)
    "unAnnotate",  #1056 (line in Coconut source)
    "reAnnotate",  #1057 (line in Coconut source)
    "PageWidth",  #1058 (line in Coconut source)
    "AvailablePerLine",  #1059 (line in Coconut source)
    "Unbounded",  #1060 (line in Coconut source)
    "LayoutOptions",  #1061 (line in Coconut source)
    "defaultLayoutOptions",  #1062 (line in Coconut source)
    "SimpleDoc",  #1063 (line in Coconut source)
    "SimpleDocStream",  #1064 (line in Coconut source)
    "SText",  #1065 (line in Coconut source)
    "SLine",  #1066 (line in Coconut source)
    "SAnnPush",  #1067 (line in Coconut source)
    "SAnnPop",  #1068 (line in Coconut source)
    "layoutPretty",  #1069 (line in Coconut source)
    "layoutSmart",  #1070 (line in Coconut source)
    "layoutCompact",  #1071 (line in Coconut source)
    "renderString",  #1072 (line in Coconut source)
    "renderStrict",  #1073 (line in Coconut source)
    "putDoc",  #1074 (line in Coconut source)
    "alterAnnotationsS",  #1075 (line in Coconut source)
    "reAnnotateS",  #1076 (line in Coconut source)
    "unAnnotateS",  #1077 (line in Coconut source)
    "removeTrailingWhitespace",  #1078 (line in Coconut source)
    "FusionDepth",  #1079 (line in Coconut source)
    "Shallow",  #1080 (line in Coconut source)
    "Deep",  #1081 (line in Coconut source)
    "fuse"]  #1082 (line in Coconut source)
