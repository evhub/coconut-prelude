#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x3a9e534e

# Compiled with Coconut version 3.4.0-post_dev144
# This file was compiled from ../../../../prelude-source/System/Console/Haskeline/LineState.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
System.Console.Haskeline.LineState: the states that a line can be in while
it's edited, and functions that edit it.

A line is made of graphemes: characters with the combining characters that
follow them, which the cursor moves over as one. (A grapheme that's an
escape sequence, which goes from "\\x1b" to "\\x02" in a prompt, takes up no
room on the screen.)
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



import re as _re  #11 (line in Coconut source)
if TYPE_CHECKING:  #12 (line in Coconut source)
    import typing as T  #12 (line in Coconut source)
else:  #12 (line in Coconut source)
    try:  #12 (line in Coconut source)
        T = _coconut.typing  #12 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #12 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #12 (line in Coconut source)
import unicodedata as _unicodedata  #13 (line in Coconut source)
from functools import partial  #14 (line in Coconut source)

from prelude.base.types import Maybe  #16 (line in Coconut source)
from prelude.Data.List import groupBy  #17 (line in Coconut source)
from prelude.Text.Megaparsec.Unicode import charLength  #18 (line in Coconut source)

if TYPE_CHECKING:  #20 (line in Coconut source)
    Grapheme = _coconut.TypeAliasType("Grapheme", 'str')  # type: _coconut.typing.TypeAlias  #20 (line in Coconut source)
else:  #20 (line in Coconut source)
    Grapheme = _coconut_type_alias('Grapheme', 'str', _coconut.globals())  #20 (line in Coconut source)

if TYPE_CHECKING:  #21 (line in Coconut source)
    Graphemes = _coconut.TypeAliasType("Graphemes", 'T.Tuple[str, ...]')  # type: _coconut.typing.TypeAlias  #21 (line in Coconut source)
else:  #21 (line in Coconut source)
    Graphemes = _coconut_type_alias('Graphemes', 'T.Tuple[str, ...]', _coconut.globals())  #21 (line in Coconut source)

if TYPE_CHECKING:  #22 (line in Coconut source)
    Prefix = _coconut.TypeAliasType("Prefix", 'Graphemes')  # type: _coconut.typing.TypeAlias  #22 (line in Coconut source)
else:  #22 (line in Coconut source)
    Prefix = _coconut_type_alias('Prefix', 'Graphemes', _coconut.globals())  #22 (line in Coconut source)

if TYPE_CHECKING:  #23 (line in Coconut source)
    LineChars = _coconut.TypeAliasType("LineChars", '(_coconut.typing.Tuple[Graphemes, Graphemes])')  # type: _coconut.typing.TypeAlias  #23 (line in Coconut source)
else:  #23 (line in Coconut source)
    LineChars = _coconut_type_alias('LineChars', '(_coconut.typing.Tuple[Graphemes, Graphemes])', _coconut.globals())  #23 (line in Coconut source)



# Graphemes:


def _is_combining(c: str) -> bool:  #29 (line in Coconut source)
    return _unicodedata.category(c) == "Mn"  #29 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_is_combining)  #29 (line in Coconut source)


def _clusters(text: str) -> _coconut.typing.Iterable[str]:  #32 (line in Coconut source)
    return map(  #33 (line in Coconut source)
        str,  #34 (line in Coconut source)
        groupBy(  #35 (line in Coconut source)
            lambda _, c: _is_combining(c),  #36 (line in Coconut source)
            text.lstrip("".join(filter(_is_combining, set(text))))))  #37 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_clusters)  #32 (line in Coconut source)


def stringToGraphemes(text: str) -> Graphemes:  #42 (line in Coconut source)
    """
    stringToGraphemes :: String -> [Grapheme]
    """  #45 (line in Coconut source)
    return (  #46 (line in Coconut source)
        *_clusters(text),  #47 (line in Coconut source)
        ) if "\x1b" not in text else tuple(  #48 (line in Coconut source)
        (cluster  #49 (line in Coconut source)
        for i,  #50 (line in Coconut source)
        piece in enumerate(_re.split(r"(\x1b[^\x02]*)\x02", text.replace("\x01", "")))  #51 (line in Coconut source)
        for cluster in ([piece,] if i % 2 else _clusters(piece))))  #52 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(stringToGraphemes)  #42 (line in Coconut source)


def graphemesToString(graphemes: _coconut.typing.Iterable[str]) -> str:  #56 (line in Coconut source)
    """
    graphemesToString :: [Grapheme] -> String
    """  #59 (line in Coconut source)
    return "".join(graphemes)  #60 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(graphemesToString)  #56 (line in Coconut source)


def baseChar(grapheme: str) -> str:  #63 (line in Coconut source)
    """
    baseChar :: Grapheme -> Char
    """  #66 (line in Coconut source)
    return grapheme[0]  #67 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(baseChar)  #63 (line in Coconut source)


def mapBaseChars(func: _coconut.typing.Callable[[str], str], graphemes: _coconut.typing.Iterable[str]) -> Graphemes:  #70 (line in Coconut source)
    """
    mapBaseChars :: (Char -> Char) -> [Grapheme] -> [Grapheme]
    """  #73 (line in Coconut source)
    return tuple((func(x[0]) + x[1:] for x in graphemes))  #74 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(mapBaseChars)  #70 (line in Coconut source)


if TYPE_CHECKING:  #77 (line in Coconut source)
    @_coconut_tco  #77 (line in Coconut source)
    def graphemeWidth(grapheme: str) -> int:  #77 (line in Coconut source)
        """
    graphemeWidth :: Grapheme -> Int
    -- how many columns it takes up
    """  #77 (line in Coconut source)

        _coconut_case_item_0 = grapheme  #83 (line in Coconut source)
        if _coconut.bool():  #83 (line in Coconut source)
            return 0  #83 (line in Coconut source)
        return charLength(grapheme[0])  #84 (line in Coconut source)


# States:


else:  #77 (line in Coconut source)
    @_coconut_tco  #77 (line in Coconut source)
    @_coconut_match_params('0 grapheme', {"grapheme": 'str', "return": 'int'})  #77 (line in Coconut source)
    def graphemeWidth(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #77 (line in Coconut source)
        """
    graphemeWidth :: Grapheme -> Int
    -- how many columns it takes up
    """  #77 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #77 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #77 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #77 (line in Coconut source)
        if not _coconut_match_check_0:  #83 (line in Coconut source)
            if _coconut_match_args_len == 1:  #83 (line in Coconut source)
                if (_coconut.isinstance(_coconut_match_args[0], _coconut.str)) and (_coconut.len(_coconut_match_args[0]) >= 1) and (_coconut_match_args[0].startswith("\x1b")):  #83 (line in Coconut source)
                    if not _coconut_match_kwargs:  #83 (line in Coconut source)
                        _coconut_match_check_0 = True  #83 (line in Coconut source)
            if _coconut_match_check_0:  #83 (line in Coconut source)

                return 0  #83 (line in Coconut source)

        if not _coconut_match_check_0:  #84 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("grapheme" in _coconut_match_kwargs)):  #84 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("grapheme")  #84 (line in Coconut source)
                _coconut_match_set_name_grapheme = _coconut_match_temp_0  #84 (line in Coconut source)
                if not _coconut_match_kwargs:  #84 (line in Coconut source)
                    _coconut_match_check_0 = True  #84 (line in Coconut source)
            if _coconut_match_check_0:  #84 (line in Coconut source)
                grapheme = _coconut_match_set_name_grapheme  #84 (line in Coconut source)

                return _coconut_tail_call_of(charLength)(grapheme[0])  #84 (line in Coconut source)






        if _coconut_match_check_0 is False:  #77 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def graphemeWidth', _coconut_match_args, _coconut_match_kwargs)  #77 (line in Coconut source)




class LineState(T.Protocol):  #90 (line in Coconut source)
    """
    class LineState s where
        beforeCursor :: Prefix -> s -> [Grapheme]  -- what's to the left of the cursor, after a prefix (the prompt)
        afterCursor :: s -> [Grapheme]             -- what's under and to the right of it
    """  #95 (line in Coconut source)
    def beforeCursor(self, prefix: Prefix, /) -> Graphemes:  #96 (line in Coconut source)
        ...  #96 (line in Coconut source)


    def afterCursor(self) -> Graphemes:  #98 (line in Coconut source)
        ...  #98 (line in Coconut source)



    if not TYPE_CHECKING:  # type: ignore[misc, unused-ignore]  #98 (line in Coconut source)
        _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #98 (line in Coconut source)

def lineChars(prefix: Prefix, state: LineState) -> LineChars:  #101 (line in Coconut source)
    """
    lineChars :: LineState s => Prefix -> s -> LineChars
    """  #104 (line in Coconut source)
    return (state.beforeCursor(prefix), state.afterCursor())  #105 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(lineChars)  #101 (line in Coconut source)


class InsertMode(_coconut.NamedTuple("InsertMode", [("before", 'Graphemes'), ("after", 'Graphemes')])):  #108 (line in Coconut source)
    """
    data InsertMode = IMode [Grapheme] [Grapheme] deriving (Show, Eq)
    -- the cursor is between two graphemes (here, both parts of the line
    --  are in order)
    """  #113 (line in Coconut source)
    __slots__ = ()  #108 (line in Coconut source)
    _coconut_is_data = True  #108 (line in Coconut source)
    __match_args__ = ('before', 'after')  #108 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #108 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #108 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #108 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #108 (line in Coconut source)
    def __eq__(self, other):  #108 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #108 (line in Coconut source)
    def __hash__(self):  #108 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #108 (line in Coconut source)
    if not TYPE_CHECKING:  #108 (line in Coconut source)
        before: Graphemes  #108 (line in Coconut source)
        after: Graphemes  #108 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #108 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #108 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #108 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #108 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #108 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (before, after,) = _coconut.data_field_getters(2)  #108 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #108 (line in Coconut source)
    def __new__(cls, before: Graphemes=(), after: Graphemes=()):  #108 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (before, after))  #108 (line in Coconut source)
    if not TYPE_CHECKING:  #108 (line in Coconut source)
        _coconut_data_defaults = {0: __new__.__defaults__[0], 1: __new__.__defaults__[1]}  #108 (line in Coconut source)
        _field_defaults = {"before": __new__.__defaults__[0], "after": __new__.__defaults__[1]}  #108 (line in Coconut source)

    def beforeCursor(self, prefix: Prefix) -> Graphemes:  #114 (line in Coconut source)
        return prefix + self.before  #114 (line in Coconut source)


    def afterCursor(self) -> Graphemes:  #116 (line in Coconut source)
        return self.after  #116 (line in Coconut source)


    @_coconut_tco  #118 (line in Coconut source)
    def toResult(self) -> str:  #118 (line in Coconut source)
        return _coconut_tail_call_of(graphemesToString)(self.before + self.after)  #118 (line in Coconut source)


    def save(self) -> InsertMode:  #120 (line in Coconut source)
        return self  #120 (line in Coconut source)


    def restore(self, saved: InsertMode) -> InsertMode:  #122 (line in Coconut source)
        return saved  #122 (line in Coconut source)


    def goLeft(self) -> InsertMode:  #124 (line in Coconut source)
        return InsertMode(  #124 (line in Coconut source)
            self.before[:-1], self.before[-1:] + self.after)  #125 (line in Coconut source)


    def goRight(self) -> InsertMode:  #128 (line in Coconut source)
        return InsertMode(  #128 (line in Coconut source)
            self.before + self.after[:1], self.after[1:])  #129 (line in Coconut source)


    def moveToStart(self) -> InsertMode:  #132 (line in Coconut source)
        return InsertMode((), self.before + self.after)  #132 (line in Coconut source)


    def moveToEnd(self) -> InsertMode:  #134 (line in Coconut source)
        return InsertMode(self.before + self.after, ())  #134 (line in Coconut source)


    #: emptyIM :: InsertMode

    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('before', 'after'))  #134 (line in Coconut source)

emptyIM = InsertMode()  #138 (line in Coconut source)


class CommandMode(_coconut.NamedTuple("CommandMode", [("before", 'Graphemes'), ("after", 'Graphemes')])):  #141 (line in Coconut source)
    """
    data CommandMode = CMode [Grapheme] Grapheme [Grapheme] | CEmpty deriving Show
    -- the cursor is on a grapheme, the first one in after, which is only
    --  empty if the line is
    """  #146 (line in Coconut source)
    __slots__ = ()  #141 (line in Coconut source)
    _coconut_is_data = True  #141 (line in Coconut source)
    __match_args__ = ('before', 'after')  #141 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #141 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #141 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #141 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #141 (line in Coconut source)
    def __eq__(self, other):  #141 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #141 (line in Coconut source)
    def __hash__(self):  #141 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #141 (line in Coconut source)
    if not TYPE_CHECKING:  #141 (line in Coconut source)
        before: Graphemes  #141 (line in Coconut source)
        after: Graphemes  #141 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #141 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #141 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #141 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #141 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #141 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (before, after,) = _coconut.data_field_getters(2)  #141 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #141 (line in Coconut source)
    def __new__(cls, before: Graphemes=(), after: Graphemes=()):  #141 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (before, after))  #141 (line in Coconut source)
    if not TYPE_CHECKING:  #141 (line in Coconut source)
        _coconut_data_defaults = {0: __new__.__defaults__[0], 1: __new__.__defaults__[1]}  #141 (line in Coconut source)
        _field_defaults = {"before": __new__.__defaults__[0], "after": __new__.__defaults__[1]}  #141 (line in Coconut source)

    def beforeCursor(self, prefix: Prefix) -> Graphemes:  #147 (line in Coconut source)
        return prefix + self.before  #147 (line in Coconut source)


    def afterCursor(self) -> Graphemes:  #149 (line in Coconut source)
        return self.after  #149 (line in Coconut source)


    @_coconut_tco  #151 (line in Coconut source)
    def toResult(self) -> str:  #151 (line in Coconut source)
        return _coconut_tail_call_of(graphemesToString)(self.before + self.after)  #151 (line in Coconut source)


    @_coconut_tco  #153 (line in Coconut source)
    def save(self) -> InsertMode:  #153 (line in Coconut source)
        return _coconut_tail_call_of(insertFromCommandMode)(self)  #153 (line in Coconut source)


    @_coconut_tco  #155 (line in Coconut source)
    def restore(self, saved: InsertMode) -> CommandMode:  #155 (line in Coconut source)
        return _coconut_tail_call_of(enterCommandModeRight)(saved)  #155 (line in Coconut source)


    def goLeft(self) -> CommandMode:  #157 (line in Coconut source)
        return CommandMode(  #157 (line in Coconut source)
            self.before[:-1], self.before[-1:] + self.after)  #158 (line in Coconut source)


    def goRight(self) -> CommandMode:  #161 (line in Coconut source)
        return (CommandMode(self.before + self.after[:1], self.after[1:])  #162 (line in Coconut source)
            if len(self.after) > 1  #163 (line in Coconut source)
            else self)  #164 (line in Coconut source)


    def moveToStart(self) -> CommandMode:  #167 (line in Coconut source)
        return CommandMode((), self.before + self.after)  #167 (line in Coconut source)


    @_coconut_tco  #169 (line in Coconut source)
    def moveToEnd(self) -> CommandMode:  #169 (line in Coconut source)
        return _coconut_tail_call_of(enterCommandModeRight)(self.save().moveToEnd())  #169 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('before', 'after'))  #169 (line in Coconut source)

def listSave(state: T.Any) -> Graphemes:  #172 (line in Coconut source)
    """
    listSave :: Save s => s -> [Grapheme]
    """  #175 (line in Coconut source)
    return (lambda im: im.before + im.after)(state.save())  #176 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(listSave)  #172 (line in Coconut source)


@_coconut_tco  #179 (line in Coconut source)
def listRestore(state: T.Any, line: Graphemes) -> T.Any:  #179 (line in Coconut source)
    """
    listRestore :: Save s => [Grapheme] -> s
    -- a line with the cursor at its end, in the same mode as state
    """  #183 (line in Coconut source)
    return _coconut_tail_call_of(state.restore)(InsertMode(line))  #184 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(listRestore)  #179 (line in Coconut source)


_coconut_typevar_S_0 = _coconut.typing.TypeVar("_coconut_typevar_S_0", infer_variance=True)  #187 (line in Coconut source)

def goLeft(state: _coconut_typevar_S_0) -> _coconut_typevar_S_0:  #187 (line in Coconut source)
    """
    goLeft :: Move s => s -> s
    """  #190 (line in Coconut source)
    return T.cast(T.Any, state).goLeft()  #191 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(goLeft)  #187 (line in Coconut source)


_coconut_typevar_S_1 = _coconut.typing.TypeVar("_coconut_typevar_S_1", infer_variance=True)  #194 (line in Coconut source)

def goRight(state: _coconut_typevar_S_1) -> _coconut_typevar_S_1:  #194 (line in Coconut source)
    """
    goRight :: Move s => s -> s
    """  #197 (line in Coconut source)
    return T.cast(T.Any, state).goRight()  #198 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(goRight)  #194 (line in Coconut source)


_coconut_typevar_S_2 = _coconut.typing.TypeVar("_coconut_typevar_S_2", infer_variance=True)  #201 (line in Coconut source)

def moveToStart(state: _coconut_typevar_S_2) -> _coconut_typevar_S_2:  #201 (line in Coconut source)
    """
    moveToStart :: Move s => s -> s
    """  #204 (line in Coconut source)
    return T.cast(T.Any, state).moveToStart()  #205 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(moveToStart)  #201 (line in Coconut source)


_coconut_typevar_S_3 = _coconut.typing.TypeVar("_coconut_typevar_S_3", infer_variance=True)  #208 (line in Coconut source)

def moveToEnd(state: _coconut_typevar_S_3) -> _coconut_typevar_S_3:  #208 (line in Coconut source)
    """
    moveToEnd :: Move s => s -> s
    """  #211 (line in Coconut source)
    return T.cast(T.Any, state).moveToEnd()  #212 (line in Coconut source)


# Editing in InsertMode:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(moveToEnd)  #208 (line in Coconut source)


def insertGraphemes(graphemes: Graphemes, im: InsertMode) -> InsertMode:  #218 (line in Coconut source)
    """
    insertGraphemes :: [Grapheme] -> InsertMode -> InsertMode
    """  #221 (line in Coconut source)
    return InsertMode(im.before + graphemes, im.after)  #222 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(insertGraphemes)  #218 (line in Coconut source)


@_coconut_tco  #225 (line in Coconut source)
def insertString(text: str, im: InsertMode) -> InsertMode:  #225 (line in Coconut source)
    """
    insertString :: String -> InsertMode -> InsertMode
    """  #228 (line in Coconut source)
    return _coconut_tail_call_of(insertGraphemes)(stringToGraphemes(text), im)  #229 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(insertString)  #225 (line in Coconut source)


if TYPE_CHECKING:  #232 (line in Coconut source)
    def insertChar(c: str, im: InsertMode) -> InsertMode:  #232 (line in Coconut source)
        """
    insertChar :: Char -> InsertMode -> InsertMode
    -- (a combining character goes on the grapheme before it)
    """  #232 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_0() -> None:  #232 (line in Coconut source)
            if _coconut.isinstance(im, InsertMode):  #232 (line in Coconut source)
                pass  #232 (line in Coconut source)
            else:  #232 (line in Coconut source)
                _coconut.match_must_be_total(im)  #232 (line in Coconut source)
        if _coconut.isinstance(im, InsertMode) and _coconut.isinstance(im.before, _coconut.abc.Sequence) and not _coconut.isinstance(im.before, (_coconut.str, _coconut.bytes)) and _coconut.len(im.before) >= 1 and _coconut.bool():  #238 (line in Coconut source)
            x = im.before[-1]  # pyright: ignore[reportGeneralTypeIssues]  #238 (line in Coconut source)
            _coconut_case_xs_0 = _coconut.list(im.before)[0:-1]  #238 (line in Coconut source)
            _coconut_case_ys_0 = im.after  #238 (line in Coconut source)
            if _is_combining(c):  #238 (line in Coconut source)
                return InsertMode((*_coconut_case_xs_0, x + c), _coconut_case_ys_0)  #238 (line in Coconut source)
        if _is_combining(c):  #239 (line in Coconut source)
            return im  #239 (line in Coconut source)
        if _coconut.isinstance(im, InsertMode):  #240 (line in Coconut source)
            _coconut_case_xs_1 = im.before  #240 (line in Coconut source)
            _coconut_case_ys_1 = im.after  #240 (line in Coconut source)
            return InsertMode((*_coconut_case_xs_1, c), _coconut_case_ys_1)  #240 (line in Coconut source)


        raise _coconut.NotImplementedError  #232 (line in Coconut source)
else:  #232 (line in Coconut source)
    @_coconut_match_params('0 c, im', {"c": 'str', "im": 'InsertMode', "return": 'InsertMode'})  #232 (line in Coconut source)
    def insertChar(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #232 (line in Coconut source)
        """
    insertChar :: Char -> InsertMode -> InsertMode
    -- (a combining character goes on the grapheme before it)
    """  #232 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #232 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #232 (line in Coconut source)

        _coconut_match_iterators_0 = _coconut_match_iterators()  #232 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #232 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #232 (line in Coconut source)
        if not _coconut_match_check_1:  #238 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("c" not in _coconut_match_kwargs):  #238 (line in Coconut source)
                _coconut_match_set_name_c = _coconut_match_args[0]  #238 (line in Coconut source)
                _coconut_match_temp_1 = _coconut_match_args[1]  #238 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_1, InsertMode):  #238 (line in Coconut source)
                    _coconut_match_temp_2 = _coconut_match_temp_1 if _coconut_type(_coconut_match_temp_1) is InsertMode and _coconut.len(_coconut_match_temp_1) == 2 else _coconut_match_data_fields(_coconut_match_temp_1, InsertMode, 'InsertMode', 2)  #238 (line in Coconut source)
                    if _coconut_match_temp_2 is not None:  #238 (line in Coconut source)
                        _coconut_match_temp_3 = _coconut_match_temp_2[0]  #238 (line in Coconut source)
                        _coconut_match_set_name_ys = _coconut_match_temp_2[1]  #238 (line in Coconut source)
                        if (not TYPE_CHECKING and _coconut_type(_coconut_match_temp_3) in _coconut_iterable_types or _coconut.isinstance(_coconut_match_temp_3, _coconut.abc.Iterable) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_3, "ndim", 1) != 0)):  #238 (line in Coconut source)
                            _coconut_match_temp_4 = _coconut.list(_coconut_match_iterators_0.take(_coconut.iter(_coconut_match_temp_3), _coconut_match_temp_3)) if TYPE_CHECKING or _coconut_type(_coconut_match_temp_3) is not _coconut.list else _coconut_match_temp_3  #238 (line in Coconut source)
                            if _coconut.len(_coconut_match_temp_4) >= 1:  #238 (line in Coconut source)
                                _coconut_match_set_name_x = _coconut_match_temp_4[-1]  #238 (line in Coconut source)
                                _coconut_match_temp_5 = _coconut_match_temp_4[:-1]  #238 (line in Coconut source)
                                _coconut_match_set_name_xs = _coconut_match_temp_5  #238 (line in Coconut source)
                                if not _coconut_match_kwargs:  #238 (line in Coconut source)
                                    _coconut_match_check_1 = True  #238 (line in Coconut source)
            if _coconut_match_check_1:  #238 (line in Coconut source)
                c = _coconut_match_set_name_c  #238 (line in Coconut source)
                x = _coconut_match_set_name_x  #238 (line in Coconut source)
                xs = _coconut_match_set_name_xs  #238 (line in Coconut source)
                ys = _coconut_match_set_name_ys  #238 (line in Coconut source)
                if _is_combining(c):  #238 (line in Coconut source)
                    if _coconut_match_iterators_0 and not TYPE_CHECKING:  #238 (line in Coconut source)
                        _coconut_match_iterators_0.clear()  #238 (line in Coconut source)
                    if _coconut_match_check_1 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_3, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_3, _coconut.list)) and (not _coconut.isinstance(_coconut_match_temp_3, _coconut.abc.Sequence) or _coconut.isinstance(_coconut_match_temp_3, _coconut.str_like_types))):  #238 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case(c, InsertMode((*xs, x), ys) if _is_combining(c))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #238 (line in Coconut source)

                    return InsertMode((*xs, x + c), ys)  #238 (line in Coconut source)
                else:  #238 (line in Coconut source)
                    _coconut_match_check_1 = False  #238 (line in Coconut source)

        if not _coconut_match_check_1:  #239 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #239 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("c" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("im" in _coconut_match_kwargs)):  #239 (line in Coconut source)
                _coconut_match_temp_6 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("c")  #239 (line in Coconut source)
                _coconut_match_temp_7 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("im")  #239 (line in Coconut source)
                _coconut_match_set_name_c = _coconut_match_temp_6  #239 (line in Coconut source)
                _coconut_match_set_name_im = _coconut_match_temp_7  #239 (line in Coconut source)
                if not _coconut_match_kwargs:  #239 (line in Coconut source)
                    _coconut_match_check_1 = True  #239 (line in Coconut source)
            if _coconut_match_check_1:  #239 (line in Coconut source)
                c = _coconut_match_set_name_c  #239 (line in Coconut source)
                im = _coconut_match_set_name_im  #239 (line in Coconut source)
                if _is_combining(c):  #239 (line in Coconut source)
                    if _coconut_match_iterators_0 and not TYPE_CHECKING:  #239 (line in Coconut source)
                        _coconut_match_iterators_0.clear()  #239 (line in Coconut source)

                    return im  #239 (line in Coconut source)
                else:  #239 (line in Coconut source)
                    _coconut_match_check_1 = False  #239 (line in Coconut source)

        if not _coconut_match_check_1:  #240 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #240 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("c" not in _coconut_match_kwargs):  #240 (line in Coconut source)
                _coconut_match_set_name_c = _coconut_match_args[0]  #240 (line in Coconut source)
                _coconut_match_temp_8 = _coconut_match_args[1]  #240 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_8, InsertMode):  #240 (line in Coconut source)
                    _coconut_match_temp_9 = _coconut_match_temp_8 if _coconut_type(_coconut_match_temp_8) is InsertMode and _coconut.len(_coconut_match_temp_8) == 2 else _coconut_match_data_fields(_coconut_match_temp_8, InsertMode, 'InsertMode', 2)  #240 (line in Coconut source)
                    if _coconut_match_temp_9 is not None:  #240 (line in Coconut source)
                        _coconut_match_set_name_xs = _coconut_match_temp_9[0]  #240 (line in Coconut source)
                        _coconut_match_set_name_ys = _coconut_match_temp_9[1]  #240 (line in Coconut source)
                        if not _coconut_match_kwargs:  #240 (line in Coconut source)
                            _coconut_match_check_1 = True  #240 (line in Coconut source)
            if _coconut_match_check_1:  #240 (line in Coconut source)
                c = _coconut_match_set_name_c  #240 (line in Coconut source)
                xs = _coconut_match_set_name_xs  #240 (line in Coconut source)
                ys = _coconut_match_set_name_ys  #240 (line in Coconut source)
                if _coconut_match_iterators_0 and not TYPE_CHECKING:  #240 (line in Coconut source)
                    xs, = _coconut_match_iterators_0.finish((0,), xs)  #240 (line in Coconut source)

                return InsertMode((*xs, c), ys)  #240 (line in Coconut source)



        if _coconut_match_check_1 is False:  #232 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def insertChar', _coconut_match_args, _coconut_match_kwargs)  #232 (line in Coconut source)




if TYPE_CHECKING:  #243 (line in Coconut source)
    @_coconut_tco  #243 (line in Coconut source)
    def replaceCharIM(c: str, im: InsertMode) -> InsertMode:  #243 (line in Coconut source)
        """
    replaceCharIM :: Char -> InsertMode -> InsertMode
    """  #243 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_1() -> None:  #243 (line in Coconut source)
            if _coconut.isinstance(im, InsertMode):  #243 (line in Coconut source)
                pass  #243 (line in Coconut source)
            else:  #243 (line in Coconut source)
                _coconut.match_must_be_total(im)  #243 (line in Coconut source)
        if _coconut.isinstance(im, InsertMode) and _coconut.isinstance(im.before, _coconut.abc.Sequence) and not _coconut.isinstance(im.before, (_coconut.str, _coconut.bytes)) and _coconut.len(im.before) == 0 and _coconut.isinstance(im.after, _coconut.abc.Sequence) and not _coconut.isinstance(im.after, (_coconut.str, _coconut.bytes)) and _coconut.len(im.after) >= 1 and _coconut.bool():  #248 (line in Coconut source)
            y = im.after[0]  # pyright: ignore[reportGeneralTypeIssues]  #248 (line in Coconut source)
            _coconut_case_ys_2 = _coconut.list(im.after)[1:]  #248 (line in Coconut source)
            if _is_combining(c):  #248 (line in Coconut source)
                return InsertMode((), (y + c, *_coconut_case_ys_2))  #248 (line in Coconut source)
        if _is_combining(c):  #249 (line in Coconut source)
            return insertChar(c, im)  #249 (line in Coconut source)
        if _coconut.isinstance(im, InsertMode):  #250 (line in Coconut source)
            xs = im.before  #250 (line in Coconut source)
            _coconut_case_ys_3 = im.after  #250 (line in Coconut source)
            return InsertMode((*xs, c), _coconut_case_ys_3[1:])  #250 (line in Coconut source)


        raise _coconut.NotImplementedError  #243 (line in Coconut source)
else:  #243 (line in Coconut source)
    @_coconut_tco  #243 (line in Coconut source)
    @_coconut_match_params('0 c, im', {"c": 'str', "im": 'InsertMode', "return": 'InsertMode'})  #243 (line in Coconut source)
    def replaceCharIM(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #243 (line in Coconut source)
        """
    replaceCharIM :: Char -> InsertMode -> InsertMode
    """  #243 (line in Coconut source)

        _coconut_match_check_2 = False  # type: _coconut.bool  #243 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #243 (line in Coconut source)

        _coconut_match_iterators_1 = _coconut_match_iterators()  #243 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #243 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #243 (line in Coconut source)
        if not _coconut_match_check_2:  #248 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("c" not in _coconut_match_kwargs):  #248 (line in Coconut source)
                _coconut_match_set_name_c = _coconut_match_args[0]  #248 (line in Coconut source)
                _coconut_match_temp_10 = _coconut_match_args[1]  #248 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_10, InsertMode):  #248 (line in Coconut source)
                    _coconut_match_temp_11 = _coconut_match_temp_10 if _coconut_type(_coconut_match_temp_10) is InsertMode and _coconut.len(_coconut_match_temp_10) == 2 else _coconut_match_data_fields(_coconut_match_temp_10, InsertMode, 'InsertMode', 2)  #248 (line in Coconut source)
                    if _coconut_match_temp_11 is not None:  #248 (line in Coconut source)
                        _coconut_match_temp_12 = _coconut_match_temp_11[0]  #248 (line in Coconut source)
                        _coconut_match_temp_13 = _coconut_match_temp_11[1]  #248 (line in Coconut source)
                        if ((_coconut.isinstance(_coconut_match_temp_12, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_12, _coconut.list) or _coconut.isinstance(_coconut_match_temp_12, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_12, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_12) == 0) and ((not TYPE_CHECKING and _coconut_type(_coconut_match_temp_13) in _coconut_iterable_types or _coconut.isinstance(_coconut_match_temp_13, _coconut.abc.Iterable) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_13, "ndim", 1) != 0))):  #248 (line in Coconut source)
                            _coconut_match_temp_14 = _coconut.list(_coconut_match_iterators_1.take(_coconut.iter(_coconut_match_temp_13), _coconut_match_temp_13)) if TYPE_CHECKING or _coconut_type(_coconut_match_temp_13) is not _coconut.list else _coconut_match_temp_13  #248 (line in Coconut source)
                            if _coconut.len(_coconut_match_temp_14) >= 1:  #248 (line in Coconut source)
                                _coconut_match_set_name_y = _coconut_match_temp_14[0]  #248 (line in Coconut source)
                                _coconut_match_temp_15 = _coconut_match_temp_14[1:]  #248 (line in Coconut source)
                                _coconut_match_set_name_ys = _coconut_match_temp_15  #248 (line in Coconut source)
                                if not _coconut_match_kwargs:  #248 (line in Coconut source)
                                    _coconut_match_check_2 = True  #248 (line in Coconut source)
            if _coconut_match_check_2:  #248 (line in Coconut source)
                c = _coconut_match_set_name_c  #248 (line in Coconut source)
                y = _coconut_match_set_name_y  #248 (line in Coconut source)
                ys = _coconut_match_set_name_ys  #248 (line in Coconut source)
                if _is_combining(c):  #248 (line in Coconut source)
                    if _coconut_match_iterators_1 and not TYPE_CHECKING:  #248 (line in Coconut source)
                        _coconut_match_iterators_1.clear()  #248 (line in Coconut source)
                    if _coconut_match_check_2 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_12, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_12, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_12, _coconut.str_like_types) or not (_coconut.isinstance(_coconut_match_temp_13, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_13, _coconut.list)) and (not _coconut.isinstance(_coconut_match_temp_13, _coconut.abc.Sequence) or _coconut.isinstance(_coconut_match_temp_13, _coconut.str_like_types))):  #248 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case(c, InsertMode((), (y, *ys)) if _is_combining(c))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #248 (line in Coconut source)

                    return InsertMode((), (y + c, *ys))  #248 (line in Coconut source)
                else:  #248 (line in Coconut source)
                    _coconut_match_check_2 = False  #248 (line in Coconut source)

        if not _coconut_match_check_2:  #249 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #249 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("c" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("im" in _coconut_match_kwargs)):  #249 (line in Coconut source)
                _coconut_match_temp_16 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("c")  #249 (line in Coconut source)
                _coconut_match_temp_17 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("im")  #249 (line in Coconut source)
                _coconut_match_set_name_c = _coconut_match_temp_16  #249 (line in Coconut source)
                _coconut_match_set_name_im = _coconut_match_temp_17  #249 (line in Coconut source)
                if not _coconut_match_kwargs:  #249 (line in Coconut source)
                    _coconut_match_check_2 = True  #249 (line in Coconut source)
            if _coconut_match_check_2:  #249 (line in Coconut source)
                c = _coconut_match_set_name_c  #249 (line in Coconut source)
                im = _coconut_match_set_name_im  #249 (line in Coconut source)
                if _is_combining(c):  #249 (line in Coconut source)
                    if _coconut_match_iterators_1 and not TYPE_CHECKING:  #249 (line in Coconut source)
                        _coconut_match_iterators_1.clear()  #249 (line in Coconut source)

                    return _coconut_tail_call_of(insertChar)(c, im)  #249 (line in Coconut source)
                else:  #249 (line in Coconut source)
                    _coconut_match_check_2 = False  #249 (line in Coconut source)

        if not _coconut_match_check_2:  #250 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #250 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("c" not in _coconut_match_kwargs):  #250 (line in Coconut source)
                _coconut_match_set_name_c = _coconut_match_args[0]  #250 (line in Coconut source)
                _coconut_match_temp_18 = _coconut_match_args[1]  #250 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_18, InsertMode):  #250 (line in Coconut source)
                    _coconut_match_temp_19 = _coconut_match_temp_18 if _coconut_type(_coconut_match_temp_18) is InsertMode and _coconut.len(_coconut_match_temp_18) == 2 else _coconut_match_data_fields(_coconut_match_temp_18, InsertMode, 'InsertMode', 2)  #250 (line in Coconut source)
                    if _coconut_match_temp_19 is not None:  #250 (line in Coconut source)
                        _coconut_match_set_name_xs = _coconut_match_temp_19[0]  #250 (line in Coconut source)
                        _coconut_match_set_name_ys = _coconut_match_temp_19[1]  #250 (line in Coconut source)
                        if not _coconut_match_kwargs:  #250 (line in Coconut source)
                            _coconut_match_check_2 = True  #250 (line in Coconut source)
            if _coconut_match_check_2:  #250 (line in Coconut source)
                c = _coconut_match_set_name_c  #250 (line in Coconut source)
                xs = _coconut_match_set_name_xs  #250 (line in Coconut source)
                ys = _coconut_match_set_name_ys  #250 (line in Coconut source)
                if _coconut_match_iterators_1 and not TYPE_CHECKING:  #250 (line in Coconut source)
                    ys, = _coconut_match_iterators_1.finish((0,), ys)  #250 (line in Coconut source)

                return InsertMode((*xs, c), ys[1:])  #250 (line in Coconut source)



        if _coconut_match_check_2 is False:  #243 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def replaceCharIM', _coconut_match_args, _coconut_match_kwargs)  #243 (line in Coconut source)




def deleteNext(im: InsertMode) -> InsertMode:  #253 (line in Coconut source)
    """
    deleteNext :: InsertMode -> InsertMode
    """  #256 (line in Coconut source)
    return InsertMode(im.before, im.after[1:])  #257 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(deleteNext)  #253 (line in Coconut source)


def deletePrev(im: InsertMode) -> InsertMode:  #260 (line in Coconut source)
    """
    deletePrev :: InsertMode -> InsertMode
    """  #263 (line in Coconut source)
    return InsertMode(im.before[:-1], im.after)  #264 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(deletePrev)  #260 (line in Coconut source)


@_coconut_tco  #267 (line in Coconut source)
def skipRight(pred: _coconut.typing.Callable[[str], bool], im: InsertMode) -> InsertMode:  #267 (line in Coconut source)
    """
    skipRight :: (Char -> Bool) -> InsertMode -> InsertMode
    """  #270 (line in Coconut source)
    while True:  #267 (line in Coconut source)
        if im.after and pred(baseChar(im.after[0])):  #271 (line in Coconut source)
            try:  #271 (line in Coconut source)
                _coconut_tre_check_0 = skipRight is _coconut_recursive_func_0  #271 (line in Coconut source)
            except _coconut.NameError:  #271 (line in Coconut source)
                _coconut_tre_check_0 = False  #271 (line in Coconut source)
            if not TYPE_CHECKING and _coconut_tre_check_0:  #271 (line in Coconut source)
                (pred, im,) = (pred, im.goRight(),)  #271 (line in Coconut source)
                continue  #271 (line in Coconut source)
            else:  #271 (line in Coconut source)
                return _coconut_tail_call_of(skipRight)(pred, im.goRight())  #271 (line in Coconut source)
        return im  #271 (line in Coconut source)
        return None  #267 (line in Coconut source)


_coconut_recursive_func_0 = skipRight  #267 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(skipRight)  #267 (line in Coconut source)


@_coconut_tco  #274 (line in Coconut source)
def skipLeft(pred: _coconut.typing.Callable[[str], bool], im: InsertMode) -> InsertMode:  #274 (line in Coconut source)
    """
    skipLeft :: (Char -> Bool) -> InsertMode -> InsertMode
    """  #277 (line in Coconut source)
    while True:  #274 (line in Coconut source)
        if im.before and pred(baseChar(im.before[-1])):  #278 (line in Coconut source)
            try:  #278 (line in Coconut source)
                _coconut_tre_check_0 = skipLeft is _coconut_recursive_func_1  #278 (line in Coconut source)
            except _coconut.NameError:  #278 (line in Coconut source)
                _coconut_tre_check_0 = False  #278 (line in Coconut source)
            if not TYPE_CHECKING and _coconut_tre_check_0:  #278 (line in Coconut source)
                (pred, im,) = (pred, im.goLeft(),)  #278 (line in Coconut source)
                continue  #278 (line in Coconut source)
            else:  #278 (line in Coconut source)
                return _coconut_tail_call_of(skipLeft)(pred, im.goLeft())  #278 (line in Coconut source)
        return im  #278 (line in Coconut source)
        return None  #274 (line in Coconut source)


_coconut_recursive_func_1 = skipLeft  #274 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(skipLeft)  #274 (line in Coconut source)


if TYPE_CHECKING:  #281 (line in Coconut source)
    def transposeChars(im: InsertMode) -> InsertMode:  #281 (line in Coconut source)
        """
    transposeChars :: InsertMode -> InsertMode
    """  #281 (line in Coconut source)

        if _coconut.isinstance(im, InsertMode) and _coconut.isinstance(im.before, _coconut.abc.Sequence) and not _coconut.isinstance(im.before, (_coconut.str, _coconut.bytes)) and _coconut.len(im.before) >= 1 and _coconut.isinstance(im.after, _coconut.abc.Sequence) and not _coconut.isinstance(im.after, (_coconut.str, _coconut.bytes)) and _coconut.len(im.after) >= 1 and _coconut.bool():  #286 (line in Coconut source)
            _coconut_case_x_0 = im.before[-1]  # pyright: ignore[reportGeneralTypeIssues]  #286 (line in Coconut source)
            _coconut_case_xs_2 = _coconut.list(im.before)[0:-1]  #286 (line in Coconut source)
            _coconut_case_y_0 = im.after[0]  # pyright: ignore[reportGeneralTypeIssues]  #286 (line in Coconut source)
            ys = _coconut.list(im.after)[1:]  #286 (line in Coconut source)
            return InsertMode((*_coconut_case_xs_2, _coconut_case_y_0, _coconut_case_x_0), tuple(ys))  #286 (line in Coconut source)
        if _coconut.isinstance(im, InsertMode) and _coconut.isinstance(im.before, _coconut.abc.Sequence) and not _coconut.isinstance(im.before, (_coconut.str, _coconut.bytes)) and _coconut.len(im.before) >= 2 and _coconut.isinstance(im.after, _coconut.abc.Sequence) and not _coconut.isinstance(im.after, (_coconut.str, _coconut.bytes)) and _coconut.len(im.after) == 0 and _coconut.bool():  #287 (line in Coconut source)
            _coconut_case_x_1 = im.before[-2]  # pyright: ignore[reportGeneralTypeIssues]  #287 (line in Coconut source)
            _coconut_case_y_1 = im.before[-1]  # pyright: ignore[reportGeneralTypeIssues]  #287 (line in Coconut source)
            _coconut_case_xs_3 = _coconut.list(im.before)[0:-2]  #287 (line in Coconut source)
            return InsertMode((*_coconut_case_xs_3, _coconut_case_y_1, _coconut_case_x_1), ())  #287 (line in Coconut source)
        return im  #288 (line in Coconut source)


else:  #281 (line in Coconut source)
    @_coconut_match_params('0 im', {"im": 'InsertMode', "return": 'InsertMode'})  #281 (line in Coconut source)
    def transposeChars(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #281 (line in Coconut source)
        """
    transposeChars :: InsertMode -> InsertMode
    """  #281 (line in Coconut source)

        _coconut_match_check_3 = False  # type: _coconut.bool  #281 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #281 (line in Coconut source)

        _coconut_match_iterators_2 = _coconut_match_iterators()  #281 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #281 (line in Coconut source)
        if not _coconut_match_check_3:  #286 (line in Coconut source)
            if _coconut_match_args_len == 1:  #286 (line in Coconut source)
                _coconut_match_temp_20 = _coconut_match_args[0]  #286 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_20, InsertMode):  #286 (line in Coconut source)
                    _coconut_match_temp_21 = _coconut_match_temp_20 if _coconut_type(_coconut_match_temp_20) is InsertMode and _coconut.len(_coconut_match_temp_20) == 2 else _coconut_match_data_fields(_coconut_match_temp_20, InsertMode, 'InsertMode', 2)  #286 (line in Coconut source)
                    if _coconut_match_temp_21 is not None:  #286 (line in Coconut source)
                        _coconut_match_temp_22 = _coconut_match_temp_21[0]  #286 (line in Coconut source)
                        _coconut_match_temp_23 = _coconut_match_temp_21[1]  #286 (line in Coconut source)
                        if ((not TYPE_CHECKING and _coconut_type(_coconut_match_temp_22) in _coconut_iterable_types or _coconut.isinstance(_coconut_match_temp_22, _coconut.abc.Iterable) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_22, "ndim", 1) != 0))) and ((not TYPE_CHECKING and _coconut_type(_coconut_match_temp_23) in _coconut_iterable_types or _coconut.isinstance(_coconut_match_temp_23, _coconut.abc.Iterable) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_23, "ndim", 1) != 0))):  #286 (line in Coconut source)
                            _coconut_match_temp_24 = _coconut.list(_coconut_match_iterators_2.take(_coconut.iter(_coconut_match_temp_22), _coconut_match_temp_22)) if TYPE_CHECKING or _coconut_type(_coconut_match_temp_22) is not _coconut.list else _coconut_match_temp_22  #286 (line in Coconut source)
                            _coconut_match_temp_25 = _coconut.list(_coconut_match_temp_23) if TYPE_CHECKING or _coconut_type(_coconut_match_temp_23) is not _coconut.list else _coconut_match_temp_23  #286 (line in Coconut source)
                            if (_coconut.len(_coconut_match_temp_24) >= 1) and (_coconut.len(_coconut_match_temp_25) >= 1):  #286 (line in Coconut source)
                                _coconut_match_set_name_x = _coconut_match_temp_24[-1]  #286 (line in Coconut source)
                                _coconut_match_set_name_y = _coconut_match_temp_25[0]  #286 (line in Coconut source)
                                _coconut_match_temp_26 = _coconut_match_temp_24[:-1]  #286 (line in Coconut source)
                                _coconut_match_temp_27 = _coconut_match_temp_25[1:]  #286 (line in Coconut source)
                                _coconut_match_set_name_xs = _coconut_match_temp_26  #286 (line in Coconut source)
                                _coconut_match_set_name_ys = _coconut_match_temp_27  #286 (line in Coconut source)
                                if not _coconut_match_kwargs:  #286 (line in Coconut source)
                                    _coconut_match_check_3 = True  #286 (line in Coconut source)
            if _coconut_match_check_3:  #286 (line in Coconut source)
                x = _coconut_match_set_name_x  #286 (line in Coconut source)
                xs = _coconut_match_set_name_xs  #286 (line in Coconut source)
                y = _coconut_match_set_name_y  #286 (line in Coconut source)
                ys = _coconut_match_set_name_ys  #286 (line in Coconut source)
                if _coconut_match_iterators_2 and not TYPE_CHECKING:  #286 (line in Coconut source)
                    _coconut_match_iterators_2.clear()  #286 (line in Coconut source)
                if _coconut_match_check_3 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_22, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_22, _coconut.list)) and (not _coconut.isinstance(_coconut_match_temp_22, _coconut.abc.Sequence) or _coconut.isinstance(_coconut_match_temp_22, _coconut.str_like_types)) or not (_coconut.isinstance(_coconut_match_temp_23, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_23, _coconut.list)) and (not _coconut.isinstance(_coconut_match_temp_23, _coconut.abc.Sequence) or _coconut.isinstance(_coconut_match_temp_23, _coconut.str_like_types))):  #286 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case(InsertMode((*xs, x), (y, *ys)))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #286 (line in Coconut source)

                return InsertMode((*xs, y, x), tuple(ys))  #286 (line in Coconut source)

        if not _coconut_match_check_3:  #287 (line in Coconut source)
            if _coconut_match_args_len == 1:  #287 (line in Coconut source)
                _coconut_match_temp_28 = _coconut_match_args[0]  #287 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_28, InsertMode):  #287 (line in Coconut source)
                    _coconut_match_temp_29 = _coconut_match_temp_28 if _coconut_type(_coconut_match_temp_28) is InsertMode and _coconut.len(_coconut_match_temp_28) == 2 else _coconut_match_data_fields(_coconut_match_temp_28, InsertMode, 'InsertMode', 2)  #287 (line in Coconut source)
                    if _coconut_match_temp_29 is not None:  #287 (line in Coconut source)
                        _coconut_match_temp_30 = _coconut_match_temp_29[0]  #287 (line in Coconut source)
                        _coconut_match_temp_31 = _coconut_match_temp_29[1]  #287 (line in Coconut source)
                        if ((not TYPE_CHECKING and _coconut_type(_coconut_match_temp_30) in _coconut_iterable_types or _coconut.isinstance(_coconut_match_temp_30, _coconut.abc.Iterable) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_30, "ndim", 1) != 0))) and ((_coconut.isinstance(_coconut_match_temp_31, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_31, _coconut.list) or _coconut.isinstance(_coconut_match_temp_31, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_31, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_31) == 0):  #287 (line in Coconut source)
                            _coconut_match_temp_32 = _coconut.list(_coconut_match_iterators_2.take(_coconut.iter(_coconut_match_temp_30), _coconut_match_temp_30)) if TYPE_CHECKING or _coconut_type(_coconut_match_temp_30) is not _coconut.list else _coconut_match_temp_30  #287 (line in Coconut source)
                            if _coconut.len(_coconut_match_temp_32) >= 2:  #287 (line in Coconut source)
                                _coconut_match_set_name_x = _coconut_match_temp_32[-2]  #287 (line in Coconut source)
                                _coconut_match_set_name_y = _coconut_match_temp_32[-1]  #287 (line in Coconut source)
                                _coconut_match_temp_33 = _coconut_match_temp_32[:-2]  #287 (line in Coconut source)
                                _coconut_match_set_name_xs = _coconut_match_temp_33  #287 (line in Coconut source)
                                if not _coconut_match_kwargs:  #287 (line in Coconut source)
                                    _coconut_match_check_3 = True  #287 (line in Coconut source)
            if _coconut_match_check_3:  #287 (line in Coconut source)
                x = _coconut_match_set_name_x  #287 (line in Coconut source)
                y = _coconut_match_set_name_y  #287 (line in Coconut source)
                xs = _coconut_match_set_name_xs  #287 (line in Coconut source)
                if _coconut_match_iterators_2 and not TYPE_CHECKING:  #287 (line in Coconut source)
                    _coconut_match_iterators_2.clear()  #287 (line in Coconut source)
                if _coconut_match_check_3 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_30, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_30, _coconut.list)) and (not _coconut.isinstance(_coconut_match_temp_30, _coconut.abc.Sequence) or _coconut.isinstance(_coconut_match_temp_30, _coconut.str_like_types)) or not (_coconut.isinstance(_coconut_match_temp_31, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_31, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_31, _coconut.str_like_types)):  #287 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case(InsertMode((*xs, x, y), ()))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #287 (line in Coconut source)

                return InsertMode((*xs, y, x), ())  #287 (line in Coconut source)

        if not _coconut_match_check_3:  #288 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("im" in _coconut_match_kwargs)):  #288 (line in Coconut source)
                _coconut_match_temp_34 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("im")  #288 (line in Coconut source)
                _coconut_match_set_name_im = _coconut_match_temp_34  #288 (line in Coconut source)
                if not _coconut_match_kwargs:  #288 (line in Coconut source)
                    _coconut_match_check_3 = True  #288 (line in Coconut source)
            if _coconut_match_check_3:  #288 (line in Coconut source)
                im = _coconut_match_set_name_im  #288 (line in Coconut source)
                if _coconut_match_iterators_2 and not TYPE_CHECKING:  #288 (line in Coconut source)
                    _coconut_match_iterators_2.clear()  #288 (line in Coconut source)

                return im  #288 (line in Coconut source)



        if _coconut_match_check_3 is False:  #281 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def transposeChars', _coconut_match_args, _coconut_match_kwargs)  #281 (line in Coconut source)




@_coconut_tco  #291 (line in Coconut source)
def goRightUntil(pred: _coconut.typing.Callable[[InsertMode], bool], im: InsertMode) -> InsertMode:  #291 (line in Coconut source)
    """
    goRightUntil :: (InsertMode -> Bool) -> InsertMode -> InsertMode
    -- (which moves at least once)
    """  #295 (line in Coconut source)
    while True:  #291 (line in Coconut source)
        moved = im.goRight()  #296 (line in Coconut source)
        if not moved.after or pred(moved):  #297 (line in Coconut source)
            return moved  #297 (line in Coconut source)
        try:  #297 (line in Coconut source)
            _coconut_tre_check_0 = goRightUntil is _coconut_recursive_func_2  #297 (line in Coconut source)
        except _coconut.NameError:  #297 (line in Coconut source)
            _coconut_tre_check_0 = False  #297 (line in Coconut source)
        if not TYPE_CHECKING and _coconut_tre_check_0:  #297 (line in Coconut source)
            (pred, im,) = (pred, moved,)  #297 (line in Coconut source)
            continue  #297 (line in Coconut source)
        else:  #297 (line in Coconut source)
            return _coconut_tail_call_of(goRightUntil)(pred, moved)  #297 (line in Coconut source)
        return None  #291 (line in Coconut source)


_coconut_recursive_func_2 = goRightUntil  #291 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(goRightUntil)  #291 (line in Coconut source)


@_coconut_tco  #300 (line in Coconut source)
def goLeftUntil(pred: _coconut.typing.Callable[[InsertMode], bool], im: InsertMode) -> InsertMode:  #300 (line in Coconut source)
    """
    goLeftUntil :: (InsertMode -> Bool) -> InsertMode -> InsertMode
    """  #303 (line in Coconut source)
    while True:  #300 (line in Coconut source)
        moved = im.goLeft()  #304 (line in Coconut source)
        if not moved.before or pred(moved):  #305 (line in Coconut source)
            return moved  #305 (line in Coconut source)
        try:  #305 (line in Coconut source)
            _coconut_tre_check_0 = goLeftUntil is _coconut_recursive_func_3  #305 (line in Coconut source)
        except _coconut.NameError:  #305 (line in Coconut source)
            _coconut_tre_check_0 = False  #305 (line in Coconut source)
        if not TYPE_CHECKING and _coconut_tre_check_0:  #305 (line in Coconut source)
            (pred, im,) = (pred, moved,)  #305 (line in Coconut source)
            continue  #305 (line in Coconut source)
        else:  #305 (line in Coconut source)
            return _coconut_tail_call_of(goLeftUntil)(pred, moved)  #305 (line in Coconut source)
        return None  #300 (line in Coconut source)


_coconut_recursive_func_3 = goLeftUntil  #300 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(goLeftUntil)  #300 (line in Coconut source)


if TYPE_CHECKING:  #308 (line in Coconut source)
    @_coconut_tco  #308 (line in Coconut source)
    def atStart(pred: _coconut.typing.Callable[[str], bool], im: InsertMode) -> bool:  #308 (line in Coconut source)
        """
    atStart :: (Char -> Bool) -> InsertMode -> Bool
    -- is the cursor at the start of a run of characters that satisfy pred?
    """  #308 (line in Coconut source)

        if _coconut.isinstance(im, InsertMode) and _coconut.isinstance(im.before, _coconut.abc.Sequence) and not _coconut.isinstance(im.before, (_coconut.str, _coconut.bytes)) and _coconut.len(im.before) >= 1 and _coconut.isinstance(im.after, _coconut.abc.Sequence) and not _coconut.isinstance(im.after, (_coconut.str, _coconut.bytes)) and _coconut.len(im.after) >= 1 and _coconut.bool():  #314 (line in Coconut source)
            x = im.before[-1]  # pyright: ignore[reportGeneralTypeIssues]  #314 (line in Coconut source)
            y = im.after[0]  # pyright: ignore[reportGeneralTypeIssues]  #314 (line in Coconut source)
            return not pred(baseChar(x)) and pred(  #314 (line in Coconut source)
                baseChar(y))  #315 (line in Coconut source)
        return False  #317 (line in Coconut source)


else:  #308 (line in Coconut source)
    @_coconut_tco  #308 (line in Coconut source)
    @_coconut_match_params('2 pred, im', {"pred": '_coconut.typing.Callable[[str], bool]', "im": 'InsertMode', "return": 'bool'})  #308 (line in Coconut source)
    def atStart(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #308 (line in Coconut source)
        """
    atStart :: (Char -> Bool) -> InsertMode -> Bool
    -- is the cursor at the start of a run of characters that satisfy pred?
    """  #308 (line in Coconut source)

        _coconut_match_check_4 = False  # type: _coconut.bool  #308 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #308 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #308 (line in Coconut source)
        if not _coconut_match_check_4:  #314 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("pred" not in _coconut_match_kwargs):  #314 (line in Coconut source)
                _coconut_match_set_name_pred = _coconut_match_args[0]  #314 (line in Coconut source)
                _coconut_match_temp_35 = _coconut_match_args[1]  #314 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_35, InsertMode):  #314 (line in Coconut source)
                    _coconut_match_temp_36 = _coconut_match_temp_35 if _coconut_type(_coconut_match_temp_35) is InsertMode and _coconut.len(_coconut_match_temp_35) == 2 else _coconut_match_data_fields(_coconut_match_temp_35, InsertMode, 'InsertMode', 2)  #314 (line in Coconut source)
                    if _coconut_match_temp_36 is not None:  #314 (line in Coconut source)
                        _coconut_match_temp_37 = _coconut_match_temp_36[0]  #314 (line in Coconut source)
                        _coconut_match_temp_38 = _coconut_match_temp_36[1]  #314 (line in Coconut source)
                        if ((not TYPE_CHECKING and _coconut_type(_coconut_match_temp_37) in _coconut_iterable_types or _coconut.isinstance(_coconut_match_temp_37, _coconut.abc.Iterable) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_37, "ndim", 1) != 0))) and ((not TYPE_CHECKING and _coconut_type(_coconut_match_temp_38) in _coconut_iterable_types or _coconut.isinstance(_coconut_match_temp_38, _coconut.abc.Iterable) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_38, "ndim", 1) != 0))):  #314 (line in Coconut source)
                            _coconut_match_temp_39 = _coconut.list(_coconut_match_temp_37) if TYPE_CHECKING or _coconut_type(_coconut_match_temp_37) is not _coconut.list else _coconut_match_temp_37  #314 (line in Coconut source)
                            _coconut_match_temp_40 = _coconut.list(_coconut_match_temp_38) if TYPE_CHECKING or _coconut_type(_coconut_match_temp_38) is not _coconut.list else _coconut_match_temp_38  #314 (line in Coconut source)
                            if (_coconut.len(_coconut_match_temp_39) >= 1) and (_coconut.len(_coconut_match_temp_40) >= 1):  #314 (line in Coconut source)
                                _coconut_match_set_name_x = _coconut_match_temp_39[-1]  #314 (line in Coconut source)
                                _coconut_match_set_name_y = _coconut_match_temp_40[0]  #314 (line in Coconut source)
                                if not _coconut_match_kwargs:  #314 (line in Coconut source)
                                    _coconut_match_check_4 = True  #314 (line in Coconut source)
            if _coconut_match_check_4:  #314 (line in Coconut source)
                pred = _coconut_match_set_name_pred  #314 (line in Coconut source)
                x = _coconut_match_set_name_x  #314 (line in Coconut source)
                y = _coconut_match_set_name_y  #314 (line in Coconut source)
                if _coconut_match_check_4 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_37, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_37, _coconut.list)) and (not _coconut.isinstance(_coconut_match_temp_37, _coconut.abc.Sequence) or _coconut.isinstance(_coconut_match_temp_37, _coconut.str_like_types)) or not (_coconut.isinstance(_coconut_match_temp_38, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_38, _coconut.list)) and (not _coconut.isinstance(_coconut_match_temp_38, _coconut.abc.Sequence) or _coconut.isinstance(_coconut_match_temp_38, _coconut.str_like_types))):  #314 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case(pred, InsertMode((*_, x), (y, *_)))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #314 (line in Coconut source)

                if pred(baseChar(x)):  #314 (line in Coconut source)
                    return False  #314 (line in Coconut source)
                return _coconut_tail_call_of(pred)(  #314 (line in Coconut source)
                    baseChar(y))  #315 (line in Coconut source)

        if not _coconut_match_check_4:  #317 (line in Coconut source)
            if _coconut_match_args_len == 2:  #317 (line in Coconut source)
                if not _coconut_match_kwargs:  #317 (line in Coconut source)
                    _coconut_match_check_4 = True  #317 (line in Coconut source)
            if _coconut_match_check_4:  #317 (line in Coconut source)

                return False  #317 (line in Coconut source)



        if _coconut_match_check_4 is False:  #308 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def atStart', _coconut_match_args, _coconut_match_kwargs)  #308 (line in Coconut source)




if TYPE_CHECKING:  #320 (line in Coconut source)
    def atEnd(pred: _coconut.typing.Callable[[str], bool], im: InsertMode) -> bool:  #320 (line in Coconut source)
        """
    atEnd :: (Char -> Bool) -> InsertMode -> Bool
    -- is it on the last character of one?
    """  #320 (line in Coconut source)

        if _coconut.isinstance(im, InsertMode) and _coconut.isinstance(im.after, _coconut.abc.Sequence) and not _coconut.isinstance(im.after, (_coconut.str, _coconut.bytes)) and _coconut.len(im.after) >= 2 and _coconut.bool():  #326 (line in Coconut source)
            x = im.after[0]  # pyright: ignore[reportGeneralTypeIssues]  #326 (line in Coconut source)
            y = im.after[1]  # pyright: ignore[reportGeneralTypeIssues]  #326 (line in Coconut source)
            return pred(baseChar(x)) and not pred(baseChar(y))  #326 (line in Coconut source)
        return False  #327 (line in Coconut source)


else:  #320 (line in Coconut source)
    @_coconut_match_params('2 pred, im', {"pred": '_coconut.typing.Callable[[str], bool]', "im": 'InsertMode', "return": 'bool'})  #320 (line in Coconut source)
    def atEnd(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #320 (line in Coconut source)
        """
    atEnd :: (Char -> Bool) -> InsertMode -> Bool
    -- is it on the last character of one?
    """  #320 (line in Coconut source)

        _coconut_match_check_5 = False  # type: _coconut.bool  #320 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #320 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #320 (line in Coconut source)
        if not _coconut_match_check_5:  #326 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("pred" not in _coconut_match_kwargs):  #326 (line in Coconut source)
                _coconut_match_set_name_pred = _coconut_match_args[0]  #326 (line in Coconut source)
                _coconut_match_temp_41 = _coconut_match_args[1]  #326 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_41, InsertMode):  #326 (line in Coconut source)
                    _coconut_match_temp_42 = _coconut_match_temp_41 if _coconut_type(_coconut_match_temp_41) is InsertMode and _coconut.len(_coconut_match_temp_41) == 2 else _coconut_match_data_fields(_coconut_match_temp_41, InsertMode, 'InsertMode', 2)  #326 (line in Coconut source)
                    if _coconut_match_temp_42 is not None:  #326 (line in Coconut source)
                        _coconut_match_temp_43 = _coconut_match_temp_42[1]  #326 (line in Coconut source)
                        if (not TYPE_CHECKING and _coconut_type(_coconut_match_temp_43) in _coconut_iterable_types or _coconut.isinstance(_coconut_match_temp_43, _coconut.abc.Iterable) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_43, "ndim", 1) != 0)):  #326 (line in Coconut source)
                            _coconut_match_temp_44 = _coconut.list(_coconut_match_temp_43) if TYPE_CHECKING or _coconut_type(_coconut_match_temp_43) is not _coconut.list else _coconut_match_temp_43  #326 (line in Coconut source)
                            if _coconut.len(_coconut_match_temp_44) >= 2:  #326 (line in Coconut source)
                                _coconut_match_set_name_x = _coconut_match_temp_44[0]  #326 (line in Coconut source)
                                _coconut_match_set_name_y = _coconut_match_temp_44[1]  #326 (line in Coconut source)
                                if not _coconut_match_kwargs:  #326 (line in Coconut source)
                                    _coconut_match_check_5 = True  #326 (line in Coconut source)
            if _coconut_match_check_5:  #326 (line in Coconut source)
                pred = _coconut_match_set_name_pred  #326 (line in Coconut source)
                x = _coconut_match_set_name_x  #326 (line in Coconut source)
                y = _coconut_match_set_name_y  #326 (line in Coconut source)
                if _coconut_match_check_5 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_43, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_43, _coconut.list)) and (not _coconut.isinstance(_coconut_match_temp_43, _coconut.abc.Sequence) or _coconut.isinstance(_coconut_match_temp_43, _coconut.str_like_types))):  #326 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case(pred, InsertMode(_, (x, y, *_)))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #326 (line in Coconut source)

                return pred(baseChar(x)) and not pred(baseChar(y))  #326 (line in Coconut source)

        if not _coconut_match_check_5:  #327 (line in Coconut source)
            if _coconut_match_args_len == 2:  #327 (line in Coconut source)
                if not _coconut_match_kwargs:  #327 (line in Coconut source)
                    _coconut_match_check_5 = True  #327 (line in Coconut source)
            if _coconut_match_check_5:  #327 (line in Coconut source)

                return False  #327 (line in Coconut source)



        if _coconut_match_check_5 is False:  #320 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def atEnd', _coconut_match_args, _coconut_match_kwargs)  #320 (line in Coconut source)




def overChar(pred: _coconut.typing.Callable[[str], bool], im: InsertMode) -> bool:  #330 (line in Coconut source)
    """
    overChar :: (Char -> Bool) -> InsertMode -> Bool
    """  #333 (line in Coconut source)
    return any((pred(baseChar(x)) for x in im.after[:1]))  #334 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(overChar)  #330 (line in Coconut source)


def beforeChar(pred: _coconut.typing.Callable[[str], bool], im: InsertMode) -> bool:  #337 (line in Coconut source)
    """
    beforeChar :: (Char -> Bool) -> InsertMode -> Bool
    """  #340 (line in Coconut source)
    return any((pred(baseChar(x)) for x in im.after[1:2]))  #341 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(beforeChar)  #337 (line in Coconut source)


def afterChar(pred: _coconut.typing.Callable[[str], bool], im: InsertMode) -> bool:  #344 (line in Coconut source)
    """
    afterChar :: (Char -> Bool) -> InsertMode -> Bool
    """  #347 (line in Coconut source)
    return any((pred(baseChar(x)) for x in im.before[-1:]))  #348 (line in Coconut source)


# Editing in CommandMode:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(afterChar)  #344 (line in Coconut source)


def enterCommandModeRight(im: InsertMode) -> CommandMode:  #354 (line in Coconut source)
    """
    enterCommandModeRight :: InsertMode -> CommandMode
    -- on the grapheme that's after the cursor, if there's one
    """  #358 (line in Coconut source)
    return (  #359 (line in Coconut source)
        CommandMode(im.before, im.after)  #360 (line in Coconut source)
        if im.after  #361 (line in Coconut source)
        else CommandMode(im.before[:-1], im.before[-1:]))  #362 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(enterCommandModeRight)  #354 (line in Coconut source)


def enterCommandMode(im: InsertMode) -> CommandMode:  #366 (line in Coconut source)
    """
    enterCommandMode :: InsertMode -> CommandMode
    -- on the grapheme that's before the cursor, if there's one
    """  #370 (line in Coconut source)
    return CommandMode(im.before[:-1], im.before[-1:] + im.after)  #371 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(enterCommandMode)  #366 (line in Coconut source)


def insertFromCommandMode(cm: CommandMode) -> InsertMode:  #374 (line in Coconut source)
    """
    insertFromCommandMode :: CommandMode -> InsertMode
    """  #377 (line in Coconut source)
    return InsertMode(cm.before, cm.after)  #378 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(insertFromCommandMode)  #374 (line in Coconut source)


@_coconut_tco  #381 (line in Coconut source)
def appendFromCommandMode(cm: CommandMode) -> InsertMode:  #381 (line in Coconut source)
    """
    appendFromCommandMode :: CommandMode -> InsertMode
    """  #384 (line in Coconut source)
    return _coconut_tail_call_of(InsertMode(cm.before, cm.after).goRight)()  #385 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(appendFromCommandMode)  #381 (line in Coconut source)


@_coconut_tco  #388 (line in Coconut source)
def withCommandMode(func: _coconut.typing.Callable[[InsertMode], InsertMode], cm: CommandMode) -> CommandMode:  #388 (line in Coconut source)
    """
    withCommandMode :: (InsertMode -> InsertMode) -> CommandMode -> CommandMode
    """  #391 (line in Coconut source)
    return _coconut_tail_call_of((enterCommandModeRight))(  #392 (line in Coconut source)
        (func)(  #395 (line in Coconut source)
        (insertFromCommandMode)(cm)))  #394 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(withCommandMode)  #388 (line in Coconut source)


@_coconut_tco  #400 (line in Coconut source)
def deleteChar(cm: CommandMode) -> CommandMode:  #400 (line in Coconut source)
    """
    deleteChar :: CommandMode -> CommandMode
    """  #403 (line in Coconut source)
    return _coconut_tail_call_of(withCommandMode)(deleteNext, cm)  #404 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(deleteChar)  #400 (line in Coconut source)


if TYPE_CHECKING:  #407 (line in Coconut source)
    def replaceChar(c: str, cm: CommandMode) -> CommandMode:  #407 (line in Coconut source)
        """
    replaceChar :: Char -> CommandMode -> CommandMode
    """  #407 (line in Coconut source)

        if _coconut.isinstance(cm, CommandMode) and _coconut.isinstance(cm.after, _coconut.abc.Sequence) and not _coconut.isinstance(cm.after, (_coconut.str, _coconut.bytes)) and _coconut.len(cm.after) >= 1 and _coconut.bool():  #412 (line in Coconut source)
            xs = cm.before  #412 (line in Coconut source)
            x = cm.after[0]  # pyright: ignore[reportGeneralTypeIssues]  #412 (line in Coconut source)
            ys = _coconut.list(cm.after)[1:]  #412 (line in Coconut source)
            return CommandMode(  #412 (line in Coconut source)
                xs, (x + c if _is_combining(c) else c, *ys))  #413 (line in Coconut source)
        return cm  #415 (line in Coconut source)


else:  #407 (line in Coconut source)
    @_coconut_match_params('0 c, cm', {"c": 'str', "cm": 'CommandMode', "return": 'CommandMode'})  #407 (line in Coconut source)
    def replaceChar(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #407 (line in Coconut source)
        """
    replaceChar :: Char -> CommandMode -> CommandMode
    """  #407 (line in Coconut source)

        _coconut_match_check_6 = False  # type: _coconut.bool  #407 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #407 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #407 (line in Coconut source)
        if not _coconut_match_check_6:  #412 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("c" not in _coconut_match_kwargs):  #412 (line in Coconut source)
                _coconut_match_set_name_c = _coconut_match_args[0]  #412 (line in Coconut source)
                _coconut_match_temp_45 = _coconut_match_args[1]  #412 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_45, CommandMode):  #412 (line in Coconut source)
                    _coconut_match_temp_46 = _coconut_match_temp_45 if _coconut_type(_coconut_match_temp_45) is CommandMode and _coconut.len(_coconut_match_temp_45) == 2 else _coconut_match_data_fields(_coconut_match_temp_45, CommandMode, 'CommandMode', 2)  #412 (line in Coconut source)
                    if _coconut_match_temp_46 is not None:  #412 (line in Coconut source)
                        _coconut_match_set_name_xs = _coconut_match_temp_46[0]  #412 (line in Coconut source)
                        _coconut_match_temp_47 = _coconut_match_temp_46[1]  #412 (line in Coconut source)
                        if (not TYPE_CHECKING and _coconut_type(_coconut_match_temp_47) in _coconut_iterable_types or _coconut.isinstance(_coconut_match_temp_47, _coconut.abc.Iterable) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_47, "ndim", 1) != 0)):  #412 (line in Coconut source)
                            _coconut_match_temp_48 = _coconut.list(_coconut_match_temp_47) if TYPE_CHECKING or _coconut_type(_coconut_match_temp_47) is not _coconut.list else _coconut_match_temp_47  #412 (line in Coconut source)
                            if _coconut.len(_coconut_match_temp_48) >= 1:  #412 (line in Coconut source)
                                _coconut_match_set_name_x = _coconut_match_temp_48[0]  #412 (line in Coconut source)
                                _coconut_match_temp_49 = _coconut_match_temp_48[1:]  #412 (line in Coconut source)
                                _coconut_match_set_name_ys = _coconut_match_temp_49  #412 (line in Coconut source)
                                if not _coconut_match_kwargs:  #412 (line in Coconut source)
                                    _coconut_match_check_6 = True  #412 (line in Coconut source)
            if _coconut_match_check_6:  #412 (line in Coconut source)
                c = _coconut_match_set_name_c  #412 (line in Coconut source)
                xs = _coconut_match_set_name_xs  #412 (line in Coconut source)
                x = _coconut_match_set_name_x  #412 (line in Coconut source)
                ys = _coconut_match_set_name_ys  #412 (line in Coconut source)
                if _coconut_match_check_6 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_47, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_47, _coconut.list)) and (not _coconut.isinstance(_coconut_match_temp_47, _coconut.abc.Sequence) or _coconut.isinstance(_coconut_match_temp_47, _coconut.str_like_types))):  #412 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case(c, CommandMode(xs, (x, *ys)))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #412 (line in Coconut source)

                return CommandMode(  #412 (line in Coconut source)
                    xs, (x + c if _is_combining(c) else c, *ys))  #413 (line in Coconut source)

        if not _coconut_match_check_6:  #415 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("cm" in _coconut_match_kwargs)):  #415 (line in Coconut source)
                _coconut_match_temp_50 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("cm")  #415 (line in Coconut source)
                _coconut_match_set_name_cm = _coconut_match_temp_50  #415 (line in Coconut source)
                if not _coconut_match_kwargs:  #415 (line in Coconut source)
                    _coconut_match_check_6 = True  #415 (line in Coconut source)
            if _coconut_match_check_6:  #415 (line in Coconut source)
                cm = _coconut_match_set_name_cm  #415 (line in Coconut source)

                return cm  #415 (line in Coconut source)



        if _coconut_match_check_6 is False:  #407 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def replaceChar', _coconut_match_args, _coconut_match_kwargs)  #407 (line in Coconut source)




@_coconut_tco  #418 (line in Coconut source)
def pasteGraphemesBefore(graphemes: Graphemes, cm: CommandMode) -> CommandMode:  #418 (line in Coconut source)
    """
    pasteGraphemesBefore :: [Grapheme] -> CommandMode -> CommandMode
    """  #421 (line in Coconut source)
    if graphemes:  #424 (line in Coconut source)
        return _coconut_tail_call_of(enterCommandMode)(insertGraphemes(graphemes, insertFromCommandMode(cm)))  #423 (line in Coconut source)
    return cm  #424 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(pasteGraphemesBefore)  #418 (line in Coconut source)


@_coconut_tco  #429 (line in Coconut source)
def pasteGraphemesAfter(graphemes: Graphemes, cm: CommandMode) -> CommandMode:  #429 (line in Coconut source)
    """
    pasteGraphemesAfter :: [Grapheme] -> CommandMode -> CommandMode
    """  #432 (line in Coconut source)
    if graphemes:  #435 (line in Coconut source)
        return _coconut_tail_call_of(enterCommandMode)(insertGraphemes(graphemes, appendFromCommandMode(cm)))  #434 (line in Coconut source)
    return cm  #435 (line in Coconut source)


# Commands with a count, such as vi's 3x:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(pasteGraphemesAfter)  #429 (line in Coconut source)


_coconut_typevar_S_4 = _coconut.typing.TypeVar("_coconut_typevar_S_4", infer_variance=True)  #443 (line in Coconut source)
if TYPE_CHECKING:  #443 (line in Coconut source)
    class _coconut_data_fields_ArgMode(_coconut.typing.Tuple['int', '_coconut_typevar_S_4'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_S_4]):  #443 (line in Coconut source)
        __match_args__ = ('arg', 'argState')  #443 (line in Coconut source)
        def __new__(cls, arg: 'int', argState: '_coconut_typevar_S_4'):  #443 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #443 (line in Coconut source)
        @_coconut.property  #443 (line in Coconut source)
        def arg(self) -> 'int':  #443 (line in Coconut source)
            raise _coconut.NotImplementedError()  #443 (line in Coconut source)
        @_coconut.property  #443 (line in Coconut source)
        def argState(self) -> '_coconut_typevar_S_4':  #443 (line in Coconut source)
            raise _coconut.NotImplementedError()  #443 (line in Coconut source)
else:  #443 (line in Coconut source)
    class _coconut_data_fields_ArgMode(_coconut.NamedTuple("ArgMode", [("arg", 'int'), ("argState", '_coconut_typevar_S_4')]), _coconut.typing.Generic[_coconut_typevar_S_4]):  #443 (line in Coconut source)
        __slots__ = ()  #443 (line in Coconut source)
class ArgMode(_coconut_data_fields_ArgMode[_coconut_typevar_S_4], _coconut.typing.Generic[_coconut_typevar_S_4]):  #443 (line in Coconut source)
    """
    data ArgMode s = ArgMode {arg :: Int, argState :: s}
    """  #446 (line in Coconut source)

    __slots__ = ()  #443 (line in Coconut source)
    _coconut_is_data = True  #443 (line in Coconut source)
    __match_args__ = ('arg', 'argState')  #443 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #443 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #443 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #443 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #443 (line in Coconut source)
    def __eq__(self, other):  #443 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #443 (line in Coconut source)
    def __hash__(self):  #443 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #443 (line in Coconut source)
    if not TYPE_CHECKING:  #443 (line in Coconut source)
        arg: int  #443 (line in Coconut source)
        argState: _coconut_typevar_S_4  #443 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #443 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #443 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #443 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #443 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #443 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #443 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (arg, argState,) = _coconut.data_field_getters(2)  #443 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #443 (line in Coconut source)

    def beforeCursor(self, prefix: Prefix) -> Graphemes:  #448 (line in Coconut source)
        return T.cast(LineState, self.argState).beforeCursor(tuple(f"(arg: {self.arg}) "))  #449 (line in Coconut source)


    def afterCursor(self) -> Graphemes:  #451 (line in Coconut source)
        return T.cast(LineState, self.argState).afterCursor()  #451 (line in Coconut source)


    def save(self) -> InsertMode:  #453 (line in Coconut source)
        return T.cast(T.Any, self.argState).save()  #453 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('arg', 'argState'))  #453 (line in Coconut source)

_coconut_typevar_S_5 = _coconut.typing.TypeVar("_coconut_typevar_S_5", infer_variance=True)  #456 (line in Coconut source)

def startArg(arg: int, state: _coconut_typevar_S_5) -> ArgMode[_coconut_typevar_S_5]:  #456 (line in Coconut source)
    """
    startArg :: Int -> s -> ArgMode s
    """  #459 (line in Coconut source)
    return ArgMode(arg, state)  #460 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(startArg)  #456 (line in Coconut source)


_coconut_typevar_S_6 = _coconut.typing.TypeVar("_coconut_typevar_S_6", infer_variance=True)  #463 (line in Coconut source)

def addNum(digit: int, state: ArgMode[_coconut_typevar_S_6]) -> ArgMode[_coconut_typevar_S_6]:  #463 (line in Coconut source)
    """
    addNum :: Int -> ArgMode s -> ArgMode s
    -- (which stops at four digits)
    """  #467 (line in Coconut source)
    return state if state.arg >= 1000 else ArgMode(state.arg * 10 + digit, state.argState)  #468 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(addNum)  #463 (line in Coconut source)


_coconut_typevar_S_7 = _coconut.typing.TypeVar("_coconut_typevar_S_7", infer_variance=True)  #471 (line in Coconut source)

@_coconut_tco  #471 (line in Coconut source)
def _repeated(n: int, func: _coconut.typing.Callable[[_coconut_typevar_S_7], _coconut_typevar_S_7], state: _coconut_typevar_S_7) -> _coconut_typevar_S_7:  #471 (line in Coconut source)
    while True:  #471 (line in Coconut source)
        if n <= 1:  #472 (line in Coconut source)
            return _coconut_tail_call_of(func)(state)  #472 (line in Coconut source)
        try:  #472 (line in Coconut source)
            _coconut_tre_check_0 = _repeated is _coconut_recursive_func_4  #472 (line in Coconut source)
        except _coconut.NameError:  #472 (line in Coconut source)
            _coconut_tre_check_0 = False  #472 (line in Coconut source)
        if not TYPE_CHECKING and _coconut_tre_check_0:  #472 (line in Coconut source)
            (n, func, state,) = (n - 1, func, func(state),)  #472 (line in Coconut source)
            continue  #472 (line in Coconut source)
        else:  #472 (line in Coconut source)
            return _coconut_tail_call_of(_repeated)(n - 1, func, func(state))  #472 (line in Coconut source)
        return None  #471 (line in Coconut source)


_coconut_recursive_func_4 = _repeated  #471 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_repeated)  #471 (line in Coconut source)


_coconut_typevar_S_8 = _coconut.typing.TypeVar("_coconut_typevar_S_8", infer_variance=True)  #476 (line in Coconut source)

@_coconut_tco  #479 (line in Coconut source)
def applyArg(func: _coconut.typing.Callable[[_coconut_typevar_S_8], _coconut_typevar_S_8], state: ArgMode[_coconut_typevar_S_8]) -> _coconut_typevar_S_8:  #476 (line in Coconut source)
    """
    applyArg :: (s -> s) -> ArgMode s -> s
    """  #479 (line in Coconut source)
    return _coconut_tail_call_of(_repeated)(state.arg, func, state.argState)  #480 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(applyArg)  #476 (line in Coconut source)


@_coconut_tco  #483 (line in Coconut source)
def applyCmdArg(  #483 (line in Coconut source)
    func: _coconut.typing.Callable[[InsertMode], InsertMode],  #484 (line in Coconut source)
    state: ArgMode[CommandMode]  #485 (line in Coconut source)
    ) -> CommandMode:  #486 (line in Coconut source)
    """
    applyCmdArg :: (InsertMode -> InsertMode) -> ArgMode CommandMode -> CommandMode
    """  #489 (line in Coconut source)
    return _coconut_tail_call_of(withCommandMode)(partial(_repeated, state.arg, func), state.argState)  #490 (line in Coconut source)


# Other things that are shown in place of the line:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(applyCmdArg)  #483 (line in Coconut source)


class Message(_coconut.NamedTuple("Message", [("messageText", 'str')])):  #496 (line in Coconut source)
    """
    newtype Message = Message {messageText :: String}
    """  #499 (line in Coconut source)

    __slots__ = ()  #496 (line in Coconut source)
    _coconut_is_data = True  #496 (line in Coconut source)
    __match_args__ = ('messageText',)  #496 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #496 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #496 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #496 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #496 (line in Coconut source)
    def __eq__(self, other):  #496 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #496 (line in Coconut source)
    def __hash__(self):  #496 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #496 (line in Coconut source)
    if not TYPE_CHECKING:  #496 (line in Coconut source)
        messageText: str  #496 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #496 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #496 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #496 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #496 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #496 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (messageText,) = _coconut.data_field_getters(1)  #496 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #496 (line in Coconut source)

    @_coconut_tco  #501 (line in Coconut source)
    def beforeCursor(self, prefix: Prefix) -> Graphemes:  #501 (line in Coconut source)
        return _coconut_tail_call_of(stringToGraphemes)(  #501 (line in Coconut source)
            self.messageText)  #502 (line in Coconut source)


    def afterCursor(self) -> Graphemes:  #505 (line in Coconut source)
        return ()  #505 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('messageText',))  #505 (line in Coconut source)

class Password(_coconut.NamedTuple("Password", [("passwordState", 'str'), ("passwordChar", 'Maybe[str]')])):  #508 (line in Coconut source)
    """
    data Password = Password {passwordState :: [Char], passwordChar :: Maybe Char}
    -- (here, what's been typed is in order)
    """  #512 (line in Coconut source)

    __slots__ = ()  #508 (line in Coconut source)
    _coconut_is_data = True  #508 (line in Coconut source)
    __match_args__ = ('passwordState', 'passwordChar')  #508 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #508 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #508 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #508 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #508 (line in Coconut source)
    def __eq__(self, other):  #508 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #508 (line in Coconut source)
    def __hash__(self):  #508 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #508 (line in Coconut source)
    if not TYPE_CHECKING:  #508 (line in Coconut source)
        passwordState: str  #508 (line in Coconut source)
        passwordChar: Maybe[str]  #508 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #508 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #508 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #508 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #508 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #508 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (passwordState, passwordChar,) = _coconut.data_field_getters(2)  #508 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #508 (line in Coconut source)

    def beforeCursor(self, prefix: Prefix) -> Graphemes:  #514 (line in Coconut source)
        return prefix + tuple(  #514 (line in Coconut source)
            (mask for mask in self.passwordChar.__toList__() for _ in self.passwordState))  #515 (line in Coconut source)


    def afterCursor(self) -> Graphemes:  #518 (line in Coconut source)
        return ()  #518 (line in Coconut source)


    def toResult(self) -> str:  #520 (line in Coconut source)
        return self.passwordState  #520 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('passwordState', 'passwordChar'))  #520 (line in Coconut source)

def addPasswordChar(c: str, password: Password) -> Password:  #523 (line in Coconut source)
    """
    addPasswordChar :: Char -> Password -> Password
    """  #526 (line in Coconut source)
    return Password(password.passwordState + c, password.passwordChar)  #527 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(addPasswordChar)  #523 (line in Coconut source)


def deletePasswordChar(password: Password) -> Password:  #530 (line in Coconut source)
    """
    deletePasswordChar :: Password -> Password
    """  #533 (line in Coconut source)
    return Password(password.passwordState[:-1], password.passwordChar)  #534 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(deletePasswordChar)  #530 (line in Coconut source)


__all__ = [  #537 (line in Coconut source)
    "stringToGraphemes",  #538 (line in Coconut source)
    "graphemesToString",  #539 (line in Coconut source)
    "baseChar",  #540 (line in Coconut source)
    "mapBaseChars",  #541 (line in Coconut source)
    "graphemeWidth",  #542 (line in Coconut source)
    "LineState",  #543 (line in Coconut source)
    "lineChars",  #544 (line in Coconut source)
    "InsertMode",  #545 (line in Coconut source)
    "emptyIM",  #546 (line in Coconut source)
    "CommandMode",  #547 (line in Coconut source)
    "listSave",  #548 (line in Coconut source)
    "listRestore",  #549 (line in Coconut source)
    "goLeft",  #550 (line in Coconut source)
    "goRight",  #551 (line in Coconut source)
    "moveToStart",  #552 (line in Coconut source)
    "moveToEnd",  #553 (line in Coconut source)
    "insertGraphemes",  #554 (line in Coconut source)
    "insertString",  #555 (line in Coconut source)
    "insertChar",  #556 (line in Coconut source)
    "replaceCharIM",  #557 (line in Coconut source)
    "deleteNext",  #558 (line in Coconut source)
    "deletePrev",  #559 (line in Coconut source)
    "skipRight",  #560 (line in Coconut source)
    "skipLeft",  #561 (line in Coconut source)
    "transposeChars",  #562 (line in Coconut source)
    "goRightUntil",  #563 (line in Coconut source)
    "goLeftUntil",  #564 (line in Coconut source)
    "atStart",  #565 (line in Coconut source)
    "atEnd",  #566 (line in Coconut source)
    "overChar",  #567 (line in Coconut source)
    "beforeChar",  #568 (line in Coconut source)
    "afterChar",  #569 (line in Coconut source)
    "enterCommandModeRight",  #570 (line in Coconut source)
    "enterCommandMode",  #571 (line in Coconut source)
    "insertFromCommandMode",  #572 (line in Coconut source)
    "appendFromCommandMode",  #573 (line in Coconut source)
    "withCommandMode",  #574 (line in Coconut source)
    "deleteChar",  #575 (line in Coconut source)
    "replaceChar",  #576 (line in Coconut source)
    "pasteGraphemesBefore",  #577 (line in Coconut source)
    "pasteGraphemesAfter",  #578 (line in Coconut source)
    "ArgMode",  #579 (line in Coconut source)
    "startArg",  #580 (line in Coconut source)
    "addNum",  #581 (line in Coconut source)
    "applyArg",  #582 (line in Coconut source)
    "applyCmdArg",  #583 (line in Coconut source)
    "Message",  #584 (line in Coconut source)
    "Password",  #585 (line in Coconut source)
    "addPasswordChar",  #586 (line in Coconut source)
    "deletePasswordChar",  #587 (line in Coconut source)
    "Grapheme",  #588 (line in Coconut source)
    "Graphemes",  #589 (line in Coconut source)
    "Prefix",  #590 (line in Coconut source)
    "LineChars"]  #591 (line in Coconut source)
