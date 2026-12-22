#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x7add6bd9

# Compiled with Coconut version 3.4.0-post_dev17
# This file was compiled from ../../../prelude-source/Text/Megaparsec/__init__.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Text.Megaparsec: monadic parser combinators with good error messages (the
megaparsec package).

    from prelude.Text.Megaparsec import *
    from prelude.Text.Megaparsec.Char import char, space
    import prelude.Text.Megaparsec.Char.Lexer as L

    number = L.lexeme(space, L.decimal)
    numbers = between(char("["), char("]"), sepBy(number, char(",")))
    parseMaybe(numbers, "[1,22 ,333]") == Just([1, 22, 333])
    str(parse(numbers, "input", "[1,x]").x)
    # input:1:4:
    #   |
    # 1 | [1,x]
    #   |    ^
    # unexpected 'x'
    # expecting integer

As in Text.Parsec, p <|> q only tries q if p failed without consuming
input, and try_(p) makes p backtrack. What Megaparsec does differently:

- chunk (or string) never fails after consuming input, so it needs no try_.
- Errors show the line that they're on, and can hold any data
  (customFailure), be caught (observing, withRecovery), and be collected
  (registerParseError), so that one run can report several.
- Positions are offsets, turned into lines and columns only when asked for.
- Text.Megaparsec.Char.Lexer parses numbers, comments, and indentation.

The input is a str, bytes (use Text.Megaparsec.Byte), or any sequence of
tokens. Parsers are data that a small interpreter runs, so they never
overflow the stack. A grammar refers to itself through lazy, which builds a
parser only when it runs:

    expr = lazy(() => number <|> between(char("("), char(")"), expr))

or, with do notation, where expr is then a parser rather than a function,

    @lazy
    @do
    async def expr() -> Parsec[Expr]:
        ...

Haskell's ParsecT e s m only comes as Parsec e s here: put a transformer
over the parser instead (such as StateT, with lift for the parsers in it).
Names with a prime in Haskell end in an underscore (runParser_).
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
import os as _coconut_os
_coconut_header_info = ('3.4.0-post_dev17', '39', True)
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
from __coconut__ import _coconut_tail_call_of, _coconut_tco, _coconut_async_yield_from, _coconut_async_gen_return, _coconut_returning_async_gen, _namedtuple_of, _coconut, _coconut_Expected, _coconut_MatchError, _coconut_SupportsAdd, _coconut_SupportsMinus, _coconut_SupportsMul, _coconut_SupportsPow, _coconut_SupportsTruediv, _coconut_SupportsFloordiv, _coconut_SupportsMod, _coconut_SupportsAnd, _coconut_SupportsXor, _coconut_SupportsOr, _coconut_SupportsLshift, _coconut_SupportsRshift, _coconut_SupportsMatmul, _coconut_SupportsInv, _coconut_iter_getitem, _coconut_base_compose, _coconut_forward_compose, _coconut_back_compose, _coconut_forward_star_compose, _coconut_back_star_compose, _coconut_forward_dubstar_compose, _coconut_back_dubstar_compose, _coconut_pipe, _coconut_star_pipe, _coconut_dubstar_pipe, _coconut_back_pipe, _coconut_back_star_pipe, _coconut_back_dubstar_pipe, _coconut_none_pipe, _coconut_none_star_pipe, _coconut_none_dubstar_pipe, _coconut_bool_and, _coconut_bool_or, _coconut_none_coalesce, _coconut_minus, _coconut_map, _coconut_partial, _coconut_lambda_partial, _coconut_builtin_partial, _coconut_left_section, _coconut_complex_partial, _coconut_get_function_match_error, _coconut_pattern_calls, _coconut_base_pattern_func, _coconut_addpattern, _coconut_sentinel, _coconut_assert, _coconut_raise, _coconut_mark_as_match, _coconut_mark_new_as_match, _coconut_match_params, _coconut_new_match_params, _coconut_gen_return, _coconut_returning_gen, _coconut_reiterable, _coconut_self_match_types, _coconut_self_match, _coconut_caught, _coconut_except_if, _coconut_is_data_type, _coconut_match_fields, _coconut_match_data_fields, _coconut_tuple_getitem, _coconut_tuple_len, _coconut_all_fields, _coconut_dict_merge, _coconut_exec, _coconut_comma_op, _coconut_chain_op, _coconut_data_reduce, _coconut_arr_concat_op, _coconut_mk_anon_namedtuple, _coconut_mk_dict, _coconut_matmul, _coconut_py_str, _coconut_flatten, _coconut_multiset, _coconut_frozendict, _coconut_back_none_pipe, _coconut_back_none_star_pipe, _coconut_back_none_dubstar_pipe, _coconut_forward_none_compose, _coconut_back_none_compose, _coconut_forward_none_star_compose, _coconut_back_none_star_compose, _coconut_forward_none_dubstar_compose, _coconut_back_none_dubstar_compose, _coconut_call_or_coefficient, _coconut_in, _coconut_not_in, _coconut_attritemgetter, _coconut_if_op, _coconut_CoconutWarning, _coconut_lazy_module, _coconut_lazy_get, _coconut_type, _coconut_assert_msg, _coconut_eager_thunk, _coconut_update, _coconut_updater, _coconut_update_target, _coconut_match_signature, _coconut_implicit_lambda, _coconut_lazy_annotate_def, _coconut_lazy_annotate_namespace, _coconut_type_alias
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



if TYPE_CHECKING:  #49 (line in Coconut source)
    import typing as T  #49 (line in Coconut source)
else:  #49 (line in Coconut source)
    try:  #49 (line in Coconut source)
        T = _coconut.typing  #49 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #49 (line in Coconut source)
        raise _coconut.ImportError(_coconut.str(_coconut_imp_err))  #49 (line in Coconut source)

from prelude.base.classes import Monadic  #51 (line in Coconut source)
from prelude.base.classes import asTypeOf  #51 (line in Coconut source)
from prelude.base.foldable import _pushed  #52 (line in Coconut source)
from prelude.base.io import IO  #53 (line in Coconut source)
from prelude.base.io import putStr  #53 (line in Coconut source)
from prelude.base.io import putStrLn  #53 (line in Coconut source)
from prelude.base.show import show  #54 (line in Coconut source)
from prelude.base.types import Maybe  #55 (line in Coconut source)
from prelude.base.types import Unit  #55 (line in Coconut source)
from prelude.base.types import Just  #55 (line in Coconut source)
from prelude.base.types import Nothing  #55 (line in Coconut source)
from prelude.base.types import nothing  #55 (line in Coconut source)
from prelude.base.types import Left  #55 (line in Coconut source)
from prelude.base.types import Right  #55 (line in Coconut source)
from prelude.base.types import Either  #55 (line in Coconut source)
import prelude.Control.Monad.Combinators as _C  #56 (line in Coconut source)
from prelude.Data.List.NonEmpty import fromList  #57 (line in Coconut source)
# (before the names that they define, since State is also a type)
import prelude.Text.Megaparsec.Pos as _Pos  #59 (line in Coconut source)
import prelude.Text.Megaparsec.State as _State_  #60 (line in Coconut source)
import prelude.Text.Megaparsec.Stream as _Stream  #61 (line in Coconut source)
import prelude.Text.Megaparsec.Error as _Error_  #62 (line in Coconut source)
from prelude.Text.Megaparsec.Pos import *  # NOQA (re-exported)  #63 (line in Coconut source)
from prelude.Text.Megaparsec.State import *  # NOQA (re-exported)  #64 (line in Coconut source)
from prelude.Text.Megaparsec.Stream import *  # NOQA (re-exported)  #65 (line in Coconut source)
from prelude.Text.Megaparsec.Stream import _Source  #66 (line in Coconut source)
from prelude.Text.Megaparsec.Stream import _source  #66 (line in Coconut source)
from prelude.Text.Megaparsec.Stream import _pos_state  #66 (line in Coconut source)
from prelude.Text.Megaparsec.Stream import _move_to  #66 (line in Coconut source)
from prelude.Text.Megaparsec.Stream import _span  #66 (line in Coconut source)
from prelude.Text.Megaparsec.Error import *  # NOQA (re-exported)  #67 (line in Coconut source)


# Parsers. Inside of the interpreter, the state is an index into the input
# and a _St: the token at index i is at the offset i + shift, so parsers move
# through the input without copying the rest of it. Hints are what would
# also have been accepted at the current position (such as another digit
# after a number), which the next parser adds to its error if it fails there.

if TYPE_CHECKING:  #76 (line in Coconut source)
    _Hints: _coconut.typing.TypeAlias = 'T.FrozenSet[ErrorItem]'  #76 (line in Coconut source)
else:  #76 (line in Coconut source)
    _Hints = _coconut_type_alias('_Hints', 'T.FrozenSet[ErrorItem]', _coconut.globals())  #76 (line in Coconut source)


_no_hints: _Hints = _coconut.frozenset()  #78 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #78 (line in Coconut source)


class _St(_coconut.typing.NamedTuple("_St", [("inp", 'T.Any'), ("shift", 'int'), ("source", '_Source'), ("errors", 'T.Any')])):  #81 (line in Coconut source)
    __slots__ = ()  #81 (line in Coconut source)
    _coconut_is_data = True  #81 (line in Coconut source)
    __match_args__ = ('inp', 'shift', 'source', 'errors')  #81 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #81 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #81 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #81 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #81 (line in Coconut source)
    def __eq__(self, other):  #81 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #81 (line in Coconut source)
    def __hash__(self):  #81 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #81 (line in Coconut source)
    if not TYPE_CHECKING:  #81 (line in Coconut source)
        inp: T.Any  #81 (line in Coconut source)
        shift: int  #81 (line in Coconut source)
        source: _Source  #81 (line in Coconut source)
        errors: T.Any  #81 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #81 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #81 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #81 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #81 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #81 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (inp, shift, source, errors,) = _coconut.data_field_getters(4)  #81 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #81 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('inp', 'shift', 'source', 'errors'))  #81 (line in Coconut source)


class _coconut_union__Reply(_coconut.union_base):  #84 (line in Coconut source)
    __slots__ = ()  #84 (line in Coconut source)
    if TYPE_CHECKING:  #84 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[_Ok], _coconut.typing.Type[_Failed]], ...]]'  #84 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union__Reply]]'  #84 (line in Coconut source)
    else:  #84 (line in Coconut source)
        _coconut_union_variants = ('_Ok', '_Failed')  #84 (line in Coconut source)
_coconut.class_named(_coconut_py_str('_Reply'))(_coconut_union__Reply)  #84 (line in Coconut source)
class _Ok(_coconut_union__Reply, _coconut.typing.NamedTuple("_Ok", [("value", 'T.Any'), ("index", 'int'), ("state", '_St'), ("hints", '_Hints'), ("consumed", 'bool')]), _coconut.union_variant):  #85 (line in Coconut source)
    __slots__ = ()  #85 (line in Coconut source)
    _coconut_is_data = True  #85 (line in Coconut source)
    __match_args__ = ('value', 'index', 'state', 'hints', 'consumed')  #85 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #85 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #85 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #85 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #85 (line in Coconut source)
    def __eq__(self, other):  #85 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #85 (line in Coconut source)
    def __hash__(self):  #85 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #85 (line in Coconut source)
    if not TYPE_CHECKING:  #85 (line in Coconut source)
        value: T.Any  #85 (line in Coconut source)
        index: int  #85 (line in Coconut source)
        state: _St  #85 (line in Coconut source)
        hints: _Hints  #85 (line in Coconut source)
        consumed: bool  #85 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #85 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #85 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #85 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #85 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #85 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (value, index, state, hints, consumed,) = _coconut.data_field_getters(5)  #85 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #85 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('value', 'index', 'state', 'hints', 'consumed'))  #85 (line in Coconut source)
class _Failed(_coconut_union__Reply, _coconut.typing.NamedTuple("_Failed", [("err", 'ParseError'), ("index", 'int'), ("state", '_St'), ("consumed", 'bool')]), _coconut.union_variant):  #86 (line in Coconut source)
    __slots__ = ()  #86 (line in Coconut source)
    _coconut_is_data = True  #86 (line in Coconut source)
    __match_args__ = ('err', 'index', 'state', 'consumed')  #86 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #86 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #86 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #86 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #86 (line in Coconut source)
    def __eq__(self, other):  #86 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #86 (line in Coconut source)
    def __hash__(self):  #86 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #86 (line in Coconut source)
    if not TYPE_CHECKING:  #86 (line in Coconut source)
        err: ParseError  #86 (line in Coconut source)
        index: int  #86 (line in Coconut source)
        state: _St  #86 (line in Coconut source)
        consumed: bool  #86 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #86 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #86 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #86 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #86 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #86 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (err, index, state, consumed,) = _coconut.data_field_getters(4)  #86 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #86 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('err', 'index', 'state', 'consumed'))  #86 (line in Coconut source)


if TYPE_CHECKING:  #84 (line in Coconut source)
    _Reply = _Ok | _Failed  #84 (line in Coconut source)
else:  #84 (line in Coconut source)
    _coconut_union__Reply.__union_variants__ = (_Ok, _Failed)  #84 (line in Coconut source)
    _coconut_union__Reply.__union__ = _coconut_union__Reply  #84 (line in Coconut source)
    _Reply = _coconut_union__Reply  #84 (line in Coconut source)

_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #89 (line in Coconut source)
_coconut_typevar_B_0 = _coconut.typing.TypeVar("_coconut_typevar_B_0", infer_variance=True)  #118 (line in Coconut source)
_coconut_typevar_B_1 = _coconut.typing.TypeVar("_coconut_typevar_B_1", infer_variance=True)  #124 (line in Coconut source)
_coconut_typevar_B_2 = _coconut.typing.TypeVar("_coconut_typevar_B_2", infer_variance=True)  #127 (line in Coconut source)
class _coconut_union_Parsec(_coconut.union_base, Monadic[_coconut_typevar_A_0], _coconut.typing.Generic[_coconut_typevar_A_0]):  #89 (line in Coconut source)
    """
    data Parsec e s a
    -- a parser; a Functor, Applicative, Monad, MonadFail, and Alternative
    """  #93 (line in Coconut source)
    __slots__ = ()  #89 (line in Coconut source)
    if TYPE_CHECKING:  #89 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Type[_coconut_union_Parsec[_coconut.typing.Any]], ...]]'  #89 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_Parsec[_coconut.typing.Any]]]'  #89 (line in Coconut source)
    else:  #89 (line in Coconut source)
        _coconut_union_variants = ('_Prim', '_Pure', '_Lazy', '_Bind', '_Alt', '_Many', '_Try', '_Label', '_LookAhead', '_NotFollowedBy', '_Recover', '_Observe', '_Watch')  #89 (line in Coconut source)

    @staticmethod  #109 (line in Coconut source)
    def __pure__(x: T.Any) -> Parsec:  #110 (line in Coconut source)
        return _Pure(x)  #110 (line in Coconut source)


    @staticmethod  #112 (line in Coconut source)
    @_coconut_tco  #113 (line in Coconut source)
    def __fail__(msg: str) -> Parsec:  #113 (line in Coconut source)
        return _coconut_tail_call_of(fancyFailure)({ErrorFail(msg)})  #113 (line in Coconut source)


    @staticmethod  #115 (line in Coconut source)
    def __empty__() -> Parsec:  #116 (line in Coconut source)
        return _zero  #116 (line in Coconut source)


    def __fmap__(self: _coconut.typing.Union[_Prim[_coconut_typevar_A_0], _Pure[_coconut_typevar_A_0], _Lazy[_coconut_typevar_A_0], _Bind[_coconut_typevar_A_0], _Alt[_coconut_typevar_A_0], _Many[_coconut_typevar_A_0], _Try[_coconut_typevar_A_0], _Label[_coconut_typevar_A_0], _LookAhead[_coconut_typevar_A_0], _NotFollowedBy[_coconut_typevar_A_0], _Recover[_coconut_typevar_A_0], _Observe[_coconut_typevar_A_0], _Watch[_coconut_typevar_A_0]], func: _coconut.typing.Callable[[_coconut_typevar_A_0], _coconut_typevar_B_0]) -> Parsec[_coconut_typevar_B_0]:  # pyright: ignore[reportGeneralTypeIssues]  #118 (line in Coconut source)
        return _Bind(self, _coconut_base_compose(func, (_Pure, 0, False)))  #119 (line in Coconut source)


    def __ap__(self: _coconut.typing.Union[_Prim[_coconut_typevar_A_0], _Pure[_coconut_typevar_A_0], _Lazy[_coconut_typevar_A_0], _Bind[_coconut_typevar_A_0], _Alt[_coconut_typevar_A_0], _Many[_coconut_typevar_A_0], _Try[_coconut_typevar_A_0], _Label[_coconut_typevar_A_0], _LookAhead[_coconut_typevar_A_0], _NotFollowedBy[_coconut_typevar_A_0], _Recover[_coconut_typevar_A_0], _Observe[_coconut_typevar_A_0], _Watch[_coconut_typevar_A_0]], other: T.Any) -> Parsec:  # pyright: ignore[reportGeneralTypeIssues]  #121 (line in Coconut source)
        return _Bind(self, lambda f: asParsec(other).__fmap__(f))  #122 (line in Coconut source)


    def __bind__(self: _coconut.typing.Union[_Prim[_coconut_typevar_A_0], _Pure[_coconut_typevar_A_0], _Lazy[_coconut_typevar_A_0], _Bind[_coconut_typevar_A_0], _Alt[_coconut_typevar_A_0], _Many[_coconut_typevar_A_0], _Try[_coconut_typevar_A_0], _Label[_coconut_typevar_A_0], _LookAhead[_coconut_typevar_A_0], _NotFollowedBy[_coconut_typevar_A_0], _Recover[_coconut_typevar_A_0], _Observe[_coconut_typevar_A_0], _Watch[_coconut_typevar_A_0]], func: _coconut.typing.Callable[[_coconut_typevar_A_0], Parsec[_coconut_typevar_B_1]]) -> Parsec[_coconut_typevar_B_1]:  # pyright: ignore[reportGeneralTypeIssues]  #124 (line in Coconut source)
        return _Bind(self, func)  #125 (line in Coconut source)


    def __alt__(self: _coconut.typing.Union[_Prim[_coconut_typevar_A_0], _Pure[_coconut_typevar_A_0], _Lazy[_coconut_typevar_A_0], _Bind[_coconut_typevar_A_0], _Alt[_coconut_typevar_A_0], _Many[_coconut_typevar_A_0], _Try[_coconut_typevar_A_0], _Label[_coconut_typevar_A_0], _LookAhead[_coconut_typevar_A_0], _NotFollowedBy[_coconut_typevar_A_0], _Recover[_coconut_typevar_A_0], _Observe[_coconut_typevar_A_0], _Watch[_coconut_typevar_A_0]], other: Parsec[_coconut_typevar_B_2]) -> Parsec[_coconut.typing.Union[_coconut_typevar_A_0, _coconut_typevar_B_2]]:  # pyright: ignore[reportGeneralTypeIssues]  #127 (line in Coconut source)
        return _Alt(self, asParsec(other))  #128 (line in Coconut source)


    def __many__(self: _coconut.typing.Union[_Prim[_coconut_typevar_A_0], _Pure[_coconut_typevar_A_0], _Lazy[_coconut_typevar_A_0], _Bind[_coconut_typevar_A_0], _Alt[_coconut_typevar_A_0], _Many[_coconut_typevar_A_0], _Try[_coconut_typevar_A_0], _Label[_coconut_typevar_A_0], _LookAhead[_coconut_typevar_A_0], _NotFollowedBy[_coconut_typevar_A_0], _Recover[_coconut_typevar_A_0], _Observe[_coconut_typevar_A_0], _Watch[_coconut_typevar_A_0]]) -> Parsec:  # pyright: ignore[reportGeneralTypeIssues]  #130 (line in Coconut source)
        return _Many(self)  #130 (line in Coconut source)


    @_coconut_tco  #132 (line in Coconut source)
    def __some__(self: _coconut.typing.Union[_Prim[_coconut_typevar_A_0], _Pure[_coconut_typevar_A_0], _Lazy[_coconut_typevar_A_0], _Bind[_coconut_typevar_A_0], _Alt[_coconut_typevar_A_0], _Many[_coconut_typevar_A_0], _Try[_coconut_typevar_A_0], _Label[_coconut_typevar_A_0], _LookAhead[_coconut_typevar_A_0], _NotFollowedBy[_coconut_typevar_A_0], _Recover[_coconut_typevar_A_0], _Observe[_coconut_typevar_A_0], _Watch[_coconut_typevar_A_0]]) -> Parsec:  # pyright: ignore[reportGeneralTypeIssues]  #132 (line in Coconut source)
        return _coconut_tail_call_of(some)(self)  #132 (line in Coconut source)


    def __repr__(self: _coconut.typing.Union[_Prim[_coconut_typevar_A_0], _Pure[_coconut_typevar_A_0], _Lazy[_coconut_typevar_A_0], _Bind[_coconut_typevar_A_0], _Alt[_coconut_typevar_A_0], _Many[_coconut_typevar_A_0], _Try[_coconut_typevar_A_0], _Label[_coconut_typevar_A_0], _LookAhead[_coconut_typevar_A_0], _NotFollowedBy[_coconut_typevar_A_0], _Recover[_coconut_typevar_A_0], _Observe[_coconut_typevar_A_0], _Watch[_coconut_typevar_A_0]]) -> str:  # pyright: ignore[reportGeneralTypeIssues]  #134 (line in Coconut source)
        return "<Parsec>"  #134 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #89 (line in Coconut source)
_coconut.class_named(_coconut_py_str('Parsec'))(_coconut_union_Parsec)  #89 (line in Coconut source)
if TYPE_CHECKING:  #94 (line in Coconut source)
    class _coconut_data_fields__Prim(_coconut.typing.Tuple['_coconut.typing.Callable[[_St, int], _Reply]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_0]):  #94 (line in Coconut source)
        __match_args__ = ('run',)  #94 (line in Coconut source)
        def __new__(cls, run: '_coconut.typing.Callable[[_St, int], _Reply]') -> '_Prim[_coconut.typing.Any]':  #94 (line in Coconut source)
            raise _coconut.NotImplementedError()  #94 (line in Coconut source)
        @_coconut.property  #94 (line in Coconut source)
        def run(self) -> '_coconut.typing.Callable[[_St, int], _Reply]':  #94 (line in Coconut source)
            raise _coconut.NotImplementedError()  #94 (line in Coconut source)
else:  #94 (line in Coconut source)
    class _coconut_data_fields__Prim(_coconut.typing.NamedTuple("_Prim", [("run", '_coconut.typing.Callable[[_St, int], _Reply]')]), _coconut.typing.Generic[_coconut_typevar_A_0]):  #94 (line in Coconut source)
        __slots__ = ()  #94 (line in Coconut source)
class _Prim(_coconut_union_Parsec[_coconut_typevar_A_0], _coconut_data_fields__Prim[_coconut_typevar_A_0], _coconut.union_variant, Monadic[_coconut_typevar_A_0]):  #94 (line in Coconut source)
    __slots__ = ()  #94 (line in Coconut source)
    _coconut_is_data = True  #94 (line in Coconut source)
    __match_args__ = ('run',)  #94 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #94 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #94 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #94 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #94 (line in Coconut source)
    def __eq__(self, other):  #94 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #94 (line in Coconut source)
    def __hash__(self):  #94 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #94 (line in Coconut source)
    if not TYPE_CHECKING:  #94 (line in Coconut source)
        run: _coconut.typing.Callable[[_St, int], _Reply]  #94 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #94 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #94 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #94 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #94 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (run,) = _coconut.data_field_getters(1)  #94 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #94 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('run',))  #94 (line in Coconut source)
if TYPE_CHECKING:  #95 (line in Coconut source)
    class _coconut_data_fields__Pure(_coconut.typing.Tuple['T.Any'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_0]):  #95 (line in Coconut source)
        __match_args__ = ('x',)  #95 (line in Coconut source)
        def __new__(cls, x: 'T.Any') -> '_Pure[_coconut.typing.Any]':  #95 (line in Coconut source)
            raise _coconut.NotImplementedError()  #95 (line in Coconut source)
        @_coconut.property  #95 (line in Coconut source)
        def x(self) -> 'T.Any':  #95 (line in Coconut source)
            raise _coconut.NotImplementedError()  #95 (line in Coconut source)
else:  #95 (line in Coconut source)
    class _coconut_data_fields__Pure(_coconut.typing.NamedTuple("_Pure", [("x", 'T.Any')]), _coconut.typing.Generic[_coconut_typevar_A_0]):  #95 (line in Coconut source)
        __slots__ = ()  #95 (line in Coconut source)
class _Pure(_coconut_union_Parsec[_coconut_typevar_A_0], _coconut_data_fields__Pure[_coconut_typevar_A_0], _coconut.union_variant, Monadic[_coconut_typevar_A_0]):  #95 (line in Coconut source)
    __slots__ = ()  #95 (line in Coconut source)
    _coconut_is_data = True  #95 (line in Coconut source)
    __match_args__ = ('x',)  #95 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #95 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #95 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #95 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #95 (line in Coconut source)
    def __eq__(self, other):  #95 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #95 (line in Coconut source)
    def __hash__(self):  #95 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #95 (line in Coconut source)
    if not TYPE_CHECKING:  #95 (line in Coconut source)
        x: T.Any  #95 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #95 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #95 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #95 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #95 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (x,) = _coconut.data_field_getters(1)  #95 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #95 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('x',))  #95 (line in Coconut source)
if TYPE_CHECKING:  #96 (line in Coconut source)
    class _coconut_data_fields__Lazy(_coconut.typing.Tuple['_coconut.typing.Callable[[], T.Any]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_0]):  #96 (line in Coconut source)
        __match_args__ = ('thunk',)  #96 (line in Coconut source)
        def __new__(cls, thunk: '_coconut.typing.Callable[[], T.Any]') -> '_Lazy[_coconut.typing.Any]':  #96 (line in Coconut source)
            raise _coconut.NotImplementedError()  #96 (line in Coconut source)
        @_coconut.property  #96 (line in Coconut source)
        def thunk(self) -> '_coconut.typing.Callable[[], T.Any]':  #96 (line in Coconut source)
            raise _coconut.NotImplementedError()  #96 (line in Coconut source)
else:  #96 (line in Coconut source)
    class _coconut_data_fields__Lazy(_coconut.typing.NamedTuple("_Lazy", [("thunk", '_coconut.typing.Callable[[], T.Any]')]), _coconut.typing.Generic[_coconut_typevar_A_0]):  #96 (line in Coconut source)
        __slots__ = ()  #96 (line in Coconut source)
class _Lazy(_coconut_union_Parsec[_coconut_typevar_A_0], _coconut_data_fields__Lazy[_coconut_typevar_A_0], _coconut.union_variant, Monadic[_coconut_typevar_A_0]):  #96 (line in Coconut source)
    __slots__ = ()  #96 (line in Coconut source)
    _coconut_is_data = True  #96 (line in Coconut source)
    __match_args__ = ('thunk',)  #96 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #96 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #96 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #96 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #96 (line in Coconut source)
    def __eq__(self, other):  #96 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #96 (line in Coconut source)
    def __hash__(self):  #96 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #96 (line in Coconut source)
    if not TYPE_CHECKING:  #96 (line in Coconut source)
        thunk: _coconut.typing.Callable[[], T.Any]  #96 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #96 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #96 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #96 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #96 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (thunk,) = _coconut.data_field_getters(1)  #96 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #96 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('thunk',))  #96 (line in Coconut source)
if TYPE_CHECKING:  #97 (line in Coconut source)
    class _coconut_data_fields__Bind(_coconut.typing.Tuple['Parsec', '_coconut.typing.Callable[[T.Any], T.Any]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_0]):  #97 (line in Coconut source)
        __match_args__ = ('p', 'func')  #97 (line in Coconut source)
        def __new__(cls, p: 'Parsec', func: '_coconut.typing.Callable[[T.Any], T.Any]') -> '_Bind[_coconut.typing.Any]':  #97 (line in Coconut source)
            raise _coconut.NotImplementedError()  #97 (line in Coconut source)
        @_coconut.property  #97 (line in Coconut source)
        def p(self) -> 'Parsec':  #97 (line in Coconut source)
            raise _coconut.NotImplementedError()  #97 (line in Coconut source)
        @_coconut.property  #97 (line in Coconut source)
        def func(self) -> '_coconut.typing.Callable[[T.Any], T.Any]':  #97 (line in Coconut source)
            raise _coconut.NotImplementedError()  #97 (line in Coconut source)
else:  #97 (line in Coconut source)
    class _coconut_data_fields__Bind(_coconut.typing.NamedTuple("_Bind", [("p", 'Parsec'), ("func", '_coconut.typing.Callable[[T.Any], T.Any]')]), _coconut.typing.Generic[_coconut_typevar_A_0]):  #97 (line in Coconut source)
        __slots__ = ()  #97 (line in Coconut source)
class _Bind(_coconut_union_Parsec[_coconut_typevar_A_0], _coconut_data_fields__Bind[_coconut_typevar_A_0], _coconut.union_variant, Monadic[_coconut_typevar_A_0]):  #97 (line in Coconut source)
    __slots__ = ()  #97 (line in Coconut source)
    _coconut_is_data = True  #97 (line in Coconut source)
    __match_args__ = ('p', 'func')  #97 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #97 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #97 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #97 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #97 (line in Coconut source)
    def __eq__(self, other):  #97 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #97 (line in Coconut source)
    def __hash__(self):  #97 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #97 (line in Coconut source)
    if not TYPE_CHECKING:  #97 (line in Coconut source)
        p: Parsec  #97 (line in Coconut source)
        func: _coconut.typing.Callable[[T.Any], T.Any]  #97 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #97 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #97 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #97 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #97 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (p, func,) = _coconut.data_field_getters(2)  #97 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #97 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('p', 'func'))  #97 (line in Coconut source)
if TYPE_CHECKING:  #98 (line in Coconut source)
    class _coconut_data_fields__Alt(_coconut.typing.Tuple['Parsec', 'Parsec'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_0]):  #98 (line in Coconut source)
        __match_args__ = ('left', 'right')  #98 (line in Coconut source)
        def __new__(cls, left: 'Parsec', right: 'Parsec') -> '_Alt[_coconut.typing.Any]':  #98 (line in Coconut source)
            raise _coconut.NotImplementedError()  #98 (line in Coconut source)
        @_coconut.property  #98 (line in Coconut source)
        def left(self) -> 'Parsec':  #98 (line in Coconut source)
            raise _coconut.NotImplementedError()  #98 (line in Coconut source)
        @_coconut.property  #98 (line in Coconut source)
        def right(self) -> 'Parsec':  #98 (line in Coconut source)
            raise _coconut.NotImplementedError()  #98 (line in Coconut source)
else:  #98 (line in Coconut source)
    class _coconut_data_fields__Alt(_coconut.typing.NamedTuple("_Alt", [("left", 'Parsec'), ("right", 'Parsec')]), _coconut.typing.Generic[_coconut_typevar_A_0]):  #98 (line in Coconut source)
        __slots__ = ()  #98 (line in Coconut source)
class _Alt(_coconut_union_Parsec[_coconut_typevar_A_0], _coconut_data_fields__Alt[_coconut_typevar_A_0], _coconut.union_variant, Monadic[_coconut_typevar_A_0]):  #98 (line in Coconut source)
    __slots__ = ()  #98 (line in Coconut source)
    _coconut_is_data = True  #98 (line in Coconut source)
    __match_args__ = ('left', 'right')  #98 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #98 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #98 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #98 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #98 (line in Coconut source)
    def __eq__(self, other):  #98 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #98 (line in Coconut source)
    def __hash__(self):  #98 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #98 (line in Coconut source)
    if not TYPE_CHECKING:  #98 (line in Coconut source)
        left: Parsec  #98 (line in Coconut source)
        right: Parsec  #98 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #98 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #98 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #98 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #98 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (left, right,) = _coconut.data_field_getters(2)  #98 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #98 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('left', 'right'))  #98 (line in Coconut source)
if TYPE_CHECKING:  #99 (line in Coconut source)
    class _coconut_data_fields__Many(_coconut.typing.Tuple['Parsec'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_0]):  #99 (line in Coconut source)
        __match_args__ = ('repeated',)  #99 (line in Coconut source)
        def __new__(cls, repeated: 'Parsec') -> '_Many[_coconut.typing.Any]':  #99 (line in Coconut source)
            raise _coconut.NotImplementedError()  #99 (line in Coconut source)
        @_coconut.property  #99 (line in Coconut source)
        def repeated(self) -> 'Parsec':  #99 (line in Coconut source)
            raise _coconut.NotImplementedError()  #99 (line in Coconut source)
else:  #99 (line in Coconut source)
    class _coconut_data_fields__Many(_coconut.typing.NamedTuple("_Many", [("repeated", 'Parsec')]), _coconut.typing.Generic[_coconut_typevar_A_0]):  #99 (line in Coconut source)
        __slots__ = ()  #99 (line in Coconut source)
class _Many(_coconut_union_Parsec[_coconut_typevar_A_0], _coconut_data_fields__Many[_coconut_typevar_A_0], _coconut.union_variant, Monadic[_coconut_typevar_A_0]):  #99 (line in Coconut source)
    __slots__ = ()  #99 (line in Coconut source)
    _coconut_is_data = True  #99 (line in Coconut source)
    __match_args__ = ('repeated',)  #99 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #99 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #99 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #99 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #99 (line in Coconut source)
    def __eq__(self, other):  #99 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #99 (line in Coconut source)
    def __hash__(self):  #99 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #99 (line in Coconut source)
    if not TYPE_CHECKING:  #99 (line in Coconut source)
        repeated: Parsec  #99 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #99 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #99 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #99 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #99 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (repeated,) = _coconut.data_field_getters(1)  #99 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #99 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('repeated',))  #99 (line in Coconut source)
if TYPE_CHECKING:  #100 (line in Coconut source)
    class _coconut_data_fields__Try(_coconut.typing.Tuple['Parsec'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_0]):  #100 (line in Coconut source)
        __match_args__ = ('inner',)  #100 (line in Coconut source)
        def __new__(cls, inner: 'Parsec') -> '_Try[_coconut.typing.Any]':  #100 (line in Coconut source)
            raise _coconut.NotImplementedError()  #100 (line in Coconut source)
        @_coconut.property  #100 (line in Coconut source)
        def inner(self) -> 'Parsec':  #100 (line in Coconut source)
            raise _coconut.NotImplementedError()  #100 (line in Coconut source)
else:  #100 (line in Coconut source)
    class _coconut_data_fields__Try(_coconut.typing.NamedTuple("_Try", [("inner", 'Parsec')]), _coconut.typing.Generic[_coconut_typevar_A_0]):  #100 (line in Coconut source)
        __slots__ = ()  #100 (line in Coconut source)
class _Try(_coconut_union_Parsec[_coconut_typevar_A_0], _coconut_data_fields__Try[_coconut_typevar_A_0], _coconut.union_variant, Monadic[_coconut_typevar_A_0]):  #100 (line in Coconut source)
    __slots__ = ()  #100 (line in Coconut source)
    _coconut_is_data = True  #100 (line in Coconut source)
    __match_args__ = ('inner',)  #100 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #100 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #100 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #100 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #100 (line in Coconut source)
    def __eq__(self, other):  #100 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #100 (line in Coconut source)
    def __hash__(self):  #100 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #100 (line in Coconut source)
    if not TYPE_CHECKING:  #100 (line in Coconut source)
        inner: Parsec  #100 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #100 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #100 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #100 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #100 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (inner,) = _coconut.data_field_getters(1)  #100 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #100 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('inner',))  #100 (line in Coconut source)
if TYPE_CHECKING:  #101 (line in Coconut source)
    class _coconut_data_fields__Label(_coconut.typing.Tuple['Parsec', 'str'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_0]):  #101 (line in Coconut source)
        __match_args__ = ('labelled', 'name')  #101 (line in Coconut source)
        def __new__(cls, labelled: 'Parsec', name: 'str') -> '_Label[_coconut.typing.Any]':  #101 (line in Coconut source)
            raise _coconut.NotImplementedError()  #101 (line in Coconut source)
        @_coconut.property  #101 (line in Coconut source)
        def labelled(self) -> 'Parsec':  #101 (line in Coconut source)
            raise _coconut.NotImplementedError()  #101 (line in Coconut source)
        @_coconut.property  #101 (line in Coconut source)
        def name(self) -> 'str':  #101 (line in Coconut source)
            raise _coconut.NotImplementedError()  #101 (line in Coconut source)
else:  #101 (line in Coconut source)
    class _coconut_data_fields__Label(_coconut.typing.NamedTuple("_Label", [("labelled", 'Parsec'), ("name", 'str')]), _coconut.typing.Generic[_coconut_typevar_A_0]):  #101 (line in Coconut source)
        __slots__ = ()  #101 (line in Coconut source)
class _Label(_coconut_union_Parsec[_coconut_typevar_A_0], _coconut_data_fields__Label[_coconut_typevar_A_0], _coconut.union_variant, Monadic[_coconut_typevar_A_0]):  #101 (line in Coconut source)
    __slots__ = ()  #101 (line in Coconut source)
    _coconut_is_data = True  #101 (line in Coconut source)
    __match_args__ = ('labelled', 'name')  #101 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #101 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #101 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #101 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #101 (line in Coconut source)
    def __eq__(self, other):  #101 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #101 (line in Coconut source)
    def __hash__(self):  #101 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #101 (line in Coconut source)
    if not TYPE_CHECKING:  #101 (line in Coconut source)
        labelled: Parsec  #101 (line in Coconut source)
        name: str  #101 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #101 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #101 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #101 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #101 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (labelled, name,) = _coconut.data_field_getters(2)  #101 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #101 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('labelled', 'name'))  #101 (line in Coconut source)
if TYPE_CHECKING:  #102 (line in Coconut source)
    class _coconut_data_fields__LookAhead(_coconut.typing.Tuple['Parsec'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_0]):  #102 (line in Coconut source)
        __match_args__ = ('ahead',)  #102 (line in Coconut source)
        def __new__(cls, ahead: 'Parsec') -> '_LookAhead[_coconut.typing.Any]':  #102 (line in Coconut source)
            raise _coconut.NotImplementedError()  #102 (line in Coconut source)
        @_coconut.property  #102 (line in Coconut source)
        def ahead(self) -> 'Parsec':  #102 (line in Coconut source)
            raise _coconut.NotImplementedError()  #102 (line in Coconut source)
else:  #102 (line in Coconut source)
    class _coconut_data_fields__LookAhead(_coconut.typing.NamedTuple("_LookAhead", [("ahead", 'Parsec')]), _coconut.typing.Generic[_coconut_typevar_A_0]):  #102 (line in Coconut source)
        __slots__ = ()  #102 (line in Coconut source)
class _LookAhead(_coconut_union_Parsec[_coconut_typevar_A_0], _coconut_data_fields__LookAhead[_coconut_typevar_A_0], _coconut.union_variant, Monadic[_coconut_typevar_A_0]):  #102 (line in Coconut source)
    __slots__ = ()  #102 (line in Coconut source)
    _coconut_is_data = True  #102 (line in Coconut source)
    __match_args__ = ('ahead',)  #102 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #102 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #102 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #102 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #102 (line in Coconut source)
    def __eq__(self, other):  #102 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #102 (line in Coconut source)
    def __hash__(self):  #102 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #102 (line in Coconut source)
    if not TYPE_CHECKING:  #102 (line in Coconut source)
        ahead: Parsec  #102 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #102 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #102 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #102 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #102 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (ahead,) = _coconut.data_field_getters(1)  #102 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #102 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('ahead',))  #102 (line in Coconut source)
if TYPE_CHECKING:  #103 (line in Coconut source)
    class _coconut_data_fields__NotFollowedBy(_coconut.typing.Tuple['Parsec'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_0]):  #103 (line in Coconut source)
        __match_args__ = ('unwanted',)  #103 (line in Coconut source)
        def __new__(cls, unwanted: 'Parsec') -> '_NotFollowedBy[_coconut.typing.Any]':  #103 (line in Coconut source)
            raise _coconut.NotImplementedError()  #103 (line in Coconut source)
        @_coconut.property  #103 (line in Coconut source)
        def unwanted(self) -> 'Parsec':  #103 (line in Coconut source)
            raise _coconut.NotImplementedError()  #103 (line in Coconut source)
else:  #103 (line in Coconut source)
    class _coconut_data_fields__NotFollowedBy(_coconut.typing.NamedTuple("_NotFollowedBy", [("unwanted", 'Parsec')]), _coconut.typing.Generic[_coconut_typevar_A_0]):  #103 (line in Coconut source)
        __slots__ = ()  #103 (line in Coconut source)
class _NotFollowedBy(_coconut_union_Parsec[_coconut_typevar_A_0], _coconut_data_fields__NotFollowedBy[_coconut_typevar_A_0], _coconut.union_variant, Monadic[_coconut_typevar_A_0]):  #103 (line in Coconut source)
    __slots__ = ()  #103 (line in Coconut source)
    _coconut_is_data = True  #103 (line in Coconut source)
    __match_args__ = ('unwanted',)  #103 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #103 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #103 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #103 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #103 (line in Coconut source)
    def __eq__(self, other):  #103 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #103 (line in Coconut source)
    def __hash__(self):  #103 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #103 (line in Coconut source)
    if not TYPE_CHECKING:  #103 (line in Coconut source)
        unwanted: Parsec  #103 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #103 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #103 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #103 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #103 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (unwanted,) = _coconut.data_field_getters(1)  #103 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #103 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('unwanted',))  #103 (line in Coconut source)
if TYPE_CHECKING:  #104 (line in Coconut source)
    class _coconut_data_fields__Recover(_coconut.typing.Tuple['Parsec', '_coconut.typing.Callable[[ParseError], T.Any]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_0]):  #104 (line in Coconut source)
        __match_args__ = ('risky', 'handler')  #104 (line in Coconut source)
        def __new__(cls, risky: 'Parsec', handler: '_coconut.typing.Callable[[ParseError], T.Any]') -> '_Recover[_coconut.typing.Any]':  #104 (line in Coconut source)
            raise _coconut.NotImplementedError()  #104 (line in Coconut source)
        @_coconut.property  #104 (line in Coconut source)
        def risky(self) -> 'Parsec':  #104 (line in Coconut source)
            raise _coconut.NotImplementedError()  #104 (line in Coconut source)
        @_coconut.property  #104 (line in Coconut source)
        def handler(self) -> '_coconut.typing.Callable[[ParseError], T.Any]':  #104 (line in Coconut source)
            raise _coconut.NotImplementedError()  #104 (line in Coconut source)
else:  #104 (line in Coconut source)
    class _coconut_data_fields__Recover(_coconut.typing.NamedTuple("_Recover", [("risky", 'Parsec'), ("handler", '_coconut.typing.Callable[[ParseError], T.Any]')]), _coconut.typing.Generic[_coconut_typevar_A_0]):  #104 (line in Coconut source)
        __slots__ = ()  #104 (line in Coconut source)
class _Recover(_coconut_union_Parsec[_coconut_typevar_A_0], _coconut_data_fields__Recover[_coconut_typevar_A_0], _coconut.union_variant, Monadic[_coconut_typevar_A_0]):  #104 (line in Coconut source)
    __slots__ = ()  #104 (line in Coconut source)
    _coconut_is_data = True  #104 (line in Coconut source)
    __match_args__ = ('risky', 'handler')  #104 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #104 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #104 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #104 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #104 (line in Coconut source)
    def __eq__(self, other):  #104 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #104 (line in Coconut source)
    def __hash__(self):  #104 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #104 (line in Coconut source)
    if not TYPE_CHECKING:  #104 (line in Coconut source)
        risky: Parsec  #104 (line in Coconut source)
        handler: _coconut.typing.Callable[[ParseError], T.Any]  #104 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #104 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #104 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #104 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #104 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (risky, handler,) = _coconut.data_field_getters(2)  #104 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #104 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('risky', 'handler'))  #104 (line in Coconut source)
if TYPE_CHECKING:  #105 (line in Coconut source)
    class _coconut_data_fields__Observe(_coconut.typing.Tuple['Parsec'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_0]):  #105 (line in Coconut source)
        __match_args__ = ('observed',)  #105 (line in Coconut source)
        def __new__(cls, observed: 'Parsec') -> '_Observe[_coconut.typing.Any]':  #105 (line in Coconut source)
            raise _coconut.NotImplementedError()  #105 (line in Coconut source)
        @_coconut.property  #105 (line in Coconut source)
        def observed(self) -> 'Parsec':  #105 (line in Coconut source)
            raise _coconut.NotImplementedError()  #105 (line in Coconut source)
else:  #105 (line in Coconut source)
    class _coconut_data_fields__Observe(_coconut.typing.NamedTuple("_Observe", [("observed", 'Parsec')]), _coconut.typing.Generic[_coconut_typevar_A_0]):  #105 (line in Coconut source)
        __slots__ = ()  #105 (line in Coconut source)
class _Observe(_coconut_union_Parsec[_coconut_typevar_A_0], _coconut_data_fields__Observe[_coconut_typevar_A_0], _coconut.union_variant, Monadic[_coconut_typevar_A_0]):  #105 (line in Coconut source)
    __slots__ = ()  #105 (line in Coconut source)
    _coconut_is_data = True  #105 (line in Coconut source)
    __match_args__ = ('observed',)  #105 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #105 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #105 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #105 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #105 (line in Coconut source)
    def __eq__(self, other):  #105 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #105 (line in Coconut source)
    def __hash__(self):  #105 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #105 (line in Coconut source)
    if not TYPE_CHECKING:  #105 (line in Coconut source)
        observed: Parsec  #105 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #105 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #105 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #105 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #105 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (observed,) = _coconut.data_field_getters(1)  #105 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #105 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('observed',))  #105 (line in Coconut source)
if TYPE_CHECKING:  #106 (line in Coconut source)
    class _coconut_data_fields__Watch(_coconut.typing.Tuple['Parsec', '_coconut.typing.Callable[[_St, int, _Reply], T.Any]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_0]):  #106 (line in Coconut source)
        __match_args__ = ('watched', 'report')  #106 (line in Coconut source)
        def __new__(cls, watched: 'Parsec', report: '_coconut.typing.Callable[[_St, int, _Reply], T.Any]') -> '_Watch[_coconut.typing.Any]':  #106 (line in Coconut source)
            raise _coconut.NotImplementedError()  #106 (line in Coconut source)
        @_coconut.property  #106 (line in Coconut source)
        def watched(self) -> 'Parsec':  #106 (line in Coconut source)
            raise _coconut.NotImplementedError()  #106 (line in Coconut source)
        @_coconut.property  #106 (line in Coconut source)
        def report(self) -> '_coconut.typing.Callable[[_St, int, _Reply], T.Any]':  #106 (line in Coconut source)
            raise _coconut.NotImplementedError()  #106 (line in Coconut source)
else:  #106 (line in Coconut source)
    class _coconut_data_fields__Watch(_coconut.typing.NamedTuple("_Watch", [("watched", 'Parsec'), ("report", '_coconut.typing.Callable[[_St, int, _Reply], T.Any]')]), _coconut.typing.Generic[_coconut_typevar_A_0]):  #106 (line in Coconut source)
        __slots__ = ()  #106 (line in Coconut source)
class _Watch(_coconut_union_Parsec[_coconut_typevar_A_0], _coconut_data_fields__Watch[_coconut_typevar_A_0], _coconut.union_variant, Monadic[_coconut_typevar_A_0]):  #106 (line in Coconut source)
    __slots__ = ()  #106 (line in Coconut source)
    _coconut_is_data = True  #106 (line in Coconut source)
    __match_args__ = ('watched', 'report')  #106 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #106 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #106 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #106 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #106 (line in Coconut source)
    def __eq__(self, other):  #106 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #106 (line in Coconut source)
    def __hash__(self):  #106 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #106 (line in Coconut source)
    if not TYPE_CHECKING:  #106 (line in Coconut source)
        watched: Parsec  #106 (line in Coconut source)
        report: _coconut.typing.Callable[[_St, int, _Reply], T.Any]  #106 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #106 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #106 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #106 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #106 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (watched, report,) = _coconut.data_field_getters(2)  #106 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #106 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('watched', 'report'))  #106 (line in Coconut source)

if TYPE_CHECKING:  #89 (line in Coconut source)
    Parsec = _coconut.typing.Union[_Prim[_coconut_typevar_A_0], _Pure[_coconut_typevar_A_0], _Lazy[_coconut_typevar_A_0], _Bind[_coconut_typevar_A_0], _Alt[_coconut_typevar_A_0], _Many[_coconut_typevar_A_0], _Try[_coconut_typevar_A_0], _Label[_coconut_typevar_A_0], _LookAhead[_coconut_typevar_A_0], _NotFollowedBy[_coconut_typevar_A_0], _Recover[_coconut_typevar_A_0], _Observe[_coconut_typevar_A_0], _Watch[_coconut_typevar_A_0]]  #89 (line in Coconut source)
else:  #89 (line in Coconut source)
    _coconut_union_Parsec.__union_variants__ = (_Prim, _Pure, _Lazy, _Bind, _Alt, _Many, _Try, _Label, _LookAhead, _NotFollowedBy, _Recover, _Observe, _Watch)  #89 (line in Coconut source)
    _coconut_union_Parsec.__union__ = _coconut_union_Parsec  #89 (line in Coconut source)
    Parsec = _coconut_union_Parsec  #89 (line in Coconut source)

def _failed(st: _St, idx: int, unexpected: Maybe[ErrorItem], expected: _Hints) -> _Reply:  #137 (line in Coconut source)
    return _Failed(TrivialError(idx + st.shift, unexpected, expected), idx, st, False)  #138 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_failed)  #137 (line in Coconut source)


_zero: Parsec[T.Any] = _Prim(lambda st, idx: _failed(st, idx, nothing, _no_hints))  #141 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #141 (line in Coconut source)


_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #144 (line in Coconut source)

@_coconut_tco  #144 (line in Coconut source)
def asParsec(p: Parsec[_coconut_typevar_A_1]) -> Parsec[_coconut_typevar_A_1]:  #144 (line in Coconut source)
    """
    asParsec :: Parsec e s a -> Parsec e s a
    -- resolves placeholders like pure(x) and empty to Parsec
    """  #148 (line in Coconut source)
    return _coconut_tail_call_of((asTypeOf))(p, _zero)  #149 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(asParsec)  #144 (line in Coconut source)


_coconut_typevar_A_2 = _coconut.typing.TypeVar("_coconut_typevar_A_2", infer_variance=True)  #152 (line in Coconut source)

def lazy(thunk: _coconut.typing.Callable[[], Parsec[_coconut_typevar_A_2]]) -> Parsec[_coconut_typevar_A_2]:  #152 (line in Coconut source)
    """
    lazy :: (() -> Parsec e s a) -> Parsec e s a
    -- the parser thunk() returns, built only when it runs (for recursive
    --  grammars, since Python evaluates p <|> q eagerly)
    """  #157 (line in Coconut source)
    return _Lazy(thunk)  #158 (line in Coconut source)


# The interpreter, which works as Text.Parsec's does: _parse runs a node,
# pushing a frame for each combinator that it goes into, and _reply pops
# them, each frame turning its parser's reply into its own. They call each
# other in tail position, so Coconut's TCO makes them a loop.


if not TYPE_CHECKING: _coconut_lazy_annotate_def(lazy)  #152 (line in Coconut source)


class _coconut_union__Frame(_coconut.union_base):  #167 (line in Coconut source)
    __slots__ = ()  #167 (line in Coconut source)
    if TYPE_CHECKING:  #167 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[_BindK], _coconut.typing.Type[_ThenK], _coconut.typing.Type[_AltK], _coconut.typing.Type[_OrElseK], _coconut.typing.Type[_ManyK], _coconut.typing.Type[_TryK], _coconut.typing.Type[_LabelK], _coconut.typing.Type[_LookAheadK], _coconut.typing.Type[_NotFollowedByK], _coconut.typing.Type[_RecoverK], _coconut.typing.Type[_RecoveringK], _coconut.typing.Type[_ObserveK], _coconut.typing.Type[_WatchK]], ...]]'  #167 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union__Frame]]'  #167 (line in Coconut source)
    else:  #167 (line in Coconut source)
        _coconut_union_variants = ('_BindK', '_ThenK', '_AltK', '_OrElseK', '_ManyK', '_TryK', '_LabelK', '_LookAheadK', '_NotFollowedByK', '_RecoverK', '_RecoveringK', '_ObserveK', '_WatchK')  #167 (line in Coconut source)
_coconut.class_named(_coconut_py_str('_Frame'))(_coconut_union__Frame)  #167 (line in Coconut source)
class _BindK(_coconut_union__Frame, _coconut.typing.NamedTuple("_BindK", [("func", '_coconut.typing.Callable[[T.Any], T.Any]')]), _coconut.union_variant):  #168 (line in Coconut source)
    __slots__ = ()  #168 (line in Coconut source)
    _coconut_is_data = True  #168 (line in Coconut source)
    __match_args__ = ('func',)  #168 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #168 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #168 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #168 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #168 (line in Coconut source)
    def __eq__(self, other):  #168 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #168 (line in Coconut source)
    def __hash__(self):  #168 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #168 (line in Coconut source)
    if not TYPE_CHECKING:  #168 (line in Coconut source)
        func: _coconut.typing.Callable[[T.Any], T.Any]  #168 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #168 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #168 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #168 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #168 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #168 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (func,) = _coconut.data_field_getters(1)  #168 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #168 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('func',))  #168 (line in Coconut source)
class _ThenK(_coconut_union__Frame, _coconut.typing.NamedTuple("_ThenK", [("hints", '_Hints'), ("consumed", 'bool')]), _coconut.union_variant):  #169 (line in Coconut source)
    __slots__ = ()  #169 (line in Coconut source)
    _coconut_is_data = True  #169 (line in Coconut source)
    __match_args__ = ('hints', 'consumed')  #169 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #169 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #169 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #169 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #169 (line in Coconut source)
    def __eq__(self, other):  #169 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #169 (line in Coconut source)
    def __hash__(self):  #169 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #169 (line in Coconut source)
    if not TYPE_CHECKING:  #169 (line in Coconut source)
        hints: _Hints  #169 (line in Coconut source)
        consumed: bool  #169 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #169 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #169 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #169 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #169 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #169 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (hints, consumed,) = _coconut.data_field_getters(2)  #169 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #169 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('hints', 'consumed'))  #169 (line in Coconut source)
class _AltK(_coconut_union__Frame, _coconut.typing.NamedTuple("_AltK", [("right", 'Parsec'), ("start", 'int'), ("state", '_St')]), _coconut.union_variant):  #170 (line in Coconut source)
    __slots__ = ()  #170 (line in Coconut source)
    _coconut_is_data = True  #170 (line in Coconut source)
    __match_args__ = ('right', 'start', 'state')  #170 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #170 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #170 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #170 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #170 (line in Coconut source)
    def __eq__(self, other):  #170 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #170 (line in Coconut source)
    def __hash__(self):  #170 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #170 (line in Coconut source)
    if not TYPE_CHECKING:  #170 (line in Coconut source)
        right: Parsec  #170 (line in Coconut source)
        start: int  #170 (line in Coconut source)
        state: _St  #170 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #170 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #170 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #170 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #170 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #170 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (right, start, state,) = _coconut.data_field_getters(3)  #170 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #170 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('right', 'start', 'state'))  #170 (line in Coconut source)
class _OrElseK(_coconut_union__Frame, _coconut.typing.NamedTuple("_OrElseK", [("err", 'ParseError'), ("index", 'int'), ("state", '_St'), ("start", 'int')]), _coconut.union_variant):  #171 (line in Coconut source)
    __slots__ = ()  #171 (line in Coconut source)
    _coconut_is_data = True  #171 (line in Coconut source)
    __match_args__ = ('err', 'index', 'state', 'start')  #171 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #171 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #171 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #171 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #171 (line in Coconut source)
    def __eq__(self, other):  #171 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #171 (line in Coconut source)
    def __hash__(self):  #171 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #171 (line in Coconut source)
    if not TYPE_CHECKING:  #171 (line in Coconut source)
        err: ParseError  #171 (line in Coconut source)
        index: int  #171 (line in Coconut source)
        state: _St  #171 (line in Coconut source)
        start: int  #171 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #171 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #171 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #171 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #171 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #171 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (err, index, state, start,) = _coconut.data_field_getters(4)  #171 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #171 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('err', 'index', 'state', 'start'))  #171 (line in Coconut source)
class _ManyK(_coconut_union__Frame, _coconut.typing.NamedTuple("_ManyK", [("repeated", 'Parsec'), ("items", 'T.Any'), ("start", 'int'), ("state", '_St'), ("hints", '_Hints')]), _coconut.union_variant):  #172 (line in Coconut source)
    __slots__ = ()  #172 (line in Coconut source)
    _coconut_is_data = True  #172 (line in Coconut source)
    __match_args__ = ('repeated', 'items', 'start', 'state', 'hints')  #172 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #172 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #172 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #172 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #172 (line in Coconut source)
    def __eq__(self, other):  #172 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #172 (line in Coconut source)
    def __hash__(self):  #172 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #172 (line in Coconut source)
    if not TYPE_CHECKING:  #172 (line in Coconut source)
        repeated: Parsec  #172 (line in Coconut source)
        items: T.Any  #172 (line in Coconut source)
        start: int  #172 (line in Coconut source)
        state: _St  #172 (line in Coconut source)
        hints: _Hints  #172 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #172 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #172 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #172 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #172 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #172 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (repeated, items, start, state, hints,) = _coconut.data_field_getters(5)  #172 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #172 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('repeated', 'items', 'start', 'state', 'hints'))  #172 (line in Coconut source)
class _TryK(_coconut_union__Frame, _coconut.typing.NamedTuple("_TryK", [("start", 'int'), ("state", '_St')]), _coconut.union_variant):  #173 (line in Coconut source)
    __slots__ = ()  #173 (line in Coconut source)
    _coconut_is_data = True  #173 (line in Coconut source)
    __match_args__ = ('start', 'state')  #173 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #173 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #173 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #173 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #173 (line in Coconut source)
    def __eq__(self, other):  #173 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #173 (line in Coconut source)
    def __hash__(self):  #173 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #173 (line in Coconut source)
    if not TYPE_CHECKING:  #173 (line in Coconut source)
        start: int  #173 (line in Coconut source)
        state: _St  #173 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #173 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #173 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #173 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #173 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #173 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (start, state,) = _coconut.data_field_getters(2)  #173 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #173 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('start', 'state'))  #173 (line in Coconut source)
class _LabelK(_coconut_union__Frame, _coconut.typing.NamedTuple("_LabelK", [("name", 'str')]), _coconut.union_variant):  #174 (line in Coconut source)
    __slots__ = ()  #174 (line in Coconut source)
    _coconut_is_data = True  #174 (line in Coconut source)
    __match_args__ = ('name',)  #174 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #174 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #174 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #174 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #174 (line in Coconut source)
    def __eq__(self, other):  #174 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #174 (line in Coconut source)
    def __hash__(self):  #174 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #174 (line in Coconut source)
    if not TYPE_CHECKING:  #174 (line in Coconut source)
        name: str  #174 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #174 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #174 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #174 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #174 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #174 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (name,) = _coconut.data_field_getters(1)  #174 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #174 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('name',))  #174 (line in Coconut source)
class _LookAheadK(_coconut_union__Frame, _coconut.typing.NamedTuple("_LookAheadK", [("start", 'int'), ("state", '_St')]), _coconut.union_variant):  #175 (line in Coconut source)
    __slots__ = ()  #175 (line in Coconut source)
    _coconut_is_data = True  #175 (line in Coconut source)
    __match_args__ = ('start', 'state')  #175 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #175 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #175 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #175 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #175 (line in Coconut source)
    def __eq__(self, other):  #175 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #175 (line in Coconut source)
    def __hash__(self):  #175 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #175 (line in Coconut source)
    if not TYPE_CHECKING:  #175 (line in Coconut source)
        start: int  #175 (line in Coconut source)
        state: _St  #175 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #175 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #175 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #175 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #175 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #175 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (start, state,) = _coconut.data_field_getters(2)  #175 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #175 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('start', 'state'))  #175 (line in Coconut source)
class _NotFollowedByK(_coconut_union__Frame, _coconut.typing.NamedTuple("_NotFollowedByK", [("start", 'int'), ("state", '_St')]), _coconut.union_variant):  #176 (line in Coconut source)
    __slots__ = ()  #176 (line in Coconut source)
    _coconut_is_data = True  #176 (line in Coconut source)
    __match_args__ = ('start', 'state')  #176 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #176 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #176 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #176 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #176 (line in Coconut source)
    def __eq__(self, other):  #176 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #176 (line in Coconut source)
    def __hash__(self):  #176 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #176 (line in Coconut source)
    if not TYPE_CHECKING:  #176 (line in Coconut source)
        start: int  #176 (line in Coconut source)
        state: _St  #176 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #176 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #176 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #176 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #176 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #176 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (start, state,) = _coconut.data_field_getters(2)  #176 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #176 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('start', 'state'))  #176 (line in Coconut source)
class _RecoverK(_coconut_union__Frame, _coconut.typing.NamedTuple("_RecoverK", [("handler", '_coconut.typing.Callable[[ParseError], T.Any]')]), _coconut.union_variant):  #177 (line in Coconut source)
    __slots__ = ()  #177 (line in Coconut source)
    _coconut_is_data = True  #177 (line in Coconut source)
    __match_args__ = ('handler',)  #177 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #177 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #177 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #177 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #177 (line in Coconut source)
    def __eq__(self, other):  #177 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #177 (line in Coconut source)
    def __hash__(self):  #177 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #177 (line in Coconut source)
    if not TYPE_CHECKING:  #177 (line in Coconut source)
        handler: _coconut.typing.Callable[[ParseError], T.Any]  #177 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #177 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #177 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #177 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #177 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #177 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (handler,) = _coconut.data_field_getters(1)  #177 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #177 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('handler',))  #177 (line in Coconut source)
class _RecoveringK(_coconut_union__Frame, _coconut.typing.NamedTuple("_RecoveringK", [("failed", '_Failed')]), _coconut.union_variant):  #178 (line in Coconut source)
    __slots__ = ()  #178 (line in Coconut source)
    _coconut_is_data = True  #178 (line in Coconut source)
    __match_args__ = ('failed',)  #178 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #178 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #178 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #178 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #178 (line in Coconut source)
    def __eq__(self, other):  #178 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #178 (line in Coconut source)
    def __hash__(self):  #178 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #178 (line in Coconut source)
    if not TYPE_CHECKING:  #178 (line in Coconut source)
        failed: _Failed  #178 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #178 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #178 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #178 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #178 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #178 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (failed,) = _coconut.data_field_getters(1)  #178 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #178 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('failed',))  #178 (line in Coconut source)
class _ObserveK(_coconut_union__Frame, _coconut.collections.namedtuple("_ObserveK", ()), _coconut.union_variant):  #179 (line in Coconut source)
    __slots__ = ()  #179 (line in Coconut source)
    _coconut_is_data = True  #179 (line in Coconut source)
    __match_args__ = ()  #179 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #179 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #179 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #179 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #179 (line in Coconut source)
    def __eq__(self, other):  #179 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #179 (line in Coconut source)
    def __hash__(self):  #179 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #179 (line in Coconut source)
    if not TYPE_CHECKING:  #179 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #179 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #179 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #179 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #179 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #179 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #179 (line in Coconut source)

class _WatchK(_coconut_union__Frame, _coconut.typing.NamedTuple("_WatchK", [("report", 'T.Any'), ("start", 'int'), ("state", '_St')]), _coconut.union_variant):  #180 (line in Coconut source)
    __slots__ = ()  #180 (line in Coconut source)
    _coconut_is_data = True  #180 (line in Coconut source)
    __match_args__ = ('report', 'start', 'state')  #180 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #180 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #180 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #180 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #180 (line in Coconut source)
    def __eq__(self, other):  #180 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #180 (line in Coconut source)
    def __hash__(self):  #180 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #180 (line in Coconut source)
    if not TYPE_CHECKING:  #180 (line in Coconut source)
        report: T.Any  #180 (line in Coconut source)
        start: int  #180 (line in Coconut source)
        state: _St  #180 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #180 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #180 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #180 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #180 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #180 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (report, start, state,) = _coconut.data_field_getters(3)  #180 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #180 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('report', 'start', 'state'))  #180 (line in Coconut source)


if TYPE_CHECKING:  #167 (line in Coconut source)
    _Frame = _BindK | _ThenK | _AltK | _OrElseK | _ManyK | _TryK | _LabelK | _LookAheadK | _NotFollowedByK | _RecoverK | _RecoveringK | _ObserveK | _WatchK  #167 (line in Coconut source)
else:  #167 (line in Coconut source)
    _coconut_union__Frame.__union_variants__ = (_BindK, _ThenK, _AltK, _OrElseK, _ManyK, _TryK, _LabelK, _LookAheadK, _NotFollowedByK, _RecoverK, _RecoveringK, _ObserveK, _WatchK)  #167 (line in Coconut source)
    _coconut_union__Frame.__union__ = _coconut_union__Frame  #167 (line in Coconut source)
    _Frame = _coconut_union__Frame  #167 (line in Coconut source)

if TYPE_CHECKING:  #183 (line in Coconut source)
    _Stack: _coconut.typing.TypeAlias = 'T.Tuple[T.Any, ...]'  #183 (line in Coconut source)
else:  #183 (line in Coconut source)
    _Stack = _coconut_type_alias('_Stack', 'T.Tuple[T.Any, ...]', _coconut.globals())  #183 (line in Coconut source)



@_coconut_tco  #186 (line in Coconut source)
def _parse(node: Parsec, idx: int, st: _St, stack: _Stack) -> _Reply:  #186 (line in Coconut source)
    while True:  #186 (line in Coconut source)
        _coconut_case_match_to_0 = node  #187 (line in Coconut source)
        _coconut_case_match_check_0 = False  # type: _coconut.bool  #188 (line in Coconut source)
        if TYPE_CHECKING:  #188 (line in Coconut source)
            _coconut_case_match_to_0_orig = _coconut_case_match_to_0  #188 (line in Coconut source)
            _coconut_match_set_name_run = _coconut_sentinel  #188 (line in Coconut source)
            run = _coconut_sentinel  #188 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_0, _Prim):  #188 (line in Coconut source)
            _coconut_match_temp_0 = _coconut_match_data_fields(_coconut_case_match_to_0, _Prim, '_Prim', 1)  #188 (line in Coconut source)
            if _coconut_match_temp_0 is not None:  #188 (line in Coconut source)
                _coconut_match_set_name_run = _coconut_match_temp_0[0]  #188 (line in Coconut source)
                _coconut_case_match_check_0 = True  #188 (line in Coconut source)
        if _coconut_case_match_check_0:  #188 (line in Coconut source)
            run = _coconut_match_set_name_run  #188 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #188 (line in Coconut source)
            return _coconut_tail_call_of(_reply)(run(st, idx), stack)  #189 (line in Coconut source)
        if _coconut_case_match_check_0 is False:  #190 (line in Coconut source)
            if TYPE_CHECKING:  #190 (line in Coconut source)
                _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #190 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  #190 (line in Coconut source)
                x = _coconut_sentinel  #190 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_0, _Pure):  #190 (line in Coconut source)
                _coconut_match_temp_1 = _coconut_match_data_fields(_coconut_case_match_to_0, _Pure, '_Pure', 1)  #190 (line in Coconut source)
                if _coconut_match_temp_1 is not None:  #190 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_1[0]  #190 (line in Coconut source)
                    _coconut_case_match_check_0 = True  #190 (line in Coconut source)
            if _coconut_case_match_check_0:  #190 (line in Coconut source)
                x = _coconut_match_set_name_x  #190 (line in Coconut source)
            if _coconut_case_match_check_0 is True:  #190 (line in Coconut source)
                return _coconut_tail_call_of(_reply)(_Ok(x, idx, st, _no_hints, False), stack)  #191 (line in Coconut source)
        if _coconut_case_match_check_0 is False:  #192 (line in Coconut source)
            if TYPE_CHECKING:  #192 (line in Coconut source)
                _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #192 (line in Coconut source)
                _coconut_match_set_name_thunk = _coconut_sentinel  #192 (line in Coconut source)
                thunk = _coconut_sentinel  #192 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_0, _Lazy):  #192 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_data_fields(_coconut_case_match_to_0, _Lazy, '_Lazy', 1)  #192 (line in Coconut source)
                if _coconut_match_temp_2 is not None:  #192 (line in Coconut source)
                    _coconut_match_set_name_thunk = _coconut_match_temp_2[0]  #192 (line in Coconut source)
                    _coconut_case_match_check_0 = True  #192 (line in Coconut source)
            if _coconut_case_match_check_0:  #192 (line in Coconut source)
                thunk = _coconut_match_set_name_thunk  #192 (line in Coconut source)
            if _coconut_case_match_check_0 is True:  #192 (line in Coconut source)
                try:  #193 (line in Coconut source)
                    _coconut_tre_check_0 = _parse is _coconut_recursive_func_0  #193 (line in Coconut source)
                except _coconut.NameError:  #193 (line in Coconut source)
                    _coconut_tre_check_0 = False  #193 (line in Coconut source)
                if _coconut_tre_check_0:  #193 (line in Coconut source)
                    (node, idx, st, stack,) = (asParsec(thunk()), idx, st, stack,)  #193 (line in Coconut source)
                    continue  #193 (line in Coconut source)
                else:  #193 (line in Coconut source)
                    return _coconut_tail_call_of(_parse)(asParsec(thunk()), idx, st, stack)  #193 (line in Coconut source)

        if _coconut_case_match_check_0 is False:  #194 (line in Coconut source)
            if TYPE_CHECKING:  #194 (line in Coconut source)
                _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #194 (line in Coconut source)
                _coconut_match_set_name_p = _coconut_sentinel  #194 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_sentinel  #194 (line in Coconut source)
                p = _coconut_sentinel  #194 (line in Coconut source)
                func = _coconut_sentinel  #194 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_0, _Bind):  #194 (line in Coconut source)
                _coconut_match_temp_3 = _coconut_match_data_fields(_coconut_case_match_to_0, _Bind, '_Bind', 2)  #194 (line in Coconut source)
                if _coconut_match_temp_3 is not None:  #194 (line in Coconut source)
                    _coconut_match_set_name_p = _coconut_match_temp_3[0]  #194 (line in Coconut source)
                    _coconut_match_set_name_func = _coconut_match_temp_3[1]  #194 (line in Coconut source)
                    _coconut_case_match_check_0 = True  #194 (line in Coconut source)
            if _coconut_case_match_check_0:  #194 (line in Coconut source)
                p = _coconut_match_set_name_p  #194 (line in Coconut source)
                func = _coconut_match_set_name_func  #194 (line in Coconut source)
            if _coconut_case_match_check_0 is True:  #194 (line in Coconut source)
                try:  #195 (line in Coconut source)
                    _coconut_tre_check_0 = _parse is _coconut_recursive_func_0  #195 (line in Coconut source)
                except _coconut.NameError:  #195 (line in Coconut source)
                    _coconut_tre_check_0 = False  #195 (line in Coconut source)
                if _coconut_tre_check_0:  #195 (line in Coconut source)
                    (node, idx, st, stack,) = (p, idx, st, (_BindK(func), stack),)  #195 (line in Coconut source)
                    continue  #195 (line in Coconut source)
                else:  #195 (line in Coconut source)
                    return _coconut_tail_call_of(_parse)(p, idx, st, (_BindK(func), stack))  #195 (line in Coconut source)

        if _coconut_case_match_check_0 is False:  #196 (line in Coconut source)
            if TYPE_CHECKING:  #196 (line in Coconut source)
                _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #196 (line in Coconut source)
                _coconut_match_set_name_left = _coconut_sentinel  #196 (line in Coconut source)
                _coconut_match_set_name_right = _coconut_sentinel  #196 (line in Coconut source)
                left = _coconut_sentinel  #196 (line in Coconut source)
                right = _coconut_sentinel  #196 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_0, _Alt):  #196 (line in Coconut source)
                _coconut_match_temp_4 = _coconut_match_data_fields(_coconut_case_match_to_0, _Alt, '_Alt', 2)  #196 (line in Coconut source)
                if _coconut_match_temp_4 is not None:  #196 (line in Coconut source)
                    _coconut_match_set_name_left = _coconut_match_temp_4[0]  #196 (line in Coconut source)
                    _coconut_match_set_name_right = _coconut_match_temp_4[1]  #196 (line in Coconut source)
                    _coconut_case_match_check_0 = True  #196 (line in Coconut source)
            if _coconut_case_match_check_0:  #196 (line in Coconut source)
                left = _coconut_match_set_name_left  #196 (line in Coconut source)
                right = _coconut_match_set_name_right  #196 (line in Coconut source)
            if _coconut_case_match_check_0 is True:  #196 (line in Coconut source)
                try:  #197 (line in Coconut source)
                    _coconut_tre_check_0 = _parse is _coconut_recursive_func_0  #197 (line in Coconut source)
                except _coconut.NameError:  #197 (line in Coconut source)
                    _coconut_tre_check_0 = False  #197 (line in Coconut source)
                if _coconut_tre_check_0:  #197 (line in Coconut source)
                    (node, idx, st, stack,) = (left, idx, st, (_AltK(right, idx, st), stack),)  #197 (line in Coconut source)
                    continue  #197 (line in Coconut source)
                else:  #197 (line in Coconut source)
                    return _coconut_tail_call_of(_parse)(left, idx, st, (_AltK(right, idx, st), stack))  #197 (line in Coconut source)

        if _coconut_case_match_check_0 is False:  #198 (line in Coconut source)
            if TYPE_CHECKING:  #198 (line in Coconut source)
                _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #198 (line in Coconut source)
                _coconut_match_set_name_repeated = _coconut_sentinel  #198 (line in Coconut source)
                repeated = _coconut_sentinel  #198 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_0, _Many):  #198 (line in Coconut source)
                _coconut_match_temp_5 = _coconut_match_data_fields(_coconut_case_match_to_0, _Many, '_Many', 1)  #198 (line in Coconut source)
                if _coconut_match_temp_5 is not None:  #198 (line in Coconut source)
                    _coconut_match_set_name_repeated = _coconut_match_temp_5[0]  #198 (line in Coconut source)
                    _coconut_case_match_check_0 = True  #198 (line in Coconut source)
            if _coconut_case_match_check_0:  #198 (line in Coconut source)
                repeated = _coconut_match_set_name_repeated  #198 (line in Coconut source)
            if _coconut_case_match_check_0 is True:  #198 (line in Coconut source)
                try:  #199 (line in Coconut source)
                    _coconut_tre_check_0 = _parse is _coconut_recursive_func_0  #199 (line in Coconut source)
                except _coconut.NameError:  #199 (line in Coconut source)
                    _coconut_tre_check_0 = False  #199 (line in Coconut source)
                if _coconut_tre_check_0:  #199 (line in Coconut source)
                    (node, idx, st, stack,) = (repeated, idx, st, (_ManyK(repeated, (), idx, st, _no_hints), stack),)  #199 (line in Coconut source)
                    continue  #199 (line in Coconut source)
                else:  #199 (line in Coconut source)
                    return _coconut_tail_call_of(_parse)(repeated, idx, st, (_ManyK(repeated, (), idx, st, _no_hints), stack))  #199 (line in Coconut source)

        if _coconut_case_match_check_0 is False:  #200 (line in Coconut source)
            if TYPE_CHECKING:  #200 (line in Coconut source)
                _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #200 (line in Coconut source)
                _coconut_match_set_name_inner = _coconut_sentinel  #200 (line in Coconut source)
                inner = _coconut_sentinel  #200 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_0, _Try):  #200 (line in Coconut source)
                _coconut_match_temp_6 = _coconut_match_data_fields(_coconut_case_match_to_0, _Try, '_Try', 1)  #200 (line in Coconut source)
                if _coconut_match_temp_6 is not None:  #200 (line in Coconut source)
                    _coconut_match_set_name_inner = _coconut_match_temp_6[0]  #200 (line in Coconut source)
                    _coconut_case_match_check_0 = True  #200 (line in Coconut source)
            if _coconut_case_match_check_0:  #200 (line in Coconut source)
                inner = _coconut_match_set_name_inner  #200 (line in Coconut source)
            if _coconut_case_match_check_0 is True:  #200 (line in Coconut source)
                try:  #201 (line in Coconut source)
                    _coconut_tre_check_0 = _parse is _coconut_recursive_func_0  #201 (line in Coconut source)
                except _coconut.NameError:  #201 (line in Coconut source)
                    _coconut_tre_check_0 = False  #201 (line in Coconut source)
                if _coconut_tre_check_0:  #201 (line in Coconut source)
                    (node, idx, st, stack,) = (inner, idx, st, (_TryK(idx, st), stack),)  #201 (line in Coconut source)
                    continue  #201 (line in Coconut source)
                else:  #201 (line in Coconut source)
                    return _coconut_tail_call_of(_parse)(inner, idx, st, (_TryK(idx, st), stack))  #201 (line in Coconut source)

        if _coconut_case_match_check_0 is False:  #202 (line in Coconut source)
            if TYPE_CHECKING:  #202 (line in Coconut source)
                _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #202 (line in Coconut source)
                _coconut_match_set_name_labelled = _coconut_sentinel  #202 (line in Coconut source)
                _coconut_match_set_name_name = _coconut_sentinel  #202 (line in Coconut source)
                labelled = _coconut_sentinel  #202 (line in Coconut source)
                name = _coconut_sentinel  #202 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_0, _Label):  #202 (line in Coconut source)
                _coconut_match_temp_7 = _coconut_match_data_fields(_coconut_case_match_to_0, _Label, '_Label', 2)  #202 (line in Coconut source)
                if _coconut_match_temp_7 is not None:  #202 (line in Coconut source)
                    _coconut_match_set_name_labelled = _coconut_match_temp_7[0]  #202 (line in Coconut source)
                    _coconut_match_set_name_name = _coconut_match_temp_7[1]  #202 (line in Coconut source)
                    _coconut_case_match_check_0 = True  #202 (line in Coconut source)
            if _coconut_case_match_check_0:  #202 (line in Coconut source)
                labelled = _coconut_match_set_name_labelled  #202 (line in Coconut source)
                name = _coconut_match_set_name_name  #202 (line in Coconut source)
            if _coconut_case_match_check_0 is True:  #202 (line in Coconut source)
                try:  #203 (line in Coconut source)
                    _coconut_tre_check_0 = _parse is _coconut_recursive_func_0  #203 (line in Coconut source)
                except _coconut.NameError:  #203 (line in Coconut source)
                    _coconut_tre_check_0 = False  #203 (line in Coconut source)
                if _coconut_tre_check_0:  #203 (line in Coconut source)
                    (node, idx, st, stack,) = (labelled, idx, st, (_LabelK(name), stack),)  #203 (line in Coconut source)
                    continue  #203 (line in Coconut source)
                else:  #203 (line in Coconut source)
                    return _coconut_tail_call_of(_parse)(labelled, idx, st, (_LabelK(name), stack))  #203 (line in Coconut source)

        if _coconut_case_match_check_0 is False:  #204 (line in Coconut source)
            if TYPE_CHECKING:  #204 (line in Coconut source)
                _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #204 (line in Coconut source)
                _coconut_match_set_name_ahead = _coconut_sentinel  #204 (line in Coconut source)
                ahead = _coconut_sentinel  #204 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_0, _LookAhead):  #204 (line in Coconut source)
                _coconut_match_temp_8 = _coconut_match_data_fields(_coconut_case_match_to_0, _LookAhead, '_LookAhead', 1)  #204 (line in Coconut source)
                if _coconut_match_temp_8 is not None:  #204 (line in Coconut source)
                    _coconut_match_set_name_ahead = _coconut_match_temp_8[0]  #204 (line in Coconut source)
                    _coconut_case_match_check_0 = True  #204 (line in Coconut source)
            if _coconut_case_match_check_0:  #204 (line in Coconut source)
                ahead = _coconut_match_set_name_ahead  #204 (line in Coconut source)
            if _coconut_case_match_check_0 is True:  #204 (line in Coconut source)
                try:  #205 (line in Coconut source)
                    _coconut_tre_check_0 = _parse is _coconut_recursive_func_0  #205 (line in Coconut source)
                except _coconut.NameError:  #205 (line in Coconut source)
                    _coconut_tre_check_0 = False  #205 (line in Coconut source)
                if _coconut_tre_check_0:  #205 (line in Coconut source)
                    (node, idx, st, stack,) = (ahead, idx, st, (_LookAheadK(idx, st), stack),)  #205 (line in Coconut source)
                    continue  #205 (line in Coconut source)
                else:  #205 (line in Coconut source)
                    return _coconut_tail_call_of(_parse)(ahead, idx, st, (_LookAheadK(idx, st), stack))  #205 (line in Coconut source)

        if _coconut_case_match_check_0 is False:  #206 (line in Coconut source)
            if TYPE_CHECKING:  #206 (line in Coconut source)
                _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #206 (line in Coconut source)
                _coconut_match_set_name_unwanted = _coconut_sentinel  #206 (line in Coconut source)
                unwanted = _coconut_sentinel  #206 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_0, _NotFollowedBy):  #206 (line in Coconut source)
                _coconut_match_temp_9 = _coconut_match_data_fields(_coconut_case_match_to_0, _NotFollowedBy, '_NotFollowedBy', 1)  #206 (line in Coconut source)
                if _coconut_match_temp_9 is not None:  #206 (line in Coconut source)
                    _coconut_match_set_name_unwanted = _coconut_match_temp_9[0]  #206 (line in Coconut source)
                    _coconut_case_match_check_0 = True  #206 (line in Coconut source)
            if _coconut_case_match_check_0:  #206 (line in Coconut source)
                unwanted = _coconut_match_set_name_unwanted  #206 (line in Coconut source)
            if _coconut_case_match_check_0 is True:  #206 (line in Coconut source)
                try:  #207 (line in Coconut source)
                    _coconut_tre_check_0 = _parse is _coconut_recursive_func_0  #207 (line in Coconut source)
                except _coconut.NameError:  #207 (line in Coconut source)
                    _coconut_tre_check_0 = False  #207 (line in Coconut source)
                if _coconut_tre_check_0:  #207 (line in Coconut source)
                    (node, idx, st, stack,) = (unwanted, idx, st, (_NotFollowedByK(idx, st), stack),)  #207 (line in Coconut source)
                    continue  #207 (line in Coconut source)
                else:  #207 (line in Coconut source)
                    return _coconut_tail_call_of(_parse)(unwanted, idx, st, (_NotFollowedByK(idx, st), stack))  #207 (line in Coconut source)

        if _coconut_case_match_check_0 is False:  #208 (line in Coconut source)
            if TYPE_CHECKING:  #208 (line in Coconut source)
                _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #208 (line in Coconut source)
                _coconut_match_set_name_risky = _coconut_sentinel  #208 (line in Coconut source)
                _coconut_match_set_name_handler = _coconut_sentinel  #208 (line in Coconut source)
                risky = _coconut_sentinel  #208 (line in Coconut source)
                handler = _coconut_sentinel  #208 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_0, _Recover):  #208 (line in Coconut source)
                _coconut_match_temp_10 = _coconut_match_data_fields(_coconut_case_match_to_0, _Recover, '_Recover', 2)  #208 (line in Coconut source)
                if _coconut_match_temp_10 is not None:  #208 (line in Coconut source)
                    _coconut_match_set_name_risky = _coconut_match_temp_10[0]  #208 (line in Coconut source)
                    _coconut_match_set_name_handler = _coconut_match_temp_10[1]  #208 (line in Coconut source)
                    _coconut_case_match_check_0 = True  #208 (line in Coconut source)
            if _coconut_case_match_check_0:  #208 (line in Coconut source)
                risky = _coconut_match_set_name_risky  #208 (line in Coconut source)
                handler = _coconut_match_set_name_handler  #208 (line in Coconut source)
            if _coconut_case_match_check_0 is True:  #208 (line in Coconut source)
                try:  #209 (line in Coconut source)
                    _coconut_tre_check_0 = _parse is _coconut_recursive_func_0  #209 (line in Coconut source)
                except _coconut.NameError:  #209 (line in Coconut source)
                    _coconut_tre_check_0 = False  #209 (line in Coconut source)
                if _coconut_tre_check_0:  #209 (line in Coconut source)
                    (node, idx, st, stack,) = (risky, idx, st, (_RecoverK(handler), stack),)  #209 (line in Coconut source)
                    continue  #209 (line in Coconut source)
                else:  #209 (line in Coconut source)
                    return _coconut_tail_call_of(_parse)(risky, idx, st, (_RecoverK(handler), stack))  #209 (line in Coconut source)

        if _coconut_case_match_check_0 is False:  #210 (line in Coconut source)
            if TYPE_CHECKING:  #210 (line in Coconut source)
                _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #210 (line in Coconut source)
                _coconut_match_set_name_observed = _coconut_sentinel  #210 (line in Coconut source)
                observed = _coconut_sentinel  #210 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_0, _Observe):  #210 (line in Coconut source)
                _coconut_match_temp_11 = _coconut_match_data_fields(_coconut_case_match_to_0, _Observe, '_Observe', 1)  #210 (line in Coconut source)
                if _coconut_match_temp_11 is not None:  #210 (line in Coconut source)
                    _coconut_match_set_name_observed = _coconut_match_temp_11[0]  #210 (line in Coconut source)
                    _coconut_case_match_check_0 = True  #210 (line in Coconut source)
            if _coconut_case_match_check_0:  #210 (line in Coconut source)
                observed = _coconut_match_set_name_observed  #210 (line in Coconut source)
            if _coconut_case_match_check_0 is True:  #210 (line in Coconut source)
                try:  #211 (line in Coconut source)
                    _coconut_tre_check_0 = _parse is _coconut_recursive_func_0  #211 (line in Coconut source)
                except _coconut.NameError:  #211 (line in Coconut source)
                    _coconut_tre_check_0 = False  #211 (line in Coconut source)
                if _coconut_tre_check_0:  #211 (line in Coconut source)
                    (node, idx, st, stack,) = (observed, idx, st, (_ObserveK(), stack),)  #211 (line in Coconut source)
                    continue  #211 (line in Coconut source)
                else:  #211 (line in Coconut source)
                    return _coconut_tail_call_of(_parse)(observed, idx, st, (_ObserveK(), stack))  #211 (line in Coconut source)

        if _coconut_case_match_check_0 is False:  #212 (line in Coconut source)
            if TYPE_CHECKING:  #212 (line in Coconut source)
                _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #212 (line in Coconut source)
                _coconut_match_set_name_watched = _coconut_sentinel  #212 (line in Coconut source)
                _coconut_match_set_name_report = _coconut_sentinel  #212 (line in Coconut source)
                watched = _coconut_sentinel  #212 (line in Coconut source)
                report = _coconut_sentinel  #212 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_0, _Watch):  #212 (line in Coconut source)
                _coconut_match_temp_12 = _coconut_match_data_fields(_coconut_case_match_to_0, _Watch, '_Watch', 2)  #212 (line in Coconut source)
                if _coconut_match_temp_12 is not None:  #212 (line in Coconut source)
                    _coconut_match_set_name_watched = _coconut_match_temp_12[0]  #212 (line in Coconut source)
                    _coconut_match_set_name_report = _coconut_match_temp_12[1]  #212 (line in Coconut source)
                    _coconut_case_match_check_0 = True  #212 (line in Coconut source)
            if _coconut_case_match_check_0:  #212 (line in Coconut source)
                watched = _coconut_match_set_name_watched  #212 (line in Coconut source)
                report = _coconut_match_set_name_report  #212 (line in Coconut source)
            if _coconut_case_match_check_0 is True:  #212 (line in Coconut source)
                try:  #213 (line in Coconut source)
                    _coconut_tre_check_0 = _parse is _coconut_recursive_func_0  #213 (line in Coconut source)
                except _coconut.NameError:  #213 (line in Coconut source)
                    _coconut_tre_check_0 = False  #213 (line in Coconut source)
                if _coconut_tre_check_0:  #213 (line in Coconut source)
                    (node, idx, st, stack,) = (watched, idx, st, (_WatchK(report, idx, st), stack),)  #213 (line in Coconut source)
                    continue  #213 (line in Coconut source)
                else:  #213 (line in Coconut source)
                    return _coconut_tail_call_of(_parse)(watched, idx, st, (_WatchK(report, idx, st), stack))  #213 (line in Coconut source)



        if _coconut_case_match_check_0 is False:  #187 (line in Coconut source)
            if TYPE_CHECKING:  #187 (line in Coconut source)
                _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #187 (line in Coconut source)
                if _coconut.isinstance(_coconut_case_match_to_0, _Prim) or _coconut.isinstance(_coconut_case_match_to_0, _Pure) or _coconut.isinstance(_coconut_case_match_to_0, _Lazy) or _coconut.isinstance(_coconut_case_match_to_0, _Bind) or _coconut.isinstance(_coconut_case_match_to_0, _Alt) or _coconut.isinstance(_coconut_case_match_to_0, _Many) or _coconut.isinstance(_coconut_case_match_to_0, _Try) or _coconut.isinstance(_coconut_case_match_to_0, _Label) or _coconut.isinstance(_coconut_case_match_to_0, _LookAhead) or _coconut.isinstance(_coconut_case_match_to_0, _NotFollowedBy) or _coconut.isinstance(_coconut_case_match_to_0, _Recover) or _coconut.isinstance(_coconut_case_match_to_0, _Observe) or _coconut.isinstance(_coconut_case_match_to_0, _Watch):  #187 (line in Coconut source)
                    _coconut.match_already_handled()  #187 (line in Coconut source)
                else:  #187 (line in Coconut source)
                    _coconut.match_must_be_total(_coconut_case_match_to_0)  #187 (line in Coconut source)
                    _coconut.match_unhandled(_coconut_case_match_to_0)  #187 (line in Coconut source)
        return None  #186 (line in Coconut source)
_coconut_recursive_func_0 = _parse  #186 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_parse)  #186 (line in Coconut source)


@_coconut_tco  #216 (line in Coconut source)
def _reply(reply: _Reply, stack: _Stack) -> _Reply:  #216 (line in Coconut source)
    if not stack:  #217 (line in Coconut source)
        return reply  #218 (line in Coconut source)
    frame, above = stack  #219 (line in Coconut source)
    if (isinstance)(reply, _Ok):  #220 (line in Coconut source)
        return _coconut_tail_call_of(_on_ok)(frame, reply, above)  #221 (line in Coconut source)
    return _coconut_tail_call_of(_on_failed)(frame, T.cast(_Failed, reply), above)  #222 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_reply)  #216 (line in Coconut source)


@_coconut_tco  #225 (line in Coconut source)
def _on_ok(frame: _Frame, ok: _Ok, above: _Stack) -> _Reply:  #225 (line in Coconut source)
    _coconut_case_match_to_1 = frame  #226 (line in Coconut source)
    _coconut_case_match_check_1 = False  # type: _coconut.bool  #227 (line in Coconut source)
    if TYPE_CHECKING:  #227 (line in Coconut source)
        _coconut_case_match_to_1_orig = _coconut_case_match_to_1  #227 (line in Coconut source)
        _coconut_match_set_name_func = _coconut_sentinel  #227 (line in Coconut source)
        func = _coconut_sentinel  #227 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_1, _BindK):  #227 (line in Coconut source)
        _coconut_match_temp_13 = _coconut_case_match_to_1 if _coconut_type(_coconut_case_match_to_1) is _BindK and _coconut.len(_coconut_case_match_to_1) == 1 else _coconut_match_data_fields(_coconut_case_match_to_1, _BindK, '_BindK', 1)  #227 (line in Coconut source)
        if _coconut_match_temp_13 is not None:  #227 (line in Coconut source)
            _coconut_match_set_name_func = _coconut_match_temp_13[0]  #227 (line in Coconut source)
            _coconut_case_match_check_1 = True  #227 (line in Coconut source)
    if _coconut_case_match_check_1:  #227 (line in Coconut source)
        func = _coconut_match_set_name_func  #227 (line in Coconut source)
    if _coconut_case_match_check_1 is True:  #227 (line in Coconut source)
        return _coconut_tail_call_of(_parse)(asParsec(func(ok.value)), ok.index, ok.state, _then(ok.hints, ok.consumed, above))  #228 (line in Coconut source)
    if _coconut_case_match_check_1 is False:  #229 (line in Coconut source)
        if TYPE_CHECKING:  #229 (line in Coconut source)
            _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #229 (line in Coconut source)
            _coconut_match_set_name_hints = _coconut_sentinel  #229 (line in Coconut source)
            _coconut_match_set_name_consumed = _coconut_sentinel  #229 (line in Coconut source)
            hints = _coconut_sentinel  #229 (line in Coconut source)
            consumed = _coconut_sentinel  #229 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_1, _ThenK):  #229 (line in Coconut source)
            _coconut_match_temp_14 = _coconut_case_match_to_1 if _coconut_type(_coconut_case_match_to_1) is _ThenK and _coconut.len(_coconut_case_match_to_1) == 2 else _coconut_match_data_fields(_coconut_case_match_to_1, _ThenK, '_ThenK', 2)  #229 (line in Coconut source)
            if _coconut_match_temp_14 is not None:  #229 (line in Coconut source)
                _coconut_match_set_name_hints = _coconut_match_temp_14[0]  #229 (line in Coconut source)
                _coconut_match_set_name_consumed = _coconut_match_temp_14[1]  #229 (line in Coconut source)
                _coconut_case_match_check_1 = True  #229 (line in Coconut source)
        if _coconut_case_match_check_1:  #229 (line in Coconut source)
            hints = _coconut_match_set_name_hints  #229 (line in Coconut source)
            consumed = _coconut_match_set_name_consumed  #229 (line in Coconut source)
        if _coconut_case_match_check_1 and not (not ok.consumed):  #229 (line in Coconut source)
            _coconut_case_match_check_1 = False  #229 (line in Coconut source)
        if _coconut_case_match_check_1 is True:  #229 (line in Coconut source)
            if TYPE_CHECKING:  #229 (line in Coconut source)
                assert not ok.consumed  #229 (line in Coconut source)
            return _coconut_tail_call_of(_reply)(ok._replace(hints=hints | ok.hints, consumed=consumed), above)  #230 (line in Coconut source)
    if _coconut_case_match_check_1 is False:  #231 (line in Coconut source)
        if TYPE_CHECKING:  #231 (line in Coconut source)
            _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #231 (line in Coconut source)
            _coconut_match_set_name_err = _coconut_sentinel  #231 (line in Coconut source)
            err = _coconut_sentinel  #231 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_1, _OrElseK):  #231 (line in Coconut source)
            _coconut_match_temp_15 = _coconut_case_match_to_1 if _coconut_type(_coconut_case_match_to_1) is _OrElseK and _coconut.len(_coconut_case_match_to_1) == 4 else _coconut_match_data_fields(_coconut_case_match_to_1, _OrElseK, '_OrElseK', 4)  #231 (line in Coconut source)
            if _coconut_match_temp_15 is not None:  #231 (line in Coconut source)
                _coconut_match_set_name_err = _coconut_match_temp_15[0]  #231 (line in Coconut source)
                _coconut_case_match_check_1 = True  #231 (line in Coconut source)
        if _coconut_case_match_check_1:  #231 (line in Coconut source)
            err = _coconut_match_set_name_err  #231 (line in Coconut source)
        if _coconut_case_match_check_1 and not (not ok.consumed):  #231 (line in Coconut source)
            _coconut_case_match_check_1 = False  #231 (line in Coconut source)
        if _coconut_case_match_check_1 is True:  #231 (line in Coconut source)
            if TYPE_CHECKING:  #231 (line in Coconut source)
                assert not ok.consumed  #231 (line in Coconut source)
            return _coconut_tail_call_of(_reply)(ok._replace(hints=_to_hints(err, ok.index + ok.state.shift) | ok.hints), above)  #232 (line in Coconut source)
    if _coconut_case_match_check_1 is False:  #233 (line in Coconut source)
        if TYPE_CHECKING:  #233 (line in Coconut source)
            _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #233 (line in Coconut source)
            _coconut_match_set_name_repeated = _coconut_sentinel  #233 (line in Coconut source)
            _coconut_match_set_name_items = _coconut_sentinel  #233 (line in Coconut source)
            repeated = _coconut_sentinel  #233 (line in Coconut source)
            items = _coconut_sentinel  #233 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_1, _ManyK):  #233 (line in Coconut source)
            _coconut_match_temp_16 = _coconut_case_match_to_1 if _coconut_type(_coconut_case_match_to_1) is _ManyK and _coconut.len(_coconut_case_match_to_1) == 5 else _coconut_match_data_fields(_coconut_case_match_to_1, _ManyK, '_ManyK', 5)  #233 (line in Coconut source)
            if _coconut_match_temp_16 is not None:  #233 (line in Coconut source)
                _coconut_match_set_name_repeated = _coconut_match_temp_16[0]  #233 (line in Coconut source)
                _coconut_match_set_name_items = _coconut_match_temp_16[1]  #233 (line in Coconut source)
                _coconut_case_match_check_1 = True  #233 (line in Coconut source)
        if _coconut_case_match_check_1:  #233 (line in Coconut source)
            repeated = _coconut_match_set_name_repeated  #233 (line in Coconut source)
            items = _coconut_match_set_name_items  #233 (line in Coconut source)
        if _coconut_case_match_check_1 is True:  #233 (line in Coconut source)
            if not ok.consumed:  #234 (line in Coconut source)
                raise ValueError("Text.Megaparsec: many is applied to a parser that succeeds without consuming input")  #235 (line in Coconut source)
            return _coconut_tail_call_of(_parse)(  #236 (line in Coconut source)
                repeated,  #237 (line in Coconut source)
                ok.index,  #238 (line in Coconut source)
                ok.state,  #239 (line in Coconut source)
                (_ManyK(repeated, (ok.value, items), ok.index, ok.state, ok.hints), above))  #240 (line in Coconut source)
    if _coconut_case_match_check_1 is False:  #242 (line in Coconut source)
        if TYPE_CHECKING:  #242 (line in Coconut source)
            _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #242 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_1, _LabelK):  #242 (line in Coconut source)
            _coconut_match_temp_17 = _coconut_case_match_to_1 if _coconut_type(_coconut_case_match_to_1) is _LabelK and _coconut.len(_coconut_case_match_to_1) == 1 else _coconut_match_data_fields(_coconut_case_match_to_1, _LabelK, '_LabelK', 1)  #242 (line in Coconut source)
            if (_coconut_match_temp_17 is not None) and (_coconut_match_temp_17[0] == ""):  #242 (line in Coconut source)
                _coconut_case_match_check_1 = True  #242 (line in Coconut source)
        if _coconut_case_match_check_1 and not (ok.hints):  #242 (line in Coconut source)
            _coconut_case_match_check_1 = False  #242 (line in Coconut source)
        if _coconut_case_match_check_1 is True:  #242 (line in Coconut source)
            if TYPE_CHECKING:  #242 (line in Coconut source)
                assert ok.hints  #242 (line in Coconut source)
            return _coconut_tail_call_of(_reply)(ok._replace(hints=_no_hints), above)  #243 (line in Coconut source)
    if _coconut_case_match_check_1 is False:  #244 (line in Coconut source)
        if TYPE_CHECKING:  #244 (line in Coconut source)
            _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #244 (line in Coconut source)
            _coconut_match_set_name_name = _coconut_sentinel  #244 (line in Coconut source)
            name = _coconut_sentinel  #244 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_1, _LabelK):  #244 (line in Coconut source)
            _coconut_match_temp_18 = _coconut_case_match_to_1 if _coconut_type(_coconut_case_match_to_1) is _LabelK and _coconut.len(_coconut_case_match_to_1) == 1 else _coconut_match_data_fields(_coconut_case_match_to_1, _LabelK, '_LabelK', 1)  #244 (line in Coconut source)
            if _coconut_match_temp_18 is not None:  #244 (line in Coconut source)
                _coconut_match_set_name_name = _coconut_match_temp_18[0]  #244 (line in Coconut source)
                _coconut_case_match_check_1 = True  #244 (line in Coconut source)
        if _coconut_case_match_check_1:  #244 (line in Coconut source)
            name = _coconut_match_set_name_name  #244 (line in Coconut source)
        if _coconut_case_match_check_1 and not (ok.hints and not ok.consumed):  #244 (line in Coconut source)
            _coconut_case_match_check_1 = False  #244 (line in Coconut source)
        if _coconut_case_match_check_1 is True:  #244 (line in Coconut source)
            if TYPE_CHECKING:  #244 (line in Coconut source)
                assert ok.hints and not ok.consumed  #244 (line in Coconut source)
            return _coconut_tail_call_of(_reply)(ok._replace(hints=_coconut.frozenset([Label(name)])), above)  #245 (line in Coconut source)
    if _coconut_case_match_check_1 is False:  #246 (line in Coconut source)
        if TYPE_CHECKING:  #246 (line in Coconut source)
            _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #246 (line in Coconut source)
            _coconut_match_set_name_start = _coconut_sentinel  #246 (line in Coconut source)
            _coconut_match_set_name_st = _coconut_sentinel  #246 (line in Coconut source)
            start = _coconut_sentinel  #246 (line in Coconut source)
            st = _coconut_sentinel  #246 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_1, _LookAheadK):  #246 (line in Coconut source)
            _coconut_match_temp_19 = _coconut_case_match_to_1 if _coconut_type(_coconut_case_match_to_1) is _LookAheadK and _coconut.len(_coconut_case_match_to_1) == 2 else _coconut_match_data_fields(_coconut_case_match_to_1, _LookAheadK, '_LookAheadK', 2)  #246 (line in Coconut source)
            if _coconut_match_temp_19 is not None:  #246 (line in Coconut source)
                _coconut_match_set_name_start = _coconut_match_temp_19[0]  #246 (line in Coconut source)
                _coconut_match_set_name_st = _coconut_match_temp_19[1]  #246 (line in Coconut source)
                _coconut_case_match_check_1 = True  #246 (line in Coconut source)
        if _coconut_case_match_check_1:  #246 (line in Coconut source)
            start = _coconut_match_set_name_start  #246 (line in Coconut source)
            st = _coconut_match_set_name_st  #246 (line in Coconut source)
        if _coconut_case_match_check_1 is True:  #246 (line in Coconut source)
            return _coconut_tail_call_of(_reply)(_Ok(ok.value, start, st, _no_hints, False), above)  #247 (line in Coconut source)
    if _coconut_case_match_check_1 is False:  #248 (line in Coconut source)
        if TYPE_CHECKING:  #248 (line in Coconut source)
            _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #248 (line in Coconut source)
            _coconut_match_set_name_start = _coconut_sentinel  #248 (line in Coconut source)
            _coconut_match_set_name_st = _coconut_sentinel  #248 (line in Coconut source)
            start = _coconut_sentinel  #248 (line in Coconut source)
            st = _coconut_sentinel  #248 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_1, _NotFollowedByK):  #248 (line in Coconut source)
            _coconut_match_temp_20 = _coconut_case_match_to_1 if _coconut_type(_coconut_case_match_to_1) is _NotFollowedByK and _coconut.len(_coconut_case_match_to_1) == 2 else _coconut_match_data_fields(_coconut_case_match_to_1, _NotFollowedByK, '_NotFollowedByK', 2)  #248 (line in Coconut source)
            if _coconut_match_temp_20 is not None:  #248 (line in Coconut source)
                _coconut_match_set_name_start = _coconut_match_temp_20[0]  #248 (line in Coconut source)
                _coconut_match_set_name_st = _coconut_match_temp_20[1]  #248 (line in Coconut source)
                _coconut_case_match_check_1 = True  #248 (line in Coconut source)
        if _coconut_case_match_check_1:  #248 (line in Coconut source)
            start = _coconut_match_set_name_start  #248 (line in Coconut source)
            st = _coconut_match_set_name_st  #248 (line in Coconut source)
        if _coconut_case_match_check_1 is True:  #248 (line in Coconut source)
            return _coconut_tail_call_of(_reply)(_failed(st, start, Just(_item_at(st, start)), _no_hints), above)  #249 (line in Coconut source)
    if _coconut_case_match_check_1 is False:  #250 (line in Coconut source)
        if TYPE_CHECKING:  #250 (line in Coconut source)
            _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #250 (line in Coconut source)
            _coconut_match_set_name_failed = _coconut_sentinel  #250 (line in Coconut source)
            failed = _coconut_sentinel  #250 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_1, _RecoveringK):  #250 (line in Coconut source)
            _coconut_match_temp_21 = _coconut_case_match_to_1 if _coconut_type(_coconut_case_match_to_1) is _RecoveringK and _coconut.len(_coconut_case_match_to_1) == 1 else _coconut_match_data_fields(_coconut_case_match_to_1, _RecoveringK, '_RecoveringK', 1)  #250 (line in Coconut source)
            if _coconut_match_temp_21 is not None:  #250 (line in Coconut source)
                _coconut_match_set_name_failed = _coconut_match_temp_21[0]  #250 (line in Coconut source)
                _coconut_case_match_check_1 = True  #250 (line in Coconut source)
        if _coconut_case_match_check_1:  #250 (line in Coconut source)
            failed = _coconut_match_set_name_failed  #250 (line in Coconut source)
        if _coconut_case_match_check_1 is True:  #250 (line in Coconut source)
            return _coconut_tail_call_of(_reply)(  #251 (line in Coconut source)
                ok._replace(  #252 (line in Coconut source)
                    hints=(  #253 (line in Coconut source)
                        _no_hints if ok.consumed and failed.consumed  #254 (line in Coconut source)
                        else _to_hints(failed.err, ok.index + ok.state.shift))),  #255 (line in Coconut source)
                above)  #258 (line in Coconut source)
    if _coconut_case_match_check_1 is False:  #260 (line in Coconut source)
        if TYPE_CHECKING:  #260 (line in Coconut source)
            _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #260 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_1, _ObserveK):  #260 (line in Coconut source)
            _coconut_match_temp_22 = _coconut_case_match_to_1 if _coconut_type(_coconut_case_match_to_1) is _ObserveK and _coconut.len(_coconut_case_match_to_1) == 0 else _coconut_match_data_fields(_coconut_case_match_to_1, _ObserveK, '_ObserveK', 0)  #260 (line in Coconut source)
            if _coconut_match_temp_22 is not None:  #260 (line in Coconut source)
                _coconut_case_match_check_1 = True  #260 (line in Coconut source)
        if _coconut_case_match_check_1 is True:  #260 (line in Coconut source)
            return _coconut_tail_call_of(_reply)(ok._replace(value=Right(ok.value)), above)  #261 (line in Coconut source)
    if _coconut_case_match_check_1 is False:  #262 (line in Coconut source)
        if TYPE_CHECKING:  #262 (line in Coconut source)
            _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #262 (line in Coconut source)
            _coconut_match_set_name_report = _coconut_sentinel  #262 (line in Coconut source)
            _coconut_match_set_name_start = _coconut_sentinel  #262 (line in Coconut source)
            _coconut_match_set_name_st = _coconut_sentinel  #262 (line in Coconut source)
            report = _coconut_sentinel  #262 (line in Coconut source)
            start = _coconut_sentinel  #262 (line in Coconut source)
            st = _coconut_sentinel  #262 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_1, _WatchK):  #262 (line in Coconut source)
            _coconut_match_temp_23 = _coconut_case_match_to_1 if _coconut_type(_coconut_case_match_to_1) is _WatchK and _coconut.len(_coconut_case_match_to_1) == 3 else _coconut_match_data_fields(_coconut_case_match_to_1, _WatchK, '_WatchK', 3)  #262 (line in Coconut source)
            if _coconut_match_temp_23 is not None:  #262 (line in Coconut source)
                _coconut_match_set_name_report = _coconut_match_temp_23[0]  #262 (line in Coconut source)
                _coconut_match_set_name_start = _coconut_match_temp_23[1]  #262 (line in Coconut source)
                _coconut_match_set_name_st = _coconut_match_temp_23[2]  #262 (line in Coconut source)
                _coconut_case_match_check_1 = True  #262 (line in Coconut source)
        if _coconut_case_match_check_1:  #262 (line in Coconut source)
            report = _coconut_match_set_name_report  #262 (line in Coconut source)
            start = _coconut_match_set_name_start  #262 (line in Coconut source)
            st = _coconut_match_set_name_st  #262 (line in Coconut source)
        if _coconut_case_match_check_1 is True:  #262 (line in Coconut source)
            report(st, start, ok)  #263 (line in Coconut source)
            return _coconut_tail_call_of(_reply)(ok, above)  #264 (line in Coconut source)
    if _coconut_case_match_check_1 is False:  #265 (line in Coconut source)
        pass  #266 (line in Coconut source)
# the other frames pass a successful reply through unchanged
    return _coconut_tail_call_of(_reply)(ok, above)  #268 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_on_ok)  #225 (line in Coconut source)


def _then(hints: _Hints, consumed: bool, stack: _Stack) -> _Stack:  #271 (line in Coconut source)
    """
    The stack for what comes after a parser with these hints. Consecutive
    frames are combined into one, so a long chain of binds takes constant space.
    """  #275 (line in Coconut source)
    _coconut_case_match_to_2 = stack  #276 (line in Coconut source)
    _coconut_case_match_check_2 = False  # type: _coconut.bool  #277 (line in Coconut source)
    if TYPE_CHECKING:  #277 (line in Coconut source)
        _coconut_match_set_name_above_hints = _coconut_sentinel  #277 (line in Coconut source)
        _coconut_match_set_name_above_consumed = _coconut_sentinel  #277 (line in Coconut source)
        _coconut_match_set_name_above = _coconut_sentinel  #277 (line in Coconut source)
        above_hints = _coconut_sentinel  #277 (line in Coconut source)
        above_consumed = _coconut_sentinel  #277 (line in Coconut source)
        above = _coconut_sentinel  #277 (line in Coconut source)
    if ((_coconut.isinstance(_coconut_case_match_to_2, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_2, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_2, _coconut.abc.Sequence))) and (_coconut.len(_coconut_case_match_to_2) == 2):  #277 (line in Coconut source)
        _coconut_match_temp_24 = _coconut_case_match_to_2[0]  #277 (line in Coconut source)
        _coconut_match_set_name_above = _coconut_case_match_to_2[1]  #277 (line in Coconut source)
        if _coconut.isinstance(_coconut_match_temp_24, _ThenK):  #277 (line in Coconut source)
            _coconut_match_temp_25 = _coconut_match_temp_24 if _coconut_type(_coconut_match_temp_24) is _ThenK and _coconut.len(_coconut_match_temp_24) == 2 else _coconut_match_data_fields(_coconut_match_temp_24, _ThenK, '_ThenK', 2)  #277 (line in Coconut source)
            if _coconut_match_temp_25 is not None:  #277 (line in Coconut source)
                _coconut_match_set_name_above_hints = _coconut_match_temp_25[0]  #277 (line in Coconut source)
                _coconut_match_set_name_above_consumed = _coconut_match_temp_25[1]  #277 (line in Coconut source)
                _coconut_case_match_check_2 = True  #277 (line in Coconut source)
    if _coconut_case_match_check_2:  #277 (line in Coconut source)
        above_hints = _coconut_match_set_name_above_hints  #277 (line in Coconut source)
        above_consumed = _coconut_match_set_name_above_consumed  #277 (line in Coconut source)
        above = _coconut_match_set_name_above  #277 (line in Coconut source)
    if _coconut_case_match_check_2 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_case_match_to_2, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_2, _coconut.list)) and _coconut.isinstance(_coconut_case_match_to_2, _coconut.str_like_types)):  #277 (line in Coconut source)
        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case (_ThenK(above_hints, above_consumed), above):\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #277 (line in Coconut source)
    if _coconut_case_match_check_2 is True:  #277 (line in Coconut source)
        return (_ThenK(hints if consumed else above_hints | hints, consumed or above_consumed), above)  #278 (line in Coconut source)
    if _coconut_case_match_check_2 is False:  #279 (line in Coconut source)
        return (_ThenK(hints, consumed), stack) if hints or consumed else stack  #280 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_then)  #271 (line in Coconut source)


@_coconut_tco  #283 (line in Coconut source)
def _on_failed(frame: _Frame, failed: _Failed, above: _Stack) -> _Reply:  #283 (line in Coconut source)
    _coconut_case_match_to_3 = frame  #284 (line in Coconut source)
    _coconut_case_match_check_3 = False  # type: _coconut.bool  #285 (line in Coconut source)
    if TYPE_CHECKING:  #285 (line in Coconut source)
        _coconut_case_match_to_3_orig = _coconut_case_match_to_3  #285 (line in Coconut source)
        _coconut_match_set_name_hints = _coconut_sentinel  #285 (line in Coconut source)
        _coconut_match_set_name_consumed = _coconut_sentinel  #285 (line in Coconut source)
        hints = _coconut_sentinel  #285 (line in Coconut source)
        consumed = _coconut_sentinel  #285 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_3, _ThenK):  #285 (line in Coconut source)
        _coconut_match_temp_26 = _coconut_case_match_to_3 if _coconut_type(_coconut_case_match_to_3) is _ThenK and _coconut.len(_coconut_case_match_to_3) == 2 else _coconut_match_data_fields(_coconut_case_match_to_3, _ThenK, '_ThenK', 2)  #285 (line in Coconut source)
        if _coconut_match_temp_26 is not None:  #285 (line in Coconut source)
            _coconut_match_set_name_hints = _coconut_match_temp_26[0]  #285 (line in Coconut source)
            _coconut_match_set_name_consumed = _coconut_match_temp_26[1]  #285 (line in Coconut source)
            _coconut_case_match_check_3 = True  #285 (line in Coconut source)
    if _coconut_case_match_check_3:  #285 (line in Coconut source)
        hints = _coconut_match_set_name_hints  #285 (line in Coconut source)
        consumed = _coconut_match_set_name_consumed  #285 (line in Coconut source)
    if _coconut_case_match_check_3 and not (not failed.consumed):  #285 (line in Coconut source)
        _coconut_case_match_check_3 = False  #285 (line in Coconut source)
    if _coconut_case_match_check_3 is True:  #285 (line in Coconut source)
        if TYPE_CHECKING:  #285 (line in Coconut source)
            assert not failed.consumed  #285 (line in Coconut source)
        return _coconut_tail_call_of(_reply)(failed._replace(err=_with_hints(hints, failed.err), consumed=consumed), above)  #286 (line in Coconut source)
    if _coconut_case_match_check_3 is False:  #287 (line in Coconut source)
        if TYPE_CHECKING:  #287 (line in Coconut source)
            _coconut_case_match_to_3 = _coconut_case_match_to_3_orig  #287 (line in Coconut source)
            _coconut_match_set_name_right = _coconut_sentinel  #287 (line in Coconut source)
            _coconut_match_set_name_start = _coconut_sentinel  #287 (line in Coconut source)
            _coconut_match_set_name_st = _coconut_sentinel  #287 (line in Coconut source)
            right = _coconut_sentinel  #287 (line in Coconut source)
            start = _coconut_sentinel  #287 (line in Coconut source)
            st = _coconut_sentinel  #287 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_3, _AltK):  #287 (line in Coconut source)
            _coconut_match_temp_27 = _coconut_case_match_to_3 if _coconut_type(_coconut_case_match_to_3) is _AltK and _coconut.len(_coconut_case_match_to_3) == 3 else _coconut_match_data_fields(_coconut_case_match_to_3, _AltK, '_AltK', 3)  #287 (line in Coconut source)
            if _coconut_match_temp_27 is not None:  #287 (line in Coconut source)
                _coconut_match_set_name_right = _coconut_match_temp_27[0]  #287 (line in Coconut source)
                _coconut_match_set_name_start = _coconut_match_temp_27[1]  #287 (line in Coconut source)
                _coconut_match_set_name_st = _coconut_match_temp_27[2]  #287 (line in Coconut source)
                _coconut_case_match_check_3 = True  #287 (line in Coconut source)
        if _coconut_case_match_check_3:  #287 (line in Coconut source)
            right = _coconut_match_set_name_right  #287 (line in Coconut source)
            start = _coconut_match_set_name_start  #287 (line in Coconut source)
            st = _coconut_match_set_name_st  #287 (line in Coconut source)
        if _coconut_case_match_check_3 and not (not failed.consumed):  #287 (line in Coconut source)
            _coconut_case_match_check_3 = False  #287 (line in Coconut source)
        if _coconut_case_match_check_3 is True:  #287 (line in Coconut source)
            if TYPE_CHECKING:  #287 (line in Coconut source)
                assert not failed.consumed  #287 (line in Coconut source)
            return _coconut_tail_call_of(_parse)(  #288 (line in Coconut source)
                right, start, st, (_OrElseK(failed.err, failed.index, failed.state, start + st.shift), above))  #289 (line in Coconut source)
    if _coconut_case_match_check_3 is False:  #291 (line in Coconut source)
        if TYPE_CHECKING:  #291 (line in Coconut source)
            _coconut_case_match_to_3 = _coconut_case_match_to_3_orig  #291 (line in Coconut source)
            _coconut_match_set_name_err = _coconut_sentinel  #291 (line in Coconut source)
            _coconut_match_set_name_index = _coconut_sentinel  #291 (line in Coconut source)
            _coconut_match_set_name_st = _coconut_sentinel  #291 (line in Coconut source)
            _coconut_match_set_name_start = _coconut_sentinel  #291 (line in Coconut source)
            err = _coconut_sentinel  #291 (line in Coconut source)
            index = _coconut_sentinel  #291 (line in Coconut source)
            st = _coconut_sentinel  #291 (line in Coconut source)
            start = _coconut_sentinel  #291 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_3, _OrElseK):  #291 (line in Coconut source)
            _coconut_match_temp_28 = _coconut_case_match_to_3 if _coconut_type(_coconut_case_match_to_3) is _OrElseK and _coconut.len(_coconut_case_match_to_3) == 4 else _coconut_match_data_fields(_coconut_case_match_to_3, _OrElseK, '_OrElseK', 4)  #291 (line in Coconut source)
            if _coconut_match_temp_28 is not None:  #291 (line in Coconut source)
                _coconut_match_set_name_err = _coconut_match_temp_28[0]  #291 (line in Coconut source)
                _coconut_match_set_name_index = _coconut_match_temp_28[1]  #291 (line in Coconut source)
                _coconut_match_set_name_st = _coconut_match_temp_28[2]  #291 (line in Coconut source)
                _coconut_match_set_name_start = _coconut_match_temp_28[3]  #291 (line in Coconut source)
                _coconut_case_match_check_3 = True  #291 (line in Coconut source)
        if _coconut_case_match_check_3:  #291 (line in Coconut source)
            err = _coconut_match_set_name_err  #291 (line in Coconut source)
            index = _coconut_match_set_name_index  #291 (line in Coconut source)
            st = _coconut_match_set_name_st  #291 (line in Coconut source)
            start = _coconut_match_set_name_start  #291 (line in Coconut source)
        if _coconut_case_match_check_3 is True:  #291 (line in Coconut source)
            further = index + st.shift > failed.index + failed.state.shift  #292 (line in Coconut source)
            return _coconut_tail_call_of(_reply)(  #293 (line in Coconut source)
                _Failed(  #294 (line in Coconut source)
                    mergeError(failed.err, err) if failed.consumed else _combine(start, err, failed.err),  #295 (line in Coconut source)
                    index if further else failed.index,  #296 (line in Coconut source)
                    st if further else failed.state,  #297 (line in Coconut source)
                    failed.consumed),  #298 (line in Coconut source)
                above)  #300 (line in Coconut source)
    if _coconut_case_match_check_3 is False:  #302 (line in Coconut source)
        if TYPE_CHECKING:  #302 (line in Coconut source)
            _coconut_case_match_to_3 = _coconut_case_match_to_3_orig  #302 (line in Coconut source)
            _coconut_match_set_name_items = _coconut_sentinel  #302 (line in Coconut source)
            _coconut_match_set_name_start = _coconut_sentinel  #302 (line in Coconut source)
            _coconut_match_set_name_st = _coconut_sentinel  #302 (line in Coconut source)
            _coconut_match_set_name_hints = _coconut_sentinel  #302 (line in Coconut source)
            items = _coconut_sentinel  #302 (line in Coconut source)
            start = _coconut_sentinel  #302 (line in Coconut source)
            st = _coconut_sentinel  #302 (line in Coconut source)
            hints = _coconut_sentinel  #302 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_3, _ManyK):  #302 (line in Coconut source)
            _coconut_match_temp_29 = _coconut_case_match_to_3 if _coconut_type(_coconut_case_match_to_3) is _ManyK and _coconut.len(_coconut_case_match_to_3) == 5 else _coconut_match_data_fields(_coconut_case_match_to_3, _ManyK, '_ManyK', 5)  #302 (line in Coconut source)
            if _coconut_match_temp_29 is not None:  #302 (line in Coconut source)
                _coconut_match_set_name_items = _coconut_match_temp_29[1]  #302 (line in Coconut source)
                _coconut_match_set_name_start = _coconut_match_temp_29[2]  #302 (line in Coconut source)
                _coconut_match_set_name_st = _coconut_match_temp_29[3]  #302 (line in Coconut source)
                _coconut_match_set_name_hints = _coconut_match_temp_29[4]  #302 (line in Coconut source)
                _coconut_case_match_check_3 = True  #302 (line in Coconut source)
        if _coconut_case_match_check_3:  #302 (line in Coconut source)
            items = _coconut_match_set_name_items  #302 (line in Coconut source)
            start = _coconut_match_set_name_start  #302 (line in Coconut source)
            st = _coconut_match_set_name_st  #302 (line in Coconut source)
            hints = _coconut_match_set_name_hints  #302 (line in Coconut source)
        if _coconut_case_match_check_3 and not (not failed.consumed):  #302 (line in Coconut source)
            _coconut_case_match_check_3 = False  #302 (line in Coconut source)
        if _coconut_case_match_check_3 is True:  #302 (line in Coconut source)
            if TYPE_CHECKING:  #302 (line in Coconut source)
                assert not failed.consumed  #302 (line in Coconut source)
            return _coconut_tail_call_of(_reply)(  #303 (line in Coconut source)
                _Ok(_pushed(items), start, st, hints | _to_hints(failed.err, start + st.shift), items != ()), above)  #304 (line in Coconut source)
    if _coconut_case_match_check_3 is False:  #306 (line in Coconut source)
        if TYPE_CHECKING:  #306 (line in Coconut source)
            _coconut_case_match_to_3 = _coconut_case_match_to_3_orig  #306 (line in Coconut source)
            _coconut_match_set_name_start = _coconut_sentinel  #306 (line in Coconut source)
            _coconut_match_set_name_st = _coconut_sentinel  #306 (line in Coconut source)
            start = _coconut_sentinel  #306 (line in Coconut source)
            st = _coconut_sentinel  #306 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_3, _TryK):  #306 (line in Coconut source)
            _coconut_match_temp_30 = _coconut_case_match_to_3 if _coconut_type(_coconut_case_match_to_3) is _TryK and _coconut.len(_coconut_case_match_to_3) == 2 else _coconut_match_data_fields(_coconut_case_match_to_3, _TryK, '_TryK', 2)  #306 (line in Coconut source)
            if _coconut_match_temp_30 is not None:  #306 (line in Coconut source)
                _coconut_match_set_name_start = _coconut_match_temp_30[0]  #306 (line in Coconut source)
                _coconut_match_set_name_st = _coconut_match_temp_30[1]  #306 (line in Coconut source)
                _coconut_case_match_check_3 = True  #306 (line in Coconut source)
        if _coconut_case_match_check_3:  #306 (line in Coconut source)
            start = _coconut_match_set_name_start  #306 (line in Coconut source)
            st = _coconut_match_set_name_st  #306 (line in Coconut source)
        if _coconut_case_match_check_3 is True:  #306 (line in Coconut source)
            return _coconut_tail_call_of(_reply)(_Failed(failed.err, start, st, False), above)  #307 (line in Coconut source)
    if _coconut_case_match_check_3 is False:  #308 (line in Coconut source)
        if TYPE_CHECKING:  #308 (line in Coconut source)
            _coconut_case_match_to_3 = _coconut_case_match_to_3_orig  #308 (line in Coconut source)
            _coconut_match_set_name_name = _coconut_sentinel  #308 (line in Coconut source)
            name = _coconut_sentinel  #308 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_3, _LabelK):  #308 (line in Coconut source)
            _coconut_match_temp_31 = _coconut_case_match_to_3 if _coconut_type(_coconut_case_match_to_3) is _LabelK and _coconut.len(_coconut_case_match_to_3) == 1 else _coconut_match_data_fields(_coconut_case_match_to_3, _LabelK, '_LabelK', 1)  #308 (line in Coconut source)
            if _coconut_match_temp_31 is not None:  #308 (line in Coconut source)
                _coconut_match_set_name_name = _coconut_match_temp_31[0]  #308 (line in Coconut source)
                _coconut_case_match_check_3 = True  #308 (line in Coconut source)
        if _coconut_case_match_check_3:  #308 (line in Coconut source)
            name = _coconut_match_set_name_name  #308 (line in Coconut source)
        if _coconut_case_match_check_3 and not (not failed.consumed):  #308 (line in Coconut source)
            _coconut_case_match_check_3 = False  #308 (line in Coconut source)
        if _coconut_case_match_check_3 is True:  #308 (line in Coconut source)
            if TYPE_CHECKING:  #308 (line in Coconut source)
                assert not failed.consumed  #308 (line in Coconut source)
            return _coconut_tail_call_of(_reply)(failed._replace(err=_relabel(name, failed.err)), above)  #309 (line in Coconut source)
    if _coconut_case_match_check_3 is False:  #310 (line in Coconut source)
        if TYPE_CHECKING:  #310 (line in Coconut source)
            _coconut_case_match_to_3 = _coconut_case_match_to_3_orig  #310 (line in Coconut source)
            _coconut_match_set_name_start = _coconut_sentinel  #310 (line in Coconut source)
            _coconut_match_set_name_st = _coconut_sentinel  #310 (line in Coconut source)
            start = _coconut_sentinel  #310 (line in Coconut source)
            st = _coconut_sentinel  #310 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_3, _NotFollowedByK):  #310 (line in Coconut source)
            _coconut_match_temp_32 = _coconut_case_match_to_3 if _coconut_type(_coconut_case_match_to_3) is _NotFollowedByK and _coconut.len(_coconut_case_match_to_3) == 2 else _coconut_match_data_fields(_coconut_case_match_to_3, _NotFollowedByK, '_NotFollowedByK', 2)  #310 (line in Coconut source)
            if _coconut_match_temp_32 is not None:  #310 (line in Coconut source)
                _coconut_match_set_name_start = _coconut_match_temp_32[0]  #310 (line in Coconut source)
                _coconut_match_set_name_st = _coconut_match_temp_32[1]  #310 (line in Coconut source)
                _coconut_case_match_check_3 = True  #310 (line in Coconut source)
        if _coconut_case_match_check_3:  #310 (line in Coconut source)
            start = _coconut_match_set_name_start  #310 (line in Coconut source)
            st = _coconut_match_set_name_st  #310 (line in Coconut source)
        if _coconut_case_match_check_3 is True:  #310 (line in Coconut source)
            return _coconut_tail_call_of(_reply)(_Ok((), start, st, _no_hints, False), above)  #311 (line in Coconut source)
    if _coconut_case_match_check_3 is False:  #312 (line in Coconut source)
        if TYPE_CHECKING:  #312 (line in Coconut source)
            _coconut_case_match_to_3 = _coconut_case_match_to_3_orig  #312 (line in Coconut source)
            _coconut_match_set_name_handler = _coconut_sentinel  #312 (line in Coconut source)
            handler = _coconut_sentinel  #312 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_3, _RecoverK):  #312 (line in Coconut source)
            _coconut_match_temp_33 = _coconut_case_match_to_3 if _coconut_type(_coconut_case_match_to_3) is _RecoverK and _coconut.len(_coconut_case_match_to_3) == 1 else _coconut_match_data_fields(_coconut_case_match_to_3, _RecoverK, '_RecoverK', 1)  #312 (line in Coconut source)
            if _coconut_match_temp_33 is not None:  #312 (line in Coconut source)
                _coconut_match_set_name_handler = _coconut_match_temp_33[0]  #312 (line in Coconut source)
                _coconut_case_match_check_3 = True  #312 (line in Coconut source)
        if _coconut_case_match_check_3:  #312 (line in Coconut source)
            handler = _coconut_match_set_name_handler  #312 (line in Coconut source)
        if _coconut_case_match_check_3 is True:  #312 (line in Coconut source)
            return _coconut_tail_call_of(_parse)(asParsec(handler(failed.err)), failed.index, failed.state, (_RecoveringK(failed), above))  #313 (line in Coconut source)
    if _coconut_case_match_check_3 is False:  #314 (line in Coconut source)
        if TYPE_CHECKING:  #314 (line in Coconut source)
            _coconut_case_match_to_3 = _coconut_case_match_to_3_orig  #314 (line in Coconut source)
            _coconut_match_set_name_first = _coconut_sentinel  #314 (line in Coconut source)
            first = _coconut_sentinel  #314 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_3, _RecoveringK):  #314 (line in Coconut source)
            _coconut_match_temp_34 = _coconut_case_match_to_3 if _coconut_type(_coconut_case_match_to_3) is _RecoveringK and _coconut.len(_coconut_case_match_to_3) == 1 else _coconut_match_data_fields(_coconut_case_match_to_3, _RecoveringK, '_RecoveringK', 1)  #314 (line in Coconut source)
            if _coconut_match_temp_34 is not None:  #314 (line in Coconut source)
                _coconut_match_set_name_first = _coconut_match_temp_34[0]  #314 (line in Coconut source)
                _coconut_case_match_check_3 = True  #314 (line in Coconut source)
        if _coconut_case_match_check_3:  #314 (line in Coconut source)
            first = _coconut_match_set_name_first  #314 (line in Coconut source)
        if _coconut_case_match_check_3 is True:  #314 (line in Coconut source)
            return _coconut_tail_call_of(_reply)(first, above)  #315 (line in Coconut source)
    if _coconut_case_match_check_3 is False:  #316 (line in Coconut source)
        if TYPE_CHECKING:  #316 (line in Coconut source)
            _coconut_case_match_to_3 = _coconut_case_match_to_3_orig  #316 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_3, _ObserveK):  #316 (line in Coconut source)
            _coconut_match_temp_35 = _coconut_case_match_to_3 if _coconut_type(_coconut_case_match_to_3) is _ObserveK and _coconut.len(_coconut_case_match_to_3) == 0 else _coconut_match_data_fields(_coconut_case_match_to_3, _ObserveK, '_ObserveK', 0)  #316 (line in Coconut source)
            if _coconut_match_temp_35 is not None:  #316 (line in Coconut source)
                _coconut_case_match_check_3 = True  #316 (line in Coconut source)
        if _coconut_case_match_check_3 is True:  #316 (line in Coconut source)
            return _coconut_tail_call_of(_reply)(  #317 (line in Coconut source)
                _Ok(  #318 (line in Coconut source)
                    Left(failed.err),  #319 (line in Coconut source)
                    failed.index,  #320 (line in Coconut source)
                    failed.state,  #321 (line in Coconut source)
                    _no_hints if failed.consumed else _to_hints(failed.err, failed.index + failed.state.shift),  #322 (line in Coconut source)
                    failed.consumed),  #323 (line in Coconut source)
                above)  #325 (line in Coconut source)
    if _coconut_case_match_check_3 is False:  #327 (line in Coconut source)
        if TYPE_CHECKING:  #327 (line in Coconut source)
            _coconut_case_match_to_3 = _coconut_case_match_to_3_orig  #327 (line in Coconut source)
            _coconut_match_set_name_report = _coconut_sentinel  #327 (line in Coconut source)
            _coconut_match_set_name_start = _coconut_sentinel  #327 (line in Coconut source)
            _coconut_match_set_name_st = _coconut_sentinel  #327 (line in Coconut source)
            report = _coconut_sentinel  #327 (line in Coconut source)
            start = _coconut_sentinel  #327 (line in Coconut source)
            st = _coconut_sentinel  #327 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_3, _WatchK):  #327 (line in Coconut source)
            _coconut_match_temp_36 = _coconut_case_match_to_3 if _coconut_type(_coconut_case_match_to_3) is _WatchK and _coconut.len(_coconut_case_match_to_3) == 3 else _coconut_match_data_fields(_coconut_case_match_to_3, _WatchK, '_WatchK', 3)  #327 (line in Coconut source)
            if _coconut_match_temp_36 is not None:  #327 (line in Coconut source)
                _coconut_match_set_name_report = _coconut_match_temp_36[0]  #327 (line in Coconut source)
                _coconut_match_set_name_start = _coconut_match_temp_36[1]  #327 (line in Coconut source)
                _coconut_match_set_name_st = _coconut_match_temp_36[2]  #327 (line in Coconut source)
                _coconut_case_match_check_3 = True  #327 (line in Coconut source)
        if _coconut_case_match_check_3:  #327 (line in Coconut source)
            report = _coconut_match_set_name_report  #327 (line in Coconut source)
            start = _coconut_match_set_name_start  #327 (line in Coconut source)
            st = _coconut_match_set_name_st  #327 (line in Coconut source)
        if _coconut_case_match_check_3 is True:  #327 (line in Coconut source)
            report(st, start, failed)  #328 (line in Coconut source)
            return _coconut_tail_call_of(_reply)(failed, above)  #329 (line in Coconut source)
    if _coconut_case_match_check_3 is False:  #330 (line in Coconut source)
        pass  #331 (line in Coconut source)
    return _coconut_tail_call_of(_reply)(failed, above)  #332 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_on_failed)  #283 (line in Coconut source)


def _to_hints(err: ParseError, offset: int) -> _Hints:  #335 (line in Coconut source)
    return err.expected if (isinstance)(err, TrivialError) and err.offset == offset else _no_hints  #336 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_to_hints)  #335 (line in Coconut source)


@_coconut_tco  #339 (line in Coconut source)
def _with_hints(hints: _Hints, err: ParseError) -> ParseError:  #339 (line in Coconut source)
    if hints and (isinstance)(err, TrivialError):  #340 (line in Coconut source)
        return _coconut_tail_call_of(err._replace)(expected=err.expected | hints)  #340 (line in Coconut source)
    return err  #340 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_with_hints)  #339 (line in Coconut source)


@_coconut_tco  #343 (line in Coconut source)
def _relabel(name: str, err: ParseError) -> ParseError:  #343 (line in Coconut source)
    if (isinstance)(err, TrivialError):  #344 (line in Coconut source)
        return _coconut_tail_call_of(err._replace)(expected=_coconut.frozenset([Label(name)]) if name else _no_hints)  #344 (line in Coconut source)
    return err  #344 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_relabel)  #343 (line in Coconut source)


@_coconut_tco  #347 (line in Coconut source)
def _combine(start: int, e1: ParseError, e2: ParseError) -> ParseError:  #347 (line in Coconut source)
    """
    Combines the errors of two alternatives that failed without consuming
    input. One that failed where they started wins over one that failed
    later (which only happens if it was wrapped in try_).
    """  #352 (line in Coconut source)
    _coconut_case_match_to_4 = (e1, e2)  #353 (line in Coconut source)
    _coconut_case_match_check_4 = False  # type: _coconut.bool  #354 (line in Coconut source)
    if TYPE_CHECKING:  #354 (line in Coconut source)
        _coconut_case_match_to_4_orig = _coconut_case_match_to_4  #354 (line in Coconut source)
        _coconut_match_set_name_o1 = _coconut_sentinel  #354 (line in Coconut source)
        _coconut_match_set_name_o2 = _coconut_sentinel  #354 (line in Coconut source)
        o1 = _coconut_sentinel  #354 (line in Coconut source)
        o2 = _coconut_sentinel  #354 (line in Coconut source)
    if ((_coconut.isinstance(_coconut_case_match_to_4, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_4, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_4, _coconut.abc.Sequence))) and (_coconut.len(_coconut_case_match_to_4) == 2):  #354 (line in Coconut source)
        _coconut_match_temp_37 = _coconut_case_match_to_4[0]  #354 (line in Coconut source)
        _coconut_match_temp_38 = _coconut_case_match_to_4[1]  #354 (line in Coconut source)
        if (_coconut.isinstance(_coconut_match_temp_37, TrivialError)) and (_coconut.isinstance(_coconut_match_temp_38, TrivialError)):  #354 (line in Coconut source)
            _coconut_match_temp_39 = _coconut_match_fields(_coconut_match_temp_37, TrivialError, 'TrivialError', 3)  #354 (line in Coconut source)
            _coconut_match_temp_40 = _coconut_match_fields(_coconut_match_temp_38, TrivialError, 'TrivialError', 3)  #354 (line in Coconut source)
            if (_coconut_match_temp_39 is not None) and (_coconut_match_temp_40 is not None):  #354 (line in Coconut source)
                _coconut_match_set_name_o1 = _coconut_match_temp_39[0]  #354 (line in Coconut source)
                _coconut_match_set_name_o2 = _coconut_match_temp_40[0]  #354 (line in Coconut source)
                _coconut_case_match_check_4 = True  #354 (line in Coconut source)
    if _coconut_case_match_check_4:  #354 (line in Coconut source)
        o1 = _coconut_match_set_name_o1  #354 (line in Coconut source)
        o2 = _coconut_match_set_name_o2  #354 (line in Coconut source)
    if _coconut_case_match_check_4 and not (o1 == start < o2):  #354 (line in Coconut source)
        _coconut_case_match_check_4 = False  #354 (line in Coconut source)
    if _coconut_case_match_check_4 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_case_match_to_4, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_4, _coconut.list)) and _coconut.isinstance(_coconut_case_match_to_4, _coconut.str_like_types)):  #354 (line in Coconut source)
        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case (TrivialError(o1, _, _), TrivialError(o2, _, _)) if o1 == start < o2:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #354 (line in Coconut source)
    if _coconut_case_match_check_4 is True:  #354 (line in Coconut source)
        if TYPE_CHECKING:  #354 (line in Coconut source)
            assert o1 == start < o2  #354 (line in Coconut source)
        return e1  #355 (line in Coconut source)
    if _coconut_case_match_check_4 is False:  #356 (line in Coconut source)
        if TYPE_CHECKING:  #356 (line in Coconut source)
            _coconut_case_match_to_4 = _coconut_case_match_to_4_orig  #356 (line in Coconut source)
            _coconut_match_set_name_o1 = _coconut_sentinel  #356 (line in Coconut source)
            _coconut_match_set_name_o2 = _coconut_sentinel  #356 (line in Coconut source)
            o1 = _coconut_sentinel  #356 (line in Coconut source)
            o2 = _coconut_sentinel  #356 (line in Coconut source)
        if ((_coconut.isinstance(_coconut_case_match_to_4, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_4, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_4, _coconut.abc.Sequence))) and (_coconut.len(_coconut_case_match_to_4) == 2):  #356 (line in Coconut source)
            _coconut_match_temp_41 = _coconut_case_match_to_4[0]  #356 (line in Coconut source)
            _coconut_match_temp_42 = _coconut_case_match_to_4[1]  #356 (line in Coconut source)
            if (_coconut.isinstance(_coconut_match_temp_41, TrivialError)) and (_coconut.isinstance(_coconut_match_temp_42, TrivialError)):  #356 (line in Coconut source)
                _coconut_match_temp_43 = _coconut_match_fields(_coconut_match_temp_41, TrivialError, 'TrivialError', 3)  #356 (line in Coconut source)
                _coconut_match_temp_44 = _coconut_match_fields(_coconut_match_temp_42, TrivialError, 'TrivialError', 3)  #356 (line in Coconut source)
                if (_coconut_match_temp_43 is not None) and (_coconut_match_temp_44 is not None):  #356 (line in Coconut source)
                    _coconut_match_set_name_o1 = _coconut_match_temp_43[0]  #356 (line in Coconut source)
                    _coconut_match_set_name_o2 = _coconut_match_temp_44[0]  #356 (line in Coconut source)
                    _coconut_case_match_check_4 = True  #356 (line in Coconut source)
        if _coconut_case_match_check_4:  #356 (line in Coconut source)
            o1 = _coconut_match_set_name_o1  #356 (line in Coconut source)
            o2 = _coconut_match_set_name_o2  #356 (line in Coconut source)
        if _coconut_case_match_check_4 and not (o2 == start < o1):  #356 (line in Coconut source)
            _coconut_case_match_check_4 = False  #356 (line in Coconut source)
        if _coconut_case_match_check_4 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_case_match_to_4, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_4, _coconut.list)) and _coconut.isinstance(_coconut_case_match_to_4, _coconut.str_like_types)):  #356 (line in Coconut source)
            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case (TrivialError(o1, _, _), TrivialError(o2, _, _)) if o2 == start < o1:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #356 (line in Coconut source)
        if _coconut_case_match_check_4 is True:  #356 (line in Coconut source)
            if TYPE_CHECKING:  #356 (line in Coconut source)
                assert o2 == start < o1  #356 (line in Coconut source)
            return e2  #357 (line in Coconut source)
    if _coconut_case_match_check_4 is False:  #358 (line in Coconut source)
        return _coconut_tail_call_of(mergeError)(e2, e1)  #359 (line in Coconut source)


# Running parsers:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_combine)  #347 (line in Coconut source)


_coconut_typevar_A_3 = _coconut.typing.TypeVar("_coconut_typevar_A_3", infer_variance=True)  #365 (line in Coconut source)

def runParser(p: Parsec[_coconut_typevar_A_3], name: str, inp: T.Any) -> Either[ParseErrorBundle, _coconut_typevar_A_3]:  #365 (line in Coconut source)
    """
    runParser :: Parsec e s a -> String -> s -> Either (ParseErrorBundle s e) a
    -- runs a parser on the input from the file (or whatever else) name
    """  #369 (line in Coconut source)
    return runParser_(p, initialState(name, inp))[1]  #370 (line in Coconut source)


#: parse :: Parsec e s a -> String -> s -> Either (ParseErrorBundle s e) a
if not TYPE_CHECKING: _coconut_lazy_annotate_def(runParser)  #365 (line in Coconut source)


parse = runParser  #374 (line in Coconut source)


_coconut_typevar_A_4 = _coconut.typing.TypeVar("_coconut_typevar_A_4", infer_variance=True)  #377 (line in Coconut source)

def runParser_(p: Parsec[_coconut_typevar_A_4], state: State) -> (_coconut.typing.Tuple[State, Either[ParseErrorBundle, _coconut_typevar_A_4]]):  #377 (line in Coconut source)
    """
    runParser' :: Parsec e s a -> State s e -> (State s e, Either (ParseErrorBundle s e) a)
    -- starts from any state, and also returns the final one
    """  #381 (line in Coconut source)
    _coconut_where_start_0 = _from_state(state)  #383 (line in Coconut source)
    _coconut_where_reply_0 = _parse(asParsec(p), 0, _coconut_where_start_0, ())  #384 (line in Coconut source)


    return (_state(_coconut_where_reply_0.state, _coconut_where_reply_0.index), _result(_coconut_where_reply_0, state.statePosState))  #382 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(runParser_)  #377 (line in Coconut source)


if TYPE_CHECKING:  #387 (line in Coconut source)
    @_coconut_tco  #387 (line in Coconut source)
    def _result(reply: _Reply, pst: PosState) -> Either[ParseErrorBundle, T.Any]:  #387 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #387 (line in Coconut source)
    def _coconut_case_def_exhaustiveness_check_0_0(reply: _Reply, pst: PosState) -> None:  #387 (line in Coconut source)
        if _coconut.isinstance(reply, _Failed) or _coconut.isinstance(reply, _Ok):  #387 (line in Coconut source)
            pass  #387 (line in Coconut source)
        else:  #387 (line in Coconut source)
            _coconut.match_must_be_total(reply)  #387 (line in Coconut source)

else:  #387 (line in Coconut source)
    @_coconut_tco  #387 (line in Coconut source)
    @_coconut_match_params('1 reply, pst', {"reply": '_Reply', "pst": 'PosState', "return": 'Either[ParseErrorBundle, T.Any]'})  #388 (line in Coconut source)
    def _result(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #387 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #387 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #387 (line in Coconut source)

        if TYPE_CHECKING:  #387 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #387 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #387 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #387 (line in Coconut source)
        if not _coconut_match_check_0:  #389 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #389 (line in Coconut source)
            if TYPE_CHECKING:  #389 (line in Coconut source)
                _coconut_match_set_name_err = _coconut_sentinel  #389 (line in Coconut source)
                _coconut_match_set_name_st = _coconut_sentinel  #389 (line in Coconut source)
                _coconut_match_set_name_pst = _coconut_sentinel  #389 (line in Coconut source)
                err = _coconut_sentinel  #389 (line in Coconut source)
                st = _coconut_sentinel  #389 (line in Coconut source)
                pst = _coconut_sentinel  #389 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("pst" in _coconut_match_kwargs)):  #389 (line in Coconut source)
                _coconut_match_temp_45 = _coconut_match_args[0]  #389 (line in Coconut source)
                _coconut_match_temp_46 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("pst")  #389 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_45, _Failed):  #389 (line in Coconut source)
                    _coconut_match_temp_47 = _coconut_match_temp_45 if _coconut_type(_coconut_match_temp_45) is _Failed and _coconut.len(_coconut_match_temp_45) == 4 else _coconut_match_data_fields(_coconut_match_temp_45, _Failed, '_Failed', 4)  #389 (line in Coconut source)
                    _coconut_match_set_name_pst = _coconut_match_temp_46  #389 (line in Coconut source)
                    if _coconut_match_temp_47 is not None:  #389 (line in Coconut source)
                        _coconut_match_set_name_err = _coconut_match_temp_47[0]  #389 (line in Coconut source)
                        _coconut_match_set_name_st = _coconut_match_temp_47[2]  #389 (line in Coconut source)
                        if not _coconut_match_kwargs:  #389 (line in Coconut source)
                            _coconut_match_check_0 = True  #389 (line in Coconut source)
            if _coconut_match_check_0:  #389 (line in Coconut source)
                err = _coconut_match_set_name_err  #389 (line in Coconut source)
                st = _coconut_match_set_name_st  #389 (line in Coconut source)
                pst = _coconut_match_set_name_pst  #389 (line in Coconut source)

                return _coconut_tail_call_of(Left)(_bundle([err,] + st.errors, pst))  #389 (line in Coconut source)

        if not _coconut_match_check_0:  #390 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #390 (line in Coconut source)
            if TYPE_CHECKING:  #390 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #390 (line in Coconut source)
                _coconut_match_set_name_st = _coconut_sentinel  #390 (line in Coconut source)
                _coconut_match_set_name_pst = _coconut_sentinel  #390 (line in Coconut source)
                st = _coconut_sentinel  #390 (line in Coconut source)
                pst = _coconut_sentinel  #390 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("pst" in _coconut_match_kwargs)):  #390 (line in Coconut source)
                _coconut_match_temp_48 = _coconut_match_args[0]  #390 (line in Coconut source)
                _coconut_match_temp_49 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("pst")  #390 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_48, _Ok):  #390 (line in Coconut source)
                    _coconut_match_temp_50 = _coconut_match_temp_48 if _coconut_type(_coconut_match_temp_48) is _Ok and _coconut.len(_coconut_match_temp_48) == 5 else _coconut_match_data_fields(_coconut_match_temp_48, _Ok, '_Ok', 5)  #390 (line in Coconut source)
                    _coconut_match_set_name_pst = _coconut_match_temp_49  #390 (line in Coconut source)
                    if _coconut_match_temp_50 is not None:  #390 (line in Coconut source)
                        _coconut_match_set_name_st = _coconut_match_temp_50[2]  #390 (line in Coconut source)
                        if not _coconut_match_kwargs:  #390 (line in Coconut source)
                            _coconut_match_check_0 = True  #390 (line in Coconut source)
            if _coconut_match_check_0:  #390 (line in Coconut source)
                st = _coconut_match_set_name_st  #390 (line in Coconut source)
                pst = _coconut_match_set_name_pst  #390 (line in Coconut source)
                if st.errors:  #390 (line in Coconut source)

                    return _coconut_tail_call_of(Left)(_bundle(st.errors, pst))  #390 (line in Coconut source)
                else:  #390 (line in Coconut source)
                    _coconut_match_check_0 = False  #390 (line in Coconut source)

        if not _coconut_match_check_0:  #391 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #391 (line in Coconut source)
            if TYPE_CHECKING:  #391 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #391 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  #391 (line in Coconut source)
                x = _coconut_sentinel  #391 (line in Coconut source)
            if _coconut_match_args_len == 2:  #391 (line in Coconut source)
                _coconut_match_temp_51 = _coconut_match_args[0]  #391 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_51, _Ok):  #391 (line in Coconut source)
                    _coconut_match_temp_52 = _coconut_match_temp_51 if _coconut_type(_coconut_match_temp_51) is _Ok and _coconut.len(_coconut_match_temp_51) == 5 else _coconut_match_data_fields(_coconut_match_temp_51, _Ok, '_Ok', 5)  #391 (line in Coconut source)
                    if _coconut_match_temp_52 is not None:  #391 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_52[0]  #391 (line in Coconut source)
                        if not _coconut_match_kwargs:  #391 (line in Coconut source)
                            _coconut_match_check_0 = True  #391 (line in Coconut source)
            if _coconut_match_check_0:  #391 (line in Coconut source)
                x = _coconut_match_set_name_x  #391 (line in Coconut source)

                return _coconut_tail_call_of(Right)(x)  #391 (line in Coconut source)



        if _coconut_match_check_0 is False:  #387 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _result:', _coconut_match_args)  #387 (line in Coconut source)




@_coconut_tco  #394 (line in Coconut source)
def _bundle(errors: T.List[ParseError], pst: PosState) -> ParseErrorBundle:  #394 (line in Coconut source)
    return _coconut_tail_call_of(ParseErrorBundle)(fromList(sorted(errors, key=errorOffset)), pst)  #395 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_bundle)  #394 (line in Coconut source)


_coconut_typevar_A_5 = _coconut.typing.TypeVar("_coconut_typevar_A_5", infer_variance=True)  #398 (line in Coconut source)

@_coconut_tco  #398 (line in Coconut source)
def parseMaybe(p: Parsec[_coconut_typevar_A_5], inp: T.Any) -> Maybe[_coconut_typevar_A_5]:  #398 (line in Coconut source)
    """
    parseMaybe :: Parsec e s a -> s -> Maybe a
    -- p has to parse all of the input
    """  #402 (line in Coconut source)
    _coconut_case_match_to_5 = parse(asParsec(p).__bind__(lambda x: eof.__fmap__(const(x))), "", inp)  #403 (line in Coconut source)
    _coconut_case_match_check_5 = False  # type: _coconut.bool  #404 (line in Coconut source)
    if TYPE_CHECKING:  #404 (line in Coconut source)
        _coconut_case_match_to_5_orig = _coconut_case_match_to_5  #404 (line in Coconut source)
        _coconut_match_set_name_x = _coconut_sentinel  #404 (line in Coconut source)
        x = _coconut_sentinel  #404 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_5, Right):  #404 (line in Coconut source)
        _coconut_match_temp_53 = _coconut_match_fields(_coconut_case_match_to_5, Right, 'Right', 1)  #404 (line in Coconut source)
        if _coconut_match_temp_53 is not None:  #404 (line in Coconut source)
            _coconut_match_set_name_x = _coconut_match_temp_53[0]  #404 (line in Coconut source)
            _coconut_case_match_check_5 = True  #404 (line in Coconut source)
    if _coconut_case_match_check_5:  #404 (line in Coconut source)
        x = _coconut_match_set_name_x  #404 (line in Coconut source)
    if _coconut_case_match_check_5 is True:  #404 (line in Coconut source)
        return _coconut_tail_call_of(Just)(x)  #404 (line in Coconut source)
    if _coconut_case_match_check_5 is False:  #405 (line in Coconut source)
        if TYPE_CHECKING:  #405 (line in Coconut source)
            _coconut_case_match_to_5 = _coconut_case_match_to_5_orig  #405 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_5, Left):  #405 (line in Coconut source)
            _coconut_match_temp_54 = _coconut_match_fields(_coconut_case_match_to_5, Left, 'Left', 1)  #405 (line in Coconut source)
            if _coconut_match_temp_54 is not None:  #405 (line in Coconut source)
                _coconut_case_match_check_5 = True  #405 (line in Coconut source)
        if _coconut_case_match_check_5 is True:  #405 (line in Coconut source)
            return nothing  #405 (line in Coconut source)


    if _coconut_case_match_check_5 is False:  #403 (line in Coconut source)
        if TYPE_CHECKING:  #403 (line in Coconut source)
            _coconut_case_match_to_5 = _coconut_case_match_to_5_orig  #403 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_5, Right) or _coconut.isinstance(_coconut_case_match_to_5, Left):  #403 (line in Coconut source)
                _coconut.match_already_handled()  #403 (line in Coconut source)
            else:  #403 (line in Coconut source)
                _coconut.match_must_be_total(_coconut_case_match_to_5)  #403 (line in Coconut source)
                _coconut.match_unhandled(_coconut_case_match_to_5)  #403 (line in Coconut source)

    raise _coconut_MatchError('return match parse(asParsec(p).__bind__(x => eof.__fmap__(const(x))), "", inp):', _coconut_case_match_to_5)  #403 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(parseMaybe)  #398 (line in Coconut source)


@_coconut_tco  #408 (line in Coconut source)
def parseTest(p: Parsec[T.Any], inp: T.Any) -> IO[Unit]:  #408 (line in Coconut source)
    """
    parseTest :: (ShowErrorComponent e, Show a, ...) => Parsec e s a -> s -> IO ()
    -- prints the result, or the error
    """  #412 (line in Coconut source)
    _coconut_case_match_to_6 = parse(p, "", inp)  #413 (line in Coconut source)
    _coconut_case_match_check_6 = False  # type: _coconut.bool  #414 (line in Coconut source)
    if TYPE_CHECKING:  #414 (line in Coconut source)
        _coconut_case_match_to_6_orig = _coconut_case_match_to_6  #414 (line in Coconut source)
        _coconut_match_set_name_x = _coconut_sentinel  #414 (line in Coconut source)
        x = _coconut_sentinel  #414 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_6, Right):  #414 (line in Coconut source)
        _coconut_match_temp_55 = _coconut_match_fields(_coconut_case_match_to_6, Right, 'Right', 1)  #414 (line in Coconut source)
        if _coconut_match_temp_55 is not None:  #414 (line in Coconut source)
            _coconut_match_set_name_x = _coconut_match_temp_55[0]  #414 (line in Coconut source)
            _coconut_case_match_check_6 = True  #414 (line in Coconut source)
    if _coconut_case_match_check_6:  #414 (line in Coconut source)
        x = _coconut_match_set_name_x  #414 (line in Coconut source)
    if _coconut_case_match_check_6 is True:  #414 (line in Coconut source)
        return _coconut_tail_call_of(putStrLn)(show(x))  #414 (line in Coconut source)
    if _coconut_case_match_check_6 is False:  #415 (line in Coconut source)
        if TYPE_CHECKING:  #415 (line in Coconut source)
            _coconut_case_match_to_6 = _coconut_case_match_to_6_orig  #415 (line in Coconut source)
            _coconut_match_set_name_bundle = _coconut_sentinel  #415 (line in Coconut source)
            bundle = _coconut_sentinel  #415 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_6, Left):  #415 (line in Coconut source)
            _coconut_match_temp_56 = _coconut_match_fields(_coconut_case_match_to_6, Left, 'Left', 1)  #415 (line in Coconut source)
            if _coconut_match_temp_56 is not None:  #415 (line in Coconut source)
                _coconut_match_set_name_bundle = _coconut_match_temp_56[0]  #415 (line in Coconut source)
                _coconut_case_match_check_6 = True  #415 (line in Coconut source)
        if _coconut_case_match_check_6:  #415 (line in Coconut source)
            bundle = _coconut_match_set_name_bundle  #415 (line in Coconut source)
        if _coconut_case_match_check_6 is True:  #415 (line in Coconut source)
            return _coconut_tail_call_of(putStr)(errorBundlePretty(bundle))  #415 (line in Coconut source)


# Failing:


    if _coconut_case_match_check_6 is False:  #413 (line in Coconut source)
        if TYPE_CHECKING:  #413 (line in Coconut source)
            _coconut_case_match_to_6 = _coconut_case_match_to_6_orig  #413 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_6, Right) or _coconut.isinstance(_coconut_case_match_to_6, Left):  #413 (line in Coconut source)
                _coconut.match_already_handled()  #413 (line in Coconut source)
            else:  #413 (line in Coconut source)
                _coconut.match_must_be_total(_coconut_case_match_to_6)  #413 (line in Coconut source)
                _coconut.match_unhandled(_coconut_case_match_to_6)  #413 (line in Coconut source)

    raise _coconut_MatchError('return match parse(p, "", inp):', _coconut_case_match_to_6)  #413 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(parseTest)  #408 (line in Coconut source)


def parseError(err: ParseError) -> Parsec[T.Any]:  #421 (line in Coconut source)
    """
    parseError :: MonadParsec e s m => ParseError s e -> m a
    -- fails with err
    """  #425 (line in Coconut source)
    return _Prim(lambda st, idx: _Failed(err, idx, st, False))  #426 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(parseError)  #421 (line in Coconut source)


def failure(unexpected: Maybe[ErrorItem], expected: _coconut.typing.Iterable[ErrorItem]) -> Parsec[T.Any]:  #429 (line in Coconut source)
    """
    failure :: MonadParsec e s m => Maybe (ErrorItem (Token s)) -> Set (ErrorItem (Token s)) -> m a
    """  #432 (line in Coconut source)
    return _Prim(lambda st, idx: _failed(st, idx, unexpected, frozenset(expected)))  #433 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(failure)  #429 (line in Coconut source)


def fancyFailure(errors: _coconut.typing.Iterable[ErrorFancy]) -> Parsec[T.Any]:  #436 (line in Coconut source)
    """
    fancyFailure :: MonadParsec e s m => Set (ErrorFancy e) -> m a
    """  #439 (line in Coconut source)
    return _Prim(lambda st, idx: _Failed(FancyError(idx + st.shift, frozenset(errors)), idx, st, False))  #440 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fancyFailure)  #436 (line in Coconut source)


@_coconut_tco  #443 (line in Coconut source)
def unexpected(item: ErrorItem) -> Parsec[T.Any]:  #443 (line in Coconut source)
    """
    unexpected :: MonadParsec e s m => ErrorItem (Token s) -> m a
    """  #446 (line in Coconut source)
    return _coconut_tail_call_of(failure)(Just(item), ())  #447 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(unexpected)  #443 (line in Coconut source)


@_coconut_tco  #450 (line in Coconut source)
def customFailure(error: T.Any) -> Parsec[T.Any]:  #450 (line in Coconut source)
    """
    customFailure :: MonadParsec e s m => e -> m a
    -- fails with any (hashable) data, which is shown with str, or with its
    --  __showErrorComponent__
    """  #455 (line in Coconut source)
    return _coconut_tail_call_of(fancyFailure)({ErrorCustom(error)})  #456 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(customFailure)  #450 (line in Coconut source)


_coconut_typevar_A_6 = _coconut.typing.TypeVar("_coconut_typevar_A_6", infer_variance=True)  #459 (line in Coconut source)

@_coconut_tco  #459 (line in Coconut source)
def region(func: _coconut.typing.Callable[[ParseError], ParseError], p: Parsec[_coconut_typevar_A_6]) -> Parsec[_coconut_typevar_A_6]:  #459 (line in Coconut source)
    """
    region :: MonadParsec e s m => (ParseError s e -> ParseError s e) -> m a -> m a
    -- changes all of the errors of p, the registered ones too
    """  #463 (line in Coconut source)
    return _coconut_tail_call_of(_errors.__bind__)(lambda before: _set_errors([]).__bind__(lambda _: observing(p).__bind__(  #464 (line in Coconut source)
        lambda result: _errors.__bind__(  #465 (line in Coconut source)
            lambda during: _set_errors(list(map(func, during)) + before).__bind__(lambda _: _region_result(func, result))))))  #466 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(region)  #459 (line in Coconut source)


if TYPE_CHECKING:  #471 (line in Coconut source)
    @_coconut_tco  #471 (line in Coconut source)
    def _region_result(func: _coconut.typing.Callable[[ParseError], ParseError], result: Either[ParseError, T.Any]) -> Parsec[T.Any]:  #471 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #471 (line in Coconut source)
    def _coconut_case_def_exhaustiveness_check_0_1(func: _coconut.typing.Callable[[ParseError], ParseError], result: Either[ParseError, T.Any]) -> None:  #471 (line in Coconut source)
        if _coconut.isinstance(result, Left) or _coconut.isinstance(result, Right):  #471 (line in Coconut source)
            pass  #471 (line in Coconut source)
        else:  #471 (line in Coconut source)
            _coconut.match_must_be_total(result)  #471 (line in Coconut source)

else:  #471 (line in Coconut source)
    @_coconut_tco  #471 (line in Coconut source)
    @_coconut_match_params('2 func, result', {"func": '_coconut.typing.Callable[[ParseError], ParseError]', "result": 'Either[ParseError, T.Any]', "return": 'Parsec[T.Any]'})  #472 (line in Coconut source)
    def _region_result(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #471 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #471 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #471 (line in Coconut source)

        if TYPE_CHECKING:  #471 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #471 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #471 (line in Coconut source)
        if not _coconut_match_check_1:  #473 (line in Coconut source)
            if TYPE_CHECKING:  #473 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_sentinel  #473 (line in Coconut source)
                _coconut_match_set_name_err = _coconut_sentinel  #473 (line in Coconut source)
                func = _coconut_sentinel  #473 (line in Coconut source)
                err = _coconut_sentinel  #473 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("func" not in _coconut_match_kwargs):  #473 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_match_args[0]  #473 (line in Coconut source)
                _coconut_match_temp_57 = _coconut_match_args[1]  #473 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_57, Left):  #473 (line in Coconut source)
                    _coconut_match_temp_58 = _coconut_match_fields(_coconut_match_temp_57, Left, 'Left', 1)  #473 (line in Coconut source)
                    if _coconut_match_temp_58 is not None:  #473 (line in Coconut source)
                        _coconut_match_set_name_err = _coconut_match_temp_58[0]  #473 (line in Coconut source)
                        if not _coconut_match_kwargs:  #473 (line in Coconut source)
                            _coconut_match_check_1 = True  #473 (line in Coconut source)
            if _coconut_match_check_1:  #473 (line in Coconut source)
                func = _coconut_match_set_name_func  #473 (line in Coconut source)
                err = _coconut_match_set_name_err  #473 (line in Coconut source)

                return _coconut_tail_call_of(parseError)(func(err))  #473 (line in Coconut source)

        if not _coconut_match_check_1:  #474 (line in Coconut source)
            if TYPE_CHECKING:  #474 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #474 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  #474 (line in Coconut source)
                x = _coconut_sentinel  #474 (line in Coconut source)
            if _coconut_match_args_len == 2:  #474 (line in Coconut source)
                _coconut_match_temp_59 = _coconut_match_args[1]  #474 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_59, Right):  #474 (line in Coconut source)
                    _coconut_match_temp_60 = _coconut_match_fields(_coconut_match_temp_59, Right, 'Right', 1)  #474 (line in Coconut source)
                    if _coconut_match_temp_60 is not None:  #474 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_60[0]  #474 (line in Coconut source)
                        if not _coconut_match_kwargs:  #474 (line in Coconut source)
                            _coconut_match_check_1 = True  #474 (line in Coconut source)
            if _coconut_match_check_1:  #474 (line in Coconut source)
                x = _coconut_match_set_name_x  #474 (line in Coconut source)

                return _Pure(x)  #474 (line in Coconut source)



        if _coconut_match_check_1 is False:  #471 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _region_result:', _coconut_match_args)  #471 (line in Coconut source)




@_coconut_tco  #477 (line in Coconut source)
def registerParseError(err: ParseError) -> Parsec[Unit]:  #477 (line in Coconut source)
    """
    registerParseError :: MonadParsec e s m => ParseError s e -> m ()
    -- records an error and goes on parsing: the parse fails at its end, with
    --  all of the recorded errors
    """  #482 (line in Coconut source)
    return _coconut_tail_call_of(_errors.__bind__)(lambda errors: _set_errors([err,] + errors))  #483 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(registerParseError)  #477 (line in Coconut source)


@_coconut_tco  #486 (line in Coconut source)
def registerFailure(unexpected: Maybe[ErrorItem], expected: _coconut.typing.Iterable[ErrorItem]) -> Parsec[Unit]:  #486 (line in Coconut source)
    """
    registerFailure :: MonadParsec e s m => Maybe (ErrorItem (Token s)) -> Set (ErrorItem (Token s)) -> m ()
    """  #489 (line in Coconut source)
    return _coconut_tail_call_of(getOffset.__bind__)(lambda offset: registerParseError(TrivialError(offset, unexpected, frozenset(expected))))  #490 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(registerFailure)  #486 (line in Coconut source)


@_coconut_tco  #493 (line in Coconut source)
def registerFancyFailure(errors: _coconut.typing.Iterable[ErrorFancy]) -> Parsec[Unit]:  #493 (line in Coconut source)
    """
    registerFancyFailure :: MonadParsec e s m => Set (ErrorFancy e) -> m ()
    """  #496 (line in Coconut source)
    return _coconut_tail_call_of(getOffset.__bind__)(lambda offset: registerParseError(FancyError(offset, frozenset(errors))))  #497 (line in Coconut source)


# Changing how a parser behaves:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(registerFancyFailure)  #493 (line in Coconut source)


_coconut_typevar_A_7 = _coconut.typing.TypeVar("_coconut_typevar_A_7", infer_variance=True)  #503 (line in Coconut source)

def label(name: str, p: Parsec[_coconut_typevar_A_7]) -> Parsec[_coconut_typevar_A_7]:  #503 (line in Coconut source)
    """
    label :: MonadParsec e s m => String -> m a -> m a
    -- if p fails without consuming input, it says that it expected name
    """  #507 (line in Coconut source)
    return _Label(asParsec(p), name)  #508 (line in Coconut source)




if not TYPE_CHECKING: _coconut_lazy_annotate_def(label)  #503 (line in Coconut source)


@_coconut_tco  #514 (line in Coconut source)
def _coconut_op_U3c_U3f_U3e(p: Parsec[T.Any], name: str) -> Parsec[T.Any]:  #514 (line in Coconut source)
    """
    (<?>) :: MonadParsec e s m => m a -> String -> m a
    """  #517 (line in Coconut source)
    return _coconut_tail_call_of(label)(name, p)  #518 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_op_U3c_U3f_U3e)  #514 (line in Coconut source)


_coconut_typevar_A_8 = _coconut.typing.TypeVar("_coconut_typevar_A_8", infer_variance=True)  #521 (line in Coconut source)

@_coconut_tco  #521 (line in Coconut source)
def hidden(p: Parsec[_coconut_typevar_A_8]) -> Parsec[_coconut_typevar_A_8]:  #521 (line in Coconut source)
    """
    hidden :: MonadParsec e s m => m a -> m a
    -- leaves p out of what errors say was expected
    """  #525 (line in Coconut source)
    return _coconut_tail_call_of(label)("", p)  #526 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(hidden)  #521 (line in Coconut source)


_coconut_typevar_A_9 = _coconut.typing.TypeVar("_coconut_typevar_A_9", infer_variance=True)  #529 (line in Coconut source)

def try_(p: Parsec[_coconut_typevar_A_9]) -> Parsec[_coconut_typevar_A_9]:  #529 (line in Coconut source)
    """
    try :: MonadParsec e s m => m a -> m a
    -- p, but if p fails after consuming input, as if it hadn't consumed any
    """  #533 (line in Coconut source)
    return _Try(asParsec(p))  #534 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(try_)  #529 (line in Coconut source)


_coconut_typevar_A_10 = _coconut.typing.TypeVar("_coconut_typevar_A_10", infer_variance=True)  #537 (line in Coconut source)

def lookAhead(p: Parsec[_coconut_typevar_A_10]) -> Parsec[_coconut_typevar_A_10]:  #537 (line in Coconut source)
    """
    lookAhead :: MonadParsec e s m => m a -> m a
    -- p's result, without consuming input (if p fails after consuming
    --  input, lookAhead does too)
    """  #542 (line in Coconut source)
    return _LookAhead(asParsec(p))  #543 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(lookAhead)  #537 (line in Coconut source)


def notFollowedBy(p: Parsec[T.Any]) -> Parsec[Unit]:  #546 (line in Coconut source)
    """
    notFollowedBy :: MonadParsec e s m => m a -> m ()
    -- succeeds only if p fails, and never consumes input
    """  #550 (line in Coconut source)
    return _NotFollowedBy(asParsec(p))  #551 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(notFollowedBy)  #546 (line in Coconut source)


_coconut_typevar_A_11 = _coconut.typing.TypeVar("_coconut_typevar_A_11", infer_variance=True)  #554 (line in Coconut source)
_coconut_typevar_B_3 = _coconut.typing.TypeVar("_coconut_typevar_B_3", infer_variance=True)  #554 (line in Coconut source)

def withRecovery(handler: _coconut.typing.Callable[[ParseError], Parsec[_coconut_typevar_B_3]], p: Parsec[_coconut_typevar_A_11]) -> Parsec[_coconut.typing.Union[_coconut_typevar_A_11, _coconut_typevar_B_3]]:  #554 (line in Coconut source)
    """
    withRecovery :: MonadParsec e s m => (ParseError s e -> m a) -> m a -> m a
    -- if p fails, goes on with handler from where it failed; to report
    --  several errors, handler can register the error and skip to a place
    --  where parsing makes sense again
    """  #560 (line in Coconut source)
    return _Recover(asParsec(p), handler)  #561 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(withRecovery)  #554 (line in Coconut source)


_coconut_typevar_A_12 = _coconut.typing.TypeVar("_coconut_typevar_A_12", infer_variance=True)  #564 (line in Coconut source)

def observing(p: Parsec[_coconut_typevar_A_12]) -> Parsec[Either[ParseError, _coconut_typevar_A_12]]:  #564 (line in Coconut source)
    """
    observing :: MonadParsec e s m => m a -> m (Either (ParseError s e) a)
    -- gives p's error as a Left, instead of failing (wherever p stopped)
    """  #568 (line in Coconut source)
    return _Observe(asParsec(p))  #569 (line in Coconut source)


# Primitive parsers:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(observing)  #564 (line in Coconut source)


@_coconut_tco  #575 (line in Coconut source)
def _chunk(inp: T.Any, start: int, end: int) -> T.Any:  #575 (line in Coconut source)
    """Some tokens, as they are in a Tokens (hashable)."""  #576 (line in Coconut source)
    _coconut_where_chunk_0 = inp[start:end]  #578 (line in Coconut source)


    if (isinstance)(_coconut_where_chunk_0, (str, bytes)):  #577 (line in Coconut source)
        return _coconut_where_chunk_0  #577 (line in Coconut source)
    return _coconut_tail_call_of(tuple)(_coconut_where_chunk_0)  #577 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_chunk)  #575 (line in Coconut source)


@_coconut_tco  #581 (line in Coconut source)
def _item_at(st: _St, idx: int) -> ErrorItem:  #581 (line in Coconut source)
    if idx < len(st.inp):  #582 (line in Coconut source)
        return _coconut_tail_call_of(Tokens)(_chunk(st.inp, idx, idx + 1))  #582 (line in Coconut source)
    return _coconut_tail_call_of(EndOfInput)()  #582 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_item_at)  #581 (line in Coconut source)


if TYPE_CHECKING:  #585 (line in Coconut source)
    @_coconut_tco  #585 (line in Coconut source)
    def _token_like(inp: T.Any, tok: T.Any) -> T.Any:  #585 (line in Coconut source)
        """A token as a chunk of the same type as the input."""  #585 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #585 (line in Coconut source)
else:  #585 (line in Coconut source)
    @_coconut_tco  #585 (line in Coconut source)
    @_coconut_match_params('1 inp, tok', {"inp": 'T.Any', "tok": 'T.Any', "return": 'T.Any'})  #586 (line in Coconut source)
    def _token_like(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #585 (line in Coconut source)
        """A token as a chunk of the same type as the input."""  #585 (line in Coconut source)

        _coconut_match_check_2 = False  # type: _coconut.bool  #585 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #585 (line in Coconut source)

        if TYPE_CHECKING:  #585 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #585 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #585 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #585 (line in Coconut source)
        if not _coconut_match_check_2:  #588 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #588 (line in Coconut source)
            if TYPE_CHECKING:  #588 (line in Coconut source)
                _coconut_match_set_name_tok = _coconut_sentinel  #588 (line in Coconut source)
                tok = _coconut_sentinel  #588 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("tok" in _coconut_match_kwargs)):  #588 (line in Coconut source)
                if (isinstance)(_coconut_match_args[0], str):  #588 (line in Coconut source)
                    _coconut_match_temp_61 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("tok")  #588 (line in Coconut source)
                    _coconut_match_set_name_tok = _coconut_match_temp_61  #588 (line in Coconut source)
                    if not _coconut_match_kwargs:  #588 (line in Coconut source)
                        _coconut_match_check_2 = True  #588 (line in Coconut source)
            if _coconut_match_check_2:  #588 (line in Coconut source)
                tok = _coconut_match_set_name_tok  #588 (line in Coconut source)

                return tok  #588 (line in Coconut source)

        if not _coconut_match_check_2:  #589 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #589 (line in Coconut source)
            if TYPE_CHECKING:  #589 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #589 (line in Coconut source)
                _coconut_match_set_name_tok = _coconut_sentinel  #589 (line in Coconut source)
                tok = _coconut_sentinel  #589 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("tok" in _coconut_match_kwargs)):  #589 (line in Coconut source)
                if (isinstance)(_coconut_match_args[0], bytes):  #589 (line in Coconut source)
                    _coconut_match_temp_62 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("tok")  #589 (line in Coconut source)
                    _coconut_match_set_name_tok = _coconut_match_temp_62  #589 (line in Coconut source)
                    if not _coconut_match_kwargs:  #589 (line in Coconut source)
                        _coconut_match_check_2 = True  #589 (line in Coconut source)
            if _coconut_match_check_2:  #589 (line in Coconut source)
                tok = _coconut_match_set_name_tok  #589 (line in Coconut source)

                if (isinstance)(tok, bytes):  #589 (line in Coconut source)
                    return tok  #589 (line in Coconut source)
                return _coconut_tail_call_of(bytes)([tok,])  #589 (line in Coconut source)

        if not _coconut_match_check_2:  #590 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #590 (line in Coconut source)
            if TYPE_CHECKING:  #590 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #590 (line in Coconut source)
                _coconut_match_set_name_tok = _coconut_sentinel  #590 (line in Coconut source)
                tok = _coconut_sentinel  #590 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("tok" in _coconut_match_kwargs)):  #590 (line in Coconut source)
                _coconut_match_temp_63 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("tok")  #590 (line in Coconut source)
                _coconut_match_set_name_tok = _coconut_match_temp_63  #590 (line in Coconut source)
                if not _coconut_match_kwargs:  #590 (line in Coconut source)
                    _coconut_match_check_2 = True  #590 (line in Coconut source)
            if _coconut_match_check_2:  #590 (line in Coconut source)
                tok = _coconut_match_set_name_tok  #590 (line in Coconut source)

                return (tok,)  #590 (line in Coconut source)


#: eof :: MonadParsec e s m => m ()
#: -- succeeds only at the end of the input

        if _coconut_match_check_2 is False:  #585 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _token_like:', _coconut_match_args)  #585 (line in Coconut source)




eof: Parsec[Unit] = _Prim(lambda st, idx: (  #595 (line in Coconut source)
    _Ok((), idx, st, _no_hints, False) if idx >= len(st.inp)  #596 (line in Coconut source)
    else _failed(st, idx, Just(_item_at(st, idx)), _coconut.frozenset([EndOfInput()]))))  #597 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #595 (line in Coconut source)


_coconut_typevar_A_13 = _coconut.typing.TypeVar("_coconut_typevar_A_13", infer_variance=True)  #601 (line in Coconut source)

def token(test: _coconut.typing.Callable[[T.Any], Maybe[_coconut_typevar_A_13]], expected: _coconut.typing.Iterable[ErrorItem]) -> Parsec[_coconut_typevar_A_13]:  #601 (line in Coconut source)
    """
    token :: MonadParsec e s m => (Token s -> Maybe a) -> Set (ErrorItem (Token s)) -> m a
    -- accepts one token, if test returns a Just for it
    """  #605 (line in Coconut source)
    return _Prim(_coconut_partial(_token, test, frozenset(expected)))  #606 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(token)  #601 (line in Coconut source)


@_coconut_tco  #609 (line in Coconut source)
def _token(test: _coconut.typing.Callable[[T.Any], Maybe[T.Any]], expected: _Hints, st: _St, idx: int) -> _Reply:  #609 (line in Coconut source)
    _coconut_case_match_to_7 = test(st.inp[idx]) if idx < len(st.inp) else nothing  #610 (line in Coconut source)
    _coconut_case_match_check_7 = False  # type: _coconut.bool  #611 (line in Coconut source)
    if TYPE_CHECKING:  #611 (line in Coconut source)
        _coconut_case_match_to_7_orig = _coconut_case_match_to_7  #611 (line in Coconut source)
        _coconut_match_set_name_x = _coconut_sentinel  #611 (line in Coconut source)
        x = _coconut_sentinel  #611 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_7, Just):  #611 (line in Coconut source)
        _coconut_match_temp_64 = _coconut_match_fields(_coconut_case_match_to_7, Just, 'Just', 1)  #611 (line in Coconut source)
        if _coconut_match_temp_64 is not None:  #611 (line in Coconut source)
            _coconut_match_set_name_x = _coconut_match_temp_64[0]  #611 (line in Coconut source)
            _coconut_case_match_check_7 = True  #611 (line in Coconut source)
    if _coconut_case_match_check_7:  #611 (line in Coconut source)
        x = _coconut_match_set_name_x  #611 (line in Coconut source)
    if _coconut_case_match_check_7 is True:  #611 (line in Coconut source)
        return _Ok(x, idx + 1, st, _no_hints, True)  #611 (line in Coconut source)
    if _coconut_case_match_check_7 is False:  #612 (line in Coconut source)
        if TYPE_CHECKING:  #612 (line in Coconut source)
            _coconut_case_match_to_7 = _coconut_case_match_to_7_orig  #612 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_7, Nothing):  #612 (line in Coconut source)
            _coconut_match_temp_65 = _coconut_match_fields(_coconut_case_match_to_7, Nothing, 'Nothing', 0)  #612 (line in Coconut source)
            if _coconut_match_temp_65 is not None:  #612 (line in Coconut source)
                _coconut_case_match_check_7 = True  #612 (line in Coconut source)
        if _coconut_case_match_check_7 is True:  #612 (line in Coconut source)
            return _coconut_tail_call_of(_failed)(st, idx, Just(_item_at(st, idx)), expected)  #612 (line in Coconut source)


    if _coconut_case_match_check_7 is False:  #610 (line in Coconut source)
        if TYPE_CHECKING:  #610 (line in Coconut source)
            _coconut_case_match_to_7 = _coconut_case_match_to_7_orig  #610 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_7, Just) or _coconut.isinstance(_coconut_case_match_to_7, Nothing):  #610 (line in Coconut source)
                _coconut.match_already_handled()  #610 (line in Coconut source)
            else:  #610 (line in Coconut source)
                _coconut.match_must_be_total(_coconut_case_match_to_7)  #610 (line in Coconut source)
                _coconut.match_unhandled(_coconut_case_match_to_7)  #610 (line in Coconut source)

    raise _coconut_MatchError('return match test(st.inp[idx]) if idx < len(st.inp) else nothing:', _coconut_case_match_to_7)  #610 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_token)  #609 (line in Coconut source)


def satisfy(pred: _coconut.typing.Callable[[T.Any], bool]) -> Parsec[T.Any]:  #615 (line in Coconut source)
    """
    satisfy :: MonadParsec e s m => (Token s -> Bool) -> m (Token s)
    """  #618 (line in Coconut source)
    return _Prim(lambda st, idx: (  #619 (line in Coconut source)
        _Ok(st.inp[idx], idx + 1, st, _no_hints, True) if idx < len(st.inp) and pred(st.inp[idx])  #620 (line in Coconut source)
        else _failed(st, idx, Just(_item_at(st, idx)), _no_hints)))  #621 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(satisfy)  #615 (line in Coconut source)


def single(tok: T.Any) -> Parsec[T.Any]:  #625 (line in Coconut source)
    """
    single :: MonadParsec e s m => Token s -> m (Token s)
    -- exactly the token tok
    """  #629 (line in Coconut source)
    return _Prim(lambda st, idx: (  #630 (line in Coconut source)
        _Ok(tok, idx + 1, st, _no_hints, True) if idx < len(st.inp) and st.inp[idx] == tok  #631 (line in Coconut source)
        else _failed(st, idx, Just(_item_at(st, idx)), _coconut.frozenset([Tokens(_token_like(st.inp, tok))]))))  #632 (line in Coconut source)


#: anySingle :: MonadParsec e s m => m (Token s)
if not TYPE_CHECKING: _coconut_lazy_annotate_def(single)  #625 (line in Coconut source)


anySingle: Parsec[T.Any] = satisfy(const(True))  #637 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #637 (line in Coconut source)


@_coconut_tco  #640 (line in Coconut source)
def anySingleBut(tok: T.Any) -> Parsec[T.Any]:  #640 (line in Coconut source)
    """
    anySingleBut :: MonadParsec e s m => Token s -> m (Token s)
    """  #643 (line in Coconut source)
    return _coconut_tail_call_of(satisfy)(((lambda _: _ != tok) if TYPE_CHECKING else _coconut_implicit_lambda(lambda _=None: _ != tok)))  #644 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(anySingleBut)  #640 (line in Coconut source)


@_coconut_tco  #647 (line in Coconut source)
def oneOf(toks: T.Any) -> Parsec[T.Any]:  #647 (line in Coconut source)
    """
    oneOf :: (Foldable f, MonadParsec e s m) => f (Token s) -> m (Token s)
    """  #650 (line in Coconut source)
    return _coconut_tail_call_of(satisfy)(((lambda _: _ in toks) if TYPE_CHECKING else _coconut_implicit_lambda(lambda _=None: _ in toks)))  #651 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(oneOf)  #647 (line in Coconut source)


@_coconut_tco  #654 (line in Coconut source)
def noneOf(toks: T.Any) -> Parsec[T.Any]:  #654 (line in Coconut source)
    """
    noneOf :: (Foldable f, MonadParsec e s m) => f (Token s) -> m (Token s)
    """  #657 (line in Coconut source)
    return _coconut_tail_call_of(satisfy)(((lambda _: _ not in toks) if TYPE_CHECKING else _coconut_implicit_lambda(lambda _=None: _ not in toks)))  #658 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(noneOf)  #654 (line in Coconut source)


def tokens(same: _coconut.typing.Callable[[T.Any, T.Any], bool], toks: T.Any) -> Parsec[T.Any]:  #661 (line in Coconut source)
    """
    tokens :: MonadParsec e s m => (Tokens s -> Tokens s -> Bool) -> Tokens s -> m (Tokens s)
    -- as many tokens as toks has, if same(toks, those tokens); it gives the
    --  ones in the input, and never consumes input if it fails
    """  #666 (line in Coconut source)
    return _Prim(_coconut_partial(_tokens, same, toks))  #667 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(tokens)  #661 (line in Coconut source)


@_coconut_tco  #670 (line in Coconut source)
def _tokens(same: _coconut.typing.Callable[[T.Any, T.Any], bool], toks: T.Any, st: _St, idx: int) -> _Reply:  #670 (line in Coconut source)
    _coconut_where_end_0 = idx + len(toks)  #680 (line in Coconut source)
    _coconut_where_found_0 = st.inp[idx:_coconut_where_end_0]  #681 (line in Coconut source)


    if len(_coconut_where_found_0) == len(toks) and same(toks, _coconut_where_found_0):  #672 (line in Coconut source)
        return _Ok(_coconut_where_found_0, _coconut_where_end_0, st, _no_hints, _coconut_where_end_0 > idx)  #672 (line in Coconut source)
    return _coconut_tail_call_of(_failed)(  #673 (line in Coconut source)
            st,  #674 (line in Coconut source)
            idx,  #675 (line in Coconut source)
            Just(Tokens(_chunk(st.inp, idx, _coconut_where_end_0)) if len(_coconut_where_found_0) else EndOfInput()),  #676 (line in Coconut source)
            _coconut.frozenset([Tokens(_chunk(toks, 0, len(toks)))]))  #677 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_tokens)  #670 (line in Coconut source)


@_coconut_tco  #684 (line in Coconut source)
def chunk(toks: T.Any) -> Parsec[T.Any]:  #684 (line in Coconut source)
    """
    chunk :: MonadParsec e s m => Tokens s -> m (Tokens s)
    -- exactly the tokens toks
    """  #688 (line in Coconut source)
    return _coconut_tail_call_of(tokens)((_coconut.operator.eq), toks)  #689 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(chunk)  #684 (line in Coconut source)


def takeWhileP(name: Maybe[str], pred: _coconut.typing.Callable[[T.Any], bool]) -> Parsec[T.Any]:  #692 (line in Coconut source)
    """
    takeWhileP :: MonadParsec e s m => Maybe String -> (Token s -> Bool) -> m (Tokens s)
    -- as many tokens as satisfy pred, in one chunk (which is much faster
    --  than many(satisfy(pred))); name is what errors call one of them
    """  #697 (line in Coconut source)
    _coconut_where_hints_0 = _named(name)  #701 (line in Coconut source)


    return _Prim(lambda st, idx: ((lambda end: (  #698 (line in Coconut source)
        _Ok(st.inp[idx:end], end, st, _coconut_where_hints_0, end >  #699 (line in Coconut source)
        idx))))(_span(pred, st.inp, idx)))  #698 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(takeWhileP)  #692 (line in Coconut source)


def takeWhile1P(name: Maybe[str], pred: _coconut.typing.Callable[[T.Any], bool]) -> Parsec[T.Any]:  #704 (line in Coconut source)
    """
    takeWhile1P :: MonadParsec e s m => Maybe String -> (Token s -> Bool) -> m (Tokens s)
    -- like takeWhileP, but fails if there aren't any
    """  #708 (line in Coconut source)
    _coconut_where_hints_1 = _named(name)  #713 (line in Coconut source)


    return _Prim(lambda st, idx: ((lambda end: (  #709 (line in Coconut source)
        _Ok(st.inp[idx:end], end, st, _coconut_where_hints_1, True) if end > idx  #710 (line in Coconut source)
        else _failed(st, idx, Just(_item_at(st, idx)), _coconut_where_hints_1))))(  #711 (line in Coconut source)
        _span(pred, st.inp, idx)))  #709 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(takeWhile1P)  #704 (line in Coconut source)


def takeP(name: Maybe[str], n: int) -> Parsec[T.Any]:  #716 (line in Coconut source)
    """
    takeP :: MonadParsec e s m => Maybe String -> Int -> m (Tokens s)
    -- exactly n tokens, whatever they are
    """  #720 (line in Coconut source)
    _coconut_where_size_0 = max(n, 0)  #725 (line in Coconut source)


    return _Prim(lambda st, idx: (  #721 (line in Coconut source)
        _Ok(st.inp[idx:idx + _coconut_where_size_0], idx + _coconut_where_size_0, st, _no_hints, _coconut_where_size_0 > 0) if idx + _coconut_where_size_0 <= len(st.inp)  #722 (line in Coconut source)
        else _Failed(TrivialError(len(st.inp) + st.shift, Just(EndOfInput()), _named(name)), idx, st, False)))  #723 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(takeP)  #716 (line in Coconut source)


if TYPE_CHECKING:  #728 (line in Coconut source)
    def _named(name: Maybe[str]) -> _Hints:  #728 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #728 (line in Coconut source)
else:  #728 (line in Coconut source)
    @_coconut_match_params('1 name', {"name": 'Maybe[str]', "return": '_Hints'})  #728 (line in Coconut source)
    def _named(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #728 (line in Coconut source)

        _coconut_match_check_3 = False  # type: _coconut.bool  #728 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #728 (line in Coconut source)

        if TYPE_CHECKING:  #728 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #728 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #728 (line in Coconut source)
        if not _coconut_match_check_3:  #730 (line in Coconut source)
            if TYPE_CHECKING:  #730 (line in Coconut source)
                _coconut_match_set_name_name = _coconut_sentinel  #730 (line in Coconut source)
                name = _coconut_sentinel  #730 (line in Coconut source)
            if _coconut_match_args_len == 1:  #730 (line in Coconut source)
                _coconut_match_temp_66 = _coconut_match_args[0]  #730 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_66, Just):  #730 (line in Coconut source)
                    _coconut_match_temp_67 = _coconut_match_fields(_coconut_match_temp_66, Just, 'Just', 1)  #730 (line in Coconut source)
                    if _coconut_match_temp_67 is not None:  #730 (line in Coconut source)
                        _coconut_match_set_name_name = _coconut_match_temp_67[0]  #730 (line in Coconut source)
                        if not _coconut_match_kwargs:  #730 (line in Coconut source)
                            _coconut_match_check_3 = True  #730 (line in Coconut source)
            if _coconut_match_check_3:  #730 (line in Coconut source)
                name = _coconut_match_set_name_name  #730 (line in Coconut source)
                if name:  #730 (line in Coconut source)

                    return _coconut.frozenset([Label(name)])  #730 (line in Coconut source)
                else:  #730 (line in Coconut source)
                    _coconut_match_check_3 = False  #730 (line in Coconut source)

        if not _coconut_match_check_3:  #731 (line in Coconut source)
            if TYPE_CHECKING:  #731 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #731 (line in Coconut source)
            if _coconut_match_args_len == 1:  #731 (line in Coconut source)
                if not _coconut_match_kwargs:  #731 (line in Coconut source)
                    _coconut_match_check_3 = True  #731 (line in Coconut source)
            if _coconut_match_check_3:  #731 (line in Coconut source)

                return _no_hints  #731 (line in Coconut source)


#: takeRest :: MonadParsec e s m => m (Tokens s)
#: -- the rest of the input

        if _coconut_match_check_3 is False:  #728 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _named:', _coconut_match_args)  #728 (line in Coconut source)




takeRest: Parsec[T.Any] = takeWhileP(nothing, const(True))  #736 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #736 (line in Coconut source)

#: atEnd :: MonadParsec e s m => m Bool
atEnd: Parsec[bool] = _Prim(lambda st, idx: _Ok(idx >= len(st.inp), idx, st, _no_hints, False))  #739 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #739 (line in Coconut source)


# The parser's state:


@_coconut_tco  #745 (line in Coconut source)
def _state(st: _St, idx: int) -> State:  #745 (line in Coconut source)
    return _coconut_tail_call_of(State)(st.inp[idx:], idx + st.shift, _pos_state(st.source), st.errors)  #746 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_state)  #745 (line in Coconut source)


def _from_state(state: State) -> _St:  #749 (line in Coconut source)
    return _St(state.stateInput, state.stateOffset, _source(state.statePosState), list(state.stateParseErrors))  #750 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_from_state)  #749 (line in Coconut source)


_coconut_typevar_A_14 = _coconut.typing.TypeVar("_coconut_typevar_A_14", infer_variance=True)  #753 (line in Coconut source)

def _query(func: _coconut.typing.Callable[[_St, int], _coconut_typevar_A_14]) -> Parsec[_coconut_typevar_A_14]:  #753 (line in Coconut source)
    return _Prim(lambda st, idx: _Ok(func(st, idx), idx, st, _no_hints, False))  #754 (line in Coconut source)


#: getParserState :: MonadParsec e s m => m (State s e)
if not TYPE_CHECKING: _coconut_lazy_annotate_def(_query)  #753 (line in Coconut source)


getParserState: Parsec[State] = _query(_state)  #758 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #758 (line in Coconut source)

#: getInput :: MonadParsec e s m => m s
#: -- the rest of the input
getInput: Parsec[T.Any] = _query(lambda st, idx: st.inp[idx:])  #762 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #762 (line in Coconut source)

#: getOffset :: MonadParsec e s m => m Int
#: -- how many tokens have been parsed (much faster than getSourcePos)
getOffset: Parsec[int] = _query(lambda st, idx: idx + st.shift)  #766 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #766 (line in Coconut source)

_errors: Parsec[T.List[ParseError]] = _query(lambda st, _: st.errors)  #768 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #768 (line in Coconut source)


def _set_errors(errors: T.List[ParseError]) -> Parsec[Unit]:  #771 (line in Coconut source)
    return _Prim(lambda st, idx: _Ok((), idx, st._replace(errors=errors), _no_hints, False))  #772 (line in Coconut source)


#: getSourcePos :: MonadParsec e s m => m SourcePos
#: -- the current line and column (which takes time to find)
if not TYPE_CHECKING: _coconut_lazy_annotate_def(_set_errors)  #771 (line in Coconut source)


getSourcePos: Parsec[SourcePos] = _Prim(lambda st, idx:  #777 (line in Coconut source)
    ((lambda source: _Ok(source.pos, idx, st._replace(source=source), _no_hints, False)))(  #778 (line in Coconut source)
    _move_to(idx + st.shift, st.source)))  #777 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #777 (line in Coconut source)


def updateParserState(func: _coconut.typing.Callable[[State], State]) -> Parsec[Unit]:  #782 (line in Coconut source)
    """
    updateParserState :: MonadParsec e s m => (State s e -> State s e) -> m ()
    """  #785 (line in Coconut source)
    return _Prim(lambda st, idx: _Ok((), 0, _from_state(func(_state(st, idx))), _no_hints, False))  #786 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(updateParserState)  #782 (line in Coconut source)


@_coconut_tco  #789 (line in Coconut source)
def setParserState(state: State) -> Parsec[Unit]:  #789 (line in Coconut source)
    """
    setParserState :: MonadParsec e s m => State s e -> m ()
    """  #792 (line in Coconut source)
    return _coconut_tail_call_of(updateParserState)(const(state))  #793 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(setParserState)  #789 (line in Coconut source)


def setInput(inp: T.Any) -> Parsec[Unit]:  #796 (line in Coconut source)
    """
    setInput :: MonadParsec e s m => s -> m ()
    -- goes on with inp in place of the rest of the input
    """  #800 (line in Coconut source)
    return _Prim(lambda st, idx: _Ok((), 0, st._replace(inp=inp, shift=idx + st.shift), _no_hints, False))  #801 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(setInput)  #796 (line in Coconut source)


def setOffset(offset: int) -> Parsec[Unit]:  #804 (line in Coconut source)
    """
    setOffset :: MonadParsec e s m => Int -> m ()
    """  #807 (line in Coconut source)
    return _Prim(lambda st, idx: _Ok((), idx, st._replace(shift=offset - idx), _no_hints, False))  #808 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(setOffset)  #804 (line in Coconut source)


_coconut_typevar_A_15 = _coconut.typing.TypeVar("_coconut_typevar_A_15", infer_variance=True)  #811 (line in Coconut source)

@_coconut_tco  #811 (line in Coconut source)
def match_(p: Parsec[_coconut_typevar_A_15]) -> Parsec[(_coconut.typing.Tuple[T.Any, _coconut_typevar_A_15])]:  #811 (line in Coconut source)
    """
    match :: MonadParsec e s m => m a -> m (Tokens s, a)
    -- p's result, along with the part of the input that it parsed
    """  #815 (line in Coconut source)
    if TYPE_CHECKING:  #816 (line in Coconut source)
        _coconut_lambda_0 = (  #817 (line in Coconut source)
            lambda _coconut_lambda_arg_0: ([((  #816 (line in Coconut source)
            asParsec(p).__bind__(lambda x: getOffset.__fmap__(lambda end: (inp[start:start + end - offset], x))))) for  #817 (line in Coconut source)
            [inp, start, offset] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #816 (line in Coconut source)
    else:  #816 (line in Coconut source)
        @_coconut_tco  #816 (line in Coconut source)
        @_coconut_match_params('1 _coconut_match_arg_0')  #816 (line in Coconut source)
        def _coconut_lambda_0(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #816 (line in Coconut source)
            _coconut_match_check_4 = False  #816 (line in Coconut source)
            if TYPE_CHECKING:  #816 (line in Coconut source)
                _coconut_match_set_name_inp = _coconut_sentinel  #816 (line in Coconut source)
                _coconut_match_set_name_start = _coconut_sentinel  #816 (line in Coconut source)
                _coconut_match_set_name_offset = _coconut_sentinel  #816 (line in Coconut source)
                inp = _coconut_sentinel  #816 (line in Coconut source)
                start = _coconut_sentinel  #816 (line in Coconut source)
                offset = _coconut_sentinel  #816 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #816 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #816 (line in Coconut source)
            if _coconut_match_args_len == 1:  #816 (line in Coconut source)
                _coconut_match_temp_68 = _coconut_match_args[0]  #816 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_68, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_68, _coconut.list) or _coconut.isinstance(_coconut_match_temp_68, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_68) == 3):  #816 (line in Coconut source)
                    _coconut_match_set_name_inp = _coconut_match_temp_68[0]  #816 (line in Coconut source)
                    _coconut_match_set_name_start = _coconut_match_temp_68[1]  #816 (line in Coconut source)
                    _coconut_match_set_name_offset = _coconut_match_temp_68[2]  #816 (line in Coconut source)
                    if not _coconut_match_kwargs:  #816 (line in Coconut source)
                        _coconut_match_check_4 = True  #816 (line in Coconut source)
            if _coconut_match_check_4:  #816 (line in Coconut source)
                inp = _coconut_match_set_name_inp  #816 (line in Coconut source)
                start = _coconut_match_set_name_start  #816 (line in Coconut source)
                offset = _coconut_match_set_name_offset  #816 (line in Coconut source)
            if _coconut_match_check_4 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_68, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_68, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_68, _coconut.str_like_types)):  #816 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'_query((st, idx) => (st.inp, idx, idx + st.shift)).__bind__(def ((inp, start, offset)) => (\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #816 (line in Coconut source)
            if _coconut_match_check_4 is False:  #816 (line in Coconut source)
                raise _coconut_FunctionMatchError('_query((st, idx) => (st.inp, idx, idx + st.shift)).__bind__(def ((inp, start, offset)) => (', _coconut_match_args)  #816 (line in Coconut source)
            return _coconut_tail_call_of(asParsec(p).__bind__)(lambda x: getOffset.__fmap__(lambda end: (inp[start:start + end - offset], x)))  #817 (line in Coconut source)

    return _coconut_tail_call_of(_query(lambda st, idx: (st.inp, idx, idx + st.shift)).__bind__)(((lambda _coconut_lambda_arg_0: ([((  #816 (line in Coconut source)
        asParsec(p).__bind__(lambda x: getOffset.__fmap__(lambda end: (inp[start:start + end - offset], x))))) for  #817 (line in Coconut source)
        [inp, start, offset] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_0))  #816 (line in Coconut source)


# Control.Monad.Combinators, with the types that they have for Parsec:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(match_)  #811 (line in Coconut source)


_coconut_typevar_A_16 = _coconut.typing.TypeVar("_coconut_typevar_A_16", infer_variance=True)  #824 (line in Coconut source)

def many(p: Parsec[_coconut_typevar_A_16]) -> Parsec[T.List[_coconut_typevar_A_16]]:  #824 (line in Coconut source)
    """
    many :: Parsec e s a -> Parsec e s [a]
    -- p zero or more times (p must consume input when it succeeds)
    """  #828 (line in Coconut source)
    return _Many(asParsec(p))  #829 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(many)  #824 (line in Coconut source)


_coconut_typevar_A_17 = _coconut.typing.TypeVar("_coconut_typevar_A_17", infer_variance=True)  #832 (line in Coconut source)

@_coconut_tco  #832 (line in Coconut source)
def some(p: Parsec[_coconut_typevar_A_17]) -> Parsec[T.List[_coconut_typevar_A_17]]:  #832 (line in Coconut source)
    """
    some :: Parsec e s a -> Parsec e s [a]
    -- p one or more times
    """  #836 (line in Coconut source)
    return _coconut_tail_call_of(asParsec(p).__bind__)(lambda x: many(p).__fmap__(lambda xs: [x,] + xs))  #837 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(some)  #832 (line in Coconut source)


_coconut_typevar_A_18 = _coconut.typing.TypeVar("_coconut_typevar_A_18", infer_variance=True)  #840 (line in Coconut source)

@_coconut_tco  #840 (line in Coconut source)
def optional(p: Parsec[_coconut_typevar_A_18]) -> Parsec[Maybe[_coconut_typevar_A_18]]:  #840 (line in Coconut source)
    """
    optional :: Parsec e s a -> Parsec e s (Maybe a)
    """  #843 (line in Coconut source)
    return _coconut_tail_call_of(_C.optional)(asParsec(p))  #844 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(optional)  #840 (line in Coconut source)


_coconut_typevar_A_19 = _coconut.typing.TypeVar("_coconut_typevar_A_19", infer_variance=True)  #847 (line in Coconut source)
_coconut_typevar_B_4 = _coconut.typing.TypeVar("_coconut_typevar_B_4", infer_variance=True)  #847 (line in Coconut source)

def option(x: _coconut_typevar_A_19, p: Parsec[_coconut_typevar_B_4]) -> Parsec[_coconut.typing.Union[_coconut_typevar_A_19, _coconut_typevar_B_4]]:  #847 (line in Coconut source)
    """
    option :: a -> Parsec e s a -> Parsec e s a
    -- p, or x if it fails without consuming input
    """  #851 (line in Coconut source)
    return _Alt(asParsec(p), _Pure(x))  #852 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(option)  #847 (line in Coconut source)


_coconut_typevar_A_20 = _coconut.typing.TypeVar("_coconut_typevar_A_20", infer_variance=True)  #855 (line in Coconut source)

@_coconut_tco  #855 (line in Coconut source)
def choice(ps: _coconut.typing.Iterable[Parsec[_coconut_typevar_A_20]]) -> Parsec[_coconut_typevar_A_20]:  #855 (line in Coconut source)
    """
    choice :: Foldable f => f (Parsec e s a) -> Parsec e s a
    """  #858 (line in Coconut source)
    return _coconut_tail_call_of(asParsec)(_C.choice(ps))  #859 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(choice)  #855 (line in Coconut source)


_coconut_typevar_A_21 = _coconut.typing.TypeVar("_coconut_typevar_A_21", infer_variance=True)  #862 (line in Coconut source)

@_coconut_tco  #862 (line in Coconut source)
def between(open: Parsec[T.Any], close: Parsec[T.Any], p: Parsec[_coconut_typevar_A_21]) -> Parsec[_coconut_typevar_A_21]:  #862 (line in Coconut source)
    """
    between :: Parsec e s open -> Parsec e s close -> Parsec e s a -> Parsec e s a
    """  #865 (line in Coconut source)
    return _coconut_tail_call_of(_C.between)(asParsec(open), asParsec(close), asParsec(p))  #866 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(between)  #862 (line in Coconut source)


_coconut_typevar_A_22 = _coconut.typing.TypeVar("_coconut_typevar_A_22", infer_variance=True)  #869 (line in Coconut source)
_coconut_typevar_B_5 = _coconut.typing.TypeVar("_coconut_typevar_B_5", infer_variance=True)  #869 (line in Coconut source)

@_coconut_tco  #869 (line in Coconut source)
def eitherP(p: Parsec[_coconut_typevar_A_22], q: Parsec[_coconut_typevar_B_5]) -> Parsec[Either[_coconut_typevar_A_22, _coconut_typevar_B_5]]:  #869 (line in Coconut source)
    """
    eitherP :: Parsec e s a -> Parsec e s b -> Parsec e s (Either a b)
    """  #872 (line in Coconut source)
    return _coconut_tail_call_of(_C.eitherP)(asParsec(p), asParsec(q))  #873 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(eitherP)  #869 (line in Coconut source)


_coconut_typevar_A_23 = _coconut.typing.TypeVar("_coconut_typevar_A_23", infer_variance=True)  #876 (line in Coconut source)

@_coconut_tco  #876 (line in Coconut source)
def count(n: int, p: Parsec[_coconut_typevar_A_23]) -> Parsec[T.List[_coconut_typevar_A_23]]:  #876 (line in Coconut source)
    """
    count :: Int -> Parsec e s a -> Parsec e s [a]
    -- p exactly n times
    """  #880 (line in Coconut source)
    return _coconut_tail_call_of(asParsec)(_C.count(n, asParsec(p)))  #881 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(count)  #876 (line in Coconut source)


_coconut_typevar_A_24 = _coconut.typing.TypeVar("_coconut_typevar_A_24", infer_variance=True)  #884 (line in Coconut source)

@_coconut_tco  #884 (line in Coconut source)
def count_(least: int, most: int, p: Parsec[_coconut_typevar_A_24]) -> Parsec[T.List[_coconut_typevar_A_24]]:  #884 (line in Coconut source)
    """
    count' :: Int -> Int -> Parsec e s a -> Parsec e s [a]
    -- p from least to most times
    """  #888 (line in Coconut source)
    return _coconut_tail_call_of(asParsec)(_C.count_(least, most, asParsec(p)))  #889 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(count_)  #884 (line in Coconut source)


_coconut_typevar_A_25 = _coconut.typing.TypeVar("_coconut_typevar_A_25", infer_variance=True)  #892 (line in Coconut source)

@_coconut_tco  #892 (line in Coconut source)
def sepBy(p: Parsec[_coconut_typevar_A_25], sep: Parsec[T.Any]) -> Parsec[T.List[_coconut_typevar_A_25]]:  #892 (line in Coconut source)
    """
    sepBy :: Parsec e s a -> Parsec e s sep -> Parsec e s [a]
    """  #895 (line in Coconut source)
    return _coconut_tail_call_of(_C.sepBy)(asParsec(p), asParsec(sep))  #896 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(sepBy)  #892 (line in Coconut source)


_coconut_typevar_A_26 = _coconut.typing.TypeVar("_coconut_typevar_A_26", infer_variance=True)  #899 (line in Coconut source)

@_coconut_tco  #899 (line in Coconut source)
def sepBy1(p: Parsec[_coconut_typevar_A_26], sep: Parsec[T.Any]) -> Parsec[T.List[_coconut_typevar_A_26]]:  #899 (line in Coconut source)
    """
    sepBy1 :: Parsec e s a -> Parsec e s sep -> Parsec e s [a]
    """  #902 (line in Coconut source)
    return _coconut_tail_call_of(_C.sepBy1)(asParsec(p), asParsec(sep))  #903 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(sepBy1)  #899 (line in Coconut source)


_coconut_typevar_A_27 = _coconut.typing.TypeVar("_coconut_typevar_A_27", infer_variance=True)  #906 (line in Coconut source)

@_coconut_tco  #906 (line in Coconut source)
def endBy(p: Parsec[_coconut_typevar_A_27], sep: Parsec[T.Any]) -> Parsec[T.List[_coconut_typevar_A_27]]:  #906 (line in Coconut source)
    """
    endBy :: Parsec e s a -> Parsec e s sep -> Parsec e s [a]
    """  #909 (line in Coconut source)
    return _coconut_tail_call_of(_C.endBy)(asParsec(p), asParsec(sep))  #910 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(endBy)  #906 (line in Coconut source)


_coconut_typevar_A_28 = _coconut.typing.TypeVar("_coconut_typevar_A_28", infer_variance=True)  #913 (line in Coconut source)

@_coconut_tco  #913 (line in Coconut source)
def endBy1(p: Parsec[_coconut_typevar_A_28], sep: Parsec[T.Any]) -> Parsec[T.List[_coconut_typevar_A_28]]:  #913 (line in Coconut source)
    """
    endBy1 :: Parsec e s a -> Parsec e s sep -> Parsec e s [a]
    """  #916 (line in Coconut source)
    return _coconut_tail_call_of(_C.endBy1)(asParsec(p), asParsec(sep))  #917 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(endBy1)  #913 (line in Coconut source)


_coconut_typevar_A_29 = _coconut.typing.TypeVar("_coconut_typevar_A_29", infer_variance=True)  #920 (line in Coconut source)

@_coconut_tco  #920 (line in Coconut source)
def sepEndBy(p: Parsec[_coconut_typevar_A_29], sep: Parsec[T.Any]) -> Parsec[T.List[_coconut_typevar_A_29]]:  #920 (line in Coconut source)
    """
    sepEndBy :: Parsec e s a -> Parsec e s sep -> Parsec e s [a]
    -- separated by sep, optionally ending with it
    """  #924 (line in Coconut source)
    return _coconut_tail_call_of(_C.sepEndBy)(asParsec(p), asParsec(sep))  #925 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(sepEndBy)  #920 (line in Coconut source)


_coconut_typevar_A_30 = _coconut.typing.TypeVar("_coconut_typevar_A_30", infer_variance=True)  #928 (line in Coconut source)

@_coconut_tco  #928 (line in Coconut source)
def sepEndBy1(p: Parsec[_coconut_typevar_A_30], sep: Parsec[T.Any]) -> Parsec[T.List[_coconut_typevar_A_30]]:  #928 (line in Coconut source)
    """
    sepEndBy1 :: Parsec e s a -> Parsec e s sep -> Parsec e s [a]
    """  #931 (line in Coconut source)
    return _coconut_tail_call_of(_C.sepEndBy1)(asParsec(p), asParsec(sep))  #932 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(sepEndBy1)  #928 (line in Coconut source)


_coconut_typevar_A_31 = _coconut.typing.TypeVar("_coconut_typevar_A_31", infer_variance=True)  #935 (line in Coconut source)

@_coconut_tco  #935 (line in Coconut source)
def manyTill(p: Parsec[_coconut_typevar_A_31], end: Parsec[T.Any]) -> Parsec[T.List[_coconut_typevar_A_31]]:  #935 (line in Coconut source)
    """
    manyTill :: Parsec e s a -> Parsec e s end -> Parsec e s [a]
    -- p until end succeeds
    """  #939 (line in Coconut source)
    return _coconut_tail_call_of(_C.manyTill)(asParsec(p), asParsec(end))  #940 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(manyTill)  #935 (line in Coconut source)


_coconut_typevar_A_32 = _coconut.typing.TypeVar("_coconut_typevar_A_32", infer_variance=True)  #943 (line in Coconut source)
_coconut_typevar_B_6 = _coconut.typing.TypeVar("_coconut_typevar_B_6", infer_variance=True)  #943 (line in Coconut source)

@_coconut_tco  #943 (line in Coconut source)
def manyTill_(p: Parsec[_coconut_typevar_A_32], end: Parsec[_coconut_typevar_B_6]) -> Parsec[(_coconut.typing.Tuple[T.List[_coconut_typevar_A_32], _coconut_typevar_B_6])]:  #943 (line in Coconut source)
    """
    manyTill_ :: Parsec e s a -> Parsec e s end -> Parsec e s ([a], end)
    """  #946 (line in Coconut source)
    return _coconut_tail_call_of(_C.manyTill_)(asParsec(p), asParsec(end))  #947 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(manyTill_)  #943 (line in Coconut source)


_coconut_typevar_A_33 = _coconut.typing.TypeVar("_coconut_typevar_A_33", infer_variance=True)  #950 (line in Coconut source)

@_coconut_tco  #950 (line in Coconut source)
def someTill(p: Parsec[_coconut_typevar_A_33], end: Parsec[T.Any]) -> Parsec[T.List[_coconut_typevar_A_33]]:  #950 (line in Coconut source)
    """
    someTill :: Parsec e s a -> Parsec e s end -> Parsec e s [a]
    """  #953 (line in Coconut source)
    return _coconut_tail_call_of(_C.someTill)(asParsec(p), asParsec(end))  #954 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(someTill)  #950 (line in Coconut source)


_coconut_typevar_A_34 = _coconut.typing.TypeVar("_coconut_typevar_A_34", infer_variance=True)  #957 (line in Coconut source)
_coconut_typevar_B_7 = _coconut.typing.TypeVar("_coconut_typevar_B_7", infer_variance=True)  #957 (line in Coconut source)

@_coconut_tco  #957 (line in Coconut source)
def someTill_(p: Parsec[_coconut_typevar_A_34], end: Parsec[_coconut_typevar_B_7]) -> Parsec[(_coconut.typing.Tuple[T.List[_coconut_typevar_A_34], _coconut_typevar_B_7])]:  #957 (line in Coconut source)
    """
    someTill_ :: Parsec e s a -> Parsec e s end -> Parsec e s ([a], end)
    """  #960 (line in Coconut source)
    return _coconut_tail_call_of(_C.someTill_)(asParsec(p), asParsec(end))  #961 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(someTill_)  #957 (line in Coconut source)


@_coconut_tco  #964 (line in Coconut source)
def skipMany(p: Parsec[T.Any]) -> Parsec[Unit]:  #964 (line in Coconut source)
    """
    skipMany :: Parsec e s a -> Parsec e s ()
    """  #967 (line in Coconut source)
    return _coconut_tail_call_of(_C.skipMany)(asParsec(p))  #968 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(skipMany)  #964 (line in Coconut source)


@_coconut_tco  #971 (line in Coconut source)
def skipSome(p: Parsec[T.Any]) -> Parsec[Unit]:  #971 (line in Coconut source)
    """
    skipSome :: Parsec e s a -> Parsec e s ()
    """  #974 (line in Coconut source)
    return _coconut_tail_call_of(_C.skipSome)(asParsec(p))  #975 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(skipSome)  #971 (line in Coconut source)


@_coconut_tco  #978 (line in Coconut source)
def skipCount(n: int, p: Parsec[T.Any]) -> Parsec[Unit]:  #978 (line in Coconut source)
    """
    skipCount :: Int -> Parsec e s a -> Parsec e s ()
    """  #981 (line in Coconut source)
    return _coconut_tail_call_of(asParsec)(_C.skipCount(n, asParsec(p)))  #982 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(skipCount)  #978 (line in Coconut source)


_coconut_typevar_B_8 = _coconut.typing.TypeVar("_coconut_typevar_B_8", infer_variance=True)  #985 (line in Coconut source)

@_coconut_tco  #985 (line in Coconut source)
def skipManyTill(p: Parsec[T.Any], end: Parsec[_coconut_typevar_B_8]) -> Parsec[_coconut_typevar_B_8]:  #985 (line in Coconut source)
    """
    skipManyTill :: Parsec e s a -> Parsec e s end -> Parsec e s end
    -- p until end succeeds, giving end's result
    """  #989 (line in Coconut source)
    return _coconut_tail_call_of(_C.skipManyTill)(asParsec(p), asParsec(end))  #990 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(skipManyTill)  #985 (line in Coconut source)


_coconut_typevar_B_9 = _coconut.typing.TypeVar("_coconut_typevar_B_9", infer_variance=True)  #993 (line in Coconut source)

@_coconut_tco  #993 (line in Coconut source)
def skipSomeTill(p: Parsec[T.Any], end: Parsec[_coconut_typevar_B_9]) -> Parsec[_coconut_typevar_B_9]:  #993 (line in Coconut source)
    """
    skipSomeTill :: Parsec e s a -> Parsec e s end -> Parsec e s end
    """  #996 (line in Coconut source)
    return _coconut_tail_call_of(_C.skipSomeTill)(asParsec(p), asParsec(end))  #997 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(skipSomeTill)  #993 (line in Coconut source)


__all__ = [  #1000 (line in Coconut source)
    "tokens",  #1001 (line in Coconut source)
    "Parsec",  #1002 (line in Coconut source)
    "asParsec",  #1003 (line in Coconut source)
    "lazy",  #1004 (line in Coconut source)
    "runParser",  #1005 (line in Coconut source)
    "parse",  #1006 (line in Coconut source)
    "runParser_",  #1007 (line in Coconut source)
    "parseMaybe",  #1008 (line in Coconut source)
    "parseTest",  #1009 (line in Coconut source)
    "parseError",  #1010 (line in Coconut source)
    "failure",  #1011 (line in Coconut source)
    "fancyFailure",  #1012 (line in Coconut source)
    "unexpected",  #1013 (line in Coconut source)
    "customFailure",  #1014 (line in Coconut source)
    "region",  #1015 (line in Coconut source)
    "registerParseError",  #1016 (line in Coconut source)
    "registerFailure",  #1017 (line in Coconut source)
    "registerFancyFailure",  #1018 (line in Coconut source)
    "label",  #1019 (line in Coconut source)
    "hidden",  #1020 (line in Coconut source)
    "try_",  #1021 (line in Coconut source)
    "lookAhead",  #1022 (line in Coconut source)
    "notFollowedBy",  #1023 (line in Coconut source)
    "withRecovery",  #1024 (line in Coconut source)
    "observing",  #1025 (line in Coconut source)
    "eof",  #1026 (line in Coconut source)
    "token",  #1027 (line in Coconut source)
    "satisfy",  #1028 (line in Coconut source)
    "single",  #1029 (line in Coconut source)
    "anySingle",  #1030 (line in Coconut source)
    "anySingleBut",  #1031 (line in Coconut source)
    "oneOf",  #1032 (line in Coconut source)
    "noneOf",  #1033 (line in Coconut source)
    "chunk",  #1034 (line in Coconut source)
    "takeWhileP",  #1035 (line in Coconut source)
    "takeWhile1P",  #1036 (line in Coconut source)
    "takeP",  #1037 (line in Coconut source)
    "takeRest",  #1038 (line in Coconut source)
    "atEnd",  #1039 (line in Coconut source)
    "getParserState",  #1040 (line in Coconut source)
    "getInput",  #1041 (line in Coconut source)
    "getOffset",  #1042 (line in Coconut source)
    "getSourcePos",  #1043 (line in Coconut source)
    "updateParserState",  #1044 (line in Coconut source)
    "setParserState",  #1045 (line in Coconut source)
    "setInput",  #1046 (line in Coconut source)
    "setOffset",  #1047 (line in Coconut source)
    "match_",  #1048 (line in Coconut source)
    "many",  #1049 (line in Coconut source)
    "some",  #1050 (line in Coconut source)
    "optional",  #1051 (line in Coconut source)
    "option",  #1052 (line in Coconut source)
    "choice",  #1053 (line in Coconut source)
    "between",  #1054 (line in Coconut source)
    "eitherP",  #1055 (line in Coconut source)
    "count",  #1056 (line in Coconut source)
    "count_",  #1057 (line in Coconut source)
    "sepBy",  #1058 (line in Coconut source)
    "sepBy1",  #1059 (line in Coconut source)
    "endBy",  #1060 (line in Coconut source)
    "endBy1",  #1061 (line in Coconut source)
    "sepEndBy",  #1062 (line in Coconut source)
    "sepEndBy1",  #1063 (line in Coconut source)
    "manyTill",  #1064 (line in Coconut source)
    "manyTill_",  #1065 (line in Coconut source)
    "someTill",  #1066 (line in Coconut source)
    "someTill_",  #1067 (line in Coconut source)
    "skipMany",  #1068 (line in Coconut source)
    "skipSome",  #1069 (line in Coconut source)
    "skipCount",  #1070 (line in Coconut source)
    "skipManyTill",  #1071 (line in Coconut source)
    "skipSomeTill", "_coconut_op_U3c_U3f_U3e"]  #1072 (line in Coconut source)

__all__.extend(_Pos.__all__)  # NOQA (re-exported; pyright reads this form)  #1076 (line in Coconut source)
__all__.extend(_State_.__all__)  # NOQA  #1077 (line in Coconut source)
__all__.extend(_Stream.__all__)  # NOQA  #1078 (line in Coconut source)
__all__.extend(_Error_.__all__)  # NOQA  #1079 (line in Coconut source)
