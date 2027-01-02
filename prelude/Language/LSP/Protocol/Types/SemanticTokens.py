#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x457b442f

# Compiled with Coconut version 3.4.0-post_dev142
# This file was compiled from ../../../../../prelude-source/Language/LSP/Protocol/Types/SemanticTokens.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Language.LSP.Protocol.Types.SemanticTokens: what the words of a program are,
for editors to color, which are sent as five numbers each.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev142', '39', True)
    _coconut_cached__coconut__ = _coconut_sys.modules.get('__coconut__')
    _coconut_file_dir = _coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.abspath(__file__))))))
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
            _coconut_module_name = ".".join((__name__ if "__path__" in globals() else __name__.rpartition(".")[0]).split(".")[:-4])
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

from prelude.base.deriving import Ord  #8 (line in Coconut source)
from prelude.base.deriving import deriving  #8 (line in Coconut source)
from prelude.base.types import Either  #9 (line in Coconut source)
from prelude.base.types import Just  #9 (line in Coconut source)
from prelude.base.types import Left  #9 (line in Coconut source)
from prelude.base.types import Right  #9 (line in Coconut source)
from prelude.Data.Algorithm.Diff import Both  #10 (line in Coconut source)
from prelude.Data.Algorithm.Diff import First  #10 (line in Coconut source)
from prelude.Data.Algorithm.Diff import Second  #10 (line in Coconut source)
from prelude.Data.Algorithm.Diff import getGroupedDiff  #10 (line in Coconut source)
from prelude.Language.LSP.Protocol.Types.Enumerations import SemanticTokenModifiers  #11 (line in Coconut source)
from prelude.Language.LSP.Protocol.Types.Enumerations import SemanticTokenTypes  #11 (line in Coconut source)
from prelude.Language.LSP.Protocol.Types.Structures import SemanticTokens  #15 (line in Coconut source)
from prelude.Language.LSP.Protocol.Types.Structures import SemanticTokensDelta  #15 (line in Coconut source)
from prelude.Language.LSP.Protocol.Types.Structures import SemanticTokensEdit  #15 (line in Coconut source)
from prelude.Language.LSP.Protocol.Types.Structures import SemanticTokensLegend  #15 (line in Coconut source)

defaultSemanticTokensLegend = SemanticTokensLegend(  #22 (line in Coconut source)
    [kind.value for kind in SemanticTokenTypes],  #23 (line in Coconut source)
    [modifier.value for modifier in SemanticTokenModifiers])  #24 (line in Coconut source)

if TYPE_CHECKING:  #27 (line in Coconut source)
    _Type = _coconut.TypeAliasType("_Type", '_coconut.typing.Union[SemanticTokenTypes, str]')  # type: _coconut.typing.TypeAlias  #27 (line in Coconut source)
else:  #27 (line in Coconut source)
    _Type = _coconut_type_alias('_Type', '_coconut.typing.Union[SemanticTokenTypes, str]', _coconut.globals())  #27 (line in Coconut source)

if TYPE_CHECKING:  #28 (line in Coconut source)
    _Modifier = _coconut.TypeAliasType("_Modifier", '_coconut.typing.Union[SemanticTokenModifiers, str]')  # type: _coconut.typing.TypeAlias  #28 (line in Coconut source)
else:  #28 (line in Coconut source)
    _Modifier = _coconut_type_alias('_Modifier', '_coconut.typing.Union[SemanticTokenModifiers, str]', _coconut.globals())  #28 (line in Coconut source)



@deriving(Ord)  #31 (line in Coconut source)
class SemanticTokenAbsolute(_coconut.NamedTuple("SemanticTokenAbsolute", [("line", 'int'), ("startChar", 'int'), ("length", 'int'), ("tokenType", '_Type'), ("tokenModifiers", '_coconut.typing.Sequence[_Modifier]')])):  #32 (line in Coconut source)
    """
    data SemanticTokenAbsolute
    -- a token, by where it is
    """  #42 (line in Coconut source)


    __slots__ = ()  #32 (line in Coconut source)
    _coconut_is_data = True  #32 (line in Coconut source)
    __match_args__ = ('line', 'startChar', 'length', 'tokenType', 'tokenModifiers')  #32 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #32 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #32 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #32 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #32 (line in Coconut source)
    def __eq__(self, other):  #32 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #32 (line in Coconut source)
    def __hash__(self):  #32 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #32 (line in Coconut source)
    if not TYPE_CHECKING:  #32 (line in Coconut source)
        line: int  #32 (line in Coconut source)
        startChar: int  #32 (line in Coconut source)
        length: int  #32 (line in Coconut source)
        tokenType: _Type  #32 (line in Coconut source)
        tokenModifiers: _coconut.typing.Sequence[_Modifier]  #32 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #32 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #32 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #32 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #32 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #32 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (line, startChar, length, tokenType, tokenModifiers,) = _coconut.data_field_getters(5)  #32 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #32 (line in Coconut source)
    def __new__(cls,  #32 (line in Coconut source)
        line: int,  #33 (line in Coconut source)
        startChar: int,  #34 (line in Coconut source)
        length: int,  #35 (line in Coconut source)
        tokenType: _Type,  #36 (line in Coconut source)
        tokenModifiers: _coconut.typing.Sequence[_Modifier]=()):  #37 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (line, startChar, length, tokenType, tokenModifiers))  #32 (line in Coconut source)
    if not TYPE_CHECKING:  #32 (line in Coconut source)
        _coconut_data_defaults = {4: __new__.__defaults__[0]}  #32 (line in Coconut source)
        _field_defaults = {"tokenModifiers": __new__.__defaults__[0]}  #32 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('line', 'startChar', 'length', 'tokenType', 'tokenModifiers'))  #32 (line in Coconut source)

@deriving(Ord)  #45 (line in Coconut source)
class SemanticTokenRelative(_coconut.NamedTuple("SemanticTokenRelative", [("deltaLine", 'int'), ("deltaStartChar", 'int'), ("length", 'int'), ("tokenType", '_Type'), ("tokenModifiers", '_coconut.typing.Sequence[_Modifier]')])):  #46 (line in Coconut source)
    """
    data SemanticTokenRelative
    -- a token, by how far it is from the one before: of its line, or else of its
    --  start
    """  #57 (line in Coconut source)


    __slots__ = ()  #46 (line in Coconut source)
    _coconut_is_data = True  #46 (line in Coconut source)
    __match_args__ = ('deltaLine', 'deltaStartChar', 'length', 'tokenType', 'tokenModifiers')  #46 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #46 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #46 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #46 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #46 (line in Coconut source)
    def __eq__(self, other):  #46 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #46 (line in Coconut source)
    def __hash__(self):  #46 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #46 (line in Coconut source)
    if not TYPE_CHECKING:  #46 (line in Coconut source)
        deltaLine: int  #46 (line in Coconut source)
        deltaStartChar: int  #46 (line in Coconut source)
        length: int  #46 (line in Coconut source)
        tokenType: _Type  #46 (line in Coconut source)
        tokenModifiers: _coconut.typing.Sequence[_Modifier]  #46 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #46 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #46 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #46 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #46 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #46 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (deltaLine, deltaStartChar, length, tokenType, tokenModifiers,) = _coconut.data_field_getters(5)  #46 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #46 (line in Coconut source)
    def __new__(cls,  #46 (line in Coconut source)
        deltaLine: int,  #47 (line in Coconut source)
        deltaStartChar: int,  #48 (line in Coconut source)
        length: int,  #49 (line in Coconut source)
        tokenType: _Type,  #50 (line in Coconut source)
        tokenModifiers: _coconut.typing.Sequence[_Modifier]=()):  #51 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (deltaLine, deltaStartChar, length, tokenType, tokenModifiers))  #46 (line in Coconut source)
    if not TYPE_CHECKING:  #46 (line in Coconut source)
        _coconut_data_defaults = {4: __new__.__defaults__[0]}  #46 (line in Coconut source)
        _field_defaults = {"tokenModifiers": __new__.__defaults__[0]}  #46 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('deltaLine', 'deltaStartChar', 'length', 'tokenType', 'tokenModifiers'))  #46 (line in Coconut source)

def relativizeTokens(  #60 (line in Coconut source)
    tokens: _coconut.typing.Sequence[SemanticTokenAbsolute]  #61 (line in Coconut source)
    ) -> T.List[SemanticTokenRelative]:  #62 (line in Coconut source)
    """
    relativizeTokens :: [SemanticTokenAbsolute] -> [SemanticTokenRelative]
    """  #65 (line in Coconut source)
    return [  #66 (line in Coconut source)
        SemanticTokenRelative(  #67 (line in Coconut source)
            line - lastLine,  #68 (line in Coconut source)
            char - (lastChar if line == lastLine else 0),  #69 (line in Coconut source)
            length,  #70 (line in Coconut source)
            kind,  #71 (line in Coconut source)
            modifiers)  #72 (line in Coconut source)
        for (lastLine, lastChar), (line, char, length, kind, modifiers) in zip(  #74 (line in Coconut source)
            ((0, 0), *((token.line, token.startChar) for token in tokens)), tokens)]  #75 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(relativizeTokens)  #60 (line in Coconut source)


def absolutizeTokens(  #80 (line in Coconut source)
    tokens: _coconut.typing.Sequence[SemanticTokenRelative]  #81 (line in Coconut source)
    ) -> T.List[SemanticTokenAbsolute]:  #82 (line in Coconut source)
    """
    absolutizeTokens :: [SemanticTokenRelative] -> [SemanticTokenAbsolute]
    """  #85 (line in Coconut source)
    return [  #86 (line in Coconut source)
        SemanticTokenAbsolute(  #87 (line in Coconut source)
            line, char, token.length, token.tokenType, token.tokenModifiers)  #88 (line in Coconut source)
        for (line, char), token in zip(  #90 (line in Coconut source)
            _coconut_iter_getitem(scan(_moved, tokens, (0, 0)), _coconut.slice(1, None)),  #91 (line in Coconut source)
            tokens)]  #92 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(absolutizeTokens)  #80 (line in Coconut source)


def _moved(at: (_coconut.typing.Tuple[int, int]), token: SemanticTokenRelative) -> (_coconut.typing.Tuple[int, int]):  #97 (line in Coconut source)
    return (at[0] + token.deltaLine,  #98 (line in Coconut source)
        token.deltaStartChar + (at[1] if token.deltaLine == 0 else 0))  #99 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_moved)  #97 (line in Coconut source)


@_coconut_tco  #103 (line in Coconut source)
def encodeTokens(  #103 (line in Coconut source)
    legend: SemanticTokensLegend,  #104 (line in Coconut source)
    tokens: _coconut.typing.Sequence[SemanticTokenRelative]  #105 (line in Coconut source)
    ) -> Either[str, T.List[int]]:  #106 (line in Coconut source)
    """
    encodeTokens :: SemanticTokensLegend -> [SemanticTokenRelative] -> Either Text [UInt]
    -- Left if the legend hasn't got one of the types or modifiers
    """  #110 (line in Coconut source)
    _coconut_where_types_0 = {name: n for n, name in reversed(list(enumerate(legend.tokenTypes)))}  #126 (line in Coconut source)
    _coconut_where_bits_0 = {name: 1 << n for n, name in enumerate(legend.tokenModifiers)}  #127 (line in Coconut source)
    _coconut_where_unknown_0 = next((  #128 (line in Coconut source)
            (what, str.__str__(name))  #130 (line in Coconut source)
            for token in tokens  #131 (line in Coconut source)
            for what, known, names in (  #132 (line in Coconut source)
                ("type", _coconut_where_types_0, (token.tokenType,)),  #133 (line in Coconut source)
                ("modifier", _coconut_where_bits_0, token.tokenModifiers))  #134 (line in Coconut source)
            for name in names  #136 (line in Coconut source)
            if name not in known),  #137 (line in Coconut source)
        None)  #139 (line in Coconut source)


    if _coconut_where_unknown_0 is not None:  #112 (line in Coconut source)
        return _coconut_tail_call_of(Left)(f"Semantic token {_coconut_where_unknown_0[0]} {_coconut_where_unknown_0[1]} did not appear in the legend")  #112 (line in Coconut source)
    return _coconut_tail_call_of(Right)([  #114 (line in Coconut source)
                n  #116 (line in Coconut source)
                for token in tokens  #117 (line in Coconut source)
                for n in (  #118 (line in Coconut source)
                    *token[:3],  #119 (line in Coconut source)
                    _coconut_where_types_0[token.tokenType],  #120 (line in Coconut source)
                    reduce((_coconut.operator.or_), map(_coconut_partial(_coconut.operator.getitem, _coconut_where_bits_0), token.tokenModifiers), 0))])  #121 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(encodeTokens)  #103 (line in Coconut source)


_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #144 (line in Coconut source)
if TYPE_CHECKING:  #144 (line in Coconut source)
    class _coconut_data_fields_Edit(_coconut.typing.Tuple['int', 'int', '_coconut.typing.Sequence[_coconut_typevar_A_0]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_0]):  #144 (line in Coconut source)
        __match_args__ = ('editStart', 'editDeleteCount', 'editInsertions')  #144 (line in Coconut source)
        def __new__(cls, editStart: 'int', editDeleteCount: 'int', editInsertions: '_coconut.typing.Sequence[_coconut_typevar_A_0]'):  #144 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #144 (line in Coconut source)
        @_coconut.property  #144 (line in Coconut source)
        def editStart(self) -> 'int':  #144 (line in Coconut source)
            raise _coconut.NotImplementedError()  #144 (line in Coconut source)
        @_coconut.property  #144 (line in Coconut source)
        def editDeleteCount(self) -> 'int':  #144 (line in Coconut source)
            raise _coconut.NotImplementedError()  #144 (line in Coconut source)
        @_coconut.property  #144 (line in Coconut source)
        def editInsertions(self) -> '_coconut.typing.Sequence[_coconut_typevar_A_0]':  #144 (line in Coconut source)
            raise _coconut.NotImplementedError()  #144 (line in Coconut source)
else:  #144 (line in Coconut source)
    class _coconut_data_fields_Edit(_coconut.NamedTuple("Edit", [("editStart", 'int'), ("editDeleteCount", 'int'), ("editInsertions", '_coconut.typing.Sequence[_coconut_typevar_A_0]')]), _coconut.typing.Generic[_coconut_typevar_A_0]):  #144 (line in Coconut source)
        __slots__ = ()  #144 (line in Coconut source)
@deriving(Ord)  #143 (line in Coconut source)
class Edit(_coconut_data_fields_Edit[_coconut_typevar_A_0], _coconut.typing.Generic[_coconut_typevar_A_0]):  #144 (line in Coconut source)
    """
    data Edit a = Edit {editStart :: UInt, editDeleteCount :: UInt, editInsertions :: [a]}
    """  #147 (line in Coconut source)


    __slots__ = ()  #144 (line in Coconut source)
    _coconut_is_data = True  #144 (line in Coconut source)
    __match_args__ = ('editStart', 'editDeleteCount', 'editInsertions')  #144 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #144 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #144 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #144 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #144 (line in Coconut source)
    def __eq__(self, other):  #144 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #144 (line in Coconut source)
    def __hash__(self):  #144 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #144 (line in Coconut source)
    if not TYPE_CHECKING:  #144 (line in Coconut source)
        editStart: int  #144 (line in Coconut source)
        editDeleteCount: int  #144 (line in Coconut source)
        editInsertions: _coconut.typing.Sequence[_coconut_typevar_A_0]  #144 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #144 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #144 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #144 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #144 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #144 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #144 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (editStart, editDeleteCount, editInsertions,) = _coconut.data_field_getters(3)  #144 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #144 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('editStart', 'editDeleteCount', 'editInsertions'))  #144 (line in Coconut source)

_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #150 (line in Coconut source)

@_coconut_tco  #154 (line in Coconut source)
def computeEdits(old: _coconut.typing.Sequence[_coconut_typevar_A_1], new: _coconut.typing.Sequence[_coconut_typevar_A_1]) -> T.List[Edit[_coconut_typevar_A_1]]:  #150 (line in Coconut source)
    """
    computeEdits :: Eq a => [a] -> [a] -> [Edit a]
    -- computeEdits([1, 2, 3], [1, 4, 5, 3]) == [Edit(1, 1, [4, 5])]
    """  #154 (line in Coconut source)
    return _coconut_tail_call_of(_edits)(0, None, tuple(getGroupedDiff(old, new)), ())  #155 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(computeEdits)  #150 (line in Coconut source)


if TYPE_CHECKING:  #158 (line in Coconut source)
    @_coconut_tco  #158 (line in Coconut source)
    def _edits(at: int, edit: _coconut.typing.Optional[Edit[T.Any]], diffs: _coconut.typing.Sequence[T.Any], done: _coconut.typing.Sequence[Edit[T.Any]]) -> T.List[Edit[T.Any]]:  #158 (line in Coconut source)
        """The edits from a place in the old list on, the first of which has started."""  #158 (line in Coconut source)

        _coconut_case_fields_0 = _coconut_match_fields(None, First, 'First', 1)  # type: _coconut_matched_fields  #167 (line in Coconut source)
        _coconut_case_fields_1 = _coconut_match_fields(None, Second, 'Second', 1)  # type: _coconut_matched_fields  #174 (line in Coconut source)
        _coconut_case_fields_2 = _coconut_match_fields(None, Both, 'Both', 2)  # type: _coconut_matched_fields  #181 (line in Coconut source)
        _coconut_case_item_0 = diffs  #166 (line in Coconut source)
        if _coconut.bool():  #166 (line in Coconut source)
            return list(done) + ([] if edit is None else [edit,])  #166 (line in Coconut source)
        _coconut.must_not_be_text(_coconut.matched_text((diffs,)))  #167 (line in Coconut source)
        if _coconut.isinstance(diffs, _coconut.abc.Sequence) and not _coconut.isinstance(diffs, (_coconut.str, _coconut.bytes)) and _coconut.len(diffs) >= 1 and _coconut.bool():  #167 (line in Coconut source)
            _coconut_case_item_1 = diffs[0]  # pyright: ignore[reportGeneralTypeIssues]  #167 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_1, First)  #167 (line in Coconut source)
            gone = _coconut.data_fields_tuple(_coconut.fields_of(First)(_coconut_case_item_1))[0]  #167 (line in Coconut source)
            _coconut_case_rest_0 = _coconut.tuple(diffs)[1:]  #167 (line in Coconut source)
            _coconut_where_started_0 = (Edit(at, 0, []) if edit is None else edit)  #173 (line in Coconut source)
            return _edits(  #167 (line in Coconut source)
                at + len(gone),  #168 (line in Coconut source)
                _coconut_where_started_0._replace(editDeleteCount=_coconut_where_started_0.editDeleteCount + len(gone)), _coconut_case_rest_0, done)  #169 (line in Coconut source)

        _coconut.must_not_be_text(_coconut.matched_text((diffs,)))  #174 (line in Coconut source)
        if _coconut.isinstance(diffs, _coconut.abc.Sequence) and not _coconut.isinstance(diffs, (_coconut.str, _coconut.bytes)) and _coconut.len(diffs) >= 1 and _coconut.bool():  #174 (line in Coconut source)
            _coconut_case_item_2 = diffs[0]  # pyright: ignore[reportGeneralTypeIssues]  #174 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_2, Second)  #174 (line in Coconut source)
            added = _coconut.data_fields_tuple(_coconut.fields_of(Second)(_coconut_case_item_2))[0]  #174 (line in Coconut source)
            _coconut_case_rest_1 = _coconut.tuple(diffs)[1:]  #174 (line in Coconut source)
            _coconut_where_started_1 = (Edit(at, 0, []) if edit is None else edit)  #180 (line in Coconut source)
            return _edits(  #174 (line in Coconut source)
                at,  #175 (line in Coconut source)
                _coconut_where_started_1._replace(editInsertions=[*_coconut_where_started_1.editInsertions, *added]), _coconut_case_rest_1, done)  #176 (line in Coconut source)

        _coconut.must_not_be_text(_coconut.matched_text((diffs,)))  #181 (line in Coconut source)
        if _coconut.isinstance(diffs, _coconut.abc.Sequence) and not _coconut.isinstance(diffs, (_coconut.str, _coconut.bytes)) and _coconut.len(diffs) >= 1 and _coconut.bool():  #181 (line in Coconut source)
            _coconut_case_item_3 = diffs[0]  # pyright: ignore[reportGeneralTypeIssues]  #181 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_3, Both)  #181 (line in Coconut source)
            same = _coconut.data_fields_tuple(_coconut.fields_of(Both)(_coconut_case_item_3))[0]  #181 (line in Coconut source)
            _coconut_case_rest_2 = _coconut.tuple(diffs)[1:]  #181 (line in Coconut source)
            return _edits(at + len(same), None, _coconut_case_rest_2, done if edit is None else (*done, edit))  #182 (line in Coconut source)


        raise _coconut.NotImplementedError  #158 (line in Coconut source)
else:  #158 (line in Coconut source)
    @_coconut_tco  #158 (line in Coconut source)
    @_coconut_match_params('3 at, edit, diffs, done', {"at": 'int', "edit": '_coconut.typing.Optional[Edit[T.Any]]', "diffs": '_coconut.typing.Sequence[T.Any]', "done": '_coconut.typing.Sequence[Edit[T.Any]]', "return": 'T.List[Edit[T.Any]]'})  #158 (line in Coconut source)
    def _edits(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #158 (line in Coconut source)
        """The edits from a place in the old list on, the first of which has started."""  #158 (line in Coconut source)
        while True:  #158 (line in Coconut source)

            _coconut_match_check_0 = False  # type: _coconut.bool  #158 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #158 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #158 (line in Coconut source)
            _coconut_match_kwargs_store = _coconut_match_kwargs  #158 (line in Coconut source)
            if not _coconut_match_check_0:  #166 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #166 (line in Coconut source)
                if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (3 <= _coconut_match_args_len <= 4) and ("edit" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 3) != ("done" in _coconut_match_kwargs)):  #166 (line in Coconut source)
                    _coconut_match_set_name_edit = _coconut_match_args[1]  #166 (line in Coconut source)
                    _coconut_match_temp_0 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("done")  #166 (line in Coconut source)
                    if _coconut_match_args[2] == (()):  #166 (line in Coconut source)
                        _coconut_match_set_name_done = _coconut_match_temp_0  #166 (line in Coconut source)
                        if not _coconut_match_kwargs:  #166 (line in Coconut source)
                            _coconut_match_check_0 = True  #166 (line in Coconut source)
                if _coconut_match_check_0:  #166 (line in Coconut source)
                    edit = _coconut_match_set_name_edit  #166 (line in Coconut source)
                    done = _coconut_match_set_name_done  #166 (line in Coconut source)

                    return list(done) + ([] if edit is None else [edit,])  #166 (line in Coconut source)

            if not _coconut_match_check_0:  #167 (line in Coconut source)
                if not TYPE_CHECKING:  #167 (line in Coconut source)
                    _coconut_case_fact_0 = (_coconut.len(_coconut_match_args[2]) if (_coconut.isinstance(_coconut_match_args[2], _coconut.tuple) or _coconut.isinstance(_coconut_match_args[2], _coconut.list) or _coconut.isinstance(_coconut_match_args[2], _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_args[2], "ndim", 1) != 0)) else -1) if 3 <= _coconut_match_args_len <= 4 else -1  #167 (line in Coconut source)
                if TYPE_CHECKING or _coconut_case_fact_0 >= 1:  #167 (line in Coconut source)
                    _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #167 (line in Coconut source)
                    if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (3 <= _coconut_match_args_len <= 4) and ("at" not in _coconut_match_kwargs) and ("edit" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 3) != ("done" in _coconut_match_kwargs)):  #167 (line in Coconut source)
                        _coconut_match_set_name_at = _coconut_match_args[0]  #167 (line in Coconut source)
                        _coconut_match_set_name_edit = _coconut_match_args[1]  #167 (line in Coconut source)
                        _coconut_match_temp_1 = _coconut_match_args[2]  #167 (line in Coconut source)
                        _coconut_match_temp_2 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("done")  #167 (line in Coconut source)
                        if ((_coconut.isinstance(_coconut_match_temp_1, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_1, _coconut.list) or _coconut.isinstance(_coconut_match_temp_1, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_1, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_1) >= 1):  #167 (line in Coconut source)
                            _coconut_match_temp_3 = _coconut_match_temp_1[0]  #167 (line in Coconut source)
                            _coconut_match_set_name_done = _coconut_match_temp_2  #167 (line in Coconut source)
                            if _coconut.isinstance(_coconut_match_temp_3, First if TYPE_CHECKING or _coconut_type(First) is _coconut_type else _coconut_checkable(First)):  #167 (line in Coconut source)
                                _coconut_match_temp_4 = _coconut_match_fields(_coconut_match_temp_3, First, 'First', 1)  # type: _coconut_matched_fields  #167 (line in Coconut source)
                                _coconut_match_temp_5 = _coconut.tuple(_coconut_match_temp_1)[1:]  #167 (line in Coconut source)
                                if _coconut_match_temp_4 is not None:  #167 (line in Coconut source)
                                    _coconut_match_set_name_gone = _coconut_match_temp_4[0]  #167 (line in Coconut source)
                                    _coconut_match_set_name_rest = _coconut_match_temp_5  #167 (line in Coconut source)
                                    if not _coconut_match_kwargs:  #167 (line in Coconut source)
                                        _coconut_match_check_0 = True  #167 (line in Coconut source)
                                elif not TYPE_CHECKING and _coconut_match_temp_4 is None:  #167 (line in Coconut source)
                                    _coconut_match_check_0 = None  #167 (line in Coconut source)
                                    _coconut_match_left_out_0 = (_coconut_match_temp_3, First, 'First', 1, ())  #167 (line in Coconut source)
                    if _coconut_match_check_0:  #167 (line in Coconut source)
                        at = _coconut_match_set_name_at  #167 (line in Coconut source)
                        edit = _coconut_match_set_name_edit  #167 (line in Coconut source)
                        gone = _coconut_match_set_name_gone  #167 (line in Coconut source)
                        rest = _coconut_match_set_name_rest  #167 (line in Coconut source)
                        done = _coconut_match_set_name_done  #167 (line in Coconut source)
                        if _coconut_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_1, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_1, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_1, _coconut.str_like_types)):  #167 (line in Coconut source)
                            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case(at, edit, (First(gone),) + rest, done)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #167 (line in Coconut source)

                        _coconut_where_started_0 = (Edit(at, 0, []) if edit is None else edit)  #173 (line in Coconut source)
                        try:  #167 (line in Coconut source)
                            _coconut_tre_check_0 = _edits is _coconut_recursive_func_0  #167 (line in Coconut source)
                        except _coconut.NameError:  #167 (line in Coconut source)
                            _coconut_tre_check_0 = False  #167 (line in Coconut source)
                        if not TYPE_CHECKING and _coconut_tre_check_0:  #167 (line in Coconut source)
                            (_coconut_match_args, _coconut_match_kwargs,) = (  #167 (line in Coconut source)
                                at + len(gone),  #168 (line in Coconut source)
                                _coconut_where_started_0._replace(editDeleteCount=_coconut_where_started_0.editDeleteCount + len(gone)), rest, done,), {}  #169 (line in Coconut source)
                            continue  #167 (line in Coconut source)
                        else:  #167 (line in Coconut source)
                            return _coconut_tail_call_of(_edits)(  #167 (line in Coconut source)
                                at + len(gone),  #168 (line in Coconut source)
                                _coconut_where_started_0._replace(editDeleteCount=_coconut_where_started_0.editDeleteCount + len(gone)),  #169 (line in Coconut source)
                                rest,  #170 (line in Coconut source)
                                done)  #171 (line in Coconut source)



            if not _coconut_match_check_0:  #174 (line in Coconut source)
                if TYPE_CHECKING or _coconut_case_fact_0 >= 1:  #174 (line in Coconut source)
                    _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #174 (line in Coconut source)
                    if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (3 <= _coconut_match_args_len <= 4) and ("at" not in _coconut_match_kwargs) and ("edit" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 3) != ("done" in _coconut_match_kwargs)):  #174 (line in Coconut source)
                        _coconut_match_set_name_at = _coconut_match_args[0]  #174 (line in Coconut source)
                        _coconut_match_set_name_edit = _coconut_match_args[1]  #174 (line in Coconut source)
                        _coconut_match_temp_6 = _coconut_match_args[2]  #174 (line in Coconut source)
                        _coconut_match_temp_7 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("done")  #174 (line in Coconut source)
                        if ((_coconut.isinstance(_coconut_match_temp_6, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_6, _coconut.list) or _coconut.isinstance(_coconut_match_temp_6, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_6, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_6) >= 1):  #174 (line in Coconut source)
                            _coconut_match_temp_8 = _coconut_match_temp_6[0]  #174 (line in Coconut source)
                            _coconut_match_set_name_done = _coconut_match_temp_7  #174 (line in Coconut source)
                            if _coconut.isinstance(_coconut_match_temp_8, Second if TYPE_CHECKING or _coconut_type(Second) is _coconut_type else _coconut_checkable(Second)):  #174 (line in Coconut source)
                                _coconut_match_temp_9 = _coconut_match_fields(_coconut_match_temp_8, Second, 'Second', 1)  # type: _coconut_matched_fields  #174 (line in Coconut source)
                                _coconut_match_temp_10 = _coconut.tuple(_coconut_match_temp_6)[1:]  #174 (line in Coconut source)
                                if _coconut_match_temp_9 is not None:  #174 (line in Coconut source)
                                    _coconut_match_set_name_added = _coconut_match_temp_9[0]  #174 (line in Coconut source)
                                    _coconut_match_set_name_rest = _coconut_match_temp_10  #174 (line in Coconut source)
                                    if not _coconut_match_kwargs:  #174 (line in Coconut source)
                                        _coconut_match_check_0 = True  #174 (line in Coconut source)
                                elif not TYPE_CHECKING and _coconut_match_temp_9 is None:  #174 (line in Coconut source)
                                    _coconut_match_check_0 = None  #174 (line in Coconut source)
                                    _coconut_match_left_out_0 = (_coconut_match_temp_8, Second, 'Second', 1, ())  #174 (line in Coconut source)
                    if _coconut_match_check_0:  #174 (line in Coconut source)
                        at = _coconut_match_set_name_at  #174 (line in Coconut source)
                        edit = _coconut_match_set_name_edit  #174 (line in Coconut source)
                        added = _coconut_match_set_name_added  #174 (line in Coconut source)
                        rest = _coconut_match_set_name_rest  #174 (line in Coconut source)
                        done = _coconut_match_set_name_done  #174 (line in Coconut source)
                        if _coconut_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_6, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_6, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_6, _coconut.str_like_types)):  #174 (line in Coconut source)
                            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case(at, edit, (Second(added),) + rest, done)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #174 (line in Coconut source)

                        _coconut_where_started_1 = (Edit(at, 0, []) if edit is None else edit)  #180 (line in Coconut source)
                        try:  #174 (line in Coconut source)
                            _coconut_tre_check_0 = _edits is _coconut_recursive_func_0  #174 (line in Coconut source)
                        except _coconut.NameError:  #174 (line in Coconut source)
                            _coconut_tre_check_0 = False  #174 (line in Coconut source)
                        if not TYPE_CHECKING and _coconut_tre_check_0:  #174 (line in Coconut source)
                            (_coconut_match_args, _coconut_match_kwargs,) = (at,  #174 (line in Coconut source)
                                _coconut_where_started_1._replace(editInsertions=[*_coconut_where_started_1.editInsertions, *added]), rest, done,), {}  #176 (line in Coconut source)
                            continue  #174 (line in Coconut source)
                        else:  #174 (line in Coconut source)
                            return _coconut_tail_call_of(_edits)(at,  #174 (line in Coconut source)
                                _coconut_where_started_1._replace(editInsertions=[*_coconut_where_started_1.editInsertions, *added]),  #176 (line in Coconut source)
                                rest,  #177 (line in Coconut source)
                                done)  #178 (line in Coconut source)



            if not _coconut_match_check_0:  #181 (line in Coconut source)
                if TYPE_CHECKING or _coconut_case_fact_0 >= 1:  #181 (line in Coconut source)
                    _coconut_match_kwargs = _coconut_match_kwargs_store  #181 (line in Coconut source)
                    if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (3 <= _coconut_match_args_len <= 4) and ("at" not in _coconut_match_kwargs) and ("edit" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 3) != ("done" in _coconut_match_kwargs)):  #181 (line in Coconut source)
                        _coconut_match_set_name_at = _coconut_match_args[0]  #181 (line in Coconut source)
                        _coconut_match_set_name_edit = _coconut_match_args[1]  #181 (line in Coconut source)
                        _coconut_match_temp_11 = _coconut_match_args[2]  #181 (line in Coconut source)
                        _coconut_match_temp_12 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("done")  #181 (line in Coconut source)
                        if ((_coconut.isinstance(_coconut_match_temp_11, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_11, _coconut.list) or _coconut.isinstance(_coconut_match_temp_11, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_11, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_11) >= 1):  #181 (line in Coconut source)
                            _coconut_match_temp_13 = _coconut_match_temp_11[0]  #181 (line in Coconut source)
                            _coconut_match_set_name_done = _coconut_match_temp_12  #181 (line in Coconut source)
                            if _coconut.isinstance(_coconut_match_temp_13, Both if TYPE_CHECKING or _coconut_type(Both) is _coconut_type else _coconut_checkable(Both)):  #181 (line in Coconut source)
                                _coconut_match_temp_14 = _coconut_match_fields(_coconut_match_temp_13, Both, 'Both', 2)  # type: _coconut_matched_fields  #181 (line in Coconut source)
                                _coconut_match_temp_15 = _coconut.tuple(_coconut_match_temp_11)[1:]  #181 (line in Coconut source)
                                if _coconut_match_temp_14 is not None:  #181 (line in Coconut source)
                                    _coconut_match_set_name_same = _coconut_match_temp_14[0]  #181 (line in Coconut source)
                                    _coconut_match_set_name_rest = _coconut_match_temp_15  #181 (line in Coconut source)
                                    if not _coconut_match_kwargs:  #181 (line in Coconut source)
                                        _coconut_match_check_0 = True  #181 (line in Coconut source)
                                elif not TYPE_CHECKING and _coconut_match_temp_14 is None:  #181 (line in Coconut source)
                                    _coconut_match_check_0 = None  #181 (line in Coconut source)
                                    _coconut_match_left_out_0 = (_coconut_match_temp_13, Both, 'Both', 2, ())  #181 (line in Coconut source)
                    if _coconut_match_check_0:  #181 (line in Coconut source)
                        at = _coconut_match_set_name_at  #181 (line in Coconut source)
                        edit = _coconut_match_set_name_edit  #181 (line in Coconut source)
                        same = _coconut_match_set_name_same  #181 (line in Coconut source)
                        rest = _coconut_match_set_name_rest  #181 (line in Coconut source)
                        done = _coconut_match_set_name_done  #181 (line in Coconut source)
                        if _coconut_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_11, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_11, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_11, _coconut.str_like_types)):  #181 (line in Coconut source)
                            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case(at, edit, (Both(same, _),) + rest, done)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #181 (line in Coconut source)

                        try:  #182 (line in Coconut source)
                            _coconut_tre_check_0 = _edits is _coconut_recursive_func_0  #182 (line in Coconut source)
                        except _coconut.NameError:  #182 (line in Coconut source)
                            _coconut_tre_check_0 = False  #182 (line in Coconut source)
                        if not TYPE_CHECKING and _coconut_tre_check_0:  #182 (line in Coconut source)
                            (_coconut_match_args, _coconut_match_kwargs,) = (at + len(same), None, rest, done if edit is None else (*done, edit),), {}  #182 (line in Coconut source)
                            continue  #182 (line in Coconut source)
                        else:  #182 (line in Coconut source)
                            return _coconut_tail_call_of(_edits)(at + len(same), None, rest, done if edit is None else (*done, edit))  #182 (line in Coconut source)




            if not _coconut_match_check_0:  #158 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def _edits', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_0 is None and _coconut_match_left_out_0)  #158 (line in Coconut source)
            return None  #158 (line in Coconut source)

    _coconut_recursive_func_0 = _edits  #158 (line in Coconut source)



@_coconut_tco  #185 (line in Coconut source)
def makeSemanticTokens(  #185 (line in Coconut source)
    legend: SemanticTokensLegend,  #186 (line in Coconut source)
    tokens: _coconut.typing.Sequence[SemanticTokenAbsolute]  #187 (line in Coconut source)
    ) -> Either[str, SemanticTokens]:  #188 (line in Coconut source)
    """
    makeSemanticTokens :: SemanticTokensLegend -> [SemanticTokenAbsolute] -> Either Text SemanticTokens
    """  #191 (line in Coconut source)
    return _coconut_tail_call_of(encodeTokens(legend, relativizeTokens(tokens)).__fmap__)(SemanticTokens)  #192 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(makeSemanticTokens)  #185 (line in Coconut source)


@_coconut_tco  #195 (line in Coconut source)
def makeSemanticTokensDelta(  #195 (line in Coconut source)
    previous: SemanticTokens,  #196 (line in Coconut source)
    current: SemanticTokens  #197 (line in Coconut source)
    ) -> SemanticTokensDelta:  #198 (line in Coconut source)
    """
    makeSemanticTokensDelta :: SemanticTokens -> SemanticTokens -> SemanticTokensDelta
    """  #201 (line in Coconut source)
    return _coconut_tail_call_of(SemanticTokensDelta)([  #202 (line in Coconut source)
            SemanticTokensEdit(start, deleted, Just(added))  #204 (line in Coconut source)
            for start, deleted, added in computeEdits(previous.data, current.data)])  #205 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(makeSemanticTokensDelta)  #195 (line in Coconut source)


__all__ = [  #210 (line in Coconut source)
    "absolutizeTokens",  #211 (line in Coconut source)
    "computeEdits",  #212 (line in Coconut source)
    "defaultSemanticTokensLegend",  #213 (line in Coconut source)
    "Edit",  #214 (line in Coconut source)
    "encodeTokens",  #215 (line in Coconut source)
    "makeSemanticTokens",  #216 (line in Coconut source)
    "makeSemanticTokensDelta",  #217 (line in Coconut source)
    "relativizeTokens",  #218 (line in Coconut source)
    "SemanticTokenAbsolute",  #219 (line in Coconut source)
    "SemanticTokenRelative"]  #220 (line in Coconut source)
