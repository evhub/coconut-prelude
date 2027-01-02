#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x23bc53d3

# Compiled with Coconut version 3.4.0-post_dev142
# This file was compiled from ../../prelude-source/Hasql/TH.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Hasql.TH: statements whose parameters and results have the types that their
SQL says (the hasql-th package).

    find_user: Statement[str, Maybe[(int; str?)]] = maybeStatement(
        "select id :: int8, name :: text? from users where email = $1 :: text"
    )

Each parameter, and each column of the result, has to have its type after it,
with ::, or as in cast(x as int4). A ? after a type says that it can be NULL:
it's a Maybe then. In an array, the elements' is before the brackets, as in
int4?[]?. A statement with one parameter takes it as it is, and one with
several takes a tuple, and so it is with a row's columns.

(Haskell checks the whole statement's syntax when it's compiled; here, only
what this needs is looked at, when the statement is made. So also what
Haskell's parser doesn't know can be used.)
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev142', '39', True)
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



if TYPE_CHECKING:  #20 (line in Coconut source)
    import typing as T  #20 (line in Coconut source)
else:  #20 (line in Coconut source)
    try:  #20 (line in Coconut source)
        T = _coconut.typing  #20 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #20 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #20 (line in Coconut source)

from prelude.base.types import Unit  #22 (line in Coconut source)
from prelude.base.types import error  #22 (line in Coconut source)
from prelude.Control.Foldl import Fold  #23 (line in Coconut source)
import prelude.Hasql.Decoders as _D  #24 (line in Coconut source)
import prelude.Hasql.Encoders as _E  #25 (line in Coconut source)
from prelude.Hasql.Internal import NonNullable  #26 (line in Coconut source)
from prelude.Hasql.Internal import Nullable  #26 (line in Coconut source)
from prelude.Hasql.Internal import NullableOrNot  #26 (line in Coconut source)
from prelude.Hasql.Lexer import Token  #27 (line in Coconut source)
from prelude.Hasql.Lexer import rendered  #27 (line in Coconut source)
from prelude.Hasql.Lexer import tokens  #27 (line in Coconut source)
from prelude.Hasql.Statement import Statement  #28 (line in Coconut source)
from prelude.Hasql.Statement import preparable  #28 (line in Coconut source)


class _Type(_coconut.NamedTuple("_Type", [("name", 'str'), ("dimensions", 'int'), ("null_elements", 'bool'), ("null", 'bool')])):  #31 (line in Coconut source)
    """A type as it's written, such as int4?[]."""  #32 (line in Coconut source)


    #: the names of types whose encoders and decoders have other names
    __slots__ = ()  #31 (line in Coconut source)
    _coconut_is_data = True  #31 (line in Coconut source)
    __match_args__ = ('name', 'dimensions', 'null_elements', 'null')  #31 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #31 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #31 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #31 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #31 (line in Coconut source)
    def __eq__(self, other):  #31 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #31 (line in Coconut source)
    def __hash__(self):  #31 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #31 (line in Coconut source)
    if not TYPE_CHECKING:  #31 (line in Coconut source)
        name: str  #31 (line in Coconut source)
        dimensions: int  #31 (line in Coconut source)
        null_elements: bool  #31 (line in Coconut source)
        null: bool  #31 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #31 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #31 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #31 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #31 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #31 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (name, dimensions, null_elements, null,) = _coconut.data_field_getters(4)  #31 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #31 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('name', 'dimensions', 'null_elements', 'null'))  #31 (line in Coconut source)

_NAMES: T.Mapping[str, str] = _coconut_frozendict({"int": "int4",  #36 (line in Coconut source)
    "integer": "int4",  #38 (line in Coconut source)
    "smallint": "int2",  #39 (line in Coconut source)
    "bigint": "int8",  #40 (line in Coconut source)
    "real": "float4",  #41 (line in Coconut source)
    "float": "float8",  #42 (line in Coconut source)
    "double precision": "float8",  #43 (line in Coconut source)
    "decimal": "numeric",  #44 (line in Coconut source)
    "dec": "numeric",  #45 (line in Coconut source)
    "boolean": "bool",  #46 (line in Coconut source)
    "character": "bpchar",  #47 (line in Coconut source)
    "char": "bpchar",  #48 (line in Coconut source)
    "character varying": "varchar",  #49 (line in Coconut source)
    "timestamp with time zone": "timestamptz",  #50 (line in Coconut source)
    "timestamp without time zone": "timestamp",  #51 (line in Coconut source)
    "time with time zone": "timetz",  #52 (line in Coconut source)
    "time without time zone": "time"})  #53 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #36 (line in Coconut source)

#: those that there are encoders and decoders of, by these names
_KNOWN: T.FrozenSet[str] = _coconut.frozenset(["bool", "int2", "int4", "int8", "float4", "float8", "numeric", "char", "text",  #57 (line in Coconut source)
    "varchar", "bpchar", "bytea", "date", "timestamp", "timestamptz", "time", "timetz",  #59 (line in Coconut source)
    "interval", "uuid", "inet", "json", "jsonb", "macaddr", "citext", "int4range",  #60 (line in Coconut source)
    "int8range", "numrange", "tsrange", "tstzrange", "daterange", "int4multirange",  #61 (line in Coconut source)
    "int8multirange", "nummultirange", "tsmultirange", "tstzmultirange",  #62 (line in Coconut source)
    "datemultirange",])  #63 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #57 (line in Coconut source)


# Reading types:


@_coconut_tco  #70 (line in Coconut source)
def _word(parts: _coconut.typing.Sequence[Token], at: int) -> str:  #70 (line in Coconut source)
    """The word at a place, or ""."""  #71 (line in Coconut source)
    if at < len(parts) and parts[at].kind == "word":  #72 (line in Coconut source)
        return _coconut_tail_call_of(parts[at].text.lower)()  #72 (line in Coconut source)
    return ""  #72 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_word)  #70 (line in Coconut source)


def _is_symbol(parts: _coconut.typing.Sequence[Token], at: int, text: str) -> bool:  #75 (line in Coconut source)
    return at < len(parts) and parts[at].kind == "symbol" and parts[at].text == text  #76 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_is_symbol)  #75 (line in Coconut source)


def _name_at(parts: _coconut.typing.Sequence[Token], at: int) -> (_coconut.typing.Tuple[str, int]):  #79 (line in Coconut source)
    """A type's name, and where it ends."""  #80 (line in Coconut source)
    if at < len(parts) and parts[at].kind == "name":  #81 (line in Coconut source)
        return (parts[at].text[1:-1], at + 1)  #82 (line in Coconut source)
    first = _word(parts, at) or error(f"there's no type after {rendered(parts[:at])!r}")  #83 (line in Coconut source)
    if (first, _word(parts, at + 1)) in (  #84 (line in Coconut source)
        ("double", "precision"),  #85 (line in Coconut source)
        ("character", "varying")):  #86 (line in Coconut source)
        return (  #88 (line in Coconut source)
            _known(f"{first} {_word(parts, at + 1)}"),  #89 (line in Coconut source)
            _after_modifier(parts, at + 2))  #90 (line in Coconut source)
    after = _after_modifier(parts, at + 1)  #92 (line in Coconut source)
    zone = " ".join([_word(parts, after + i) for i in range(3)])  #93 (line in Coconut source)
    return (  #94 (line in Coconut source)
        (_known(f"{first} {zone}"), after + 3)  #95 (line in Coconut source)
        if first in ("time", "timestamp")  #96 (line in Coconut source)
        and zone in ("with time zone", "without time zone")  #97 (line in Coconut source)
        else (_known(first), after))  #98 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_name_at)  #79 (line in Coconut source)


def _after_modifier(parts: _coconut.typing.Sequence[Token], at: int) -> int:  #102 (line in Coconut source)
    """What's after (10, 2), if that's there."""  #103 (line in Coconut source)
    if not _is_symbol(parts, at, "("):  #104 (line in Coconut source)
        return at  #105 (line in Coconut source)
    end = next(  #106 (line in Coconut source)
        (i for i in range(at, len(parts)) if _is_symbol(parts, i, ")")), len(parts))  #107 (line in Coconut source)
    return end + 1  #109 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_after_modifier)  #102 (line in Coconut source)


@_coconut_tco  #112 (line in Coconut source)
def _known(name: str) -> str:  #112 (line in Coconut source)
    return _coconut_tail_call_of(_NAMES.get)(name, name)  #112 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_known)  #112 (line in Coconut source)


def _marked(parts: _coconut.typing.Sequence[Token], at: int) -> bool:  #115 (line in Coconut source)
    """Whether there's a ? right after a type (with a space, it's an operator)."""  #116 (line in Coconut source)
    return _is_symbol(parts, at, "?") and not parts[at].spaced  #117 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_marked)  #115 (line in Coconut source)


@_coconut_tco  #120 (line in Coconut source)
def _dimensions_at(parts: _coconut.typing.Sequence[Token], at: int, dimensions: int) -> (_coconut.typing.Tuple[int, int]):  #120 (line in Coconut source)
    """How many [] or [3] there are, and where they end."""  #121 (line in Coconut source)
    while True:  #120 (line in Coconut source)
        if not _is_symbol(parts, at, "["):  #122 (line in Coconut source)
            return (dimensions, at)  #123 (line in Coconut source)
        end = at + 1 if _is_symbol(parts, at + 1, "]") else at + 2  #124 (line in Coconut source)
        try:  #125 (line in Coconut source)
            _coconut_tre_check_0 = _dimensions_at is _coconut_recursive_func_0  #125 (line in Coconut source)
        except _coconut.NameError:  #125 (line in Coconut source)
            _coconut_tre_check_0 = False  #125 (line in Coconut source)
        if not TYPE_CHECKING and _coconut_tre_check_0:  #125 (line in Coconut source)
            (parts, at, dimensions,) = (parts, end + 1, dimensions + 1,)  #125 (line in Coconut source)
            continue  #125 (line in Coconut source)
        else:  #125 (line in Coconut source)
            return _coconut_tail_call_of(_dimensions_at)(parts, end + 1, dimensions + 1)  #125 (line in Coconut source)
        return None  #120 (line in Coconut source)


_coconut_recursive_func_0 = _dimensions_at  #120 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_dimensions_at)  #120 (line in Coconut source)


def _type_at(parts: _coconut.typing.Sequence[Token], at: int) -> (_coconut.typing.Tuple[_Type, int, T.Tuple[int, ...]]):  #128 (line in Coconut source)
    """A type, where it ends, and where its marks are, which aren't SQL."""  #129 (line in Coconut source)
    name, after = _name_at(parts, at)  #130 (line in Coconut source)
    marked = _marked(parts, after)  #131 (line in Coconut source)
    dimensions, end = _dimensions_at(parts, after + marked, 0)  #132 (line in Coconut source)
    if not dimensions:  #133 (line in Coconut source)
        return (  #134 (line in Coconut source)
            _Type(name, 0, False, marked),  #135 (line in Coconut source)
            after + marked,  #136 (line in Coconut source)
            (after,) if marked else ())  #137 (line in Coconut source)
    is_null = _marked(parts, end)  #139 (line in Coconut source)
    return (  #140 (line in Coconut source)
        _Type(name, dimensions, marked, is_null),  #141 (line in Coconut source)
        end + is_null,  #142 (line in Coconut source)
        (*((after,) if marked else ()), *((end,) if is_null else ())))  #143 (line in Coconut source)


# Finding them in a statement:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_type_at)  #128 (line in Coconut source)


def _depths(parts: _coconut.typing.Sequence[Token]) -> T.List[int]:  #150 (line in Coconut source)
    """How many brackets each token is in, which brackets themselves aren't."""  #151 (line in Coconut source)
    opens = [part.kind == "symbol" and part.text in ("(", "[") for part in parts]  #152 (line in Coconut source)
    closes = [part.kind == "symbol" and part.text in (")", "]") for part in parts]  #153 (line in Coconut source)
    after = [*scan((_coconut.operator.add), map((_coconut_minus), opens, closes), 0),]  #154 (line in Coconut source)
    return [depth - is_open for depth, is_open in zip(after[1:], opens)]  #155 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_depths)  #150 (line in Coconut source)


def _split(parts: _coconut.typing.Sequence[Token]) -> T.List[_coconut.typing.Sequence[Token]]:  #158 (line in Coconut source)
    """What's between the commas that aren't in any brackets."""  #159 (line in Coconut source)
    depths = _depths(parts)  #160 (line in Coconut source)
    commas = [  #161 (line in Coconut source)
        i for i, depth in enumerate(depths) if depth == 0 and _is_symbol(parts, i, ",")]  #162 (line in Coconut source)
    return [  #164 (line in Coconut source)
        parts[start:end]  #165 (line in Coconut source)
        for start, end in zip([0, *(i + 1 for i in commas)], [*commas, len(parts)])]  #166 (line in Coconut source)


#: what ends a list of columns
if not TYPE_CHECKING: _coconut_lazy_annotate_def(_split)  #158 (line in Coconut source)


_ENDS = _coconut.frozenset(["from", "into", "where", "group", "having", "window", "union", "intersect", "except",  #171 (line in Coconut source)
    "order", "limit", "offset", "fetch", "for",])  #173 (line in Coconut source)

_STARTS = ("select", "insert", "update", "delete", "merge", "values", "table")  #176 (line in Coconut source)


@_coconut_tco  #179 (line in Coconut source)
def _columns(parts: _coconut.typing.Sequence[Token]) -> T.List[_coconut.typing.Sequence[Token]]:  #179 (line in Coconut source)
    """The expressions that a statement gives."""  #180 (line in Coconut source)
    while True:  #179 (line in Coconut source)
        if parts and _is_symbol(parts, 0, "(") and _closing(parts, 0) == len(parts) - 1:  #181 (line in Coconut source)
            try:  #182 (line in Coconut source)
                _coconut_tre_check_0 = _columns is _coconut_recursive_func_1  #182 (line in Coconut source)
            except _coconut.NameError:  #182 (line in Coconut source)
                _coconut_tre_check_0 = False  #182 (line in Coconut source)
            if not TYPE_CHECKING and _coconut_tre_check_0:  #182 (line in Coconut source)
                (parts,) = (parts[1:-1],)  #182 (line in Coconut source)
                continue  #182 (line in Coconut source)
            else:  #182 (line in Coconut source)
                return _coconut_tail_call_of(_columns)(parts[1:-1])  #182 (line in Coconut source)

        depths = _depths(parts)  #183 (line in Coconut source)
        outside = [i for i, depth in enumerate(depths) if depth == 0]  #184 (line in Coconut source)
        start = (  #185 (line in Coconut source)
            error(f"not a statement: {rendered(parts)!r}") if  #187 (line in Coconut source)
            (__coconut_none_coalesce_0__ := next(  #185 (line in Coconut source)
            (i for i in outside if _word(parts, i) in _STARTS), None)) is None else __coconut_none_coalesce_0__)  #186 (line in Coconut source)
        kind = _word(parts, start)  #188 (line in Coconut source)
        first = (  #189 (line in Coconut source)
            _after_distinct(parts, start + 1) if kind == "select"  #190 (line in Coconut source)
            else next((i + 1 for i in outside if _word(parts, i) == "returning"), None)  #191 (line in Coconut source)
            if kind not in ("values", "table")  #192 (line in Coconut source)
            else start + 1)  #193 (line in Coconut source)
        if first is None:  #195 (line in Coconut source)
            return []  #196 (line in Coconut source)
        if kind == "values":  #197 (line in Coconut source)
            return _coconut_tail_call_of(_split)(parts[first + 1:_closing(parts, first)])  #198 (line in Coconut source)
        end = next((  #199 (line in Coconut source)
            i for i in outside  #200 (line in Coconut source)
            if i >= first and (  #201 (line in Coconut source)
                _word(parts, i) in _ENDS and not _is_symbol(parts, i - 1, ".")  #202 (line in Coconut source)
                or _is_symbol(parts, i, ";")))  #203 (line in Coconut source)
            , len(parts))  #205 (line in Coconut source)
        if end > first:  #206 (line in Coconut source)
            return _coconut_tail_call_of(_split)(parts[first:end])  #206 (line in Coconut source)
        return []  #206 (line in Coconut source)
        return None  #179 (line in Coconut source)


_coconut_recursive_func_1 = _columns  #179 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_columns)  #179 (line in Coconut source)


def _closing(parts: _coconut.typing.Sequence[Token], at: int) -> int:  #209 (line in Coconut source)
    """Where the bracket that opens at a place closes."""  #210 (line in Coconut source)
    depths = _depths(parts)  #211 (line in Coconut source)
    return next((  #212 (line in Coconut source)
            i  #214 (line in Coconut source)
            for i in range(at + 1, len(parts))  #215 (line in Coconut source)
            if depths[i] == depths[at] and parts[i].text in (")", "]")),  #216 (line in Coconut source)
        len(parts))  #218 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_closing)  #209 (line in Coconut source)


def _after_distinct(parts: _coconut.typing.Sequence[Token], at: int) -> int:  #222 (line in Coconut source)
    """What's after a select's distinct, distinct on (…), or all."""  #223 (line in Coconut source)
    return (  #224 (line in Coconut source)
        _closing(parts, at + 2) + 1  #225 (line in Coconut source)
        if _word(parts, at) == "distinct" and _word(parts, at + 1) == "on"  #226 (line in Coconut source)
        else at + 1 if _word(parts, at) in ("distinct", "all")  #227 (line in Coconut source)
        else at)  #228 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_after_distinct)  #222 (line in Coconut source)


@_coconut_tco  #232 (line in Coconut source)
def _column_type(parts: _coconut.typing.Sequence[Token]) -> _Type:  #232 (line in Coconut source)
    """The type that an expression says it has."""  #233 (line in Coconut source)
    while True:  #232 (line in Coconut source)
        depths = _depths(parts)  #234 (line in Coconut source)
        casts = [  #235 (line in Coconut source)
            i for i, depth in enumerate(depths) if depth == 0 and _is_symbol(parts, i, "::")]  #236 (line in Coconut source)
        if casts:  #238 (line in Coconut source)
            tp, end, _ = _type_at(parts, casts[-1] + 1)  #239 (line in Coconut source)
            if _is_alias(parts[end:]):  #240 (line in Coconut source)
                return tp  #240 (line in Coconut source)
            return _coconut_tail_call_of(_untyped)(parts)  #240 (line in Coconut source)
        if _word(parts, 0) == "cast" and _is_symbol(parts, 1, "("):  #241 (line in Coconut source)
            close = _closing(parts, 1)  #242 (line in Coconut source)
            inner = parts[2:close]  #243 (line in Coconut source)
            found = [  #244 (line in Coconut source)
                i  #245 (line in Coconut source)
                for i, depth in enumerate(_depths(inner))  #246 (line in Coconut source)
                if depth == 0 and _word(inner, i) == "as"]  #247 (line in Coconut source)
            if found and _is_alias(parts[close + 1:]):  #251 (line in Coconut source)
                return _type_at(inner, found[-1] + 1)[0]  #250 (line in Coconut source)
            return _coconut_tail_call_of(_untyped)(parts)  #251 (line in Coconut source)
        if (  #253 (line in Coconut source)
            parts  #254 (line in Coconut source)
            and _is_symbol(parts, 0, "(")  #255 (line in Coconut source)
            and _is_alias(parts[_closing(parts, 0) + 1:])):  #256 (line in Coconut source)
            try:  #258 (line in Coconut source)
                _coconut_tre_check_0 = _column_type is _coconut_recursive_func_2  #258 (line in Coconut source)
            except _coconut.NameError:  #258 (line in Coconut source)
                _coconut_tre_check_0 = False  #258 (line in Coconut source)
            if not TYPE_CHECKING and _coconut_tre_check_0:  #258 (line in Coconut source)
                (parts,) = (parts[1:_closing(parts, 0)],)  #258 (line in Coconut source)
                continue  #258 (line in Coconut source)
            else:  #258 (line in Coconut source)
                return _coconut_tail_call_of(_column_type)(parts[1:_closing(parts, 0)])  #258 (line in Coconut source)

        return _coconut_tail_call_of(_untyped)(parts)  #259 (line in Coconut source)
        return None  #232 (line in Coconut source)


_coconut_recursive_func_2 = _column_type  #232 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_column_type)  #232 (line in Coconut source)


def _is_alias(parts: _coconut.typing.Sequence[Token]) -> bool:  #262 (line in Coconut source)
    """Whether that's all: nothing, a name, or "as" and a name."""  #263 (line in Coconut source)
    return (  #264 (line in Coconut source)
        not parts  #265 (line in Coconut source)
        or len(parts) == 1 and parts[0].kind in ("word", "name") and _word(  #266 (line in Coconut source)
            parts, 0  #267 (line in Coconut source)
        ) != "end"  #268 (line in Coconut source)
        or len(parts) == 2 and _word(parts, 0) == "as" and parts[1].kind in (  #269 (line in Coconut source)
            "word",  #270 (line in Coconut source)
            "name"))  #271 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_is_alias)  #262 (line in Coconut source)


@_coconut_tco  #276 (line in Coconut source)
def _untyped(parts: _coconut.typing.Sequence[Token]) -> T.Any:  #276 (line in Coconut source)
    return _coconut_tail_call_of(error)(  #277 (line in Coconut source)
        f"a column needs its type, as in x :: text, but there's {rendered(parts).strip()!r}")  #278 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_untyped)  #276 (line in Coconut source)


def _cast_at(parts: _coconut.typing.Sequence[Token], at: int) -> (_coconut.typing.Tuple[int, _Type, T.Tuple[int, ...]]):  #282 (line in Coconut source)
    tp, _, marks = _type_at(parts, at + 1)  #283 (line in Coconut source)
    return (at, tp, marks)  #284 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_cast_at)  #282 (line in Coconut source)


def _casts(parts: _coconut.typing.Sequence[Token]) -> T.List[(_coconut.typing.Tuple[int, _Type, T.Tuple[int, ...]])]:  #287 (line in Coconut source)
    """Every type in a statement: where what has it ends, it, and its marks."""  #288 (line in Coconut source)
    depths = _depths(parts)  #289 (line in Coconut source)
    return (  #290 (line in Coconut source)
        (list)(  #298 (line in Coconut source)
        (_coconut.map)(  #292 (line in Coconut source)
        _coconut_partial(_cast_at, parts), [  #291 (line in Coconut source)
            i for i in range(len(parts))  #293 (line in Coconut source)
            if _is_symbol(parts, i, "::")  #294 (line in Coconut source)
            or _word(parts, i) == "as"  #295 (line in Coconut source)
            and _is_in_cast(parts, depths, i)])))  #296 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_casts)  #287 (line in Coconut source)


def _is_in_cast(parts: _coconut.typing.Sequence[Token], depths: _coconut.typing.Sequence[int], at: int) -> bool:  #302 (line in Coconut source)
    """Whether an "as" is of a cast(x as int4)."""  #303 (line in Coconut source)
    _coconut_where_start_0 = next((  #305 (line in Coconut source)
        i for i in reversed(range(at))  #306 (line in Coconut source)
        if depths[i] == depths[at] - 1 and _is_symbol(parts, i, "("))  #307 (line in Coconut source)
        , 0)  #308 (line in Coconut source)


    return _word(parts, _coconut_where_start_0 - 1) == "cast" if _coconut_where_start_0 > 0 else False  #304 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_is_in_cast)  #302 (line in Coconut source)


@_coconut_tco  #311 (line in Coconut source)
def _params(parts: _coconut.typing.Sequence[Token], casts: _coconut.typing.Sequence[(_coconut.typing.Tuple[int, _Type, T.Tuple[int, ...]])]) -> T.List[_Type]:  #311 (line in Coconut source)
    """The types of $1, $2, …"""  #312 (line in Coconut source)
    typed = [  #313 (line in Coconut source)
        (int(parts[at - 1].text[1:]), tp)  #314 (line in Coconut source)
        for at, tp, _ in casts if at > 0 and parts[at - 1].kind == "place"]  #315 (line in Coconut source)
    types = collectby(_coconut.operator.itemgetter((0)), typed, _coconut.operator.itemgetter((1)))  #317 (line in Coconut source)
    places = sorted({int(part.text[1:]) for part in parts if part.kind == "place"})  #318 (line in Coconut source)
    problem = next((  #319 (line in Coconut source)
        f"${place} is missing" if place not in places  #320 (line in Coconut source)
        else f"${place} needs its type, as in ${place} :: text" if place not in types  #321 (line in Coconut source)
        else f"${place} has different types" if len({*types[place]}) > 1  #322 (line in Coconut source)
        else None  #323 (line in Coconut source)
        for place in range(1, max(places, default=0) + 1)  #324 (line in Coconut source)
        if place not in places or place not in types or len({*types[place]}) > 1)  #325 (line in Coconut source)
        , None)  #326 (line in Coconut source)
    if problem is None:  #327 (line in Coconut source)
        return [types[place][0] for place in places]  #327 (line in Coconut source)
    return _coconut_tail_call_of(error)(problem)  #327 (line in Coconut source)


# Encoders and decoders:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_params)  #311 (line in Coconut source)


@_coconut_tco  #333 (line in Coconut source)
def _codec(module: T.Any, tp: _Type) -> T.Any:  #333 (line in Coconut source)
    """The encoder or decoder of a type by itself."""  #334 (line in Coconut source)
    if tp.name in _KNOWN:  #337 (line in Coconut source)
        return _coconut_tail_call_of(getattr)(module, tp.name)  #336 (line in Coconut source)
    return _coconut_tail_call_of(error)(f"No codec exists for type: {tp.name}")  #338 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_codec)  #333 (line in Coconut source)


@_coconut_tco  #342 (line in Coconut source)
def _either(is_null: bool, value: T.Any) -> NullableOrNot[T.Any]:  #342 (line in Coconut source)
    return _coconut_tail_call_of((Nullable if is_null else NonNullable))(value)  #343 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_either)  #342 (line in Coconut source)


@_coconut_tco  #346 (line in Coconut source)
def _encoder(tp: _Type) -> NullableOrNot[T.Any]:  #346 (line in Coconut source)
    _coconut_where_value_0 = _codec(_E, tp)  #350 (line in Coconut source)
    _coconut_where_element_0 = _E.element(_either(tp.null_elements, _coconut_where_value_0))  #351 (line in Coconut source)


    return _coconut_tail_call_of(_either)(tp.null, _E.array(reduce(  #347 (line in Coconut source)
        lambda inner, _: _E.dimension(inner), range(tp.dimensions),  #348 (line in Coconut source)
        _coconut_where_element_0)) if tp.dimensions else _coconut_where_value_0)  #349 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_encoder)  #346 (line in Coconut source)


@_coconut_tco  #354 (line in Coconut source)
def _decoder(tp: _Type) -> NullableOrNot[T.Any]:  #354 (line in Coconut source)
    _coconut_where_value_1 = _codec(_D, tp)  #358 (line in Coconut source)
    _coconut_where_element_1 = _D.element(_either(tp.null_elements, _coconut_where_value_1))  #359 (line in Coconut source)


    return _coconut_tail_call_of(_either)(tp.null, _D.array(reduce(  #355 (line in Coconut source)
        lambda inner, _: _D.dimension(tuple, inner), range(tp.dimensions),  #356 (line in Coconut source)
        _coconut_where_element_1)) if tp.dimensions else _coconut_where_value_1)  #357 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_decoder)  #354 (line in Coconut source)


@_coconut_tco  #362 (line in Coconut source)
def _params_encoder(types: _coconut.typing.Sequence[_Type]) -> _E.Params[T.Any]:  #362 (line in Coconut source)
    if len(types) == 1:  #363 (line in Coconut source)
        return _coconut_tail_call_of(_E.param)(_encoder(types[0]))  #363 (line in Coconut source)
    return _coconut_tail_call_of(_E.Params)(tuple(  #364 (line in Coconut source)
            (column for i, tp in enumerate(types)  #365 (line in Coconut source)
            for column in _E.param(_encoder(tp)).__contramap__(_coconut_partial(_item, i)).columns)))  #366 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_params_encoder)  #362 (line in Coconut source)


def _item(i: int, xs: T.Any) -> T.Any:  #371 (line in Coconut source)
    return xs[i]  #371 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_item)  #371 (line in Coconut source)


@_coconut_tco  #374 (line in Coconut source)
def _row(types: _coconut.typing.Sequence[_Type]) -> _D.Row[T.Any]:  #374 (line in Coconut source)
    if len(types) == 1:  #375 (line in Coconut source)
        return _coconut_tail_call_of(_D.column)(_decoder(types[0]))  #375 (line in Coconut source)
    return reduce(  #376 (line in Coconut source)
            lambda row, tp: row.__fmap__(lambda xs: lambda x: (*xs, x)).__ap__(  #377 (line in Coconut source)
                _D.column(_decoder(tp))),  #378 (line in Coconut source)
            types,  #380 (line in Coconut source)
            _D.Row.__pure__(T.cast(T.Any, ())))  #381 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_row)  #374 (line in Coconut source)


@_coconut_tco  #386 (line in Coconut source)
def _statement(  #386 (line in Coconut source)
    sql: str,  #387 (line in Coconut source)
    result: _coconut.typing.Callable[[_D.Row[T.Any]], _D.Result[T.Any]],  #388 (line in Coconut source)
    has_rows: bool=True  #389 (line in Coconut source)
    ) -> Statement[T.Any, T.Any]:  #390 (line in Coconut source)
    """A statement from its SQL, and what to do with its rows."""  #391 (line in Coconut source)
    _coconut_where_parts_0, _coconut_where___0 = tokens(sql)  #397 (line in Coconut source)
    _coconut_where_casts_0 = _casts(_coconut_where_parts_0)  #398 (line in Coconut source)
    _coconut_where_marks_0 = _coconut.frozenset((mark for _, _, found in _coconut_where_casts_0 for mark in found))  #399 (line in Coconut source)


    # Statements:


    return _coconut_tail_call_of(preparable)(  #392 (line in Coconut source)
        rendered((part for i, part in enumerate(_coconut_where_parts_0) if i not in _coconut_where_marks_0)).strip(),  #393 (line in Coconut source)
        _params_encoder(_params(_coconut_where_parts_0, _coconut_where_casts_0)),  #394 (line in Coconut source)
        result(_row([*map(_column_type, _columns(_coconut_where_parts_0)),] if has_rows else [])))  #395 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_statement)  #386 (line in Coconut source)


@_coconut_tco  #405 (line in Coconut source)
def singletonStatement(sql: str) -> Statement[T.Any, T.Any]:  #405 (line in Coconut source)
    """
    singletonStatement :: QuasiQuoter
    -- Statement params row: a statement with exactly one row
    """  #409 (line in Coconut source)
    return _coconut_tail_call_of(_statement)(sql, _D.singleRow)  #410 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(singletonStatement)  #405 (line in Coconut source)


@_coconut_tco  #413 (line in Coconut source)
def maybeStatement(sql: str) -> Statement[T.Any, T.Any]:  #413 (line in Coconut source)
    """
    maybeStatement :: QuasiQuoter
    -- Statement params (Maybe row)
    """  #417 (line in Coconut source)
    return _coconut_tail_call_of(_statement)(sql, _D.rowMaybe)  #418 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(maybeStatement)  #413 (line in Coconut source)


@_coconut_tco  #421 (line in Coconut source)
def vectorStatement(sql: str) -> Statement[T.Any, T.Any]:  #421 (line in Coconut source)
    """
    vectorStatement :: QuasiQuoter
    -- Statement params (Vector row)
    """  #425 (line in Coconut source)
    return _coconut_tail_call_of(_statement)(sql, _D.rowVector)  #426 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(vectorStatement)  #421 (line in Coconut source)


def foldStatement(sql: str) -> (_coconut.typing.Callable[[Fold[T.Any, T.Any]], Statement[T.Any, T.Any]]):  #429 (line in Coconut source)
    """
    foldStatement :: QuasiQuoter
    -- Fold row folding -> Statement params folding: a statement whose rows are
    --  put together by a Fold, of Control.Foldl
    """  #434 (line in Coconut source)
    return lambda fold: _statement(  #435 (line in Coconut source)
        sql, lambda row: _D.foldlRows(fold.step, fold.begin, row).__fmap__(fold.done))  #436 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(foldStatement)  #429 (line in Coconut source)


@_coconut_tco  #440 (line in Coconut source)
def resultlessStatement(sql: str) -> Statement[T.Any, Unit]:  #440 (line in Coconut source)
    """
    resultlessStatement :: QuasiQuoter
    -- Statement params ()
    """  #444 (line in Coconut source)
    return _coconut_tail_call_of(_statement)(sql, const(_D.noResult), False)  #445 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(resultlessStatement)  #440 (line in Coconut source)


@_coconut_tco  #448 (line in Coconut source)
def rowsAffectedStatement(sql: str) -> Statement[T.Any, int]:  #448 (line in Coconut source)
    """
    rowsAffectedStatement :: QuasiQuoter
    -- Statement params Int64: how many rows a statement changes
    """  #452 (line in Coconut source)
    return _coconut_tail_call_of(_statement)(sql, const(_D.rowsAffected), False)  #453 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(rowsAffectedStatement)  #448 (line in Coconut source)


def uncheckedSql(sql: str) -> str:  #456 (line in Coconut source)
    """
    uncheckedSql :: QuasiQuoter
    -- SQL as it is
    """  #460 (line in Coconut source)
    return sql  #461 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(uncheckedSql)  #456 (line in Coconut source)


def uncheckedSqlFile(path: str) -> str:  #464 (line in Coconut source)
    """
    uncheckedSqlFile :: QuasiQuoter
    -- the SQL in a file, such as a script of several statements
    """  #468 (line in Coconut source)
    with open(path, encoding="utf-8") as file:  #469 (line in Coconut source)
        return file.read()  #470 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(uncheckedSqlFile)  #464 (line in Coconut source)


__all__ = [  #473 (line in Coconut source)
    "singletonStatement",  #474 (line in Coconut source)
    "maybeStatement",  #475 (line in Coconut source)
    "vectorStatement",  #476 (line in Coconut source)
    "foldStatement",  #477 (line in Coconut source)
    "resultlessStatement",  #478 (line in Coconut source)
    "rowsAffectedStatement",  #479 (line in Coconut source)
    "uncheckedSql",  #480 (line in Coconut source)
    "uncheckedSqlFile"]  #481 (line in Coconut source)
