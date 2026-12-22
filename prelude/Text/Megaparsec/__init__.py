#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x12ce60d7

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
over the parser instead. As with Haskell's MonadParsec, parsers can be used
in its blocks without lift, and the combinators work on its actions:

    @do
    async def item() -> StateT[int, Parsec, int]:
        n = await L.decimal
        await modify((.+n))
        return pure(n)

    runStateT(sepBy(item(), char(",")), 0)  # a Parsec of the items and their sum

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



if TYPE_CHECKING:  #59 (line in Coconut source)
    import typing as T  #59 (line in Coconut source)
else:  #59 (line in Coconut source)
    try:  #59 (line in Coconut source)
        T = _coconut.typing  #59 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #59 (line in Coconut source)
        raise _coconut.ImportError(_coconut.str(_coconut_imp_err))  #59 (line in Coconut source)

from prelude.base.classes import Monadic  #61 (line in Coconut source)
from prelude.base.classes import asTypeOf  #61 (line in Coconut source)
from prelude.base.classes import bind  #61 (line in Coconut source)
from prelude.base.foldable import _pushed  #62 (line in Coconut source)
from prelude.base.io import IO  #63 (line in Coconut source)
from prelude.base.io import putStr  #63 (line in Coconut source)
from prelude.base.io import putStrLn  #63 (line in Coconut source)
from prelude.base.parsers import Liftable  #64 (line in Coconut source)
from prelude.base.parsers import is_simple  #64 (line in Coconut source)
from prelude.base.parsers import lift_whole  #64 (line in Coconut source)
from prelude.base.parsers import over_discarding  #64 (line in Coconut source)
from prelude.base.parsers import over_looking  #64 (line in Coconut source)
from prelude.base.parsers import over_observing  #64 (line in Coconut source)
from prelude.base.parsers import over_recovery  #64 (line in Coconut source)
from prelude.base.parsers import over_stack  #64 (line in Coconut source)
from prelude.base.show import show  #67 (line in Coconut source)
from prelude.base.types import Maybe  #68 (line in Coconut source)
from prelude.base.types import Unit  #68 (line in Coconut source)
from prelude.base.types import Just  #68 (line in Coconut source)
from prelude.base.types import Nothing  #68 (line in Coconut source)
from prelude.base.types import nothing  #68 (line in Coconut source)
from prelude.base.types import Left  #68 (line in Coconut source)
from prelude.base.types import Right  #68 (line in Coconut source)
from prelude.base.types import Either  #68 (line in Coconut source)
import prelude.Control.Applicative as _A  #69 (line in Coconut source)
from prelude.Control.Monad.Trans.Control import control  #70 (line in Coconut source)
import prelude.Control.Monad.Combinators as _C  #71 (line in Coconut source)
from prelude.Data.List.NonEmpty import fromList  #72 (line in Coconut source)
# (before the names that they define, since State is also a type)
import prelude.Text.Megaparsec.Pos as _Pos  #74 (line in Coconut source)
import prelude.Text.Megaparsec.State as _State_  #75 (line in Coconut source)
import prelude.Text.Megaparsec.Stream as _Stream  #76 (line in Coconut source)
import prelude.Text.Megaparsec.Error as _Error_  #77 (line in Coconut source)
from prelude.Text.Megaparsec.Pos import *  # NOQA (re-exported)  #78 (line in Coconut source)
from prelude.Text.Megaparsec.State import *  # NOQA (re-exported)  #79 (line in Coconut source)
from prelude.Text.Megaparsec.Stream import *  # NOQA (re-exported)  #80 (line in Coconut source)
from prelude.Text.Megaparsec.Stream import _Source  #81 (line in Coconut source)
from prelude.Text.Megaparsec.Stream import _source  #81 (line in Coconut source)
from prelude.Text.Megaparsec.Stream import _pos_state  #81 (line in Coconut source)
from prelude.Text.Megaparsec.Stream import _move_to  #81 (line in Coconut source)
from prelude.Text.Megaparsec.Stream import _span  #81 (line in Coconut source)
from prelude.Text.Megaparsec.Error import *  # NOQA (re-exported)  #82 (line in Coconut source)


# Parsers. Inside of the interpreter, the state is an index into the input
# and a _St: the token at index i is at the offset i + shift, so parsers move
# through the input without copying the rest of it. Hints are what would
# also have been accepted at the current position (such as another digit
# after a number), which the next parser adds to its error if it fails there.

if TYPE_CHECKING:  #91 (line in Coconut source)
    _Hints: _coconut.typing.TypeAlias = 'T.FrozenSet[ErrorItem]'  #91 (line in Coconut source)
else:  #91 (line in Coconut source)
    _Hints = _coconut_type_alias('_Hints', 'T.FrozenSet[ErrorItem]', _coconut.globals())  #91 (line in Coconut source)


_no_hints: _Hints = _coconut.frozenset()  #93 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #93 (line in Coconut source)


class _St(_coconut.typing.NamedTuple("_St", [("inp", 'T.Any'), ("shift", 'int'), ("source", '_Source'), ("errors", 'T.Any')])):  #96 (line in Coconut source)
    __slots__ = ()  #96 (line in Coconut source)
    _coconut_is_data = True  #96 (line in Coconut source)
    __match_args__ = ('inp', 'shift', 'source', 'errors')  #96 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #96 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #96 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #96 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #96 (line in Coconut source)
    def __eq__(self, other):  #96 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #96 (line in Coconut source)
    def __hash__(self):  #96 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #96 (line in Coconut source)
    if not TYPE_CHECKING:  #96 (line in Coconut source)
        inp: T.Any  #96 (line in Coconut source)
        shift: int  #96 (line in Coconut source)
        source: _Source  #96 (line in Coconut source)
        errors: T.Any  #96 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #96 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #96 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #96 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #96 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #96 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (inp, shift, source, errors,) = _coconut.data_field_getters(4)  #96 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #96 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('inp', 'shift', 'source', 'errors'))  #96 (line in Coconut source)


class _coconut_union__Reply(_coconut.union_base):  #99 (line in Coconut source)
    __slots__ = ()  #99 (line in Coconut source)
    if TYPE_CHECKING:  #99 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[_Ok], _coconut.typing.Type[_Failed]], ...]]'  #99 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union__Reply]]'  #99 (line in Coconut source)
    else:  #99 (line in Coconut source)
        _coconut_union_variants = ('_Ok', '_Failed')  #99 (line in Coconut source)
_coconut.class_named(_coconut_py_str('_Reply'))(_coconut_union__Reply)  #99 (line in Coconut source)
class _Ok(_coconut_union__Reply, _coconut.typing.NamedTuple("_Ok", [("value", 'T.Any'), ("index", 'int'), ("state", '_St'), ("hints", '_Hints'), ("consumed", 'bool')]), _coconut.union_variant):  #100 (line in Coconut source)
    __slots__ = ()  #100 (line in Coconut source)
    _coconut_is_data = True  #100 (line in Coconut source)
    __match_args__ = ('value', 'index', 'state', 'hints', 'consumed')  #100 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #100 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #100 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #100 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #100 (line in Coconut source)
    def __eq__(self, other):  #100 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #100 (line in Coconut source)
    def __hash__(self):  #100 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #100 (line in Coconut source)
    if not TYPE_CHECKING:  #100 (line in Coconut source)
        value: T.Any  #100 (line in Coconut source)
        index: int  #100 (line in Coconut source)
        state: _St  #100 (line in Coconut source)
        hints: _Hints  #100 (line in Coconut source)
        consumed: bool  #100 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #100 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #100 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #100 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #100 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #100 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (value, index, state, hints, consumed,) = _coconut.data_field_getters(5)  #100 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #100 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('value', 'index', 'state', 'hints', 'consumed'))  #100 (line in Coconut source)
class _Failed(_coconut_union__Reply, _coconut.typing.NamedTuple("_Failed", [("err", 'ParseError'), ("index", 'int'), ("state", '_St'), ("consumed", 'bool')]), _coconut.union_variant):  #101 (line in Coconut source)
    __slots__ = ()  #101 (line in Coconut source)
    _coconut_is_data = True  #101 (line in Coconut source)
    __match_args__ = ('err', 'index', 'state', 'consumed')  #101 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #101 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #101 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #101 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #101 (line in Coconut source)
    def __eq__(self, other):  #101 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #101 (line in Coconut source)
    def __hash__(self):  #101 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #101 (line in Coconut source)
    if not TYPE_CHECKING:  #101 (line in Coconut source)
        err: ParseError  #101 (line in Coconut source)
        index: int  #101 (line in Coconut source)
        state: _St  #101 (line in Coconut source)
        consumed: bool  #101 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #101 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #101 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #101 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #101 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #101 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (err, index, state, consumed,) = _coconut.data_field_getters(4)  #101 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #101 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('err', 'index', 'state', 'consumed'))  #101 (line in Coconut source)


if TYPE_CHECKING:  #99 (line in Coconut source)
    _Reply = _Ok | _Failed  #99 (line in Coconut source)
else:  #99 (line in Coconut source)
    _coconut_union__Reply.__union_variants__ = (_Ok, _Failed)  #99 (line in Coconut source)
    _coconut_union__Reply.__union__ = _coconut_union__Reply  #99 (line in Coconut source)
    _Reply = _coconut_union__Reply  #99 (line in Coconut source)

_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #104 (line in Coconut source)
_coconut_typevar_B_0 = _coconut.typing.TypeVar("_coconut_typevar_B_0", infer_variance=True)  #134 (line in Coconut source)
_coconut_typevar_B_1 = _coconut.typing.TypeVar("_coconut_typevar_B_1", infer_variance=True)  #141 (line in Coconut source)
_coconut_typevar_B_2 = _coconut.typing.TypeVar("_coconut_typevar_B_2", infer_variance=True)  #144 (line in Coconut source)
class _coconut_union_Parsec(_coconut.union_base, Monadic[_coconut_typevar_A_0], Liftable, _coconut.typing.Generic[_coconut_typevar_A_0]):  #104 (line in Coconut source)
    """
    data Parsec e s a
    -- a parser; a Functor, Applicative, Monad, MonadFail, and Alternative
    """  #108 (line in Coconut source)
    __slots__ = ()  #104 (line in Coconut source)
    if TYPE_CHECKING:  #104 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Type[_coconut_union_Parsec[_coconut.typing.Any]], ...]]'  #104 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_Parsec[_coconut.typing.Any]]]'  #104 (line in Coconut source)
    else:  #104 (line in Coconut source)
        _coconut_union_variants = ('_Prim', '_Pure', '_Lazy', '_Bind', '_Alt', '_Many', '_Try', '_Label', '_LookAhead', '_NotFollowedBy', '_Recover', '_Observe', '_Watch')  #104 (line in Coconut source)

    @staticmethod  #125 (line in Coconut source)
    def __pure__(x: T.Any) -> Parsec:  #126 (line in Coconut source)
        return _Pure(x)  #126 (line in Coconut source)


    @staticmethod  #128 (line in Coconut source)
    @_coconut_tco  #129 (line in Coconut source)
    def __fail__(msg: str) -> Parsec:  #129 (line in Coconut source)
        return _coconut_tail_call_of(fancyFailure)({ErrorFail(msg)})  #129 (line in Coconut source)


    @staticmethod  #131 (line in Coconut source)
    def __empty__() -> Parsec:  #132 (line in Coconut source)
        return _zero  #132 (line in Coconut source)


    def __fmap__(self: _coconut.typing.Union[_Prim[_coconut_typevar_A_0], _Pure[_coconut_typevar_A_0], _Lazy[_coconut_typevar_A_0], _Bind[_coconut_typevar_A_0], _Alt[_coconut_typevar_A_0], _Many[_coconut_typevar_A_0], _Try[_coconut_typevar_A_0], _Label[_coconut_typevar_A_0], _LookAhead[_coconut_typevar_A_0], _NotFollowedBy[_coconut_typevar_A_0], _Recover[_coconut_typevar_A_0], _Observe[_coconut_typevar_A_0], _Watch[_coconut_typevar_A_0]], func: _coconut.typing.Callable[[_coconut_typevar_A_0], _coconut_typevar_B_0]) -> Parsec[_coconut_typevar_B_0]:  # pyright: ignore[reportGeneralTypeIssues]  #134 (line in Coconut source)
        return _Bind(self, _coconut_base_compose(func, (_Pure, 0, False)), ())  #135 (line in Coconut source)


    def __ap__(self: _coconut.typing.Union[_Prim[_coconut_typevar_A_0], _Pure[_coconut_typevar_A_0], _Lazy[_coconut_typevar_A_0], _Bind[_coconut_typevar_A_0], _Alt[_coconut_typevar_A_0], _Many[_coconut_typevar_A_0], _Try[_coconut_typevar_A_0], _Label[_coconut_typevar_A_0], _LookAhead[_coconut_typevar_A_0], _NotFollowedBy[_coconut_typevar_A_0], _Recover[_coconut_typevar_A_0], _Observe[_coconut_typevar_A_0], _Watch[_coconut_typevar_A_0]], other: T.Any) -> Parsec:  # pyright: ignore[reportGeneralTypeIssues]  #137 (line in Coconut source)
        _coconut_where_p_0 = _parser(other)  #139 (line in Coconut source)

        return _Bind(self, lambda f: _coconut_where_p_0.__fmap__(f), (_coconut_where_p_0,))  #138 (line in Coconut source)


    def __bind__(self: _coconut.typing.Union[_Prim[_coconut_typevar_A_0], _Pure[_coconut_typevar_A_0], _Lazy[_coconut_typevar_A_0], _Bind[_coconut_typevar_A_0], _Alt[_coconut_typevar_A_0], _Many[_coconut_typevar_A_0], _Try[_coconut_typevar_A_0], _Label[_coconut_typevar_A_0], _LookAhead[_coconut_typevar_A_0], _NotFollowedBy[_coconut_typevar_A_0], _Recover[_coconut_typevar_A_0], _Observe[_coconut_typevar_A_0], _Watch[_coconut_typevar_A_0]], func: _coconut.typing.Callable[[_coconut_typevar_A_0], Parsec[_coconut_typevar_B_1]]) -> Parsec[_coconut_typevar_B_1]:  # pyright: ignore[reportGeneralTypeIssues]  #141 (line in Coconut source)
        return _Bind(self, func)  #142 (line in Coconut source)


    @_coconut_tco  #144 (line in Coconut source)
    def __alt__(self: _coconut.typing.Union[_Prim[_coconut_typevar_A_0], _Pure[_coconut_typevar_A_0], _Lazy[_coconut_typevar_A_0], _Bind[_coconut_typevar_A_0], _Alt[_coconut_typevar_A_0], _Many[_coconut_typevar_A_0], _Try[_coconut_typevar_A_0], _Label[_coconut_typevar_A_0], _LookAhead[_coconut_typevar_A_0], _NotFollowedBy[_coconut_typevar_A_0], _Recover[_coconut_typevar_A_0], _Observe[_coconut_typevar_A_0], _Watch[_coconut_typevar_A_0]], other: Parsec[_coconut_typevar_B_2]) -> Parsec[_coconut.typing.Union[_coconut_typevar_A_0, _coconut_typevar_B_2]]:  # pyright: ignore[reportGeneralTypeIssues]  #144 (line in Coconut source)
        _coconut_where_p_1 = _parser(other)  #146 (line in Coconut source)

        if (isinstance)(_coconut_where_p_1, Liftable):  #145 (line in Coconut source)
            return _Alt(self, T.cast(T.Any, _coconut_where_p_1))  #145 (line in Coconut source)
        return _coconut_tail_call_of(T.cast)(T.Any, _A.alt(self.generalize(), _coconut_where_p_1))  #145 (line in Coconut source)


    def __many__(self: _coconut.typing.Union[_Prim[_coconut_typevar_A_0], _Pure[_coconut_typevar_A_0], _Lazy[_coconut_typevar_A_0], _Bind[_coconut_typevar_A_0], _Alt[_coconut_typevar_A_0], _Many[_coconut_typevar_A_0], _Try[_coconut_typevar_A_0], _Label[_coconut_typevar_A_0], _LookAhead[_coconut_typevar_A_0], _NotFollowedBy[_coconut_typevar_A_0], _Recover[_coconut_typevar_A_0], _Observe[_coconut_typevar_A_0], _Watch[_coconut_typevar_A_0]]) -> Parsec:  # pyright: ignore[reportGeneralTypeIssues]  #148 (line in Coconut source)
        return _Many(self)  #148 (line in Coconut source)


    @_coconut_tco  #150 (line in Coconut source)
    def __some__(self: _coconut.typing.Union[_Prim[_coconut_typevar_A_0], _Pure[_coconut_typevar_A_0], _Lazy[_coconut_typevar_A_0], _Bind[_coconut_typevar_A_0], _Alt[_coconut_typevar_A_0], _Many[_coconut_typevar_A_0], _Try[_coconut_typevar_A_0], _Label[_coconut_typevar_A_0], _LookAhead[_coconut_typevar_A_0], _NotFollowedBy[_coconut_typevar_A_0], _Recover[_coconut_typevar_A_0], _Observe[_coconut_typevar_A_0], _Watch[_coconut_typevar_A_0]]) -> Parsec:  # pyright: ignore[reportGeneralTypeIssues]  #150 (line in Coconut source)
        return _coconut_tail_call_of(some)(self)  #150 (line in Coconut source)


    @_coconut_tco  #152 (line in Coconut source)
    def __within__(self: _coconut.typing.Union[_Prim[_coconut_typevar_A_0], _Pure[_coconut_typevar_A_0], _Lazy[_coconut_typevar_A_0], _Bind[_coconut_typevar_A_0], _Alt[_coconut_typevar_A_0], _Many[_coconut_typevar_A_0], _Try[_coconut_typevar_A_0], _Label[_coconut_typevar_A_0], _LookAhead[_coconut_typevar_A_0], _NotFollowedBy[_coconut_typevar_A_0], _Recover[_coconut_typevar_A_0], _Observe[_coconut_typevar_A_0], _Watch[_coconut_typevar_A_0]], example: T.Any) -> T.Any:  # pyright: ignore[reportGeneralTypeIssues]  #152 (line in Coconut source)
        if _is_open((self, ())):  #153 (line in Coconut source)
            return _coconut_tail_call_of(_within)(self, example)  #153 (line in Coconut source)
        return _coconut_tail_call_of(lift_whole)(self, example)  #153 (line in Coconut source)


    def __repr__(self: _coconut.typing.Union[_Prim[_coconut_typevar_A_0], _Pure[_coconut_typevar_A_0], _Lazy[_coconut_typevar_A_0], _Bind[_coconut_typevar_A_0], _Alt[_coconut_typevar_A_0], _Many[_coconut_typevar_A_0], _Try[_coconut_typevar_A_0], _Label[_coconut_typevar_A_0], _LookAhead[_coconut_typevar_A_0], _NotFollowedBy[_coconut_typevar_A_0], _Recover[_coconut_typevar_A_0], _Observe[_coconut_typevar_A_0], _Watch[_coconut_typevar_A_0]]) -> str:  # pyright: ignore[reportGeneralTypeIssues]  #155 (line in Coconut source)
        return "<Parsec>"  #155 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #104 (line in Coconut source)
_coconut.class_named(_coconut_py_str('Parsec'))(_coconut_union_Parsec)  #104 (line in Coconut source)
if TYPE_CHECKING:  #109 (line in Coconut source)
    class _coconut_data_fields__Prim(_coconut.typing.Tuple['_coconut.typing.Callable[[_St, int], _Reply]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_0]):  #109 (line in Coconut source)
        __match_args__ = ('run',)  #109 (line in Coconut source)
        def __new__(cls, run: '_coconut.typing.Callable[[_St, int], _Reply]') -> '_Prim[_coconut.typing.Any]':  #109 (line in Coconut source)
            raise _coconut.NotImplementedError()  #109 (line in Coconut source)
        @_coconut.property  #109 (line in Coconut source)
        def run(self) -> '_coconut.typing.Callable[[_St, int], _Reply]':  #109 (line in Coconut source)
            raise _coconut.NotImplementedError()  #109 (line in Coconut source)
else:  #109 (line in Coconut source)
    class _coconut_data_fields__Prim(_coconut.typing.NamedTuple("_Prim", [("run", '_coconut.typing.Callable[[_St, int], _Reply]')]), _coconut.typing.Generic[_coconut_typevar_A_0]):  #109 (line in Coconut source)
        __slots__ = ()  #109 (line in Coconut source)
class _Prim(_coconut_union_Parsec[_coconut_typevar_A_0], _coconut_data_fields__Prim[_coconut_typevar_A_0], _coconut.union_variant, Monadic[_coconut_typevar_A_0], Liftable):  #109 (line in Coconut source)
    __slots__ = ()  #109 (line in Coconut source)
    _coconut_is_data = True  #109 (line in Coconut source)
    __match_args__ = ('run',)  #109 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #109 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #109 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #109 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #109 (line in Coconut source)
    def __eq__(self, other):  #109 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #109 (line in Coconut source)
    def __hash__(self):  #109 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #109 (line in Coconut source)
    if not TYPE_CHECKING:  #109 (line in Coconut source)
        run: _coconut.typing.Callable[[_St, int], _Reply]  #109 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #109 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #109 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #109 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #109 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (run,) = _coconut.data_field_getters(1)  #109 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #109 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('run',))  #109 (line in Coconut source)
if TYPE_CHECKING:  #110 (line in Coconut source)
    class _coconut_data_fields__Pure(_coconut.typing.Tuple['T.Any'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_0]):  #110 (line in Coconut source)
        __match_args__ = ('x',)  #110 (line in Coconut source)
        def __new__(cls, x: 'T.Any') -> '_Pure[_coconut.typing.Any]':  #110 (line in Coconut source)
            raise _coconut.NotImplementedError()  #110 (line in Coconut source)
        @_coconut.property  #110 (line in Coconut source)
        def x(self) -> 'T.Any':  #110 (line in Coconut source)
            raise _coconut.NotImplementedError()  #110 (line in Coconut source)
else:  #110 (line in Coconut source)
    class _coconut_data_fields__Pure(_coconut.typing.NamedTuple("_Pure", [("x", 'T.Any')]), _coconut.typing.Generic[_coconut_typevar_A_0]):  #110 (line in Coconut source)
        __slots__ = ()  #110 (line in Coconut source)
class _Pure(_coconut_union_Parsec[_coconut_typevar_A_0], _coconut_data_fields__Pure[_coconut_typevar_A_0], _coconut.union_variant, Monadic[_coconut_typevar_A_0], Liftable):  #110 (line in Coconut source)
    __slots__ = ()  #110 (line in Coconut source)
    _coconut_is_data = True  #110 (line in Coconut source)
    __match_args__ = ('x',)  #110 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #110 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #110 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #110 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #110 (line in Coconut source)
    def __eq__(self, other):  #110 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #110 (line in Coconut source)
    def __hash__(self):  #110 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #110 (line in Coconut source)
    if not TYPE_CHECKING:  #110 (line in Coconut source)
        x: T.Any  #110 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #110 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #110 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #110 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #110 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (x,) = _coconut.data_field_getters(1)  #110 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #110 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('x',))  #110 (line in Coconut source)
if TYPE_CHECKING:  #111 (line in Coconut source)
    class _coconut_data_fields__Lazy(_coconut.typing.Tuple['_coconut.typing.Callable[[], T.Any]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_0]):  #111 (line in Coconut source)
        __match_args__ = ('thunk',)  #111 (line in Coconut source)
        def __new__(cls, thunk: '_coconut.typing.Callable[[], T.Any]') -> '_Lazy[_coconut.typing.Any]':  #111 (line in Coconut source)
            raise _coconut.NotImplementedError()  #111 (line in Coconut source)
        @_coconut.property  #111 (line in Coconut source)
        def thunk(self) -> '_coconut.typing.Callable[[], T.Any]':  #111 (line in Coconut source)
            raise _coconut.NotImplementedError()  #111 (line in Coconut source)
else:  #111 (line in Coconut source)
    class _coconut_data_fields__Lazy(_coconut.typing.NamedTuple("_Lazy", [("thunk", '_coconut.typing.Callable[[], T.Any]')]), _coconut.typing.Generic[_coconut_typevar_A_0]):  #111 (line in Coconut source)
        __slots__ = ()  #111 (line in Coconut source)
class _Lazy(_coconut_union_Parsec[_coconut_typevar_A_0], _coconut_data_fields__Lazy[_coconut_typevar_A_0], _coconut.union_variant, Monadic[_coconut_typevar_A_0], Liftable):  #111 (line in Coconut source)
    __slots__ = ()  #111 (line in Coconut source)
    _coconut_is_data = True  #111 (line in Coconut source)
    __match_args__ = ('thunk',)  #111 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #111 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #111 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #111 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #111 (line in Coconut source)
    def __eq__(self, other):  #111 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #111 (line in Coconut source)
    def __hash__(self):  #111 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #111 (line in Coconut source)
    if not TYPE_CHECKING:  #111 (line in Coconut source)
        thunk: _coconut.typing.Callable[[], T.Any]  #111 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #111 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #111 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #111 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #111 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (thunk,) = _coconut.data_field_getters(1)  #111 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #111 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('thunk',))  #111 (line in Coconut source)
# (made_of is the parsers that func's results are made from, if that's known)
if TYPE_CHECKING:  #113 (line in Coconut source)
    class _coconut_data_fields__Bind(_coconut.typing.Tuple['Parsec', '_coconut.typing.Callable[[T.Any], T.Any]', '_coconut.typing.Optional[T.Tuple[T.Any, ...]]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_0]):  #113 (line in Coconut source)
        __match_args__ = ('p', 'func', 'made_of')  #113 (line in Coconut source)
        def __new__(cls, p: 'Parsec', func: '_coconut.typing.Callable[[T.Any], T.Any]', made_of: '_coconut.typing.Optional[T.Tuple[T.Any, ...]]') -> '_Bind[_coconut.typing.Any]':  #113 (line in Coconut source)
            raise _coconut.NotImplementedError()  #113 (line in Coconut source)
        @_coconut.property  #113 (line in Coconut source)
        def p(self) -> 'Parsec':  #113 (line in Coconut source)
            raise _coconut.NotImplementedError()  #113 (line in Coconut source)
        @_coconut.property  #113 (line in Coconut source)
        def func(self) -> '_coconut.typing.Callable[[T.Any], T.Any]':  #113 (line in Coconut source)
            raise _coconut.NotImplementedError()  #113 (line in Coconut source)
        @_coconut.property  #113 (line in Coconut source)
        def made_of(self) -> '_coconut.typing.Optional[T.Tuple[T.Any, ...]]':  #113 (line in Coconut source)
            raise _coconut.NotImplementedError()  #113 (line in Coconut source)
else:  #113 (line in Coconut source)
    class _coconut_data_fields__Bind(_coconut.typing.NamedTuple("_Bind", [("p", 'Parsec'), ("func", '_coconut.typing.Callable[[T.Any], T.Any]'), ("made_of", '_coconut.typing.Optional[T.Tuple[T.Any, ...]]')]), _coconut.typing.Generic[_coconut_typevar_A_0]):  #113 (line in Coconut source)
        __slots__ = ()  #113 (line in Coconut source)
class _Bind(_coconut_union_Parsec[_coconut_typevar_A_0], _coconut_data_fields__Bind[_coconut_typevar_A_0], _coconut.union_variant, Monadic[_coconut_typevar_A_0], Liftable):  #113 (line in Coconut source)
    __slots__ = ()  #113 (line in Coconut source)
    _coconut_is_data = True  #113 (line in Coconut source)
    __match_args__ = ('p', 'func', 'made_of')  #113 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #113 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #113 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #113 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #113 (line in Coconut source)
    def __eq__(self, other):  #113 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #113 (line in Coconut source)
    def __hash__(self):  #113 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #113 (line in Coconut source)
    if not TYPE_CHECKING:  #113 (line in Coconut source)
        p: Parsec  #113 (line in Coconut source)
        func: _coconut.typing.Callable[[T.Any], T.Any]  #113 (line in Coconut source)
        made_of: _coconut.typing.Optional[T.Tuple[T.Any, ...]]  #113 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #113 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #113 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #113 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #113 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (p, func, made_of,) = _coconut.data_field_getters(3)  #113 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #113 (line in Coconut source)
    def __new__(cls, p: Parsec, func: _coconut.typing.Callable[[T.Any], T.Any], made_of: _coconut.typing.Optional[T.Tuple[T.Any, ...]]=None) -> '_Bind[_coconut.typing.Any]':  #113 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (p, func, made_of))  #113 (line in Coconut source)
    if not TYPE_CHECKING:  #113 (line in Coconut source)
        _coconut_data_defaults = {2: __new__.__defaults__[0]}  #113 (line in Coconut source)
        _field_defaults = {"made_of": __new__.__defaults__[0]}  #113 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('p', 'func', 'made_of'))  #113 (line in Coconut source)
if TYPE_CHECKING:  #114 (line in Coconut source)
    class _coconut_data_fields__Alt(_coconut.typing.Tuple['Parsec', 'Parsec'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_0]):  #114 (line in Coconut source)
        __match_args__ = ('left', 'right')  #114 (line in Coconut source)
        def __new__(cls, left: 'Parsec', right: 'Parsec') -> '_Alt[_coconut.typing.Any]':  #114 (line in Coconut source)
            raise _coconut.NotImplementedError()  #114 (line in Coconut source)
        @_coconut.property  #114 (line in Coconut source)
        def left(self) -> 'Parsec':  #114 (line in Coconut source)
            raise _coconut.NotImplementedError()  #114 (line in Coconut source)
        @_coconut.property  #114 (line in Coconut source)
        def right(self) -> 'Parsec':  #114 (line in Coconut source)
            raise _coconut.NotImplementedError()  #114 (line in Coconut source)
else:  #114 (line in Coconut source)
    class _coconut_data_fields__Alt(_coconut.typing.NamedTuple("_Alt", [("left", 'Parsec'), ("right", 'Parsec')]), _coconut.typing.Generic[_coconut_typevar_A_0]):  #114 (line in Coconut source)
        __slots__ = ()  #114 (line in Coconut source)
class _Alt(_coconut_union_Parsec[_coconut_typevar_A_0], _coconut_data_fields__Alt[_coconut_typevar_A_0], _coconut.union_variant, Monadic[_coconut_typevar_A_0], Liftable):  #114 (line in Coconut source)
    __slots__ = ()  #114 (line in Coconut source)
    _coconut_is_data = True  #114 (line in Coconut source)
    __match_args__ = ('left', 'right')  #114 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #114 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #114 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #114 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #114 (line in Coconut source)
    def __eq__(self, other):  #114 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #114 (line in Coconut source)
    def __hash__(self):  #114 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #114 (line in Coconut source)
    if not TYPE_CHECKING:  #114 (line in Coconut source)
        left: Parsec  #114 (line in Coconut source)
        right: Parsec  #114 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #114 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #114 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #114 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #114 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (left, right,) = _coconut.data_field_getters(2)  #114 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #114 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('left', 'right'))  #114 (line in Coconut source)
if TYPE_CHECKING:  #115 (line in Coconut source)
    class _coconut_data_fields__Many(_coconut.typing.Tuple['Parsec'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_0]):  #115 (line in Coconut source)
        __match_args__ = ('repeated',)  #115 (line in Coconut source)
        def __new__(cls, repeated: 'Parsec') -> '_Many[_coconut.typing.Any]':  #115 (line in Coconut source)
            raise _coconut.NotImplementedError()  #115 (line in Coconut source)
        @_coconut.property  #115 (line in Coconut source)
        def repeated(self) -> 'Parsec':  #115 (line in Coconut source)
            raise _coconut.NotImplementedError()  #115 (line in Coconut source)
else:  #115 (line in Coconut source)
    class _coconut_data_fields__Many(_coconut.typing.NamedTuple("_Many", [("repeated", 'Parsec')]), _coconut.typing.Generic[_coconut_typevar_A_0]):  #115 (line in Coconut source)
        __slots__ = ()  #115 (line in Coconut source)
class _Many(_coconut_union_Parsec[_coconut_typevar_A_0], _coconut_data_fields__Many[_coconut_typevar_A_0], _coconut.union_variant, Monadic[_coconut_typevar_A_0], Liftable):  #115 (line in Coconut source)
    __slots__ = ()  #115 (line in Coconut source)
    _coconut_is_data = True  #115 (line in Coconut source)
    __match_args__ = ('repeated',)  #115 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #115 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #115 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #115 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #115 (line in Coconut source)
    def __eq__(self, other):  #115 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #115 (line in Coconut source)
    def __hash__(self):  #115 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #115 (line in Coconut source)
    if not TYPE_CHECKING:  #115 (line in Coconut source)
        repeated: Parsec  #115 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #115 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #115 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #115 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #115 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (repeated,) = _coconut.data_field_getters(1)  #115 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #115 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('repeated',))  #115 (line in Coconut source)
if TYPE_CHECKING:  #116 (line in Coconut source)
    class _coconut_data_fields__Try(_coconut.typing.Tuple['Parsec'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_0]):  #116 (line in Coconut source)
        __match_args__ = ('inner',)  #116 (line in Coconut source)
        def __new__(cls, inner: 'Parsec') -> '_Try[_coconut.typing.Any]':  #116 (line in Coconut source)
            raise _coconut.NotImplementedError()  #116 (line in Coconut source)
        @_coconut.property  #116 (line in Coconut source)
        def inner(self) -> 'Parsec':  #116 (line in Coconut source)
            raise _coconut.NotImplementedError()  #116 (line in Coconut source)
else:  #116 (line in Coconut source)
    class _coconut_data_fields__Try(_coconut.typing.NamedTuple("_Try", [("inner", 'Parsec')]), _coconut.typing.Generic[_coconut_typevar_A_0]):  #116 (line in Coconut source)
        __slots__ = ()  #116 (line in Coconut source)
class _Try(_coconut_union_Parsec[_coconut_typevar_A_0], _coconut_data_fields__Try[_coconut_typevar_A_0], _coconut.union_variant, Monadic[_coconut_typevar_A_0], Liftable):  #116 (line in Coconut source)
    __slots__ = ()  #116 (line in Coconut source)
    _coconut_is_data = True  #116 (line in Coconut source)
    __match_args__ = ('inner',)  #116 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #116 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #116 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #116 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #116 (line in Coconut source)
    def __eq__(self, other):  #116 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #116 (line in Coconut source)
    def __hash__(self):  #116 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #116 (line in Coconut source)
    if not TYPE_CHECKING:  #116 (line in Coconut source)
        inner: Parsec  #116 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #116 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #116 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #116 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #116 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (inner,) = _coconut.data_field_getters(1)  #116 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #116 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('inner',))  #116 (line in Coconut source)
if TYPE_CHECKING:  #117 (line in Coconut source)
    class _coconut_data_fields__Label(_coconut.typing.Tuple['Parsec', 'str'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_0]):  #117 (line in Coconut source)
        __match_args__ = ('labelled', 'name')  #117 (line in Coconut source)
        def __new__(cls, labelled: 'Parsec', name: 'str') -> '_Label[_coconut.typing.Any]':  #117 (line in Coconut source)
            raise _coconut.NotImplementedError()  #117 (line in Coconut source)
        @_coconut.property  #117 (line in Coconut source)
        def labelled(self) -> 'Parsec':  #117 (line in Coconut source)
            raise _coconut.NotImplementedError()  #117 (line in Coconut source)
        @_coconut.property  #117 (line in Coconut source)
        def name(self) -> 'str':  #117 (line in Coconut source)
            raise _coconut.NotImplementedError()  #117 (line in Coconut source)
else:  #117 (line in Coconut source)
    class _coconut_data_fields__Label(_coconut.typing.NamedTuple("_Label", [("labelled", 'Parsec'), ("name", 'str')]), _coconut.typing.Generic[_coconut_typevar_A_0]):  #117 (line in Coconut source)
        __slots__ = ()  #117 (line in Coconut source)
class _Label(_coconut_union_Parsec[_coconut_typevar_A_0], _coconut_data_fields__Label[_coconut_typevar_A_0], _coconut.union_variant, Monadic[_coconut_typevar_A_0], Liftable):  #117 (line in Coconut source)
    __slots__ = ()  #117 (line in Coconut source)
    _coconut_is_data = True  #117 (line in Coconut source)
    __match_args__ = ('labelled', 'name')  #117 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #117 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #117 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #117 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #117 (line in Coconut source)
    def __eq__(self, other):  #117 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #117 (line in Coconut source)
    def __hash__(self):  #117 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #117 (line in Coconut source)
    if not TYPE_CHECKING:  #117 (line in Coconut source)
        labelled: Parsec  #117 (line in Coconut source)
        name: str  #117 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #117 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #117 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #117 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #117 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (labelled, name,) = _coconut.data_field_getters(2)  #117 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #117 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('labelled', 'name'))  #117 (line in Coconut source)
if TYPE_CHECKING:  #118 (line in Coconut source)
    class _coconut_data_fields__LookAhead(_coconut.typing.Tuple['Parsec'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_0]):  #118 (line in Coconut source)
        __match_args__ = ('ahead',)  #118 (line in Coconut source)
        def __new__(cls, ahead: 'Parsec') -> '_LookAhead[_coconut.typing.Any]':  #118 (line in Coconut source)
            raise _coconut.NotImplementedError()  #118 (line in Coconut source)
        @_coconut.property  #118 (line in Coconut source)
        def ahead(self) -> 'Parsec':  #118 (line in Coconut source)
            raise _coconut.NotImplementedError()  #118 (line in Coconut source)
else:  #118 (line in Coconut source)
    class _coconut_data_fields__LookAhead(_coconut.typing.NamedTuple("_LookAhead", [("ahead", 'Parsec')]), _coconut.typing.Generic[_coconut_typevar_A_0]):  #118 (line in Coconut source)
        __slots__ = ()  #118 (line in Coconut source)
class _LookAhead(_coconut_union_Parsec[_coconut_typevar_A_0], _coconut_data_fields__LookAhead[_coconut_typevar_A_0], _coconut.union_variant, Monadic[_coconut_typevar_A_0], Liftable):  #118 (line in Coconut source)
    __slots__ = ()  #118 (line in Coconut source)
    _coconut_is_data = True  #118 (line in Coconut source)
    __match_args__ = ('ahead',)  #118 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #118 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #118 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #118 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #118 (line in Coconut source)
    def __eq__(self, other):  #118 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #118 (line in Coconut source)
    def __hash__(self):  #118 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #118 (line in Coconut source)
    if not TYPE_CHECKING:  #118 (line in Coconut source)
        ahead: Parsec  #118 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #118 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #118 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #118 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #118 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (ahead,) = _coconut.data_field_getters(1)  #118 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #118 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('ahead',))  #118 (line in Coconut source)
if TYPE_CHECKING:  #119 (line in Coconut source)
    class _coconut_data_fields__NotFollowedBy(_coconut.typing.Tuple['Parsec'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_0]):  #119 (line in Coconut source)
        __match_args__ = ('unwanted',)  #119 (line in Coconut source)
        def __new__(cls, unwanted: 'Parsec') -> '_NotFollowedBy[_coconut.typing.Any]':  #119 (line in Coconut source)
            raise _coconut.NotImplementedError()  #119 (line in Coconut source)
        @_coconut.property  #119 (line in Coconut source)
        def unwanted(self) -> 'Parsec':  #119 (line in Coconut source)
            raise _coconut.NotImplementedError()  #119 (line in Coconut source)
else:  #119 (line in Coconut source)
    class _coconut_data_fields__NotFollowedBy(_coconut.typing.NamedTuple("_NotFollowedBy", [("unwanted", 'Parsec')]), _coconut.typing.Generic[_coconut_typevar_A_0]):  #119 (line in Coconut source)
        __slots__ = ()  #119 (line in Coconut source)
class _NotFollowedBy(_coconut_union_Parsec[_coconut_typevar_A_0], _coconut_data_fields__NotFollowedBy[_coconut_typevar_A_0], _coconut.union_variant, Monadic[_coconut_typevar_A_0], Liftable):  #119 (line in Coconut source)
    __slots__ = ()  #119 (line in Coconut source)
    _coconut_is_data = True  #119 (line in Coconut source)
    __match_args__ = ('unwanted',)  #119 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #119 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #119 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #119 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #119 (line in Coconut source)
    def __eq__(self, other):  #119 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #119 (line in Coconut source)
    def __hash__(self):  #119 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #119 (line in Coconut source)
    if not TYPE_CHECKING:  #119 (line in Coconut source)
        unwanted: Parsec  #119 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #119 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #119 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #119 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #119 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (unwanted,) = _coconut.data_field_getters(1)  #119 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #119 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('unwanted',))  #119 (line in Coconut source)
if TYPE_CHECKING:  #120 (line in Coconut source)
    class _coconut_data_fields__Recover(_coconut.typing.Tuple['Parsec', '_coconut.typing.Callable[[ParseError], T.Any]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_0]):  #120 (line in Coconut source)
        __match_args__ = ('risky', 'handler')  #120 (line in Coconut source)
        def __new__(cls, risky: 'Parsec', handler: '_coconut.typing.Callable[[ParseError], T.Any]') -> '_Recover[_coconut.typing.Any]':  #120 (line in Coconut source)
            raise _coconut.NotImplementedError()  #120 (line in Coconut source)
        @_coconut.property  #120 (line in Coconut source)
        def risky(self) -> 'Parsec':  #120 (line in Coconut source)
            raise _coconut.NotImplementedError()  #120 (line in Coconut source)
        @_coconut.property  #120 (line in Coconut source)
        def handler(self) -> '_coconut.typing.Callable[[ParseError], T.Any]':  #120 (line in Coconut source)
            raise _coconut.NotImplementedError()  #120 (line in Coconut source)
else:  #120 (line in Coconut source)
    class _coconut_data_fields__Recover(_coconut.typing.NamedTuple("_Recover", [("risky", 'Parsec'), ("handler", '_coconut.typing.Callable[[ParseError], T.Any]')]), _coconut.typing.Generic[_coconut_typevar_A_0]):  #120 (line in Coconut source)
        __slots__ = ()  #120 (line in Coconut source)
class _Recover(_coconut_union_Parsec[_coconut_typevar_A_0], _coconut_data_fields__Recover[_coconut_typevar_A_0], _coconut.union_variant, Monadic[_coconut_typevar_A_0], Liftable):  #120 (line in Coconut source)
    __slots__ = ()  #120 (line in Coconut source)
    _coconut_is_data = True  #120 (line in Coconut source)
    __match_args__ = ('risky', 'handler')  #120 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #120 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #120 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #120 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #120 (line in Coconut source)
    def __eq__(self, other):  #120 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #120 (line in Coconut source)
    def __hash__(self):  #120 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #120 (line in Coconut source)
    if not TYPE_CHECKING:  #120 (line in Coconut source)
        risky: Parsec  #120 (line in Coconut source)
        handler: _coconut.typing.Callable[[ParseError], T.Any]  #120 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #120 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #120 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #120 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #120 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (risky, handler,) = _coconut.data_field_getters(2)  #120 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #120 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('risky', 'handler'))  #120 (line in Coconut source)
if TYPE_CHECKING:  #121 (line in Coconut source)
    class _coconut_data_fields__Observe(_coconut.typing.Tuple['Parsec'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_0]):  #121 (line in Coconut source)
        __match_args__ = ('observed',)  #121 (line in Coconut source)
        def __new__(cls, observed: 'Parsec') -> '_Observe[_coconut.typing.Any]':  #121 (line in Coconut source)
            raise _coconut.NotImplementedError()  #121 (line in Coconut source)
        @_coconut.property  #121 (line in Coconut source)
        def observed(self) -> 'Parsec':  #121 (line in Coconut source)
            raise _coconut.NotImplementedError()  #121 (line in Coconut source)
else:  #121 (line in Coconut source)
    class _coconut_data_fields__Observe(_coconut.typing.NamedTuple("_Observe", [("observed", 'Parsec')]), _coconut.typing.Generic[_coconut_typevar_A_0]):  #121 (line in Coconut source)
        __slots__ = ()  #121 (line in Coconut source)
class _Observe(_coconut_union_Parsec[_coconut_typevar_A_0], _coconut_data_fields__Observe[_coconut_typevar_A_0], _coconut.union_variant, Monadic[_coconut_typevar_A_0], Liftable):  #121 (line in Coconut source)
    __slots__ = ()  #121 (line in Coconut source)
    _coconut_is_data = True  #121 (line in Coconut source)
    __match_args__ = ('observed',)  #121 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #121 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #121 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #121 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #121 (line in Coconut source)
    def __eq__(self, other):  #121 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #121 (line in Coconut source)
    def __hash__(self):  #121 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #121 (line in Coconut source)
    if not TYPE_CHECKING:  #121 (line in Coconut source)
        observed: Parsec  #121 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #121 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #121 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #121 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #121 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (observed,) = _coconut.data_field_getters(1)  #121 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #121 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('observed',))  #121 (line in Coconut source)
if TYPE_CHECKING:  #122 (line in Coconut source)
    class _coconut_data_fields__Watch(_coconut.typing.Tuple['Parsec', '_coconut.typing.Callable[[_St, int, _Reply], T.Any]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_0]):  #122 (line in Coconut source)
        __match_args__ = ('watched', 'report')  #122 (line in Coconut source)
        def __new__(cls, watched: 'Parsec', report: '_coconut.typing.Callable[[_St, int, _Reply], T.Any]') -> '_Watch[_coconut.typing.Any]':  #122 (line in Coconut source)
            raise _coconut.NotImplementedError()  #122 (line in Coconut source)
        @_coconut.property  #122 (line in Coconut source)
        def watched(self) -> 'Parsec':  #122 (line in Coconut source)
            raise _coconut.NotImplementedError()  #122 (line in Coconut source)
        @_coconut.property  #122 (line in Coconut source)
        def report(self) -> '_coconut.typing.Callable[[_St, int, _Reply], T.Any]':  #122 (line in Coconut source)
            raise _coconut.NotImplementedError()  #122 (line in Coconut source)
else:  #122 (line in Coconut source)
    class _coconut_data_fields__Watch(_coconut.typing.NamedTuple("_Watch", [("watched", 'Parsec'), ("report", '_coconut.typing.Callable[[_St, int, _Reply], T.Any]')]), _coconut.typing.Generic[_coconut_typevar_A_0]):  #122 (line in Coconut source)
        __slots__ = ()  #122 (line in Coconut source)
class _Watch(_coconut_union_Parsec[_coconut_typevar_A_0], _coconut_data_fields__Watch[_coconut_typevar_A_0], _coconut.union_variant, Monadic[_coconut_typevar_A_0], Liftable):  #122 (line in Coconut source)
    __slots__ = ()  #122 (line in Coconut source)
    _coconut_is_data = True  #122 (line in Coconut source)
    __match_args__ = ('watched', 'report')  #122 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #122 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #122 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #122 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #122 (line in Coconut source)
    def __eq__(self, other):  #122 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #122 (line in Coconut source)
    def __hash__(self):  #122 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #122 (line in Coconut source)
    if not TYPE_CHECKING:  #122 (line in Coconut source)
        watched: Parsec  #122 (line in Coconut source)
        report: _coconut.typing.Callable[[_St, int, _Reply], T.Any]  #122 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #122 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #122 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #122 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #122 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (watched, report,) = _coconut.data_field_getters(2)  #122 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #122 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('watched', 'report'))  #122 (line in Coconut source)

if TYPE_CHECKING:  #104 (line in Coconut source)
    Parsec = _coconut.typing.Union[_Prim[_coconut_typevar_A_0], _Pure[_coconut_typevar_A_0], _Lazy[_coconut_typevar_A_0], _Bind[_coconut_typevar_A_0], _Alt[_coconut_typevar_A_0], _Many[_coconut_typevar_A_0], _Try[_coconut_typevar_A_0], _Label[_coconut_typevar_A_0], _LookAhead[_coconut_typevar_A_0], _NotFollowedBy[_coconut_typevar_A_0], _Recover[_coconut_typevar_A_0], _Observe[_coconut_typevar_A_0], _Watch[_coconut_typevar_A_0]]  #104 (line in Coconut source)
else:  #104 (line in Coconut source)
    _coconut_union_Parsec.__union_variants__ = (_Prim, _Pure, _Lazy, _Bind, _Alt, _Many, _Try, _Label, _LookAhead, _NotFollowedBy, _Recover, _Observe, _Watch)  #104 (line in Coconut source)
    _coconut_union_Parsec.__union__ = _coconut_union_Parsec  #104 (line in Coconut source)
    Parsec = _coconut_union_Parsec  #104 (line in Coconut source)

def _failed(st: _St, idx: int, unexpected: Maybe[ErrorItem], expected: _Hints) -> _Reply:  #158 (line in Coconut source)
    return _Failed(TrivialError(idx + st.shift, unexpected, expected), idx, st, False)  #159 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_failed)  #158 (line in Coconut source)


_zero: Parsec[T.Any] = _Prim(lambda st, idx: _failed(st, idx, nothing, _no_hints))  #162 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #162 (line in Coconut source)


_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #165 (line in Coconut source)

def asParsec(p: Parsec[_coconut_typevar_A_1]) -> Parsec[_coconut_typevar_A_1]:  #165 (line in Coconut source)
    """
    asParsec :: Parsec e s a -> Parsec e s a
    -- resolves placeholders like pure(x) and empty to Parsec
    """  #169 (line in Coconut source)
    resolved = p if (isinstance)(p, Liftable) else (asTypeOf)(p, _zero)  #170 (line in Coconut source)
    if not (isinstance)(resolved, Liftable):  #171 (line in Coconut source)
        raise TypeError(  #172 (line in Coconut source)
            "expected a Parsec, but got {_coconut_format_0!r} (to parse with an action of a monad transformer over ".format(_coconut_format_0=(resolved))  #173 (line in Coconut source)
            + "Parsec, first run it, such as with runStateT)")  #174 (line in Coconut source)
    return resolved  #176 (line in Coconut source)


# Using parsers in a transformer over them (see base/parsers.coco):


if not TYPE_CHECKING: _coconut_lazy_annotate_def(asParsec)  #165 (line in Coconut source)


@_coconut_tco  #182 (line in Coconut source)
def _parser(p: T.Any) -> T.Any:  #182 (line in Coconut source)
    """p, which might be an action of a transformer over Parsec, or a placeholder for one."""  #183 (line in Coconut source)
    if is_simple(p):  #184 (line in Coconut source)
        return _coconut_tail_call_of(asParsec)(p)  #184 (line in Coconut source)
    return p  #184 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_parser)  #182 (line in Coconut source)


@_coconut_tco  #187 (line in Coconut source)
def _is_open(nodes: T.Any) -> bool:  #187 (line in Coconut source)
    """Whether any of some parsers (in a linked list) might give an action of a transformer when it runs."""  #188 (line in Coconut source)
    while True:  #187 (line in Coconut source)
        _coconut_case_match_to_0 = nodes  #188 (line in Coconut source)
        _coconut_case_match_check_0 = False  # type: _coconut.bool  #190 (line in Coconut source)
        if TYPE_CHECKING:  #190 (line in Coconut source)
            _coconut_case_match_to_0_orig = _coconut_case_match_to_0  #190 (line in Coconut source)
        if ((_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.abc.Sequence))) and (_coconut.len(_coconut_case_match_to_0) == 0):  #190 (line in Coconut source)
            _coconut_case_match_check_0 = True  #190 (line in Coconut source)
        if _coconut_case_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list)) and _coconut.isinstance(_coconut_case_match_to_0, _coconut.str_like_types)):  #190 (line in Coconut source)
            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case ():\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #190 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #190 (line in Coconut source)
            return False  #191 (line in Coconut source)
        if _coconut_case_match_check_0 is False:  #192 (line in Coconut source)
            if not TYPE_CHECKING:  #192 (line in Coconut source)
                _coconut_case_fact_0 = _coconut.len(_coconut_case_match_to_0) if (_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.abc.Sequence)) else -1  #192 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_0 == 2:  #192 (line in Coconut source)
                if TYPE_CHECKING:  #192 (line in Coconut source)
                    _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #192 (line in Coconut source)
                    _coconut_match_set_name_rest = _coconut_sentinel  #192 (line in Coconut source)
                    rest = _coconut_sentinel  #192 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.abc.Sequence))) and (_coconut.len(_coconut_case_match_to_0) == 2):  #192 (line in Coconut source)
                    _coconut_match_set_name_rest = _coconut_case_match_to_0[1]  #192 (line in Coconut source)
                    _coconut_case_match_check_0 = True  #192 (line in Coconut source)
                if _coconut_case_match_check_0:  #192 (line in Coconut source)
                    _coconut_case_match_check_0 = False  #192 (line in Coconut source)
                    if not _coconut_case_match_check_0:  #192 (line in Coconut source)
                        _coconut_match_temp_0 = _coconut_case_match_to_0[0]  #192 (line in Coconut source)
                        if _coconut.isinstance(_coconut_match_temp_0, _Prim):  #192 (line in Coconut source)
                            _coconut_match_temp_1 = _coconut_match_data_fields(_coconut_match_temp_0, _Prim, '_Prim', 1)  #192 (line in Coconut source)
                            if _coconut_match_temp_1 is not None:  #192 (line in Coconut source)
                                _coconut_case_match_check_0 = True  #192 (line in Coconut source)

                    if not _coconut_case_match_check_0:  #192 (line in Coconut source)
                        _coconut_match_temp_2 = _coconut_case_match_to_0[0]  #192 (line in Coconut source)
                        if _coconut.isinstance(_coconut_match_temp_2, _Pure):  #192 (line in Coconut source)
                            _coconut_match_temp_3 = _coconut_match_data_fields(_coconut_match_temp_2, _Pure, '_Pure', 1)  #192 (line in Coconut source)
                            if _coconut_match_temp_3 is not None:  #192 (line in Coconut source)
                                _coconut_case_match_check_0 = True  #192 (line in Coconut source)


                if _coconut_case_match_check_0:  #192 (line in Coconut source)
                    rest = _coconut_match_set_name_rest  #192 (line in Coconut source)
                if _coconut_case_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list)) and _coconut.isinstance(_coconut_case_match_to_0, _coconut.str_like_types)):  #192 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case (_Prim(_) | _Pure(_), rest):\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #192 (line in Coconut source)
            if _coconut_case_match_check_0 is True:  #192 (line in Coconut source)
                try:  #193 (line in Coconut source)
                    _coconut_tre_check_0 = _is_open is _coconut_recursive_func_0  #193 (line in Coconut source)
                except _coconut.NameError:  #193 (line in Coconut source)
                    _coconut_tre_check_0 = False  #193 (line in Coconut source)
                if _coconut_tre_check_0:  #193 (line in Coconut source)
                    (nodes,) = (rest,)  #193 (line in Coconut source)
                    continue  #193 (line in Coconut source)
                else:  #193 (line in Coconut source)
                    return _coconut_tail_call_of(_is_open)(rest)  #193 (line in Coconut source)

        if _coconut_case_match_check_0 is False:  #194 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_0 == 2:  #194 (line in Coconut source)
                if TYPE_CHECKING:  #194 (line in Coconut source)
                    _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #194 (line in Coconut source)
                    _coconut_match_set_name_p = _coconut_sentinel  #194 (line in Coconut source)
                    _coconut_match_set_name_made_of = _coconut_sentinel  #194 (line in Coconut source)
                    _coconut_match_set_name_rest = _coconut_sentinel  #194 (line in Coconut source)
                    p = _coconut_sentinel  #194 (line in Coconut source)
                    made_of = _coconut_sentinel  #194 (line in Coconut source)
                    rest = _coconut_sentinel  #194 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.abc.Sequence))) and (_coconut.len(_coconut_case_match_to_0) == 2):  #194 (line in Coconut source)
                    _coconut_match_temp_4 = _coconut_case_match_to_0[0]  #194 (line in Coconut source)
                    _coconut_match_set_name_rest = _coconut_case_match_to_0[1]  #194 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_4, _Bind):  #194 (line in Coconut source)
                        _coconut_match_temp_5 = _coconut_match_data_fields(_coconut_match_temp_4, _Bind, '_Bind', 3)  #194 (line in Coconut source)
                        if _coconut_match_temp_5 is not None:  #194 (line in Coconut source)
                            _coconut_match_set_name_p = _coconut_match_temp_5[0]  #194 (line in Coconut source)
                            _coconut_match_set_name_made_of = _coconut_match_temp_5[2]  #194 (line in Coconut source)
                            _coconut_case_match_check_0 = True  #194 (line in Coconut source)
                if _coconut_case_match_check_0:  #194 (line in Coconut source)
                    p = _coconut_match_set_name_p  #194 (line in Coconut source)
                    made_of = _coconut_match_set_name_made_of  #194 (line in Coconut source)
                    rest = _coconut_match_set_name_rest  #194 (line in Coconut source)
                if _coconut_case_match_check_0 and not (made_of is not None):  #194 (line in Coconut source)
                    _coconut_case_match_check_0 = False  #194 (line in Coconut source)
                if _coconut_case_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list)) and _coconut.isinstance(_coconut_case_match_to_0, _coconut.str_like_types)):  #194 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case (_Bind(p, _, made_of), rest) if made_of is not None:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #194 (line in Coconut source)
            if _coconut_case_match_check_0 is True:  #194 (line in Coconut source)
                if TYPE_CHECKING:  #194 (line in Coconut source)
                    assert made_of is not None  #194 (line in Coconut source)
                return _coconut_tail_call_of(_is_open)((p, reduce(lambda acc, q: (q, acc), made_of, rest)))  #195 (line in Coconut source)
        if _coconut_case_match_check_0 is False:  #196 (line in Coconut source)
            if TYPE_CHECKING:  #196 (line in Coconut source)
                _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #196 (line in Coconut source)
                _coconut_match_set_name_left = _coconut_sentinel  #196 (line in Coconut source)
                _coconut_match_set_name_right = _coconut_sentinel  #196 (line in Coconut source)
                _coconut_match_set_name_rest = _coconut_sentinel  #196 (line in Coconut source)
                left = _coconut_sentinel  #196 (line in Coconut source)
                right = _coconut_sentinel  #196 (line in Coconut source)
                rest = _coconut_sentinel  #196 (line in Coconut source)
            if ((_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.abc.Sequence))) and (_coconut.len(_coconut_case_match_to_0) == 2):  #196 (line in Coconut source)
                _coconut_match_temp_6 = _coconut_case_match_to_0[0]  #196 (line in Coconut source)
                _coconut_match_set_name_rest = _coconut_case_match_to_0[1]  #196 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_6, _Alt):  #196 (line in Coconut source)
                    _coconut_match_temp_7 = _coconut_match_data_fields(_coconut_match_temp_6, _Alt, '_Alt', 2)  #196 (line in Coconut source)
                    if _coconut_match_temp_7 is not None:  #196 (line in Coconut source)
                        _coconut_match_set_name_left = _coconut_match_temp_7[0]  #196 (line in Coconut source)
                        _coconut_match_set_name_right = _coconut_match_temp_7[1]  #196 (line in Coconut source)
                        _coconut_case_match_check_0 = True  #196 (line in Coconut source)
            if _coconut_case_match_check_0:  #196 (line in Coconut source)
                left = _coconut_match_set_name_left  #196 (line in Coconut source)
                right = _coconut_match_set_name_right  #196 (line in Coconut source)
                rest = _coconut_match_set_name_rest  #196 (line in Coconut source)
            if _coconut_case_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list)) and _coconut.isinstance(_coconut_case_match_to_0, _coconut.str_like_types)):  #196 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case (_Alt(left, right), rest):\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #196 (line in Coconut source)
            if _coconut_case_match_check_0 is True:  #196 (line in Coconut source)
                return _coconut_tail_call_of(_is_open)((left, (right, rest)))  #197 (line in Coconut source)
        if _coconut_case_match_check_0 is False:  #198 (line in Coconut source)
            if TYPE_CHECKING:  #198 (line in Coconut source)
                _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #198 (line in Coconut source)
                _coconut_match_set_name_rest = _coconut_sentinel  #198 (line in Coconut source)
                _coconut_match_set_name_p = _coconut_sentinel  #198 (line in Coconut source)
                rest = _coconut_sentinel  #198 (line in Coconut source)
                p = _coconut_sentinel  #198 (line in Coconut source)
            if ((_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.abc.Sequence))) and (_coconut.len(_coconut_case_match_to_0) == 2):  #198 (line in Coconut source)
                _coconut_match_set_name_rest = _coconut_case_match_to_0[1]  #198 (line in Coconut source)
                _coconut_case_match_check_0 = True  #198 (line in Coconut source)
            if _coconut_case_match_check_0:  #198 (line in Coconut source)
                _coconut_case_match_check_0 = False  #198 (line in Coconut source)
                if not _coconut_case_match_check_0:  #198 (line in Coconut source)
                    _coconut_match_temp_8 = _coconut_case_match_to_0[0]  #198 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_8, _Many):  #198 (line in Coconut source)
                        _coconut_match_temp_9 = _coconut_match_data_fields(_coconut_match_temp_8, _Many, '_Many', 1)  #198 (line in Coconut source)
                        if _coconut_match_temp_9 is not None:  #198 (line in Coconut source)
                            _coconut_match_set_name_p = _coconut_match_temp_9[0]  #198 (line in Coconut source)
                            _coconut_case_match_check_0 = True  #198 (line in Coconut source)
                    if _coconut_case_match_check_0:  #198 (line in Coconut source)
                        p = _coconut_match_set_name_p  #198 (line in Coconut source)

                if not _coconut_case_match_check_0:  #198 (line in Coconut source)
                    _coconut_match_temp_10 = _coconut_case_match_to_0[0]  #198 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_10, _Try):  #198 (line in Coconut source)
                        _coconut_match_temp_11 = _coconut_match_data_fields(_coconut_match_temp_10, _Try, '_Try', 1)  #198 (line in Coconut source)
                        if _coconut_match_temp_11 is not None:  #198 (line in Coconut source)
                            _coconut_match_set_name_p = _coconut_match_temp_11[0]  #198 (line in Coconut source)
                            _coconut_case_match_check_0 = True  #198 (line in Coconut source)
                    if _coconut_case_match_check_0:  #198 (line in Coconut source)
                        p = _coconut_match_set_name_p  #198 (line in Coconut source)

                if not _coconut_case_match_check_0:  #198 (line in Coconut source)
                    _coconut_match_temp_12 = _coconut_case_match_to_0[0]  #198 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_12, _Label):  #198 (line in Coconut source)
                        _coconut_match_temp_13 = _coconut_match_data_fields(_coconut_match_temp_12, _Label, '_Label', 2)  #198 (line in Coconut source)
                        if _coconut_match_temp_13 is not None:  #198 (line in Coconut source)
                            _coconut_match_set_name_p = _coconut_match_temp_13[0]  #198 (line in Coconut source)
                            _coconut_case_match_check_0 = True  #198 (line in Coconut source)
                    if _coconut_case_match_check_0:  #198 (line in Coconut source)
                        p = _coconut_match_set_name_p  #198 (line in Coconut source)

                if not _coconut_case_match_check_0:  #198 (line in Coconut source)
                    _coconut_match_temp_14 = _coconut_case_match_to_0[0]  #198 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_14, _LookAhead):  #198 (line in Coconut source)
                        _coconut_match_temp_15 = _coconut_match_data_fields(_coconut_match_temp_14, _LookAhead, '_LookAhead', 1)  #198 (line in Coconut source)
                        if _coconut_match_temp_15 is not None:  #198 (line in Coconut source)
                            _coconut_match_set_name_p = _coconut_match_temp_15[0]  #198 (line in Coconut source)
                            _coconut_case_match_check_0 = True  #198 (line in Coconut source)
                    if _coconut_case_match_check_0:  #198 (line in Coconut source)
                        p = _coconut_match_set_name_p  #198 (line in Coconut source)

                if not _coconut_case_match_check_0:  #198 (line in Coconut source)
                    _coconut_match_temp_16 = _coconut_case_match_to_0[0]  #198 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_16, _NotFollowedBy):  #198 (line in Coconut source)
                        _coconut_match_temp_17 = _coconut_match_data_fields(_coconut_match_temp_16, _NotFollowedBy, '_NotFollowedBy', 1)  #198 (line in Coconut source)
                        if _coconut_match_temp_17 is not None:  #198 (line in Coconut source)
                            _coconut_match_set_name_p = _coconut_match_temp_17[0]  #198 (line in Coconut source)
                            _coconut_case_match_check_0 = True  #198 (line in Coconut source)
                    if _coconut_case_match_check_0:  #198 (line in Coconut source)
                        p = _coconut_match_set_name_p  #198 (line in Coconut source)

                if not _coconut_case_match_check_0:  #198 (line in Coconut source)
                    _coconut_match_temp_18 = _coconut_case_match_to_0[0]  #198 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_18, _Observe):  #198 (line in Coconut source)
                        _coconut_match_temp_19 = _coconut_match_data_fields(_coconut_match_temp_18, _Observe, '_Observe', 1)  #198 (line in Coconut source)
                        if _coconut_match_temp_19 is not None:  #198 (line in Coconut source)
                            _coconut_match_set_name_p = _coconut_match_temp_19[0]  #198 (line in Coconut source)
                            _coconut_case_match_check_0 = True  #198 (line in Coconut source)
                    if _coconut_case_match_check_0:  #198 (line in Coconut source)
                        p = _coconut_match_set_name_p  #198 (line in Coconut source)

                if not _coconut_case_match_check_0:  #198 (line in Coconut source)
                    _coconut_match_temp_20 = _coconut_case_match_to_0[0]  #198 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_20, _Watch):  #198 (line in Coconut source)
                        _coconut_match_temp_21 = _coconut_match_data_fields(_coconut_match_temp_20, _Watch, '_Watch', 2)  #198 (line in Coconut source)
                        if _coconut_match_temp_21 is not None:  #198 (line in Coconut source)
                            _coconut_match_set_name_p = _coconut_match_temp_21[0]  #198 (line in Coconut source)
                            _coconut_case_match_check_0 = True  #198 (line in Coconut source)
                    if _coconut_case_match_check_0:  #198 (line in Coconut source)
                        p = _coconut_match_set_name_p  #198 (line in Coconut source)


            if _coconut_case_match_check_0:  #198 (line in Coconut source)
                rest = _coconut_match_set_name_rest  #198 (line in Coconut source)
            if _coconut_case_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list)) and _coconut.isinstance(_coconut_case_match_to_0, _coconut.str_like_types)):  #198 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case ((_Many(p) | _Try(p) | _Label(p, _) | _LookAhead(p) | _NotFollowedBy(p) | _Observe(p) | _Watch(p, _)), rest):\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #198 (line in Coconut source)
            if _coconut_case_match_check_0 is True:  #198 (line in Coconut source)
                return _coconut_tail_call_of(_is_open)((p, rest))  #199 (line in Coconut source)
        if _coconut_case_match_check_0 is False:  #200 (line in Coconut source)
            return True  #201 (line in Coconut source)
        return None  #187 (line in Coconut source)

_coconut_recursive_func_0 = _is_open  #187 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_is_open)  #187 (line in Coconut source)


@_coconut_tco  #204 (line in Coconut source)
def _within(node: Parsec, example: T.Any) -> T.Any:  #204 (line in Coconut source)
    """An open parser as an action of a transformer (that example is an action of)."""  #205 (line in Coconut source)
    inside = lambda p: (asTypeOf)(p, example)  #206 (line in Coconut source)
    _coconut_case_match_to_1 = node  #207 (line in Coconut source)
    _coconut_case_match_check_1 = False  # type: _coconut.bool  #208 (line in Coconut source)
    if TYPE_CHECKING:  #208 (line in Coconut source)
        _coconut_case_match_to_1_orig = _coconut_case_match_to_1  #208 (line in Coconut source)
        _coconut_match_set_name_p = _coconut_sentinel  #208 (line in Coconut source)
        _coconut_match_set_name_func = _coconut_sentinel  #208 (line in Coconut source)
        p = _coconut_sentinel  #208 (line in Coconut source)
        func = _coconut_sentinel  #208 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_1, _Bind):  #208 (line in Coconut source)
        _coconut_match_temp_22 = _coconut_match_data_fields(_coconut_case_match_to_1, _Bind, '_Bind', 3)  #208 (line in Coconut source)
        if _coconut_match_temp_22 is not None:  #208 (line in Coconut source)
            _coconut_match_set_name_p = _coconut_match_temp_22[0]  #208 (line in Coconut source)
            _coconut_match_set_name_func = _coconut_match_temp_22[1]  #208 (line in Coconut source)
            _coconut_case_match_check_1 = True  #208 (line in Coconut source)
    if _coconut_case_match_check_1:  #208 (line in Coconut source)
        p = _coconut_match_set_name_p  #208 (line in Coconut source)
        func = _coconut_match_set_name_func  #208 (line in Coconut source)
    if _coconut_case_match_check_1 is True:  #208 (line in Coconut source)
        return _coconut_tail_call_of((bind))(inside(p), func)  #208 (line in Coconut source)
    if _coconut_case_match_check_1 is False:  #209 (line in Coconut source)
        if TYPE_CHECKING:  #209 (line in Coconut source)
            _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #209 (line in Coconut source)
            _coconut_match_set_name_left = _coconut_sentinel  #209 (line in Coconut source)
            _coconut_match_set_name_right = _coconut_sentinel  #209 (line in Coconut source)
            left = _coconut_sentinel  #209 (line in Coconut source)
            right = _coconut_sentinel  #209 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_1, _Alt):  #209 (line in Coconut source)
            _coconut_match_temp_23 = _coconut_match_data_fields(_coconut_case_match_to_1, _Alt, '_Alt', 2)  #209 (line in Coconut source)
            if _coconut_match_temp_23 is not None:  #209 (line in Coconut source)
                _coconut_match_set_name_left = _coconut_match_temp_23[0]  #209 (line in Coconut source)
                _coconut_match_set_name_right = _coconut_match_temp_23[1]  #209 (line in Coconut source)
                _coconut_case_match_check_1 = True  #209 (line in Coconut source)
        if _coconut_case_match_check_1:  #209 (line in Coconut source)
            left = _coconut_match_set_name_left  #209 (line in Coconut source)
            right = _coconut_match_set_name_right  #209 (line in Coconut source)
        if _coconut_case_match_check_1 is True:  #209 (line in Coconut source)
            return _coconut_tail_call_of((_A.alt))(inside(left), inside(right))  #209 (line in Coconut source)
    if _coconut_case_match_check_1 is False:  #210 (line in Coconut source)
        if TYPE_CHECKING:  #210 (line in Coconut source)
            _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #210 (line in Coconut source)
            _coconut_match_set_name_thunk = _coconut_sentinel  #210 (line in Coconut source)
            thunk = _coconut_sentinel  #210 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_1, _Lazy):  #210 (line in Coconut source)
            _coconut_match_temp_24 = _coconut_match_data_fields(_coconut_case_match_to_1, _Lazy, '_Lazy', 1)  #210 (line in Coconut source)
            if _coconut_match_temp_24 is not None:  #210 (line in Coconut source)
                _coconut_match_set_name_thunk = _coconut_match_temp_24[0]  #210 (line in Coconut source)
                _coconut_case_match_check_1 = True  #210 (line in Coconut source)
        if _coconut_case_match_check_1:  #210 (line in Coconut source)
            thunk = _coconut_match_set_name_thunk  #210 (line in Coconut source)
        if _coconut_case_match_check_1 is True:  #210 (line in Coconut source)
            return _coconut_tail_call_of(inside)(control(lambda run: _Lazy(lambda: run(thunk()))))  #210 (line in Coconut source)
    if _coconut_case_match_check_1 is False:  #211 (line in Coconut source)
        if TYPE_CHECKING:  #211 (line in Coconut source)
            _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #211 (line in Coconut source)
            _coconut_match_set_name_p = _coconut_sentinel  #211 (line in Coconut source)
            p = _coconut_sentinel  #211 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_1, _Many):  #211 (line in Coconut source)
            _coconut_match_temp_25 = _coconut_match_data_fields(_coconut_case_match_to_1, _Many, '_Many', 1)  #211 (line in Coconut source)
            if _coconut_match_temp_25 is not None:  #211 (line in Coconut source)
                _coconut_match_set_name_p = _coconut_match_temp_25[0]  #211 (line in Coconut source)
                _coconut_case_match_check_1 = True  #211 (line in Coconut source)
        if _coconut_case_match_check_1:  #211 (line in Coconut source)
            p = _coconut_match_set_name_p  #211 (line in Coconut source)
        if _coconut_case_match_check_1 is True:  #211 (line in Coconut source)
            return _coconut_tail_call_of(_A.many)(inside(p))  #211 (line in Coconut source)
    if _coconut_case_match_check_1 is False:  #212 (line in Coconut source)
        if TYPE_CHECKING:  #212 (line in Coconut source)
            _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #212 (line in Coconut source)
            _coconut_match_set_name_p = _coconut_sentinel  #212 (line in Coconut source)
            p = _coconut_sentinel  #212 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_1, _Try):  #212 (line in Coconut source)
            _coconut_match_temp_26 = _coconut_match_data_fields(_coconut_case_match_to_1, _Try, '_Try', 1)  #212 (line in Coconut source)
            if _coconut_match_temp_26 is not None:  #212 (line in Coconut source)
                _coconut_match_set_name_p = _coconut_match_temp_26[0]  #212 (line in Coconut source)
                _coconut_case_match_check_1 = True  #212 (line in Coconut source)
        if _coconut_case_match_check_1:  #212 (line in Coconut source)
            p = _coconut_match_set_name_p  #212 (line in Coconut source)
        if _coconut_case_match_check_1 is True:  #212 (line in Coconut source)
            return _coconut_tail_call_of(try_)(inside(p))  #212 (line in Coconut source)
    if _coconut_case_match_check_1 is False:  #213 (line in Coconut source)
        if TYPE_CHECKING:  #213 (line in Coconut source)
            _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #213 (line in Coconut source)
            _coconut_match_set_name_p = _coconut_sentinel  #213 (line in Coconut source)
            _coconut_match_set_name_name = _coconut_sentinel  #213 (line in Coconut source)
            p = _coconut_sentinel  #213 (line in Coconut source)
            name = _coconut_sentinel  #213 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_1, _Label):  #213 (line in Coconut source)
            _coconut_match_temp_27 = _coconut_match_data_fields(_coconut_case_match_to_1, _Label, '_Label', 2)  #213 (line in Coconut source)
            if _coconut_match_temp_27 is not None:  #213 (line in Coconut source)
                _coconut_match_set_name_p = _coconut_match_temp_27[0]  #213 (line in Coconut source)
                _coconut_match_set_name_name = _coconut_match_temp_27[1]  #213 (line in Coconut source)
                _coconut_case_match_check_1 = True  #213 (line in Coconut source)
        if _coconut_case_match_check_1:  #213 (line in Coconut source)
            p = _coconut_match_set_name_p  #213 (line in Coconut source)
            name = _coconut_match_set_name_name  #213 (line in Coconut source)
        if _coconut_case_match_check_1 is True:  #213 (line in Coconut source)
            return _coconut_tail_call_of(label)(name, inside(p))  #213 (line in Coconut source)
    if _coconut_case_match_check_1 is False:  #214 (line in Coconut source)
        if TYPE_CHECKING:  #214 (line in Coconut source)
            _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #214 (line in Coconut source)
            _coconut_match_set_name_p = _coconut_sentinel  #214 (line in Coconut source)
            p = _coconut_sentinel  #214 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_1, _LookAhead):  #214 (line in Coconut source)
            _coconut_match_temp_28 = _coconut_match_data_fields(_coconut_case_match_to_1, _LookAhead, '_LookAhead', 1)  #214 (line in Coconut source)
            if _coconut_match_temp_28 is not None:  #214 (line in Coconut source)
                _coconut_match_set_name_p = _coconut_match_temp_28[0]  #214 (line in Coconut source)
                _coconut_case_match_check_1 = True  #214 (line in Coconut source)
        if _coconut_case_match_check_1:  #214 (line in Coconut source)
            p = _coconut_match_set_name_p  #214 (line in Coconut source)
        if _coconut_case_match_check_1 is True:  #214 (line in Coconut source)
            return _coconut_tail_call_of(lookAhead)(inside(p))  #214 (line in Coconut source)
    if _coconut_case_match_check_1 is False:  #215 (line in Coconut source)
        if TYPE_CHECKING:  #215 (line in Coconut source)
            _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #215 (line in Coconut source)
            _coconut_match_set_name_p = _coconut_sentinel  #215 (line in Coconut source)
            p = _coconut_sentinel  #215 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_1, _NotFollowedBy):  #215 (line in Coconut source)
            _coconut_match_temp_29 = _coconut_match_data_fields(_coconut_case_match_to_1, _NotFollowedBy, '_NotFollowedBy', 1)  #215 (line in Coconut source)
            if _coconut_match_temp_29 is not None:  #215 (line in Coconut source)
                _coconut_match_set_name_p = _coconut_match_temp_29[0]  #215 (line in Coconut source)
                _coconut_case_match_check_1 = True  #215 (line in Coconut source)
        if _coconut_case_match_check_1:  #215 (line in Coconut source)
            p = _coconut_match_set_name_p  #215 (line in Coconut source)
        if _coconut_case_match_check_1 is True:  #215 (line in Coconut source)
            return _coconut_tail_call_of(notFollowedBy)(inside(p))  #215 (line in Coconut source)
    if _coconut_case_match_check_1 is False:  #216 (line in Coconut source)
        if TYPE_CHECKING:  #216 (line in Coconut source)
            _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #216 (line in Coconut source)
            _coconut_match_set_name_p = _coconut_sentinel  #216 (line in Coconut source)
            _coconut_match_set_name_handler = _coconut_sentinel  #216 (line in Coconut source)
            p = _coconut_sentinel  #216 (line in Coconut source)
            handler = _coconut_sentinel  #216 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_1, _Recover):  #216 (line in Coconut source)
            _coconut_match_temp_30 = _coconut_match_data_fields(_coconut_case_match_to_1, _Recover, '_Recover', 2)  #216 (line in Coconut source)
            if _coconut_match_temp_30 is not None:  #216 (line in Coconut source)
                _coconut_match_set_name_p = _coconut_match_temp_30[0]  #216 (line in Coconut source)
                _coconut_match_set_name_handler = _coconut_match_temp_30[1]  #216 (line in Coconut source)
                _coconut_case_match_check_1 = True  #216 (line in Coconut source)
        if _coconut_case_match_check_1:  #216 (line in Coconut source)
            p = _coconut_match_set_name_p  #216 (line in Coconut source)
            handler = _coconut_match_set_name_handler  #216 (line in Coconut source)
        if _coconut_case_match_check_1 is True:  #216 (line in Coconut source)
            return _coconut_tail_call_of(withRecovery)(handler, inside(p))  #216 (line in Coconut source)
    if _coconut_case_match_check_1 is False:  #217 (line in Coconut source)
        if TYPE_CHECKING:  #217 (line in Coconut source)
            _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #217 (line in Coconut source)
            _coconut_match_set_name_p = _coconut_sentinel  #217 (line in Coconut source)
            p = _coconut_sentinel  #217 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_1, _Observe):  #217 (line in Coconut source)
            _coconut_match_temp_31 = _coconut_match_data_fields(_coconut_case_match_to_1, _Observe, '_Observe', 1)  #217 (line in Coconut source)
            if _coconut_match_temp_31 is not None:  #217 (line in Coconut source)
                _coconut_match_set_name_p = _coconut_match_temp_31[0]  #217 (line in Coconut source)
                _coconut_case_match_check_1 = True  #217 (line in Coconut source)
        if _coconut_case_match_check_1:  #217 (line in Coconut source)
            p = _coconut_match_set_name_p  #217 (line in Coconut source)
        if _coconut_case_match_check_1 is True:  #217 (line in Coconut source)
            return _coconut_tail_call_of(observing)(inside(p))  #217 (line in Coconut source)
    if _coconut_case_match_check_1 is False:  #218 (line in Coconut source)
        if TYPE_CHECKING:  #218 (line in Coconut source)
            _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #218 (line in Coconut source)
            _coconut_match_set_name_p = _coconut_sentinel  #218 (line in Coconut source)
            _coconut_match_set_name_report = _coconut_sentinel  #218 (line in Coconut source)
            p = _coconut_sentinel  #218 (line in Coconut source)
            report = _coconut_sentinel  #218 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_1, _Watch):  #218 (line in Coconut source)
            _coconut_match_temp_32 = _coconut_match_data_fields(_coconut_case_match_to_1, _Watch, '_Watch', 2)  #218 (line in Coconut source)
            if _coconut_match_temp_32 is not None:  #218 (line in Coconut source)
                _coconut_match_set_name_p = _coconut_match_temp_32[0]  #218 (line in Coconut source)
                _coconut_match_set_name_report = _coconut_match_temp_32[1]  #218 (line in Coconut source)
                _coconut_case_match_check_1 = True  #218 (line in Coconut source)
        if _coconut_case_match_check_1:  #218 (line in Coconut source)
            p = _coconut_match_set_name_p  #218 (line in Coconut source)
            report = _coconut_match_set_name_report  #218 (line in Coconut source)
        if _coconut_case_match_check_1 is True:  #218 (line in Coconut source)
            return _coconut_tail_call_of(_watch)(report, inside(p))  #218 (line in Coconut source)
    return _coconut_tail_call_of(lift_whole)(node, example)  #219 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_within)  #204 (line in Coconut source)


@_coconut_tco  #222 (line in Coconut source)
def _watch(report: T.Any, p: T.Any) -> T.Any:  #222 (line in Coconut source)
    return _coconut_tail_call_of(over_stack)("dbg", lambda q: _Watch(asParsec(q), report), p)  #222 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_watch)  #222 (line in Coconut source)


@_coconut_tco  #225 (line in Coconut source)
def _made_of(parsers: _coconut.typing.Iterable[T.Any], p: T.Any) -> T.Any:  #225 (line in Coconut source)
    """p, whose binds only have these parsers in them, which makes it quicker to use in a transformer."""  #226 (line in Coconut source)
    if (isinstance)(p, _Bind):  #227 (line in Coconut source)
        return _coconut_tail_call_of(p._replace)(made_of=tuple(map(_parser, parsers)))  #227 (line in Coconut source)
    return p  #227 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_made_of)  #225 (line in Coconut source)


if TYPE_CHECKING:  #230 (line in Coconut source)
    _coconut_typevar_A_2 = _coconut.typing.TypeVar("_coconut_typevar_A_2", infer_variance=True)  #230 (line in Coconut source)
    _coconut_typevar_M_0 = _coconut.typing.TypeVar("_coconut_typevar_M_0", infer_variance=True)  #230 (line in Coconut source)
    @_coconut.typing.overload  #230 (line in Coconut source)
    def lazy(thunk: _coconut.typing.Callable[[], Parsec[_coconut_typevar_A_2]]) -> Parsec[_coconut_typevar_A_2]:  #230 (line in Coconut source)
        """
    lazy :: (() -> Parsec e s a) -> Parsec e s a
    -- the parser thunk() returns, built only when it runs (for recursive
    --  grammars, since Python evaluates p <|> q eagerly)
    """  #230 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #230 (line in Coconut source)
    @_coconut.typing.overload  #230 (line in Coconut source)
    def lazy(thunk: _coconut.typing.Callable[[], _coconut_typevar_M_0]) -> _coconut_typevar_M_0:  #230 (line in Coconut source)
        """
    lazy :: (() -> Parsec e s a) -> Parsec e s a
    -- the parser thunk() returns, built only when it runs (for recursive
    --  grammars, since Python evaluates p <|> q eagerly)
    """  #230 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #230 (line in Coconut source)
    def lazy(*_coconut_args: _coconut.typing.Any, **_coconut_kwargs: _coconut.typing.Any):  #230 (line in Coconut source)
        """
    lazy :: (() -> Parsec e s a) -> Parsec e s a
    -- the parser thunk() returns, built only when it runs (for recursive
    --  grammars, since Python evaluates p <|> q eagerly)
    """  #230 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #230 (line in Coconut source)
else:  #230 (line in Coconut source)
    @_coconut_match_params('0 thunk')  #230 (line in Coconut source)
    def lazy(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #230 (line in Coconut source)
        """
    lazy :: (() -> Parsec e s a) -> Parsec e s a
    -- the parser thunk() returns, built only when it runs (for recursive
    --  grammars, since Python evaluates p <|> q eagerly)
    """  #230 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #230 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #230 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #230 (line in Coconut source)
        if not _coconut_match_check_0:  #238 (line in Coconut source)
            if TYPE_CHECKING:  #238 (line in Coconut source)
                _coconut_match_set_name_thunk = _coconut_sentinel  #238 (line in Coconut source)
                thunk = _coconut_sentinel  #238 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("thunk" in _coconut_match_kwargs)):  #238 (line in Coconut source)
                _coconut_match_temp_33 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("thunk")  #238 (line in Coconut source)
                _coconut_match_set_name_thunk = _coconut_match_temp_33  #238 (line in Coconut source)
                if not _coconut_match_kwargs:  #238 (line in Coconut source)
                    _coconut_match_check_0 = True  #238 (line in Coconut source)
            if _coconut_match_check_0:  #238 (line in Coconut source)
                thunk = _coconut_match_set_name_thunk  #238 (line in Coconut source)

                return _Lazy(thunk)  #238 (line in Coconut source)


# The interpreter, which works as Text.Parsec's does: _parse runs a node,
# pushing a frame for each combinator that it goes into, and _reply pops
# them, each frame turning its parser's reply into its own. They call each
# other in tail position, so Coconut's TCO makes them a loop.



        if _coconut_match_check_0 is False:  #230 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def lazy[A, M]:', _coconut_match_args)  #230 (line in Coconut source)




class _coconut_union__Frame(_coconut.union_base):  #247 (line in Coconut source)
    __slots__ = ()  #247 (line in Coconut source)
    if TYPE_CHECKING:  #247 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[_BindK], _coconut.typing.Type[_ThenK], _coconut.typing.Type[_AltK], _coconut.typing.Type[_OrElseK], _coconut.typing.Type[_ManyK], _coconut.typing.Type[_TryK], _coconut.typing.Type[_LabelK], _coconut.typing.Type[_LookAheadK], _coconut.typing.Type[_NotFollowedByK], _coconut.typing.Type[_RecoverK], _coconut.typing.Type[_RecoveringK], _coconut.typing.Type[_ObserveK], _coconut.typing.Type[_WatchK]], ...]]'  #247 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union__Frame]]'  #247 (line in Coconut source)
    else:  #247 (line in Coconut source)
        _coconut_union_variants = ('_BindK', '_ThenK', '_AltK', '_OrElseK', '_ManyK', '_TryK', '_LabelK', '_LookAheadK', '_NotFollowedByK', '_RecoverK', '_RecoveringK', '_ObserveK', '_WatchK')  #247 (line in Coconut source)
_coconut.class_named(_coconut_py_str('_Frame'))(_coconut_union__Frame)  #247 (line in Coconut source)
class _BindK(_coconut_union__Frame, _coconut.typing.NamedTuple("_BindK", [("func", '_coconut.typing.Callable[[T.Any], T.Any]')]), _coconut.union_variant):  #248 (line in Coconut source)
    __slots__ = ()  #248 (line in Coconut source)
    _coconut_is_data = True  #248 (line in Coconut source)
    __match_args__ = ('func',)  #248 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #248 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #248 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #248 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #248 (line in Coconut source)
    def __eq__(self, other):  #248 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #248 (line in Coconut source)
    def __hash__(self):  #248 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #248 (line in Coconut source)
    if not TYPE_CHECKING:  #248 (line in Coconut source)
        func: _coconut.typing.Callable[[T.Any], T.Any]  #248 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #248 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #248 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #248 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #248 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #248 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (func,) = _coconut.data_field_getters(1)  #248 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #248 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('func',))  #248 (line in Coconut source)
class _ThenK(_coconut_union__Frame, _coconut.typing.NamedTuple("_ThenK", [("hints", '_Hints'), ("consumed", 'bool')]), _coconut.union_variant):  #249 (line in Coconut source)
    __slots__ = ()  #249 (line in Coconut source)
    _coconut_is_data = True  #249 (line in Coconut source)
    __match_args__ = ('hints', 'consumed')  #249 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #249 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #249 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #249 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #249 (line in Coconut source)
    def __eq__(self, other):  #249 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #249 (line in Coconut source)
    def __hash__(self):  #249 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #249 (line in Coconut source)
    if not TYPE_CHECKING:  #249 (line in Coconut source)
        hints: _Hints  #249 (line in Coconut source)
        consumed: bool  #249 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #249 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #249 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #249 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #249 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #249 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (hints, consumed,) = _coconut.data_field_getters(2)  #249 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #249 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('hints', 'consumed'))  #249 (line in Coconut source)
class _AltK(_coconut_union__Frame, _coconut.typing.NamedTuple("_AltK", [("right", 'Parsec'), ("start", 'int'), ("state", '_St')]), _coconut.union_variant):  #250 (line in Coconut source)
    __slots__ = ()  #250 (line in Coconut source)
    _coconut_is_data = True  #250 (line in Coconut source)
    __match_args__ = ('right', 'start', 'state')  #250 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #250 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #250 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #250 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #250 (line in Coconut source)
    def __eq__(self, other):  #250 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #250 (line in Coconut source)
    def __hash__(self):  #250 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #250 (line in Coconut source)
    if not TYPE_CHECKING:  #250 (line in Coconut source)
        right: Parsec  #250 (line in Coconut source)
        start: int  #250 (line in Coconut source)
        state: _St  #250 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #250 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #250 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #250 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #250 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #250 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (right, start, state,) = _coconut.data_field_getters(3)  #250 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #250 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('right', 'start', 'state'))  #250 (line in Coconut source)
class _OrElseK(_coconut_union__Frame, _coconut.typing.NamedTuple("_OrElseK", [("err", 'ParseError'), ("index", 'int'), ("state", '_St'), ("start", 'int')]), _coconut.union_variant):  #251 (line in Coconut source)
    __slots__ = ()  #251 (line in Coconut source)
    _coconut_is_data = True  #251 (line in Coconut source)
    __match_args__ = ('err', 'index', 'state', 'start')  #251 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #251 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #251 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #251 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #251 (line in Coconut source)
    def __eq__(self, other):  #251 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #251 (line in Coconut source)
    def __hash__(self):  #251 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #251 (line in Coconut source)
    if not TYPE_CHECKING:  #251 (line in Coconut source)
        err: ParseError  #251 (line in Coconut source)
        index: int  #251 (line in Coconut source)
        state: _St  #251 (line in Coconut source)
        start: int  #251 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #251 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #251 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #251 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #251 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #251 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (err, index, state, start,) = _coconut.data_field_getters(4)  #251 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #251 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('err', 'index', 'state', 'start'))  #251 (line in Coconut source)
class _ManyK(_coconut_union__Frame, _coconut.typing.NamedTuple("_ManyK", [("repeated", 'Parsec'), ("items", 'T.Any'), ("start", 'int'), ("state", '_St'), ("hints", '_Hints')]), _coconut.union_variant):  #252 (line in Coconut source)
    __slots__ = ()  #252 (line in Coconut source)
    _coconut_is_data = True  #252 (line in Coconut source)
    __match_args__ = ('repeated', 'items', 'start', 'state', 'hints')  #252 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #252 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #252 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #252 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #252 (line in Coconut source)
    def __eq__(self, other):  #252 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #252 (line in Coconut source)
    def __hash__(self):  #252 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #252 (line in Coconut source)
    if not TYPE_CHECKING:  #252 (line in Coconut source)
        repeated: Parsec  #252 (line in Coconut source)
        items: T.Any  #252 (line in Coconut source)
        start: int  #252 (line in Coconut source)
        state: _St  #252 (line in Coconut source)
        hints: _Hints  #252 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #252 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #252 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #252 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #252 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #252 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (repeated, items, start, state, hints,) = _coconut.data_field_getters(5)  #252 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #252 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('repeated', 'items', 'start', 'state', 'hints'))  #252 (line in Coconut source)
class _TryK(_coconut_union__Frame, _coconut.typing.NamedTuple("_TryK", [("start", 'int'), ("state", '_St')]), _coconut.union_variant):  #253 (line in Coconut source)
    __slots__ = ()  #253 (line in Coconut source)
    _coconut_is_data = True  #253 (line in Coconut source)
    __match_args__ = ('start', 'state')  #253 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #253 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #253 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #253 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #253 (line in Coconut source)
    def __eq__(self, other):  #253 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #253 (line in Coconut source)
    def __hash__(self):  #253 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #253 (line in Coconut source)
    if not TYPE_CHECKING:  #253 (line in Coconut source)
        start: int  #253 (line in Coconut source)
        state: _St  #253 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #253 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #253 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #253 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #253 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #253 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (start, state,) = _coconut.data_field_getters(2)  #253 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #253 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('start', 'state'))  #253 (line in Coconut source)
class _LabelK(_coconut_union__Frame, _coconut.typing.NamedTuple("_LabelK", [("name", 'str')]), _coconut.union_variant):  #254 (line in Coconut source)
    __slots__ = ()  #254 (line in Coconut source)
    _coconut_is_data = True  #254 (line in Coconut source)
    __match_args__ = ('name',)  #254 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #254 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #254 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #254 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #254 (line in Coconut source)
    def __eq__(self, other):  #254 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #254 (line in Coconut source)
    def __hash__(self):  #254 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #254 (line in Coconut source)
    if not TYPE_CHECKING:  #254 (line in Coconut source)
        name: str  #254 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #254 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #254 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #254 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #254 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #254 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (name,) = _coconut.data_field_getters(1)  #254 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #254 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('name',))  #254 (line in Coconut source)
class _LookAheadK(_coconut_union__Frame, _coconut.typing.NamedTuple("_LookAheadK", [("start", 'int'), ("state", '_St')]), _coconut.union_variant):  #255 (line in Coconut source)
    __slots__ = ()  #255 (line in Coconut source)
    _coconut_is_data = True  #255 (line in Coconut source)
    __match_args__ = ('start', 'state')  #255 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #255 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #255 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #255 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #255 (line in Coconut source)
    def __eq__(self, other):  #255 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #255 (line in Coconut source)
    def __hash__(self):  #255 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #255 (line in Coconut source)
    if not TYPE_CHECKING:  #255 (line in Coconut source)
        start: int  #255 (line in Coconut source)
        state: _St  #255 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #255 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #255 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #255 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #255 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #255 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (start, state,) = _coconut.data_field_getters(2)  #255 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #255 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('start', 'state'))  #255 (line in Coconut source)
class _NotFollowedByK(_coconut_union__Frame, _coconut.typing.NamedTuple("_NotFollowedByK", [("start", 'int'), ("state", '_St')]), _coconut.union_variant):  #256 (line in Coconut source)
    __slots__ = ()  #256 (line in Coconut source)
    _coconut_is_data = True  #256 (line in Coconut source)
    __match_args__ = ('start', 'state')  #256 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #256 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #256 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #256 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #256 (line in Coconut source)
    def __eq__(self, other):  #256 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #256 (line in Coconut source)
    def __hash__(self):  #256 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #256 (line in Coconut source)
    if not TYPE_CHECKING:  #256 (line in Coconut source)
        start: int  #256 (line in Coconut source)
        state: _St  #256 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #256 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #256 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #256 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #256 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #256 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (start, state,) = _coconut.data_field_getters(2)  #256 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #256 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('start', 'state'))  #256 (line in Coconut source)
class _RecoverK(_coconut_union__Frame, _coconut.typing.NamedTuple("_RecoverK", [("handler", '_coconut.typing.Callable[[ParseError], T.Any]')]), _coconut.union_variant):  #257 (line in Coconut source)
    __slots__ = ()  #257 (line in Coconut source)
    _coconut_is_data = True  #257 (line in Coconut source)
    __match_args__ = ('handler',)  #257 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #257 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #257 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #257 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #257 (line in Coconut source)
    def __eq__(self, other):  #257 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #257 (line in Coconut source)
    def __hash__(self):  #257 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #257 (line in Coconut source)
    if not TYPE_CHECKING:  #257 (line in Coconut source)
        handler: _coconut.typing.Callable[[ParseError], T.Any]  #257 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #257 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #257 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #257 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #257 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #257 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (handler,) = _coconut.data_field_getters(1)  #257 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #257 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('handler',))  #257 (line in Coconut source)
class _RecoveringK(_coconut_union__Frame, _coconut.typing.NamedTuple("_RecoveringK", [("failed", '_Failed')]), _coconut.union_variant):  #258 (line in Coconut source)
    __slots__ = ()  #258 (line in Coconut source)
    _coconut_is_data = True  #258 (line in Coconut source)
    __match_args__ = ('failed',)  #258 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #258 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #258 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #258 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #258 (line in Coconut source)
    def __eq__(self, other):  #258 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #258 (line in Coconut source)
    def __hash__(self):  #258 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #258 (line in Coconut source)
    if not TYPE_CHECKING:  #258 (line in Coconut source)
        failed: _Failed  #258 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #258 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #258 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #258 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #258 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #258 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (failed,) = _coconut.data_field_getters(1)  #258 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #258 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('failed',))  #258 (line in Coconut source)
class _ObserveK(_coconut_union__Frame, _coconut.collections.namedtuple("_ObserveK", ()), _coconut.union_variant):  #259 (line in Coconut source)
    __slots__ = ()  #259 (line in Coconut source)
    _coconut_is_data = True  #259 (line in Coconut source)
    __match_args__ = ()  #259 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #259 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #259 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #259 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #259 (line in Coconut source)
    def __eq__(self, other):  #259 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #259 (line in Coconut source)
    def __hash__(self):  #259 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #259 (line in Coconut source)
    if not TYPE_CHECKING:  #259 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #259 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #259 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #259 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #259 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #259 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #259 (line in Coconut source)

class _WatchK(_coconut_union__Frame, _coconut.typing.NamedTuple("_WatchK", [("report", 'T.Any'), ("start", 'int'), ("state", '_St')]), _coconut.union_variant):  #260 (line in Coconut source)
    __slots__ = ()  #260 (line in Coconut source)
    _coconut_is_data = True  #260 (line in Coconut source)
    __match_args__ = ('report', 'start', 'state')  #260 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #260 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #260 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #260 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #260 (line in Coconut source)
    def __eq__(self, other):  #260 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #260 (line in Coconut source)
    def __hash__(self):  #260 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #260 (line in Coconut source)
    if not TYPE_CHECKING:  #260 (line in Coconut source)
        report: T.Any  #260 (line in Coconut source)
        start: int  #260 (line in Coconut source)
        state: _St  #260 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #260 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #260 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #260 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #260 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #260 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (report, start, state,) = _coconut.data_field_getters(3)  #260 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #260 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('report', 'start', 'state'))  #260 (line in Coconut source)


if TYPE_CHECKING:  #247 (line in Coconut source)
    _Frame = _BindK | _ThenK | _AltK | _OrElseK | _ManyK | _TryK | _LabelK | _LookAheadK | _NotFollowedByK | _RecoverK | _RecoveringK | _ObserveK | _WatchK  #247 (line in Coconut source)
else:  #247 (line in Coconut source)
    _coconut_union__Frame.__union_variants__ = (_BindK, _ThenK, _AltK, _OrElseK, _ManyK, _TryK, _LabelK, _LookAheadK, _NotFollowedByK, _RecoverK, _RecoveringK, _ObserveK, _WatchK)  #247 (line in Coconut source)
    _coconut_union__Frame.__union__ = _coconut_union__Frame  #247 (line in Coconut source)
    _Frame = _coconut_union__Frame  #247 (line in Coconut source)

if TYPE_CHECKING:  #263 (line in Coconut source)
    _Stack: _coconut.typing.TypeAlias = 'T.Tuple[T.Any, ...]'  #263 (line in Coconut source)
else:  #263 (line in Coconut source)
    _Stack = _coconut_type_alias('_Stack', 'T.Tuple[T.Any, ...]', _coconut.globals())  #263 (line in Coconut source)



@_coconut_tco  #266 (line in Coconut source)
def _parse(node: Parsec, idx: int, st: _St, stack: _Stack) -> _Reply:  #266 (line in Coconut source)
    while True:  #266 (line in Coconut source)
        _coconut_case_match_to_2 = node  #267 (line in Coconut source)
        _coconut_case_match_check_2 = False  # type: _coconut.bool  #268 (line in Coconut source)
        if TYPE_CHECKING:  #268 (line in Coconut source)
            _coconut_case_match_to_2_orig = _coconut_case_match_to_2  #268 (line in Coconut source)
            _coconut_match_set_name_run = _coconut_sentinel  #268 (line in Coconut source)
            run = _coconut_sentinel  #268 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_2, _Prim):  #268 (line in Coconut source)
            _coconut_match_temp_34 = _coconut_match_data_fields(_coconut_case_match_to_2, _Prim, '_Prim', 1)  #268 (line in Coconut source)
            if _coconut_match_temp_34 is not None:  #268 (line in Coconut source)
                _coconut_match_set_name_run = _coconut_match_temp_34[0]  #268 (line in Coconut source)
                _coconut_case_match_check_2 = True  #268 (line in Coconut source)
        if _coconut_case_match_check_2:  #268 (line in Coconut source)
            run = _coconut_match_set_name_run  #268 (line in Coconut source)
        if _coconut_case_match_check_2 is True:  #268 (line in Coconut source)
            return _coconut_tail_call_of(_reply)(run(st, idx), stack)  #269 (line in Coconut source)
        if _coconut_case_match_check_2 is False:  #270 (line in Coconut source)
            if TYPE_CHECKING:  #270 (line in Coconut source)
                _coconut_case_match_to_2 = _coconut_case_match_to_2_orig  #270 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  #270 (line in Coconut source)
                x = _coconut_sentinel  #270 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_2, _Pure):  #270 (line in Coconut source)
                _coconut_match_temp_35 = _coconut_match_data_fields(_coconut_case_match_to_2, _Pure, '_Pure', 1)  #270 (line in Coconut source)
                if _coconut_match_temp_35 is not None:  #270 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_35[0]  #270 (line in Coconut source)
                    _coconut_case_match_check_2 = True  #270 (line in Coconut source)
            if _coconut_case_match_check_2:  #270 (line in Coconut source)
                x = _coconut_match_set_name_x  #270 (line in Coconut source)
            if _coconut_case_match_check_2 is True:  #270 (line in Coconut source)
                return _coconut_tail_call_of(_reply)(_Ok(x, idx, st, _no_hints, False), stack)  #271 (line in Coconut source)
        if _coconut_case_match_check_2 is False:  #272 (line in Coconut source)
            if TYPE_CHECKING:  #272 (line in Coconut source)
                _coconut_case_match_to_2 = _coconut_case_match_to_2_orig  #272 (line in Coconut source)
                _coconut_match_set_name_thunk = _coconut_sentinel  #272 (line in Coconut source)
                thunk = _coconut_sentinel  #272 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_2, _Lazy):  #272 (line in Coconut source)
                _coconut_match_temp_36 = _coconut_match_data_fields(_coconut_case_match_to_2, _Lazy, '_Lazy', 1)  #272 (line in Coconut source)
                if _coconut_match_temp_36 is not None:  #272 (line in Coconut source)
                    _coconut_match_set_name_thunk = _coconut_match_temp_36[0]  #272 (line in Coconut source)
                    _coconut_case_match_check_2 = True  #272 (line in Coconut source)
            if _coconut_case_match_check_2:  #272 (line in Coconut source)
                thunk = _coconut_match_set_name_thunk  #272 (line in Coconut source)
            if _coconut_case_match_check_2 is True:  #272 (line in Coconut source)
                try:  #273 (line in Coconut source)
                    _coconut_tre_check_0 = _parse is _coconut_recursive_func_1  #273 (line in Coconut source)
                except _coconut.NameError:  #273 (line in Coconut source)
                    _coconut_tre_check_0 = False  #273 (line in Coconut source)
                if _coconut_tre_check_0:  #273 (line in Coconut source)
                    (node, idx, st, stack,) = (asParsec(thunk()), idx, st, stack,)  #273 (line in Coconut source)
                    continue  #273 (line in Coconut source)
                else:  #273 (line in Coconut source)
                    return _coconut_tail_call_of(_parse)(asParsec(thunk()), idx, st, stack)  #273 (line in Coconut source)

        if _coconut_case_match_check_2 is False:  #274 (line in Coconut source)
            if TYPE_CHECKING:  #274 (line in Coconut source)
                _coconut_case_match_to_2 = _coconut_case_match_to_2_orig  #274 (line in Coconut source)
                _coconut_match_set_name_p = _coconut_sentinel  #274 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_sentinel  #274 (line in Coconut source)
                p = _coconut_sentinel  #274 (line in Coconut source)
                func = _coconut_sentinel  #274 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_2, _Bind):  #274 (line in Coconut source)
                _coconut_match_temp_37 = _coconut_match_data_fields(_coconut_case_match_to_2, _Bind, '_Bind', 3)  #274 (line in Coconut source)
                if _coconut_match_temp_37 is not None:  #274 (line in Coconut source)
                    _coconut_match_set_name_p = _coconut_match_temp_37[0]  #274 (line in Coconut source)
                    _coconut_match_set_name_func = _coconut_match_temp_37[1]  #274 (line in Coconut source)
                    _coconut_case_match_check_2 = True  #274 (line in Coconut source)
            if _coconut_case_match_check_2:  #274 (line in Coconut source)
                p = _coconut_match_set_name_p  #274 (line in Coconut source)
                func = _coconut_match_set_name_func  #274 (line in Coconut source)
            if _coconut_case_match_check_2 is True:  #274 (line in Coconut source)
                try:  #275 (line in Coconut source)
                    _coconut_tre_check_0 = _parse is _coconut_recursive_func_1  #275 (line in Coconut source)
                except _coconut.NameError:  #275 (line in Coconut source)
                    _coconut_tre_check_0 = False  #275 (line in Coconut source)
                if _coconut_tre_check_0:  #275 (line in Coconut source)
                    (node, idx, st, stack,) = (p, idx, st, (_BindK(func), stack),)  #275 (line in Coconut source)
                    continue  #275 (line in Coconut source)
                else:  #275 (line in Coconut source)
                    return _coconut_tail_call_of(_parse)(p, idx, st, (_BindK(func), stack))  #275 (line in Coconut source)

        if _coconut_case_match_check_2 is False:  #276 (line in Coconut source)
            if TYPE_CHECKING:  #276 (line in Coconut source)
                _coconut_case_match_to_2 = _coconut_case_match_to_2_orig  #276 (line in Coconut source)
                _coconut_match_set_name_left = _coconut_sentinel  #276 (line in Coconut source)
                _coconut_match_set_name_right = _coconut_sentinel  #276 (line in Coconut source)
                left = _coconut_sentinel  #276 (line in Coconut source)
                right = _coconut_sentinel  #276 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_2, _Alt):  #276 (line in Coconut source)
                _coconut_match_temp_38 = _coconut_match_data_fields(_coconut_case_match_to_2, _Alt, '_Alt', 2)  #276 (line in Coconut source)
                if _coconut_match_temp_38 is not None:  #276 (line in Coconut source)
                    _coconut_match_set_name_left = _coconut_match_temp_38[0]  #276 (line in Coconut source)
                    _coconut_match_set_name_right = _coconut_match_temp_38[1]  #276 (line in Coconut source)
                    _coconut_case_match_check_2 = True  #276 (line in Coconut source)
            if _coconut_case_match_check_2:  #276 (line in Coconut source)
                left = _coconut_match_set_name_left  #276 (line in Coconut source)
                right = _coconut_match_set_name_right  #276 (line in Coconut source)
            if _coconut_case_match_check_2 is True:  #276 (line in Coconut source)
                try:  #277 (line in Coconut source)
                    _coconut_tre_check_0 = _parse is _coconut_recursive_func_1  #277 (line in Coconut source)
                except _coconut.NameError:  #277 (line in Coconut source)
                    _coconut_tre_check_0 = False  #277 (line in Coconut source)
                if _coconut_tre_check_0:  #277 (line in Coconut source)
                    (node, idx, st, stack,) = (left, idx, st, (_AltK(right, idx, st), stack),)  #277 (line in Coconut source)
                    continue  #277 (line in Coconut source)
                else:  #277 (line in Coconut source)
                    return _coconut_tail_call_of(_parse)(left, idx, st, (_AltK(right, idx, st), stack))  #277 (line in Coconut source)

        if _coconut_case_match_check_2 is False:  #278 (line in Coconut source)
            if TYPE_CHECKING:  #278 (line in Coconut source)
                _coconut_case_match_to_2 = _coconut_case_match_to_2_orig  #278 (line in Coconut source)
                _coconut_match_set_name_repeated = _coconut_sentinel  #278 (line in Coconut source)
                repeated = _coconut_sentinel  #278 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_2, _Many):  #278 (line in Coconut source)
                _coconut_match_temp_39 = _coconut_match_data_fields(_coconut_case_match_to_2, _Many, '_Many', 1)  #278 (line in Coconut source)
                if _coconut_match_temp_39 is not None:  #278 (line in Coconut source)
                    _coconut_match_set_name_repeated = _coconut_match_temp_39[0]  #278 (line in Coconut source)
                    _coconut_case_match_check_2 = True  #278 (line in Coconut source)
            if _coconut_case_match_check_2:  #278 (line in Coconut source)
                repeated = _coconut_match_set_name_repeated  #278 (line in Coconut source)
            if _coconut_case_match_check_2 is True:  #278 (line in Coconut source)
                try:  #279 (line in Coconut source)
                    _coconut_tre_check_0 = _parse is _coconut_recursive_func_1  #279 (line in Coconut source)
                except _coconut.NameError:  #279 (line in Coconut source)
                    _coconut_tre_check_0 = False  #279 (line in Coconut source)
                if _coconut_tre_check_0:  #279 (line in Coconut source)
                    (node, idx, st, stack,) = (repeated, idx, st, (_ManyK(repeated, (), idx, st, _no_hints), stack),)  #279 (line in Coconut source)
                    continue  #279 (line in Coconut source)
                else:  #279 (line in Coconut source)
                    return _coconut_tail_call_of(_parse)(repeated, idx, st, (_ManyK(repeated, (), idx, st, _no_hints), stack))  #279 (line in Coconut source)

        if _coconut_case_match_check_2 is False:  #280 (line in Coconut source)
            if TYPE_CHECKING:  #280 (line in Coconut source)
                _coconut_case_match_to_2 = _coconut_case_match_to_2_orig  #280 (line in Coconut source)
                _coconut_match_set_name_inner = _coconut_sentinel  #280 (line in Coconut source)
                inner = _coconut_sentinel  #280 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_2, _Try):  #280 (line in Coconut source)
                _coconut_match_temp_40 = _coconut_match_data_fields(_coconut_case_match_to_2, _Try, '_Try', 1)  #280 (line in Coconut source)
                if _coconut_match_temp_40 is not None:  #280 (line in Coconut source)
                    _coconut_match_set_name_inner = _coconut_match_temp_40[0]  #280 (line in Coconut source)
                    _coconut_case_match_check_2 = True  #280 (line in Coconut source)
            if _coconut_case_match_check_2:  #280 (line in Coconut source)
                inner = _coconut_match_set_name_inner  #280 (line in Coconut source)
            if _coconut_case_match_check_2 is True:  #280 (line in Coconut source)
                try:  #281 (line in Coconut source)
                    _coconut_tre_check_0 = _parse is _coconut_recursive_func_1  #281 (line in Coconut source)
                except _coconut.NameError:  #281 (line in Coconut source)
                    _coconut_tre_check_0 = False  #281 (line in Coconut source)
                if _coconut_tre_check_0:  #281 (line in Coconut source)
                    (node, idx, st, stack,) = (inner, idx, st, (_TryK(idx, st), stack),)  #281 (line in Coconut source)
                    continue  #281 (line in Coconut source)
                else:  #281 (line in Coconut source)
                    return _coconut_tail_call_of(_parse)(inner, idx, st, (_TryK(idx, st), stack))  #281 (line in Coconut source)

        if _coconut_case_match_check_2 is False:  #282 (line in Coconut source)
            if TYPE_CHECKING:  #282 (line in Coconut source)
                _coconut_case_match_to_2 = _coconut_case_match_to_2_orig  #282 (line in Coconut source)
                _coconut_match_set_name_labelled = _coconut_sentinel  #282 (line in Coconut source)
                _coconut_match_set_name_name = _coconut_sentinel  #282 (line in Coconut source)
                labelled = _coconut_sentinel  #282 (line in Coconut source)
                name = _coconut_sentinel  #282 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_2, _Label):  #282 (line in Coconut source)
                _coconut_match_temp_41 = _coconut_match_data_fields(_coconut_case_match_to_2, _Label, '_Label', 2)  #282 (line in Coconut source)
                if _coconut_match_temp_41 is not None:  #282 (line in Coconut source)
                    _coconut_match_set_name_labelled = _coconut_match_temp_41[0]  #282 (line in Coconut source)
                    _coconut_match_set_name_name = _coconut_match_temp_41[1]  #282 (line in Coconut source)
                    _coconut_case_match_check_2 = True  #282 (line in Coconut source)
            if _coconut_case_match_check_2:  #282 (line in Coconut source)
                labelled = _coconut_match_set_name_labelled  #282 (line in Coconut source)
                name = _coconut_match_set_name_name  #282 (line in Coconut source)
            if _coconut_case_match_check_2 is True:  #282 (line in Coconut source)
                try:  #283 (line in Coconut source)
                    _coconut_tre_check_0 = _parse is _coconut_recursive_func_1  #283 (line in Coconut source)
                except _coconut.NameError:  #283 (line in Coconut source)
                    _coconut_tre_check_0 = False  #283 (line in Coconut source)
                if _coconut_tre_check_0:  #283 (line in Coconut source)
                    (node, idx, st, stack,) = (labelled, idx, st, (_LabelK(name), stack),)  #283 (line in Coconut source)
                    continue  #283 (line in Coconut source)
                else:  #283 (line in Coconut source)
                    return _coconut_tail_call_of(_parse)(labelled, idx, st, (_LabelK(name), stack))  #283 (line in Coconut source)

        if _coconut_case_match_check_2 is False:  #284 (line in Coconut source)
            if TYPE_CHECKING:  #284 (line in Coconut source)
                _coconut_case_match_to_2 = _coconut_case_match_to_2_orig  #284 (line in Coconut source)
                _coconut_match_set_name_ahead = _coconut_sentinel  #284 (line in Coconut source)
                ahead = _coconut_sentinel  #284 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_2, _LookAhead):  #284 (line in Coconut source)
                _coconut_match_temp_42 = _coconut_match_data_fields(_coconut_case_match_to_2, _LookAhead, '_LookAhead', 1)  #284 (line in Coconut source)
                if _coconut_match_temp_42 is not None:  #284 (line in Coconut source)
                    _coconut_match_set_name_ahead = _coconut_match_temp_42[0]  #284 (line in Coconut source)
                    _coconut_case_match_check_2 = True  #284 (line in Coconut source)
            if _coconut_case_match_check_2:  #284 (line in Coconut source)
                ahead = _coconut_match_set_name_ahead  #284 (line in Coconut source)
            if _coconut_case_match_check_2 is True:  #284 (line in Coconut source)
                try:  #285 (line in Coconut source)
                    _coconut_tre_check_0 = _parse is _coconut_recursive_func_1  #285 (line in Coconut source)
                except _coconut.NameError:  #285 (line in Coconut source)
                    _coconut_tre_check_0 = False  #285 (line in Coconut source)
                if _coconut_tre_check_0:  #285 (line in Coconut source)
                    (node, idx, st, stack,) = (ahead, idx, st, (_LookAheadK(idx, st), stack),)  #285 (line in Coconut source)
                    continue  #285 (line in Coconut source)
                else:  #285 (line in Coconut source)
                    return _coconut_tail_call_of(_parse)(ahead, idx, st, (_LookAheadK(idx, st), stack))  #285 (line in Coconut source)

        if _coconut_case_match_check_2 is False:  #286 (line in Coconut source)
            if TYPE_CHECKING:  #286 (line in Coconut source)
                _coconut_case_match_to_2 = _coconut_case_match_to_2_orig  #286 (line in Coconut source)
                _coconut_match_set_name_unwanted = _coconut_sentinel  #286 (line in Coconut source)
                unwanted = _coconut_sentinel  #286 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_2, _NotFollowedBy):  #286 (line in Coconut source)
                _coconut_match_temp_43 = _coconut_match_data_fields(_coconut_case_match_to_2, _NotFollowedBy, '_NotFollowedBy', 1)  #286 (line in Coconut source)
                if _coconut_match_temp_43 is not None:  #286 (line in Coconut source)
                    _coconut_match_set_name_unwanted = _coconut_match_temp_43[0]  #286 (line in Coconut source)
                    _coconut_case_match_check_2 = True  #286 (line in Coconut source)
            if _coconut_case_match_check_2:  #286 (line in Coconut source)
                unwanted = _coconut_match_set_name_unwanted  #286 (line in Coconut source)
            if _coconut_case_match_check_2 is True:  #286 (line in Coconut source)
                try:  #287 (line in Coconut source)
                    _coconut_tre_check_0 = _parse is _coconut_recursive_func_1  #287 (line in Coconut source)
                except _coconut.NameError:  #287 (line in Coconut source)
                    _coconut_tre_check_0 = False  #287 (line in Coconut source)
                if _coconut_tre_check_0:  #287 (line in Coconut source)
                    (node, idx, st, stack,) = (unwanted, idx, st, (_NotFollowedByK(idx, st), stack),)  #287 (line in Coconut source)
                    continue  #287 (line in Coconut source)
                else:  #287 (line in Coconut source)
                    return _coconut_tail_call_of(_parse)(unwanted, idx, st, (_NotFollowedByK(idx, st), stack))  #287 (line in Coconut source)

        if _coconut_case_match_check_2 is False:  #288 (line in Coconut source)
            if TYPE_CHECKING:  #288 (line in Coconut source)
                _coconut_case_match_to_2 = _coconut_case_match_to_2_orig  #288 (line in Coconut source)
                _coconut_match_set_name_risky = _coconut_sentinel  #288 (line in Coconut source)
                _coconut_match_set_name_handler = _coconut_sentinel  #288 (line in Coconut source)
                risky = _coconut_sentinel  #288 (line in Coconut source)
                handler = _coconut_sentinel  #288 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_2, _Recover):  #288 (line in Coconut source)
                _coconut_match_temp_44 = _coconut_match_data_fields(_coconut_case_match_to_2, _Recover, '_Recover', 2)  #288 (line in Coconut source)
                if _coconut_match_temp_44 is not None:  #288 (line in Coconut source)
                    _coconut_match_set_name_risky = _coconut_match_temp_44[0]  #288 (line in Coconut source)
                    _coconut_match_set_name_handler = _coconut_match_temp_44[1]  #288 (line in Coconut source)
                    _coconut_case_match_check_2 = True  #288 (line in Coconut source)
            if _coconut_case_match_check_2:  #288 (line in Coconut source)
                risky = _coconut_match_set_name_risky  #288 (line in Coconut source)
                handler = _coconut_match_set_name_handler  #288 (line in Coconut source)
            if _coconut_case_match_check_2 is True:  #288 (line in Coconut source)
                try:  #289 (line in Coconut source)
                    _coconut_tre_check_0 = _parse is _coconut_recursive_func_1  #289 (line in Coconut source)
                except _coconut.NameError:  #289 (line in Coconut source)
                    _coconut_tre_check_0 = False  #289 (line in Coconut source)
                if _coconut_tre_check_0:  #289 (line in Coconut source)
                    (node, idx, st, stack,) = (risky, idx, st, (_RecoverK(handler), stack),)  #289 (line in Coconut source)
                    continue  #289 (line in Coconut source)
                else:  #289 (line in Coconut source)
                    return _coconut_tail_call_of(_parse)(risky, idx, st, (_RecoverK(handler), stack))  #289 (line in Coconut source)

        if _coconut_case_match_check_2 is False:  #290 (line in Coconut source)
            if TYPE_CHECKING:  #290 (line in Coconut source)
                _coconut_case_match_to_2 = _coconut_case_match_to_2_orig  #290 (line in Coconut source)
                _coconut_match_set_name_observed = _coconut_sentinel  #290 (line in Coconut source)
                observed = _coconut_sentinel  #290 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_2, _Observe):  #290 (line in Coconut source)
                _coconut_match_temp_45 = _coconut_match_data_fields(_coconut_case_match_to_2, _Observe, '_Observe', 1)  #290 (line in Coconut source)
                if _coconut_match_temp_45 is not None:  #290 (line in Coconut source)
                    _coconut_match_set_name_observed = _coconut_match_temp_45[0]  #290 (line in Coconut source)
                    _coconut_case_match_check_2 = True  #290 (line in Coconut source)
            if _coconut_case_match_check_2:  #290 (line in Coconut source)
                observed = _coconut_match_set_name_observed  #290 (line in Coconut source)
            if _coconut_case_match_check_2 is True:  #290 (line in Coconut source)
                try:  #291 (line in Coconut source)
                    _coconut_tre_check_0 = _parse is _coconut_recursive_func_1  #291 (line in Coconut source)
                except _coconut.NameError:  #291 (line in Coconut source)
                    _coconut_tre_check_0 = False  #291 (line in Coconut source)
                if _coconut_tre_check_0:  #291 (line in Coconut source)
                    (node, idx, st, stack,) = (observed, idx, st, (_ObserveK(), stack),)  #291 (line in Coconut source)
                    continue  #291 (line in Coconut source)
                else:  #291 (line in Coconut source)
                    return _coconut_tail_call_of(_parse)(observed, idx, st, (_ObserveK(), stack))  #291 (line in Coconut source)

        if _coconut_case_match_check_2 is False:  #292 (line in Coconut source)
            if TYPE_CHECKING:  #292 (line in Coconut source)
                _coconut_case_match_to_2 = _coconut_case_match_to_2_orig  #292 (line in Coconut source)
                _coconut_match_set_name_watched = _coconut_sentinel  #292 (line in Coconut source)
                _coconut_match_set_name_report = _coconut_sentinel  #292 (line in Coconut source)
                watched = _coconut_sentinel  #292 (line in Coconut source)
                report = _coconut_sentinel  #292 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_2, _Watch):  #292 (line in Coconut source)
                _coconut_match_temp_46 = _coconut_match_data_fields(_coconut_case_match_to_2, _Watch, '_Watch', 2)  #292 (line in Coconut source)
                if _coconut_match_temp_46 is not None:  #292 (line in Coconut source)
                    _coconut_match_set_name_watched = _coconut_match_temp_46[0]  #292 (line in Coconut source)
                    _coconut_match_set_name_report = _coconut_match_temp_46[1]  #292 (line in Coconut source)
                    _coconut_case_match_check_2 = True  #292 (line in Coconut source)
            if _coconut_case_match_check_2:  #292 (line in Coconut source)
                watched = _coconut_match_set_name_watched  #292 (line in Coconut source)
                report = _coconut_match_set_name_report  #292 (line in Coconut source)
            if _coconut_case_match_check_2 is True:  #292 (line in Coconut source)
                try:  #293 (line in Coconut source)
                    _coconut_tre_check_0 = _parse is _coconut_recursive_func_1  #293 (line in Coconut source)
                except _coconut.NameError:  #293 (line in Coconut source)
                    _coconut_tre_check_0 = False  #293 (line in Coconut source)
                if _coconut_tre_check_0:  #293 (line in Coconut source)
                    (node, idx, st, stack,) = (watched, idx, st, (_WatchK(report, idx, st), stack),)  #293 (line in Coconut source)
                    continue  #293 (line in Coconut source)
                else:  #293 (line in Coconut source)
                    return _coconut_tail_call_of(_parse)(watched, idx, st, (_WatchK(report, idx, st), stack))  #293 (line in Coconut source)



        if _coconut_case_match_check_2 is False:  #267 (line in Coconut source)
            if TYPE_CHECKING:  #267 (line in Coconut source)
                _coconut_case_match_to_2 = _coconut_case_match_to_2_orig  #267 (line in Coconut source)
                if _coconut.isinstance(_coconut_case_match_to_2, _Prim) or _coconut.isinstance(_coconut_case_match_to_2, _Pure) or _coconut.isinstance(_coconut_case_match_to_2, _Lazy) or _coconut.isinstance(_coconut_case_match_to_2, _Bind) or _coconut.isinstance(_coconut_case_match_to_2, _Alt) or _coconut.isinstance(_coconut_case_match_to_2, _Many) or _coconut.isinstance(_coconut_case_match_to_2, _Try) or _coconut.isinstance(_coconut_case_match_to_2, _Label) or _coconut.isinstance(_coconut_case_match_to_2, _LookAhead) or _coconut.isinstance(_coconut_case_match_to_2, _NotFollowedBy) or _coconut.isinstance(_coconut_case_match_to_2, _Recover) or _coconut.isinstance(_coconut_case_match_to_2, _Observe) or _coconut.isinstance(_coconut_case_match_to_2, _Watch):  #267 (line in Coconut source)
                    _coconut.match_already_handled()  #267 (line in Coconut source)
                else:  #267 (line in Coconut source)
                    _coconut.match_must_be_total(_coconut_case_match_to_2)  #267 (line in Coconut source)
                    _coconut.match_unhandled(_coconut_case_match_to_2)  #267 (line in Coconut source)
        return None  #266 (line in Coconut source)
_coconut_recursive_func_1 = _parse  #266 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_parse)  #266 (line in Coconut source)


@_coconut_tco  #296 (line in Coconut source)
def _reply(reply: _Reply, stack: _Stack) -> _Reply:  #296 (line in Coconut source)
    if not stack:  #297 (line in Coconut source)
        return reply  #298 (line in Coconut source)
    frame, above = stack  #299 (line in Coconut source)
    if (isinstance)(reply, _Ok):  #300 (line in Coconut source)
        return _coconut_tail_call_of(_on_ok)(frame, reply, above)  #301 (line in Coconut source)
    return _coconut_tail_call_of(_on_failed)(frame, T.cast(_Failed, reply), above)  #302 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_reply)  #296 (line in Coconut source)


@_coconut_tco  #305 (line in Coconut source)
def _on_ok(frame: _Frame, ok: _Ok, above: _Stack) -> _Reply:  #305 (line in Coconut source)
    _coconut_case_match_to_3 = frame  #306 (line in Coconut source)
    _coconut_case_match_check_3 = False  # type: _coconut.bool  #307 (line in Coconut source)
    if TYPE_CHECKING:  #307 (line in Coconut source)
        _coconut_case_match_to_3_orig = _coconut_case_match_to_3  #307 (line in Coconut source)
        _coconut_match_set_name_func = _coconut_sentinel  #307 (line in Coconut source)
        func = _coconut_sentinel  #307 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_3, _BindK):  #307 (line in Coconut source)
        _coconut_match_temp_47 = _coconut_case_match_to_3 if _coconut_type(_coconut_case_match_to_3) is _BindK and _coconut.len(_coconut_case_match_to_3) == 1 else _coconut_match_data_fields(_coconut_case_match_to_3, _BindK, '_BindK', 1)  #307 (line in Coconut source)
        if _coconut_match_temp_47 is not None:  #307 (line in Coconut source)
            _coconut_match_set_name_func = _coconut_match_temp_47[0]  #307 (line in Coconut source)
            _coconut_case_match_check_3 = True  #307 (line in Coconut source)
    if _coconut_case_match_check_3:  #307 (line in Coconut source)
        func = _coconut_match_set_name_func  #307 (line in Coconut source)
    if _coconut_case_match_check_3 is True:  #307 (line in Coconut source)
        return _coconut_tail_call_of(_parse)(asParsec(func(ok.value)), ok.index, ok.state, _then(ok.hints, ok.consumed, above))  #308 (line in Coconut source)
    if _coconut_case_match_check_3 is False:  #309 (line in Coconut source)
        if TYPE_CHECKING:  #309 (line in Coconut source)
            _coconut_case_match_to_3 = _coconut_case_match_to_3_orig  #309 (line in Coconut source)
            _coconut_match_set_name_hints = _coconut_sentinel  #309 (line in Coconut source)
            _coconut_match_set_name_consumed = _coconut_sentinel  #309 (line in Coconut source)
            hints = _coconut_sentinel  #309 (line in Coconut source)
            consumed = _coconut_sentinel  #309 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_3, _ThenK):  #309 (line in Coconut source)
            _coconut_match_temp_48 = _coconut_case_match_to_3 if _coconut_type(_coconut_case_match_to_3) is _ThenK and _coconut.len(_coconut_case_match_to_3) == 2 else _coconut_match_data_fields(_coconut_case_match_to_3, _ThenK, '_ThenK', 2)  #309 (line in Coconut source)
            if _coconut_match_temp_48 is not None:  #309 (line in Coconut source)
                _coconut_match_set_name_hints = _coconut_match_temp_48[0]  #309 (line in Coconut source)
                _coconut_match_set_name_consumed = _coconut_match_temp_48[1]  #309 (line in Coconut source)
                _coconut_case_match_check_3 = True  #309 (line in Coconut source)
        if _coconut_case_match_check_3:  #309 (line in Coconut source)
            hints = _coconut_match_set_name_hints  #309 (line in Coconut source)
            consumed = _coconut_match_set_name_consumed  #309 (line in Coconut source)
        if _coconut_case_match_check_3 and not (not ok.consumed):  #309 (line in Coconut source)
            _coconut_case_match_check_3 = False  #309 (line in Coconut source)
        if _coconut_case_match_check_3 is True:  #309 (line in Coconut source)
            if TYPE_CHECKING:  #309 (line in Coconut source)
                assert not ok.consumed  #309 (line in Coconut source)
            return _coconut_tail_call_of(_reply)(ok._replace(hints=hints | ok.hints, consumed=consumed), above)  #310 (line in Coconut source)
    if _coconut_case_match_check_3 is False:  #311 (line in Coconut source)
        if TYPE_CHECKING:  #311 (line in Coconut source)
            _coconut_case_match_to_3 = _coconut_case_match_to_3_orig  #311 (line in Coconut source)
            _coconut_match_set_name_err = _coconut_sentinel  #311 (line in Coconut source)
            err = _coconut_sentinel  #311 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_3, _OrElseK):  #311 (line in Coconut source)
            _coconut_match_temp_49 = _coconut_case_match_to_3 if _coconut_type(_coconut_case_match_to_3) is _OrElseK and _coconut.len(_coconut_case_match_to_3) == 4 else _coconut_match_data_fields(_coconut_case_match_to_3, _OrElseK, '_OrElseK', 4)  #311 (line in Coconut source)
            if _coconut_match_temp_49 is not None:  #311 (line in Coconut source)
                _coconut_match_set_name_err = _coconut_match_temp_49[0]  #311 (line in Coconut source)
                _coconut_case_match_check_3 = True  #311 (line in Coconut source)
        if _coconut_case_match_check_3:  #311 (line in Coconut source)
            err = _coconut_match_set_name_err  #311 (line in Coconut source)
        if _coconut_case_match_check_3 and not (not ok.consumed):  #311 (line in Coconut source)
            _coconut_case_match_check_3 = False  #311 (line in Coconut source)
        if _coconut_case_match_check_3 is True:  #311 (line in Coconut source)
            if TYPE_CHECKING:  #311 (line in Coconut source)
                assert not ok.consumed  #311 (line in Coconut source)
            return _coconut_tail_call_of(_reply)(ok._replace(hints=_to_hints(err, ok.index + ok.state.shift) | ok.hints), above)  #312 (line in Coconut source)
    if _coconut_case_match_check_3 is False:  #313 (line in Coconut source)
        if TYPE_CHECKING:  #313 (line in Coconut source)
            _coconut_case_match_to_3 = _coconut_case_match_to_3_orig  #313 (line in Coconut source)
            _coconut_match_set_name_repeated = _coconut_sentinel  #313 (line in Coconut source)
            _coconut_match_set_name_items = _coconut_sentinel  #313 (line in Coconut source)
            repeated = _coconut_sentinel  #313 (line in Coconut source)
            items = _coconut_sentinel  #313 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_3, _ManyK):  #313 (line in Coconut source)
            _coconut_match_temp_50 = _coconut_case_match_to_3 if _coconut_type(_coconut_case_match_to_3) is _ManyK and _coconut.len(_coconut_case_match_to_3) == 5 else _coconut_match_data_fields(_coconut_case_match_to_3, _ManyK, '_ManyK', 5)  #313 (line in Coconut source)
            if _coconut_match_temp_50 is not None:  #313 (line in Coconut source)
                _coconut_match_set_name_repeated = _coconut_match_temp_50[0]  #313 (line in Coconut source)
                _coconut_match_set_name_items = _coconut_match_temp_50[1]  #313 (line in Coconut source)
                _coconut_case_match_check_3 = True  #313 (line in Coconut source)
        if _coconut_case_match_check_3:  #313 (line in Coconut source)
            repeated = _coconut_match_set_name_repeated  #313 (line in Coconut source)
            items = _coconut_match_set_name_items  #313 (line in Coconut source)
        if _coconut_case_match_check_3 is True:  #313 (line in Coconut source)
            if not ok.consumed:  #314 (line in Coconut source)
                raise ValueError("Text.Megaparsec: many is applied to a parser that succeeds without consuming input")  #315 (line in Coconut source)
            return _coconut_tail_call_of(_parse)(  #316 (line in Coconut source)
                repeated,  #317 (line in Coconut source)
                ok.index,  #318 (line in Coconut source)
                ok.state,  #319 (line in Coconut source)
                (_ManyK(repeated, (ok.value, items), ok.index, ok.state, ok.hints), above))  #320 (line in Coconut source)
    if _coconut_case_match_check_3 is False:  #322 (line in Coconut source)
        if TYPE_CHECKING:  #322 (line in Coconut source)
            _coconut_case_match_to_3 = _coconut_case_match_to_3_orig  #322 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_3, _LabelK):  #322 (line in Coconut source)
            _coconut_match_temp_51 = _coconut_case_match_to_3 if _coconut_type(_coconut_case_match_to_3) is _LabelK and _coconut.len(_coconut_case_match_to_3) == 1 else _coconut_match_data_fields(_coconut_case_match_to_3, _LabelK, '_LabelK', 1)  #322 (line in Coconut source)
            if (_coconut_match_temp_51 is not None) and (_coconut_match_temp_51[0] == ""):  #322 (line in Coconut source)
                _coconut_case_match_check_3 = True  #322 (line in Coconut source)
        if _coconut_case_match_check_3 and not (ok.hints):  #322 (line in Coconut source)
            _coconut_case_match_check_3 = False  #322 (line in Coconut source)
        if _coconut_case_match_check_3 is True:  #322 (line in Coconut source)
            if TYPE_CHECKING:  #322 (line in Coconut source)
                assert ok.hints  #322 (line in Coconut source)
            return _coconut_tail_call_of(_reply)(ok._replace(hints=_no_hints), above)  #323 (line in Coconut source)
    if _coconut_case_match_check_3 is False:  #324 (line in Coconut source)
        if TYPE_CHECKING:  #324 (line in Coconut source)
            _coconut_case_match_to_3 = _coconut_case_match_to_3_orig  #324 (line in Coconut source)
            _coconut_match_set_name_name = _coconut_sentinel  #324 (line in Coconut source)
            name = _coconut_sentinel  #324 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_3, _LabelK):  #324 (line in Coconut source)
            _coconut_match_temp_52 = _coconut_case_match_to_3 if _coconut_type(_coconut_case_match_to_3) is _LabelK and _coconut.len(_coconut_case_match_to_3) == 1 else _coconut_match_data_fields(_coconut_case_match_to_3, _LabelK, '_LabelK', 1)  #324 (line in Coconut source)
            if _coconut_match_temp_52 is not None:  #324 (line in Coconut source)
                _coconut_match_set_name_name = _coconut_match_temp_52[0]  #324 (line in Coconut source)
                _coconut_case_match_check_3 = True  #324 (line in Coconut source)
        if _coconut_case_match_check_3:  #324 (line in Coconut source)
            name = _coconut_match_set_name_name  #324 (line in Coconut source)
        if _coconut_case_match_check_3 and not (ok.hints and not ok.consumed):  #324 (line in Coconut source)
            _coconut_case_match_check_3 = False  #324 (line in Coconut source)
        if _coconut_case_match_check_3 is True:  #324 (line in Coconut source)
            if TYPE_CHECKING:  #324 (line in Coconut source)
                assert ok.hints and not ok.consumed  #324 (line in Coconut source)
            return _coconut_tail_call_of(_reply)(ok._replace(hints=_coconut.frozenset([Label(name)])), above)  #325 (line in Coconut source)
    if _coconut_case_match_check_3 is False:  #326 (line in Coconut source)
        if TYPE_CHECKING:  #326 (line in Coconut source)
            _coconut_case_match_to_3 = _coconut_case_match_to_3_orig  #326 (line in Coconut source)
            _coconut_match_set_name_start = _coconut_sentinel  #326 (line in Coconut source)
            _coconut_match_set_name_st = _coconut_sentinel  #326 (line in Coconut source)
            start = _coconut_sentinel  #326 (line in Coconut source)
            st = _coconut_sentinel  #326 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_3, _LookAheadK):  #326 (line in Coconut source)
            _coconut_match_temp_53 = _coconut_case_match_to_3 if _coconut_type(_coconut_case_match_to_3) is _LookAheadK and _coconut.len(_coconut_case_match_to_3) == 2 else _coconut_match_data_fields(_coconut_case_match_to_3, _LookAheadK, '_LookAheadK', 2)  #326 (line in Coconut source)
            if _coconut_match_temp_53 is not None:  #326 (line in Coconut source)
                _coconut_match_set_name_start = _coconut_match_temp_53[0]  #326 (line in Coconut source)
                _coconut_match_set_name_st = _coconut_match_temp_53[1]  #326 (line in Coconut source)
                _coconut_case_match_check_3 = True  #326 (line in Coconut source)
        if _coconut_case_match_check_3:  #326 (line in Coconut source)
            start = _coconut_match_set_name_start  #326 (line in Coconut source)
            st = _coconut_match_set_name_st  #326 (line in Coconut source)
        if _coconut_case_match_check_3 is True:  #326 (line in Coconut source)
            return _coconut_tail_call_of(_reply)(_Ok(ok.value, start, st, _no_hints, False), above)  #327 (line in Coconut source)
    if _coconut_case_match_check_3 is False:  #328 (line in Coconut source)
        if TYPE_CHECKING:  #328 (line in Coconut source)
            _coconut_case_match_to_3 = _coconut_case_match_to_3_orig  #328 (line in Coconut source)
            _coconut_match_set_name_start = _coconut_sentinel  #328 (line in Coconut source)
            _coconut_match_set_name_st = _coconut_sentinel  #328 (line in Coconut source)
            start = _coconut_sentinel  #328 (line in Coconut source)
            st = _coconut_sentinel  #328 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_3, _NotFollowedByK):  #328 (line in Coconut source)
            _coconut_match_temp_54 = _coconut_case_match_to_3 if _coconut_type(_coconut_case_match_to_3) is _NotFollowedByK and _coconut.len(_coconut_case_match_to_3) == 2 else _coconut_match_data_fields(_coconut_case_match_to_3, _NotFollowedByK, '_NotFollowedByK', 2)  #328 (line in Coconut source)
            if _coconut_match_temp_54 is not None:  #328 (line in Coconut source)
                _coconut_match_set_name_start = _coconut_match_temp_54[0]  #328 (line in Coconut source)
                _coconut_match_set_name_st = _coconut_match_temp_54[1]  #328 (line in Coconut source)
                _coconut_case_match_check_3 = True  #328 (line in Coconut source)
        if _coconut_case_match_check_3:  #328 (line in Coconut source)
            start = _coconut_match_set_name_start  #328 (line in Coconut source)
            st = _coconut_match_set_name_st  #328 (line in Coconut source)
        if _coconut_case_match_check_3 is True:  #328 (line in Coconut source)
            return _coconut_tail_call_of(_reply)(_failed(st, start, Just(_item_at(st, start)), _no_hints), above)  #329 (line in Coconut source)
    if _coconut_case_match_check_3 is False:  #330 (line in Coconut source)
        if TYPE_CHECKING:  #330 (line in Coconut source)
            _coconut_case_match_to_3 = _coconut_case_match_to_3_orig  #330 (line in Coconut source)
            _coconut_match_set_name_failed = _coconut_sentinel  #330 (line in Coconut source)
            failed = _coconut_sentinel  #330 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_3, _RecoveringK):  #330 (line in Coconut source)
            _coconut_match_temp_55 = _coconut_case_match_to_3 if _coconut_type(_coconut_case_match_to_3) is _RecoveringK and _coconut.len(_coconut_case_match_to_3) == 1 else _coconut_match_data_fields(_coconut_case_match_to_3, _RecoveringK, '_RecoveringK', 1)  #330 (line in Coconut source)
            if _coconut_match_temp_55 is not None:  #330 (line in Coconut source)
                _coconut_match_set_name_failed = _coconut_match_temp_55[0]  #330 (line in Coconut source)
                _coconut_case_match_check_3 = True  #330 (line in Coconut source)
        if _coconut_case_match_check_3:  #330 (line in Coconut source)
            failed = _coconut_match_set_name_failed  #330 (line in Coconut source)
        if _coconut_case_match_check_3 is True:  #330 (line in Coconut source)
            return _coconut_tail_call_of(_reply)(  #331 (line in Coconut source)
                ok._replace(  #332 (line in Coconut source)
                    hints=(  #333 (line in Coconut source)
                        _no_hints if ok.consumed and failed.consumed  #334 (line in Coconut source)
                        else _to_hints(failed.err, ok.index + ok.state.shift))),  #335 (line in Coconut source)
                above)  #338 (line in Coconut source)
    if _coconut_case_match_check_3 is False:  #340 (line in Coconut source)
        if TYPE_CHECKING:  #340 (line in Coconut source)
            _coconut_case_match_to_3 = _coconut_case_match_to_3_orig  #340 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_3, _ObserveK):  #340 (line in Coconut source)
            _coconut_match_temp_56 = _coconut_case_match_to_3 if _coconut_type(_coconut_case_match_to_3) is _ObserveK and _coconut.len(_coconut_case_match_to_3) == 0 else _coconut_match_data_fields(_coconut_case_match_to_3, _ObserveK, '_ObserveK', 0)  #340 (line in Coconut source)
            if _coconut_match_temp_56 is not None:  #340 (line in Coconut source)
                _coconut_case_match_check_3 = True  #340 (line in Coconut source)
        if _coconut_case_match_check_3 is True:  #340 (line in Coconut source)
            return _coconut_tail_call_of(_reply)(ok._replace(value=Right(ok.value)), above)  #341 (line in Coconut source)
    if _coconut_case_match_check_3 is False:  #342 (line in Coconut source)
        if TYPE_CHECKING:  #342 (line in Coconut source)
            _coconut_case_match_to_3 = _coconut_case_match_to_3_orig  #342 (line in Coconut source)
            _coconut_match_set_name_report = _coconut_sentinel  #342 (line in Coconut source)
            _coconut_match_set_name_start = _coconut_sentinel  #342 (line in Coconut source)
            _coconut_match_set_name_st = _coconut_sentinel  #342 (line in Coconut source)
            report = _coconut_sentinel  #342 (line in Coconut source)
            start = _coconut_sentinel  #342 (line in Coconut source)
            st = _coconut_sentinel  #342 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_3, _WatchK):  #342 (line in Coconut source)
            _coconut_match_temp_57 = _coconut_case_match_to_3 if _coconut_type(_coconut_case_match_to_3) is _WatchK and _coconut.len(_coconut_case_match_to_3) == 3 else _coconut_match_data_fields(_coconut_case_match_to_3, _WatchK, '_WatchK', 3)  #342 (line in Coconut source)
            if _coconut_match_temp_57 is not None:  #342 (line in Coconut source)
                _coconut_match_set_name_report = _coconut_match_temp_57[0]  #342 (line in Coconut source)
                _coconut_match_set_name_start = _coconut_match_temp_57[1]  #342 (line in Coconut source)
                _coconut_match_set_name_st = _coconut_match_temp_57[2]  #342 (line in Coconut source)
                _coconut_case_match_check_3 = True  #342 (line in Coconut source)
        if _coconut_case_match_check_3:  #342 (line in Coconut source)
            report = _coconut_match_set_name_report  #342 (line in Coconut source)
            start = _coconut_match_set_name_start  #342 (line in Coconut source)
            st = _coconut_match_set_name_st  #342 (line in Coconut source)
        if _coconut_case_match_check_3 is True:  #342 (line in Coconut source)
            report(st, start, ok)  #343 (line in Coconut source)
            return _coconut_tail_call_of(_reply)(ok, above)  #344 (line in Coconut source)
    if _coconut_case_match_check_3 is False:  #345 (line in Coconut source)
        pass  #346 (line in Coconut source)
# the other frames pass a successful reply through unchanged
    return _coconut_tail_call_of(_reply)(ok, above)  #348 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_on_ok)  #305 (line in Coconut source)


def _then(hints: _Hints, consumed: bool, stack: _Stack) -> _Stack:  #351 (line in Coconut source)
    """
    The stack for what comes after a parser with these hints. Consecutive
    frames are combined into one, so a long chain of binds takes constant space.
    """  #355 (line in Coconut source)
    _coconut_case_match_to_4 = stack  #356 (line in Coconut source)
    _coconut_case_match_check_4 = False  # type: _coconut.bool  #357 (line in Coconut source)
    if TYPE_CHECKING:  #357 (line in Coconut source)
        _coconut_match_set_name_above_hints = _coconut_sentinel  #357 (line in Coconut source)
        _coconut_match_set_name_above_consumed = _coconut_sentinel  #357 (line in Coconut source)
        _coconut_match_set_name_above = _coconut_sentinel  #357 (line in Coconut source)
        above_hints = _coconut_sentinel  #357 (line in Coconut source)
        above_consumed = _coconut_sentinel  #357 (line in Coconut source)
        above = _coconut_sentinel  #357 (line in Coconut source)
    if ((_coconut.isinstance(_coconut_case_match_to_4, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_4, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_4, _coconut.abc.Sequence))) and (_coconut.len(_coconut_case_match_to_4) == 2):  #357 (line in Coconut source)
        _coconut_match_temp_58 = _coconut_case_match_to_4[0]  #357 (line in Coconut source)
        _coconut_match_set_name_above = _coconut_case_match_to_4[1]  #357 (line in Coconut source)
        if _coconut.isinstance(_coconut_match_temp_58, _ThenK):  #357 (line in Coconut source)
            _coconut_match_temp_59 = _coconut_match_temp_58 if _coconut_type(_coconut_match_temp_58) is _ThenK and _coconut.len(_coconut_match_temp_58) == 2 else _coconut_match_data_fields(_coconut_match_temp_58, _ThenK, '_ThenK', 2)  #357 (line in Coconut source)
            if _coconut_match_temp_59 is not None:  #357 (line in Coconut source)
                _coconut_match_set_name_above_hints = _coconut_match_temp_59[0]  #357 (line in Coconut source)
                _coconut_match_set_name_above_consumed = _coconut_match_temp_59[1]  #357 (line in Coconut source)
                _coconut_case_match_check_4 = True  #357 (line in Coconut source)
    if _coconut_case_match_check_4:  #357 (line in Coconut source)
        above_hints = _coconut_match_set_name_above_hints  #357 (line in Coconut source)
        above_consumed = _coconut_match_set_name_above_consumed  #357 (line in Coconut source)
        above = _coconut_match_set_name_above  #357 (line in Coconut source)
    if _coconut_case_match_check_4 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_case_match_to_4, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_4, _coconut.list)) and _coconut.isinstance(_coconut_case_match_to_4, _coconut.str_like_types)):  #357 (line in Coconut source)
        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case (_ThenK(above_hints, above_consumed), above):\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #357 (line in Coconut source)
    if _coconut_case_match_check_4 is True:  #357 (line in Coconut source)
        return (_ThenK(hints if consumed else above_hints | hints, consumed or above_consumed), above)  #358 (line in Coconut source)
    if _coconut_case_match_check_4 is False:  #359 (line in Coconut source)
        return (_ThenK(hints, consumed), stack) if hints or consumed else stack  #360 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_then)  #351 (line in Coconut source)


@_coconut_tco  #363 (line in Coconut source)
def _on_failed(frame: _Frame, failed: _Failed, above: _Stack) -> _Reply:  #363 (line in Coconut source)
    _coconut_case_match_to_5 = frame  #364 (line in Coconut source)
    _coconut_case_match_check_5 = False  # type: _coconut.bool  #365 (line in Coconut source)
    if TYPE_CHECKING:  #365 (line in Coconut source)
        _coconut_case_match_to_5_orig = _coconut_case_match_to_5  #365 (line in Coconut source)
        _coconut_match_set_name_hints = _coconut_sentinel  #365 (line in Coconut source)
        _coconut_match_set_name_consumed = _coconut_sentinel  #365 (line in Coconut source)
        hints = _coconut_sentinel  #365 (line in Coconut source)
        consumed = _coconut_sentinel  #365 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_5, _ThenK):  #365 (line in Coconut source)
        _coconut_match_temp_60 = _coconut_case_match_to_5 if _coconut_type(_coconut_case_match_to_5) is _ThenK and _coconut.len(_coconut_case_match_to_5) == 2 else _coconut_match_data_fields(_coconut_case_match_to_5, _ThenK, '_ThenK', 2)  #365 (line in Coconut source)
        if _coconut_match_temp_60 is not None:  #365 (line in Coconut source)
            _coconut_match_set_name_hints = _coconut_match_temp_60[0]  #365 (line in Coconut source)
            _coconut_match_set_name_consumed = _coconut_match_temp_60[1]  #365 (line in Coconut source)
            _coconut_case_match_check_5 = True  #365 (line in Coconut source)
    if _coconut_case_match_check_5:  #365 (line in Coconut source)
        hints = _coconut_match_set_name_hints  #365 (line in Coconut source)
        consumed = _coconut_match_set_name_consumed  #365 (line in Coconut source)
    if _coconut_case_match_check_5 and not (not failed.consumed):  #365 (line in Coconut source)
        _coconut_case_match_check_5 = False  #365 (line in Coconut source)
    if _coconut_case_match_check_5 is True:  #365 (line in Coconut source)
        if TYPE_CHECKING:  #365 (line in Coconut source)
            assert not failed.consumed  #365 (line in Coconut source)
        return _coconut_tail_call_of(_reply)(failed._replace(err=_with_hints(hints, failed.err), consumed=consumed), above)  #366 (line in Coconut source)
    if _coconut_case_match_check_5 is False:  #367 (line in Coconut source)
        if TYPE_CHECKING:  #367 (line in Coconut source)
            _coconut_case_match_to_5 = _coconut_case_match_to_5_orig  #367 (line in Coconut source)
            _coconut_match_set_name_right = _coconut_sentinel  #367 (line in Coconut source)
            _coconut_match_set_name_start = _coconut_sentinel  #367 (line in Coconut source)
            _coconut_match_set_name_st = _coconut_sentinel  #367 (line in Coconut source)
            right = _coconut_sentinel  #367 (line in Coconut source)
            start = _coconut_sentinel  #367 (line in Coconut source)
            st = _coconut_sentinel  #367 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_5, _AltK):  #367 (line in Coconut source)
            _coconut_match_temp_61 = _coconut_case_match_to_5 if _coconut_type(_coconut_case_match_to_5) is _AltK and _coconut.len(_coconut_case_match_to_5) == 3 else _coconut_match_data_fields(_coconut_case_match_to_5, _AltK, '_AltK', 3)  #367 (line in Coconut source)
            if _coconut_match_temp_61 is not None:  #367 (line in Coconut source)
                _coconut_match_set_name_right = _coconut_match_temp_61[0]  #367 (line in Coconut source)
                _coconut_match_set_name_start = _coconut_match_temp_61[1]  #367 (line in Coconut source)
                _coconut_match_set_name_st = _coconut_match_temp_61[2]  #367 (line in Coconut source)
                _coconut_case_match_check_5 = True  #367 (line in Coconut source)
        if _coconut_case_match_check_5:  #367 (line in Coconut source)
            right = _coconut_match_set_name_right  #367 (line in Coconut source)
            start = _coconut_match_set_name_start  #367 (line in Coconut source)
            st = _coconut_match_set_name_st  #367 (line in Coconut source)
        if _coconut_case_match_check_5 and not (not failed.consumed):  #367 (line in Coconut source)
            _coconut_case_match_check_5 = False  #367 (line in Coconut source)
        if _coconut_case_match_check_5 is True:  #367 (line in Coconut source)
            if TYPE_CHECKING:  #367 (line in Coconut source)
                assert not failed.consumed  #367 (line in Coconut source)
            return _coconut_tail_call_of(_parse)(  #368 (line in Coconut source)
                right, start, st, (_OrElseK(failed.err, failed.index, failed.state, start + st.shift), above))  #369 (line in Coconut source)
    if _coconut_case_match_check_5 is False:  #371 (line in Coconut source)
        if TYPE_CHECKING:  #371 (line in Coconut source)
            _coconut_case_match_to_5 = _coconut_case_match_to_5_orig  #371 (line in Coconut source)
            _coconut_match_set_name_err = _coconut_sentinel  #371 (line in Coconut source)
            _coconut_match_set_name_index = _coconut_sentinel  #371 (line in Coconut source)
            _coconut_match_set_name_st = _coconut_sentinel  #371 (line in Coconut source)
            _coconut_match_set_name_start = _coconut_sentinel  #371 (line in Coconut source)
            err = _coconut_sentinel  #371 (line in Coconut source)
            index = _coconut_sentinel  #371 (line in Coconut source)
            st = _coconut_sentinel  #371 (line in Coconut source)
            start = _coconut_sentinel  #371 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_5, _OrElseK):  #371 (line in Coconut source)
            _coconut_match_temp_62 = _coconut_case_match_to_5 if _coconut_type(_coconut_case_match_to_5) is _OrElseK and _coconut.len(_coconut_case_match_to_5) == 4 else _coconut_match_data_fields(_coconut_case_match_to_5, _OrElseK, '_OrElseK', 4)  #371 (line in Coconut source)
            if _coconut_match_temp_62 is not None:  #371 (line in Coconut source)
                _coconut_match_set_name_err = _coconut_match_temp_62[0]  #371 (line in Coconut source)
                _coconut_match_set_name_index = _coconut_match_temp_62[1]  #371 (line in Coconut source)
                _coconut_match_set_name_st = _coconut_match_temp_62[2]  #371 (line in Coconut source)
                _coconut_match_set_name_start = _coconut_match_temp_62[3]  #371 (line in Coconut source)
                _coconut_case_match_check_5 = True  #371 (line in Coconut source)
        if _coconut_case_match_check_5:  #371 (line in Coconut source)
            err = _coconut_match_set_name_err  #371 (line in Coconut source)
            index = _coconut_match_set_name_index  #371 (line in Coconut source)
            st = _coconut_match_set_name_st  #371 (line in Coconut source)
            start = _coconut_match_set_name_start  #371 (line in Coconut source)
        if _coconut_case_match_check_5 is True:  #371 (line in Coconut source)
            further = index + st.shift > failed.index + failed.state.shift  #372 (line in Coconut source)
            return _coconut_tail_call_of(_reply)(  #373 (line in Coconut source)
                _Failed(  #374 (line in Coconut source)
                    mergeError(failed.err, err) if failed.consumed else _combine(start, err, failed.err),  #375 (line in Coconut source)
                    index if further else failed.index,  #376 (line in Coconut source)
                    st if further else failed.state,  #377 (line in Coconut source)
                    failed.consumed),  #378 (line in Coconut source)
                above)  #380 (line in Coconut source)
    if _coconut_case_match_check_5 is False:  #382 (line in Coconut source)
        if TYPE_CHECKING:  #382 (line in Coconut source)
            _coconut_case_match_to_5 = _coconut_case_match_to_5_orig  #382 (line in Coconut source)
            _coconut_match_set_name_items = _coconut_sentinel  #382 (line in Coconut source)
            _coconut_match_set_name_start = _coconut_sentinel  #382 (line in Coconut source)
            _coconut_match_set_name_st = _coconut_sentinel  #382 (line in Coconut source)
            _coconut_match_set_name_hints = _coconut_sentinel  #382 (line in Coconut source)
            items = _coconut_sentinel  #382 (line in Coconut source)
            start = _coconut_sentinel  #382 (line in Coconut source)
            st = _coconut_sentinel  #382 (line in Coconut source)
            hints = _coconut_sentinel  #382 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_5, _ManyK):  #382 (line in Coconut source)
            _coconut_match_temp_63 = _coconut_case_match_to_5 if _coconut_type(_coconut_case_match_to_5) is _ManyK and _coconut.len(_coconut_case_match_to_5) == 5 else _coconut_match_data_fields(_coconut_case_match_to_5, _ManyK, '_ManyK', 5)  #382 (line in Coconut source)
            if _coconut_match_temp_63 is not None:  #382 (line in Coconut source)
                _coconut_match_set_name_items = _coconut_match_temp_63[1]  #382 (line in Coconut source)
                _coconut_match_set_name_start = _coconut_match_temp_63[2]  #382 (line in Coconut source)
                _coconut_match_set_name_st = _coconut_match_temp_63[3]  #382 (line in Coconut source)
                _coconut_match_set_name_hints = _coconut_match_temp_63[4]  #382 (line in Coconut source)
                _coconut_case_match_check_5 = True  #382 (line in Coconut source)
        if _coconut_case_match_check_5:  #382 (line in Coconut source)
            items = _coconut_match_set_name_items  #382 (line in Coconut source)
            start = _coconut_match_set_name_start  #382 (line in Coconut source)
            st = _coconut_match_set_name_st  #382 (line in Coconut source)
            hints = _coconut_match_set_name_hints  #382 (line in Coconut source)
        if _coconut_case_match_check_5 and not (not failed.consumed):  #382 (line in Coconut source)
            _coconut_case_match_check_5 = False  #382 (line in Coconut source)
        if _coconut_case_match_check_5 is True:  #382 (line in Coconut source)
            if TYPE_CHECKING:  #382 (line in Coconut source)
                assert not failed.consumed  #382 (line in Coconut source)
            return _coconut_tail_call_of(_reply)(  #383 (line in Coconut source)
                _Ok(_pushed(items), start, st, hints | _to_hints(failed.err, start + st.shift), items != ()), above)  #384 (line in Coconut source)
    if _coconut_case_match_check_5 is False:  #386 (line in Coconut source)
        if TYPE_CHECKING:  #386 (line in Coconut source)
            _coconut_case_match_to_5 = _coconut_case_match_to_5_orig  #386 (line in Coconut source)
            _coconut_match_set_name_start = _coconut_sentinel  #386 (line in Coconut source)
            _coconut_match_set_name_st = _coconut_sentinel  #386 (line in Coconut source)
            start = _coconut_sentinel  #386 (line in Coconut source)
            st = _coconut_sentinel  #386 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_5, _TryK):  #386 (line in Coconut source)
            _coconut_match_temp_64 = _coconut_case_match_to_5 if _coconut_type(_coconut_case_match_to_5) is _TryK and _coconut.len(_coconut_case_match_to_5) == 2 else _coconut_match_data_fields(_coconut_case_match_to_5, _TryK, '_TryK', 2)  #386 (line in Coconut source)
            if _coconut_match_temp_64 is not None:  #386 (line in Coconut source)
                _coconut_match_set_name_start = _coconut_match_temp_64[0]  #386 (line in Coconut source)
                _coconut_match_set_name_st = _coconut_match_temp_64[1]  #386 (line in Coconut source)
                _coconut_case_match_check_5 = True  #386 (line in Coconut source)
        if _coconut_case_match_check_5:  #386 (line in Coconut source)
            start = _coconut_match_set_name_start  #386 (line in Coconut source)
            st = _coconut_match_set_name_st  #386 (line in Coconut source)
        if _coconut_case_match_check_5 is True:  #386 (line in Coconut source)
            return _coconut_tail_call_of(_reply)(_Failed(failed.err, start, st, False), above)  #387 (line in Coconut source)
    if _coconut_case_match_check_5 is False:  #388 (line in Coconut source)
        if TYPE_CHECKING:  #388 (line in Coconut source)
            _coconut_case_match_to_5 = _coconut_case_match_to_5_orig  #388 (line in Coconut source)
            _coconut_match_set_name_name = _coconut_sentinel  #388 (line in Coconut source)
            name = _coconut_sentinel  #388 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_5, _LabelK):  #388 (line in Coconut source)
            _coconut_match_temp_65 = _coconut_case_match_to_5 if _coconut_type(_coconut_case_match_to_5) is _LabelK and _coconut.len(_coconut_case_match_to_5) == 1 else _coconut_match_data_fields(_coconut_case_match_to_5, _LabelK, '_LabelK', 1)  #388 (line in Coconut source)
            if _coconut_match_temp_65 is not None:  #388 (line in Coconut source)
                _coconut_match_set_name_name = _coconut_match_temp_65[0]  #388 (line in Coconut source)
                _coconut_case_match_check_5 = True  #388 (line in Coconut source)
        if _coconut_case_match_check_5:  #388 (line in Coconut source)
            name = _coconut_match_set_name_name  #388 (line in Coconut source)
        if _coconut_case_match_check_5 and not (not failed.consumed):  #388 (line in Coconut source)
            _coconut_case_match_check_5 = False  #388 (line in Coconut source)
        if _coconut_case_match_check_5 is True:  #388 (line in Coconut source)
            if TYPE_CHECKING:  #388 (line in Coconut source)
                assert not failed.consumed  #388 (line in Coconut source)
            return _coconut_tail_call_of(_reply)(failed._replace(err=_relabel(name, failed.err)), above)  #389 (line in Coconut source)
    if _coconut_case_match_check_5 is False:  #390 (line in Coconut source)
        if TYPE_CHECKING:  #390 (line in Coconut source)
            _coconut_case_match_to_5 = _coconut_case_match_to_5_orig  #390 (line in Coconut source)
            _coconut_match_set_name_start = _coconut_sentinel  #390 (line in Coconut source)
            _coconut_match_set_name_st = _coconut_sentinel  #390 (line in Coconut source)
            start = _coconut_sentinel  #390 (line in Coconut source)
            st = _coconut_sentinel  #390 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_5, _NotFollowedByK):  #390 (line in Coconut source)
            _coconut_match_temp_66 = _coconut_case_match_to_5 if _coconut_type(_coconut_case_match_to_5) is _NotFollowedByK and _coconut.len(_coconut_case_match_to_5) == 2 else _coconut_match_data_fields(_coconut_case_match_to_5, _NotFollowedByK, '_NotFollowedByK', 2)  #390 (line in Coconut source)
            if _coconut_match_temp_66 is not None:  #390 (line in Coconut source)
                _coconut_match_set_name_start = _coconut_match_temp_66[0]  #390 (line in Coconut source)
                _coconut_match_set_name_st = _coconut_match_temp_66[1]  #390 (line in Coconut source)
                _coconut_case_match_check_5 = True  #390 (line in Coconut source)
        if _coconut_case_match_check_5:  #390 (line in Coconut source)
            start = _coconut_match_set_name_start  #390 (line in Coconut source)
            st = _coconut_match_set_name_st  #390 (line in Coconut source)
        if _coconut_case_match_check_5 is True:  #390 (line in Coconut source)
            return _coconut_tail_call_of(_reply)(_Ok((), start, st, _no_hints, False), above)  #391 (line in Coconut source)
    if _coconut_case_match_check_5 is False:  #392 (line in Coconut source)
        if TYPE_CHECKING:  #392 (line in Coconut source)
            _coconut_case_match_to_5 = _coconut_case_match_to_5_orig  #392 (line in Coconut source)
            _coconut_match_set_name_handler = _coconut_sentinel  #392 (line in Coconut source)
            handler = _coconut_sentinel  #392 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_5, _RecoverK):  #392 (line in Coconut source)
            _coconut_match_temp_67 = _coconut_case_match_to_5 if _coconut_type(_coconut_case_match_to_5) is _RecoverK and _coconut.len(_coconut_case_match_to_5) == 1 else _coconut_match_data_fields(_coconut_case_match_to_5, _RecoverK, '_RecoverK', 1)  #392 (line in Coconut source)
            if _coconut_match_temp_67 is not None:  #392 (line in Coconut source)
                _coconut_match_set_name_handler = _coconut_match_temp_67[0]  #392 (line in Coconut source)
                _coconut_case_match_check_5 = True  #392 (line in Coconut source)
        if _coconut_case_match_check_5:  #392 (line in Coconut source)
            handler = _coconut_match_set_name_handler  #392 (line in Coconut source)
        if _coconut_case_match_check_5 is True:  #392 (line in Coconut source)
            return _coconut_tail_call_of(_parse)(asParsec(handler(failed.err)), failed.index, failed.state, (_RecoveringK(failed), above))  #393 (line in Coconut source)
    if _coconut_case_match_check_5 is False:  #394 (line in Coconut source)
        if TYPE_CHECKING:  #394 (line in Coconut source)
            _coconut_case_match_to_5 = _coconut_case_match_to_5_orig  #394 (line in Coconut source)
            _coconut_match_set_name_first = _coconut_sentinel  #394 (line in Coconut source)
            first = _coconut_sentinel  #394 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_5, _RecoveringK):  #394 (line in Coconut source)
            _coconut_match_temp_68 = _coconut_case_match_to_5 if _coconut_type(_coconut_case_match_to_5) is _RecoveringK and _coconut.len(_coconut_case_match_to_5) == 1 else _coconut_match_data_fields(_coconut_case_match_to_5, _RecoveringK, '_RecoveringK', 1)  #394 (line in Coconut source)
            if _coconut_match_temp_68 is not None:  #394 (line in Coconut source)
                _coconut_match_set_name_first = _coconut_match_temp_68[0]  #394 (line in Coconut source)
                _coconut_case_match_check_5 = True  #394 (line in Coconut source)
        if _coconut_case_match_check_5:  #394 (line in Coconut source)
            first = _coconut_match_set_name_first  #394 (line in Coconut source)
        if _coconut_case_match_check_5 is True:  #394 (line in Coconut source)
            return _coconut_tail_call_of(_reply)(first, above)  #395 (line in Coconut source)
    if _coconut_case_match_check_5 is False:  #396 (line in Coconut source)
        if TYPE_CHECKING:  #396 (line in Coconut source)
            _coconut_case_match_to_5 = _coconut_case_match_to_5_orig  #396 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_5, _ObserveK):  #396 (line in Coconut source)
            _coconut_match_temp_69 = _coconut_case_match_to_5 if _coconut_type(_coconut_case_match_to_5) is _ObserveK and _coconut.len(_coconut_case_match_to_5) == 0 else _coconut_match_data_fields(_coconut_case_match_to_5, _ObserveK, '_ObserveK', 0)  #396 (line in Coconut source)
            if _coconut_match_temp_69 is not None:  #396 (line in Coconut source)
                _coconut_case_match_check_5 = True  #396 (line in Coconut source)
        if _coconut_case_match_check_5 is True:  #396 (line in Coconut source)
            return _coconut_tail_call_of(_reply)(  #397 (line in Coconut source)
                _Ok(  #398 (line in Coconut source)
                    Left(failed.err),  #399 (line in Coconut source)
                    failed.index,  #400 (line in Coconut source)
                    failed.state,  #401 (line in Coconut source)
                    _no_hints if failed.consumed else _to_hints(failed.err, failed.index + failed.state.shift),  #402 (line in Coconut source)
                    failed.consumed),  #403 (line in Coconut source)
                above)  #405 (line in Coconut source)
    if _coconut_case_match_check_5 is False:  #407 (line in Coconut source)
        if TYPE_CHECKING:  #407 (line in Coconut source)
            _coconut_case_match_to_5 = _coconut_case_match_to_5_orig  #407 (line in Coconut source)
            _coconut_match_set_name_report = _coconut_sentinel  #407 (line in Coconut source)
            _coconut_match_set_name_start = _coconut_sentinel  #407 (line in Coconut source)
            _coconut_match_set_name_st = _coconut_sentinel  #407 (line in Coconut source)
            report = _coconut_sentinel  #407 (line in Coconut source)
            start = _coconut_sentinel  #407 (line in Coconut source)
            st = _coconut_sentinel  #407 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_5, _WatchK):  #407 (line in Coconut source)
            _coconut_match_temp_70 = _coconut_case_match_to_5 if _coconut_type(_coconut_case_match_to_5) is _WatchK and _coconut.len(_coconut_case_match_to_5) == 3 else _coconut_match_data_fields(_coconut_case_match_to_5, _WatchK, '_WatchK', 3)  #407 (line in Coconut source)
            if _coconut_match_temp_70 is not None:  #407 (line in Coconut source)
                _coconut_match_set_name_report = _coconut_match_temp_70[0]  #407 (line in Coconut source)
                _coconut_match_set_name_start = _coconut_match_temp_70[1]  #407 (line in Coconut source)
                _coconut_match_set_name_st = _coconut_match_temp_70[2]  #407 (line in Coconut source)
                _coconut_case_match_check_5 = True  #407 (line in Coconut source)
        if _coconut_case_match_check_5:  #407 (line in Coconut source)
            report = _coconut_match_set_name_report  #407 (line in Coconut source)
            start = _coconut_match_set_name_start  #407 (line in Coconut source)
            st = _coconut_match_set_name_st  #407 (line in Coconut source)
        if _coconut_case_match_check_5 is True:  #407 (line in Coconut source)
            report(st, start, failed)  #408 (line in Coconut source)
            return _coconut_tail_call_of(_reply)(failed, above)  #409 (line in Coconut source)
    if _coconut_case_match_check_5 is False:  #410 (line in Coconut source)
        pass  #411 (line in Coconut source)
    return _coconut_tail_call_of(_reply)(failed, above)  #412 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_on_failed)  #363 (line in Coconut source)


def _to_hints(err: ParseError, offset: int) -> _Hints:  #415 (line in Coconut source)
    return err.expected if (isinstance)(err, TrivialError) and err.offset == offset else _no_hints  #416 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_to_hints)  #415 (line in Coconut source)


@_coconut_tco  #419 (line in Coconut source)
def _with_hints(hints: _Hints, err: ParseError) -> ParseError:  #419 (line in Coconut source)
    if hints and (isinstance)(err, TrivialError):  #420 (line in Coconut source)
        return _coconut_tail_call_of(err._replace)(expected=err.expected | hints)  #420 (line in Coconut source)
    return err  #420 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_with_hints)  #419 (line in Coconut source)


@_coconut_tco  #423 (line in Coconut source)
def _relabel(name: str, err: ParseError) -> ParseError:  #423 (line in Coconut source)
    if (isinstance)(err, TrivialError):  #424 (line in Coconut source)
        return _coconut_tail_call_of(err._replace)(expected=_coconut.frozenset([Label(name)]) if name else _no_hints)  #424 (line in Coconut source)
    return err  #424 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_relabel)  #423 (line in Coconut source)


@_coconut_tco  #427 (line in Coconut source)
def _combine(start: int, e1: ParseError, e2: ParseError) -> ParseError:  #427 (line in Coconut source)
    """
    Combines the errors of two alternatives that failed without consuming
    input. One that failed where they started wins over one that failed
    later (which only happens if it was wrapped in try_).
    """  #432 (line in Coconut source)
    _coconut_case_match_to_6 = (e1, e2)  #433 (line in Coconut source)
    _coconut_case_match_check_6 = False  # type: _coconut.bool  #434 (line in Coconut source)
    if TYPE_CHECKING:  #434 (line in Coconut source)
        _coconut_case_match_to_6_orig = _coconut_case_match_to_6  #434 (line in Coconut source)
        _coconut_match_set_name_o1 = _coconut_sentinel  #434 (line in Coconut source)
        _coconut_match_set_name_o2 = _coconut_sentinel  #434 (line in Coconut source)
        o1 = _coconut_sentinel  #434 (line in Coconut source)
        o2 = _coconut_sentinel  #434 (line in Coconut source)
    if ((_coconut.isinstance(_coconut_case_match_to_6, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_6, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_6, _coconut.abc.Sequence))) and (_coconut.len(_coconut_case_match_to_6) == 2):  #434 (line in Coconut source)
        _coconut_match_temp_71 = _coconut_case_match_to_6[0]  #434 (line in Coconut source)
        _coconut_match_temp_72 = _coconut_case_match_to_6[1]  #434 (line in Coconut source)
        if (_coconut.isinstance(_coconut_match_temp_71, TrivialError)) and (_coconut.isinstance(_coconut_match_temp_72, TrivialError)):  #434 (line in Coconut source)
            _coconut_match_temp_73 = _coconut_match_fields(_coconut_match_temp_71, TrivialError, 'TrivialError', 3)  #434 (line in Coconut source)
            _coconut_match_temp_74 = _coconut_match_fields(_coconut_match_temp_72, TrivialError, 'TrivialError', 3)  #434 (line in Coconut source)
            if (_coconut_match_temp_73 is not None) and (_coconut_match_temp_74 is not None):  #434 (line in Coconut source)
                _coconut_match_set_name_o1 = _coconut_match_temp_73[0]  #434 (line in Coconut source)
                _coconut_match_set_name_o2 = _coconut_match_temp_74[0]  #434 (line in Coconut source)
                _coconut_case_match_check_6 = True  #434 (line in Coconut source)
    if _coconut_case_match_check_6:  #434 (line in Coconut source)
        o1 = _coconut_match_set_name_o1  #434 (line in Coconut source)
        o2 = _coconut_match_set_name_o2  #434 (line in Coconut source)
    if _coconut_case_match_check_6 and not (o1 == start < o2):  #434 (line in Coconut source)
        _coconut_case_match_check_6 = False  #434 (line in Coconut source)
    if _coconut_case_match_check_6 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_case_match_to_6, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_6, _coconut.list)) and _coconut.isinstance(_coconut_case_match_to_6, _coconut.str_like_types)):  #434 (line in Coconut source)
        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case (TrivialError(o1, _, _), TrivialError(o2, _, _)) if o1 == start < o2:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #434 (line in Coconut source)
    if _coconut_case_match_check_6 is True:  #434 (line in Coconut source)
        if TYPE_CHECKING:  #434 (line in Coconut source)
            assert o1 == start < o2  #434 (line in Coconut source)
        return e1  #435 (line in Coconut source)
    if _coconut_case_match_check_6 is False:  #436 (line in Coconut source)
        if TYPE_CHECKING:  #436 (line in Coconut source)
            _coconut_case_match_to_6 = _coconut_case_match_to_6_orig  #436 (line in Coconut source)
            _coconut_match_set_name_o1 = _coconut_sentinel  #436 (line in Coconut source)
            _coconut_match_set_name_o2 = _coconut_sentinel  #436 (line in Coconut source)
            o1 = _coconut_sentinel  #436 (line in Coconut source)
            o2 = _coconut_sentinel  #436 (line in Coconut source)
        if ((_coconut.isinstance(_coconut_case_match_to_6, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_6, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_6, _coconut.abc.Sequence))) and (_coconut.len(_coconut_case_match_to_6) == 2):  #436 (line in Coconut source)
            _coconut_match_temp_75 = _coconut_case_match_to_6[0]  #436 (line in Coconut source)
            _coconut_match_temp_76 = _coconut_case_match_to_6[1]  #436 (line in Coconut source)
            if (_coconut.isinstance(_coconut_match_temp_75, TrivialError)) and (_coconut.isinstance(_coconut_match_temp_76, TrivialError)):  #436 (line in Coconut source)
                _coconut_match_temp_77 = _coconut_match_fields(_coconut_match_temp_75, TrivialError, 'TrivialError', 3)  #436 (line in Coconut source)
                _coconut_match_temp_78 = _coconut_match_fields(_coconut_match_temp_76, TrivialError, 'TrivialError', 3)  #436 (line in Coconut source)
                if (_coconut_match_temp_77 is not None) and (_coconut_match_temp_78 is not None):  #436 (line in Coconut source)
                    _coconut_match_set_name_o1 = _coconut_match_temp_77[0]  #436 (line in Coconut source)
                    _coconut_match_set_name_o2 = _coconut_match_temp_78[0]  #436 (line in Coconut source)
                    _coconut_case_match_check_6 = True  #436 (line in Coconut source)
        if _coconut_case_match_check_6:  #436 (line in Coconut source)
            o1 = _coconut_match_set_name_o1  #436 (line in Coconut source)
            o2 = _coconut_match_set_name_o2  #436 (line in Coconut source)
        if _coconut_case_match_check_6 and not (o2 == start < o1):  #436 (line in Coconut source)
            _coconut_case_match_check_6 = False  #436 (line in Coconut source)
        if _coconut_case_match_check_6 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_case_match_to_6, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_6, _coconut.list)) and _coconut.isinstance(_coconut_case_match_to_6, _coconut.str_like_types)):  #436 (line in Coconut source)
            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case (TrivialError(o1, _, _), TrivialError(o2, _, _)) if o2 == start < o1:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #436 (line in Coconut source)
        if _coconut_case_match_check_6 is True:  #436 (line in Coconut source)
            if TYPE_CHECKING:  #436 (line in Coconut source)
                assert o2 == start < o1  #436 (line in Coconut source)
            return e2  #437 (line in Coconut source)
    if _coconut_case_match_check_6 is False:  #438 (line in Coconut source)
        return _coconut_tail_call_of(mergeError)(e2, e1)  #439 (line in Coconut source)


# Running parsers:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_combine)  #427 (line in Coconut source)


_coconut_typevar_A_3 = _coconut.typing.TypeVar("_coconut_typevar_A_3", infer_variance=True)  #445 (line in Coconut source)

def runParser(p: Parsec[_coconut_typevar_A_3], name: str, inp: T.Any) -> Either[ParseErrorBundle, _coconut_typevar_A_3]:  #445 (line in Coconut source)
    """
    runParser :: Parsec e s a -> String -> s -> Either (ParseErrorBundle s e) a
    -- runs a parser on the input from the file (or whatever else) name
    """  #449 (line in Coconut source)
    return runParser_(p, initialState(name, inp))[1]  #450 (line in Coconut source)


#: parse :: Parsec e s a -> String -> s -> Either (ParseErrorBundle s e) a
if not TYPE_CHECKING: _coconut_lazy_annotate_def(runParser)  #445 (line in Coconut source)


parse = runParser  #454 (line in Coconut source)


_coconut_typevar_A_4 = _coconut.typing.TypeVar("_coconut_typevar_A_4", infer_variance=True)  #457 (line in Coconut source)

def runParser_(p: Parsec[_coconut_typevar_A_4], state: State) -> (_coconut.typing.Tuple[State, Either[ParseErrorBundle, _coconut_typevar_A_4]]):  #457 (line in Coconut source)
    """
    runParser' :: Parsec e s a -> State s e -> (State s e, Either (ParseErrorBundle s e) a)
    -- starts from any state, and also returns the final one
    """  #461 (line in Coconut source)
    _coconut_where_start_0 = _from_state(state)  #463 (line in Coconut source)
    _coconut_where_reply_0 = _parse(asParsec(p), 0, _coconut_where_start_0, ())  #464 (line in Coconut source)


    return (_state(_coconut_where_reply_0.state, _coconut_where_reply_0.index), _result(_coconut_where_reply_0, state.statePosState))  #462 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(runParser_)  #457 (line in Coconut source)


if TYPE_CHECKING:  #467 (line in Coconut source)
    @_coconut_tco  #467 (line in Coconut source)
    def _result(reply: _Reply, pst: PosState) -> Either[ParseErrorBundle, T.Any]:  #467 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #467 (line in Coconut source)
    def _coconut_case_def_exhaustiveness_check_0_0(reply: _Reply, pst: PosState) -> None:  #467 (line in Coconut source)
        if _coconut.isinstance(reply, _Failed) or _coconut.isinstance(reply, _Ok):  #467 (line in Coconut source)
            pass  #467 (line in Coconut source)
        else:  #467 (line in Coconut source)
            _coconut.match_must_be_total(reply)  #467 (line in Coconut source)

else:  #467 (line in Coconut source)
    @_coconut_tco  #467 (line in Coconut source)
    @_coconut_match_params('1 reply, pst', {"reply": '_Reply', "pst": 'PosState', "return": 'Either[ParseErrorBundle, T.Any]'})  #468 (line in Coconut source)
    def _result(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #467 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #467 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #467 (line in Coconut source)

        if TYPE_CHECKING:  #467 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #467 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #467 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #467 (line in Coconut source)
        if not _coconut_match_check_1:  #469 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #469 (line in Coconut source)
            if TYPE_CHECKING:  #469 (line in Coconut source)
                _coconut_match_set_name_err = _coconut_sentinel  #469 (line in Coconut source)
                _coconut_match_set_name_st = _coconut_sentinel  #469 (line in Coconut source)
                _coconut_match_set_name_pst = _coconut_sentinel  #469 (line in Coconut source)
                err = _coconut_sentinel  #469 (line in Coconut source)
                st = _coconut_sentinel  #469 (line in Coconut source)
                pst = _coconut_sentinel  #469 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("pst" in _coconut_match_kwargs)):  #469 (line in Coconut source)
                _coconut_match_temp_79 = _coconut_match_args[0]  #469 (line in Coconut source)
                _coconut_match_temp_80 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("pst")  #469 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_79, _Failed):  #469 (line in Coconut source)
                    _coconut_match_temp_81 = _coconut_match_temp_79 if _coconut_type(_coconut_match_temp_79) is _Failed and _coconut.len(_coconut_match_temp_79) == 4 else _coconut_match_data_fields(_coconut_match_temp_79, _Failed, '_Failed', 4)  #469 (line in Coconut source)
                    _coconut_match_set_name_pst = _coconut_match_temp_80  #469 (line in Coconut source)
                    if _coconut_match_temp_81 is not None:  #469 (line in Coconut source)
                        _coconut_match_set_name_err = _coconut_match_temp_81[0]  #469 (line in Coconut source)
                        _coconut_match_set_name_st = _coconut_match_temp_81[2]  #469 (line in Coconut source)
                        if not _coconut_match_kwargs:  #469 (line in Coconut source)
                            _coconut_match_check_1 = True  #469 (line in Coconut source)
            if _coconut_match_check_1:  #469 (line in Coconut source)
                err = _coconut_match_set_name_err  #469 (line in Coconut source)
                st = _coconut_match_set_name_st  #469 (line in Coconut source)
                pst = _coconut_match_set_name_pst  #469 (line in Coconut source)

                return _coconut_tail_call_of(Left)(_bundle([err,] + st.errors, pst))  #469 (line in Coconut source)

        if not _coconut_match_check_1:  #470 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #470 (line in Coconut source)
            if TYPE_CHECKING:  #470 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #470 (line in Coconut source)
                _coconut_match_set_name_st = _coconut_sentinel  #470 (line in Coconut source)
                _coconut_match_set_name_pst = _coconut_sentinel  #470 (line in Coconut source)
                st = _coconut_sentinel  #470 (line in Coconut source)
                pst = _coconut_sentinel  #470 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("pst" in _coconut_match_kwargs)):  #470 (line in Coconut source)
                _coconut_match_temp_82 = _coconut_match_args[0]  #470 (line in Coconut source)
                _coconut_match_temp_83 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("pst")  #470 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_82, _Ok):  #470 (line in Coconut source)
                    _coconut_match_temp_84 = _coconut_match_temp_82 if _coconut_type(_coconut_match_temp_82) is _Ok and _coconut.len(_coconut_match_temp_82) == 5 else _coconut_match_data_fields(_coconut_match_temp_82, _Ok, '_Ok', 5)  #470 (line in Coconut source)
                    _coconut_match_set_name_pst = _coconut_match_temp_83  #470 (line in Coconut source)
                    if _coconut_match_temp_84 is not None:  #470 (line in Coconut source)
                        _coconut_match_set_name_st = _coconut_match_temp_84[2]  #470 (line in Coconut source)
                        if not _coconut_match_kwargs:  #470 (line in Coconut source)
                            _coconut_match_check_1 = True  #470 (line in Coconut source)
            if _coconut_match_check_1:  #470 (line in Coconut source)
                st = _coconut_match_set_name_st  #470 (line in Coconut source)
                pst = _coconut_match_set_name_pst  #470 (line in Coconut source)
                if st.errors:  #470 (line in Coconut source)

                    return _coconut_tail_call_of(Left)(_bundle(st.errors, pst))  #470 (line in Coconut source)
                else:  #470 (line in Coconut source)
                    _coconut_match_check_1 = False  #470 (line in Coconut source)

        if not _coconut_match_check_1:  #471 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #471 (line in Coconut source)
            if TYPE_CHECKING:  #471 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #471 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  #471 (line in Coconut source)
                x = _coconut_sentinel  #471 (line in Coconut source)
            if _coconut_match_args_len == 2:  #471 (line in Coconut source)
                _coconut_match_temp_85 = _coconut_match_args[0]  #471 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_85, _Ok):  #471 (line in Coconut source)
                    _coconut_match_temp_86 = _coconut_match_temp_85 if _coconut_type(_coconut_match_temp_85) is _Ok and _coconut.len(_coconut_match_temp_85) == 5 else _coconut_match_data_fields(_coconut_match_temp_85, _Ok, '_Ok', 5)  #471 (line in Coconut source)
                    if _coconut_match_temp_86 is not None:  #471 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_86[0]  #471 (line in Coconut source)
                        if not _coconut_match_kwargs:  #471 (line in Coconut source)
                            _coconut_match_check_1 = True  #471 (line in Coconut source)
            if _coconut_match_check_1:  #471 (line in Coconut source)
                x = _coconut_match_set_name_x  #471 (line in Coconut source)

                return _coconut_tail_call_of(Right)(x)  #471 (line in Coconut source)



        if _coconut_match_check_1 is False:  #467 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _result:', _coconut_match_args)  #467 (line in Coconut source)




@_coconut_tco  #474 (line in Coconut source)
def _bundle(errors: T.List[ParseError], pst: PosState) -> ParseErrorBundle:  #474 (line in Coconut source)
    return _coconut_tail_call_of(ParseErrorBundle)(fromList(sorted(errors, key=errorOffset)), pst)  #475 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_bundle)  #474 (line in Coconut source)


_coconut_typevar_A_5 = _coconut.typing.TypeVar("_coconut_typevar_A_5", infer_variance=True)  #478 (line in Coconut source)

@_coconut_tco  #478 (line in Coconut source)
def parseMaybe(p: Parsec[_coconut_typevar_A_5], inp: T.Any) -> Maybe[_coconut_typevar_A_5]:  #478 (line in Coconut source)
    """
    parseMaybe :: Parsec e s a -> s -> Maybe a
    -- p has to parse all of the input
    """  #482 (line in Coconut source)
    _coconut_case_match_to_7 = parse(asParsec(p).__bind__(lambda x: eof.__fmap__(const(x))), "", inp)  #483 (line in Coconut source)
    _coconut_case_match_check_7 = False  # type: _coconut.bool  #484 (line in Coconut source)
    if TYPE_CHECKING:  #484 (line in Coconut source)
        _coconut_case_match_to_7_orig = _coconut_case_match_to_7  #484 (line in Coconut source)
        _coconut_match_set_name_x = _coconut_sentinel  #484 (line in Coconut source)
        x = _coconut_sentinel  #484 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_7, Right):  #484 (line in Coconut source)
        _coconut_match_temp_87 = _coconut_match_fields(_coconut_case_match_to_7, Right, 'Right', 1)  #484 (line in Coconut source)
        if _coconut_match_temp_87 is not None:  #484 (line in Coconut source)
            _coconut_match_set_name_x = _coconut_match_temp_87[0]  #484 (line in Coconut source)
            _coconut_case_match_check_7 = True  #484 (line in Coconut source)
    if _coconut_case_match_check_7:  #484 (line in Coconut source)
        x = _coconut_match_set_name_x  #484 (line in Coconut source)
    if _coconut_case_match_check_7 is True:  #484 (line in Coconut source)
        return _coconut_tail_call_of(Just)(x)  #484 (line in Coconut source)
    if _coconut_case_match_check_7 is False:  #485 (line in Coconut source)
        if TYPE_CHECKING:  #485 (line in Coconut source)
            _coconut_case_match_to_7 = _coconut_case_match_to_7_orig  #485 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_7, Left):  #485 (line in Coconut source)
            _coconut_match_temp_88 = _coconut_match_fields(_coconut_case_match_to_7, Left, 'Left', 1)  #485 (line in Coconut source)
            if _coconut_match_temp_88 is not None:  #485 (line in Coconut source)
                _coconut_case_match_check_7 = True  #485 (line in Coconut source)
        if _coconut_case_match_check_7 is True:  #485 (line in Coconut source)
            return nothing  #485 (line in Coconut source)


    if _coconut_case_match_check_7 is False:  #483 (line in Coconut source)
        if TYPE_CHECKING:  #483 (line in Coconut source)
            _coconut_case_match_to_7 = _coconut_case_match_to_7_orig  #483 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_7, Right) or _coconut.isinstance(_coconut_case_match_to_7, Left):  #483 (line in Coconut source)
                _coconut.match_already_handled()  #483 (line in Coconut source)
            else:  #483 (line in Coconut source)
                _coconut.match_must_be_total(_coconut_case_match_to_7)  #483 (line in Coconut source)
                _coconut.match_unhandled(_coconut_case_match_to_7)  #483 (line in Coconut source)

    raise _coconut_MatchError('return match parse(asParsec(p).__bind__(x => eof.__fmap__(const(x))), "", inp):', _coconut_case_match_to_7)  #483 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(parseMaybe)  #478 (line in Coconut source)


@_coconut_tco  #488 (line in Coconut source)
def parseTest(p: Parsec[T.Any], inp: T.Any) -> IO[Unit]:  #488 (line in Coconut source)
    """
    parseTest :: (ShowErrorComponent e, Show a, ...) => Parsec e s a -> s -> IO ()
    -- prints the result, or the error
    """  #492 (line in Coconut source)
    _coconut_case_match_to_8 = parse(p, "", inp)  #493 (line in Coconut source)
    _coconut_case_match_check_8 = False  # type: _coconut.bool  #494 (line in Coconut source)
    if TYPE_CHECKING:  #494 (line in Coconut source)
        _coconut_case_match_to_8_orig = _coconut_case_match_to_8  #494 (line in Coconut source)
        _coconut_match_set_name_x = _coconut_sentinel  #494 (line in Coconut source)
        x = _coconut_sentinel  #494 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_8, Right):  #494 (line in Coconut source)
        _coconut_match_temp_89 = _coconut_match_fields(_coconut_case_match_to_8, Right, 'Right', 1)  #494 (line in Coconut source)
        if _coconut_match_temp_89 is not None:  #494 (line in Coconut source)
            _coconut_match_set_name_x = _coconut_match_temp_89[0]  #494 (line in Coconut source)
            _coconut_case_match_check_8 = True  #494 (line in Coconut source)
    if _coconut_case_match_check_8:  #494 (line in Coconut source)
        x = _coconut_match_set_name_x  #494 (line in Coconut source)
    if _coconut_case_match_check_8 is True:  #494 (line in Coconut source)
        return _coconut_tail_call_of(putStrLn)(show(x))  #494 (line in Coconut source)
    if _coconut_case_match_check_8 is False:  #495 (line in Coconut source)
        if TYPE_CHECKING:  #495 (line in Coconut source)
            _coconut_case_match_to_8 = _coconut_case_match_to_8_orig  #495 (line in Coconut source)
            _coconut_match_set_name_bundle = _coconut_sentinel  #495 (line in Coconut source)
            bundle = _coconut_sentinel  #495 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_8, Left):  #495 (line in Coconut source)
            _coconut_match_temp_90 = _coconut_match_fields(_coconut_case_match_to_8, Left, 'Left', 1)  #495 (line in Coconut source)
            if _coconut_match_temp_90 is not None:  #495 (line in Coconut source)
                _coconut_match_set_name_bundle = _coconut_match_temp_90[0]  #495 (line in Coconut source)
                _coconut_case_match_check_8 = True  #495 (line in Coconut source)
        if _coconut_case_match_check_8:  #495 (line in Coconut source)
            bundle = _coconut_match_set_name_bundle  #495 (line in Coconut source)
        if _coconut_case_match_check_8 is True:  #495 (line in Coconut source)
            return _coconut_tail_call_of(putStr)(errorBundlePretty(bundle))  #495 (line in Coconut source)


# Failing:


    if _coconut_case_match_check_8 is False:  #493 (line in Coconut source)
        if TYPE_CHECKING:  #493 (line in Coconut source)
            _coconut_case_match_to_8 = _coconut_case_match_to_8_orig  #493 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_8, Right) or _coconut.isinstance(_coconut_case_match_to_8, Left):  #493 (line in Coconut source)
                _coconut.match_already_handled()  #493 (line in Coconut source)
            else:  #493 (line in Coconut source)
                _coconut.match_must_be_total(_coconut_case_match_to_8)  #493 (line in Coconut source)
                _coconut.match_unhandled(_coconut_case_match_to_8)  #493 (line in Coconut source)

    raise _coconut_MatchError('return match parse(p, "", inp):', _coconut_case_match_to_8)  #493 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(parseTest)  #488 (line in Coconut source)


def parseError(err: ParseError) -> Parsec[T.Any]:  #501 (line in Coconut source)
    """
    parseError :: MonadParsec e s m => ParseError s e -> m a
    -- fails with err
    """  #505 (line in Coconut source)
    return _Prim(lambda st, idx: _Failed(err, idx, st, False))  #506 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(parseError)  #501 (line in Coconut source)


def failure(unexpected: Maybe[ErrorItem], expected: _coconut.typing.Iterable[ErrorItem]) -> Parsec[T.Any]:  #509 (line in Coconut source)
    """
    failure :: MonadParsec e s m => Maybe (ErrorItem (Token s)) -> Set (ErrorItem (Token s)) -> m a
    """  #512 (line in Coconut source)
    return _Prim(lambda st, idx: _failed(st, idx, unexpected, frozenset(expected)))  #513 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(failure)  #509 (line in Coconut source)


def fancyFailure(errors: _coconut.typing.Iterable[ErrorFancy]) -> Parsec[T.Any]:  #516 (line in Coconut source)
    """
    fancyFailure :: MonadParsec e s m => Set (ErrorFancy e) -> m a
    """  #519 (line in Coconut source)
    return _Prim(lambda st, idx: _Failed(FancyError(idx + st.shift, frozenset(errors)), idx, st, False))  #520 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fancyFailure)  #516 (line in Coconut source)


@_coconut_tco  #523 (line in Coconut source)
def unexpected(item: ErrorItem) -> Parsec[T.Any]:  #523 (line in Coconut source)
    """
    unexpected :: MonadParsec e s m => ErrorItem (Token s) -> m a
    """  #526 (line in Coconut source)
    return _coconut_tail_call_of(failure)(Just(item), ())  #527 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(unexpected)  #523 (line in Coconut source)


@_coconut_tco  #530 (line in Coconut source)
def customFailure(error: T.Any) -> Parsec[T.Any]:  #530 (line in Coconut source)
    """
    customFailure :: MonadParsec e s m => e -> m a
    -- fails with any (hashable) data, which is shown with str, or with its
    --  __showErrorComponent__
    """  #535 (line in Coconut source)
    return _coconut_tail_call_of(fancyFailure)({ErrorCustom(error)})  #536 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(customFailure)  #530 (line in Coconut source)


if TYPE_CHECKING:  #539 (line in Coconut source)
    _coconut_typevar_A_6 = _coconut.typing.TypeVar("_coconut_typevar_A_6", infer_variance=True)  #539 (line in Coconut source)
    _coconut_typevar_M_1 = _coconut.typing.TypeVar("_coconut_typevar_M_1", infer_variance=True)  #539 (line in Coconut source)
    @_coconut.typing.overload  #539 (line in Coconut source)
    @_coconut_tco  #539 (line in Coconut source)
    def region(func: _coconut.typing.Callable[[ParseError], ParseError], p: Parsec[_coconut_typevar_A_6]) -> Parsec[_coconut_typevar_A_6]:  #539 (line in Coconut source)
        """
    region :: MonadParsec e s m => (ParseError s e -> ParseError s e) -> m a -> m a
    -- changes all of the errors of p, the registered ones too
    """  #539 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #539 (line in Coconut source)
    @_coconut.typing.overload  #539 (line in Coconut source)
    @_coconut_tco  #539 (line in Coconut source)
    def region(func: _coconut.typing.Callable[[ParseError], ParseError], p: _coconut_typevar_M_1) -> _coconut_typevar_M_1:  #539 (line in Coconut source)
        """
    region :: MonadParsec e s m => (ParseError s e -> ParseError s e) -> m a -> m a
    -- changes all of the errors of p, the registered ones too
    """  #539 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #539 (line in Coconut source)
    @_coconut_tco  #539 (line in Coconut source)
    def region(*_coconut_args: _coconut.typing.Any, **_coconut_kwargs: _coconut.typing.Any):  #539 (line in Coconut source)
        """
    region :: MonadParsec e s m => (ParseError s e -> ParseError s e) -> m a -> m a
    -- changes all of the errors of p, the registered ones too
    """  #539 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #539 (line in Coconut source)
else:  #539 (line in Coconut source)
    @_coconut_tco  #539 (line in Coconut source)
    @_coconut_match_params('0 func, p')  #543 (line in Coconut source)
    def region(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #539 (line in Coconut source)
        """
    region :: MonadParsec e s m => (ParseError s e -> ParseError s e) -> m a -> m a
    -- changes all of the errors of p, the registered ones too
    """  #539 (line in Coconut source)

        _coconut_match_check_2 = False  # type: _coconut.bool  #539 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #539 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #539 (line in Coconut source)
        if not _coconut_match_check_2:  #546 (line in Coconut source)
            if TYPE_CHECKING:  #546 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_sentinel  #546 (line in Coconut source)
                _coconut_match_set_name_p = _coconut_sentinel  #546 (line in Coconut source)
                func = _coconut_sentinel  #546 (line in Coconut source)
                p = _coconut_sentinel  #546 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("func" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("p" in _coconut_match_kwargs)):  #546 (line in Coconut source)
                _coconut_match_temp_91 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("func")  #546 (line in Coconut source)
                _coconut_match_temp_92 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("p")  #546 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_match_temp_91  #546 (line in Coconut source)
                _coconut_match_set_name_p = _coconut_match_temp_92  #546 (line in Coconut source)
                if not _coconut_match_kwargs:  #546 (line in Coconut source)
                    _coconut_match_check_2 = True  #546 (line in Coconut source)
            if _coconut_match_check_2:  #546 (line in Coconut source)
                func = _coconut_match_set_name_func  #546 (line in Coconut source)
                p = _coconut_match_set_name_p  #546 (line in Coconut source)

                return _coconut_tail_call_of(_errors.__bind__)(lambda before: _set_errors([]).__bind__(lambda _: (bind)(observing(p),  #547 (line in Coconut source)
                    (lambda result: _errors.__bind__(  #548 (line in Coconut source)
                        lambda during: _set_errors(list(map(func, during)) + before).__bind__(lambda _: _region_result(func, result)))))))  #549 (line in Coconut source)



        if _coconut_match_check_2 is False:  #539 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def region[A, M]:', _coconut_match_args)  #539 (line in Coconut source)




if TYPE_CHECKING:  #554 (line in Coconut source)
    @_coconut_tco  #554 (line in Coconut source)
    def _region_result(func: _coconut.typing.Callable[[ParseError], ParseError], result: Either[ParseError, T.Any]) -> Parsec[T.Any]:  #554 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #554 (line in Coconut source)
    def _coconut_case_def_exhaustiveness_check_0_1(func: _coconut.typing.Callable[[ParseError], ParseError], result: Either[ParseError, T.Any]) -> None:  #554 (line in Coconut source)
        if _coconut.isinstance(result, Left) or _coconut.isinstance(result, Right):  #554 (line in Coconut source)
            pass  #554 (line in Coconut source)
        else:  #554 (line in Coconut source)
            _coconut.match_must_be_total(result)  #554 (line in Coconut source)

else:  #554 (line in Coconut source)
    @_coconut_tco  #554 (line in Coconut source)
    @_coconut_match_params('2 func, result', {"func": '_coconut.typing.Callable[[ParseError], ParseError]', "result": 'Either[ParseError, T.Any]', "return": 'Parsec[T.Any]'})  #555 (line in Coconut source)
    def _region_result(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #554 (line in Coconut source)

        _coconut_match_check_3 = False  # type: _coconut.bool  #554 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #554 (line in Coconut source)

        if TYPE_CHECKING:  #554 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #554 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #554 (line in Coconut source)
        if not _coconut_match_check_3:  #556 (line in Coconut source)
            if TYPE_CHECKING:  #556 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_sentinel  #556 (line in Coconut source)
                _coconut_match_set_name_err = _coconut_sentinel  #556 (line in Coconut source)
                func = _coconut_sentinel  #556 (line in Coconut source)
                err = _coconut_sentinel  #556 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("func" not in _coconut_match_kwargs):  #556 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_match_args[0]  #556 (line in Coconut source)
                _coconut_match_temp_93 = _coconut_match_args[1]  #556 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_93, Left):  #556 (line in Coconut source)
                    _coconut_match_temp_94 = _coconut_match_fields(_coconut_match_temp_93, Left, 'Left', 1)  #556 (line in Coconut source)
                    if _coconut_match_temp_94 is not None:  #556 (line in Coconut source)
                        _coconut_match_set_name_err = _coconut_match_temp_94[0]  #556 (line in Coconut source)
                        if not _coconut_match_kwargs:  #556 (line in Coconut source)
                            _coconut_match_check_3 = True  #556 (line in Coconut source)
            if _coconut_match_check_3:  #556 (line in Coconut source)
                func = _coconut_match_set_name_func  #556 (line in Coconut source)
                err = _coconut_match_set_name_err  #556 (line in Coconut source)

                return _coconut_tail_call_of(parseError)(func(err))  #556 (line in Coconut source)

        if not _coconut_match_check_3:  #557 (line in Coconut source)
            if TYPE_CHECKING:  #557 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #557 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  #557 (line in Coconut source)
                x = _coconut_sentinel  #557 (line in Coconut source)
            if _coconut_match_args_len == 2:  #557 (line in Coconut source)
                _coconut_match_temp_95 = _coconut_match_args[1]  #557 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_95, Right):  #557 (line in Coconut source)
                    _coconut_match_temp_96 = _coconut_match_fields(_coconut_match_temp_95, Right, 'Right', 1)  #557 (line in Coconut source)
                    if _coconut_match_temp_96 is not None:  #557 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_96[0]  #557 (line in Coconut source)
                        if not _coconut_match_kwargs:  #557 (line in Coconut source)
                            _coconut_match_check_3 = True  #557 (line in Coconut source)
            if _coconut_match_check_3:  #557 (line in Coconut source)
                x = _coconut_match_set_name_x  #557 (line in Coconut source)

                return _Pure(x)  #557 (line in Coconut source)



        if _coconut_match_check_3 is False:  #554 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _region_result:', _coconut_match_args)  #554 (line in Coconut source)




@_coconut_tco  #560 (line in Coconut source)
def registerParseError(err: ParseError) -> Parsec[Unit]:  #560 (line in Coconut source)
    """
    registerParseError :: MonadParsec e s m => ParseError s e -> m ()
    -- records an error and goes on parsing: the parse fails at its end, with
    --  all of the recorded errors
    """  #565 (line in Coconut source)
    return _coconut_tail_call_of(_errors.__bind__)(lambda errors: _set_errors([err,] + errors))  #566 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(registerParseError)  #560 (line in Coconut source)


@_coconut_tco  #569 (line in Coconut source)
def registerFailure(unexpected: Maybe[ErrorItem], expected: _coconut.typing.Iterable[ErrorItem]) -> Parsec[Unit]:  #569 (line in Coconut source)
    """
    registerFailure :: MonadParsec e s m => Maybe (ErrorItem (Token s)) -> Set (ErrorItem (Token s)) -> m ()
    """  #572 (line in Coconut source)
    return _coconut_tail_call_of(getOffset.__bind__)(lambda offset: registerParseError(TrivialError(offset, unexpected, frozenset(expected))))  #573 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(registerFailure)  #569 (line in Coconut source)


@_coconut_tco  #576 (line in Coconut source)
def registerFancyFailure(errors: _coconut.typing.Iterable[ErrorFancy]) -> Parsec[Unit]:  #576 (line in Coconut source)
    """
    registerFancyFailure :: MonadParsec e s m => Set (ErrorFancy e) -> m ()
    """  #579 (line in Coconut source)
    return _coconut_tail_call_of(getOffset.__bind__)(lambda offset: registerParseError(FancyError(offset, frozenset(errors))))  #580 (line in Coconut source)


# Changing how a parser behaves:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(registerFancyFailure)  #576 (line in Coconut source)


if TYPE_CHECKING:  #586 (line in Coconut source)
    _coconut_typevar_A_7 = _coconut.typing.TypeVar("_coconut_typevar_A_7", infer_variance=True)  #586 (line in Coconut source)
    _coconut_typevar_M_2 = _coconut.typing.TypeVar("_coconut_typevar_M_2", infer_variance=True)  #586 (line in Coconut source)
    @_coconut.typing.overload  #586 (line in Coconut source)
    @_coconut_tco  #586 (line in Coconut source)
    def label(name: str, p: Parsec[_coconut_typevar_A_7]) -> Parsec[_coconut_typevar_A_7]:  #586 (line in Coconut source)
        """
    label :: MonadParsec e s m => String -> m a -> m a
    -- if p fails without consuming input, it says that it expected name
    """  #586 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #586 (line in Coconut source)
    @_coconut.typing.overload  #586 (line in Coconut source)
    @_coconut_tco  #586 (line in Coconut source)
    def label(name: str, p: _coconut_typevar_M_2) -> _coconut_typevar_M_2:  #586 (line in Coconut source)
        """
    label :: MonadParsec e s m => String -> m a -> m a
    -- if p fails without consuming input, it says that it expected name
    """  #586 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #586 (line in Coconut source)
    @_coconut_tco  #586 (line in Coconut source)
    def label(*_coconut_args: _coconut.typing.Any, **_coconut_kwargs: _coconut.typing.Any):  #586 (line in Coconut source)
        """
    label :: MonadParsec e s m => String -> m a -> m a
    -- if p fails without consuming input, it says that it expected name
    """  #586 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #586 (line in Coconut source)
else:  #586 (line in Coconut source)
    @_coconut_tco  #586 (line in Coconut source)
    @_coconut_match_params('0 name, p')  #590 (line in Coconut source)
    def label(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #586 (line in Coconut source)
        """
    label :: MonadParsec e s m => String -> m a -> m a
    -- if p fails without consuming input, it says that it expected name
    """  #586 (line in Coconut source)

        _coconut_match_check_4 = False  # type: _coconut.bool  #586 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #586 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #586 (line in Coconut source)
        if not _coconut_match_check_4:  #593 (line in Coconut source)
            if TYPE_CHECKING:  #593 (line in Coconut source)
                _coconut_match_set_name_name = _coconut_sentinel  #593 (line in Coconut source)
                _coconut_match_set_name_p = _coconut_sentinel  #593 (line in Coconut source)
                name = _coconut_sentinel  #593 (line in Coconut source)
                p = _coconut_sentinel  #593 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("name" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("p" in _coconut_match_kwargs)):  #593 (line in Coconut source)
                _coconut_match_temp_97 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("name")  #593 (line in Coconut source)
                _coconut_match_temp_98 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("p")  #593 (line in Coconut source)
                _coconut_match_set_name_name = _coconut_match_temp_97  #593 (line in Coconut source)
                _coconut_match_set_name_p = _coconut_match_temp_98  #593 (line in Coconut source)
                if not _coconut_match_kwargs:  #593 (line in Coconut source)
                    _coconut_match_check_4 = True  #593 (line in Coconut source)
            if _coconut_match_check_4:  #593 (line in Coconut source)
                name = _coconut_match_set_name_name  #593 (line in Coconut source)
                p = _coconut_match_set_name_p  #593 (line in Coconut source)

                return _coconut_tail_call_of(over_stack)("label", lambda q: _Label(asParsec(q), name), _parser(p))  #593 (line in Coconut source)





        if _coconut_match_check_4 is False:  #586 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def label[A, M]:', _coconut_match_args)  #586 (line in Coconut source)




@_coconut_tco  #599 (line in Coconut source)
def _coconut_op_U3c_U3f_U3e(p: T.Any, name: str) -> T.Any:  #599 (line in Coconut source)
    """
    (<?>) :: MonadParsec e s m => m a -> String -> m a
    """  #602 (line in Coconut source)
    return _coconut_tail_call_of(label)(name, p)  #603 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_op_U3c_U3f_U3e)  #599 (line in Coconut source)


if TYPE_CHECKING:  #606 (line in Coconut source)
    _coconut_typevar_A_8 = _coconut.typing.TypeVar("_coconut_typevar_A_8", infer_variance=True)  #606 (line in Coconut source)
    _coconut_typevar_M_3 = _coconut.typing.TypeVar("_coconut_typevar_M_3", infer_variance=True)  #606 (line in Coconut source)
    @_coconut.typing.overload  #606 (line in Coconut source)
    @_coconut_tco  #606 (line in Coconut source)
    def hidden(p: Parsec[_coconut_typevar_A_8]) -> Parsec[_coconut_typevar_A_8]:  #606 (line in Coconut source)
        """
    hidden :: MonadParsec e s m => m a -> m a
    -- leaves p out of what errors say was expected
    """  #606 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #606 (line in Coconut source)
    @_coconut.typing.overload  #606 (line in Coconut source)
    @_coconut_tco  #606 (line in Coconut source)
    def hidden(p: _coconut_typevar_M_3) -> _coconut_typevar_M_3:  #606 (line in Coconut source)
        """
    hidden :: MonadParsec e s m => m a -> m a
    -- leaves p out of what errors say was expected
    """  #606 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #606 (line in Coconut source)
    @_coconut_tco  #606 (line in Coconut source)
    def hidden(*_coconut_args: _coconut.typing.Any, **_coconut_kwargs: _coconut.typing.Any):  #606 (line in Coconut source)
        """
    hidden :: MonadParsec e s m => m a -> m a
    -- leaves p out of what errors say was expected
    """  #606 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #606 (line in Coconut source)
else:  #606 (line in Coconut source)
    @_coconut_tco  #606 (line in Coconut source)
    @_coconut_match_params('0 p')  #610 (line in Coconut source)
    def hidden(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #606 (line in Coconut source)
        """
    hidden :: MonadParsec e s m => m a -> m a
    -- leaves p out of what errors say was expected
    """  #606 (line in Coconut source)

        _coconut_match_check_5 = False  # type: _coconut.bool  #606 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #606 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #606 (line in Coconut source)
        if not _coconut_match_check_5:  #613 (line in Coconut source)
            if TYPE_CHECKING:  #613 (line in Coconut source)
                _coconut_match_set_name_p = _coconut_sentinel  #613 (line in Coconut source)
                p = _coconut_sentinel  #613 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("p" in _coconut_match_kwargs)):  #613 (line in Coconut source)
                _coconut_match_temp_99 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("p")  #613 (line in Coconut source)
                _coconut_match_set_name_p = _coconut_match_temp_99  #613 (line in Coconut source)
                if not _coconut_match_kwargs:  #613 (line in Coconut source)
                    _coconut_match_check_5 = True  #613 (line in Coconut source)
            if _coconut_match_check_5:  #613 (line in Coconut source)
                p = _coconut_match_set_name_p  #613 (line in Coconut source)

                return _coconut_tail_call_of(label)("", p)  #613 (line in Coconut source)



        if _coconut_match_check_5 is False:  #606 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def hidden[A, M]:', _coconut_match_args)  #606 (line in Coconut source)




if TYPE_CHECKING:  #616 (line in Coconut source)
    _coconut_typevar_A_9 = _coconut.typing.TypeVar("_coconut_typevar_A_9", infer_variance=True)  #616 (line in Coconut source)
    _coconut_typevar_M_4 = _coconut.typing.TypeVar("_coconut_typevar_M_4", infer_variance=True)  #616 (line in Coconut source)
    @_coconut.typing.overload  #616 (line in Coconut source)
    @_coconut_tco  #616 (line in Coconut source)
    def try_(p: Parsec[_coconut_typevar_A_9]) -> Parsec[_coconut_typevar_A_9]:  #616 (line in Coconut source)
        """
    try :: MonadParsec e s m => m a -> m a
    -- p, but if p fails after consuming input, as if it hadn't consumed any
    """  #616 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #616 (line in Coconut source)
    @_coconut.typing.overload  #616 (line in Coconut source)
    @_coconut_tco  #616 (line in Coconut source)
    def try_(p: _coconut_typevar_M_4) -> _coconut_typevar_M_4:  #616 (line in Coconut source)
        """
    try :: MonadParsec e s m => m a -> m a
    -- p, but if p fails after consuming input, as if it hadn't consumed any
    """  #616 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #616 (line in Coconut source)
    @_coconut_tco  #616 (line in Coconut source)
    def try_(*_coconut_args: _coconut.typing.Any, **_coconut_kwargs: _coconut.typing.Any):  #616 (line in Coconut source)
        """
    try :: MonadParsec e s m => m a -> m a
    -- p, but if p fails after consuming input, as if it hadn't consumed any
    """  #616 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #616 (line in Coconut source)
else:  #616 (line in Coconut source)
    @_coconut_tco  #616 (line in Coconut source)
    @_coconut_match_params('0 p')  #620 (line in Coconut source)
    def try_(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #616 (line in Coconut source)
        """
    try :: MonadParsec e s m => m a -> m a
    -- p, but if p fails after consuming input, as if it hadn't consumed any
    """  #616 (line in Coconut source)

        _coconut_match_check_6 = False  # type: _coconut.bool  #616 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #616 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #616 (line in Coconut source)
        if not _coconut_match_check_6:  #623 (line in Coconut source)
            if TYPE_CHECKING:  #623 (line in Coconut source)
                _coconut_match_set_name_p = _coconut_sentinel  #623 (line in Coconut source)
                p = _coconut_sentinel  #623 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("p" in _coconut_match_kwargs)):  #623 (line in Coconut source)
                _coconut_match_temp_100 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("p")  #623 (line in Coconut source)
                _coconut_match_set_name_p = _coconut_match_temp_100  #623 (line in Coconut source)
                if not _coconut_match_kwargs:  #623 (line in Coconut source)
                    _coconut_match_check_6 = True  #623 (line in Coconut source)
            if _coconut_match_check_6:  #623 (line in Coconut source)
                p = _coconut_match_set_name_p  #623 (line in Coconut source)

                return _coconut_tail_call_of(over_stack)("try_", _coconut_base_compose(asParsec, (_Try, 0, False)), _parser(p))  #623 (line in Coconut source)



        if _coconut_match_check_6 is False:  #616 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def try_[A, M]:', _coconut_match_args)  #616 (line in Coconut source)




if TYPE_CHECKING:  #626 (line in Coconut source)
    _coconut_typevar_A_10 = _coconut.typing.TypeVar("_coconut_typevar_A_10", infer_variance=True)  #626 (line in Coconut source)
    _coconut_typevar_M_5 = _coconut.typing.TypeVar("_coconut_typevar_M_5", infer_variance=True)  #626 (line in Coconut source)
    @_coconut.typing.overload  #626 (line in Coconut source)
    @_coconut_tco  #626 (line in Coconut source)
    def lookAhead(p: Parsec[_coconut_typevar_A_10]) -> Parsec[_coconut_typevar_A_10]:  #626 (line in Coconut source)
        """
    lookAhead :: MonadParsec e s m => m a -> m a
    -- p's result, without consuming input (if p fails after consuming
    --  input, lookAhead does too)
    """  #626 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #626 (line in Coconut source)
    @_coconut.typing.overload  #626 (line in Coconut source)
    @_coconut_tco  #626 (line in Coconut source)
    def lookAhead(p: _coconut_typevar_M_5) -> _coconut_typevar_M_5:  #626 (line in Coconut source)
        """
    lookAhead :: MonadParsec e s m => m a -> m a
    -- p's result, without consuming input (if p fails after consuming
    --  input, lookAhead does too)
    """  #626 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #626 (line in Coconut source)
    @_coconut_tco  #626 (line in Coconut source)
    def lookAhead(*_coconut_args: _coconut.typing.Any, **_coconut_kwargs: _coconut.typing.Any):  #626 (line in Coconut source)
        """
    lookAhead :: MonadParsec e s m => m a -> m a
    -- p's result, without consuming input (if p fails after consuming
    --  input, lookAhead does too)
    """  #626 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #626 (line in Coconut source)
else:  #626 (line in Coconut source)
    @_coconut_tco  #626 (line in Coconut source)
    @_coconut_match_params('0 p')  #631 (line in Coconut source)
    def lookAhead(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #626 (line in Coconut source)
        """
    lookAhead :: MonadParsec e s m => m a -> m a
    -- p's result, without consuming input (if p fails after consuming
    --  input, lookAhead does too)
    """  #626 (line in Coconut source)

        _coconut_match_check_7 = False  # type: _coconut.bool  #626 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #626 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #626 (line in Coconut source)
        if not _coconut_match_check_7:  #634 (line in Coconut source)
            if TYPE_CHECKING:  #634 (line in Coconut source)
                _coconut_match_set_name_p = _coconut_sentinel  #634 (line in Coconut source)
                p = _coconut_sentinel  #634 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("p" in _coconut_match_kwargs)):  #634 (line in Coconut source)
                _coconut_match_temp_101 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("p")  #634 (line in Coconut source)
                _coconut_match_set_name_p = _coconut_match_temp_101  #634 (line in Coconut source)
                if not _coconut_match_kwargs:  #634 (line in Coconut source)
                    _coconut_match_check_7 = True  #634 (line in Coconut source)
            if _coconut_match_check_7:  #634 (line in Coconut source)
                p = _coconut_match_set_name_p  #634 (line in Coconut source)

                return _coconut_tail_call_of(over_looking)("lookAhead", _coconut_base_compose(asParsec, (_LookAhead, 0, False)), _parser(p))  #634 (line in Coconut source)



        if _coconut_match_check_7 is False:  #626 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def lookAhead[A, M]:', _coconut_match_args)  #626 (line in Coconut source)




if TYPE_CHECKING:  #637 (line in Coconut source)
    @_coconut.typing.overload  #637 (line in Coconut source)
    @_coconut_tco  #637 (line in Coconut source)
    def notFollowedBy(p: Parsec[T.Any]) -> Parsec[Unit]:  #637 (line in Coconut source)
        """
    notFollowedBy :: MonadParsec e s m => m a -> m ()
    -- succeeds only if p fails, and never consumes input
    """  #637 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #637 (line in Coconut source)
    @_coconut.typing.overload  #637 (line in Coconut source)
    @_coconut_tco  #637 (line in Coconut source)
    def notFollowedBy(p: T.Any) -> T.Any:  #637 (line in Coconut source)
        """
    notFollowedBy :: MonadParsec e s m => m a -> m ()
    -- succeeds only if p fails, and never consumes input
    """  #637 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #637 (line in Coconut source)
    @_coconut_tco  #637 (line in Coconut source)
    def notFollowedBy(*_coconut_args: _coconut.typing.Any, **_coconut_kwargs: _coconut.typing.Any):  #637 (line in Coconut source)
        """
    notFollowedBy :: MonadParsec e s m => m a -> m ()
    -- succeeds only if p fails, and never consumes input
    """  #637 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #637 (line in Coconut source)
else:  #637 (line in Coconut source)
    @_coconut_tco  #637 (line in Coconut source)
    @_coconut_match_params('0 p')  #641 (line in Coconut source)
    def notFollowedBy(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #637 (line in Coconut source)
        """
    notFollowedBy :: MonadParsec e s m => m a -> m ()
    -- succeeds only if p fails, and never consumes input
    """  #637 (line in Coconut source)

        _coconut_match_check_8 = False  # type: _coconut.bool  #637 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #637 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #637 (line in Coconut source)
        if not _coconut_match_check_8:  #644 (line in Coconut source)
            if TYPE_CHECKING:  #644 (line in Coconut source)
                _coconut_match_set_name_p = _coconut_sentinel  #644 (line in Coconut source)
                p = _coconut_sentinel  #644 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("p" in _coconut_match_kwargs)):  #644 (line in Coconut source)
                _coconut_match_temp_102 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("p")  #644 (line in Coconut source)
                _coconut_match_set_name_p = _coconut_match_temp_102  #644 (line in Coconut source)
                if not _coconut_match_kwargs:  #644 (line in Coconut source)
                    _coconut_match_check_8 = True  #644 (line in Coconut source)
            if _coconut_match_check_8:  #644 (line in Coconut source)
                p = _coconut_match_set_name_p  #644 (line in Coconut source)

                return _coconut_tail_call_of(over_discarding)("notFollowedBy", _coconut_base_compose(asParsec, (_NotFollowedBy, 0, False)), _parser(p))  #644 (line in Coconut source)



        if _coconut_match_check_8 is False:  #637 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def notFollowedBy:', _coconut_match_args)  #637 (line in Coconut source)




if TYPE_CHECKING:  #647 (line in Coconut source)
    _coconut_typevar_A_11 = _coconut.typing.TypeVar("_coconut_typevar_A_11", infer_variance=True)  #647 (line in Coconut source)
    _coconut_typevar_B_3 = _coconut.typing.TypeVar("_coconut_typevar_B_3", infer_variance=True)  #647 (line in Coconut source)
    @_coconut.typing.overload  #647 (line in Coconut source)
    @_coconut_tco  #647 (line in Coconut source)
    def withRecovery(handler: _coconut.typing.Callable[[ParseError], Parsec[_coconut_typevar_B_3]], p: Parsec[_coconut_typevar_A_11]) -> Parsec[_coconut.typing.Union[_coconut_typevar_A_11, _coconut_typevar_B_3]]:  #647 (line in Coconut source)
        """
    withRecovery :: MonadParsec e s m => (ParseError s e -> m a) -> m a -> m a
    -- if p fails, goes on with handler from where it failed; to report
    --  several errors, handler can register the error and skip to a place
    --  where parsing makes sense again
    """  #647 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #647 (line in Coconut source)
    @_coconut.typing.overload  #647 (line in Coconut source)
    @_coconut_tco  #647 (line in Coconut source)
    def withRecovery(handler: _coconut.typing.Callable[[ParseError], T.Any], p: T.Any) -> T.Any:  #647 (line in Coconut source)
        """
    withRecovery :: MonadParsec e s m => (ParseError s e -> m a) -> m a -> m a
    -- if p fails, goes on with handler from where it failed; to report
    --  several errors, handler can register the error and skip to a place
    --  where parsing makes sense again
    """  #647 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #647 (line in Coconut source)
    @_coconut_tco  #647 (line in Coconut source)
    def withRecovery(*_coconut_args: _coconut.typing.Any, **_coconut_kwargs: _coconut.typing.Any):  #647 (line in Coconut source)
        """
    withRecovery :: MonadParsec e s m => (ParseError s e -> m a) -> m a -> m a
    -- if p fails, goes on with handler from where it failed; to report
    --  several errors, handler can register the error and skip to a place
    --  where parsing makes sense again
    """  #647 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #647 (line in Coconut source)
else:  #647 (line in Coconut source)
    @_coconut_tco  #647 (line in Coconut source)
    @_coconut_match_params('0 handler, p')  #653 (line in Coconut source)
    def withRecovery(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #647 (line in Coconut source)
        """
    withRecovery :: MonadParsec e s m => (ParseError s e -> m a) -> m a -> m a
    -- if p fails, goes on with handler from where it failed; to report
    --  several errors, handler can register the error and skip to a place
    --  where parsing makes sense again
    """  #647 (line in Coconut source)

        _coconut_match_check_9 = False  # type: _coconut.bool  #647 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #647 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #647 (line in Coconut source)
        if not _coconut_match_check_9:  #656 (line in Coconut source)
            if TYPE_CHECKING:  #656 (line in Coconut source)
                _coconut_match_set_name_handler = _coconut_sentinel  #656 (line in Coconut source)
                _coconut_match_set_name_p = _coconut_sentinel  #656 (line in Coconut source)
                handler = _coconut_sentinel  #656 (line in Coconut source)
                p = _coconut_sentinel  #656 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("handler" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("p" in _coconut_match_kwargs)):  #656 (line in Coconut source)
                _coconut_match_temp_103 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("handler")  #656 (line in Coconut source)
                _coconut_match_temp_104 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("p")  #656 (line in Coconut source)
                _coconut_match_set_name_handler = _coconut_match_temp_103  #656 (line in Coconut source)
                _coconut_match_set_name_p = _coconut_match_temp_104  #656 (line in Coconut source)
                if not _coconut_match_kwargs:  #656 (line in Coconut source)
                    _coconut_match_check_9 = True  #656 (line in Coconut source)
            if _coconut_match_check_9:  #656 (line in Coconut source)
                handler = _coconut_match_set_name_handler  #656 (line in Coconut source)
                p = _coconut_match_set_name_p  #656 (line in Coconut source)

                return _coconut_tail_call_of(over_recovery)("withRecovery", lambda h, q: _Recover(asParsec(q), h), handler, _parser(p))  #656 (line in Coconut source)



        if _coconut_match_check_9 is False:  #647 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def withRecovery[A, B]:', _coconut_match_args)  #647 (line in Coconut source)




if TYPE_CHECKING:  #659 (line in Coconut source)
    _coconut_typevar_A_12 = _coconut.typing.TypeVar("_coconut_typevar_A_12", infer_variance=True)  #659 (line in Coconut source)
    @_coconut.typing.overload  #659 (line in Coconut source)
    @_coconut_tco  #659 (line in Coconut source)
    def observing(p: Parsec[_coconut_typevar_A_12]) -> Parsec[Either[ParseError, _coconut_typevar_A_12]]:  #659 (line in Coconut source)
        """
    observing :: MonadParsec e s m => m a -> m (Either (ParseError s e) a)
    -- gives p's error as a Left, instead of failing (wherever p stopped)
    """  #659 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #659 (line in Coconut source)
    @_coconut.typing.overload  #659 (line in Coconut source)
    @_coconut_tco  #659 (line in Coconut source)
    def observing(p: T.Any) -> T.Any:  #659 (line in Coconut source)
        """
    observing :: MonadParsec e s m => m a -> m (Either (ParseError s e) a)
    -- gives p's error as a Left, instead of failing (wherever p stopped)
    """  #659 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #659 (line in Coconut source)
    @_coconut_tco  #659 (line in Coconut source)
    def observing(*_coconut_args: _coconut.typing.Any, **_coconut_kwargs: _coconut.typing.Any):  #659 (line in Coconut source)
        """
    observing :: MonadParsec e s m => m a -> m (Either (ParseError s e) a)
    -- gives p's error as a Left, instead of failing (wherever p stopped)
    """  #659 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #659 (line in Coconut source)
else:  #659 (line in Coconut source)
    @_coconut_tco  #659 (line in Coconut source)
    @_coconut_match_params('0 p')  #663 (line in Coconut source)
    def observing(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #659 (line in Coconut source)
        """
    observing :: MonadParsec e s m => m a -> m (Either (ParseError s e) a)
    -- gives p's error as a Left, instead of failing (wherever p stopped)
    """  #659 (line in Coconut source)

        _coconut_match_check_10 = False  # type: _coconut.bool  #659 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #659 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #659 (line in Coconut source)
        if not _coconut_match_check_10:  #666 (line in Coconut source)
            if TYPE_CHECKING:  #666 (line in Coconut source)
                _coconut_match_set_name_p = _coconut_sentinel  #666 (line in Coconut source)
                p = _coconut_sentinel  #666 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("p" in _coconut_match_kwargs)):  #666 (line in Coconut source)
                _coconut_match_temp_105 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("p")  #666 (line in Coconut source)
                _coconut_match_set_name_p = _coconut_match_temp_105  #666 (line in Coconut source)
                if not _coconut_match_kwargs:  #666 (line in Coconut source)
                    _coconut_match_check_10 = True  #666 (line in Coconut source)
            if _coconut_match_check_10:  #666 (line in Coconut source)
                p = _coconut_match_set_name_p  #666 (line in Coconut source)

                return _coconut_tail_call_of(over_observing)("observing", _coconut_base_compose(asParsec, (_Observe, 0, False)), _parser(p))  #666 (line in Coconut source)


# Primitive parsers:



        if _coconut_match_check_10 is False:  #659 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def observing[A]:', _coconut_match_args)  #659 (line in Coconut source)




@_coconut_tco  #672 (line in Coconut source)
def _chunk(inp: T.Any, start: int, end: int) -> T.Any:  #672 (line in Coconut source)
    """Some tokens, as they are in a Tokens (hashable)."""  #673 (line in Coconut source)
    _coconut_where_chunk_0 = inp[start:end]  #675 (line in Coconut source)


    if (isinstance)(_coconut_where_chunk_0, (str, bytes)):  #674 (line in Coconut source)
        return _coconut_where_chunk_0  #674 (line in Coconut source)
    return _coconut_tail_call_of(tuple)(_coconut_where_chunk_0)  #674 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_chunk)  #672 (line in Coconut source)


@_coconut_tco  #678 (line in Coconut source)
def _item_at(st: _St, idx: int) -> ErrorItem:  #678 (line in Coconut source)
    if idx < len(st.inp):  #679 (line in Coconut source)
        return _coconut_tail_call_of(Tokens)(_chunk(st.inp, idx, idx + 1))  #679 (line in Coconut source)
    return _coconut_tail_call_of(EndOfInput)()  #679 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_item_at)  #678 (line in Coconut source)


if TYPE_CHECKING:  #682 (line in Coconut source)
    @_coconut_tco  #682 (line in Coconut source)
    def _token_like(inp: T.Any, tok: T.Any) -> T.Any:  #682 (line in Coconut source)
        """A token as a chunk of the same type as the input."""  #682 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #682 (line in Coconut source)
else:  #682 (line in Coconut source)
    @_coconut_tco  #682 (line in Coconut source)
    @_coconut_match_params('1 inp, tok', {"inp": 'T.Any', "tok": 'T.Any', "return": 'T.Any'})  #683 (line in Coconut source)
    def _token_like(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #682 (line in Coconut source)
        """A token as a chunk of the same type as the input."""  #682 (line in Coconut source)

        _coconut_match_check_11 = False  # type: _coconut.bool  #682 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #682 (line in Coconut source)

        if TYPE_CHECKING:  #682 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #682 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #682 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #682 (line in Coconut source)
        if not _coconut_match_check_11:  #685 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #685 (line in Coconut source)
            if TYPE_CHECKING:  #685 (line in Coconut source)
                _coconut_match_set_name_tok = _coconut_sentinel  #685 (line in Coconut source)
                tok = _coconut_sentinel  #685 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("tok" in _coconut_match_kwargs)):  #685 (line in Coconut source)
                if (isinstance)(_coconut_match_args[0], str):  #685 (line in Coconut source)
                    _coconut_match_temp_106 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("tok")  #685 (line in Coconut source)
                    _coconut_match_set_name_tok = _coconut_match_temp_106  #685 (line in Coconut source)
                    if not _coconut_match_kwargs:  #685 (line in Coconut source)
                        _coconut_match_check_11 = True  #685 (line in Coconut source)
            if _coconut_match_check_11:  #685 (line in Coconut source)
                tok = _coconut_match_set_name_tok  #685 (line in Coconut source)

                return tok  #685 (line in Coconut source)

        if not _coconut_match_check_11:  #686 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #686 (line in Coconut source)
            if TYPE_CHECKING:  #686 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #686 (line in Coconut source)
                _coconut_match_set_name_tok = _coconut_sentinel  #686 (line in Coconut source)
                tok = _coconut_sentinel  #686 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("tok" in _coconut_match_kwargs)):  #686 (line in Coconut source)
                if (isinstance)(_coconut_match_args[0], bytes):  #686 (line in Coconut source)
                    _coconut_match_temp_107 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("tok")  #686 (line in Coconut source)
                    _coconut_match_set_name_tok = _coconut_match_temp_107  #686 (line in Coconut source)
                    if not _coconut_match_kwargs:  #686 (line in Coconut source)
                        _coconut_match_check_11 = True  #686 (line in Coconut source)
            if _coconut_match_check_11:  #686 (line in Coconut source)
                tok = _coconut_match_set_name_tok  #686 (line in Coconut source)

                if (isinstance)(tok, bytes):  #686 (line in Coconut source)
                    return tok  #686 (line in Coconut source)
                return _coconut_tail_call_of(bytes)([tok,])  #686 (line in Coconut source)

        if not _coconut_match_check_11:  #687 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #687 (line in Coconut source)
            if TYPE_CHECKING:  #687 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #687 (line in Coconut source)
                _coconut_match_set_name_tok = _coconut_sentinel  #687 (line in Coconut source)
                tok = _coconut_sentinel  #687 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("tok" in _coconut_match_kwargs)):  #687 (line in Coconut source)
                _coconut_match_temp_108 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("tok")  #687 (line in Coconut source)
                _coconut_match_set_name_tok = _coconut_match_temp_108  #687 (line in Coconut source)
                if not _coconut_match_kwargs:  #687 (line in Coconut source)
                    _coconut_match_check_11 = True  #687 (line in Coconut source)
            if _coconut_match_check_11:  #687 (line in Coconut source)
                tok = _coconut_match_set_name_tok  #687 (line in Coconut source)

                return (tok,)  #687 (line in Coconut source)


#: eof :: MonadParsec e s m => m ()
#: -- succeeds only at the end of the input

        if _coconut_match_check_11 is False:  #682 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _token_like:', _coconut_match_args)  #682 (line in Coconut source)




eof: Parsec[Unit] = _Prim(lambda st, idx: (  #692 (line in Coconut source)
    _Ok((), idx, st, _no_hints, False) if idx >= len(st.inp)  #693 (line in Coconut source)
    else _failed(st, idx, Just(_item_at(st, idx)), _coconut.frozenset([EndOfInput()]))))  #694 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #692 (line in Coconut source)


_coconut_typevar_A_13 = _coconut.typing.TypeVar("_coconut_typevar_A_13", infer_variance=True)  #698 (line in Coconut source)

def token(test: _coconut.typing.Callable[[T.Any], Maybe[_coconut_typevar_A_13]], expected: _coconut.typing.Iterable[ErrorItem]) -> Parsec[_coconut_typevar_A_13]:  #698 (line in Coconut source)
    """
    token :: MonadParsec e s m => (Token s -> Maybe a) -> Set (ErrorItem (Token s)) -> m a
    -- accepts one token, if test returns a Just for it
    """  #702 (line in Coconut source)
    return _Prim(_coconut_partial(_token, test, frozenset(expected)))  #703 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(token)  #698 (line in Coconut source)


@_coconut_tco  #706 (line in Coconut source)
def _token(test: _coconut.typing.Callable[[T.Any], Maybe[T.Any]], expected: _Hints, st: _St, idx: int) -> _Reply:  #706 (line in Coconut source)
    _coconut_case_match_to_9 = test(st.inp[idx]) if idx < len(st.inp) else nothing  #707 (line in Coconut source)
    _coconut_case_match_check_9 = False  # type: _coconut.bool  #708 (line in Coconut source)
    if TYPE_CHECKING:  #708 (line in Coconut source)
        _coconut_case_match_to_9_orig = _coconut_case_match_to_9  #708 (line in Coconut source)
        _coconut_match_set_name_x = _coconut_sentinel  #708 (line in Coconut source)
        x = _coconut_sentinel  #708 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_9, Just):  #708 (line in Coconut source)
        _coconut_match_temp_109 = _coconut_match_fields(_coconut_case_match_to_9, Just, 'Just', 1)  #708 (line in Coconut source)
        if _coconut_match_temp_109 is not None:  #708 (line in Coconut source)
            _coconut_match_set_name_x = _coconut_match_temp_109[0]  #708 (line in Coconut source)
            _coconut_case_match_check_9 = True  #708 (line in Coconut source)
    if _coconut_case_match_check_9:  #708 (line in Coconut source)
        x = _coconut_match_set_name_x  #708 (line in Coconut source)
    if _coconut_case_match_check_9 is True:  #708 (line in Coconut source)
        return _Ok(x, idx + 1, st, _no_hints, True)  #708 (line in Coconut source)
    if _coconut_case_match_check_9 is False:  #709 (line in Coconut source)
        if TYPE_CHECKING:  #709 (line in Coconut source)
            _coconut_case_match_to_9 = _coconut_case_match_to_9_orig  #709 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_9, Nothing):  #709 (line in Coconut source)
            _coconut_match_temp_110 = _coconut_match_fields(_coconut_case_match_to_9, Nothing, 'Nothing', 0)  #709 (line in Coconut source)
            if _coconut_match_temp_110 is not None:  #709 (line in Coconut source)
                _coconut_case_match_check_9 = True  #709 (line in Coconut source)
        if _coconut_case_match_check_9 is True:  #709 (line in Coconut source)
            return _coconut_tail_call_of(_failed)(st, idx, Just(_item_at(st, idx)), expected)  #709 (line in Coconut source)


    if _coconut_case_match_check_9 is False:  #707 (line in Coconut source)
        if TYPE_CHECKING:  #707 (line in Coconut source)
            _coconut_case_match_to_9 = _coconut_case_match_to_9_orig  #707 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_9, Just) or _coconut.isinstance(_coconut_case_match_to_9, Nothing):  #707 (line in Coconut source)
                _coconut.match_already_handled()  #707 (line in Coconut source)
            else:  #707 (line in Coconut source)
                _coconut.match_must_be_total(_coconut_case_match_to_9)  #707 (line in Coconut source)
                _coconut.match_unhandled(_coconut_case_match_to_9)  #707 (line in Coconut source)

    raise _coconut_MatchError('return match test(st.inp[idx]) if idx < len(st.inp) else nothing:', _coconut_case_match_to_9)  #707 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_token)  #706 (line in Coconut source)


def satisfy(pred: _coconut.typing.Callable[[T.Any], bool]) -> Parsec[T.Any]:  #712 (line in Coconut source)
    """
    satisfy :: MonadParsec e s m => (Token s -> Bool) -> m (Token s)
    """  #715 (line in Coconut source)
    return _Prim(lambda st, idx: (  #716 (line in Coconut source)
        _Ok(st.inp[idx], idx + 1, st, _no_hints, True) if idx < len(st.inp) and pred(st.inp[idx])  #717 (line in Coconut source)
        else _failed(st, idx, Just(_item_at(st, idx)), _no_hints)))  #718 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(satisfy)  #712 (line in Coconut source)


def single(tok: T.Any) -> Parsec[T.Any]:  #722 (line in Coconut source)
    """
    single :: MonadParsec e s m => Token s -> m (Token s)
    -- exactly the token tok
    """  #726 (line in Coconut source)
    return _Prim(lambda st, idx: (  #727 (line in Coconut source)
        _Ok(tok, idx + 1, st, _no_hints, True) if idx < len(st.inp) and st.inp[idx] == tok  #728 (line in Coconut source)
        else _failed(st, idx, Just(_item_at(st, idx)), _coconut.frozenset([Tokens(_token_like(st.inp, tok))]))))  #729 (line in Coconut source)


#: anySingle :: MonadParsec e s m => m (Token s)
if not TYPE_CHECKING: _coconut_lazy_annotate_def(single)  #722 (line in Coconut source)


anySingle: Parsec[T.Any] = satisfy(const(True))  #734 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #734 (line in Coconut source)


@_coconut_tco  #737 (line in Coconut source)
def anySingleBut(tok: T.Any) -> Parsec[T.Any]:  #737 (line in Coconut source)
    """
    anySingleBut :: MonadParsec e s m => Token s -> m (Token s)
    """  #740 (line in Coconut source)
    return _coconut_tail_call_of(satisfy)(((lambda _: _ != tok) if TYPE_CHECKING else _coconut_implicit_lambda(lambda _=None: _ != tok)))  #741 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(anySingleBut)  #737 (line in Coconut source)


@_coconut_tco  #744 (line in Coconut source)
def oneOf(toks: T.Any) -> Parsec[T.Any]:  #744 (line in Coconut source)
    """
    oneOf :: (Foldable f, MonadParsec e s m) => f (Token s) -> m (Token s)
    """  #747 (line in Coconut source)
    return _coconut_tail_call_of(satisfy)(((lambda _: _ in toks) if TYPE_CHECKING else _coconut_implicit_lambda(lambda _=None: _ in toks)))  #748 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(oneOf)  #744 (line in Coconut source)


@_coconut_tco  #751 (line in Coconut source)
def noneOf(toks: T.Any) -> Parsec[T.Any]:  #751 (line in Coconut source)
    """
    noneOf :: (Foldable f, MonadParsec e s m) => f (Token s) -> m (Token s)
    """  #754 (line in Coconut source)
    return _coconut_tail_call_of(satisfy)(((lambda _: _ not in toks) if TYPE_CHECKING else _coconut_implicit_lambda(lambda _=None: _ not in toks)))  #755 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(noneOf)  #751 (line in Coconut source)


def tokens(same: _coconut.typing.Callable[[T.Any, T.Any], bool], toks: T.Any) -> Parsec[T.Any]:  #758 (line in Coconut source)
    """
    tokens :: MonadParsec e s m => (Tokens s -> Tokens s -> Bool) -> Tokens s -> m (Tokens s)
    -- as many tokens as toks has, if same(toks, those tokens); it gives the
    --  ones in the input, and never consumes input if it fails
    """  #763 (line in Coconut source)
    return _Prim(_coconut_partial(_tokens, same, toks))  #764 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(tokens)  #758 (line in Coconut source)


@_coconut_tco  #767 (line in Coconut source)
def _tokens(same: _coconut.typing.Callable[[T.Any, T.Any], bool], toks: T.Any, st: _St, idx: int) -> _Reply:  #767 (line in Coconut source)
    _coconut_where_end_0 = idx + len(toks)  #777 (line in Coconut source)
    _coconut_where_found_0 = st.inp[idx:_coconut_where_end_0]  #778 (line in Coconut source)


    if len(_coconut_where_found_0) == len(toks) and same(toks, _coconut_where_found_0):  #769 (line in Coconut source)
        return _Ok(_coconut_where_found_0, _coconut_where_end_0, st, _no_hints, _coconut_where_end_0 > idx)  #769 (line in Coconut source)
    return _coconut_tail_call_of(_failed)(  #770 (line in Coconut source)
            st,  #771 (line in Coconut source)
            idx,  #772 (line in Coconut source)
            Just(Tokens(_chunk(st.inp, idx, _coconut_where_end_0)) if len(_coconut_where_found_0) else EndOfInput()),  #773 (line in Coconut source)
            _coconut.frozenset([Tokens(_chunk(toks, 0, len(toks)))]))  #774 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_tokens)  #767 (line in Coconut source)


@_coconut_tco  #781 (line in Coconut source)
def chunk(toks: T.Any) -> Parsec[T.Any]:  #781 (line in Coconut source)
    """
    chunk :: MonadParsec e s m => Tokens s -> m (Tokens s)
    -- exactly the tokens toks
    """  #785 (line in Coconut source)
    return _coconut_tail_call_of(tokens)((_coconut.operator.eq), toks)  #786 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(chunk)  #781 (line in Coconut source)


def takeWhileP(name: Maybe[str], pred: _coconut.typing.Callable[[T.Any], bool]) -> Parsec[T.Any]:  #789 (line in Coconut source)
    """
    takeWhileP :: MonadParsec e s m => Maybe String -> (Token s -> Bool) -> m (Tokens s)
    -- as many tokens as satisfy pred, in one chunk (which is much faster
    --  than many(satisfy(pred))); name is what errors call one of them
    """  #794 (line in Coconut source)
    _coconut_where_hints_0 = _named(name)  #798 (line in Coconut source)


    return _Prim(lambda st, idx: ((lambda end: (  #795 (line in Coconut source)
        _Ok(st.inp[idx:end], end, st, _coconut_where_hints_0, end >  #796 (line in Coconut source)
        idx))))(_span(pred, st.inp, idx)))  #795 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(takeWhileP)  #789 (line in Coconut source)


def takeWhile1P(name: Maybe[str], pred: _coconut.typing.Callable[[T.Any], bool]) -> Parsec[T.Any]:  #801 (line in Coconut source)
    """
    takeWhile1P :: MonadParsec e s m => Maybe String -> (Token s -> Bool) -> m (Tokens s)
    -- like takeWhileP, but fails if there aren't any
    """  #805 (line in Coconut source)
    _coconut_where_hints_1 = _named(name)  #810 (line in Coconut source)


    return _Prim(lambda st, idx: ((lambda end: (  #806 (line in Coconut source)
        _Ok(st.inp[idx:end], end, st, _coconut_where_hints_1, True) if end > idx  #807 (line in Coconut source)
        else _failed(st, idx, Just(_item_at(st, idx)), _coconut_where_hints_1))))(  #808 (line in Coconut source)
        _span(pred, st.inp, idx)))  #806 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(takeWhile1P)  #801 (line in Coconut source)


def takeP(name: Maybe[str], n: int) -> Parsec[T.Any]:  #813 (line in Coconut source)
    """
    takeP :: MonadParsec e s m => Maybe String -> Int -> m (Tokens s)
    -- exactly n tokens, whatever they are
    """  #817 (line in Coconut source)
    _coconut_where_size_0 = max(n, 0)  #822 (line in Coconut source)


    return _Prim(lambda st, idx: (  #818 (line in Coconut source)
        _Ok(st.inp[idx:idx + _coconut_where_size_0], idx + _coconut_where_size_0, st, _no_hints, _coconut_where_size_0 > 0) if idx + _coconut_where_size_0 <= len(st.inp)  #819 (line in Coconut source)
        else _Failed(TrivialError(len(st.inp) + st.shift, Just(EndOfInput()), _named(name)), idx, st, False)))  #820 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(takeP)  #813 (line in Coconut source)


if TYPE_CHECKING:  #825 (line in Coconut source)
    def _named(name: Maybe[str]) -> _Hints:  #825 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #825 (line in Coconut source)
else:  #825 (line in Coconut source)
    @_coconut_match_params('1 name', {"name": 'Maybe[str]', "return": '_Hints'})  #825 (line in Coconut source)
    def _named(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #825 (line in Coconut source)

        _coconut_match_check_12 = False  # type: _coconut.bool  #825 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #825 (line in Coconut source)

        if TYPE_CHECKING:  #825 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #825 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #825 (line in Coconut source)
        if not _coconut_match_check_12:  #827 (line in Coconut source)
            if TYPE_CHECKING:  #827 (line in Coconut source)
                _coconut_match_set_name_name = _coconut_sentinel  #827 (line in Coconut source)
                name = _coconut_sentinel  #827 (line in Coconut source)
            if _coconut_match_args_len == 1:  #827 (line in Coconut source)
                _coconut_match_temp_111 = _coconut_match_args[0]  #827 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_111, Just):  #827 (line in Coconut source)
                    _coconut_match_temp_112 = _coconut_match_fields(_coconut_match_temp_111, Just, 'Just', 1)  #827 (line in Coconut source)
                    if _coconut_match_temp_112 is not None:  #827 (line in Coconut source)
                        _coconut_match_set_name_name = _coconut_match_temp_112[0]  #827 (line in Coconut source)
                        if not _coconut_match_kwargs:  #827 (line in Coconut source)
                            _coconut_match_check_12 = True  #827 (line in Coconut source)
            if _coconut_match_check_12:  #827 (line in Coconut source)
                name = _coconut_match_set_name_name  #827 (line in Coconut source)
                if name:  #827 (line in Coconut source)

                    return _coconut.frozenset([Label(name)])  #827 (line in Coconut source)
                else:  #827 (line in Coconut source)
                    _coconut_match_check_12 = False  #827 (line in Coconut source)

        if not _coconut_match_check_12:  #828 (line in Coconut source)
            if TYPE_CHECKING:  #828 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #828 (line in Coconut source)
            if _coconut_match_args_len == 1:  #828 (line in Coconut source)
                if not _coconut_match_kwargs:  #828 (line in Coconut source)
                    _coconut_match_check_12 = True  #828 (line in Coconut source)
            if _coconut_match_check_12:  #828 (line in Coconut source)

                return _no_hints  #828 (line in Coconut source)


#: takeRest :: MonadParsec e s m => m (Tokens s)
#: -- the rest of the input

        if _coconut_match_check_12 is False:  #825 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _named:', _coconut_match_args)  #825 (line in Coconut source)




takeRest: Parsec[T.Any] = takeWhileP(nothing, const(True))  #833 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #833 (line in Coconut source)

#: atEnd :: MonadParsec e s m => m Bool
atEnd: Parsec[bool] = _Prim(lambda st, idx: _Ok(idx >= len(st.inp), idx, st, _no_hints, False))  #836 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #836 (line in Coconut source)


# The parser's state:


@_coconut_tco  #842 (line in Coconut source)
def _state(st: _St, idx: int) -> State:  #842 (line in Coconut source)
    return _coconut_tail_call_of(State)(st.inp[idx:], idx + st.shift, _pos_state(st.source), st.errors)  #843 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_state)  #842 (line in Coconut source)


def _from_state(state: State) -> _St:  #846 (line in Coconut source)
    return _St(state.stateInput, state.stateOffset, _source(state.statePosState), list(state.stateParseErrors))  #847 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_from_state)  #846 (line in Coconut source)


_coconut_typevar_A_14 = _coconut.typing.TypeVar("_coconut_typevar_A_14", infer_variance=True)  #850 (line in Coconut source)

def _query(func: _coconut.typing.Callable[[_St, int], _coconut_typevar_A_14]) -> Parsec[_coconut_typevar_A_14]:  #850 (line in Coconut source)
    return _Prim(lambda st, idx: _Ok(func(st, idx), idx, st, _no_hints, False))  #851 (line in Coconut source)


#: getParserState :: MonadParsec e s m => m (State s e)
if not TYPE_CHECKING: _coconut_lazy_annotate_def(_query)  #850 (line in Coconut source)


getParserState: Parsec[State] = _query(_state)  #855 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #855 (line in Coconut source)

#: getInput :: MonadParsec e s m => m s
#: -- the rest of the input
getInput: Parsec[T.Any] = _query(lambda st, idx: st.inp[idx:])  #859 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #859 (line in Coconut source)

#: getOffset :: MonadParsec e s m => m Int
#: -- how many tokens have been parsed (much faster than getSourcePos)
getOffset: Parsec[int] = _query(lambda st, idx: idx + st.shift)  #863 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #863 (line in Coconut source)

_errors: Parsec[T.List[ParseError]] = _query(lambda st, _: st.errors)  #865 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #865 (line in Coconut source)


def _set_errors(errors: T.List[ParseError]) -> Parsec[Unit]:  #868 (line in Coconut source)
    return _Prim(lambda st, idx: _Ok((), idx, st._replace(errors=errors), _no_hints, False))  #869 (line in Coconut source)


#: getSourcePos :: MonadParsec e s m => m SourcePos
#: -- the current line and column (which takes time to find)
if not TYPE_CHECKING: _coconut_lazy_annotate_def(_set_errors)  #868 (line in Coconut source)


getSourcePos: Parsec[SourcePos] = _Prim(lambda st, idx:  #874 (line in Coconut source)
    ((lambda source: _Ok(source.pos, idx, st._replace(source=source), _no_hints, False)))(  #875 (line in Coconut source)
    _move_to(idx + st.shift, st.source)))  #874 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #874 (line in Coconut source)


def updateParserState(func: _coconut.typing.Callable[[State], State]) -> Parsec[Unit]:  #879 (line in Coconut source)
    """
    updateParserState :: MonadParsec e s m => (State s e -> State s e) -> m ()
    """  #882 (line in Coconut source)
    return _Prim(lambda st, idx: _Ok((), 0, _from_state(func(_state(st, idx))), _no_hints, False))  #883 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(updateParserState)  #879 (line in Coconut source)


@_coconut_tco  #886 (line in Coconut source)
def setParserState(state: State) -> Parsec[Unit]:  #886 (line in Coconut source)
    """
    setParserState :: MonadParsec e s m => State s e -> m ()
    """  #889 (line in Coconut source)
    return _coconut_tail_call_of(updateParserState)(const(state))  #890 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(setParserState)  #886 (line in Coconut source)


def setInput(inp: T.Any) -> Parsec[Unit]:  #893 (line in Coconut source)
    """
    setInput :: MonadParsec e s m => s -> m ()
    -- goes on with inp in place of the rest of the input
    """  #897 (line in Coconut source)
    return _Prim(lambda st, idx: _Ok((), 0, st._replace(inp=inp, shift=idx + st.shift), _no_hints, False))  #898 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(setInput)  #893 (line in Coconut source)


def setOffset(offset: int) -> Parsec[Unit]:  #901 (line in Coconut source)
    """
    setOffset :: MonadParsec e s m => Int -> m ()
    """  #904 (line in Coconut source)
    return _Prim(lambda st, idx: _Ok((), idx, st._replace(shift=offset - idx), _no_hints, False))  #905 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(setOffset)  #901 (line in Coconut source)


if TYPE_CHECKING:  #908 (line in Coconut source)
    _coconut_typevar_A_15 = _coconut.typing.TypeVar("_coconut_typevar_A_15", infer_variance=True)  #908 (line in Coconut source)
    @_coconut.typing.overload  #908 (line in Coconut source)
    @_coconut_tco  #908 (line in Coconut source)
    def match_(p: Parsec[_coconut_typevar_A_15]) -> Parsec[(_coconut.typing.Tuple[T.Any, _coconut_typevar_A_15])]:  #908 (line in Coconut source)
        """
    match :: MonadParsec e s m => m a -> m (Tokens s, a)
    -- p's result, along with the part of the input that it parsed
    """  #908 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #908 (line in Coconut source)
    @_coconut.typing.overload  #908 (line in Coconut source)
    @_coconut_tco  #908 (line in Coconut source)
    def match_(p: T.Any) -> T.Any:  #908 (line in Coconut source)
        """
    match :: MonadParsec e s m => m a -> m (Tokens s, a)
    -- p's result, along with the part of the input that it parsed
    """  #908 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #908 (line in Coconut source)
    @_coconut_tco  #908 (line in Coconut source)
    def match_(*_coconut_args: _coconut.typing.Any, **_coconut_kwargs: _coconut.typing.Any):  #908 (line in Coconut source)
        """
    match :: MonadParsec e s m => m a -> m (Tokens s, a)
    -- p's result, along with the part of the input that it parsed
    """  #908 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #908 (line in Coconut source)
else:  #908 (line in Coconut source)
    @_coconut_tco  #908 (line in Coconut source)
    @_coconut_match_params('0 p')  #912 (line in Coconut source)
    def match_(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #908 (line in Coconut source)
        """
    match :: MonadParsec e s m => m a -> m (Tokens s, a)
    -- p's result, along with the part of the input that it parsed
    """  #908 (line in Coconut source)

        _coconut_match_check_13 = False  # type: _coconut.bool  #908 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #908 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #908 (line in Coconut source)
        if not _coconut_match_check_13:  #915 (line in Coconut source)
            if TYPE_CHECKING:  #915 (line in Coconut source)
                _coconut_match_set_name_p = _coconut_sentinel  #915 (line in Coconut source)
                p = _coconut_sentinel  #915 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("p" in _coconut_match_kwargs)):  #915 (line in Coconut source)
                _coconut_match_temp_113 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("p")  #915 (line in Coconut source)
                _coconut_match_set_name_p = _coconut_match_temp_113  #915 (line in Coconut source)
                if not _coconut_match_kwargs:  #915 (line in Coconut source)
                    _coconut_match_check_13 = True  #915 (line in Coconut source)
            if _coconut_match_check_13:  #915 (line in Coconut source)
                p = _coconut_match_set_name_p  #915 (line in Coconut source)

                if TYPE_CHECKING:  #918 (line in Coconut source)
                    _coconut_lambda_0 = (lambda _coconut_lambda_arg_0: ([(((bind)(p, (lambda x: getOffset.__fmap__(lambda end: (inp[start:start + end - offset], x)))))) for [inp, start, offset] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #918 (line in Coconut source)
                else:  #918 (line in Coconut source)
                    @_coconut_tco  #918 (line in Coconut source)
                    @_coconut_match_params('1 _coconut_match_arg_0')  #918 (line in Coconut source)
                    def _coconut_lambda_0(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #918 (line in Coconut source)
                        _coconut_match_check_14 = False  #918 (line in Coconut source)
                        if TYPE_CHECKING:  #918 (line in Coconut source)
                            _coconut_match_set_name_inp = _coconut_sentinel  #918 (line in Coconut source)
                            _coconut_match_set_name_start = _coconut_sentinel  #918 (line in Coconut source)
                            _coconut_match_set_name_offset = _coconut_sentinel  #918 (line in Coconut source)
                            inp = _coconut_sentinel  #918 (line in Coconut source)
                            start = _coconut_sentinel  #918 (line in Coconut source)
                            offset = _coconut_sentinel  #918 (line in Coconut source)
                        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #918 (line in Coconut source)

                        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #918 (line in Coconut source)
                        if _coconut_match_args_len == 1:  #918 (line in Coconut source)
                            _coconut_match_temp_114 = _coconut_match_args[0]  #918 (line in Coconut source)
                            if ((_coconut.isinstance(_coconut_match_temp_114, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_114, _coconut.list) or _coconut.isinstance(_coconut_match_temp_114, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_114) == 3):  #918 (line in Coconut source)
                                _coconut_match_set_name_inp = _coconut_match_temp_114[0]  #918 (line in Coconut source)
                                _coconut_match_set_name_start = _coconut_match_temp_114[1]  #918 (line in Coconut source)
                                _coconut_match_set_name_offset = _coconut_match_temp_114[2]  #918 (line in Coconut source)
                                if not _coconut_match_kwargs:  #918 (line in Coconut source)
                                    _coconut_match_check_14 = True  #918 (line in Coconut source)
                        if _coconut_match_check_14:  #918 (line in Coconut source)
                            inp = _coconut_match_set_name_inp  #918 (line in Coconut source)
                            start = _coconut_match_set_name_start  #918 (line in Coconut source)
                            offset = _coconut_match_set_name_offset  #918 (line in Coconut source)
                        if _coconut_match_check_14 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_114, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_114, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_114, _coconut.str_like_types)):  #918 (line in Coconut source)
                            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case(p) = _query((st, idx) => (st.inp, idx, idx + st.shift)).__bind__(def ((inp, start, offset)) => (\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #918 (line in Coconut source)
                        if _coconut_match_check_14 is False:  #918 (line in Coconut source)
                            raise _coconut_FunctionMatchError('case(p) = _query((st, idx) => (st.inp, idx, idx + st.shift)).__bind__(def ((inp, start, offset)) => (', _coconut_match_args)  #918 (line in Coconut source)
                        return _coconut_tail_call_of((bind))(p, (lambda x: getOffset.__fmap__(lambda end: (inp[start:start + end - offset], x))))  #918 (line in Coconut source)

                return _coconut_tail_call_of(_query(lambda st, idx: (st.inp, idx, idx + st.shift)).__bind__)(  #915 (line in Coconut source)
                    ((lambda _coconut_lambda_arg_0: ([(((bind)(p, (lambda x: getOffset.__fmap__(lambda end: (inp[start:start + end - offset], x)))))) for  #916 (line in Coconut source)
                    [inp, start, offset] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_0))  #915 (line in Coconut source)


# Control.Monad.Combinators, with the types that they have for Parsec (and any for a transformer over it):



        if _coconut_match_check_13 is False:  #908 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def match_[A]:', _coconut_match_args)  #908 (line in Coconut source)




if TYPE_CHECKING:  #923 (line in Coconut source)
    _coconut_typevar_A_16 = _coconut.typing.TypeVar("_coconut_typevar_A_16", infer_variance=True)  #923 (line in Coconut source)
    @_coconut.typing.overload  #923 (line in Coconut source)
    @_coconut_tco  #923 (line in Coconut source)
    def many(p: Parsec[_coconut_typevar_A_16]) -> Parsec[T.List[_coconut_typevar_A_16]]:  #923 (line in Coconut source)
        """
    many :: Parsec e s a -> Parsec e s [a]
    -- p zero or more times (p must consume input when it succeeds)
    """  #923 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #923 (line in Coconut source)
    @_coconut.typing.overload  #923 (line in Coconut source)
    @_coconut_tco  #923 (line in Coconut source)
    def many(p: T.Any) -> T.Any:  #923 (line in Coconut source)
        """
    many :: Parsec e s a -> Parsec e s [a]
    -- p zero or more times (p must consume input when it succeeds)
    """  #923 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #923 (line in Coconut source)
    @_coconut_tco  #923 (line in Coconut source)
    def many(*_coconut_args: _coconut.typing.Any, **_coconut_kwargs: _coconut.typing.Any):  #923 (line in Coconut source)
        """
    many :: Parsec e s a -> Parsec e s [a]
    -- p zero or more times (p must consume input when it succeeds)
    """  #923 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #923 (line in Coconut source)
else:  #923 (line in Coconut source)
    @_coconut_tco  #923 (line in Coconut source)
    @_coconut_match_params('0 p')  #927 (line in Coconut source)
    def many(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #923 (line in Coconut source)
        """
    many :: Parsec e s a -> Parsec e s [a]
    -- p zero or more times (p must consume input when it succeeds)
    """  #923 (line in Coconut source)

        _coconut_match_check_15 = False  # type: _coconut.bool  #923 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #923 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #923 (line in Coconut source)
        if not _coconut_match_check_15:  #930 (line in Coconut source)
            if TYPE_CHECKING:  #930 (line in Coconut source)
                _coconut_match_set_name_p = _coconut_sentinel  #930 (line in Coconut source)
                p = _coconut_sentinel  #930 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("p" in _coconut_match_kwargs)):  #930 (line in Coconut source)
                _coconut_match_temp_115 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("p")  #930 (line in Coconut source)
                _coconut_match_set_name_p = _coconut_match_temp_115  #930 (line in Coconut source)
                if not _coconut_match_kwargs:  #930 (line in Coconut source)
                    _coconut_match_check_15 = True  #930 (line in Coconut source)
            if _coconut_match_check_15:  #930 (line in Coconut source)
                p = _coconut_match_set_name_p  #930 (line in Coconut source)

                _coconut_where_q_0 = _parser(p)  #931 (line in Coconut source)


                if (isinstance)(_coconut_where_q_0, Liftable):  #930 (line in Coconut source)
                    return _Many(_coconut_where_q_0)  #930 (line in Coconut source)
                return _coconut_tail_call_of(_A.many)(_coconut_where_q_0)  #930 (line in Coconut source)


        if _coconut_match_check_15 is False:  #923 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def many[A]:', _coconut_match_args)  #923 (line in Coconut source)




if TYPE_CHECKING:  #934 (line in Coconut source)
    _coconut_typevar_A_17 = _coconut.typing.TypeVar("_coconut_typevar_A_17", infer_variance=True)  #934 (line in Coconut source)
    @_coconut.typing.overload  #934 (line in Coconut source)
    @_coconut_tco  #934 (line in Coconut source)
    def some(p: Parsec[_coconut_typevar_A_17]) -> Parsec[T.List[_coconut_typevar_A_17]]:  #934 (line in Coconut source)
        """
    some :: Parsec e s a -> Parsec e s [a]
    -- p one or more times
    """  #934 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #934 (line in Coconut source)
    @_coconut.typing.overload  #934 (line in Coconut source)
    @_coconut_tco  #934 (line in Coconut source)
    def some(p: T.Any) -> T.Any:  #934 (line in Coconut source)
        """
    some :: Parsec e s a -> Parsec e s [a]
    -- p one or more times
    """  #934 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #934 (line in Coconut source)
    @_coconut_tco  #934 (line in Coconut source)
    def some(*_coconut_args: _coconut.typing.Any, **_coconut_kwargs: _coconut.typing.Any):  #934 (line in Coconut source)
        """
    some :: Parsec e s a -> Parsec e s [a]
    -- p one or more times
    """  #934 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #934 (line in Coconut source)
else:  #934 (line in Coconut source)
    @_coconut_tco  #934 (line in Coconut source)
    @_coconut_match_params('0 p')  #938 (line in Coconut source)
    def some(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #934 (line in Coconut source)
        """
    some :: Parsec e s a -> Parsec e s [a]
    -- p one or more times
    """  #934 (line in Coconut source)

        _coconut_match_check_16 = False  # type: _coconut.bool  #934 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #934 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #934 (line in Coconut source)
        if not _coconut_match_check_16:  #941 (line in Coconut source)
            if TYPE_CHECKING:  #941 (line in Coconut source)
                _coconut_match_set_name_p = _coconut_sentinel  #941 (line in Coconut source)
                p = _coconut_sentinel  #941 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("p" in _coconut_match_kwargs)):  #941 (line in Coconut source)
                _coconut_match_temp_116 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("p")  #941 (line in Coconut source)
                _coconut_match_set_name_p = _coconut_match_temp_116  #941 (line in Coconut source)
                if not _coconut_match_kwargs:  #941 (line in Coconut source)
                    _coconut_match_check_16 = True  #941 (line in Coconut source)
            if _coconut_match_check_16:  #941 (line in Coconut source)
                p = _coconut_match_set_name_p  #941 (line in Coconut source)

                _coconut_where_q_1 = _parser(p)  #944 (line in Coconut source)


                if (isinstance)(_coconut_where_q_1, Liftable):  #942 (line in Coconut source)
                    return _Bind(_coconut_where_q_1, lambda x: many(_coconut_where_q_1).__fmap__(lambda xs: [x,] + xs), (_coconut_where_q_1,))  #942 (line in Coconut source)
                return _coconut_tail_call_of(_A.some)(_coconut_where_q_1)  #942 (line in Coconut source)


        if _coconut_match_check_16 is False:  #934 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def some[A]:', _coconut_match_args)  #934 (line in Coconut source)




if TYPE_CHECKING:  #947 (line in Coconut source)
    _coconut_typevar_A_18 = _coconut.typing.TypeVar("_coconut_typevar_A_18", infer_variance=True)  #947 (line in Coconut source)
    @_coconut.typing.overload  #947 (line in Coconut source)
    @_coconut_tco  #947 (line in Coconut source)
    def optional(p: Parsec[_coconut_typevar_A_18]) -> Parsec[Maybe[_coconut_typevar_A_18]]:  #947 (line in Coconut source)
        """
    optional :: Parsec e s a -> Parsec e s (Maybe a)
    """  #947 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #947 (line in Coconut source)
    @_coconut.typing.overload  #947 (line in Coconut source)
    @_coconut_tco  #947 (line in Coconut source)
    def optional(p: T.Any) -> T.Any:  #947 (line in Coconut source)
        """
    optional :: Parsec e s a -> Parsec e s (Maybe a)
    """  #947 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #947 (line in Coconut source)
    @_coconut_tco  #947 (line in Coconut source)
    def optional(*_coconut_args: _coconut.typing.Any, **_coconut_kwargs: _coconut.typing.Any):  #947 (line in Coconut source)
        """
    optional :: Parsec e s a -> Parsec e s (Maybe a)
    """  #947 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #947 (line in Coconut source)
else:  #947 (line in Coconut source)
    @_coconut_tco  #947 (line in Coconut source)
    @_coconut_match_params('0 p')  #950 (line in Coconut source)
    def optional(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #947 (line in Coconut source)
        """
    optional :: Parsec e s a -> Parsec e s (Maybe a)
    """  #947 (line in Coconut source)

        _coconut_match_check_17 = False  # type: _coconut.bool  #947 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #947 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #947 (line in Coconut source)
        if not _coconut_match_check_17:  #953 (line in Coconut source)
            if TYPE_CHECKING:  #953 (line in Coconut source)
                _coconut_match_set_name_p = _coconut_sentinel  #953 (line in Coconut source)
                p = _coconut_sentinel  #953 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("p" in _coconut_match_kwargs)):  #953 (line in Coconut source)
                _coconut_match_temp_117 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("p")  #953 (line in Coconut source)
                _coconut_match_set_name_p = _coconut_match_temp_117  #953 (line in Coconut source)
                if not _coconut_match_kwargs:  #953 (line in Coconut source)
                    _coconut_match_check_17 = True  #953 (line in Coconut source)
            if _coconut_match_check_17:  #953 (line in Coconut source)
                p = _coconut_match_set_name_p  #953 (line in Coconut source)

                return _coconut_tail_call_of(_made_of)((p,), _C.optional(_parser(p)))  #953 (line in Coconut source)



        if _coconut_match_check_17 is False:  #947 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def \\optional[A]:', _coconut_match_args)  #947 (line in Coconut source)




if TYPE_CHECKING:  #956 (line in Coconut source)
    _coconut_typevar_A_19 = _coconut.typing.TypeVar("_coconut_typevar_A_19", infer_variance=True)  #956 (line in Coconut source)
    _coconut_typevar_B_4 = _coconut.typing.TypeVar("_coconut_typevar_B_4", infer_variance=True)  #956 (line in Coconut source)
    @_coconut.typing.overload  #956 (line in Coconut source)
    @_coconut_tco  #956 (line in Coconut source)
    def option(x: _coconut_typevar_A_19, p: Parsec[_coconut_typevar_B_4]) -> Parsec[_coconut.typing.Union[_coconut_typevar_A_19, _coconut_typevar_B_4]]:  #956 (line in Coconut source)
        """
    option :: a -> Parsec e s a -> Parsec e s a
    -- p, or x if it fails without consuming input
    """  #956 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #956 (line in Coconut source)
    @_coconut.typing.overload  #956 (line in Coconut source)
    @_coconut_tco  #956 (line in Coconut source)
    def option(x: _coconut_typevar_A_19, p: T.Any) -> T.Any:  #956 (line in Coconut source)
        """
    option :: a -> Parsec e s a -> Parsec e s a
    -- p, or x if it fails without consuming input
    """  #956 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #956 (line in Coconut source)
    @_coconut_tco  #956 (line in Coconut source)
    def option(*_coconut_args: _coconut.typing.Any, **_coconut_kwargs: _coconut.typing.Any):  #956 (line in Coconut source)
        """
    option :: a -> Parsec e s a -> Parsec e s a
    -- p, or x if it fails without consuming input
    """  #956 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #956 (line in Coconut source)
else:  #956 (line in Coconut source)
    @_coconut_tco  #956 (line in Coconut source)
    @_coconut_match_params('0 x, p')  #960 (line in Coconut source)
    def option(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #956 (line in Coconut source)
        """
    option :: a -> Parsec e s a -> Parsec e s a
    -- p, or x if it fails without consuming input
    """  #956 (line in Coconut source)

        _coconut_match_check_18 = False  # type: _coconut.bool  #956 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #956 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #956 (line in Coconut source)
        if not _coconut_match_check_18:  #963 (line in Coconut source)
            if TYPE_CHECKING:  #963 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  #963 (line in Coconut source)
                _coconut_match_set_name_p = _coconut_sentinel  #963 (line in Coconut source)
                x = _coconut_sentinel  #963 (line in Coconut source)
                p = _coconut_sentinel  #963 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("p" in _coconut_match_kwargs)):  #963 (line in Coconut source)
                _coconut_match_temp_118 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #963 (line in Coconut source)
                _coconut_match_temp_119 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("p")  #963 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_118  #963 (line in Coconut source)
                _coconut_match_set_name_p = _coconut_match_temp_119  #963 (line in Coconut source)
                if not _coconut_match_kwargs:  #963 (line in Coconut source)
                    _coconut_match_check_18 = True  #963 (line in Coconut source)
            if _coconut_match_check_18:  #963 (line in Coconut source)
                x = _coconut_match_set_name_x  #963 (line in Coconut source)
                p = _coconut_match_set_name_p  #963 (line in Coconut source)

                return _coconut_tail_call_of(_C.option)(x, _parser(p))  #963 (line in Coconut source)



        if _coconut_match_check_18 is False:  #956 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def option[A, B]:', _coconut_match_args)  #956 (line in Coconut source)




if TYPE_CHECKING:  #966 (line in Coconut source)
    _coconut_typevar_A_20 = _coconut.typing.TypeVar("_coconut_typevar_A_20", infer_variance=True)  #966 (line in Coconut source)
    @_coconut.typing.overload  #966 (line in Coconut source)
    @_coconut_tco  #966 (line in Coconut source)
    def choice(ps: _coconut.typing.Iterable[Parsec[_coconut_typevar_A_20]]) -> Parsec[_coconut_typevar_A_20]:  #966 (line in Coconut source)
        """
    choice :: Foldable f => f (Parsec e s a) -> Parsec e s a
    """  #966 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #966 (line in Coconut source)
    @_coconut.typing.overload  #966 (line in Coconut source)
    @_coconut_tco  #966 (line in Coconut source)
    def choice(ps: T.Any) -> T.Any:  #966 (line in Coconut source)
        """
    choice :: Foldable f => f (Parsec e s a) -> Parsec e s a
    """  #966 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #966 (line in Coconut source)
    @_coconut_tco  #966 (line in Coconut source)
    def choice(*_coconut_args: _coconut.typing.Any, **_coconut_kwargs: _coconut.typing.Any):  #966 (line in Coconut source)
        """
    choice :: Foldable f => f (Parsec e s a) -> Parsec e s a
    """  #966 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #966 (line in Coconut source)
else:  #966 (line in Coconut source)
    @_coconut_tco  #966 (line in Coconut source)
    @_coconut_match_params('0 ps')  #969 (line in Coconut source)
    def choice(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #966 (line in Coconut source)
        """
    choice :: Foldable f => f (Parsec e s a) -> Parsec e s a
    """  #966 (line in Coconut source)

        _coconut_match_check_19 = False  # type: _coconut.bool  #966 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #966 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #966 (line in Coconut source)
        if not _coconut_match_check_19:  #972 (line in Coconut source)
            if TYPE_CHECKING:  #972 (line in Coconut source)
                _coconut_match_set_name_ps = _coconut_sentinel  #972 (line in Coconut source)
                ps = _coconut_sentinel  #972 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("ps" in _coconut_match_kwargs)):  #972 (line in Coconut source)
                _coconut_match_temp_120 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("ps")  #972 (line in Coconut source)
                _coconut_match_set_name_ps = _coconut_match_temp_120  #972 (line in Coconut source)
                if not _coconut_match_kwargs:  #972 (line in Coconut source)
                    _coconut_match_check_19 = True  #972 (line in Coconut source)
            if _coconut_match_check_19:  #972 (line in Coconut source)
                ps = _coconut_match_set_name_ps  #972 (line in Coconut source)

                return _coconut_tail_call_of(_parser)(_C.choice(ps))  #972 (line in Coconut source)



        if _coconut_match_check_19 is False:  #966 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def choice[A]:', _coconut_match_args)  #966 (line in Coconut source)




if TYPE_CHECKING:  #975 (line in Coconut source)
    _coconut_typevar_A_21 = _coconut.typing.TypeVar("_coconut_typevar_A_21", infer_variance=True)  #975 (line in Coconut source)
    @_coconut.typing.overload  #975 (line in Coconut source)
    @_coconut_tco  #975 (line in Coconut source)
    def between(open: Parsec[T.Any], close: Parsec[T.Any], p: Parsec[_coconut_typevar_A_21]) -> Parsec[_coconut_typevar_A_21]:  #975 (line in Coconut source)
        """
    between :: Parsec e s open -> Parsec e s close -> Parsec e s a -> Parsec e s a
    """  #975 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #975 (line in Coconut source)
    @_coconut.typing.overload  #975 (line in Coconut source)
    @_coconut_tco  #975 (line in Coconut source)
    def between(open: T.Any, close: T.Any, p: T.Any) -> T.Any:  #975 (line in Coconut source)
        """
    between :: Parsec e s open -> Parsec e s close -> Parsec e s a -> Parsec e s a
    """  #975 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #975 (line in Coconut source)
    @_coconut_tco  #975 (line in Coconut source)
    def between(*_coconut_args: _coconut.typing.Any, **_coconut_kwargs: _coconut.typing.Any):  #975 (line in Coconut source)
        """
    between :: Parsec e s open -> Parsec e s close -> Parsec e s a -> Parsec e s a
    """  #975 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #975 (line in Coconut source)
else:  #975 (line in Coconut source)
    @_coconut_tco  #975 (line in Coconut source)
    @_coconut_match_params('0 open, close, p')  #978 (line in Coconut source)
    def between(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #975 (line in Coconut source)
        """
    between :: Parsec e s open -> Parsec e s close -> Parsec e s a -> Parsec e s a
    """  #975 (line in Coconut source)

        _coconut_match_check_20 = False  # type: _coconut.bool  #975 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #975 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #975 (line in Coconut source)
        if not _coconut_match_check_20:  #981 (line in Coconut source)
            if TYPE_CHECKING:  #981 (line in Coconut source)
                _coconut_match_set_name_open = _coconut_sentinel  #981 (line in Coconut source)
                _coconut_match_set_name_close = _coconut_sentinel  #981 (line in Coconut source)
                _coconut_match_set_name_p = _coconut_sentinel  #981 (line in Coconut source)
                open = _coconut_sentinel  #981 (line in Coconut source)
                close = _coconut_sentinel  #981 (line in Coconut source)
                p = _coconut_sentinel  #981 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("open" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("close" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("p" in _coconut_match_kwargs)):  #981 (line in Coconut source)
                _coconut_match_temp_121 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("open")  #981 (line in Coconut source)
                _coconut_match_temp_122 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("close")  #981 (line in Coconut source)
                _coconut_match_temp_123 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("p")  #981 (line in Coconut source)
                _coconut_match_set_name_open = _coconut_match_temp_121  #981 (line in Coconut source)
                _coconut_match_set_name_close = _coconut_match_temp_122  #981 (line in Coconut source)
                _coconut_match_set_name_p = _coconut_match_temp_123  #981 (line in Coconut source)
                if not _coconut_match_kwargs:  #981 (line in Coconut source)
                    _coconut_match_check_20 = True  #981 (line in Coconut source)
            if _coconut_match_check_20:  #981 (line in Coconut source)
                open = _coconut_match_set_name_open  #981 (line in Coconut source)
                close = _coconut_match_set_name_close  #981 (line in Coconut source)
                p = _coconut_match_set_name_p  #981 (line in Coconut source)

                return _coconut_tail_call_of(_C.between)(_parser(open), _parser(close), _parser(p))  #981 (line in Coconut source)



        if _coconut_match_check_20 is False:  #975 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def between[A]:', _coconut_match_args)  #975 (line in Coconut source)




if TYPE_CHECKING:  #984 (line in Coconut source)
    _coconut_typevar_A_22 = _coconut.typing.TypeVar("_coconut_typevar_A_22", infer_variance=True)  #984 (line in Coconut source)
    _coconut_typevar_B_5 = _coconut.typing.TypeVar("_coconut_typevar_B_5", infer_variance=True)  #984 (line in Coconut source)
    @_coconut.typing.overload  #984 (line in Coconut source)
    @_coconut_tco  #984 (line in Coconut source)
    def eitherP(p: Parsec[_coconut_typevar_A_22], q: Parsec[_coconut_typevar_B_5]) -> Parsec[Either[_coconut_typevar_A_22, _coconut_typevar_B_5]]:  #984 (line in Coconut source)
        """
    eitherP :: Parsec e s a -> Parsec e s b -> Parsec e s (Either a b)
    """  #984 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #984 (line in Coconut source)
    @_coconut.typing.overload  #984 (line in Coconut source)
    @_coconut_tco  #984 (line in Coconut source)
    def eitherP(p: T.Any, q: T.Any) -> T.Any:  #984 (line in Coconut source)
        """
    eitherP :: Parsec e s a -> Parsec e s b -> Parsec e s (Either a b)
    """  #984 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #984 (line in Coconut source)
    @_coconut_tco  #984 (line in Coconut source)
    def eitherP(*_coconut_args: _coconut.typing.Any, **_coconut_kwargs: _coconut.typing.Any):  #984 (line in Coconut source)
        """
    eitherP :: Parsec e s a -> Parsec e s b -> Parsec e s (Either a b)
    """  #984 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #984 (line in Coconut source)
else:  #984 (line in Coconut source)
    @_coconut_tco  #984 (line in Coconut source)
    @_coconut_match_params('0 p, q')  #987 (line in Coconut source)
    def eitherP(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #984 (line in Coconut source)
        """
    eitherP :: Parsec e s a -> Parsec e s b -> Parsec e s (Either a b)
    """  #984 (line in Coconut source)

        _coconut_match_check_21 = False  # type: _coconut.bool  #984 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #984 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #984 (line in Coconut source)
        if not _coconut_match_check_21:  #990 (line in Coconut source)
            if TYPE_CHECKING:  #990 (line in Coconut source)
                _coconut_match_set_name_p = _coconut_sentinel  #990 (line in Coconut source)
                _coconut_match_set_name_q = _coconut_sentinel  #990 (line in Coconut source)
                p = _coconut_sentinel  #990 (line in Coconut source)
                q = _coconut_sentinel  #990 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("p" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("q" in _coconut_match_kwargs)):  #990 (line in Coconut source)
                _coconut_match_temp_124 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("p")  #990 (line in Coconut source)
                _coconut_match_temp_125 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("q")  #990 (line in Coconut source)
                _coconut_match_set_name_p = _coconut_match_temp_124  #990 (line in Coconut source)
                _coconut_match_set_name_q = _coconut_match_temp_125  #990 (line in Coconut source)
                if not _coconut_match_kwargs:  #990 (line in Coconut source)
                    _coconut_match_check_21 = True  #990 (line in Coconut source)
            if _coconut_match_check_21:  #990 (line in Coconut source)
                p = _coconut_match_set_name_p  #990 (line in Coconut source)
                q = _coconut_match_set_name_q  #990 (line in Coconut source)

                return _coconut_tail_call_of(_made_of)((p, q), _C.eitherP(_parser(p), _parser(q)))  #990 (line in Coconut source)



        if _coconut_match_check_21 is False:  #984 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def eitherP[A, B]:', _coconut_match_args)  #984 (line in Coconut source)




if TYPE_CHECKING:  #993 (line in Coconut source)
    _coconut_typevar_A_23 = _coconut.typing.TypeVar("_coconut_typevar_A_23", infer_variance=True)  #993 (line in Coconut source)
    @_coconut.typing.overload  #993 (line in Coconut source)
    @_coconut_tco  #993 (line in Coconut source)
    def count(n: int, p: Parsec[_coconut_typevar_A_23]) -> Parsec[T.List[_coconut_typevar_A_23]]:  #993 (line in Coconut source)
        """
    count :: Int -> Parsec e s a -> Parsec e s [a]
    -- p exactly n times
    """  #993 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #993 (line in Coconut source)
    @_coconut.typing.overload  #993 (line in Coconut source)
    @_coconut_tco  #993 (line in Coconut source)
    def count(n: int, p: T.Any) -> T.Any:  #993 (line in Coconut source)
        """
    count :: Int -> Parsec e s a -> Parsec e s [a]
    -- p exactly n times
    """  #993 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #993 (line in Coconut source)
    @_coconut_tco  #993 (line in Coconut source)
    def count(*_coconut_args: _coconut.typing.Any, **_coconut_kwargs: _coconut.typing.Any):  #993 (line in Coconut source)
        """
    count :: Int -> Parsec e s a -> Parsec e s [a]
    -- p exactly n times
    """  #993 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #993 (line in Coconut source)
else:  #993 (line in Coconut source)
    @_coconut_tco  #993 (line in Coconut source)
    @_coconut_match_params('0 n, p')  #997 (line in Coconut source)
    def count(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #993 (line in Coconut source)
        """
    count :: Int -> Parsec e s a -> Parsec e s [a]
    -- p exactly n times
    """  #993 (line in Coconut source)

        _coconut_match_check_22 = False  # type: _coconut.bool  #993 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #993 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #993 (line in Coconut source)
        if not _coconut_match_check_22:  #1000 (line in Coconut source)
            if TYPE_CHECKING:  #1000 (line in Coconut source)
                _coconut_match_set_name_n = _coconut_sentinel  #1000 (line in Coconut source)
                _coconut_match_set_name_p = _coconut_sentinel  #1000 (line in Coconut source)
                n = _coconut_sentinel  #1000 (line in Coconut source)
                p = _coconut_sentinel  #1000 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("n" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("p" in _coconut_match_kwargs)):  #1000 (line in Coconut source)
                _coconut_match_temp_126 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("n")  #1000 (line in Coconut source)
                _coconut_match_temp_127 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("p")  #1000 (line in Coconut source)
                _coconut_match_set_name_n = _coconut_match_temp_126  #1000 (line in Coconut source)
                _coconut_match_set_name_p = _coconut_match_temp_127  #1000 (line in Coconut source)
                if not _coconut_match_kwargs:  #1000 (line in Coconut source)
                    _coconut_match_check_22 = True  #1000 (line in Coconut source)
            if _coconut_match_check_22:  #1000 (line in Coconut source)
                n = _coconut_match_set_name_n  #1000 (line in Coconut source)
                p = _coconut_match_set_name_p  #1000 (line in Coconut source)

                return _coconut_tail_call_of(_made_of)((p,), _C.count(n, _parser(p)))  #1000 (line in Coconut source)



        if _coconut_match_check_22 is False:  #993 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def \\count[A]:', _coconut_match_args)  #993 (line in Coconut source)




if TYPE_CHECKING:  #1003 (line in Coconut source)
    _coconut_typevar_A_24 = _coconut.typing.TypeVar("_coconut_typevar_A_24", infer_variance=True)  #1003 (line in Coconut source)
    @_coconut.typing.overload  #1003 (line in Coconut source)
    @_coconut_tco  #1003 (line in Coconut source)
    def count_(least: int, most: int, p: Parsec[_coconut_typevar_A_24]) -> Parsec[T.List[_coconut_typevar_A_24]]:  #1003 (line in Coconut source)
        """
    count' :: Int -> Int -> Parsec e s a -> Parsec e s [a]
    -- p from least to most times
    """  #1003 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #1003 (line in Coconut source)
    @_coconut.typing.overload  #1003 (line in Coconut source)
    @_coconut_tco  #1003 (line in Coconut source)
    def count_(least: int, most: int, p: T.Any) -> T.Any:  #1003 (line in Coconut source)
        """
    count' :: Int -> Int -> Parsec e s a -> Parsec e s [a]
    -- p from least to most times
    """  #1003 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #1003 (line in Coconut source)
    @_coconut_tco  #1003 (line in Coconut source)
    def count_(*_coconut_args: _coconut.typing.Any, **_coconut_kwargs: _coconut.typing.Any):  #1003 (line in Coconut source)
        """
    count' :: Int -> Int -> Parsec e s a -> Parsec e s [a]
    -- p from least to most times
    """  #1003 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #1003 (line in Coconut source)
else:  #1003 (line in Coconut source)
    @_coconut_tco  #1003 (line in Coconut source)
    @_coconut_match_params('0 least, most, p')  #1007 (line in Coconut source)
    def count_(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #1003 (line in Coconut source)
        """
    count' :: Int -> Int -> Parsec e s a -> Parsec e s [a]
    -- p from least to most times
    """  #1003 (line in Coconut source)

        _coconut_match_check_23 = False  # type: _coconut.bool  #1003 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #1003 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #1003 (line in Coconut source)
        if not _coconut_match_check_23:  #1010 (line in Coconut source)
            if TYPE_CHECKING:  #1010 (line in Coconut source)
                _coconut_match_set_name_least = _coconut_sentinel  #1010 (line in Coconut source)
                _coconut_match_set_name_most = _coconut_sentinel  #1010 (line in Coconut source)
                _coconut_match_set_name_p = _coconut_sentinel  #1010 (line in Coconut source)
                least = _coconut_sentinel  #1010 (line in Coconut source)
                most = _coconut_sentinel  #1010 (line in Coconut source)
                p = _coconut_sentinel  #1010 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("least" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("most" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("p" in _coconut_match_kwargs)):  #1010 (line in Coconut source)
                _coconut_match_temp_128 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("least")  #1010 (line in Coconut source)
                _coconut_match_temp_129 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("most")  #1010 (line in Coconut source)
                _coconut_match_temp_130 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("p")  #1010 (line in Coconut source)
                _coconut_match_set_name_least = _coconut_match_temp_128  #1010 (line in Coconut source)
                _coconut_match_set_name_most = _coconut_match_temp_129  #1010 (line in Coconut source)
                _coconut_match_set_name_p = _coconut_match_temp_130  #1010 (line in Coconut source)
                if not _coconut_match_kwargs:  #1010 (line in Coconut source)
                    _coconut_match_check_23 = True  #1010 (line in Coconut source)
            if _coconut_match_check_23:  #1010 (line in Coconut source)
                least = _coconut_match_set_name_least  #1010 (line in Coconut source)
                most = _coconut_match_set_name_most  #1010 (line in Coconut source)
                p = _coconut_match_set_name_p  #1010 (line in Coconut source)

                return _coconut_tail_call_of(_made_of)((p,), _C.count_(least, most, _parser(p)))  #1010 (line in Coconut source)



        if _coconut_match_check_23 is False:  #1003 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def count_[A]:', _coconut_match_args)  #1003 (line in Coconut source)




if TYPE_CHECKING:  #1013 (line in Coconut source)
    _coconut_typevar_A_25 = _coconut.typing.TypeVar("_coconut_typevar_A_25", infer_variance=True)  #1013 (line in Coconut source)
    @_coconut.typing.overload  #1013 (line in Coconut source)
    @_coconut_tco  #1013 (line in Coconut source)
    def sepBy(p: Parsec[_coconut_typevar_A_25], sep: Parsec[T.Any]) -> Parsec[T.List[_coconut_typevar_A_25]]:  #1013 (line in Coconut source)
        """
    sepBy :: Parsec e s a -> Parsec e s sep -> Parsec e s [a]
    """  #1013 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #1013 (line in Coconut source)
    @_coconut.typing.overload  #1013 (line in Coconut source)
    @_coconut_tco  #1013 (line in Coconut source)
    def sepBy(p: T.Any, sep: T.Any) -> T.Any:  #1013 (line in Coconut source)
        """
    sepBy :: Parsec e s a -> Parsec e s sep -> Parsec e s [a]
    """  #1013 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #1013 (line in Coconut source)
    @_coconut_tco  #1013 (line in Coconut source)
    def sepBy(*_coconut_args: _coconut.typing.Any, **_coconut_kwargs: _coconut.typing.Any):  #1013 (line in Coconut source)
        """
    sepBy :: Parsec e s a -> Parsec e s sep -> Parsec e s [a]
    """  #1013 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #1013 (line in Coconut source)
else:  #1013 (line in Coconut source)
    @_coconut_tco  #1013 (line in Coconut source)
    @_coconut_match_params('0 p, sep')  #1016 (line in Coconut source)
    def sepBy(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #1013 (line in Coconut source)
        """
    sepBy :: Parsec e s a -> Parsec e s sep -> Parsec e s [a]
    """  #1013 (line in Coconut source)

        _coconut_match_check_24 = False  # type: _coconut.bool  #1013 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #1013 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #1013 (line in Coconut source)
        if not _coconut_match_check_24:  #1019 (line in Coconut source)
            if TYPE_CHECKING:  #1019 (line in Coconut source)
                _coconut_match_set_name_p = _coconut_sentinel  #1019 (line in Coconut source)
                _coconut_match_set_name_sep = _coconut_sentinel  #1019 (line in Coconut source)
                p = _coconut_sentinel  #1019 (line in Coconut source)
                sep = _coconut_sentinel  #1019 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("p" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("sep" in _coconut_match_kwargs)):  #1019 (line in Coconut source)
                _coconut_match_temp_131 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("p")  #1019 (line in Coconut source)
                _coconut_match_temp_132 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("sep")  #1019 (line in Coconut source)
                _coconut_match_set_name_p = _coconut_match_temp_131  #1019 (line in Coconut source)
                _coconut_match_set_name_sep = _coconut_match_temp_132  #1019 (line in Coconut source)
                if not _coconut_match_kwargs:  #1019 (line in Coconut source)
                    _coconut_match_check_24 = True  #1019 (line in Coconut source)
            if _coconut_match_check_24:  #1019 (line in Coconut source)
                p = _coconut_match_set_name_p  #1019 (line in Coconut source)
                sep = _coconut_match_set_name_sep  #1019 (line in Coconut source)

                return _coconut_tail_call_of(_made_of)((p, sep), _C.sepBy(_parser(p), _parser(sep)))  #1019 (line in Coconut source)



        if _coconut_match_check_24 is False:  #1013 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def sepBy[A]:', _coconut_match_args)  #1013 (line in Coconut source)




if TYPE_CHECKING:  #1022 (line in Coconut source)
    _coconut_typevar_A_26 = _coconut.typing.TypeVar("_coconut_typevar_A_26", infer_variance=True)  #1022 (line in Coconut source)
    @_coconut.typing.overload  #1022 (line in Coconut source)
    @_coconut_tco  #1022 (line in Coconut source)
    def sepBy1(p: Parsec[_coconut_typevar_A_26], sep: Parsec[T.Any]) -> Parsec[T.List[_coconut_typevar_A_26]]:  #1022 (line in Coconut source)
        """
    sepBy1 :: Parsec e s a -> Parsec e s sep -> Parsec e s [a]
    """  #1022 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #1022 (line in Coconut source)
    @_coconut.typing.overload  #1022 (line in Coconut source)
    @_coconut_tco  #1022 (line in Coconut source)
    def sepBy1(p: T.Any, sep: T.Any) -> T.Any:  #1022 (line in Coconut source)
        """
    sepBy1 :: Parsec e s a -> Parsec e s sep -> Parsec e s [a]
    """  #1022 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #1022 (line in Coconut source)
    @_coconut_tco  #1022 (line in Coconut source)
    def sepBy1(*_coconut_args: _coconut.typing.Any, **_coconut_kwargs: _coconut.typing.Any):  #1022 (line in Coconut source)
        """
    sepBy1 :: Parsec e s a -> Parsec e s sep -> Parsec e s [a]
    """  #1022 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #1022 (line in Coconut source)
else:  #1022 (line in Coconut source)
    @_coconut_tco  #1022 (line in Coconut source)
    @_coconut_match_params('0 p, sep')  #1025 (line in Coconut source)
    def sepBy1(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #1022 (line in Coconut source)
        """
    sepBy1 :: Parsec e s a -> Parsec e s sep -> Parsec e s [a]
    """  #1022 (line in Coconut source)

        _coconut_match_check_25 = False  # type: _coconut.bool  #1022 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #1022 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #1022 (line in Coconut source)
        if not _coconut_match_check_25:  #1028 (line in Coconut source)
            if TYPE_CHECKING:  #1028 (line in Coconut source)
                _coconut_match_set_name_p = _coconut_sentinel  #1028 (line in Coconut source)
                _coconut_match_set_name_sep = _coconut_sentinel  #1028 (line in Coconut source)
                p = _coconut_sentinel  #1028 (line in Coconut source)
                sep = _coconut_sentinel  #1028 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("p" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("sep" in _coconut_match_kwargs)):  #1028 (line in Coconut source)
                _coconut_match_temp_133 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("p")  #1028 (line in Coconut source)
                _coconut_match_temp_134 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("sep")  #1028 (line in Coconut source)
                _coconut_match_set_name_p = _coconut_match_temp_133  #1028 (line in Coconut source)
                _coconut_match_set_name_sep = _coconut_match_temp_134  #1028 (line in Coconut source)
                if not _coconut_match_kwargs:  #1028 (line in Coconut source)
                    _coconut_match_check_25 = True  #1028 (line in Coconut source)
            if _coconut_match_check_25:  #1028 (line in Coconut source)
                p = _coconut_match_set_name_p  #1028 (line in Coconut source)
                sep = _coconut_match_set_name_sep  #1028 (line in Coconut source)

                return _coconut_tail_call_of(_made_of)((p, sep), _C.sepBy1(_parser(p), _parser(sep)))  #1028 (line in Coconut source)



        if _coconut_match_check_25 is False:  #1022 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def sepBy1[A]:', _coconut_match_args)  #1022 (line in Coconut source)




if TYPE_CHECKING:  #1031 (line in Coconut source)
    _coconut_typevar_A_27 = _coconut.typing.TypeVar("_coconut_typevar_A_27", infer_variance=True)  #1031 (line in Coconut source)
    @_coconut.typing.overload  #1031 (line in Coconut source)
    @_coconut_tco  #1031 (line in Coconut source)
    def endBy(p: Parsec[_coconut_typevar_A_27], sep: Parsec[T.Any]) -> Parsec[T.List[_coconut_typevar_A_27]]:  #1031 (line in Coconut source)
        """
    endBy :: Parsec e s a -> Parsec e s sep -> Parsec e s [a]
    """  #1031 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #1031 (line in Coconut source)
    @_coconut.typing.overload  #1031 (line in Coconut source)
    @_coconut_tco  #1031 (line in Coconut source)
    def endBy(p: T.Any, sep: T.Any) -> T.Any:  #1031 (line in Coconut source)
        """
    endBy :: Parsec e s a -> Parsec e s sep -> Parsec e s [a]
    """  #1031 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #1031 (line in Coconut source)
    @_coconut_tco  #1031 (line in Coconut source)
    def endBy(*_coconut_args: _coconut.typing.Any, **_coconut_kwargs: _coconut.typing.Any):  #1031 (line in Coconut source)
        """
    endBy :: Parsec e s a -> Parsec e s sep -> Parsec e s [a]
    """  #1031 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #1031 (line in Coconut source)
else:  #1031 (line in Coconut source)
    @_coconut_tco  #1031 (line in Coconut source)
    @_coconut_match_params('0 p, sep')  #1034 (line in Coconut source)
    def endBy(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #1031 (line in Coconut source)
        """
    endBy :: Parsec e s a -> Parsec e s sep -> Parsec e s [a]
    """  #1031 (line in Coconut source)

        _coconut_match_check_26 = False  # type: _coconut.bool  #1031 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #1031 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #1031 (line in Coconut source)
        if not _coconut_match_check_26:  #1037 (line in Coconut source)
            if TYPE_CHECKING:  #1037 (line in Coconut source)
                _coconut_match_set_name_p = _coconut_sentinel  #1037 (line in Coconut source)
                _coconut_match_set_name_sep = _coconut_sentinel  #1037 (line in Coconut source)
                p = _coconut_sentinel  #1037 (line in Coconut source)
                sep = _coconut_sentinel  #1037 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("p" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("sep" in _coconut_match_kwargs)):  #1037 (line in Coconut source)
                _coconut_match_temp_135 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("p")  #1037 (line in Coconut source)
                _coconut_match_temp_136 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("sep")  #1037 (line in Coconut source)
                _coconut_match_set_name_p = _coconut_match_temp_135  #1037 (line in Coconut source)
                _coconut_match_set_name_sep = _coconut_match_temp_136  #1037 (line in Coconut source)
                if not _coconut_match_kwargs:  #1037 (line in Coconut source)
                    _coconut_match_check_26 = True  #1037 (line in Coconut source)
            if _coconut_match_check_26:  #1037 (line in Coconut source)
                p = _coconut_match_set_name_p  #1037 (line in Coconut source)
                sep = _coconut_match_set_name_sep  #1037 (line in Coconut source)

                return _coconut_tail_call_of(_made_of)((p, sep), _C.endBy(_parser(p), _parser(sep)))  #1037 (line in Coconut source)



        if _coconut_match_check_26 is False:  #1031 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def endBy[A]:', _coconut_match_args)  #1031 (line in Coconut source)




if TYPE_CHECKING:  #1040 (line in Coconut source)
    _coconut_typevar_A_28 = _coconut.typing.TypeVar("_coconut_typevar_A_28", infer_variance=True)  #1040 (line in Coconut source)
    @_coconut.typing.overload  #1040 (line in Coconut source)
    @_coconut_tco  #1040 (line in Coconut source)
    def endBy1(p: Parsec[_coconut_typevar_A_28], sep: Parsec[T.Any]) -> Parsec[T.List[_coconut_typevar_A_28]]:  #1040 (line in Coconut source)
        """
    endBy1 :: Parsec e s a -> Parsec e s sep -> Parsec e s [a]
    """  #1040 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #1040 (line in Coconut source)
    @_coconut.typing.overload  #1040 (line in Coconut source)
    @_coconut_tco  #1040 (line in Coconut source)
    def endBy1(p: T.Any, sep: T.Any) -> T.Any:  #1040 (line in Coconut source)
        """
    endBy1 :: Parsec e s a -> Parsec e s sep -> Parsec e s [a]
    """  #1040 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #1040 (line in Coconut source)
    @_coconut_tco  #1040 (line in Coconut source)
    def endBy1(*_coconut_args: _coconut.typing.Any, **_coconut_kwargs: _coconut.typing.Any):  #1040 (line in Coconut source)
        """
    endBy1 :: Parsec e s a -> Parsec e s sep -> Parsec e s [a]
    """  #1040 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #1040 (line in Coconut source)
else:  #1040 (line in Coconut source)
    @_coconut_tco  #1040 (line in Coconut source)
    @_coconut_match_params('0 p, sep')  #1043 (line in Coconut source)
    def endBy1(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #1040 (line in Coconut source)
        """
    endBy1 :: Parsec e s a -> Parsec e s sep -> Parsec e s [a]
    """  #1040 (line in Coconut source)

        _coconut_match_check_27 = False  # type: _coconut.bool  #1040 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #1040 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #1040 (line in Coconut source)
        if not _coconut_match_check_27:  #1046 (line in Coconut source)
            if TYPE_CHECKING:  #1046 (line in Coconut source)
                _coconut_match_set_name_p = _coconut_sentinel  #1046 (line in Coconut source)
                _coconut_match_set_name_sep = _coconut_sentinel  #1046 (line in Coconut source)
                p = _coconut_sentinel  #1046 (line in Coconut source)
                sep = _coconut_sentinel  #1046 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("p" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("sep" in _coconut_match_kwargs)):  #1046 (line in Coconut source)
                _coconut_match_temp_137 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("p")  #1046 (line in Coconut source)
                _coconut_match_temp_138 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("sep")  #1046 (line in Coconut source)
                _coconut_match_set_name_p = _coconut_match_temp_137  #1046 (line in Coconut source)
                _coconut_match_set_name_sep = _coconut_match_temp_138  #1046 (line in Coconut source)
                if not _coconut_match_kwargs:  #1046 (line in Coconut source)
                    _coconut_match_check_27 = True  #1046 (line in Coconut source)
            if _coconut_match_check_27:  #1046 (line in Coconut source)
                p = _coconut_match_set_name_p  #1046 (line in Coconut source)
                sep = _coconut_match_set_name_sep  #1046 (line in Coconut source)

                return _coconut_tail_call_of(_made_of)((p, sep), _C.endBy1(_parser(p), _parser(sep)))  #1046 (line in Coconut source)



        if _coconut_match_check_27 is False:  #1040 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def endBy1[A]:', _coconut_match_args)  #1040 (line in Coconut source)




if TYPE_CHECKING:  #1049 (line in Coconut source)
    _coconut_typevar_A_29 = _coconut.typing.TypeVar("_coconut_typevar_A_29", infer_variance=True)  #1049 (line in Coconut source)
    @_coconut.typing.overload  #1049 (line in Coconut source)
    @_coconut_tco  #1049 (line in Coconut source)
    def sepEndBy(p: Parsec[_coconut_typevar_A_29], sep: Parsec[T.Any]) -> Parsec[T.List[_coconut_typevar_A_29]]:  #1049 (line in Coconut source)
        """
    sepEndBy :: Parsec e s a -> Parsec e s sep -> Parsec e s [a]
    -- separated by sep, optionally ending with it
    """  #1049 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #1049 (line in Coconut source)
    @_coconut.typing.overload  #1049 (line in Coconut source)
    @_coconut_tco  #1049 (line in Coconut source)
    def sepEndBy(p: T.Any, sep: T.Any) -> T.Any:  #1049 (line in Coconut source)
        """
    sepEndBy :: Parsec e s a -> Parsec e s sep -> Parsec e s [a]
    -- separated by sep, optionally ending with it
    """  #1049 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #1049 (line in Coconut source)
    @_coconut_tco  #1049 (line in Coconut source)
    def sepEndBy(*_coconut_args: _coconut.typing.Any, **_coconut_kwargs: _coconut.typing.Any):  #1049 (line in Coconut source)
        """
    sepEndBy :: Parsec e s a -> Parsec e s sep -> Parsec e s [a]
    -- separated by sep, optionally ending with it
    """  #1049 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #1049 (line in Coconut source)
else:  #1049 (line in Coconut source)
    @_coconut_tco  #1049 (line in Coconut source)
    @_coconut_match_params('0 p, sep')  #1053 (line in Coconut source)
    def sepEndBy(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #1049 (line in Coconut source)
        """
    sepEndBy :: Parsec e s a -> Parsec e s sep -> Parsec e s [a]
    -- separated by sep, optionally ending with it
    """  #1049 (line in Coconut source)

        _coconut_match_check_28 = False  # type: _coconut.bool  #1049 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #1049 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #1049 (line in Coconut source)
        if not _coconut_match_check_28:  #1056 (line in Coconut source)
            if TYPE_CHECKING:  #1056 (line in Coconut source)
                _coconut_match_set_name_p = _coconut_sentinel  #1056 (line in Coconut source)
                _coconut_match_set_name_sep = _coconut_sentinel  #1056 (line in Coconut source)
                p = _coconut_sentinel  #1056 (line in Coconut source)
                sep = _coconut_sentinel  #1056 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("p" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("sep" in _coconut_match_kwargs)):  #1056 (line in Coconut source)
                _coconut_match_temp_139 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("p")  #1056 (line in Coconut source)
                _coconut_match_temp_140 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("sep")  #1056 (line in Coconut source)
                _coconut_match_set_name_p = _coconut_match_temp_139  #1056 (line in Coconut source)
                _coconut_match_set_name_sep = _coconut_match_temp_140  #1056 (line in Coconut source)
                if not _coconut_match_kwargs:  #1056 (line in Coconut source)
                    _coconut_match_check_28 = True  #1056 (line in Coconut source)
            if _coconut_match_check_28:  #1056 (line in Coconut source)
                p = _coconut_match_set_name_p  #1056 (line in Coconut source)
                sep = _coconut_match_set_name_sep  #1056 (line in Coconut source)

                return _coconut_tail_call_of(_made_of)((p, sep), _C.sepEndBy(_parser(p), _parser(sep)))  #1056 (line in Coconut source)



        if _coconut_match_check_28 is False:  #1049 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def sepEndBy[A]:', _coconut_match_args)  #1049 (line in Coconut source)




if TYPE_CHECKING:  #1059 (line in Coconut source)
    _coconut_typevar_A_30 = _coconut.typing.TypeVar("_coconut_typevar_A_30", infer_variance=True)  #1059 (line in Coconut source)
    @_coconut.typing.overload  #1059 (line in Coconut source)
    @_coconut_tco  #1059 (line in Coconut source)
    def sepEndBy1(p: Parsec[_coconut_typevar_A_30], sep: Parsec[T.Any]) -> Parsec[T.List[_coconut_typevar_A_30]]:  #1059 (line in Coconut source)
        """
    sepEndBy1 :: Parsec e s a -> Parsec e s sep -> Parsec e s [a]
    """  #1059 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #1059 (line in Coconut source)
    @_coconut.typing.overload  #1059 (line in Coconut source)
    @_coconut_tco  #1059 (line in Coconut source)
    def sepEndBy1(p: T.Any, sep: T.Any) -> T.Any:  #1059 (line in Coconut source)
        """
    sepEndBy1 :: Parsec e s a -> Parsec e s sep -> Parsec e s [a]
    """  #1059 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #1059 (line in Coconut source)
    @_coconut_tco  #1059 (line in Coconut source)
    def sepEndBy1(*_coconut_args: _coconut.typing.Any, **_coconut_kwargs: _coconut.typing.Any):  #1059 (line in Coconut source)
        """
    sepEndBy1 :: Parsec e s a -> Parsec e s sep -> Parsec e s [a]
    """  #1059 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #1059 (line in Coconut source)
else:  #1059 (line in Coconut source)
    @_coconut_tco  #1059 (line in Coconut source)
    @_coconut_match_params('0 p, sep')  #1062 (line in Coconut source)
    def sepEndBy1(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #1059 (line in Coconut source)
        """
    sepEndBy1 :: Parsec e s a -> Parsec e s sep -> Parsec e s [a]
    """  #1059 (line in Coconut source)

        _coconut_match_check_29 = False  # type: _coconut.bool  #1059 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #1059 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #1059 (line in Coconut source)
        if not _coconut_match_check_29:  #1065 (line in Coconut source)
            if TYPE_CHECKING:  #1065 (line in Coconut source)
                _coconut_match_set_name_p = _coconut_sentinel  #1065 (line in Coconut source)
                _coconut_match_set_name_sep = _coconut_sentinel  #1065 (line in Coconut source)
                p = _coconut_sentinel  #1065 (line in Coconut source)
                sep = _coconut_sentinel  #1065 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("p" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("sep" in _coconut_match_kwargs)):  #1065 (line in Coconut source)
                _coconut_match_temp_141 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("p")  #1065 (line in Coconut source)
                _coconut_match_temp_142 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("sep")  #1065 (line in Coconut source)
                _coconut_match_set_name_p = _coconut_match_temp_141  #1065 (line in Coconut source)
                _coconut_match_set_name_sep = _coconut_match_temp_142  #1065 (line in Coconut source)
                if not _coconut_match_kwargs:  #1065 (line in Coconut source)
                    _coconut_match_check_29 = True  #1065 (line in Coconut source)
            if _coconut_match_check_29:  #1065 (line in Coconut source)
                p = _coconut_match_set_name_p  #1065 (line in Coconut source)
                sep = _coconut_match_set_name_sep  #1065 (line in Coconut source)

                return _coconut_tail_call_of(_made_of)((p, sep), _C.sepEndBy1(_parser(p), _parser(sep)))  #1065 (line in Coconut source)



        if _coconut_match_check_29 is False:  #1059 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def sepEndBy1[A]:', _coconut_match_args)  #1059 (line in Coconut source)




if TYPE_CHECKING:  #1068 (line in Coconut source)
    _coconut_typevar_A_31 = _coconut.typing.TypeVar("_coconut_typevar_A_31", infer_variance=True)  #1068 (line in Coconut source)
    @_coconut.typing.overload  #1068 (line in Coconut source)
    @_coconut_tco  #1068 (line in Coconut source)
    def manyTill(p: Parsec[_coconut_typevar_A_31], end: Parsec[T.Any]) -> Parsec[T.List[_coconut_typevar_A_31]]:  #1068 (line in Coconut source)
        """
    manyTill :: Parsec e s a -> Parsec e s end -> Parsec e s [a]
    -- p until end succeeds
    """  #1068 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #1068 (line in Coconut source)
    @_coconut.typing.overload  #1068 (line in Coconut source)
    @_coconut_tco  #1068 (line in Coconut source)
    def manyTill(p: T.Any, end: T.Any) -> T.Any:  #1068 (line in Coconut source)
        """
    manyTill :: Parsec e s a -> Parsec e s end -> Parsec e s [a]
    -- p until end succeeds
    """  #1068 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #1068 (line in Coconut source)
    @_coconut_tco  #1068 (line in Coconut source)
    def manyTill(*_coconut_args: _coconut.typing.Any, **_coconut_kwargs: _coconut.typing.Any):  #1068 (line in Coconut source)
        """
    manyTill :: Parsec e s a -> Parsec e s end -> Parsec e s [a]
    -- p until end succeeds
    """  #1068 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #1068 (line in Coconut source)
else:  #1068 (line in Coconut source)
    @_coconut_tco  #1068 (line in Coconut source)
    @_coconut_match_params('0 p, end')  #1072 (line in Coconut source)
    def manyTill(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #1068 (line in Coconut source)
        """
    manyTill :: Parsec e s a -> Parsec e s end -> Parsec e s [a]
    -- p until end succeeds
    """  #1068 (line in Coconut source)

        _coconut_match_check_30 = False  # type: _coconut.bool  #1068 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #1068 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #1068 (line in Coconut source)
        if not _coconut_match_check_30:  #1075 (line in Coconut source)
            if TYPE_CHECKING:  #1075 (line in Coconut source)
                _coconut_match_set_name_p = _coconut_sentinel  #1075 (line in Coconut source)
                _coconut_match_set_name_end = _coconut_sentinel  #1075 (line in Coconut source)
                p = _coconut_sentinel  #1075 (line in Coconut source)
                end = _coconut_sentinel  #1075 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("p" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("end" in _coconut_match_kwargs)):  #1075 (line in Coconut source)
                _coconut_match_temp_143 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("p")  #1075 (line in Coconut source)
                _coconut_match_temp_144 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("end")  #1075 (line in Coconut source)
                _coconut_match_set_name_p = _coconut_match_temp_143  #1075 (line in Coconut source)
                _coconut_match_set_name_end = _coconut_match_temp_144  #1075 (line in Coconut source)
                if not _coconut_match_kwargs:  #1075 (line in Coconut source)
                    _coconut_match_check_30 = True  #1075 (line in Coconut source)
            if _coconut_match_check_30:  #1075 (line in Coconut source)
                p = _coconut_match_set_name_p  #1075 (line in Coconut source)
                end = _coconut_match_set_name_end  #1075 (line in Coconut source)

                return _coconut_tail_call_of(_made_of)((p, end), _C.manyTill(_parser(p), _parser(end)))  #1075 (line in Coconut source)



        if _coconut_match_check_30 is False:  #1068 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def manyTill[A]:', _coconut_match_args)  #1068 (line in Coconut source)




if TYPE_CHECKING:  #1078 (line in Coconut source)
    _coconut_typevar_A_32 = _coconut.typing.TypeVar("_coconut_typevar_A_32", infer_variance=True)  #1078 (line in Coconut source)
    _coconut_typevar_B_6 = _coconut.typing.TypeVar("_coconut_typevar_B_6", infer_variance=True)  #1078 (line in Coconut source)
    @_coconut.typing.overload  #1078 (line in Coconut source)
    @_coconut_tco  #1078 (line in Coconut source)
    def manyTill_(p: Parsec[_coconut_typevar_A_32], end: Parsec[_coconut_typevar_B_6]) -> Parsec[(_coconut.typing.Tuple[T.List[_coconut_typevar_A_32], _coconut_typevar_B_6])]:  #1078 (line in Coconut source)
        """
    manyTill_ :: Parsec e s a -> Parsec e s end -> Parsec e s ([a], end)
    """  #1078 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #1078 (line in Coconut source)
    @_coconut.typing.overload  #1078 (line in Coconut source)
    @_coconut_tco  #1078 (line in Coconut source)
    def manyTill_(p: T.Any, end: T.Any) -> T.Any:  #1078 (line in Coconut source)
        """
    manyTill_ :: Parsec e s a -> Parsec e s end -> Parsec e s ([a], end)
    """  #1078 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #1078 (line in Coconut source)
    @_coconut_tco  #1078 (line in Coconut source)
    def manyTill_(*_coconut_args: _coconut.typing.Any, **_coconut_kwargs: _coconut.typing.Any):  #1078 (line in Coconut source)
        """
    manyTill_ :: Parsec e s a -> Parsec e s end -> Parsec e s ([a], end)
    """  #1078 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #1078 (line in Coconut source)
else:  #1078 (line in Coconut source)
    @_coconut_tco  #1078 (line in Coconut source)
    @_coconut_match_params('0 p, end')  #1081 (line in Coconut source)
    def manyTill_(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #1078 (line in Coconut source)
        """
    manyTill_ :: Parsec e s a -> Parsec e s end -> Parsec e s ([a], end)
    """  #1078 (line in Coconut source)

        _coconut_match_check_31 = False  # type: _coconut.bool  #1078 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #1078 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #1078 (line in Coconut source)
        if not _coconut_match_check_31:  #1084 (line in Coconut source)
            if TYPE_CHECKING:  #1084 (line in Coconut source)
                _coconut_match_set_name_p = _coconut_sentinel  #1084 (line in Coconut source)
                _coconut_match_set_name_end = _coconut_sentinel  #1084 (line in Coconut source)
                p = _coconut_sentinel  #1084 (line in Coconut source)
                end = _coconut_sentinel  #1084 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("p" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("end" in _coconut_match_kwargs)):  #1084 (line in Coconut source)
                _coconut_match_temp_145 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("p")  #1084 (line in Coconut source)
                _coconut_match_temp_146 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("end")  #1084 (line in Coconut source)
                _coconut_match_set_name_p = _coconut_match_temp_145  #1084 (line in Coconut source)
                _coconut_match_set_name_end = _coconut_match_temp_146  #1084 (line in Coconut source)
                if not _coconut_match_kwargs:  #1084 (line in Coconut source)
                    _coconut_match_check_31 = True  #1084 (line in Coconut source)
            if _coconut_match_check_31:  #1084 (line in Coconut source)
                p = _coconut_match_set_name_p  #1084 (line in Coconut source)
                end = _coconut_match_set_name_end  #1084 (line in Coconut source)

                return _coconut_tail_call_of(_made_of)((p, end), _C.manyTill_(_parser(p), _parser(end)))  #1084 (line in Coconut source)



        if _coconut_match_check_31 is False:  #1078 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def manyTill_[A, B]:', _coconut_match_args)  #1078 (line in Coconut source)




if TYPE_CHECKING:  #1087 (line in Coconut source)
    _coconut_typevar_A_33 = _coconut.typing.TypeVar("_coconut_typevar_A_33", infer_variance=True)  #1087 (line in Coconut source)
    @_coconut.typing.overload  #1087 (line in Coconut source)
    @_coconut_tco  #1087 (line in Coconut source)
    def someTill(p: Parsec[_coconut_typevar_A_33], end: Parsec[T.Any]) -> Parsec[T.List[_coconut_typevar_A_33]]:  #1087 (line in Coconut source)
        """
    someTill :: Parsec e s a -> Parsec e s end -> Parsec e s [a]
    """  #1087 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #1087 (line in Coconut source)
    @_coconut.typing.overload  #1087 (line in Coconut source)
    @_coconut_tco  #1087 (line in Coconut source)
    def someTill(p: T.Any, end: T.Any) -> T.Any:  #1087 (line in Coconut source)
        """
    someTill :: Parsec e s a -> Parsec e s end -> Parsec e s [a]
    """  #1087 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #1087 (line in Coconut source)
    @_coconut_tco  #1087 (line in Coconut source)
    def someTill(*_coconut_args: _coconut.typing.Any, **_coconut_kwargs: _coconut.typing.Any):  #1087 (line in Coconut source)
        """
    someTill :: Parsec e s a -> Parsec e s end -> Parsec e s [a]
    """  #1087 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #1087 (line in Coconut source)
else:  #1087 (line in Coconut source)
    @_coconut_tco  #1087 (line in Coconut source)
    @_coconut_match_params('0 p, end')  #1090 (line in Coconut source)
    def someTill(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #1087 (line in Coconut source)
        """
    someTill :: Parsec e s a -> Parsec e s end -> Parsec e s [a]
    """  #1087 (line in Coconut source)

        _coconut_match_check_32 = False  # type: _coconut.bool  #1087 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #1087 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #1087 (line in Coconut source)
        if not _coconut_match_check_32:  #1093 (line in Coconut source)
            if TYPE_CHECKING:  #1093 (line in Coconut source)
                _coconut_match_set_name_p = _coconut_sentinel  #1093 (line in Coconut source)
                _coconut_match_set_name_end = _coconut_sentinel  #1093 (line in Coconut source)
                p = _coconut_sentinel  #1093 (line in Coconut source)
                end = _coconut_sentinel  #1093 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("p" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("end" in _coconut_match_kwargs)):  #1093 (line in Coconut source)
                _coconut_match_temp_147 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("p")  #1093 (line in Coconut source)
                _coconut_match_temp_148 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("end")  #1093 (line in Coconut source)
                _coconut_match_set_name_p = _coconut_match_temp_147  #1093 (line in Coconut source)
                _coconut_match_set_name_end = _coconut_match_temp_148  #1093 (line in Coconut source)
                if not _coconut_match_kwargs:  #1093 (line in Coconut source)
                    _coconut_match_check_32 = True  #1093 (line in Coconut source)
            if _coconut_match_check_32:  #1093 (line in Coconut source)
                p = _coconut_match_set_name_p  #1093 (line in Coconut source)
                end = _coconut_match_set_name_end  #1093 (line in Coconut source)

                return _coconut_tail_call_of(_made_of)((p, end), _C.someTill(_parser(p), _parser(end)))  #1093 (line in Coconut source)



        if _coconut_match_check_32 is False:  #1087 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def someTill[A]:', _coconut_match_args)  #1087 (line in Coconut source)




if TYPE_CHECKING:  #1096 (line in Coconut source)
    _coconut_typevar_A_34 = _coconut.typing.TypeVar("_coconut_typevar_A_34", infer_variance=True)  #1096 (line in Coconut source)
    _coconut_typevar_B_7 = _coconut.typing.TypeVar("_coconut_typevar_B_7", infer_variance=True)  #1096 (line in Coconut source)
    @_coconut.typing.overload  #1096 (line in Coconut source)
    @_coconut_tco  #1096 (line in Coconut source)
    def someTill_(p: Parsec[_coconut_typevar_A_34], end: Parsec[_coconut_typevar_B_7]) -> Parsec[(_coconut.typing.Tuple[T.List[_coconut_typevar_A_34], _coconut_typevar_B_7])]:  #1096 (line in Coconut source)
        """
    someTill_ :: Parsec e s a -> Parsec e s end -> Parsec e s ([a], end)
    """  #1096 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #1096 (line in Coconut source)
    @_coconut.typing.overload  #1096 (line in Coconut source)
    @_coconut_tco  #1096 (line in Coconut source)
    def someTill_(p: T.Any, end: T.Any) -> T.Any:  #1096 (line in Coconut source)
        """
    someTill_ :: Parsec e s a -> Parsec e s end -> Parsec e s ([a], end)
    """  #1096 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #1096 (line in Coconut source)
    @_coconut_tco  #1096 (line in Coconut source)
    def someTill_(*_coconut_args: _coconut.typing.Any, **_coconut_kwargs: _coconut.typing.Any):  #1096 (line in Coconut source)
        """
    someTill_ :: Parsec e s a -> Parsec e s end -> Parsec e s ([a], end)
    """  #1096 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #1096 (line in Coconut source)
else:  #1096 (line in Coconut source)
    @_coconut_tco  #1096 (line in Coconut source)
    @_coconut_match_params('0 p, end')  #1099 (line in Coconut source)
    def someTill_(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #1096 (line in Coconut source)
        """
    someTill_ :: Parsec e s a -> Parsec e s end -> Parsec e s ([a], end)
    """  #1096 (line in Coconut source)

        _coconut_match_check_33 = False  # type: _coconut.bool  #1096 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #1096 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #1096 (line in Coconut source)
        if not _coconut_match_check_33:  #1102 (line in Coconut source)
            if TYPE_CHECKING:  #1102 (line in Coconut source)
                _coconut_match_set_name_p = _coconut_sentinel  #1102 (line in Coconut source)
                _coconut_match_set_name_end = _coconut_sentinel  #1102 (line in Coconut source)
                p = _coconut_sentinel  #1102 (line in Coconut source)
                end = _coconut_sentinel  #1102 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("p" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("end" in _coconut_match_kwargs)):  #1102 (line in Coconut source)
                _coconut_match_temp_149 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("p")  #1102 (line in Coconut source)
                _coconut_match_temp_150 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("end")  #1102 (line in Coconut source)
                _coconut_match_set_name_p = _coconut_match_temp_149  #1102 (line in Coconut source)
                _coconut_match_set_name_end = _coconut_match_temp_150  #1102 (line in Coconut source)
                if not _coconut_match_kwargs:  #1102 (line in Coconut source)
                    _coconut_match_check_33 = True  #1102 (line in Coconut source)
            if _coconut_match_check_33:  #1102 (line in Coconut source)
                p = _coconut_match_set_name_p  #1102 (line in Coconut source)
                end = _coconut_match_set_name_end  #1102 (line in Coconut source)

                return _coconut_tail_call_of(_made_of)((p, end), _C.someTill_(_parser(p), _parser(end)))  #1102 (line in Coconut source)



        if _coconut_match_check_33 is False:  #1096 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def someTill_[A, B]:', _coconut_match_args)  #1096 (line in Coconut source)




if TYPE_CHECKING:  #1105 (line in Coconut source)
    @_coconut.typing.overload  #1105 (line in Coconut source)
    @_coconut_tco  #1105 (line in Coconut source)
    def skipMany(p: Parsec[T.Any]) -> Parsec[Unit]:  #1105 (line in Coconut source)
        """
    skipMany :: Parsec e s a -> Parsec e s ()
    """  #1105 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #1105 (line in Coconut source)
    @_coconut.typing.overload  #1105 (line in Coconut source)
    @_coconut_tco  #1105 (line in Coconut source)
    def skipMany(p: T.Any) -> T.Any:  #1105 (line in Coconut source)
        """
    skipMany :: Parsec e s a -> Parsec e s ()
    """  #1105 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #1105 (line in Coconut source)
    @_coconut_tco  #1105 (line in Coconut source)
    def skipMany(*_coconut_args: _coconut.typing.Any, **_coconut_kwargs: _coconut.typing.Any):  #1105 (line in Coconut source)
        """
    skipMany :: Parsec e s a -> Parsec e s ()
    """  #1105 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #1105 (line in Coconut source)
else:  #1105 (line in Coconut source)
    @_coconut_tco  #1105 (line in Coconut source)
    @_coconut_match_params('0 p')  #1108 (line in Coconut source)
    def skipMany(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #1105 (line in Coconut source)
        """
    skipMany :: Parsec e s a -> Parsec e s ()
    """  #1105 (line in Coconut source)

        _coconut_match_check_34 = False  # type: _coconut.bool  #1105 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #1105 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #1105 (line in Coconut source)
        if not _coconut_match_check_34:  #1111 (line in Coconut source)
            if TYPE_CHECKING:  #1111 (line in Coconut source)
                _coconut_match_set_name_p = _coconut_sentinel  #1111 (line in Coconut source)
                p = _coconut_sentinel  #1111 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("p" in _coconut_match_kwargs)):  #1111 (line in Coconut source)
                _coconut_match_temp_151 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("p")  #1111 (line in Coconut source)
                _coconut_match_set_name_p = _coconut_match_temp_151  #1111 (line in Coconut source)
                if not _coconut_match_kwargs:  #1111 (line in Coconut source)
                    _coconut_match_check_34 = True  #1111 (line in Coconut source)
            if _coconut_match_check_34:  #1111 (line in Coconut source)
                p = _coconut_match_set_name_p  #1111 (line in Coconut source)

                return _coconut_tail_call_of(_made_of)((p,), _C.skipMany(_parser(p)))  #1111 (line in Coconut source)



        if _coconut_match_check_34 is False:  #1105 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def skipMany:', _coconut_match_args)  #1105 (line in Coconut source)




if TYPE_CHECKING:  #1114 (line in Coconut source)
    @_coconut.typing.overload  #1114 (line in Coconut source)
    @_coconut_tco  #1114 (line in Coconut source)
    def skipSome(p: Parsec[T.Any]) -> Parsec[Unit]:  #1114 (line in Coconut source)
        """
    skipSome :: Parsec e s a -> Parsec e s ()
    """  #1114 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #1114 (line in Coconut source)
    @_coconut.typing.overload  #1114 (line in Coconut source)
    @_coconut_tco  #1114 (line in Coconut source)
    def skipSome(p: T.Any) -> T.Any:  #1114 (line in Coconut source)
        """
    skipSome :: Parsec e s a -> Parsec e s ()
    """  #1114 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #1114 (line in Coconut source)
    @_coconut_tco  #1114 (line in Coconut source)
    def skipSome(*_coconut_args: _coconut.typing.Any, **_coconut_kwargs: _coconut.typing.Any):  #1114 (line in Coconut source)
        """
    skipSome :: Parsec e s a -> Parsec e s ()
    """  #1114 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #1114 (line in Coconut source)
else:  #1114 (line in Coconut source)
    @_coconut_tco  #1114 (line in Coconut source)
    @_coconut_match_params('0 p')  #1117 (line in Coconut source)
    def skipSome(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #1114 (line in Coconut source)
        """
    skipSome :: Parsec e s a -> Parsec e s ()
    """  #1114 (line in Coconut source)

        _coconut_match_check_35 = False  # type: _coconut.bool  #1114 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #1114 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #1114 (line in Coconut source)
        if not _coconut_match_check_35:  #1120 (line in Coconut source)
            if TYPE_CHECKING:  #1120 (line in Coconut source)
                _coconut_match_set_name_p = _coconut_sentinel  #1120 (line in Coconut source)
                p = _coconut_sentinel  #1120 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("p" in _coconut_match_kwargs)):  #1120 (line in Coconut source)
                _coconut_match_temp_152 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("p")  #1120 (line in Coconut source)
                _coconut_match_set_name_p = _coconut_match_temp_152  #1120 (line in Coconut source)
                if not _coconut_match_kwargs:  #1120 (line in Coconut source)
                    _coconut_match_check_35 = True  #1120 (line in Coconut source)
            if _coconut_match_check_35:  #1120 (line in Coconut source)
                p = _coconut_match_set_name_p  #1120 (line in Coconut source)

                return _coconut_tail_call_of(_made_of)((p,), _C.skipSome(_parser(p)))  #1120 (line in Coconut source)



        if _coconut_match_check_35 is False:  #1114 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def skipSome:', _coconut_match_args)  #1114 (line in Coconut source)




if TYPE_CHECKING:  #1123 (line in Coconut source)
    @_coconut.typing.overload  #1123 (line in Coconut source)
    @_coconut_tco  #1123 (line in Coconut source)
    def skipCount(n: int, p: Parsec[T.Any]) -> Parsec[Unit]:  #1123 (line in Coconut source)
        """
    skipCount :: Int -> Parsec e s a -> Parsec e s ()
    """  #1123 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #1123 (line in Coconut source)
    @_coconut.typing.overload  #1123 (line in Coconut source)
    @_coconut_tco  #1123 (line in Coconut source)
    def skipCount(n: int, p: T.Any) -> T.Any:  #1123 (line in Coconut source)
        """
    skipCount :: Int -> Parsec e s a -> Parsec e s ()
    """  #1123 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #1123 (line in Coconut source)
    @_coconut_tco  #1123 (line in Coconut source)
    def skipCount(*_coconut_args: _coconut.typing.Any, **_coconut_kwargs: _coconut.typing.Any):  #1123 (line in Coconut source)
        """
    skipCount :: Int -> Parsec e s a -> Parsec e s ()
    """  #1123 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #1123 (line in Coconut source)
else:  #1123 (line in Coconut source)
    @_coconut_tco  #1123 (line in Coconut source)
    @_coconut_match_params('0 n, p')  #1126 (line in Coconut source)
    def skipCount(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #1123 (line in Coconut source)
        """
    skipCount :: Int -> Parsec e s a -> Parsec e s ()
    """  #1123 (line in Coconut source)

        _coconut_match_check_36 = False  # type: _coconut.bool  #1123 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #1123 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #1123 (line in Coconut source)
        if not _coconut_match_check_36:  #1129 (line in Coconut source)
            if TYPE_CHECKING:  #1129 (line in Coconut source)
                _coconut_match_set_name_n = _coconut_sentinel  #1129 (line in Coconut source)
                _coconut_match_set_name_p = _coconut_sentinel  #1129 (line in Coconut source)
                n = _coconut_sentinel  #1129 (line in Coconut source)
                p = _coconut_sentinel  #1129 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("n" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("p" in _coconut_match_kwargs)):  #1129 (line in Coconut source)
                _coconut_match_temp_153 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("n")  #1129 (line in Coconut source)
                _coconut_match_temp_154 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("p")  #1129 (line in Coconut source)
                _coconut_match_set_name_n = _coconut_match_temp_153  #1129 (line in Coconut source)
                _coconut_match_set_name_p = _coconut_match_temp_154  #1129 (line in Coconut source)
                if not _coconut_match_kwargs:  #1129 (line in Coconut source)
                    _coconut_match_check_36 = True  #1129 (line in Coconut source)
            if _coconut_match_check_36:  #1129 (line in Coconut source)
                n = _coconut_match_set_name_n  #1129 (line in Coconut source)
                p = _coconut_match_set_name_p  #1129 (line in Coconut source)

                return _coconut_tail_call_of(_made_of)((p,), _C.skipCount(n, _parser(p)))  #1129 (line in Coconut source)



        if _coconut_match_check_36 is False:  #1123 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def skipCount:', _coconut_match_args)  #1123 (line in Coconut source)




if TYPE_CHECKING:  #1132 (line in Coconut source)
    _coconut_typevar_B_8 = _coconut.typing.TypeVar("_coconut_typevar_B_8", infer_variance=True)  #1132 (line in Coconut source)
    @_coconut.typing.overload  #1132 (line in Coconut source)
    @_coconut_tco  #1132 (line in Coconut source)
    def skipManyTill(p: Parsec[T.Any], end: Parsec[_coconut_typevar_B_8]) -> Parsec[_coconut_typevar_B_8]:  #1132 (line in Coconut source)
        """
    skipManyTill :: Parsec e s a -> Parsec e s end -> Parsec e s end
    -- p until end succeeds, giving end's result
    """  #1132 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #1132 (line in Coconut source)
    @_coconut.typing.overload  #1132 (line in Coconut source)
    @_coconut_tco  #1132 (line in Coconut source)
    def skipManyTill(p: T.Any, end: T.Any) -> T.Any:  #1132 (line in Coconut source)
        """
    skipManyTill :: Parsec e s a -> Parsec e s end -> Parsec e s end
    -- p until end succeeds, giving end's result
    """  #1132 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #1132 (line in Coconut source)
    @_coconut_tco  #1132 (line in Coconut source)
    def skipManyTill(*_coconut_args: _coconut.typing.Any, **_coconut_kwargs: _coconut.typing.Any):  #1132 (line in Coconut source)
        """
    skipManyTill :: Parsec e s a -> Parsec e s end -> Parsec e s end
    -- p until end succeeds, giving end's result
    """  #1132 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #1132 (line in Coconut source)
else:  #1132 (line in Coconut source)
    @_coconut_tco  #1132 (line in Coconut source)
    @_coconut_match_params('0 p, end')  #1136 (line in Coconut source)
    def skipManyTill(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #1132 (line in Coconut source)
        """
    skipManyTill :: Parsec e s a -> Parsec e s end -> Parsec e s end
    -- p until end succeeds, giving end's result
    """  #1132 (line in Coconut source)

        _coconut_match_check_37 = False  # type: _coconut.bool  #1132 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #1132 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #1132 (line in Coconut source)
        if not _coconut_match_check_37:  #1139 (line in Coconut source)
            if TYPE_CHECKING:  #1139 (line in Coconut source)
                _coconut_match_set_name_p = _coconut_sentinel  #1139 (line in Coconut source)
                _coconut_match_set_name_end = _coconut_sentinel  #1139 (line in Coconut source)
                p = _coconut_sentinel  #1139 (line in Coconut source)
                end = _coconut_sentinel  #1139 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("p" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("end" in _coconut_match_kwargs)):  #1139 (line in Coconut source)
                _coconut_match_temp_155 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("p")  #1139 (line in Coconut source)
                _coconut_match_temp_156 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("end")  #1139 (line in Coconut source)
                _coconut_match_set_name_p = _coconut_match_temp_155  #1139 (line in Coconut source)
                _coconut_match_set_name_end = _coconut_match_temp_156  #1139 (line in Coconut source)
                if not _coconut_match_kwargs:  #1139 (line in Coconut source)
                    _coconut_match_check_37 = True  #1139 (line in Coconut source)
            if _coconut_match_check_37:  #1139 (line in Coconut source)
                p = _coconut_match_set_name_p  #1139 (line in Coconut source)
                end = _coconut_match_set_name_end  #1139 (line in Coconut source)

                return _coconut_tail_call_of(_made_of)((p, end), _C.skipManyTill(_parser(p), _parser(end)))  #1139 (line in Coconut source)



        if _coconut_match_check_37 is False:  #1132 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def skipManyTill[B]:', _coconut_match_args)  #1132 (line in Coconut source)




if TYPE_CHECKING:  #1142 (line in Coconut source)
    _coconut_typevar_B_9 = _coconut.typing.TypeVar("_coconut_typevar_B_9", infer_variance=True)  #1142 (line in Coconut source)
    @_coconut.typing.overload  #1142 (line in Coconut source)
    @_coconut_tco  #1142 (line in Coconut source)
    def skipSomeTill(p: Parsec[T.Any], end: Parsec[_coconut_typevar_B_9]) -> Parsec[_coconut_typevar_B_9]:  #1142 (line in Coconut source)
        """
    skipSomeTill :: Parsec e s a -> Parsec e s end -> Parsec e s end
    """  #1142 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #1142 (line in Coconut source)
    @_coconut.typing.overload  #1142 (line in Coconut source)
    @_coconut_tco  #1142 (line in Coconut source)
    def skipSomeTill(p: T.Any, end: T.Any) -> T.Any:  #1142 (line in Coconut source)
        """
    skipSomeTill :: Parsec e s a -> Parsec e s end -> Parsec e s end
    """  #1142 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #1142 (line in Coconut source)
    @_coconut_tco  #1142 (line in Coconut source)
    def skipSomeTill(*_coconut_args: _coconut.typing.Any, **_coconut_kwargs: _coconut.typing.Any):  #1142 (line in Coconut source)
        """
    skipSomeTill :: Parsec e s a -> Parsec e s end -> Parsec e s end
    """  #1142 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #1142 (line in Coconut source)
else:  #1142 (line in Coconut source)
    @_coconut_tco  #1142 (line in Coconut source)
    @_coconut_match_params('0 p, end')  #1145 (line in Coconut source)
    def skipSomeTill(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #1142 (line in Coconut source)
        """
    skipSomeTill :: Parsec e s a -> Parsec e s end -> Parsec e s end
    """  #1142 (line in Coconut source)

        _coconut_match_check_38 = False  # type: _coconut.bool  #1142 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #1142 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #1142 (line in Coconut source)
        if not _coconut_match_check_38:  #1148 (line in Coconut source)
            if TYPE_CHECKING:  #1148 (line in Coconut source)
                _coconut_match_set_name_p = _coconut_sentinel  #1148 (line in Coconut source)
                _coconut_match_set_name_end = _coconut_sentinel  #1148 (line in Coconut source)
                p = _coconut_sentinel  #1148 (line in Coconut source)
                end = _coconut_sentinel  #1148 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("p" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("end" in _coconut_match_kwargs)):  #1148 (line in Coconut source)
                _coconut_match_temp_157 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("p")  #1148 (line in Coconut source)
                _coconut_match_temp_158 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("end")  #1148 (line in Coconut source)
                _coconut_match_set_name_p = _coconut_match_temp_157  #1148 (line in Coconut source)
                _coconut_match_set_name_end = _coconut_match_temp_158  #1148 (line in Coconut source)
                if not _coconut_match_kwargs:  #1148 (line in Coconut source)
                    _coconut_match_check_38 = True  #1148 (line in Coconut source)
            if _coconut_match_check_38:  #1148 (line in Coconut source)
                p = _coconut_match_set_name_p  #1148 (line in Coconut source)
                end = _coconut_match_set_name_end  #1148 (line in Coconut source)

                return _coconut_tail_call_of(_made_of)((p, end), _C.skipSomeTill(_parser(p), _parser(end)))  #1148 (line in Coconut source)



        if _coconut_match_check_38 is False:  #1142 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def skipSomeTill[B]:', _coconut_match_args)  #1142 (line in Coconut source)




__all__ = [  #1151 (line in Coconut source)
    "tokens",  #1152 (line in Coconut source)
    "Parsec",  #1153 (line in Coconut source)
    "asParsec",  #1154 (line in Coconut source)
    "lazy",  #1155 (line in Coconut source)
    "runParser",  #1156 (line in Coconut source)
    "parse",  #1157 (line in Coconut source)
    "runParser_",  #1158 (line in Coconut source)
    "parseMaybe",  #1159 (line in Coconut source)
    "parseTest",  #1160 (line in Coconut source)
    "parseError",  #1161 (line in Coconut source)
    "failure",  #1162 (line in Coconut source)
    "fancyFailure",  #1163 (line in Coconut source)
    "unexpected",  #1164 (line in Coconut source)
    "customFailure",  #1165 (line in Coconut source)
    "region",  #1166 (line in Coconut source)
    "registerParseError",  #1167 (line in Coconut source)
    "registerFailure",  #1168 (line in Coconut source)
    "registerFancyFailure",  #1169 (line in Coconut source)
    "label",  #1170 (line in Coconut source)
    "hidden",  #1171 (line in Coconut source)
    "try_",  #1172 (line in Coconut source)
    "lookAhead",  #1173 (line in Coconut source)
    "notFollowedBy",  #1174 (line in Coconut source)
    "withRecovery",  #1175 (line in Coconut source)
    "observing",  #1176 (line in Coconut source)
    "eof",  #1177 (line in Coconut source)
    "token",  #1178 (line in Coconut source)
    "satisfy",  #1179 (line in Coconut source)
    "single",  #1180 (line in Coconut source)
    "anySingle",  #1181 (line in Coconut source)
    "anySingleBut",  #1182 (line in Coconut source)
    "oneOf",  #1183 (line in Coconut source)
    "noneOf",  #1184 (line in Coconut source)
    "chunk",  #1185 (line in Coconut source)
    "takeWhileP",  #1186 (line in Coconut source)
    "takeWhile1P",  #1187 (line in Coconut source)
    "takeP",  #1188 (line in Coconut source)
    "takeRest",  #1189 (line in Coconut source)
    "atEnd",  #1190 (line in Coconut source)
    "getParserState",  #1191 (line in Coconut source)
    "getInput",  #1192 (line in Coconut source)
    "getOffset",  #1193 (line in Coconut source)
    "getSourcePos",  #1194 (line in Coconut source)
    "updateParserState",  #1195 (line in Coconut source)
    "setParserState",  #1196 (line in Coconut source)
    "setInput",  #1197 (line in Coconut source)
    "setOffset",  #1198 (line in Coconut source)
    "match_",  #1199 (line in Coconut source)
    "many",  #1200 (line in Coconut source)
    "some",  #1201 (line in Coconut source)
    "optional",  #1202 (line in Coconut source)
    "option",  #1203 (line in Coconut source)
    "choice",  #1204 (line in Coconut source)
    "between",  #1205 (line in Coconut source)
    "eitherP",  #1206 (line in Coconut source)
    "count",  #1207 (line in Coconut source)
    "count_",  #1208 (line in Coconut source)
    "sepBy",  #1209 (line in Coconut source)
    "sepBy1",  #1210 (line in Coconut source)
    "endBy",  #1211 (line in Coconut source)
    "endBy1",  #1212 (line in Coconut source)
    "sepEndBy",  #1213 (line in Coconut source)
    "sepEndBy1",  #1214 (line in Coconut source)
    "manyTill",  #1215 (line in Coconut source)
    "manyTill_",  #1216 (line in Coconut source)
    "someTill",  #1217 (line in Coconut source)
    "someTill_",  #1218 (line in Coconut source)
    "skipMany",  #1219 (line in Coconut source)
    "skipSome",  #1220 (line in Coconut source)
    "skipCount",  #1221 (line in Coconut source)
    "skipManyTill",  #1222 (line in Coconut source)
    "skipSomeTill", "_coconut_op_U3c_U3f_U3e"]  #1223 (line in Coconut source)

__all__.extend(_Pos.__all__)  # NOQA (re-exported; pyright reads this form)  #1227 (line in Coconut source)
__all__.extend(_State_.__all__)  # NOQA  #1228 (line in Coconut source)
__all__.extend(_Stream.__all__)  # NOQA  #1229 (line in Coconut source)
__all__.extend(_Error_.__all__)  # NOQA  #1230 (line in Coconut source)
