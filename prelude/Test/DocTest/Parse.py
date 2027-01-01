#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xa09a6d5e

# Compiled with Coconut version 3.4.0-post_dev141
# This file was compiled from ../../../prelude-source/Test/DocTest/Parse.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Test.DocTest.Parse: the examples and properties in a module's documentation (doctest's
Extract, Location, and Parse modules).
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



import ast as _ast  #6 (line in Coconut source)
import re  #7 (line in Coconut source)
if TYPE_CHECKING:  #8 (line in Coconut source)
    import typing as T  #8 (line in Coconut source)
else:  #8 (line in Coconut source)
    try:  #8 (line in Coconut source)
        T = _coconut.typing  #8 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #8 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #8 (line in Coconut source)

from prelude.base.types import Just  #10 (line in Coconut source)
from prelude.base.types import Maybe  #10 (line in Coconut source)
from prelude.base.types import nothing  #10 (line in Coconut source)

# Where things are:


class Location(_coconut.NamedTuple("Location", [("file", 'str'), ("line", 'int')])):  #15 (line in Coconut source)
    """
    data Location = Location FilePath Line
    """  #18 (line in Coconut source)
    __slots__ = ()  #15 (line in Coconut source)
    _coconut_is_data = True  #15 (line in Coconut source)
    __match_args__ = ('file', 'line')  #15 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #15 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #15 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #15 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #15 (line in Coconut source)
    def __eq__(self, other):  #15 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #15 (line in Coconut source)
    def __hash__(self):  #15 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #15 (line in Coconut source)
    if not TYPE_CHECKING:  #15 (line in Coconut source)
        file: str  #15 (line in Coconut source)
        line: int  #15 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #15 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #15 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #15 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #15 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #15 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (file, line,) = _coconut.data_field_getters(2)  #15 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #15 (line in Coconut source)

    def __show__(self) -> str:  #19 (line in Coconut source)
        return f"{self.file}:{self.line}"  #19 (line in Coconut source)

    @_coconut_tco  #20 (line in Coconut source)
    def __str__(self) -> str:  #20 (line in Coconut source)
        return _coconut_tail_call_of(self.__show__)()  #20 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('file', 'line'))  #20 (line in Coconut source)

_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #23 (line in Coconut source)
_coconut_typevar_B_0 = _coconut.typing.TypeVar("_coconut_typevar_B_0", infer_variance=True)  #29 (line in Coconut source)
if TYPE_CHECKING:  #23 (line in Coconut source)
    class _coconut_data_fields_Located(_coconut.typing.Tuple['Location', '_coconut_typevar_A_0'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_0]):  #23 (line in Coconut source)
        __match_args__ = ('location', 'unLoc')  #23 (line in Coconut source)
        def __new__(cls, location: 'Location', unLoc: '_coconut_typevar_A_0'):  #23 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #23 (line in Coconut source)
        @_coconut.property  #23 (line in Coconut source)
        def location(self) -> 'Location':  #23 (line in Coconut source)
            raise _coconut.NotImplementedError()  #23 (line in Coconut source)
        @_coconut.property  #23 (line in Coconut source)
        def unLoc(self) -> '_coconut_typevar_A_0':  #23 (line in Coconut source)
            raise _coconut.NotImplementedError()  #23 (line in Coconut source)
else:  #23 (line in Coconut source)
    class _coconut_data_fields_Located(_coconut.NamedTuple("Located", [("location", 'Location'), ("unLoc", '_coconut_typevar_A_0')]), _coconut.typing.Generic[_coconut_typevar_A_0]):  #23 (line in Coconut source)
        __slots__ = ()  #23 (line in Coconut source)
class Located(_coconut_data_fields_Located[_coconut_typevar_A_0], _coconut.typing.Generic[_coconut_typevar_A_0]):  #23 (line in Coconut source)
    """
    data Located a = Located Location a
    -- a thing and where it is
    """  #27 (line in Coconut source)

    __slots__ = ()  #23 (line in Coconut source)
    _coconut_is_data = True  #23 (line in Coconut source)
    __match_args__ = ('location', 'unLoc')  #23 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #23 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #23 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #23 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #23 (line in Coconut source)
    def __eq__(self, other):  #23 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #23 (line in Coconut source)
    def __hash__(self):  #23 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #23 (line in Coconut source)
    if not TYPE_CHECKING:  #23 (line in Coconut source)
        location: Location  #23 (line in Coconut source)
        unLoc: _coconut_typevar_A_0  #23 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #23 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #23 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #23 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #23 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #23 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #23 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (location, unLoc,) = _coconut.data_field_getters(2)  #23 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #23 (line in Coconut source)

    def __fmap__(  #29 (line in Coconut source)
        self, func: _coconut.typing.Callable[[_coconut_typevar_A_0], _coconut_typevar_B_0]) -> Located[_coconut_typevar_B_0]:  #30 (line in Coconut source)
        return Located(  #29 (line in Coconut source)
            self.location, func(self.unLoc))  #30 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('location', 'unLoc'))  #29 (line in Coconut source)

def _located_lines(text: Located[str]) -> T.List[Located[str]]:  #34 (line in Coconut source)
    """The lines of a text, each with where it is."""  #35 (line in Coconut source)
    return [  #36 (line in Coconut source)
        Located(Location(text.location.file, line), content)  #37 (line in Coconut source)
        for line, content in enumerate(text.unLoc.split("\n"), text.location.line)]  #38 (line in Coconut source)


# What to run:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_located_lines)  #34 (line in Coconut source)


class _coconut_union_LineChunk(_coconut.union_base):  #45 (line in Coconut source)
    """
    data LineChunk = LineChunk String | WildCardChunk
    -- a part of an expected line, or ..., which stands for anything
    """  #49 (line in Coconut source)
    __slots__ = ()  #45 (line in Coconut source)
    if TYPE_CHECKING:  #45 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[PlainChunk], _coconut.typing.Type[WildCardChunk]], ...]]'  #45 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_LineChunk]]'  #45 (line in Coconut source)
    else:  #45 (line in Coconut source)
        _coconut_union_variants = ('PlainChunk', 'WildCardChunk')  #45 (line in Coconut source)
if not TYPE_CHECKING: _coconut_union_LineChunk = _coconut.class_named(_coconut_py_str('LineChunk'))(_coconut_union_LineChunk)  #45 (line in Coconut source)
class PlainChunk(_coconut_union_LineChunk, _coconut.NamedTuple("PlainChunk", [("text", 'str')]), _coconut.union_variant):  #50 (line in Coconut source)
    __slots__ = ()  #50 (line in Coconut source)
    _coconut_is_data = True  #50 (line in Coconut source)
    __match_args__ = ('text',)  #50 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #50 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #50 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #50 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #50 (line in Coconut source)
    def __eq__(self, other):  #50 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #50 (line in Coconut source)
    def __hash__(self):  #50 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #50 (line in Coconut source)
    if not TYPE_CHECKING:  #50 (line in Coconut source)
        text: str  #50 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #50 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #50 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #50 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #50 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #50 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (text,) = _coconut.data_field_getters(1)  #50 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #50 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('text',))  #50 (line in Coconut source)
class WildCardChunk(_coconut_union_LineChunk, _coconut.collections.namedtuple("WildCardChunk", ()), _coconut.union_variant):  #51 (line in Coconut source)
    __slots__ = ()  #51 (line in Coconut source)
    _coconut_is_data = True  #51 (line in Coconut source)
    __match_args__ = ()  #51 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #51 (line in Coconut source)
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



if TYPE_CHECKING:  #45 (line in Coconut source)
    LineChunk: _coconut.typing.TypeAlias = PlainChunk | WildCardChunk  #45 (line in Coconut source)
else:  #45 (line in Coconut source)
    _coconut_union_LineChunk.__union_variants__ = (PlainChunk, WildCardChunk)  #45 (line in Coconut source)
    _coconut_union_LineChunk.__union__ = _coconut_union_LineChunk  #45 (line in Coconut source)
    LineChunk = _coconut_union_LineChunk  #45 (line in Coconut source)

class _coconut_union_ExpectedLine(_coconut.union_base):  #54 (line in Coconut source)
    """
    data ExpectedLine = ExpectedLine [LineChunk] | WildCardLine
    -- (its first constructor is Haskell's ExpectedLine)
    """  #58 (line in Coconut source)
    __slots__ = ()  #54 (line in Coconut source)
    if TYPE_CHECKING:  #54 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[Chunks], _coconut.typing.Type[WildCardLine]], ...]]'  #54 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_ExpectedLine]]'  #54 (line in Coconut source)
    else:  #54 (line in Coconut source)
        _coconut_union_variants = ('Chunks', 'WildCardLine')  #54 (line in Coconut source)
if not TYPE_CHECKING: _coconut_union_ExpectedLine = _coconut.class_named(_coconut_py_str('ExpectedLine'))(_coconut_union_ExpectedLine)  #54 (line in Coconut source)
class Chunks(_coconut_union_ExpectedLine, _coconut.NamedTuple("Chunks", [("chunks", '_coconut.typing.Sequence[LineChunk]')]), _coconut.union_variant):  #59 (line in Coconut source)
    __slots__ = ()  #59 (line in Coconut source)
    _coconut_is_data = True  #59 (line in Coconut source)
    __match_args__ = ('chunks',)  #59 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #59 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #59 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #59 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #59 (line in Coconut source)
    def __eq__(self, other):  #59 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #59 (line in Coconut source)
    def __hash__(self):  #59 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #59 (line in Coconut source)
    if not TYPE_CHECKING:  #59 (line in Coconut source)
        chunks: _coconut.typing.Sequence[LineChunk]  #59 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #59 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #59 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #59 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #59 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #59 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (chunks,) = _coconut.data_field_getters(1)  #59 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #59 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('chunks',))  #59 (line in Coconut source)
class WildCardLine(_coconut_union_ExpectedLine, _coconut.collections.namedtuple("WildCardLine", ()), _coconut.union_variant):  #60 (line in Coconut source)
    __slots__ = ()  #60 (line in Coconut source)
    _coconut_is_data = True  #60 (line in Coconut source)
    __match_args__ = ()  #60 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #60 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #60 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #60 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #60 (line in Coconut source)
    def __eq__(self, other):  #60 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #60 (line in Coconut source)
    def __hash__(self):  #60 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #60 (line in Coconut source)
    if not TYPE_CHECKING:  #60 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #60 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #60 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #60 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #60 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #60 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #60 (line in Coconut source)



#: type Expression = String
if TYPE_CHECKING:  #54 (line in Coconut source)
    ExpectedLine: _coconut.typing.TypeAlias = Chunks | WildCardLine  #54 (line in Coconut source)
else:  #54 (line in Coconut source)
    _coconut_union_ExpectedLine.__union_variants__ = (Chunks, WildCardLine)  #54 (line in Coconut source)
    _coconut_union_ExpectedLine.__union__ = _coconut_union_ExpectedLine  #54 (line in Coconut source)
    ExpectedLine = _coconut_union_ExpectedLine  #54 (line in Coconut source)

if TYPE_CHECKING:  #64 (line in Coconut source)
    Expression = _coconut.TypeAliasType("Expression", 'str')  # type: _coconut.typing.TypeAlias  #64 (line in Coconut source)
else:  #64 (line in Coconut source)
    Expression = _coconut_type_alias('Expression', 'str', _coconut.globals())  #64 (line in Coconut source)


#: type ExpectedResult = [ExpectedLine]
if TYPE_CHECKING:  #67 (line in Coconut source)
    ExpectedResult = _coconut.TypeAliasType("ExpectedResult", '_coconut.typing.Sequence[ExpectedLine]')  # type: _coconut.typing.TypeAlias  #67 (line in Coconut source)
else:  #67 (line in Coconut source)
    ExpectedResult = _coconut_type_alias('ExpectedResult', '_coconut.typing.Sequence[ExpectedLine]', _coconut.globals())  #67 (line in Coconut source)



class _coconut_union_DocTest(_coconut.union_base):  #70 (line in Coconut source)
    """
    data DocTest = Example Expression ExpectedResult | Property Expression
    """  #73 (line in Coconut source)
    __slots__ = ()  #70 (line in Coconut source)
    if TYPE_CHECKING:  #70 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[Example], _coconut.typing.Type[Property]], ...]]'  #70 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_DocTest]]'  #70 (line in Coconut source)
    else:  #70 (line in Coconut source)
        _coconut_union_variants = ('Example', 'Property')  #70 (line in Coconut source)
if not TYPE_CHECKING: _coconut_union_DocTest = _coconut.class_named(_coconut_py_str('DocTest'))(_coconut_union_DocTest)  #70 (line in Coconut source)
class Example(_coconut_union_DocTest, _coconut.NamedTuple("Example", [("expression", 'str'), ("expected", 'ExpectedResult')]), _coconut.union_variant):  #74 (line in Coconut source)
    __slots__ = ()  #74 (line in Coconut source)
    _coconut_is_data = True  #74 (line in Coconut source)
    __match_args__ = ('expression', 'expected')  #74 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #74 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #74 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #74 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #74 (line in Coconut source)
    def __eq__(self, other):  #74 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #74 (line in Coconut source)
    def __hash__(self):  #74 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #74 (line in Coconut source)
    if not TYPE_CHECKING:  #74 (line in Coconut source)
        expression: str  #74 (line in Coconut source)
        expected: ExpectedResult  #74 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #74 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #74 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #74 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #74 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #74 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (expression, expected,) = _coconut.data_field_getters(2)  #74 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #74 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('expression', 'expected'))  #74 (line in Coconut source)
class Property(_coconut_union_DocTest, _coconut.NamedTuple("Property", [("expression", 'str')]), _coconut.union_variant):  #75 (line in Coconut source)
    __slots__ = ()  #75 (line in Coconut source)
    _coconut_is_data = True  #75 (line in Coconut source)
    __match_args__ = ('expression',)  #75 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #75 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #75 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #75 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #75 (line in Coconut source)
    def __eq__(self, other):  #75 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #75 (line in Coconut source)
    def __hash__(self):  #75 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #75 (line in Coconut source)
    if not TYPE_CHECKING:  #75 (line in Coconut source)
        expression: str  #75 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #75 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #75 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #75 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #75 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #75 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (expression,) = _coconut.data_field_getters(1)  #75 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #75 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('expression',))  #75 (line in Coconut source)


if TYPE_CHECKING:  #70 (line in Coconut source)
    DocTest: _coconut.typing.TypeAlias = Example | Property  #70 (line in Coconut source)
else:  #70 (line in Coconut source)
    _coconut_union_DocTest.__union_variants__ = (Example, Property)  #70 (line in Coconut source)
    _coconut_union_DocTest.__union__ = _coconut_union_DocTest  #70 (line in Coconut source)
    DocTest = _coconut_union_DocTest  #70 (line in Coconut source)

_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #78 (line in Coconut source)
_coconut_typevar_B_1 = _coconut.typing.TypeVar("_coconut_typevar_B_1", infer_variance=True)  #84 (line in Coconut source)
if TYPE_CHECKING:  #78 (line in Coconut source)
    class _coconut_data_fields_Module(_coconut.typing.Tuple['str', 'Maybe[_coconut_typevar_A_1]', 'T.List[_coconut_typevar_A_1]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_1]):  #78 (line in Coconut source)
        __match_args__ = ('moduleName', 'moduleSetup', 'moduleContent')  #78 (line in Coconut source)
        def __new__(cls, moduleName: 'str', moduleSetup: 'Maybe[_coconut_typevar_A_1]', moduleContent: 'T.List[_coconut_typevar_A_1]'):  #78 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #78 (line in Coconut source)
        @_coconut.property  #78 (line in Coconut source)
        def moduleName(self) -> 'str':  #78 (line in Coconut source)
            raise _coconut.NotImplementedError()  #78 (line in Coconut source)
        @_coconut.property  #78 (line in Coconut source)
        def moduleSetup(self) -> 'Maybe[_coconut_typevar_A_1]':  #78 (line in Coconut source)
            raise _coconut.NotImplementedError()  #78 (line in Coconut source)
        @_coconut.property  #78 (line in Coconut source)
        def moduleContent(self) -> 'T.List[_coconut_typevar_A_1]':  #78 (line in Coconut source)
            raise _coconut.NotImplementedError()  #78 (line in Coconut source)
else:  #78 (line in Coconut source)
    class _coconut_data_fields_Module(_coconut.NamedTuple("Module", [("moduleName", 'str'), ("moduleSetup", 'Maybe[_coconut_typevar_A_1]'), ("moduleContent", 'T.List[_coconut_typevar_A_1]')]), _coconut.typing.Generic[_coconut_typevar_A_1]):  #78 (line in Coconut source)
        __slots__ = ()  #78 (line in Coconut source)
class Module(_coconut_data_fields_Module[_coconut_typevar_A_1], _coconut.typing.Generic[_coconut_typevar_A_1]):  #78 (line in Coconut source)
    """
    data Module a = Module {moduleName :: String, moduleSetup :: Maybe a, moduleContent :: [a]}
    -- something for each piece of a module's documentation, and for its $setup
    """  #82 (line in Coconut source)

    __slots__ = ()  #78 (line in Coconut source)
    _coconut_is_data = True  #78 (line in Coconut source)
    __match_args__ = ('moduleName', 'moduleSetup', 'moduleContent')  #78 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #78 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #78 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #78 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #78 (line in Coconut source)
    def __eq__(self, other):  #78 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #78 (line in Coconut source)
    def __hash__(self):  #78 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #78 (line in Coconut source)
    if not TYPE_CHECKING:  #78 (line in Coconut source)
        moduleName: str  #78 (line in Coconut source)
        moduleSetup: Maybe[_coconut_typevar_A_1]  #78 (line in Coconut source)
        moduleContent: T.List[_coconut_typevar_A_1]  #78 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #78 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #78 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #78 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #78 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #78 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #78 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (moduleName, moduleSetup, moduleContent,) = _coconut.data_field_getters(3)  #78 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #78 (line in Coconut source)

    def __fmap__(self, func: _coconut.typing.Callable[[_coconut_typevar_A_1], _coconut_typevar_B_1]) -> Module[_coconut_typevar_B_1]:  #84 (line in Coconut source)
        return Module(  #84 (line in Coconut source)
            self.moduleName,  #85 (line in Coconut source)
            self.moduleSetup.__fmap__(func),  #86 (line in Coconut source)
            [func(x) for x in self.moduleContent])  #87 (line in Coconut source)


    # Finding documentation:

    #: -- strings and comments, so that what's inside one isn't taken for another

    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('moduleName', 'moduleSetup', 'moduleContent'))  #84 (line in Coconut source)

_TOKEN = re.compile(  #94 (line in Coconut source)
    r"""
      (?P<lead>^[ \t]*)?(?P<prefix>\b[rRuUbBfF]{1,2})?(?P<quotes>\"{3}|'{3})
      (?P<doc>(?:\\.|(?!(?P=quotes)).)*)(?P=quotes)
    | "(?:\\.|[^"\\\n])*" | '(?:\\.|[^'\\\n])*'
    | (?P<comment>^[ \t]*\#[^\n]*(?:\n[ \t]*\#[^\n]*)*)
    | \#[^\n]*
    """,  #101 (line in Coconut source)
    re.X | re.M | re.S)  #102 (line in Coconut source)

#: -- an escape in a string that isn't raw
_ESCAPE = re.compile(  #106 (line in Coconut source)
    r"\\(?:[abfnrtv\\'\"]|x[0-9a-fA-F]{2}|u[0-9a-fA-F]{4}|U[0-9a-fA-F]{8}|N\{[^}]*\}|[0-7]{1,3})")  #107 (line in Coconut source)

#: -- a comment that's documentation starts with one of these, as in Haskell
_DOC_COMMENT = re.compile(r"[ \t]*#(?::|[ \t]*(?:\||\$setup\b))")  #111 (line in Coconut source)


@_coconut_tco  #114 (line in Coconut source)
def _unescaped(text: str) -> str:  #114 (line in Coconut source)
    return _coconut_tail_call_of(_ESCAPE.sub)(  #114 (line in Coconut source)
        lambda found: _ast.literal_eval(f"'{found[0]}'"), text)  #115 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_unescaped)  #114 (line in Coconut source)


if TYPE_CHECKING:  #119 (line in Coconut source)
    def _documentation(found: re.Match[str]) -> T.List[str]:  #119 (line in Coconut source)
        """What a token documents, if it does."""  #119 (line in Coconut source)

        if found["doc"] is not None and found["lead"] is not None:  #122 (line in Coconut source)
            prefix = (found["prefix"] or "").lower()  #123 (line in Coconut source)
            if set(prefix) & set("bf"):  #124 (line in Coconut source)
                return []  #125 (line in Coconut source)
            return [found["doc"] if "r" in prefix else _unescaped(found["doc"]),]  #126 (line in Coconut source)
        if found["comment"] and _DOC_COMMENT.match(found["comment"]):  #127 (line in Coconut source)
            return [re.sub(r"(?m)^[ \t]*#(:|[ \t]*\|)?", "", found["comment"]),]  #128 (line in Coconut source)
        return []  #130 (line in Coconut source)


else:  #119 (line in Coconut source)
    @_coconut_match_params('0 found', {"found": 're.Match[str]', "return": 'T.List[str]'})  #119 (line in Coconut source)
    def _documentation(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #119 (line in Coconut source)
        """What a token documents, if it does."""  #119 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #119 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #119 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #119 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #119 (line in Coconut source)
        if not _coconut_match_check_0:  #122 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #122 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("found" in _coconut_match_kwargs)):  #122 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("found")  #122 (line in Coconut source)
                _coconut_match_set_name_found = _coconut_match_temp_0  #122 (line in Coconut source)
                if not _coconut_match_kwargs:  #122 (line in Coconut source)
                    _coconut_match_check_0 = True  #122 (line in Coconut source)
            if _coconut_match_check_0:  #122 (line in Coconut source)
                found = _coconut_match_set_name_found  #122 (line in Coconut source)
                if found["doc"] is not None and found["lead"] is not None:  #122 (line in Coconut source)

                    prefix = (found["prefix"] or "").lower()  #123 (line in Coconut source)
                    if set(prefix) & set("bf"):  #124 (line in Coconut source)
                        return []  #125 (line in Coconut source)
                    return [found["doc"] if "r" in prefix else _unescaped(found["doc"]),]  #126 (line in Coconut source)
                else:  #122 (line in Coconut source)
                    _coconut_match_check_0 = False  #122 (line in Coconut source)

        if not _coconut_match_check_0:  #127 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #127 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("found" in _coconut_match_kwargs)):  #127 (line in Coconut source)
                _coconut_match_temp_1 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("found")  #127 (line in Coconut source)
                _coconut_match_set_name_found = _coconut_match_temp_1  #127 (line in Coconut source)
                if not _coconut_match_kwargs:  #127 (line in Coconut source)
                    _coconut_match_check_0 = True  #127 (line in Coconut source)
            if _coconut_match_check_0:  #127 (line in Coconut source)
                found = _coconut_match_set_name_found  #127 (line in Coconut source)
                if found["comment"] and _DOC_COMMENT.match(found["comment"]):  #127 (line in Coconut source)

                    return [re.sub(r"(?m)^[ \t]*#(:|[ \t]*\|)?", "", found["comment"]),]  #128 (line in Coconut source)
                else:  #127 (line in Coconut source)
                    _coconut_match_check_0 = False  #127 (line in Coconut source)

        if not _coconut_match_check_0:  #129 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #129 (line in Coconut source)
            if _coconut_match_args_len == 1:  #129 (line in Coconut source)
                if not _coconut_match_kwargs:  #129 (line in Coconut source)
                    _coconut_match_check_0 = True  #129 (line in Coconut source)
            if _coconut_match_check_0:  #129 (line in Coconut source)

                return []  #130 (line in Coconut source)



        if _coconut_match_check_0 is False:  #119 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _documentation', _coconut_match_args, _coconut_match_kwargs)  #119 (line in Coconut source)




def _is_setup(text: Located[str]) -> bool:  #133 (line in Coconut source)
    return text.unLoc.split()[:1] == ["$setup",]  #133 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_is_setup)  #133 (line in Coconut source)


def extractFrom(name: str, file: str, source: str) -> Module[Located[str]]:  #136 (line in Coconut source)
    """
    The documentation in a module's source, which can be Coconut or Python: strings with
    three quotes that start a line, comments that start with #: or # |, and one called
    $setup.
    """  #141 (line in Coconut source)
    found = [  #142 (line in Coconut source)
        Located(Location(file, source.count("\n", 0, token.start()) + 1), text)  #143 (line in Coconut source)
        for token in _TOKEN.finditer(source)  #144 (line in Coconut source)
        for text in _documentation(token)]  #145 (line in Coconut source)
    setup = list(filter(_is_setup, found))  #147 (line in Coconut source)
    return Module(  #148 (line in Coconut source)
        name,  #149 (line in Coconut source)
        Just(setup[0]) if setup else nothing,  #150 (line in Coconut source)
        [text for text in found if not _is_setup(text)])  #151 (line in Coconut source)


# Finding examples in it:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(extractFrom)  #136 (line in Coconut source)


@_coconut_tco  #158 (line in Coconut source)
def _is_prompt(line: str) -> bool:  #158 (line in Coconut source)
    return _coconut_tail_call_of(line.lstrip().startswith)(">>>")  #158 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_is_prompt)  #158 (line in Coconut source)


def _is_blank(line: str) -> bool:  #161 (line in Coconut source)
    return not line.strip()  #161 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_is_blank)  #161 (line in Coconut source)


def mkLineChunks(line: str) -> T.List[LineChunk]:  #164 (line in Coconut source)
    """
    mkLineChunks :: String -> [LineChunk]
    """  #167 (line in Coconut source)
    # (from the right, as Haskell's: in "....", the last three dots are the wildcard)
    return [  #169 (line in Coconut source)
        WildCardChunk() if part == "..." else PlainChunk(part)  #170 (line in Coconut source)
        for part in re.findall(r"(?:(?!\.{3}(?!\.)).)+|\.{3}", line, re.S)  #171 (line in Coconut source)
        if part]  #172 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(mkLineChunks)  #164 (line in Coconut source)


if TYPE_CHECKING:  #176 (line in Coconut source)
    def mkExpectedLine(line: str) -> ExpectedLine:  #176 (line in Coconut source)
        """
    mkExpectedLine :: String -> ExpectedLine
    """  #176 (line in Coconut source)

        if line == "<BLANKLINE>":  #181 (line in Coconut source)
            return Chunks([PlainChunk(""),])  #181 (line in Coconut source)
        if line == "...":  #182 (line in Coconut source)
            return WildCardLine()  #182 (line in Coconut source)
        return Chunks(mkLineChunks(line))  #183 (line in Coconut source)


else:  #176 (line in Coconut source)
    @_coconut_match_params('0 line', {"line": 'str', "return": 'ExpectedLine'})  #176 (line in Coconut source)
    def mkExpectedLine(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #176 (line in Coconut source)
        """
    mkExpectedLine :: String -> ExpectedLine
    """  #176 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #176 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #176 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #176 (line in Coconut source)
        if not _coconut_match_check_1:  #181 (line in Coconut source)
            if _coconut_match_args_len == 1:  #181 (line in Coconut source)
                if _coconut_match_args[0] == "<BLANKLINE>":  #181 (line in Coconut source)
                    if not _coconut_match_kwargs:  #181 (line in Coconut source)
                        _coconut_match_check_1 = True  #181 (line in Coconut source)
            if _coconut_match_check_1:  #181 (line in Coconut source)

                return Chunks([PlainChunk(""),])  #181 (line in Coconut source)

        if not _coconut_match_check_1:  #182 (line in Coconut source)
            if _coconut_match_args_len == 1:  #182 (line in Coconut source)
                if _coconut_match_args[0] == "...":  #182 (line in Coconut source)
                    if not _coconut_match_kwargs:  #182 (line in Coconut source)
                        _coconut_match_check_1 = True  #182 (line in Coconut source)
            if _coconut_match_check_1:  #182 (line in Coconut source)

                return WildCardLine()  #182 (line in Coconut source)

        if not _coconut_match_check_1:  #183 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("line" in _coconut_match_kwargs)):  #183 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("line")  #183 (line in Coconut source)
                _coconut_match_set_name_line = _coconut_match_temp_2  #183 (line in Coconut source)
                if not _coconut_match_kwargs:  #183 (line in Coconut source)
                    _coconut_match_check_1 = True  #183 (line in Coconut source)
            if _coconut_match_check_1:  #183 (line in Coconut source)
                line = _coconut_match_set_name_line  #183 (line in Coconut source)

                return Chunks(mkLineChunks(line))  #183 (line in Coconut source)



        if _coconut_match_check_1 is False:  #176 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def mkExpectedLine', _coconut_match_args, _coconut_match_kwargs)  #176 (line in Coconut source)




def _without_prefix(prefix: str, line: str) -> str:  #186 (line in Coconut source)
    return line[len(prefix):] if line.startswith(prefix) else line  #187 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_without_prefix)  #186 (line in Coconut source)


def _indent(line: str) -> str:  #190 (line in Coconut source)
    return line[:len(line) - len(line.lstrip())]  #190 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_indent)  #190 (line in Coconut source)


def _interaction(prompt: str, rest: _coconut.typing.Sequence[str]) -> DocTest:  #193 (line in Coconut source)
    """An example, from the line with its prompt and those that belong to it."""  #194 (line in Coconut source)
    first = prompt.lstrip()[3:]  #195 (line in Coconut source)
    body = [  #196 (line in Coconut source)
        _without_prefix(">>>", line.lstrip()) if _is_prompt(line) else line  #197 (line in Coconut source)
        for line in rest]  #198 (line in Coconut source)
    ends = [i for i, line in enumerate(body) if line.split()[:1] == [":}",]]  #200 (line in Coconut source)
    if ends:  #201 (line in Coconut source)
        end = ends[0]  #202 (line in Coconut source)
        expression = "\n".join([first, *body[:end], body[end].lstrip()])  #203 (line in Coconut source)
        return Example(  #204 (line in Coconut source)
            expression.strip(), [  #205 (line in Coconut source)
                mkExpectedLine(_without_prefix(_indent(rest[end]), line))  #207 (line in Coconut source)
                for line in rest[end + 1:]])  #208 (line in Coconut source)
    return Example(  #211 (line in Coconut source)
        first.strip(),  #212 (line in Coconut source)
        [mkExpectedLine(_without_prefix(_indent(prompt), line)) for line in rest])  #213 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_interaction)  #193 (line in Coconut source)


def parseInteractions(text: Located[str]) -> T.List[Located[DocTest]]:  #217 (line in Coconut source)
    """
    parseInteractions :: Located String -> [Located Interaction]
    -- the examples in a piece of documentation
    """  #221 (line in Coconut source)
    lines = _located_lines(text)  #222 (line in Coconut source)
    return [  #223 (line in Coconut source)
        Located(  #224 (line in Coconut source)
            line.location,  #225 (line in Coconut source)
            _interaction(line.unLoc, _belonging(line.unLoc, lines[i + 1:])))  #226 (line in Coconut source)
        for i, line in enumerate(lines)  #228 (line in Coconut source)
        if _is_prompt(line.unLoc) and not _is_inside(lines[:i])]  #229 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(parseInteractions)  #217 (line in Coconut source)


def _belonging(prompt: str, rest: _coconut.typing.Sequence[Located[str]]) -> T.List[str]:  #233 (line in Coconut source)
    """The lines after a prompt that are about the same example."""  #234 (line in Coconut source)
    is_block = prompt.lstrip()[3:].split()[:1] == [":{",]  #235 (line in Coconut source)
    return (  #236 (line in Coconut source)
        (list)(  #240 (line in Coconut source)
        (takewhile)(lambda line: not _is_blank(line) and (is_block or not _is_prompt(line)),  #239 (line in Coconut source)
        (map)(((lambda _coconut_obj: _coconut_obj.unLoc) if TYPE_CHECKING else _coconut.operator.attrgetter("unLoc")), rest))))  #238 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_belonging)  #233 (line in Coconut source)


def _is_inside(before: _coconut.typing.Sequence[Located[str]]) -> bool:  #244 (line in Coconut source)
    """Whether what's before a prompt has a block that's still going on, up to an empty line."""  #245 (line in Coconut source)
    recent = (  #246 (line in Coconut source)
        (takewhile)(lambda line: not _is_blank(line.unLoc),  #249 (line in Coconut source)
        (reversed)(before)))  #248 (line in Coconut source)
    return any(  #251 (line in Coconut source)
        (_is_prompt(line.unLoc) and line.unLoc.lstrip()[3:].split()[:1] == [":{",]  #252 (line in Coconut source)
        for line in recent))  #253 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_is_inside)  #244 (line in Coconut source)


def parseProperties(text: Located[str]) -> T.List[Located[DocTest]]:  #257 (line in Coconut source)
    """
    parseProperties :: Located String -> [Located Expression]
    -- the properties in a piece of documentation
    """  #261 (line in Coconut source)
    return [  #262 (line in Coconut source)
        Located(line.location, Property(line.unLoc.lstrip()[len("prop>"):].strip()))  #263 (line in Coconut source)
        for line in _located_lines(text)  #264 (line in Coconut source)
        if line.unLoc.lstrip().startswith("prop>")]  #265 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(parseProperties)  #257 (line in Coconut source)


def parseComment(text: Located[str]) -> T.List[Located[DocTest]]:  #269 (line in Coconut source)
    """
    parseComment :: Located String -> [Located DocTest]
    """  #272 (line in Coconut source)
    return [*parseProperties(text), *parseInteractions(text)]  #273 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(parseComment)  #269 (line in Coconut source)


def parseModule(module: Module[Located[str]]) -> Module[T.List[Located[DocTest]]]:  #276 (line in Coconut source)
    """
    parseModule :: Module (Located String) -> Module [Located DocTest]
    -- without the documentation that has nothing to run
    """  #280 (line in Coconut source)
    parsed = module.__fmap__(parseComment)  #281 (line in Coconut source)
    setup = parsed.moduleSetup  #282 (line in Coconut source)
    return Module(  #283 (line in Coconut source)
        parsed.moduleName,  #284 (line in Coconut source)
        nothing if setup == Just([]) else setup,  #285 (line in Coconut source)
        list(_coconut.filter(bool, parsed.moduleContent)))  #286 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(parseModule)  #276 (line in Coconut source)


__all__ = [  #290 (line in Coconut source)
    "Location",  #291 (line in Coconut source)
    "Located",  #292 (line in Coconut source)
    "LineChunk",  #293 (line in Coconut source)
    "PlainChunk",  #294 (line in Coconut source)
    "WildCardChunk",  #295 (line in Coconut source)
    "ExpectedLine",  #296 (line in Coconut source)
    "Chunks",  #297 (line in Coconut source)
    "WildCardLine",  #298 (line in Coconut source)
    "Expression",  #299 (line in Coconut source)
    "ExpectedResult",  #300 (line in Coconut source)
    "DocTest",  #301 (line in Coconut source)
    "Example",  #302 (line in Coconut source)
    "Property",  #303 (line in Coconut source)
    "Module",  #304 (line in Coconut source)
    "extractFrom",  #305 (line in Coconut source)
    "mkLineChunks",  #306 (line in Coconut source)
    "mkExpectedLine",  #307 (line in Coconut source)
    "parseInteractions",  #308 (line in Coconut source)
    "parseProperties",  #309 (line in Coconut source)
    "parseComment", "parseModule"]  #310 (line in Coconut source)
