#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x1c3c511a

# Compiled with Coconut version 3.4.0-post_dev141
# This file was compiled from ../../../prelude-source/Data/GraphViz/Printing.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Data.GraphViz.Printing: writing Dot code.

Something can be printed if it defines __unqtDot__, which gives its code as it
is inside of quotes. It's the same outside of them unless there's a __toDot__
too, so most types that need quotes define both. The static methods
__unqtListToDot__ and __listToDot__ are for lists of them.

    data Temperature(degrees: int):
        def __unqtDot__(self) -> DotCode = unqtDot(self.degrees) <> text("C")
        def __toDot__(self) -> DotCode = dquotes(unqtDot(self))

Code is made by functions like the ones that Prettyprinter has, but of
DotCode, which knows the GraphvizState it's being printed in.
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



import re as _re  #17 (line in Coconut source)
if TYPE_CHECKING:  #18 (line in Coconut source)
    import typing as T  #18 (line in Coconut source)
else:  #18 (line in Coconut source)
    try:  #18 (line in Coconut source)
        T = _coconut.typing  #18 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #18 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #18 (line in Coconut source)

from prelude.base.classes import Monadic  #20 (line in Coconut source)
from prelude.base.classes import asActionOf  #20 (line in Coconut source)
from prelude.base.instances import defines  #21 (line in Coconut source)
from prelude.base.instances import instance  #21 (line in Coconut source)
from prelude.base.instances import method  #21 (line in Coconut source)
from prelude.base.instances import noInstance  #21 (line in Coconut source)
from prelude.base.show import show  #22 (line in Coconut source)
from prelude.base.types import Unit  #23 (line in Coconut source)
from prelude.Data.GraphViz.Internal.ColorScheme import BrewerName  #24 (line in Coconut source)
from prelude.Data.GraphViz.Internal.ColorScheme import Brewer  #24 (line in Coconut source)
from prelude.Data.GraphViz.Internal.ColorScheme import BScheme  #24 (line in Coconut source)
from prelude.Data.GraphViz.Internal.ColorScheme import ColorScheme  #24 (line in Coconut source)
from prelude.Data.GraphViz.Internal.ColorScheme import SVG  #24 (line in Coconut source)
from prelude.Data.GraphViz.Internal.ColorScheme import X11  #24 (line in Coconut source)
from prelude.Data.GraphViz.Internal.State import GraphvizState  #32 (line in Coconut source)
from prelude.Data.GraphViz.Internal.State import initialState  #32 (line in Coconut source)
from prelude.Data.GraphViz.Internal.State import setColorScheme  #32 (line in Coconut source)
from prelude.Data.GraphViz.Internal.Util import isIDString  #37 (line in Coconut source)
from prelude.Data.GraphViz.Internal.Util import isKeyword  #37 (line in Coconut source)
from prelude.Data.GraphViz.Internal.Util import isNumString  #37 (line in Coconut source)
from prelude.Data.Version import Version  #42 (line in Coconut source)
from prelude.Prettyprinter import AvailablePerLine  #43 (line in Coconut source)
from prelude.Prettyprinter import Doc  #43 (line in Coconut source)
from prelude.Prettyprinter import LayoutOptions  #43 (line in Coconut source)
from prelude.Prettyprinter import layoutCompact  #43 (line in Coconut source)
from prelude.Prettyprinter import layoutPretty  #43 (line in Coconut source)
from prelude.Prettyprinter import renderString  #43 (line in Coconut source)
from prelude import Prettyprinter as PP  #51 (line in Coconut source)


_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #54 (line in Coconut source)
_coconut_typevar_B_0 = _coconut.typing.TypeVar("_coconut_typevar_B_0", infer_variance=True)  #61 (line in Coconut source)
_coconut_typevar_B_1 = _coconut.typing.TypeVar("_coconut_typevar_B_1", infer_variance=True)  #63 (line in Coconut source)
_coconut_typevar_B_2 = _coconut.typing.TypeVar("_coconut_typevar_B_2", infer_variance=True)  #70 (line in Coconut source)
_coconut_typevar_B_3 = _coconut.typing.TypeVar("_coconut_typevar_B_3", infer_variance=True)  #82 (line in Coconut source)
if TYPE_CHECKING:  #54 (line in Coconut source)
    class _coconut_data_fields_DotCodeM(_coconut.typing.Tuple['_coconut.typing.Callable[[GraphvizState], (_coconut.typing.Tuple[_coconut_typevar_A_0, GraphvizState])]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_0]):  #54 (line in Coconut source)
        __match_args__ = ('getDotCode',)  #54 (line in Coconut source)
        def __new__(cls, getDotCode: '_coconut.typing.Callable[[GraphvizState], (_coconut.typing.Tuple[_coconut_typevar_A_0, GraphvizState])]'):  #54 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #54 (line in Coconut source)
        @_coconut.property  #54 (line in Coconut source)
        def getDotCode(self) -> '_coconut.typing.Callable[[GraphvizState], (_coconut.typing.Tuple[_coconut_typevar_A_0, GraphvizState])]':  #54 (line in Coconut source)
            raise _coconut.NotImplementedError()  #54 (line in Coconut source)
else:  #54 (line in Coconut source)
    class _coconut_data_fields_DotCodeM(_coconut.NamedTuple("DotCodeM", [("getDotCode", '_coconut.typing.Callable[[GraphvizState], (_coconut.typing.Tuple[_coconut_typevar_A_0, GraphvizState])]')]), _coconut.typing.Generic[_coconut_typevar_A_0]):  #54 (line in Coconut source)
        __slots__ = ()  #54 (line in Coconut source)
class DotCodeM(_coconut_data_fields_DotCodeM[_coconut_typevar_A_0], Monadic[_coconut_typevar_A_0], _coconut.typing.Generic[_coconut_typevar_A_0]):  #54 (line in Coconut source)
    """
    newtype DotCodeM a = DotCodeM {getDotCode :: State GraphvizState a}
    -- a Monad, and a Monoid of the code that its actions make
    """  #58 (line in Coconut source)

    __slots__ = ()  #54 (line in Coconut source)
    _coconut_is_data = True  #54 (line in Coconut source)
    __match_args__ = ('getDotCode',)  #54 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #54 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #54 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #54 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #54 (line in Coconut source)
    if not TYPE_CHECKING:  #54 (line in Coconut source)
        getDotCode: _coconut.typing.Callable[[GraphvizState], (_coconut.typing.Tuple[_coconut_typevar_A_0, GraphvizState])]  #54 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #54 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #54 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #54 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #54 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #54 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #54 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (getDotCode,) = _coconut.data_field_getters(1)  #54 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #54 (line in Coconut source)
        __reduce_ex__ = _coconut.object.__reduce_ex__  #54 (line in Coconut source)
        __reversed__ = _coconut.data_reversed  #54 (line in Coconut source)
        __iter_getitem__ = None  #54 (line in Coconut source)

    @staticmethod  #60 (line in Coconut source)
    def __pure__(x: _coconut_typevar_B_0) -> DotCodeM[_coconut_typevar_B_0]:  #61 (line in Coconut source)
        return DotCodeM(lambda gs: (x, gs))  #61 (line in Coconut source)


    def __fmap__(self, func: _coconut.typing.Callable[[_coconut_typevar_A_0], _coconut_typevar_B_1]) -> DotCodeM[_coconut_typevar_B_1]:  #63 (line in Coconut source)
        def mapped(gs: GraphvizState) -> (_coconut.typing.Tuple[_coconut_typevar_B_1, GraphvizState]):  #64 (line in Coconut source)
            x, after = self.getDotCode(gs)  #65 (line in Coconut source)
            return (func(x), after)  #66 (line in Coconut source)

        if not TYPE_CHECKING: _coconut_lazy_annotate_def(mapped, None, lambda: {"GraphvizState": lambda: GraphvizState, "_coconut": lambda: _coconut, "_coconut_typevar_B_1": lambda: _coconut_typevar_B_1})  #64 (line in Coconut source)


        return DotCodeM(mapped)  #68 (line in Coconut source)


    def __bind__(self, func: _coconut.typing.Callable[[_coconut_typevar_A_0], DotCodeM[_coconut_typevar_B_2]]) -> DotCodeM[_coconut_typevar_B_2]:  #70 (line in Coconut source)
        @_coconut_tco  #71 (line in Coconut source)
        def bound(gs: GraphvizState) -> (_coconut.typing.Tuple[_coconut_typevar_B_2, GraphvizState]):  #71 (line in Coconut source)
            x, after = self.getDotCode(gs)  #72 (line in Coconut source)
            return _coconut_tail_call_of(((asActionOf)(func(x), _done)).getDotCode)(after)  # type: ignore  #73 (line in Coconut source)

        if not TYPE_CHECKING: _coconut_lazy_annotate_def(bound, None, lambda: {"GraphvizState": lambda: GraphvizState, "_coconut": lambda: _coconut, "_coconut_typevar_B_2": lambda: _coconut_typevar_B_2})  #71 (line in Coconut source)


        return DotCodeM(bound)  #75 (line in Coconut source)


    @staticmethod  #77 (line in Coconut source)
    def __modifyGS__(func: _coconut.typing.Callable[[GraphvizState], GraphvizState]) -> DotCodeM[Unit]:  #78 (line in Coconut source)
        return DotCodeM(lambda gs: ((), func(gs)))  #79 (line in Coconut source)


    @staticmethod  #81 (line in Coconut source)
    def __getsGS__(func: _coconut.typing.Callable[[GraphvizState], _coconut_typevar_B_3]) -> DotCodeM[_coconut_typevar_B_3]:  #82 (line in Coconut source)
        return DotCodeM(lambda gs: (func(gs), gs))  #83 (line in Coconut source)


    @staticmethod  #85 (line in Coconut source)
    def __mempty__() -> DotCode:  #86 (line in Coconut source)
        return emptyCode  #86 (line in Coconut source)


    @_coconut_tco  #88 (line in Coconut source)
    def __mappend__(self, other: DotCode) -> DotCode:  #88 (line in Coconut source)
        return _coconut_tail_call_of(hcat)(  #88 (line in Coconut source)
            [T.cast(DotCode, self), other])  #89 (line in Coconut source)


    def __eq__(self, other: T.Any) -> bool:  #92 (line in Coconut source)
        return (_coconut.isinstance)(other, DotCodeM) and renderDot(self) == renderDot(other)  # type: ignore  #93 (line in Coconut source)


    __hash__ = None  # type: ignore  #95 (line in Coconut source)

    def __showsPrec__(self, d: int) -> _coconut.typing.Callable[[str], str]:  # type: ignore  #97 (line in Coconut source)
        return (_coconut_left_section(_coconut.operator.add, renderDot(self)))  # type: ignore  #97 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('getDotCode',))  # type: ignore  #97 (line in Coconut source)

if TYPE_CHECKING:  #100 (line in Coconut source)
    DotCode = _coconut.TypeAliasType("DotCode", 'DotCodeM[Doc]')  # type: _coconut.typing.TypeAlias  #100 (line in Coconut source)
else:  #100 (line in Coconut source)
    DotCode = _coconut_type_alias('DotCode', 'DotCodeM[Doc]', _coconut.globals())  #100 (line in Coconut source)



# Combining code:


def _code(doc: T.Any) -> DotCode:  #106 (line in Coconut source)
    return DotCodeM(lambda gs: (doc, gs))  #106 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_code)  #106 (line in Coconut source)


def _is_empty(doc: Doc) -> bool:  #109 (line in Coconut source)
    return (isinstance)(doc, PP._Empty)  #109 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_is_empty)  #109 (line in Coconut source)


def _in_order(codes: _coconut.typing.Iterable[DotCode], state: GraphvizState) -> (_coconut.typing.Tuple[T.List[Doc], GraphvizState]):  #112 (line in Coconut source)
    """The docs of codes, each printed in the state that the one before it leaves."""  #113 (line in Coconut source)
    steps = list(  #114 (line in Coconut source)
        scan(lambda before, code: code.getDotCode(before[1]), codes, (None, state)))  #115 (line in Coconut source)
    return (T.cast(T.Any, [doc for doc, _ in steps[1:]]), steps[-1][1])  #117 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_in_order)  #112 (line in Coconut source)


def _combined(combine: _coconut.typing.Callable[[T.List[Doc]], Doc], codes: _coconut.typing.Iterable[DotCode]) -> DotCode:  #120 (line in Coconut source)
    """The docs of codes combined, apart from the empty ones."""  #121 (line in Coconut source)
    parts = tuple(codes)  #122 (line in Coconut source)

    def combined(gs: GraphvizState) -> (_coconut.typing.Tuple[Doc, GraphvizState]):  #124 (line in Coconut source)
        docs, after = _in_order(parts, gs)  #125 (line in Coconut source)
        return (combine([doc for doc in docs if not _is_empty(doc)]), after)  #126 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(combined, None, lambda: {"GraphvizState": lambda: GraphvizState, "_coconut": lambda: _coconut, "Doc": lambda: Doc})  #124 (line in Coconut source)


    return DotCodeM(combined)  #128 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_combined)  #120 (line in Coconut source)


@_coconut_tco  #131 (line in Coconut source)
def _wrapped(func: _coconut.typing.Callable[[Doc], Doc], code: DotCode) -> DotCode:  #131 (line in Coconut source)
    return _coconut_tail_call_of(code.__fmap__)(func)  #131 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_wrapped)  #131 (line in Coconut source)


_done: DotCodeM[Unit] = DotCodeM(lambda gs: ((), gs))  #134 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #134 (line in Coconut source)

emptyCode: DotCode = _code(PP._Empty())  #136 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #136 (line in Coconut source)


@_coconut_tco  #139 (line in Coconut source)
def text(s: str) -> DotCode:  #139 (line in Coconut source)
    """Exactly these characters."""  #140 (line in Coconut source)
    return _coconut_tail_call_of(_code)(PP._text(s))  #141 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(text)  #139 (line in Coconut source)


char = text  #144 (line in Coconut source)


@_coconut_tco  #147 (line in Coconut source)
def hcat(codes: _coconut.typing.Iterable[DotCode]) -> DotCode:  #147 (line in Coconut source)
    return _coconut_tail_call_of(_combined)(PP.hcat, codes)  #147 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(hcat)  #147 (line in Coconut source)


@_coconut_tco  #150 (line in Coconut source)
def hsep(codes: _coconut.typing.Iterable[DotCode]) -> DotCode:  #150 (line in Coconut source)
    """Codes with spaces between them (and none for the empty ones)."""  #151 (line in Coconut source)
    return _coconut_tail_call_of(_combined)(PP.hsep, codes)  #152 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(hsep)  #150 (line in Coconut source)


@_coconut_tco  #155 (line in Coconut source)
def vcat(codes: _coconut.typing.Iterable[DotCode]) -> DotCode:  #155 (line in Coconut source)
    """Codes on lines of their own (and none for the empty ones)."""  #156 (line in Coconut source)
    return _coconut_tail_call_of(_combined)(PP.vcat, codes)  #157 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(vcat)  #155 (line in Coconut source)


@_coconut_tco  #160 (line in Coconut source)
def vcatFitting(codes: _coconut.typing.Iterable[DotCode]) -> DotCode:  #160 (line in Coconut source)
    """
    cat, which is a name of Python's shell too: codes on one line if they fit
    there, and on lines of their own if they don't.
    """  #164 (line in Coconut source)
    return _coconut_tail_call_of(_combined)(PP.cat, codes)  #165 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(vcatFitting)  #160 (line in Coconut source)


@_coconut_tco  #168 (line in Coconut source)
def align(code: DotCode) -> DotCode:  #168 (line in Coconut source)
    return _coconut_tail_call_of(_wrapped)(PP.align, code)  #168 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(align)  #168 (line in Coconut source)


@_coconut_tco  #171 (line in Coconut source)
def indent(i: int, code: DotCode) -> DotCode:  #171 (line in Coconut source)
    return _coconut_tail_call_of(_wrapped)(lambda doc: doc if _is_empty(doc) else PP.indent(i, doc), code)  #172 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(indent)  #171 (line in Coconut source)


def punctuate(p: DotCode, codes: _coconut.typing.Iterable[DotCode]) -> T.List[DotCode]:  #175 (line in Coconut source)
    """Each of the codes but the last one with p after it."""  #176 (line in Coconut source)
    _coconut_where_items_0 = list(codes)  #178 (line in Coconut source)


    return [hcat([code, p]) for code in _coconut_where_items_0[:-1]] + _coconut_where_items_0[-1:]  #177 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(punctuate)  #175 (line in Coconut source)


@_coconut_tco  #181 (line in Coconut source)
def separated(p: DotCode, codes: _coconut.typing.Iterable[DotCode]) -> DotCode:  #181 (line in Coconut source)
    """hcat . punctuate p"""  #182 (line in Coconut source)
    return _coconut_tail_call_of(hcat)(punctuate(p, codes))  #183 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(separated)  #181 (line in Coconut source)


@_coconut_tco  #186 (line in Coconut source)
def commaList(codes: _coconut.typing.Iterable[DotCode]) -> DotCode:  #186 (line in Coconut source)
    """
    list: codes in brackets with commas between them, which are on lines of
    their own, starting with the commas, if they don't fit on one.
    """  #190 (line in Coconut source)
    items = tuple(codes)  #191 (line in Coconut source)
    _coconut_case_match_to_0 = items  #192 (line in Coconut source)
    _coconut_case_match_check_0 = False  # type: _coconut.bool  #193 (line in Coconut source)
    if not TYPE_CHECKING:  #193 (line in Coconut source)
        _coconut_case_fact_0 = _coconut.len(_coconut_case_match_to_0) if (_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_case_match_to_0, "ndim", 1) != 0)) else -1  #193 (line in Coconut source)
    if TYPE_CHECKING or _coconut_case_fact_0 == 0:  #193 (line in Coconut source)
        if TYPE_CHECKING:  #193 (line in Coconut source)
            _coconut_case_match_to_0_orig = _coconut_case_match_to_0  #193 (line in Coconut source)
            _coconut.must_not_be_text(_coconut.matched_text((_coconut_case_match_to_0,)))  #193 (line in Coconut source)
        if ((_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_case_match_to_0, "ndim", 1) != 0))) and (_coconut.len(_coconut_case_match_to_0) == 0):  #193 (line in Coconut source)
            _coconut_case_match_check_0 = True  #193 (line in Coconut source)
        if _coconut_case_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list)) and _coconut.isinstance(_coconut_case_match_to_0, _coconut.str_like_types)):  #193 (line in Coconut source)
            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case ()\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #193 (line in Coconut source)
    if _coconut_case_match_check_0 is True:  #193 (line in Coconut source)
        return _coconut_tail_call_of(text)("[]")  #194 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #195 (line in Coconut source)
        if TYPE_CHECKING or _coconut_case_fact_0 == 1:  #195 (line in Coconut source)
            if TYPE_CHECKING:  #195 (line in Coconut source)
                _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #195 (line in Coconut source)
                _coconut.must_not_be_text(_coconut.matched_text((_coconut_case_match_to_0,)))  #195 (line in Coconut source)
                _coconut_match_set_name_code = _coconut.unmatched  #195 (line in Coconut source)
                code = _coconut.unmatched  #195 (line in Coconut source)
            if ((_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_case_match_to_0, "ndim", 1) != 0))) and (_coconut.len(_coconut_case_match_to_0) == 1):  #195 (line in Coconut source)
                _coconut_match_set_name_code = _coconut_case_match_to_0[0]  #195 (line in Coconut source)
                _coconut_case_match_check_0 = True  #195 (line in Coconut source)
            if _coconut_case_match_check_0:  #195 (line in Coconut source)
                code = _coconut_match_set_name_code  #195 (line in Coconut source)
            if _coconut_case_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list)) and _coconut.isinstance(_coconut_case_match_to_0, _coconut.str_like_types)):  #195 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case (code,)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #195 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #195 (line in Coconut source)
            return _coconut_tail_call_of(wrap)(text("["), text("]"), code)  #196 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #197 (line in Coconut source)
        return _coconut_tail_call_of(align)(  #198 (line in Coconut source)
            hcat([  #199 (line in Coconut source)
                vcatFitting(  #200 (line in Coconut source)
                    (hcat([text(before), code])  #201 (line in Coconut source)
                    for before, code in zip(_coconut_chain(_coconut_lazy_list(_coconut_func() for _coconut_func in (lambda: "[", lambda: cycle(",")))), items))),  #202 (line in Coconut source)
                text("]")]))  #204 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(commaList)  #186 (line in Coconut source)


@_coconut_tco  #209 (line in Coconut source)
def wrap(before: DotCode, after: DotCode, code: DotCode) -> DotCode:  #209 (line in Coconut source)
    """
    wrap :: DotCode -> DotCode -> DotCode -> DotCode
    """  #212 (line in Coconut source)
    return _coconut_tail_call_of(hcat)([before, code, after])  #213 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(wrap)  #209 (line in Coconut source)


dquotes = _coconut_partial(wrap, text('"'), text('"'))  #216 (line in Coconut source)
parens = _coconut_partial(wrap, text("("), text(")"))  #217 (line in Coconut source)
braces = _coconut_partial(wrap, text("{"), text("}"))  #218 (line in Coconut source)
angled = _coconut_partial(wrap, text("<"), text(">"))  #219 (line in Coconut source)


def runDotCode(code: DotCode) -> Doc:  #222 (line in Coconut source)
    """
    runDotCode :: DotCode -> Doc
    """  #225 (line in Coconut source)
    return code.getDotCode(initialState)[0]  #226 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(runDotCode)  #222 (line in Coconut source)


@_coconut_tco  #229 (line in Coconut source)
def renderDot(code: DotCode) -> str:  #229 (line in Coconut source)
    """
    renderDot :: DotCode -> Text
    """  #232 (line in Coconut source)
    return _coconut_tail_call_of(renderString)(  #233 (line in Coconut source)
        layoutPretty(LayoutOptions(AvailablePerLine(80, 0.4)), runDotCode(code)))  #234 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(renderDot)  #229 (line in Coconut source)


@_coconut_tco  #238 (line in Coconut source)
def renderDotCompact(code: DotCode) -> str:  #238 (line in Coconut source)
    """
    renderDotCompact :: DotCode -> Text
    -- without any indentation
    """  #242 (line in Coconut source)
    return _coconut_tail_call_of(renderString)(layoutCompact(runDotCode(code)))  #243 (line in Coconut source)


# The class:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(renderDotCompact)  #238 (line in Coconut source)


@_coconut_tco  #249 (line in Coconut source)
def unqtDot(x: T.Any) -> DotCode:  #249 (line in Coconut source)
    """
    unqtDot :: PrintDot a => a -> DotCode
    -- x's code, without any quotes around it
    """  #253 (line in Coconut source)
    if (defines)(x, "__unqtDot__"):  #254 (line in Coconut source)
        return _coconut_tail_call_of(method(x, "__unqtDot__"))()  #254 (line in Coconut source)
    return _coconut_tail_call_of(_unquoted)(x)  #254 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(unqtDot)  #249 (line in Coconut source)


@_coconut_tco  #257 (line in Coconut source)
def toDot(x: T.Any) -> DotCode:  #257 (line in Coconut source)
    """
    toDot :: PrintDot a => a -> DotCode
    -- x's code, in quotes if it needs them
    """  #261 (line in Coconut source)
    if (defines)(x, "__toDot__"):  #262 (line in Coconut source)
        return _coconut_tail_call_of(method(x, "__toDot__"))()  #262 (line in Coconut source)
    return _coconut_tail_call_of(_quoted)(x)  #262 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(toDot)  #257 (line in Coconut source)


@_coconut_tco  #265 (line in Coconut source)
def printIt(x: T.Any) -> str:  #265 (line in Coconut source)
    """
    printIt :: PrintDot a => a -> Text
    """  #268 (line in Coconut source)
    return _coconut_tail_call_of((renderDot))(toDot(x))  #269 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(printIt)  #265 (line in Coconut source)


if TYPE_CHECKING:  #272 (line in Coconut source)
    @_coconut_tco  #272 (line in Coconut source)
    def _unquoted(x: T.Any) -> DotCode:  #272 (line in Coconut source)
        """unqtDot, for Python's own types."""  #272 (line in Coconut source)

        if _coconut.isinstance(x, bool):  #275 (line in Coconut source)
            _coconut_case_x_0 = x  #275 (line in Coconut source)
            return text("true" if _coconut_case_x_0 else "false")  #275 (line in Coconut source)
        if _coconut.isinstance(x, int):  #276 (line in Coconut source)
            _coconut_case_x_1 = x  #276 (line in Coconut source)
            return text(str(int(_coconut_case_x_1)))  #276 (line in Coconut source)
        if _coconut.isinstance(x, float):  #277 (line in Coconut source)
            _coconut_case_x_2 = x  #277 (line in Coconut source)
            return text(str(int(_coconut_case_x_2)) if _coconut_case_x_2.is_integer() else show(_coconut_case_x_2))  #277 (line in Coconut source)
        if _coconut.isinstance(x, str):  #278 (line in Coconut source)
            _coconut_case_x_3 = x  #278 (line in Coconut source)
            return unqtEscaped("", _coconut_case_x_3)  #278 (line in Coconut source)
        _coconut_case_item_0 = x  #279 (line in Coconut source)
        if _coconut.bool():  #279 (line in Coconut source)
            _coconut_case_x_4 = _coconut_sentinel  #279 (line in Coconut source)
            return unqtListToDot(_coconut_case_x_4)  #279 (line in Coconut source)
        _coconut_case_x_5 = _coconut_sentinel  #280 (line in Coconut source)
        return noInstance("PrintDot", _coconut_case_x_5)  #280 (line in Coconut source)


else:  #272 (line in Coconut source)
    @_coconut_tco  #272 (line in Coconut source)
    @_coconut_match_params('0 x', {"x": 'T.Any', "return": 'DotCode'})  #272 (line in Coconut source)
    def _unquoted(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #272 (line in Coconut source)
        """unqtDot, for Python's own types."""  #272 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #272 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #272 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #272 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #272 (line in Coconut source)
        if not _coconut_match_check_0:  #275 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #275 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #275 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #275 (line in Coconut source)
                if (_coconut.isinstance)(_coconut_match_temp_0, bool):  #275 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_0  #275 (line in Coconut source)
                    if not _coconut_match_kwargs:  #275 (line in Coconut source)
                        _coconut_match_check_0 = True  #275 (line in Coconut source)
            if _coconut_match_check_0:  #275 (line in Coconut source)
                x = _coconut_match_set_name_x  #275 (line in Coconut source)

                return _coconut_tail_call_of(text)("true" if x else "false")  #275 (line in Coconut source)

        if not _coconut_match_check_0:  #276 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #276 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #276 (line in Coconut source)
                _coconut_match_temp_1 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #276 (line in Coconut source)
                if (_coconut.isinstance)(_coconut_match_temp_1, int):  #276 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_1  #276 (line in Coconut source)
                    if not _coconut_match_kwargs:  #276 (line in Coconut source)
                        _coconut_match_check_0 = True  #276 (line in Coconut source)
            if _coconut_match_check_0:  #276 (line in Coconut source)
                x = _coconut_match_set_name_x  #276 (line in Coconut source)

                return _coconut_tail_call_of(text)(str(int(x)))  #276 (line in Coconut source)

        if not _coconut_match_check_0:  #277 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #277 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #277 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #277 (line in Coconut source)
                if (_coconut.isinstance)(_coconut_match_temp_2, float):  #277 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_2  #277 (line in Coconut source)
                    if not _coconut_match_kwargs:  #277 (line in Coconut source)
                        _coconut_match_check_0 = True  #277 (line in Coconut source)
            if _coconut_match_check_0:  #277 (line in Coconut source)
                x = _coconut_match_set_name_x  #277 (line in Coconut source)

                return _coconut_tail_call_of(text)(str(int(x)) if x.is_integer() else show(x))  #277 (line in Coconut source)

        if not _coconut_match_check_0:  #278 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #278 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #278 (line in Coconut source)
                _coconut_match_temp_3 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #278 (line in Coconut source)
                if (_coconut.isinstance)(_coconut_match_temp_3, str):  #278 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_3  #278 (line in Coconut source)
                    if not _coconut_match_kwargs:  #278 (line in Coconut source)
                        _coconut_match_check_0 = True  #278 (line in Coconut source)
            if _coconut_match_check_0:  #278 (line in Coconut source)
                x = _coconut_match_set_name_x  #278 (line in Coconut source)

                return _coconut_tail_call_of(unqtEscaped)("", x)  #278 (line in Coconut source)

        if not _coconut_match_check_0:  #279 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #279 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #279 (line in Coconut source)
                _coconut_match_temp_4 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #279 (line in Coconut source)
                if (_coconut.isinstance)(_coconut_match_temp_4, (list, tuple)):  #279 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_4  #279 (line in Coconut source)
                    if not _coconut_match_kwargs:  #279 (line in Coconut source)
                        _coconut_match_check_0 = True  #279 (line in Coconut source)
            if _coconut_match_check_0:  #279 (line in Coconut source)
                x = _coconut_match_set_name_x  #279 (line in Coconut source)

                return _coconut_tail_call_of(unqtListToDot)(x)  #279 (line in Coconut source)

        if not _coconut_match_check_0:  #280 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #280 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #280 (line in Coconut source)
                _coconut_match_temp_5 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #280 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_5  #280 (line in Coconut source)
                if not _coconut_match_kwargs:  #280 (line in Coconut source)
                    _coconut_match_check_0 = True  #280 (line in Coconut source)
            if _coconut_match_check_0:  #280 (line in Coconut source)
                x = _coconut_match_set_name_x  #280 (line in Coconut source)

                return _coconut_tail_call_of(noInstance)("PrintDot", x)  #280 (line in Coconut source)



        if _coconut_match_check_0 is False:  #272 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _unquoted', _coconut_match_args, _coconut_match_kwargs)  #272 (line in Coconut source)




if TYPE_CHECKING:  #283 (line in Coconut source)
    @_coconut_tco  #283 (line in Coconut source)
    def _quoted(x: T.Any) -> DotCode:  #283 (line in Coconut source)
        """toDot, for Python's own types and those with only __unqtDot__."""  #283 (line in Coconut source)

        if _coconut.isinstance(x, float):  #286 (line in Coconut source)
            _coconut_case_x_6 = x  #286 (line in Coconut source)
            return (dquotes if "e" in show(_coconut_case_x_6) else ident)(unqtDot(_coconut_case_x_6))  #286 (line in Coconut source)
        if _coconut.isinstance(x, str):  #287 (line in Coconut source)
            _coconut_case_x_7 = x  #287 (line in Coconut source)
            return printEscaped("", _coconut_case_x_7)  #287 (line in Coconut source)
        _coconut_case_item_1 = x  #288 (line in Coconut source)
        if _coconut.bool():  #288 (line in Coconut source)
            _coconut_case_x_8 = _coconut_sentinel  #288 (line in Coconut source)
            if not ((defines)(_coconut_case_x_8, "__unqtDot__")):  #288 (line in Coconut source)
                return listToDot(_coconut_case_x_8)  #288 (line in Coconut source)
        _coconut_case_x_9 = _coconut_sentinel  #289 (line in Coconut source)
        return unqtDot(_coconut_case_x_9)  #289 (line in Coconut source)


else:  #283 (line in Coconut source)
    @_coconut_tco  #283 (line in Coconut source)
    @_coconut_match_params('0 x', {"x": 'T.Any', "return": 'DotCode'})  #283 (line in Coconut source)
    def _quoted(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #283 (line in Coconut source)
        """toDot, for Python's own types and those with only __unqtDot__."""  #283 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #283 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #283 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #283 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #283 (line in Coconut source)
        if not _coconut_match_check_1:  #286 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #286 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #286 (line in Coconut source)
                _coconut_match_temp_6 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #286 (line in Coconut source)
                if (_coconut.isinstance)(_coconut_match_temp_6, float):  #286 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_6  #286 (line in Coconut source)
                    if not _coconut_match_kwargs:  #286 (line in Coconut source)
                        _coconut_match_check_1 = True  #286 (line in Coconut source)
            if _coconut_match_check_1:  #286 (line in Coconut source)
                x = _coconut_match_set_name_x  #286 (line in Coconut source)

                return _coconut_tail_call_of((dquotes if "e" in show(x) else ident))(unqtDot(x))  #286 (line in Coconut source)

        if not _coconut_match_check_1:  #287 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #287 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #287 (line in Coconut source)
                _coconut_match_temp_7 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #287 (line in Coconut source)
                if (_coconut.isinstance)(_coconut_match_temp_7, str):  #287 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_7  #287 (line in Coconut source)
                    if not _coconut_match_kwargs:  #287 (line in Coconut source)
                        _coconut_match_check_1 = True  #287 (line in Coconut source)
            if _coconut_match_check_1:  #287 (line in Coconut source)
                x = _coconut_match_set_name_x  #287 (line in Coconut source)

                return _coconut_tail_call_of(printEscaped)("", x)  #287 (line in Coconut source)

        if not _coconut_match_check_1:  #288 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #288 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #288 (line in Coconut source)
                _coconut_match_temp_8 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #288 (line in Coconut source)
                if (_coconut.isinstance)(_coconut_match_temp_8, (list, tuple)):  #288 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_8  #288 (line in Coconut source)
                    if not _coconut_match_kwargs:  #288 (line in Coconut source)
                        _coconut_match_check_1 = True  #288 (line in Coconut source)
            if _coconut_match_check_1:  #288 (line in Coconut source)
                x = _coconut_match_set_name_x  #288 (line in Coconut source)
                if not ((defines)(x, "__unqtDot__")):  #288 (line in Coconut source)

                    return _coconut_tail_call_of(listToDot)(x)  #288 (line in Coconut source)
                else:  #288 (line in Coconut source)
                    _coconut_match_check_1 = False  #288 (line in Coconut source)

        if not _coconut_match_check_1:  #289 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #289 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #289 (line in Coconut source)
                _coconut_match_temp_9 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #289 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_9  #289 (line in Coconut source)
                if not _coconut_match_kwargs:  #289 (line in Coconut source)
                    _coconut_match_check_1 = True  #289 (line in Coconut source)
            if _coconut_match_check_1:  #289 (line in Coconut source)
                x = _coconut_match_set_name_x  #289 (line in Coconut source)

                return _coconut_tail_call_of(unqtDot)(x)  #289 (line in Coconut source)



        if _coconut_match_check_1 is False:  #283 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _quoted', _coconut_match_args, _coconut_match_kwargs)  #283 (line in Coconut source)




@_coconut_tco  #292 (line in Coconut source)
def unqtListToDot(xs: _coconut.typing.Iterable[T.Any]) -> DotCode:  #292 (line in Coconut source)
    """
    unqtListToDot :: PrintDot a => [a] -> DotCode
    -- an empty list is no code at all, whatever it's a list of
    """  #296 (line in Coconut source)
    items = tuple(xs)  #297 (line in Coconut source)
    _coconut_case_match_to_1 = items  #298 (line in Coconut source)
    _coconut_match_iterators_0 = _coconut_match_iterators()  #299 (line in Coconut source)
    _coconut_case_match_check_1 = False  # type: _coconut.bool  #299 (line in Coconut source)
    if TYPE_CHECKING:  #299 (line in Coconut source)
        _coconut_case_match_to_1_orig = _coconut_case_match_to_1  #299 (line in Coconut source)
        _coconut.must_not_be_text(_coconut.matched_text((_coconut_case_match_to_1,)))  #299 (line in Coconut source)
    if ((_coconut.isinstance(_coconut_case_match_to_1, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_1, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_1, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_case_match_to_1, "ndim", 1) != 0))) and (_coconut.len(_coconut_case_match_to_1) == 0):  #299 (line in Coconut source)
        _coconut_case_match_check_1 = True  #299 (line in Coconut source)
    if _coconut_case_match_check_1 and _coconut_match_iterators_0 and not TYPE_CHECKING:  #299 (line in Coconut source)
        _coconut_match_iterators_0.clear()  #299 (line in Coconut source)
    if _coconut_case_match_check_1 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_case_match_to_1, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_1, _coconut.list)) and _coconut.isinstance(_coconut_case_match_to_1, _coconut.str_like_types)):  #299 (line in Coconut source)
        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case ()\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #299 (line in Coconut source)
    if _coconut_case_match_check_1 is True:  #299 (line in Coconut source)
        return emptyCode  #300 (line in Coconut source)
    if _coconut_case_match_check_1 is False:  #301 (line in Coconut source)
        if TYPE_CHECKING:  #301 (line in Coconut source)
            _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #301 (line in Coconut source)
            _coconut.must_not_be_text(_coconut.matched_text((_coconut_case_match_to_1,)))  #301 (line in Coconut source)
            _coconut_match_set_name_x = _coconut.unmatched  #301 (line in Coconut source)
            x = _coconut.unmatched  #301 (line in Coconut source)
        if (not TYPE_CHECKING and _coconut_type(_coconut_case_match_to_1) in _coconut_iterable_types or _coconut.isinstance(_coconut_case_match_to_1, _coconut.abc.Iterable) and (TYPE_CHECKING or _coconut.getattr(_coconut_case_match_to_1, "ndim", 1) != 0)):  #301 (line in Coconut source)
            _coconut_match_temp_10 = _coconut.list(_coconut_match_iterators_0.take(_coconut.iter(_coconut_case_match_to_1), _coconut_case_match_to_1)) if TYPE_CHECKING or _coconut_type(_coconut_case_match_to_1) is not _coconut.list else _coconut_case_match_to_1  #301 (line in Coconut source)
            if _coconut.len(_coconut_match_temp_10) >= 1:  #301 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_10[0]  #301 (line in Coconut source)
                _coconut_case_match_check_1 = True  #301 (line in Coconut source)
        if _coconut_case_match_check_1:  #301 (line in Coconut source)
            x = _coconut_match_set_name_x  #301 (line in Coconut source)
        if _coconut_case_match_check_1 and not ((defines)(x, "__unqtListToDot__")):  #301 (line in Coconut source)
            _coconut_case_match_check_1 = False  #301 (line in Coconut source)

        if _coconut_case_match_check_1 and _coconut_match_iterators_0 and not TYPE_CHECKING:  #301 (line in Coconut source)
            _coconut_match_iterators_0.clear()  #301 (line in Coconut source)
        if _coconut_case_match_check_1 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_case_match_to_1, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_1, _coconut.list)) and (not _coconut.isinstance(_coconut_case_match_to_1, _coconut.abc.Sequence) or _coconut.isinstance(_coconut_case_match_to_1, _coconut.str_like_types))):  #301 (line in Coconut source)
            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case (x, *_)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #301 (line in Coconut source)
        if _coconut_case_match_check_1 is True:  #301 (line in Coconut source)
            if TYPE_CHECKING:  #301 (line in Coconut source)
                assert items is not None  #301 (line in Coconut source)
                assert (defines)(x, "__unqtListToDot__")  #301 (line in Coconut source)
            return _coconut_tail_call_of(method(x, "__unqtListToDot__"))(items)  #302 (line in Coconut source)
    if _coconut_case_match_check_1 is False:  #303 (line in Coconut source)
        if TYPE_CHECKING:  #303 (line in Coconut source)
            _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #303 (line in Coconut source)
            _coconut.must_not_be_text(_coconut.matched_text((_coconut_case_match_to_1,)))  #303 (line in Coconut source)
        if (not TYPE_CHECKING and _coconut_type(_coconut_case_match_to_1) in _coconut_iterable_types or _coconut.isinstance(_coconut_case_match_to_1, _coconut.abc.Iterable) and (TYPE_CHECKING or _coconut.getattr(_coconut_case_match_to_1, "ndim", 1) != 0)):  #303 (line in Coconut source)
            _coconut_match_temp_11 = _coconut.list(_coconut_match_iterators_0.take(_coconut.iter(_coconut_case_match_to_1), _coconut_case_match_to_1)) if TYPE_CHECKING or _coconut_type(_coconut_case_match_to_1) is not _coconut.list else _coconut_case_match_to_1  #303 (line in Coconut source)
            if (_coconut.len(_coconut_match_temp_11) >= 1) and ((_coconut.isinstance)(_coconut_match_temp_11[0], float)):  #303 (line in Coconut source)
                _coconut_case_match_check_1 = True  #303 (line in Coconut source)
        if _coconut_case_match_check_1 and _coconut_match_iterators_0 and not TYPE_CHECKING:  #303 (line in Coconut source)
            _coconut_match_iterators_0.clear()  #303 (line in Coconut source)
        if _coconut_case_match_check_1 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_case_match_to_1, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_1, _coconut.list)) and (not _coconut.isinstance(_coconut_case_match_to_1, _coconut.abc.Sequence) or _coconut.isinstance(_coconut_case_match_to_1, _coconut.str_like_types))):  #303 (line in Coconut source)
            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case (_ `isinstance` float, *_)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #303 (line in Coconut source)
        if _coconut_case_match_check_1 is True:  #303 (line in Coconut source)
            if TYPE_CHECKING:  #303 (line in Coconut source)
                assert items is not None  #303 (line in Coconut source)
            return _coconut_tail_call_of(separated)(text(":"), map(unqtDot, items))  #304 (line in Coconut source)
    if _coconut_case_match_check_1 is False:  #305 (line in Coconut source)
        if _coconut_match_iterators_0 and not TYPE_CHECKING:  #305 (line in Coconut source)
            _coconut_match_iterators_0.clear()  #305 (line in Coconut source)
        return _coconut_tail_call_of(commaList)(map(unqtDot, items))  #306 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(unqtListToDot)  #292 (line in Coconut source)


@_coconut_tco  #309 (line in Coconut source)
def listToDot(xs: _coconut.typing.Iterable[T.Any]) -> DotCode:  #309 (line in Coconut source)
    """
    listToDot :: PrintDot a => [a] -> DotCode
    """  #312 (line in Coconut source)
    items = tuple(xs)  #313 (line in Coconut source)
    _coconut_case_match_to_2 = items  #314 (line in Coconut source)
    _coconut_case_match_check_2 = False  # type: _coconut.bool  #315 (line in Coconut source)
    if TYPE_CHECKING:  #315 (line in Coconut source)
        _coconut_case_match_to_2_orig = _coconut_case_match_to_2  #315 (line in Coconut source)
        _coconut.must_not_be_text(_coconut.matched_text((_coconut_case_match_to_2,)))  #315 (line in Coconut source)
        _coconut_match_set_name_x = _coconut.unmatched  #315 (line in Coconut source)
        x = _coconut.unmatched  #315 (line in Coconut source)
    if (not TYPE_CHECKING and _coconut_type(_coconut_case_match_to_2) in _coconut_iterable_types or _coconut.isinstance(_coconut_case_match_to_2, _coconut.abc.Iterable) and (TYPE_CHECKING or _coconut.getattr(_coconut_case_match_to_2, "ndim", 1) != 0)):  #315 (line in Coconut source)
        _coconut_match_temp_12 = _coconut.list(_coconut_case_match_to_2) if TYPE_CHECKING or _coconut_type(_coconut_case_match_to_2) is not _coconut.list else _coconut_case_match_to_2  #315 (line in Coconut source)
        if _coconut.len(_coconut_match_temp_12) >= 1:  #315 (line in Coconut source)
            _coconut_match_set_name_x = _coconut_match_temp_12[0]  #315 (line in Coconut source)
            _coconut_case_match_check_2 = True  #315 (line in Coconut source)
    if _coconut_case_match_check_2:  #315 (line in Coconut source)
        x = _coconut_match_set_name_x  #315 (line in Coconut source)
    if _coconut_case_match_check_2 and not ((defines)(x, "__listToDot__")):  #315 (line in Coconut source)
        _coconut_case_match_check_2 = False  #315 (line in Coconut source)

    if _coconut_case_match_check_2 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_case_match_to_2, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_2, _coconut.list)) and (not _coconut.isinstance(_coconut_case_match_to_2, _coconut.abc.Sequence) or _coconut.isinstance(_coconut_case_match_to_2, _coconut.str_like_types))):  #315 (line in Coconut source)
        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case (x, *_)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #315 (line in Coconut source)
    if _coconut_case_match_check_2 is True:  #315 (line in Coconut source)
        if TYPE_CHECKING:  #315 (line in Coconut source)
            assert items is not None  #315 (line in Coconut source)
            assert (defines)(x, "__listToDot__")  #315 (line in Coconut source)
        return _coconut_tail_call_of(method(x, "__listToDot__"))(items)  #316 (line in Coconut source)
    if _coconut_case_match_check_2 is False:  #317 (line in Coconut source)
        if TYPE_CHECKING:  #317 (line in Coconut source)
            _coconut_case_match_to_2 = _coconut_case_match_to_2_orig  #317 (line in Coconut source)
            _coconut.must_not_be_text(_coconut.matched_text((_coconut_case_match_to_2,)))  #317 (line in Coconut source)
            _coconut_match_set_name_x = _coconut.unmatched  #317 (line in Coconut source)
            x = _coconut.unmatched  #317 (line in Coconut source)
        if ((_coconut.isinstance(_coconut_case_match_to_2, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_2, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_2, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_case_match_to_2, "ndim", 1) != 0))) and (_coconut.len(_coconut_case_match_to_2) == 1) and ((_coconut.isinstance)(_coconut_case_match_to_2[0], float)):  #317 (line in Coconut source)
            _coconut_match_set_name_x = _coconut_case_match_to_2[0]  #317 (line in Coconut source)
            _coconut_case_match_check_2 = True  #317 (line in Coconut source)
        if _coconut_case_match_check_2:  #317 (line in Coconut source)
            x = _coconut_match_set_name_x  #317 (line in Coconut source)
        if _coconut_case_match_check_2 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_case_match_to_2, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_2, _coconut.list)) and _coconut.isinstance(_coconut_case_match_to_2, _coconut.str_like_types)):  #317 (line in Coconut source)
            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case (x `isinstance` float,)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #317 (line in Coconut source)
        if _coconut_case_match_check_2 is True:  #317 (line in Coconut source)
            return _coconut_tail_call_of(toDot)(x)  #318 (line in Coconut source)
    if _coconut_case_match_check_2 is False:  #319 (line in Coconut source)
        if TYPE_CHECKING:  #319 (line in Coconut source)
            x = _coconut_sentinel  #319 (line in Coconut source)
        return _coconut_tail_call_of(dquotes)(unqtListToDot(items))  #320 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(listToDot)  #309 (line in Coconut source)


@_coconut_tco  #323 (line in Coconut source)
def listToDotOr(xs: _coconut.typing.Sequence[T.Any]) -> DotCode:  #323 (line in Coconut source)
    """The code of a list of one thing as if it weren't in a list, or that of a longer list in quotes."""  #324 (line in Coconut source)
    if len(xs) == 1:  #325 (line in Coconut source)
        return _coconut_tail_call_of(toDot)(xs[0])  #325 (line in Coconut source)
    return _coconut_tail_call_of(dquotes)(unqtListToDot(xs))  #325 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(listToDotOr)  #323 (line in Coconut source)


@instance(Version)  #328 (line in Coconut source)
class _PrintVersion():  #329 (line in Coconut source)
    @_coconut_tco  #330 (line in Coconut source)
    def __unqtDot__(self) -> DotCode:  #330 (line in Coconut source)
        return _coconut_tail_call_of(separated)(text("."), (map)(unqtDot, self.versionBranch))  # type: ignore  #331 (line in Coconut source)


    @_coconut_tco  #333 (line in Coconut source)
    def __toDot__(self) -> DotCode:  #333 (line in Coconut source)
        return _coconut_tail_call_of((dquotes if len(self.versionBranch) > 2 else ident))(unqtDot(self))  # type: ignore  #334 (line in Coconut source)


    # Text:



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  # type: ignore  #334 (line in Coconut source)

@_coconut_tco  #340 (line in Coconut source)
def unqtText(s: str) -> DotCode:  #340 (line in Coconut source)
    return _coconut_tail_call_of(unqtDot)(s)  #340 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(unqtText)  #340 (line in Coconut source)


@_coconut_tco  #343 (line in Coconut source)
def dotText(s: str) -> DotCode:  #343 (line in Coconut source)
    return _coconut_tail_call_of(toDot)(s)  #343 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(dotText)  #343 (line in Coconut source)


@memoize(None)  #346 (line in Coconut source)
@_coconut_tco  #347 (line in Coconut source)
@_coconut_lazy_annotated  #347 (line in Coconut source)
def _escapable(chars: str) -> _re.Pattern[str]:  #347 (line in Coconut source)
    """
    What needs a backslash before it: quotes, chars, and backslashes, unless
    they're those of an escape that Graphviz knows.
    """  #351 (line in Coconut source)
    return _coconut_tail_call_of(_re.compile)(r'\\(?![NGETHLnlr])|[' + _re.escape('"' + chars) + "]")  #352 (line in Coconut source)



@_coconut_tco  #355 (line in Coconut source)
def _escaped(chars: str, s: str) -> str:  #355 (line in Coconut source)
    return _coconut_tail_call_of(_escapable(chars).sub(r"\\\g<0>", s).replace)("\n", "\\n")  #356 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_escaped)  #355 (line in Coconut source)


@_coconut_tco  #359 (line in Coconut source)
def unqtEscaped(chars: str, s: str) -> DotCode:  #359 (line in Coconut source)
    """
    unqtEscaped :: [Char] -> Text -> DotCode
    -- s with these characters escaped, as well as quotes and backslashes
    """  #363 (line in Coconut source)
    return _coconut_tail_call_of(text)(_escaped(chars, s))  #364 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(unqtEscaped)  #359 (line in Coconut source)


@_coconut_tco  #367 (line in Coconut source)
def printEscaped(chars: str, s: str) -> DotCode:  #367 (line in Coconut source)
    """
    printEscaped :: [Char] -> Text -> DotCode
    -- unqtEscaped, in quotes if they're needed
    """  #371 (line in Coconut source)
    _coconut_where_escaped_0 = _escaped(chars, s)  #373 (line in Coconut source)


    return _coconut_tail_call_of(addQuotes)(_coconut_where_escaped_0, text(_coconut_where_escaped_0))  #372 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(printEscaped)  #367 (line in Coconut source)


def _needs_quotes(s: str) -> bool:  #376 (line in Coconut source)
    return isKeyword(s) or not (isIDString(s) or isNumString(False, s))  #377 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_needs_quotes)  #376 (line in Coconut source)


@_coconut_tco  #380 (line in Coconut source)
def addQuotes(s: str, code: DotCode) -> DotCode:  #380 (line in Coconut source)
    """
    addQuotes :: Text -> DotCode -> DotCode
    -- code in quotes, if s would need them
    """  #384 (line in Coconut source)
    if _needs_quotes(s):  #385 (line in Coconut source)
        return _coconut_tail_call_of(dquotes)(code)  #385 (line in Coconut source)
    return code  #385 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(addQuotes)  #380 (line in Coconut source)


@_coconut_tco  #388 (line in Coconut source)
def commaDel(x: T.Any, y: T.Any) -> DotCode:  #388 (line in Coconut source)
    """
    commaDel :: (PrintDot a, PrintDot b) => a -> b -> DotCode
    """  #391 (line in Coconut source)
    return _coconut_tail_call_of(hcat)([unqtDot(x), text(","), unqtDot(y)])  #392 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(commaDel)  #388 (line in Coconut source)


@_coconut_tco  #395 (line in Coconut source)
def printField(name: str, value: T.Any) -> DotCode:  #395 (line in Coconut source)
    """
    printField :: PrintDot a => Text -> a -> DotCode
    """  #398 (line in Coconut source)
    return _coconut_tail_call_of(hcat)([text(name + "="), toDot(value)])  #399 (line in Coconut source)


# Color schemes:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(printField)  #395 (line in Coconut source)


@_coconut_tco  #405 (line in Coconut source)
def printColorScheme(sets: bool, scheme: ColorScheme) -> DotCode:  #405 (line in Coconut source)
    """
    printColorScheme :: Bool -> ColorScheme -> DotCode
    -- the scheme's name, which can also be what names of colors are in from then on
    """  #409 (line in Coconut source)
    _coconut_where_name_0 = _scheme_name(scheme)  #413 (line in Coconut source)


    if sets:  #411 (line in Coconut source)
        return _coconut_tail_call_of((asActionOf))(setColorScheme(scheme).__bind__(lambda _: _coconut_where_name_0), _coconut_where_name_0)  #411 (line in Coconut source)
    return _coconut_where_name_0  #411 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(printColorScheme)  #405 (line in Coconut source)


if TYPE_CHECKING:  #416 (line in Coconut source)
    @_coconut_tco  #416 (line in Coconut source)
    def _scheme_name(scheme: ColorScheme) -> DotCode:  #416 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_0() -> None:  #416 (line in Coconut source)
            if _coconut.isinstance(scheme, _coconut.unhandled_data_type(X11, 0)[0] or X11) or _coconut.isinstance(scheme, _coconut.unhandled_data_type(SVG, 0)[0] or SVG):  #416 (line in Coconut source)
                pass  #416 (line in Coconut source)
            elif _coconut.isinstance(scheme, _coconut.unhandled_data_type(Brewer, 1)[0] or Brewer):  #416 (line in Coconut source)
                _coconut.match_unhandled(scheme)  #416 (line in Coconut source)
                _coconut_exhaustiveness_field_0 = _coconut.data_fields_tuple(_coconut.fields_of(Brewer)(scheme))[0]  #416 (line in Coconut source)
                if _coconut.isinstance(_coconut_exhaustiveness_field_0, _coconut.unhandled_data_type(BScheme, 2)[0] or BScheme):  #416 (line in Coconut source)
                    pass  #416 (line in Coconut source)
                else:  #416 (line in Coconut source)
                    _coconut.match_must_be_total(_coconut_exhaustiveness_field_0)  #416 (line in Coconut source)
            else:  #416 (line in Coconut source)
                _coconut.match_must_be_total(scheme)  #416 (line in Coconut source)
        _coconut_case_fields_0 = _coconut_match_fields(None, X11, 'X11', 0)  # type: _coconut_matched_fields  #418 (line in Coconut source)
        _coconut_case_fields_1 = _coconut_match_fields(None, SVG, 'SVG', 0)  # type: _coconut_matched_fields  #419 (line in Coconut source)
        _coconut_case_fields_2 = _coconut_match_fields(None, Brewer, 'Brewer', 1)  # type: _coconut_matched_fields  #420 (line in Coconut source)
        _coconut_case_fields_3 = _coconut_match_fields(None, BScheme, 'BScheme', 2)  # type: _coconut_matched_fields  #420 (line in Coconut source)
        _coconut_case_instance_0 = _coconut.instance_of(X11, _coconut.typing.cast(X11, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #418 (line in Coconut source)
        if _coconut.is_instance(scheme, _coconut_case_instance_0):  #418 (line in Coconut source)
            return text("X11")  #418 (line in Coconut source)
        _coconut_case_instance_1 = _coconut.instance_of(SVG, _coconut.typing.cast(SVG, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #419 (line in Coconut source)
        if _coconut.is_instance(scheme, _coconut_case_instance_1):  #419 (line in Coconut source)
            return text("svg")  #419 (line in Coconut source)
        if _coconut.isinstance(scheme, Brewer) and _coconut.bool():  #420 (line in Coconut source)
            _coconut_case_item_2 = _coconut.data_fields_tuple(_coconut.fields_of(Brewer)(scheme))[0]  #420 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_2, BScheme)  #420 (line in Coconut source)
            name = _coconut.data_fields_tuple(_coconut.fields_of(BScheme)(_coconut_case_item_2))[0]  #420 (line in Coconut source)
            level = _coconut.data_fields_tuple(_coconut.fields_of(BScheme)(_coconut_case_item_2))[1]  #420 (line in Coconut source)
            return text(f"{type(name).__name__.lower()}{level}")  #420 (line in Coconut source)


        raise _coconut.NotImplementedError  #416 (line in Coconut source)
else:  #416 (line in Coconut source)
    @_coconut_tco  #416 (line in Coconut source)
    @_coconut_match_params('1 scheme', {"scheme": 'ColorScheme', "return": 'DotCode'})  #416 (line in Coconut source)
    def _scheme_name(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #416 (line in Coconut source)

        _coconut_match_check_2 = False  # type: _coconut.bool  #416 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #416 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #416 (line in Coconut source)
        if not _coconut_match_check_2:  #418 (line in Coconut source)
            if _coconut_match_args_len == 1:  #418 (line in Coconut source)
                _coconut_match_temp_13 = _coconut_match_args[0]  #418 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_13, X11 if TYPE_CHECKING or _coconut_type(X11) is _coconut_type else _coconut_checkable(X11)):  #418 (line in Coconut source)
                    _coconut_match_temp_14 = _coconut_match_fields(_coconut_match_temp_13, X11, 'X11', 0)  # type: _coconut_matched_fields  #418 (line in Coconut source)
                    if _coconut_match_temp_14 is not None:  #418 (line in Coconut source)
                        if not _coconut_match_kwargs:  #418 (line in Coconut source)
                            _coconut_match_check_2 = True  #418 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_14 is None:  #418 (line in Coconut source)
                        _coconut_match_check_2 = None  #418 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_13, X11, 'X11', 0, ())  #418 (line in Coconut source)
            if _coconut_match_check_2:  #418 (line in Coconut source)

                return _coconut_tail_call_of(text)("X11")  #418 (line in Coconut source)

        if not _coconut_match_check_2:  #419 (line in Coconut source)
            if _coconut_match_args_len == 1:  #419 (line in Coconut source)
                _coconut_match_temp_15 = _coconut_match_args[0]  #419 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_15, SVG if TYPE_CHECKING or _coconut_type(SVG) is _coconut_type else _coconut_checkable(SVG)):  #419 (line in Coconut source)
                    _coconut_match_temp_16 = _coconut_match_fields(_coconut_match_temp_15, SVG, 'SVG', 0)  # type: _coconut_matched_fields  #419 (line in Coconut source)
                    if _coconut_match_temp_16 is not None:  #419 (line in Coconut source)
                        if not _coconut_match_kwargs:  #419 (line in Coconut source)
                            _coconut_match_check_2 = True  #419 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_16 is None:  #419 (line in Coconut source)
                        _coconut_match_check_2 = None  #419 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_15, SVG, 'SVG', 0, ())  #419 (line in Coconut source)
            if _coconut_match_check_2:  #419 (line in Coconut source)

                return _coconut_tail_call_of(text)("svg")  #419 (line in Coconut source)

        if not _coconut_match_check_2:  #420 (line in Coconut source)
            if _coconut_match_args_len == 1:  #420 (line in Coconut source)
                _coconut_match_temp_17 = _coconut_match_args[0]  #420 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_17, Brewer if TYPE_CHECKING or _coconut_type(Brewer) is _coconut_type else _coconut_checkable(Brewer)):  #420 (line in Coconut source)
                    _coconut_match_temp_18 = _coconut_match_fields(_coconut_match_temp_17, Brewer, 'Brewer', 1)  # type: _coconut_matched_fields  #420 (line in Coconut source)
                    if _coconut_match_temp_18 is not None:  #420 (line in Coconut source)
                        _coconut_match_temp_19 = _coconut_match_temp_18[0]  #420 (line in Coconut source)
                        if _coconut.isinstance(_coconut_match_temp_19, BScheme if TYPE_CHECKING or _coconut_type(BScheme) is _coconut_type else _coconut_checkable(BScheme)):  #420 (line in Coconut source)
                            _coconut_match_temp_20 = _coconut_match_fields(_coconut_match_temp_19, BScheme, 'BScheme', 2)  # type: _coconut_matched_fields  #420 (line in Coconut source)
                            if _coconut_match_temp_20 is not None:  #420 (line in Coconut source)
                                _coconut_match_set_name_name = _coconut_match_temp_20[0]  #420 (line in Coconut source)
                                _coconut_match_set_name_level = _coconut_match_temp_20[1]  #420 (line in Coconut source)
                                if not _coconut_match_kwargs:  #420 (line in Coconut source)
                                    _coconut_match_check_2 = True  #420 (line in Coconut source)
                            elif not TYPE_CHECKING and _coconut_match_temp_20 is None:  #420 (line in Coconut source)
                                _coconut_match_check_2 = None  #420 (line in Coconut source)
                                _coconut_match_left_out_0 = (_coconut_match_temp_19, BScheme, 'BScheme', 2, ())  #420 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_18 is None:  #420 (line in Coconut source)
                        _coconut_match_check_2 = None  #420 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_17, Brewer, 'Brewer', 1, ())  #420 (line in Coconut source)
            if _coconut_match_check_2:  #420 (line in Coconut source)
                name = _coconut_match_set_name_name  #420 (line in Coconut source)
                level = _coconut_match_set_name_level  #420 (line in Coconut source)

                return _coconut_tail_call_of(text)(f"{type(name).__name__.lower()}{level}")  #420 (line in Coconut source)



        if not _coconut_match_check_2:  #416 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _scheme_name', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_2 is None and _coconut_match_left_out_0)  #416 (line in Coconut source)




@instance(ColorScheme)  #423 (line in Coconut source)
class _PrintColorScheme():  #424 (line in Coconut source)
    @_coconut_tco  # type: ignore  #425 (line in Coconut source)
    def __unqtDot__(self) -> DotCode:  # type: ignore  #425 (line in Coconut source)
        return _coconut_tail_call_of(printColorScheme)(True, self)  # type: ignore  #425 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  # type: ignore  #425 (line in Coconut source)

@instance(BrewerName)  #428 (line in Coconut source)
class _PrintBrewerName():  #429 (line in Coconut source)
    @_coconut_tco  #430 (line in Coconut source)
    def __unqtDot__(self) -> DotCode:  #430 (line in Coconut source)
        return _coconut_tail_call_of(text)(type(self).__name__.lower())  #430 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #430 (line in Coconut source)

__all__ = [  #433 (line in Coconut source)
    "DotCodeM",  #434 (line in Coconut source)
    "DotCode",  #435 (line in Coconut source)
    "emptyCode",  #436 (line in Coconut source)
    "text",  #437 (line in Coconut source)
    "char",  #438 (line in Coconut source)
    "hcat",  #439 (line in Coconut source)
    "hsep",  #440 (line in Coconut source)
    "vcat",  #441 (line in Coconut source)
    "vcatFitting",  #442 (line in Coconut source)
    "align",  #443 (line in Coconut source)
    "indent",  #444 (line in Coconut source)
    "punctuate",  #445 (line in Coconut source)
    "separated",  #446 (line in Coconut source)
    "commaList",  #447 (line in Coconut source)
    "wrap",  #448 (line in Coconut source)
    "dquotes",  #449 (line in Coconut source)
    "parens",  #450 (line in Coconut source)
    "braces",  #451 (line in Coconut source)
    "angled",  #452 (line in Coconut source)
    "runDotCode",  #453 (line in Coconut source)
    "renderDot",  #454 (line in Coconut source)
    "renderDotCompact",  #455 (line in Coconut source)
    "unqtDot",  #456 (line in Coconut source)
    "toDot",  #457 (line in Coconut source)
    "printIt",  #458 (line in Coconut source)
    "unqtListToDot",  #459 (line in Coconut source)
    "listToDot",  #460 (line in Coconut source)
    "listToDotOr",  #461 (line in Coconut source)
    "unqtText",  #462 (line in Coconut source)
    "dotText",  #463 (line in Coconut source)
    "unqtEscaped",  #464 (line in Coconut source)
    "printEscaped",  #465 (line in Coconut source)
    "addQuotes",  #466 (line in Coconut source)
    "commaDel",  #467 (line in Coconut source)
    "printField",  #468 (line in Coconut source)
    "printColorScheme"]  #469 (line in Coconut source)
