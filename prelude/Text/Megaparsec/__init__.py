#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x5c928fc1

# Compiled with Coconut version 3.4.0-post_dev35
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
_coconut_header_info = ('3.4.0-post_dev35', '39', True)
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
from __coconut__ import _coconut_tail_call_of, _coconut_tco, _coconut_async_yield_from, _coconut_async_gen_return, _coconut_returning_async_gen, _namedtuple_of, _coconut, _coconut_Expected, _coconut_MatchError, _coconut_SupportsAdd, _coconut_SupportsMinus, _coconut_SupportsMul, _coconut_SupportsPow, _coconut_SupportsTruediv, _coconut_SupportsFloordiv, _coconut_SupportsMod, _coconut_SupportsAnd, _coconut_SupportsXor, _coconut_SupportsOr, _coconut_SupportsLshift, _coconut_SupportsRshift, _coconut_SupportsMatmul, _coconut_SupportsInv, _coconut_SupportsLt, _coconut_SupportsLe, _coconut_SupportsGt, _coconut_SupportsGe, _coconut_iter_getitem, _coconut_base_compose, _coconut_forward_compose, _coconut_back_compose, _coconut_forward_star_compose, _coconut_back_star_compose, _coconut_forward_dubstar_compose, _coconut_back_dubstar_compose, _coconut_pipe, _coconut_star_pipe, _coconut_dubstar_pipe, _coconut_back_pipe, _coconut_back_star_pipe, _coconut_back_dubstar_pipe, _coconut_none_pipe, _coconut_none_star_pipe, _coconut_none_dubstar_pipe, _coconut_bool_and, _coconut_bool_or, _coconut_none_coalesce, _coconut_minus, _coconut_map, _coconut_partial, _coconut_lambda_partial, _coconut_builtin_partial, _coconut_left_section, _coconut_complex_partial, _coconut_get_function_match_error, _coconut_pattern_calls, _coconut_base_pattern_func, _coconut_addpattern, _coconut_sentinel, _coconut_assert, _coconut_raise, _coconut_mark_as_match, _coconut_mark_new_as_match, _coconut_match_params, _coconut_new_match_params, _coconut_gen_return, _coconut_returning_gen, _coconut_reiterable, _coconut_self_match_types, _coconut_self_match, _coconut_caught, _coconut_except_if, _coconut_is_data_type, _coconut_match_fields, _coconut_match_data_fields, _coconut_matched_fields, _coconut_tuple_getitem, _coconut_tuple_len, _coconut_all_fields, _coconut_dict_merge, _coconut_exec, _coconut_comma_op, _coconut_chain_op, _coconut_data_reduce, _coconut_arr_concat_op, _coconut_mk_anon_namedtuple, _coconut_mk_dict, _coconut_matmul, _coconut_py_str, _coconut_flatten, _coconut_multiset, _coconut_frozendict, _coconut_back_none_pipe, _coconut_back_none_star_pipe, _coconut_back_none_dubstar_pipe, _coconut_forward_none_compose, _coconut_back_none_compose, _coconut_forward_none_star_compose, _coconut_back_none_star_compose, _coconut_forward_none_dubstar_compose, _coconut_back_none_dubstar_compose, _coconut_call_or_coefficient, _coconut_in, _coconut_not_in, _coconut_attritemgetter, _coconut_if_op, _coconut_CoconutWarning, _coconut_lazy_module, _coconut_lazy_get, _coconut_type, _coconut_assert_msg, _coconut_eager_thunk, _coconut_update, _coconut_updater, _coconut_update_target, _coconut_match_signature, _coconut_implicit_lambda, _coconut_lazy_annotate_def, _coconut_lazy_annotate_namespace, _coconut_type_alias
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

from prelude.base.classes import fmap  #61 (line in Coconut source)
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
    _Hints = _coconut.TypeAliasType("_Hints", 'T.FrozenSet[ErrorItem]')  # type: _coconut.typing.TypeAlias  #91 (line in Coconut source)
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
_coconut_typevar_B_0 = _coconut.typing.TypeVar("_coconut_typevar_B_0", infer_variance=True)  #135 (line in Coconut source)
_coconut_typevar_B_1 = _coconut.typing.TypeVar("_coconut_typevar_B_1", infer_variance=True)  #142 (line in Coconut source)
_coconut_typevar_B_2 = _coconut.typing.TypeVar("_coconut_typevar_B_2", infer_variance=True)  #145 (line in Coconut source)
if TYPE_CHECKING: _coconut_union_type_Parsec: 'Parsec[_coconut.typing.Any]'  #104 (line in Coconut source)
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
        _coconut_union_variants = ('_Prim', '_Pure', '_Lazy', '_Map', '_Bind', '_Alt', '_Many', '_Try', '_Label', '_LookAhead', '_NotFollowedBy', '_Recover', '_Observe', '_Watch')  #104 (line in Coconut source)

    @staticmethod  #126 (line in Coconut source)
    def __pure__(x: T.Any) -> Parsec:  #127 (line in Coconut source)
        return _Pure(x)  #127 (line in Coconut source)


    @staticmethod  #129 (line in Coconut source)
    @_coconut_tco  #130 (line in Coconut source)
    def __fail__(msg: str) -> Parsec:  #130 (line in Coconut source)
        return _coconut_tail_call_of(fancyFailure)({ErrorFail(msg)})  #130 (line in Coconut source)


    @staticmethod  #132 (line in Coconut source)
    def __empty__() -> Parsec:  #133 (line in Coconut source)
        return _zero  #133 (line in Coconut source)


    def __fmap__(self: _coconut.typing.Union[_Prim[_coconut_typevar_A_0], _Pure[_coconut_typevar_A_0], _Lazy[_coconut_typevar_A_0], _Map[_coconut_typevar_A_0], _Bind[_coconut_typevar_A_0], _Alt[_coconut_typevar_A_0], _Many[_coconut_typevar_A_0], _Try[_coconut_typevar_A_0], _Label[_coconut_typevar_A_0], _LookAhead[_coconut_typevar_A_0], _NotFollowedBy[_coconut_typevar_A_0], _Recover[_coconut_typevar_A_0], _Observe[_coconut_typevar_A_0], _Watch[_coconut_typevar_A_0]], func: _coconut.typing.Callable[[_coconut_typevar_A_0], _coconut_typevar_B_0]) -> Parsec[_coconut_typevar_B_0]:  # pyright: ignore[reportGeneralTypeIssues]  #135 (line in Coconut source)
        return _Map(self, func)  #136 (line in Coconut source)


    def __ap__(self: _coconut.typing.Union[_Prim[_coconut_typevar_A_0], _Pure[_coconut_typevar_A_0], _Lazy[_coconut_typevar_A_0], _Map[_coconut_typevar_A_0], _Bind[_coconut_typevar_A_0], _Alt[_coconut_typevar_A_0], _Many[_coconut_typevar_A_0], _Try[_coconut_typevar_A_0], _Label[_coconut_typevar_A_0], _LookAhead[_coconut_typevar_A_0], _NotFollowedBy[_coconut_typevar_A_0], _Recover[_coconut_typevar_A_0], _Observe[_coconut_typevar_A_0], _Watch[_coconut_typevar_A_0]], other: T.Any) -> Parsec:  # pyright: ignore[reportGeneralTypeIssues]  #138 (line in Coconut source)
        _coconut_where_p_0 = _parser(other)  #140 (line in Coconut source)

        return _Bind(self, lambda f: _coconut_where_p_0.__fmap__(f), (_coconut_where_p_0,))  #139 (line in Coconut source)


    def __bind__(self: _coconut.typing.Union[_Prim[_coconut_typevar_A_0], _Pure[_coconut_typevar_A_0], _Lazy[_coconut_typevar_A_0], _Map[_coconut_typevar_A_0], _Bind[_coconut_typevar_A_0], _Alt[_coconut_typevar_A_0], _Many[_coconut_typevar_A_0], _Try[_coconut_typevar_A_0], _Label[_coconut_typevar_A_0], _LookAhead[_coconut_typevar_A_0], _NotFollowedBy[_coconut_typevar_A_0], _Recover[_coconut_typevar_A_0], _Observe[_coconut_typevar_A_0], _Watch[_coconut_typevar_A_0]], func: _coconut.typing.Callable[[_coconut_typevar_A_0], Parsec[_coconut_typevar_B_1]]) -> Parsec[_coconut_typevar_B_1]:  # pyright: ignore[reportGeneralTypeIssues]  #142 (line in Coconut source)
        return _Bind(self, func)  #143 (line in Coconut source)


    @_coconut_tco  #145 (line in Coconut source)
    def __alt__(self: _coconut.typing.Union[_Prim[_coconut_typevar_A_0], _Pure[_coconut_typevar_A_0], _Lazy[_coconut_typevar_A_0], _Map[_coconut_typevar_A_0], _Bind[_coconut_typevar_A_0], _Alt[_coconut_typevar_A_0], _Many[_coconut_typevar_A_0], _Try[_coconut_typevar_A_0], _Label[_coconut_typevar_A_0], _LookAhead[_coconut_typevar_A_0], _NotFollowedBy[_coconut_typevar_A_0], _Recover[_coconut_typevar_A_0], _Observe[_coconut_typevar_A_0], _Watch[_coconut_typevar_A_0]], other: Parsec[_coconut_typevar_B_2]) -> Parsec[_coconut.typing.Union[_coconut_typevar_A_0, _coconut_typevar_B_2]]:  # pyright: ignore[reportGeneralTypeIssues]  #145 (line in Coconut source)
        _coconut_where_p_1 = _parser(other)  #147 (line in Coconut source)

        if (isinstance)(_coconut_where_p_1, Liftable):  #146 (line in Coconut source)
            return _Alt(self, T.cast(T.Any, _coconut_where_p_1))  #146 (line in Coconut source)
        return _coconut_tail_call_of(T.cast)(T.Any, _A.alt(self.generalize(), _coconut_where_p_1))  #146 (line in Coconut source)


    def __many__(self: _coconut.typing.Union[_Prim[_coconut_typevar_A_0], _Pure[_coconut_typevar_A_0], _Lazy[_coconut_typevar_A_0], _Map[_coconut_typevar_A_0], _Bind[_coconut_typevar_A_0], _Alt[_coconut_typevar_A_0], _Many[_coconut_typevar_A_0], _Try[_coconut_typevar_A_0], _Label[_coconut_typevar_A_0], _LookAhead[_coconut_typevar_A_0], _NotFollowedBy[_coconut_typevar_A_0], _Recover[_coconut_typevar_A_0], _Observe[_coconut_typevar_A_0], _Watch[_coconut_typevar_A_0]]) -> Parsec:  # pyright: ignore[reportGeneralTypeIssues]  #149 (line in Coconut source)
        return _Many(self)  #149 (line in Coconut source)


    @_coconut_tco  #151 (line in Coconut source)
    def __some__(self: _coconut.typing.Union[_Prim[_coconut_typevar_A_0], _Pure[_coconut_typevar_A_0], _Lazy[_coconut_typevar_A_0], _Map[_coconut_typevar_A_0], _Bind[_coconut_typevar_A_0], _Alt[_coconut_typevar_A_0], _Many[_coconut_typevar_A_0], _Try[_coconut_typevar_A_0], _Label[_coconut_typevar_A_0], _LookAhead[_coconut_typevar_A_0], _NotFollowedBy[_coconut_typevar_A_0], _Recover[_coconut_typevar_A_0], _Observe[_coconut_typevar_A_0], _Watch[_coconut_typevar_A_0]]) -> Parsec:  # pyright: ignore[reportGeneralTypeIssues]  #151 (line in Coconut source)
        return _coconut_tail_call_of(some)(self)  #151 (line in Coconut source)


    @_coconut_tco  #153 (line in Coconut source)
    def __within__(self: _coconut.typing.Union[_Prim[_coconut_typevar_A_0], _Pure[_coconut_typevar_A_0], _Lazy[_coconut_typevar_A_0], _Map[_coconut_typevar_A_0], _Bind[_coconut_typevar_A_0], _Alt[_coconut_typevar_A_0], _Many[_coconut_typevar_A_0], _Try[_coconut_typevar_A_0], _Label[_coconut_typevar_A_0], _LookAhead[_coconut_typevar_A_0], _NotFollowedBy[_coconut_typevar_A_0], _Recover[_coconut_typevar_A_0], _Observe[_coconut_typevar_A_0], _Watch[_coconut_typevar_A_0]], example: T.Any) -> T.Any:  # pyright: ignore[reportGeneralTypeIssues]  #153 (line in Coconut source)
        if _is_open((self, ())):  #154 (line in Coconut source)
            return _coconut_tail_call_of(_within)(self, example)  #154 (line in Coconut source)
        return _coconut_tail_call_of(lift_whole)(self, example)  #154 (line in Coconut source)


    def __repr__(self: _coconut.typing.Union[_Prim[_coconut_typevar_A_0], _Pure[_coconut_typevar_A_0], _Lazy[_coconut_typevar_A_0], _Map[_coconut_typevar_A_0], _Bind[_coconut_typevar_A_0], _Alt[_coconut_typevar_A_0], _Many[_coconut_typevar_A_0], _Try[_coconut_typevar_A_0], _Label[_coconut_typevar_A_0], _LookAhead[_coconut_typevar_A_0], _NotFollowedBy[_coconut_typevar_A_0], _Recover[_coconut_typevar_A_0], _Observe[_coconut_typevar_A_0], _Watch[_coconut_typevar_A_0]]) -> str:  # pyright: ignore[reportGeneralTypeIssues]  #156 (line in Coconut source)
        return "<Parsec>"  #156 (line in Coconut source)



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
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #109 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #109 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #109 (line in Coconut source)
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
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #110 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #110 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #110 (line in Coconut source)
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
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #111 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #111 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #111 (line in Coconut source)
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
if TYPE_CHECKING:  #112 (line in Coconut source)
    class _coconut_data_fields__Map(_coconut.typing.Tuple['Parsec', '_coconut.typing.Callable[[T.Any], T.Any]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_0]):  #112 (line in Coconut source)
        __match_args__ = ('mapped', 'func')  #112 (line in Coconut source)
        def __new__(cls, mapped: 'Parsec', func: '_coconut.typing.Callable[[T.Any], T.Any]') -> '_Map[_coconut.typing.Any]':  #112 (line in Coconut source)
            raise _coconut.NotImplementedError()  #112 (line in Coconut source)
        @_coconut.property  #112 (line in Coconut source)
        def mapped(self) -> 'Parsec':  #112 (line in Coconut source)
            raise _coconut.NotImplementedError()  #112 (line in Coconut source)
        @_coconut.property  #112 (line in Coconut source)
        def func(self) -> '_coconut.typing.Callable[[T.Any], T.Any]':  #112 (line in Coconut source)
            raise _coconut.NotImplementedError()  #112 (line in Coconut source)
else:  #112 (line in Coconut source)
    class _coconut_data_fields__Map(_coconut.typing.NamedTuple("_Map", [("mapped", 'Parsec'), ("func", '_coconut.typing.Callable[[T.Any], T.Any]')]), _coconut.typing.Generic[_coconut_typevar_A_0]):  #112 (line in Coconut source)
        __slots__ = ()  #112 (line in Coconut source)
class _Map(_coconut_union_Parsec[_coconut_typevar_A_0], _coconut_data_fields__Map[_coconut_typevar_A_0], _coconut.union_variant, Monadic[_coconut_typevar_A_0], Liftable):  #112 (line in Coconut source)
    __slots__ = ()  #112 (line in Coconut source)
    _coconut_is_data = True  #112 (line in Coconut source)
    __match_args__ = ('mapped', 'func')  #112 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #112 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #112 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #112 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #112 (line in Coconut source)
    def __eq__(self, other):  #112 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #112 (line in Coconut source)
    def __hash__(self):  #112 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #112 (line in Coconut source)
    if not TYPE_CHECKING:  #112 (line in Coconut source)
        mapped: Parsec  #112 (line in Coconut source)
        func: _coconut.typing.Callable[[T.Any], T.Any]  #112 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #112 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #112 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #112 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #112 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (mapped, func,) = _coconut.data_field_getters(2)  #112 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #112 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('mapped', 'func'))  #112 (line in Coconut source)
# (made_of is the parsers that func's results are made from, if that's known)
if TYPE_CHECKING:  #114 (line in Coconut source)
    class _coconut_data_fields__Bind(_coconut.typing.Tuple['Parsec', '_coconut.typing.Callable[[T.Any], T.Any]', '_coconut.typing.Optional[T.Tuple[T.Any, ...]]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_0]):  #114 (line in Coconut source)
        __match_args__ = ('p', 'func', 'made_of')  #114 (line in Coconut source)
        def __new__(cls, p: 'Parsec', func: '_coconut.typing.Callable[[T.Any], T.Any]', made_of: '_coconut.typing.Optional[T.Tuple[T.Any, ...]]') -> '_Bind[_coconut.typing.Any]':  #114 (line in Coconut source)
            raise _coconut.NotImplementedError()  #114 (line in Coconut source)
        @_coconut.property  #114 (line in Coconut source)
        def p(self) -> 'Parsec':  #114 (line in Coconut source)
            raise _coconut.NotImplementedError()  #114 (line in Coconut source)
        @_coconut.property  #114 (line in Coconut source)
        def func(self) -> '_coconut.typing.Callable[[T.Any], T.Any]':  #114 (line in Coconut source)
            raise _coconut.NotImplementedError()  #114 (line in Coconut source)
        @_coconut.property  #114 (line in Coconut source)
        def made_of(self) -> '_coconut.typing.Optional[T.Tuple[T.Any, ...]]':  #114 (line in Coconut source)
            raise _coconut.NotImplementedError()  #114 (line in Coconut source)
else:  #114 (line in Coconut source)
    class _coconut_data_fields__Bind(_coconut.typing.NamedTuple("_Bind", [("p", 'Parsec'), ("func", '_coconut.typing.Callable[[T.Any], T.Any]'), ("made_of", '_coconut.typing.Optional[T.Tuple[T.Any, ...]]')]), _coconut.typing.Generic[_coconut_typevar_A_0]):  #114 (line in Coconut source)
        __slots__ = ()  #114 (line in Coconut source)
class _Bind(_coconut_union_Parsec[_coconut_typevar_A_0], _coconut_data_fields__Bind[_coconut_typevar_A_0], _coconut.union_variant, Monadic[_coconut_typevar_A_0], Liftable):  #114 (line in Coconut source)
    __slots__ = ()  #114 (line in Coconut source)
    _coconut_is_data = True  #114 (line in Coconut source)
    __match_args__ = ('p', 'func', 'made_of')  #114 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #114 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #114 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #114 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #114 (line in Coconut source)
    def __eq__(self, other):  #114 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #114 (line in Coconut source)
    def __hash__(self):  #114 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #114 (line in Coconut source)
    if not TYPE_CHECKING:  #114 (line in Coconut source)
        p: Parsec  #114 (line in Coconut source)
        func: _coconut.typing.Callable[[T.Any], T.Any]  #114 (line in Coconut source)
        made_of: _coconut.typing.Optional[T.Tuple[T.Any, ...]]  #114 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #114 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #114 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #114 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #114 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (p, func, made_of,) = _coconut.data_field_getters(3)  #114 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #114 (line in Coconut source)
    def __new__(cls, p: Parsec, func: _coconut.typing.Callable[[T.Any], T.Any], made_of: _coconut.typing.Optional[T.Tuple[T.Any, ...]]=None) -> '_Bind[_coconut.typing.Any]':  #114 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (p, func, made_of))  #114 (line in Coconut source)
    if not TYPE_CHECKING:  #114 (line in Coconut source)
        _coconut_data_defaults = {2: __new__.__defaults__[0]}  #114 (line in Coconut source)
        _field_defaults = {"made_of": __new__.__defaults__[0]}  #114 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('p', 'func', 'made_of'))  #114 (line in Coconut source)
if TYPE_CHECKING:  #115 (line in Coconut source)
    class _coconut_data_fields__Alt(_coconut.typing.Tuple['Parsec', 'Parsec'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_0]):  #115 (line in Coconut source)
        __match_args__ = ('left', 'right')  #115 (line in Coconut source)
        def __new__(cls, left: 'Parsec', right: 'Parsec') -> '_Alt[_coconut.typing.Any]':  #115 (line in Coconut source)
            raise _coconut.NotImplementedError()  #115 (line in Coconut source)
        @_coconut.property  #115 (line in Coconut source)
        def left(self) -> 'Parsec':  #115 (line in Coconut source)
            raise _coconut.NotImplementedError()  #115 (line in Coconut source)
        @_coconut.property  #115 (line in Coconut source)
        def right(self) -> 'Parsec':  #115 (line in Coconut source)
            raise _coconut.NotImplementedError()  #115 (line in Coconut source)
else:  #115 (line in Coconut source)
    class _coconut_data_fields__Alt(_coconut.typing.NamedTuple("_Alt", [("left", 'Parsec'), ("right", 'Parsec')]), _coconut.typing.Generic[_coconut_typevar_A_0]):  #115 (line in Coconut source)
        __slots__ = ()  #115 (line in Coconut source)
class _Alt(_coconut_union_Parsec[_coconut_typevar_A_0], _coconut_data_fields__Alt[_coconut_typevar_A_0], _coconut.union_variant, Monadic[_coconut_typevar_A_0], Liftable):  #115 (line in Coconut source)
    __slots__ = ()  #115 (line in Coconut source)
    _coconut_is_data = True  #115 (line in Coconut source)
    __match_args__ = ('left', 'right')  #115 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #115 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #115 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #115 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #115 (line in Coconut source)
    def __eq__(self, other):  #115 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #115 (line in Coconut source)
    def __hash__(self):  #115 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #115 (line in Coconut source)
    if not TYPE_CHECKING:  #115 (line in Coconut source)
        left: Parsec  #115 (line in Coconut source)
        right: Parsec  #115 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #115 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #115 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #115 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #115 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (left, right,) = _coconut.data_field_getters(2)  #115 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #115 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('left', 'right'))  #115 (line in Coconut source)
if TYPE_CHECKING:  #116 (line in Coconut source)
    class _coconut_data_fields__Many(_coconut.typing.Tuple['Parsec'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_0]):  #116 (line in Coconut source)
        __match_args__ = ('repeated',)  #116 (line in Coconut source)
        def __new__(cls, repeated: 'Parsec') -> '_Many[_coconut.typing.Any]':  #116 (line in Coconut source)
            raise _coconut.NotImplementedError()  #116 (line in Coconut source)
        @_coconut.property  #116 (line in Coconut source)
        def repeated(self) -> 'Parsec':  #116 (line in Coconut source)
            raise _coconut.NotImplementedError()  #116 (line in Coconut source)
else:  #116 (line in Coconut source)
    class _coconut_data_fields__Many(_coconut.typing.NamedTuple("_Many", [("repeated", 'Parsec')]), _coconut.typing.Generic[_coconut_typevar_A_0]):  #116 (line in Coconut source)
        __slots__ = ()  #116 (line in Coconut source)
class _Many(_coconut_union_Parsec[_coconut_typevar_A_0], _coconut_data_fields__Many[_coconut_typevar_A_0], _coconut.union_variant, Monadic[_coconut_typevar_A_0], Liftable):  #116 (line in Coconut source)
    __slots__ = ()  #116 (line in Coconut source)
    _coconut_is_data = True  #116 (line in Coconut source)
    __match_args__ = ('repeated',)  #116 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #116 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #116 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #116 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #116 (line in Coconut source)
    def __eq__(self, other):  #116 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #116 (line in Coconut source)
    def __hash__(self):  #116 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #116 (line in Coconut source)
    if not TYPE_CHECKING:  #116 (line in Coconut source)
        repeated: Parsec  #116 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #116 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #116 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #116 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #116 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (repeated,) = _coconut.data_field_getters(1)  #116 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #116 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('repeated',))  #116 (line in Coconut source)
if TYPE_CHECKING:  #117 (line in Coconut source)
    class _coconut_data_fields__Try(_coconut.typing.Tuple['Parsec'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_0]):  #117 (line in Coconut source)
        __match_args__ = ('inner',)  #117 (line in Coconut source)
        def __new__(cls, inner: 'Parsec') -> '_Try[_coconut.typing.Any]':  #117 (line in Coconut source)
            raise _coconut.NotImplementedError()  #117 (line in Coconut source)
        @_coconut.property  #117 (line in Coconut source)
        def inner(self) -> 'Parsec':  #117 (line in Coconut source)
            raise _coconut.NotImplementedError()  #117 (line in Coconut source)
else:  #117 (line in Coconut source)
    class _coconut_data_fields__Try(_coconut.typing.NamedTuple("_Try", [("inner", 'Parsec')]), _coconut.typing.Generic[_coconut_typevar_A_0]):  #117 (line in Coconut source)
        __slots__ = ()  #117 (line in Coconut source)
class _Try(_coconut_union_Parsec[_coconut_typevar_A_0], _coconut_data_fields__Try[_coconut_typevar_A_0], _coconut.union_variant, Monadic[_coconut_typevar_A_0], Liftable):  #117 (line in Coconut source)
    __slots__ = ()  #117 (line in Coconut source)
    _coconut_is_data = True  #117 (line in Coconut source)
    __match_args__ = ('inner',)  #117 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #117 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #117 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #117 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #117 (line in Coconut source)
    def __eq__(self, other):  #117 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #117 (line in Coconut source)
    def __hash__(self):  #117 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #117 (line in Coconut source)
    if not TYPE_CHECKING:  #117 (line in Coconut source)
        inner: Parsec  #117 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #117 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #117 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #117 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #117 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (inner,) = _coconut.data_field_getters(1)  #117 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #117 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('inner',))  #117 (line in Coconut source)
if TYPE_CHECKING:  #118 (line in Coconut source)
    class _coconut_data_fields__Label(_coconut.typing.Tuple['Parsec', 'str'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_0]):  #118 (line in Coconut source)
        __match_args__ = ('labelled', 'name')  #118 (line in Coconut source)
        def __new__(cls, labelled: 'Parsec', name: 'str') -> '_Label[_coconut.typing.Any]':  #118 (line in Coconut source)
            raise _coconut.NotImplementedError()  #118 (line in Coconut source)
        @_coconut.property  #118 (line in Coconut source)
        def labelled(self) -> 'Parsec':  #118 (line in Coconut source)
            raise _coconut.NotImplementedError()  #118 (line in Coconut source)
        @_coconut.property  #118 (line in Coconut source)
        def name(self) -> 'str':  #118 (line in Coconut source)
            raise _coconut.NotImplementedError()  #118 (line in Coconut source)
else:  #118 (line in Coconut source)
    class _coconut_data_fields__Label(_coconut.typing.NamedTuple("_Label", [("labelled", 'Parsec'), ("name", 'str')]), _coconut.typing.Generic[_coconut_typevar_A_0]):  #118 (line in Coconut source)
        __slots__ = ()  #118 (line in Coconut source)
class _Label(_coconut_union_Parsec[_coconut_typevar_A_0], _coconut_data_fields__Label[_coconut_typevar_A_0], _coconut.union_variant, Monadic[_coconut_typevar_A_0], Liftable):  #118 (line in Coconut source)
    __slots__ = ()  #118 (line in Coconut source)
    _coconut_is_data = True  #118 (line in Coconut source)
    __match_args__ = ('labelled', 'name')  #118 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #118 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #118 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #118 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #118 (line in Coconut source)
    def __eq__(self, other):  #118 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #118 (line in Coconut source)
    def __hash__(self):  #118 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #118 (line in Coconut source)
    if not TYPE_CHECKING:  #118 (line in Coconut source)
        labelled: Parsec  #118 (line in Coconut source)
        name: str  #118 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #118 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #118 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #118 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #118 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (labelled, name,) = _coconut.data_field_getters(2)  #118 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #118 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('labelled', 'name'))  #118 (line in Coconut source)
if TYPE_CHECKING:  #119 (line in Coconut source)
    class _coconut_data_fields__LookAhead(_coconut.typing.Tuple['Parsec'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_0]):  #119 (line in Coconut source)
        __match_args__ = ('ahead',)  #119 (line in Coconut source)
        def __new__(cls, ahead: 'Parsec') -> '_LookAhead[_coconut.typing.Any]':  #119 (line in Coconut source)
            raise _coconut.NotImplementedError()  #119 (line in Coconut source)
        @_coconut.property  #119 (line in Coconut source)
        def ahead(self) -> 'Parsec':  #119 (line in Coconut source)
            raise _coconut.NotImplementedError()  #119 (line in Coconut source)
else:  #119 (line in Coconut source)
    class _coconut_data_fields__LookAhead(_coconut.typing.NamedTuple("_LookAhead", [("ahead", 'Parsec')]), _coconut.typing.Generic[_coconut_typevar_A_0]):  #119 (line in Coconut source)
        __slots__ = ()  #119 (line in Coconut source)
class _LookAhead(_coconut_union_Parsec[_coconut_typevar_A_0], _coconut_data_fields__LookAhead[_coconut_typevar_A_0], _coconut.union_variant, Monadic[_coconut_typevar_A_0], Liftable):  #119 (line in Coconut source)
    __slots__ = ()  #119 (line in Coconut source)
    _coconut_is_data = True  #119 (line in Coconut source)
    __match_args__ = ('ahead',)  #119 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #119 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #119 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #119 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #119 (line in Coconut source)
    def __eq__(self, other):  #119 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #119 (line in Coconut source)
    def __hash__(self):  #119 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #119 (line in Coconut source)
    if not TYPE_CHECKING:  #119 (line in Coconut source)
        ahead: Parsec  #119 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #119 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #119 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #119 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #119 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (ahead,) = _coconut.data_field_getters(1)  #119 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #119 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('ahead',))  #119 (line in Coconut source)
if TYPE_CHECKING:  #120 (line in Coconut source)
    class _coconut_data_fields__NotFollowedBy(_coconut.typing.Tuple['Parsec'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_0]):  #120 (line in Coconut source)
        __match_args__ = ('unwanted',)  #120 (line in Coconut source)
        def __new__(cls, unwanted: 'Parsec') -> '_NotFollowedBy[_coconut.typing.Any]':  #120 (line in Coconut source)
            raise _coconut.NotImplementedError()  #120 (line in Coconut source)
        @_coconut.property  #120 (line in Coconut source)
        def unwanted(self) -> 'Parsec':  #120 (line in Coconut source)
            raise _coconut.NotImplementedError()  #120 (line in Coconut source)
else:  #120 (line in Coconut source)
    class _coconut_data_fields__NotFollowedBy(_coconut.typing.NamedTuple("_NotFollowedBy", [("unwanted", 'Parsec')]), _coconut.typing.Generic[_coconut_typevar_A_0]):  #120 (line in Coconut source)
        __slots__ = ()  #120 (line in Coconut source)
class _NotFollowedBy(_coconut_union_Parsec[_coconut_typevar_A_0], _coconut_data_fields__NotFollowedBy[_coconut_typevar_A_0], _coconut.union_variant, Monadic[_coconut_typevar_A_0], Liftable):  #120 (line in Coconut source)
    __slots__ = ()  #120 (line in Coconut source)
    _coconut_is_data = True  #120 (line in Coconut source)
    __match_args__ = ('unwanted',)  #120 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #120 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #120 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #120 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #120 (line in Coconut source)
    def __eq__(self, other):  #120 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #120 (line in Coconut source)
    def __hash__(self):  #120 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #120 (line in Coconut source)
    if not TYPE_CHECKING:  #120 (line in Coconut source)
        unwanted: Parsec  #120 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #120 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #120 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #120 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #120 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (unwanted,) = _coconut.data_field_getters(1)  #120 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #120 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('unwanted',))  #120 (line in Coconut source)
if TYPE_CHECKING:  #121 (line in Coconut source)
    class _coconut_data_fields__Recover(_coconut.typing.Tuple['Parsec', '_coconut.typing.Callable[[ParseError], T.Any]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_0]):  #121 (line in Coconut source)
        __match_args__ = ('risky', 'handler')  #121 (line in Coconut source)
        def __new__(cls, risky: 'Parsec', handler: '_coconut.typing.Callable[[ParseError], T.Any]') -> '_Recover[_coconut.typing.Any]':  #121 (line in Coconut source)
            raise _coconut.NotImplementedError()  #121 (line in Coconut source)
        @_coconut.property  #121 (line in Coconut source)
        def risky(self) -> 'Parsec':  #121 (line in Coconut source)
            raise _coconut.NotImplementedError()  #121 (line in Coconut source)
        @_coconut.property  #121 (line in Coconut source)
        def handler(self) -> '_coconut.typing.Callable[[ParseError], T.Any]':  #121 (line in Coconut source)
            raise _coconut.NotImplementedError()  #121 (line in Coconut source)
else:  #121 (line in Coconut source)
    class _coconut_data_fields__Recover(_coconut.typing.NamedTuple("_Recover", [("risky", 'Parsec'), ("handler", '_coconut.typing.Callable[[ParseError], T.Any]')]), _coconut.typing.Generic[_coconut_typevar_A_0]):  #121 (line in Coconut source)
        __slots__ = ()  #121 (line in Coconut source)
class _Recover(_coconut_union_Parsec[_coconut_typevar_A_0], _coconut_data_fields__Recover[_coconut_typevar_A_0], _coconut.union_variant, Monadic[_coconut_typevar_A_0], Liftable):  #121 (line in Coconut source)
    __slots__ = ()  #121 (line in Coconut source)
    _coconut_is_data = True  #121 (line in Coconut source)
    __match_args__ = ('risky', 'handler')  #121 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #121 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #121 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #121 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #121 (line in Coconut source)
    def __eq__(self, other):  #121 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #121 (line in Coconut source)
    def __hash__(self):  #121 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #121 (line in Coconut source)
    if not TYPE_CHECKING:  #121 (line in Coconut source)
        risky: Parsec  #121 (line in Coconut source)
        handler: _coconut.typing.Callable[[ParseError], T.Any]  #121 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #121 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #121 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #121 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #121 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (risky, handler,) = _coconut.data_field_getters(2)  #121 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #121 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('risky', 'handler'))  #121 (line in Coconut source)
if TYPE_CHECKING:  #122 (line in Coconut source)
    class _coconut_data_fields__Observe(_coconut.typing.Tuple['Parsec'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_0]):  #122 (line in Coconut source)
        __match_args__ = ('observed',)  #122 (line in Coconut source)
        def __new__(cls, observed: 'Parsec') -> '_Observe[_coconut.typing.Any]':  #122 (line in Coconut source)
            raise _coconut.NotImplementedError()  #122 (line in Coconut source)
        @_coconut.property  #122 (line in Coconut source)
        def observed(self) -> 'Parsec':  #122 (line in Coconut source)
            raise _coconut.NotImplementedError()  #122 (line in Coconut source)
else:  #122 (line in Coconut source)
    class _coconut_data_fields__Observe(_coconut.typing.NamedTuple("_Observe", [("observed", 'Parsec')]), _coconut.typing.Generic[_coconut_typevar_A_0]):  #122 (line in Coconut source)
        __slots__ = ()  #122 (line in Coconut source)
class _Observe(_coconut_union_Parsec[_coconut_typevar_A_0], _coconut_data_fields__Observe[_coconut_typevar_A_0], _coconut.union_variant, Monadic[_coconut_typevar_A_0], Liftable):  #122 (line in Coconut source)
    __slots__ = ()  #122 (line in Coconut source)
    _coconut_is_data = True  #122 (line in Coconut source)
    __match_args__ = ('observed',)  #122 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #122 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #122 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #122 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #122 (line in Coconut source)
    def __eq__(self, other):  #122 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #122 (line in Coconut source)
    def __hash__(self):  #122 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #122 (line in Coconut source)
    if not TYPE_CHECKING:  #122 (line in Coconut source)
        observed: Parsec  #122 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #122 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #122 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #122 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #122 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (observed,) = _coconut.data_field_getters(1)  #122 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #122 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('observed',))  #122 (line in Coconut source)
if TYPE_CHECKING:  #123 (line in Coconut source)
    class _coconut_data_fields__Watch(_coconut.typing.Tuple['Parsec', '_coconut.typing.Callable[[_St, int, _Reply], T.Any]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_0]):  #123 (line in Coconut source)
        __match_args__ = ('watched', 'report')  #123 (line in Coconut source)
        def __new__(cls, watched: 'Parsec', report: '_coconut.typing.Callable[[_St, int, _Reply], T.Any]') -> '_Watch[_coconut.typing.Any]':  #123 (line in Coconut source)
            raise _coconut.NotImplementedError()  #123 (line in Coconut source)
        @_coconut.property  #123 (line in Coconut source)
        def watched(self) -> 'Parsec':  #123 (line in Coconut source)
            raise _coconut.NotImplementedError()  #123 (line in Coconut source)
        @_coconut.property  #123 (line in Coconut source)
        def report(self) -> '_coconut.typing.Callable[[_St, int, _Reply], T.Any]':  #123 (line in Coconut source)
            raise _coconut.NotImplementedError()  #123 (line in Coconut source)
else:  #123 (line in Coconut source)
    class _coconut_data_fields__Watch(_coconut.typing.NamedTuple("_Watch", [("watched", 'Parsec'), ("report", '_coconut.typing.Callable[[_St, int, _Reply], T.Any]')]), _coconut.typing.Generic[_coconut_typevar_A_0]):  #123 (line in Coconut source)
        __slots__ = ()  #123 (line in Coconut source)
class _Watch(_coconut_union_Parsec[_coconut_typevar_A_0], _coconut_data_fields__Watch[_coconut_typevar_A_0], _coconut.union_variant, Monadic[_coconut_typevar_A_0], Liftable):  #123 (line in Coconut source)
    __slots__ = ()  #123 (line in Coconut source)
    _coconut_is_data = True  #123 (line in Coconut source)
    __match_args__ = ('watched', 'report')  #123 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #123 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #123 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #123 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #123 (line in Coconut source)
    def __eq__(self, other):  #123 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #123 (line in Coconut source)
    def __hash__(self):  #123 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #123 (line in Coconut source)
    if not TYPE_CHECKING:  #123 (line in Coconut source)
        watched: Parsec  #123 (line in Coconut source)
        report: _coconut.typing.Callable[[_St, int, _Reply], T.Any]  #123 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #123 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #123 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #123 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #123 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (watched, report,) = _coconut.data_field_getters(2)  #123 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #123 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('watched', 'report'))  #123 (line in Coconut source)

if TYPE_CHECKING:  #104 (line in Coconut source)
    Parsec = _coconut.typing.Union[_Prim[_coconut_typevar_A_0], _Pure[_coconut_typevar_A_0], _Lazy[_coconut_typevar_A_0], _Map[_coconut_typevar_A_0], _Bind[_coconut_typevar_A_0], _Alt[_coconut_typevar_A_0], _Many[_coconut_typevar_A_0], _Try[_coconut_typevar_A_0], _Label[_coconut_typevar_A_0], _LookAhead[_coconut_typevar_A_0], _NotFollowedBy[_coconut_typevar_A_0], _Recover[_coconut_typevar_A_0], _Observe[_coconut_typevar_A_0], _Watch[_coconut_typevar_A_0]]  #104 (line in Coconut source)
else:  #104 (line in Coconut source)
    _coconut_union_Parsec.__union_variants__ = (_Prim, _Pure, _Lazy, _Map, _Bind, _Alt, _Many, _Try, _Label, _LookAhead, _NotFollowedBy, _Recover, _Observe, _Watch)  #104 (line in Coconut source)
    _coconut_union_Parsec.__union__ = _coconut_union_Parsec  #104 (line in Coconut source)
    Parsec = _coconut_union_Parsec  #104 (line in Coconut source)

def _failed(st: _St, idx: int, unexpected: Maybe[ErrorItem], expected: _Hints) -> _Failed:  #159 (line in Coconut source)
    return _Failed(TrivialError(idx + st.shift, unexpected, expected), idx, st, False)  #160 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_failed)  #159 (line in Coconut source)


_zero: Parsec[T.Any] = _Prim(lambda st, idx: _failed(st, idx, nothing, _no_hints))  #163 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #163 (line in Coconut source)


_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #166 (line in Coconut source)

def asParsec(p: Parsec[_coconut_typevar_A_1]) -> Parsec[_coconut_typevar_A_1]:  #166 (line in Coconut source)
    """
    asParsec :: Parsec e s a -> Parsec e s a
    -- resolves placeholders like pure(x) and empty to Parsec
    """  #170 (line in Coconut source)
    resolved = p if (isinstance)(p, Liftable) else (asTypeOf)(p, _zero)  #171 (line in Coconut source)
    if not (isinstance)(resolved, Liftable):  #172 (line in Coconut source)
        raise TypeError(  #173 (line in Coconut source)
            f"expected a Parsec, but got {resolved!r} (to parse with an action of a monad transformer over "  #174 (line in Coconut source)
            + "Parsec, first run it, such as with runStateT)")  #175 (line in Coconut source)
    return resolved  #177 (line in Coconut source)


# Using parsers in a transformer over them (see base/parsers.coco):


if not TYPE_CHECKING: _coconut_lazy_annotate_def(asParsec)  #166 (line in Coconut source)


@_coconut_tco  #183 (line in Coconut source)
def _parser(p: T.Any) -> T.Any:  #183 (line in Coconut source)
    """p, which might be an action of a transformer over Parsec, or a placeholder for one."""  #184 (line in Coconut source)
    if is_simple(p):  #185 (line in Coconut source)
        return _coconut_tail_call_of(asParsec)(p)  #185 (line in Coconut source)
    return p  #185 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_parser)  #183 (line in Coconut source)


@_coconut_tco  #188 (line in Coconut source)
def _is_open(nodes: T.Any) -> bool:  #188 (line in Coconut source)
    """Whether any of some parsers (in a linked list) might give an action of a transformer when it runs."""  #189 (line in Coconut source)
    while True:  #188 (line in Coconut source)
        _coconut_case_match_to_0 = nodes  #189 (line in Coconut source)
        _coconut_case_match_check_0 = False  # type: _coconut.bool  #191 (line in Coconut source)
        if TYPE_CHECKING:  #191 (line in Coconut source)
            _coconut_case_match_to_0_orig = _coconut_case_match_to_0  #191 (line in Coconut source)
        if ((_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.abc.Sequence))) and (_coconut.len(_coconut_case_match_to_0) == 0):  #191 (line in Coconut source)
            _coconut_case_match_check_0 = True  #191 (line in Coconut source)
        if _coconut_case_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list)) and _coconut.isinstance(_coconut_case_match_to_0, _coconut.str_like_types)):  #191 (line in Coconut source)
            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case ():\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #191 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #191 (line in Coconut source)
            return False  #192 (line in Coconut source)
        if _coconut_case_match_check_0 is False:  #193 (line in Coconut source)
            if not TYPE_CHECKING:  #193 (line in Coconut source)
                _coconut_case_fact_0 = _coconut.len(_coconut_case_match_to_0) if (_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.abc.Sequence)) else -1  #193 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_0 == 2:  #193 (line in Coconut source)
                if TYPE_CHECKING:  #193 (line in Coconut source)
                    _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #193 (line in Coconut source)
                    _coconut_match_set_name_rest = _coconut_sentinel  #193 (line in Coconut source)
                    _coconut_match_temp_0 = _coconut_sentinel  #193 (line in Coconut source)
                    rest = _coconut_sentinel  #193 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.abc.Sequence))) and (_coconut.len(_coconut_case_match_to_0) == 2):  #193 (line in Coconut source)
                    _coconut_match_temp_0 = _coconut_case_match_to_0[0]  #193 (line in Coconut source)
                    _coconut_match_set_name_rest = _coconut_case_match_to_0[1]  #193 (line in Coconut source)
                    _coconut_case_match_check_0 = True  #193 (line in Coconut source)
                if _coconut_case_match_check_0:  #193 (line in Coconut source)
                    _coconut_case_match_check_0 = False  #193 (line in Coconut source)
                    if not _coconut_case_match_check_0:  #193 (line in Coconut source)
                        if _coconut.isinstance(_coconut_match_temp_0, _Prim):  #193 (line in Coconut source)
                            _coconut_match_temp_1 = _coconut_match_data_fields(_coconut_match_temp_0, _Prim, '_Prim', 1)  #193 (line in Coconut source)
                            if _coconut_match_temp_1 is not None:  #193 (line in Coconut source)
                                _coconut_case_match_check_0 = True  #193 (line in Coconut source)

                    if not _coconut_case_match_check_0:  #193 (line in Coconut source)
                        _coconut_match_temp_2 = _coconut_match_temp_0  #193 (line in Coconut source)
                        if _coconut.isinstance(_coconut_match_temp_2, _Pure):  #193 (line in Coconut source)
                            _coconut_match_temp_3 = _coconut_match_data_fields(_coconut_match_temp_2, _Pure, '_Pure', 1)  #193 (line in Coconut source)
                            if _coconut_match_temp_3 is not None:  #193 (line in Coconut source)
                                _coconut_case_match_check_0 = True  #193 (line in Coconut source)


                if _coconut_case_match_check_0:  #193 (line in Coconut source)
                    rest = _coconut_match_set_name_rest  #193 (line in Coconut source)
                if _coconut_case_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list)) and _coconut.isinstance(_coconut_case_match_to_0, _coconut.str_like_types)):  #193 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case (_Prim(_) | _Pure(_), rest):\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #193 (line in Coconut source)
            if _coconut_case_match_check_0 is True:  #193 (line in Coconut source)
                try:  #194 (line in Coconut source)
                    _coconut_tre_check_0 = _is_open is _coconut_recursive_func_0  #194 (line in Coconut source)
                except _coconut.NameError:  #194 (line in Coconut source)
                    _coconut_tre_check_0 = False  #194 (line in Coconut source)
                if _coconut_tre_check_0:  #194 (line in Coconut source)
                    (nodes,) = (rest,)  #194 (line in Coconut source)
                    continue  #194 (line in Coconut source)
                else:  #194 (line in Coconut source)
                    return _coconut_tail_call_of(_is_open)(rest)  #194 (line in Coconut source)

        if _coconut_case_match_check_0 is False:  #195 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_0 == 2:  #195 (line in Coconut source)
                if TYPE_CHECKING:  #195 (line in Coconut source)
                    _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #195 (line in Coconut source)
                    _coconut_match_set_name_p = _coconut_sentinel  #195 (line in Coconut source)
                    _coconut_match_set_name_made_of = _coconut_sentinel  #195 (line in Coconut source)
                    _coconut_match_set_name_rest = _coconut_sentinel  #195 (line in Coconut source)
                    p = _coconut_sentinel  #195 (line in Coconut source)
                    made_of = _coconut_sentinel  #195 (line in Coconut source)
                    rest = _coconut_sentinel  #195 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.abc.Sequence))) and (_coconut.len(_coconut_case_match_to_0) == 2):  #195 (line in Coconut source)
                    _coconut_match_temp_4 = _coconut_case_match_to_0[0]  #195 (line in Coconut source)
                    _coconut_match_set_name_rest = _coconut_case_match_to_0[1]  #195 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_4, _Bind):  #195 (line in Coconut source)
                        _coconut_match_temp_5 = _coconut_match_data_fields(_coconut_match_temp_4, _Bind, '_Bind', 3)  #195 (line in Coconut source)
                        if _coconut_match_temp_5 is not None:  #195 (line in Coconut source)
                            _coconut_match_set_name_p = _coconut_match_temp_5[0]  #195 (line in Coconut source)
                            _coconut_match_set_name_made_of = _coconut_match_temp_5[2]  #195 (line in Coconut source)
                            _coconut_case_match_check_0 = True  #195 (line in Coconut source)
                if _coconut_case_match_check_0:  #195 (line in Coconut source)
                    p = _coconut_match_set_name_p  #195 (line in Coconut source)
                    made_of = _coconut_match_set_name_made_of  #195 (line in Coconut source)
                    rest = _coconut_match_set_name_rest  #195 (line in Coconut source)
                if _coconut_case_match_check_0 and not (made_of is not None):  #195 (line in Coconut source)
                    _coconut_case_match_check_0 = False  #195 (line in Coconut source)
                if _coconut_case_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list)) and _coconut.isinstance(_coconut_case_match_to_0, _coconut.str_like_types)):  #195 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case (_Bind(p, _, made_of), rest) if made_of is not None:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #195 (line in Coconut source)
            if _coconut_case_match_check_0 is True:  #195 (line in Coconut source)
                if TYPE_CHECKING:  #195 (line in Coconut source)
                    assert made_of is not None  #195 (line in Coconut source)
                return _coconut_tail_call_of(_is_open)((p, reduce(lambda acc, q: (q, acc), made_of, rest)))  #196 (line in Coconut source)
        if _coconut_case_match_check_0 is False:  #197 (line in Coconut source)
            if TYPE_CHECKING:  #197 (line in Coconut source)
                _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #197 (line in Coconut source)
                _coconut_match_set_name_left = _coconut_sentinel  #197 (line in Coconut source)
                _coconut_match_set_name_right = _coconut_sentinel  #197 (line in Coconut source)
                _coconut_match_set_name_rest = _coconut_sentinel  #197 (line in Coconut source)
                left = _coconut_sentinel  #197 (line in Coconut source)
                right = _coconut_sentinel  #197 (line in Coconut source)
                rest = _coconut_sentinel  #197 (line in Coconut source)
            if ((_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.abc.Sequence))) and (_coconut.len(_coconut_case_match_to_0) == 2):  #197 (line in Coconut source)
                _coconut_match_temp_6 = _coconut_case_match_to_0[0]  #197 (line in Coconut source)
                _coconut_match_set_name_rest = _coconut_case_match_to_0[1]  #197 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_6, _Alt):  #197 (line in Coconut source)
                    _coconut_match_temp_7 = _coconut_match_data_fields(_coconut_match_temp_6, _Alt, '_Alt', 2)  #197 (line in Coconut source)
                    if _coconut_match_temp_7 is not None:  #197 (line in Coconut source)
                        _coconut_match_set_name_left = _coconut_match_temp_7[0]  #197 (line in Coconut source)
                        _coconut_match_set_name_right = _coconut_match_temp_7[1]  #197 (line in Coconut source)
                        _coconut_case_match_check_0 = True  #197 (line in Coconut source)
            if _coconut_case_match_check_0:  #197 (line in Coconut source)
                left = _coconut_match_set_name_left  #197 (line in Coconut source)
                right = _coconut_match_set_name_right  #197 (line in Coconut source)
                rest = _coconut_match_set_name_rest  #197 (line in Coconut source)
            if _coconut_case_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list)) and _coconut.isinstance(_coconut_case_match_to_0, _coconut.str_like_types)):  #197 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case (_Alt(left, right), rest):\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #197 (line in Coconut source)
            if _coconut_case_match_check_0 is True:  #197 (line in Coconut source)
                return _coconut_tail_call_of(_is_open)((left, (right, rest)))  #198 (line in Coconut source)
        if _coconut_case_match_check_0 is False:  #199 (line in Coconut source)
            if not TYPE_CHECKING:  #199 (line in Coconut source)
                _coconut_case_fact_1 = _coconut.len(_coconut_case_match_to_0) if (_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.abc.Sequence)) else -1  #199 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_1 == 2:  #199 (line in Coconut source)
                if TYPE_CHECKING:  #199 (line in Coconut source)
                    _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #199 (line in Coconut source)
                    _coconut_match_set_name_p = _coconut_sentinel  #199 (line in Coconut source)
                    _coconut_match_set_name_rest = _coconut_sentinel  #199 (line in Coconut source)
                    p = _coconut_sentinel  #199 (line in Coconut source)
                    rest = _coconut_sentinel  #199 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.abc.Sequence))) and (_coconut.len(_coconut_case_match_to_0) == 2):  #199 (line in Coconut source)
                    _coconut_match_temp_8 = _coconut_case_match_to_0[0]  #199 (line in Coconut source)
                    _coconut_match_set_name_rest = _coconut_case_match_to_0[1]  #199 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_8, _Map):  #199 (line in Coconut source)
                        _coconut_match_temp_9 = _coconut_match_data_fields(_coconut_match_temp_8, _Map, '_Map', 2)  #199 (line in Coconut source)
                        if _coconut_match_temp_9 is not None:  #199 (line in Coconut source)
                            _coconut_match_set_name_p = _coconut_match_temp_9[0]  #199 (line in Coconut source)
                            _coconut_case_match_check_0 = True  #199 (line in Coconut source)
                if _coconut_case_match_check_0:  #199 (line in Coconut source)
                    p = _coconut_match_set_name_p  #199 (line in Coconut source)
                    rest = _coconut_match_set_name_rest  #199 (line in Coconut source)
                if _coconut_case_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list)) and _coconut.isinstance(_coconut_case_match_to_0, _coconut.str_like_types)):  #199 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case (_Map(p, _), rest):\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #199 (line in Coconut source)
            if _coconut_case_match_check_0 is True:  #199 (line in Coconut source)
                return _coconut_tail_call_of(_is_open)((p, rest))  #200 (line in Coconut source)
        if _coconut_case_match_check_0 is False:  #201 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_1 == 2:  #201 (line in Coconut source)
                if TYPE_CHECKING:  #201 (line in Coconut source)
                    _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #201 (line in Coconut source)
                    _coconut_match_set_name_rest = _coconut_sentinel  #201 (line in Coconut source)
                    _coconut_match_temp_10 = _coconut_sentinel  #201 (line in Coconut source)
                    _coconut_match_set_name_p = _coconut_sentinel  #201 (line in Coconut source)
                    rest = _coconut_sentinel  #201 (line in Coconut source)
                    p = _coconut_sentinel  #201 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.abc.Sequence))) and (_coconut.len(_coconut_case_match_to_0) == 2):  #201 (line in Coconut source)
                    _coconut_match_temp_10 = _coconut_case_match_to_0[0]  #201 (line in Coconut source)
                    _coconut_match_set_name_rest = _coconut_case_match_to_0[1]  #201 (line in Coconut source)
                    _coconut_case_match_check_0 = True  #201 (line in Coconut source)
                if _coconut_case_match_check_0:  #201 (line in Coconut source)
                    _coconut_case_match_check_0 = False  #201 (line in Coconut source)
                    if not _coconut_case_match_check_0:  #201 (line in Coconut source)
                        if _coconut.isinstance(_coconut_match_temp_10, _Many):  #201 (line in Coconut source)
                            _coconut_match_temp_11 = _coconut_match_data_fields(_coconut_match_temp_10, _Many, '_Many', 1)  #201 (line in Coconut source)
                            if _coconut_match_temp_11 is not None:  #201 (line in Coconut source)
                                _coconut_match_set_name_p = _coconut_match_temp_11[0]  #201 (line in Coconut source)
                                _coconut_case_match_check_0 = True  #201 (line in Coconut source)
                        if _coconut_case_match_check_0:  #201 (line in Coconut source)
                            p = _coconut_match_set_name_p  #201 (line in Coconut source)

                    if not _coconut_case_match_check_0:  #201 (line in Coconut source)
                        _coconut_match_temp_12 = _coconut_match_temp_10  #201 (line in Coconut source)
                        if _coconut.isinstance(_coconut_match_temp_12, _Try):  #201 (line in Coconut source)
                            _coconut_match_temp_13 = _coconut_match_data_fields(_coconut_match_temp_12, _Try, '_Try', 1)  #201 (line in Coconut source)
                            if _coconut_match_temp_13 is not None:  #201 (line in Coconut source)
                                _coconut_match_set_name_p = _coconut_match_temp_13[0]  #201 (line in Coconut source)
                                _coconut_case_match_check_0 = True  #201 (line in Coconut source)
                        if _coconut_case_match_check_0:  #201 (line in Coconut source)
                            p = _coconut_match_set_name_p  #201 (line in Coconut source)

                    if not _coconut_case_match_check_0:  #201 (line in Coconut source)
                        _coconut_match_temp_14 = _coconut_match_temp_10  #201 (line in Coconut source)
                        if _coconut.isinstance(_coconut_match_temp_14, _Label):  #201 (line in Coconut source)
                            _coconut_match_temp_15 = _coconut_match_data_fields(_coconut_match_temp_14, _Label, '_Label', 2)  #201 (line in Coconut source)
                            if _coconut_match_temp_15 is not None:  #201 (line in Coconut source)
                                _coconut_match_set_name_p = _coconut_match_temp_15[0]  #201 (line in Coconut source)
                                _coconut_case_match_check_0 = True  #201 (line in Coconut source)
                        if _coconut_case_match_check_0:  #201 (line in Coconut source)
                            p = _coconut_match_set_name_p  #201 (line in Coconut source)

                    if not _coconut_case_match_check_0:  #201 (line in Coconut source)
                        _coconut_match_temp_16 = _coconut_match_temp_10  #201 (line in Coconut source)
                        if _coconut.isinstance(_coconut_match_temp_16, _LookAhead):  #201 (line in Coconut source)
                            _coconut_match_temp_17 = _coconut_match_data_fields(_coconut_match_temp_16, _LookAhead, '_LookAhead', 1)  #201 (line in Coconut source)
                            if _coconut_match_temp_17 is not None:  #201 (line in Coconut source)
                                _coconut_match_set_name_p = _coconut_match_temp_17[0]  #201 (line in Coconut source)
                                _coconut_case_match_check_0 = True  #201 (line in Coconut source)
                        if _coconut_case_match_check_0:  #201 (line in Coconut source)
                            p = _coconut_match_set_name_p  #201 (line in Coconut source)

                    if not _coconut_case_match_check_0:  #201 (line in Coconut source)
                        _coconut_match_temp_18 = _coconut_match_temp_10  #201 (line in Coconut source)
                        if _coconut.isinstance(_coconut_match_temp_18, _NotFollowedBy):  #201 (line in Coconut source)
                            _coconut_match_temp_19 = _coconut_match_data_fields(_coconut_match_temp_18, _NotFollowedBy, '_NotFollowedBy', 1)  #201 (line in Coconut source)
                            if _coconut_match_temp_19 is not None:  #201 (line in Coconut source)
                                _coconut_match_set_name_p = _coconut_match_temp_19[0]  #201 (line in Coconut source)
                                _coconut_case_match_check_0 = True  #201 (line in Coconut source)
                        if _coconut_case_match_check_0:  #201 (line in Coconut source)
                            p = _coconut_match_set_name_p  #201 (line in Coconut source)

                    if not _coconut_case_match_check_0:  #201 (line in Coconut source)
                        _coconut_match_temp_20 = _coconut_match_temp_10  #201 (line in Coconut source)
                        if _coconut.isinstance(_coconut_match_temp_20, _Observe):  #201 (line in Coconut source)
                            _coconut_match_temp_21 = _coconut_match_data_fields(_coconut_match_temp_20, _Observe, '_Observe', 1)  #201 (line in Coconut source)
                            if _coconut_match_temp_21 is not None:  #201 (line in Coconut source)
                                _coconut_match_set_name_p = _coconut_match_temp_21[0]  #201 (line in Coconut source)
                                _coconut_case_match_check_0 = True  #201 (line in Coconut source)
                        if _coconut_case_match_check_0:  #201 (line in Coconut source)
                            p = _coconut_match_set_name_p  #201 (line in Coconut source)

                    if not _coconut_case_match_check_0:  #201 (line in Coconut source)
                        _coconut_match_temp_22 = _coconut_match_temp_10  #201 (line in Coconut source)
                        if _coconut.isinstance(_coconut_match_temp_22, _Watch):  #201 (line in Coconut source)
                            _coconut_match_temp_23 = _coconut_match_data_fields(_coconut_match_temp_22, _Watch, '_Watch', 2)  #201 (line in Coconut source)
                            if _coconut_match_temp_23 is not None:  #201 (line in Coconut source)
                                _coconut_match_set_name_p = _coconut_match_temp_23[0]  #201 (line in Coconut source)
                                _coconut_case_match_check_0 = True  #201 (line in Coconut source)
                        if _coconut_case_match_check_0:  #201 (line in Coconut source)
                            p = _coconut_match_set_name_p  #201 (line in Coconut source)


                if _coconut_case_match_check_0:  #201 (line in Coconut source)
                    rest = _coconut_match_set_name_rest  #201 (line in Coconut source)
                if _coconut_case_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list)) and _coconut.isinstance(_coconut_case_match_to_0, _coconut.str_like_types)):  #201 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case ((_Many(p) | _Try(p) | _Label(p, _) | _LookAhead(p) | _NotFollowedBy(p) | _Observe(p) | _Watch(p, _)), rest):\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #201 (line in Coconut source)
            if _coconut_case_match_check_0 is True:  #201 (line in Coconut source)
                return _coconut_tail_call_of(_is_open)((p, rest))  #202 (line in Coconut source)
        if _coconut_case_match_check_0 is False:  #203 (line in Coconut source)
            return True  #204 (line in Coconut source)
        return None  #188 (line in Coconut source)

_coconut_recursive_func_0 = _is_open  #188 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_is_open)  #188 (line in Coconut source)


@_coconut_tco  #207 (line in Coconut source)
def _within(node: Parsec, example: T.Any) -> T.Any:  #207 (line in Coconut source)
    """An open parser as an action of a transformer (that example is an action of)."""  #208 (line in Coconut source)
    inside = lambda p: (asTypeOf)(p, example)  #209 (line in Coconut source)
    _coconut_case_match_to_1 = node  #210 (line in Coconut source)
    _coconut_case_match_check_1 = False  # type: _coconut.bool  #211 (line in Coconut source)
    if TYPE_CHECKING:  #211 (line in Coconut source)
        _coconut_case_match_to_1_orig = _coconut_case_match_to_1  #211 (line in Coconut source)
        _coconut_match_set_name_p = _coconut_sentinel  #211 (line in Coconut source)
        _coconut_match_set_name_func = _coconut_sentinel  #211 (line in Coconut source)
        p = _coconut_sentinel  #211 (line in Coconut source)
        func = _coconut_sentinel  #211 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_1, _Bind):  #211 (line in Coconut source)
        _coconut_match_temp_24 = _coconut_match_data_fields(_coconut_case_match_to_1, _Bind, '_Bind', 3)  #211 (line in Coconut source)
        if _coconut_match_temp_24 is not None:  #211 (line in Coconut source)
            _coconut_match_set_name_p = _coconut_match_temp_24[0]  #211 (line in Coconut source)
            _coconut_match_set_name_func = _coconut_match_temp_24[1]  #211 (line in Coconut source)
            _coconut_case_match_check_1 = True  #211 (line in Coconut source)
    if _coconut_case_match_check_1:  #211 (line in Coconut source)
        p = _coconut_match_set_name_p  #211 (line in Coconut source)
        func = _coconut_match_set_name_func  #211 (line in Coconut source)
    if _coconut_case_match_check_1 is True:  #211 (line in Coconut source)
        return _coconut_tail_call_of((bind))(inside(p), func)  #211 (line in Coconut source)
    if _coconut_case_match_check_1 is False:  #212 (line in Coconut source)
        if TYPE_CHECKING:  #212 (line in Coconut source)
            _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #212 (line in Coconut source)
            _coconut_match_set_name_p = _coconut_sentinel  #212 (line in Coconut source)
            _coconut_match_set_name_func = _coconut_sentinel  #212 (line in Coconut source)
            p = _coconut_sentinel  #212 (line in Coconut source)
            func = _coconut_sentinel  #212 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_1, _Map):  #212 (line in Coconut source)
            _coconut_match_temp_25 = _coconut_match_data_fields(_coconut_case_match_to_1, _Map, '_Map', 2)  #212 (line in Coconut source)
            if _coconut_match_temp_25 is not None:  #212 (line in Coconut source)
                _coconut_match_set_name_p = _coconut_match_temp_25[0]  #212 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_match_temp_25[1]  #212 (line in Coconut source)
                _coconut_case_match_check_1 = True  #212 (line in Coconut source)
        if _coconut_case_match_check_1:  #212 (line in Coconut source)
            p = _coconut_match_set_name_p  #212 (line in Coconut source)
            func = _coconut_match_set_name_func  #212 (line in Coconut source)
        if _coconut_case_match_check_1 is True:  #212 (line in Coconut source)
            return _coconut_tail_call_of((fmap))(func, inside(p))  #212 (line in Coconut source)
    if _coconut_case_match_check_1 is False:  #213 (line in Coconut source)
        if TYPE_CHECKING:  #213 (line in Coconut source)
            _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #213 (line in Coconut source)
            _coconut_match_set_name_left = _coconut_sentinel  #213 (line in Coconut source)
            _coconut_match_set_name_right = _coconut_sentinel  #213 (line in Coconut source)
            left = _coconut_sentinel  #213 (line in Coconut source)
            right = _coconut_sentinel  #213 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_1, _Alt):  #213 (line in Coconut source)
            _coconut_match_temp_26 = _coconut_match_data_fields(_coconut_case_match_to_1, _Alt, '_Alt', 2)  #213 (line in Coconut source)
            if _coconut_match_temp_26 is not None:  #213 (line in Coconut source)
                _coconut_match_set_name_left = _coconut_match_temp_26[0]  #213 (line in Coconut source)
                _coconut_match_set_name_right = _coconut_match_temp_26[1]  #213 (line in Coconut source)
                _coconut_case_match_check_1 = True  #213 (line in Coconut source)
        if _coconut_case_match_check_1:  #213 (line in Coconut source)
            left = _coconut_match_set_name_left  #213 (line in Coconut source)
            right = _coconut_match_set_name_right  #213 (line in Coconut source)
        if _coconut_case_match_check_1 is True:  #213 (line in Coconut source)
            return _coconut_tail_call_of((_A.alt))(inside(left), inside(right))  #213 (line in Coconut source)
    if _coconut_case_match_check_1 is False:  #214 (line in Coconut source)
        if TYPE_CHECKING:  #214 (line in Coconut source)
            _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #214 (line in Coconut source)
            _coconut_match_set_name_thunk = _coconut_sentinel  #214 (line in Coconut source)
            thunk = _coconut_sentinel  #214 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_1, _Lazy):  #214 (line in Coconut source)
            _coconut_match_temp_27 = _coconut_match_data_fields(_coconut_case_match_to_1, _Lazy, '_Lazy', 1)  #214 (line in Coconut source)
            if _coconut_match_temp_27 is not None:  #214 (line in Coconut source)
                _coconut_match_set_name_thunk = _coconut_match_temp_27[0]  #214 (line in Coconut source)
                _coconut_case_match_check_1 = True  #214 (line in Coconut source)
        if _coconut_case_match_check_1:  #214 (line in Coconut source)
            thunk = _coconut_match_set_name_thunk  #214 (line in Coconut source)
        if _coconut_case_match_check_1 is True:  #214 (line in Coconut source)
            return _coconut_tail_call_of(inside)(control(lambda run: _Lazy(lambda: run(thunk()))))  #214 (line in Coconut source)
    if _coconut_case_match_check_1 is False:  #215 (line in Coconut source)
        if TYPE_CHECKING:  #215 (line in Coconut source)
            _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #215 (line in Coconut source)
            _coconut_match_set_name_p = _coconut_sentinel  #215 (line in Coconut source)
            p = _coconut_sentinel  #215 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_1, _Many):  #215 (line in Coconut source)
            _coconut_match_temp_28 = _coconut_match_data_fields(_coconut_case_match_to_1, _Many, '_Many', 1)  #215 (line in Coconut source)
            if _coconut_match_temp_28 is not None:  #215 (line in Coconut source)
                _coconut_match_set_name_p = _coconut_match_temp_28[0]  #215 (line in Coconut source)
                _coconut_case_match_check_1 = True  #215 (line in Coconut source)
        if _coconut_case_match_check_1:  #215 (line in Coconut source)
            p = _coconut_match_set_name_p  #215 (line in Coconut source)
        if _coconut_case_match_check_1 is True:  #215 (line in Coconut source)
            return _coconut_tail_call_of(_A.many)(inside(p))  #215 (line in Coconut source)
    if _coconut_case_match_check_1 is False:  #216 (line in Coconut source)
        if TYPE_CHECKING:  #216 (line in Coconut source)
            _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #216 (line in Coconut source)
            _coconut_match_set_name_p = _coconut_sentinel  #216 (line in Coconut source)
            p = _coconut_sentinel  #216 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_1, _Try):  #216 (line in Coconut source)
            _coconut_match_temp_29 = _coconut_match_data_fields(_coconut_case_match_to_1, _Try, '_Try', 1)  #216 (line in Coconut source)
            if _coconut_match_temp_29 is not None:  #216 (line in Coconut source)
                _coconut_match_set_name_p = _coconut_match_temp_29[0]  #216 (line in Coconut source)
                _coconut_case_match_check_1 = True  #216 (line in Coconut source)
        if _coconut_case_match_check_1:  #216 (line in Coconut source)
            p = _coconut_match_set_name_p  #216 (line in Coconut source)
        if _coconut_case_match_check_1 is True:  #216 (line in Coconut source)
            return _coconut_tail_call_of(try_)(inside(p))  #216 (line in Coconut source)
    if _coconut_case_match_check_1 is False:  #217 (line in Coconut source)
        if TYPE_CHECKING:  #217 (line in Coconut source)
            _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #217 (line in Coconut source)
            _coconut_match_set_name_p = _coconut_sentinel  #217 (line in Coconut source)
            _coconut_match_set_name_name = _coconut_sentinel  #217 (line in Coconut source)
            p = _coconut_sentinel  #217 (line in Coconut source)
            name = _coconut_sentinel  #217 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_1, _Label):  #217 (line in Coconut source)
            _coconut_match_temp_30 = _coconut_match_data_fields(_coconut_case_match_to_1, _Label, '_Label', 2)  #217 (line in Coconut source)
            if _coconut_match_temp_30 is not None:  #217 (line in Coconut source)
                _coconut_match_set_name_p = _coconut_match_temp_30[0]  #217 (line in Coconut source)
                _coconut_match_set_name_name = _coconut_match_temp_30[1]  #217 (line in Coconut source)
                _coconut_case_match_check_1 = True  #217 (line in Coconut source)
        if _coconut_case_match_check_1:  #217 (line in Coconut source)
            p = _coconut_match_set_name_p  #217 (line in Coconut source)
            name = _coconut_match_set_name_name  #217 (line in Coconut source)
        if _coconut_case_match_check_1 is True:  #217 (line in Coconut source)
            return _coconut_tail_call_of(label)(name, inside(p))  #217 (line in Coconut source)
    if _coconut_case_match_check_1 is False:  #218 (line in Coconut source)
        if TYPE_CHECKING:  #218 (line in Coconut source)
            _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #218 (line in Coconut source)
            _coconut_match_set_name_p = _coconut_sentinel  #218 (line in Coconut source)
            p = _coconut_sentinel  #218 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_1, _LookAhead):  #218 (line in Coconut source)
            _coconut_match_temp_31 = _coconut_match_data_fields(_coconut_case_match_to_1, _LookAhead, '_LookAhead', 1)  #218 (line in Coconut source)
            if _coconut_match_temp_31 is not None:  #218 (line in Coconut source)
                _coconut_match_set_name_p = _coconut_match_temp_31[0]  #218 (line in Coconut source)
                _coconut_case_match_check_1 = True  #218 (line in Coconut source)
        if _coconut_case_match_check_1:  #218 (line in Coconut source)
            p = _coconut_match_set_name_p  #218 (line in Coconut source)
        if _coconut_case_match_check_1 is True:  #218 (line in Coconut source)
            return _coconut_tail_call_of(lookAhead)(inside(p))  #218 (line in Coconut source)
    if _coconut_case_match_check_1 is False:  #219 (line in Coconut source)
        if TYPE_CHECKING:  #219 (line in Coconut source)
            _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #219 (line in Coconut source)
            _coconut_match_set_name_p = _coconut_sentinel  #219 (line in Coconut source)
            p = _coconut_sentinel  #219 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_1, _NotFollowedBy):  #219 (line in Coconut source)
            _coconut_match_temp_32 = _coconut_match_data_fields(_coconut_case_match_to_1, _NotFollowedBy, '_NotFollowedBy', 1)  #219 (line in Coconut source)
            if _coconut_match_temp_32 is not None:  #219 (line in Coconut source)
                _coconut_match_set_name_p = _coconut_match_temp_32[0]  #219 (line in Coconut source)
                _coconut_case_match_check_1 = True  #219 (line in Coconut source)
        if _coconut_case_match_check_1:  #219 (line in Coconut source)
            p = _coconut_match_set_name_p  #219 (line in Coconut source)
        if _coconut_case_match_check_1 is True:  #219 (line in Coconut source)
            return _coconut_tail_call_of(notFollowedBy)(inside(p))  #219 (line in Coconut source)
    if _coconut_case_match_check_1 is False:  #220 (line in Coconut source)
        if TYPE_CHECKING:  #220 (line in Coconut source)
            _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #220 (line in Coconut source)
            _coconut_match_set_name_p = _coconut_sentinel  #220 (line in Coconut source)
            _coconut_match_set_name_handler = _coconut_sentinel  #220 (line in Coconut source)
            p = _coconut_sentinel  #220 (line in Coconut source)
            handler = _coconut_sentinel  #220 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_1, _Recover):  #220 (line in Coconut source)
            _coconut_match_temp_33 = _coconut_match_data_fields(_coconut_case_match_to_1, _Recover, '_Recover', 2)  #220 (line in Coconut source)
            if _coconut_match_temp_33 is not None:  #220 (line in Coconut source)
                _coconut_match_set_name_p = _coconut_match_temp_33[0]  #220 (line in Coconut source)
                _coconut_match_set_name_handler = _coconut_match_temp_33[1]  #220 (line in Coconut source)
                _coconut_case_match_check_1 = True  #220 (line in Coconut source)
        if _coconut_case_match_check_1:  #220 (line in Coconut source)
            p = _coconut_match_set_name_p  #220 (line in Coconut source)
            handler = _coconut_match_set_name_handler  #220 (line in Coconut source)
        if _coconut_case_match_check_1 is True:  #220 (line in Coconut source)
            return _coconut_tail_call_of(withRecovery)(handler, inside(p))  #220 (line in Coconut source)
    if _coconut_case_match_check_1 is False:  #221 (line in Coconut source)
        if TYPE_CHECKING:  #221 (line in Coconut source)
            _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #221 (line in Coconut source)
            _coconut_match_set_name_p = _coconut_sentinel  #221 (line in Coconut source)
            p = _coconut_sentinel  #221 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_1, _Observe):  #221 (line in Coconut source)
            _coconut_match_temp_34 = _coconut_match_data_fields(_coconut_case_match_to_1, _Observe, '_Observe', 1)  #221 (line in Coconut source)
            if _coconut_match_temp_34 is not None:  #221 (line in Coconut source)
                _coconut_match_set_name_p = _coconut_match_temp_34[0]  #221 (line in Coconut source)
                _coconut_case_match_check_1 = True  #221 (line in Coconut source)
        if _coconut_case_match_check_1:  #221 (line in Coconut source)
            p = _coconut_match_set_name_p  #221 (line in Coconut source)
        if _coconut_case_match_check_1 is True:  #221 (line in Coconut source)
            return _coconut_tail_call_of(observing)(inside(p))  #221 (line in Coconut source)
    if _coconut_case_match_check_1 is False:  #222 (line in Coconut source)
        if TYPE_CHECKING:  #222 (line in Coconut source)
            _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #222 (line in Coconut source)
            _coconut_match_set_name_p = _coconut_sentinel  #222 (line in Coconut source)
            _coconut_match_set_name_report = _coconut_sentinel  #222 (line in Coconut source)
            p = _coconut_sentinel  #222 (line in Coconut source)
            report = _coconut_sentinel  #222 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_1, _Watch):  #222 (line in Coconut source)
            _coconut_match_temp_35 = _coconut_match_data_fields(_coconut_case_match_to_1, _Watch, '_Watch', 2)  #222 (line in Coconut source)
            if _coconut_match_temp_35 is not None:  #222 (line in Coconut source)
                _coconut_match_set_name_p = _coconut_match_temp_35[0]  #222 (line in Coconut source)
                _coconut_match_set_name_report = _coconut_match_temp_35[1]  #222 (line in Coconut source)
                _coconut_case_match_check_1 = True  #222 (line in Coconut source)
        if _coconut_case_match_check_1:  #222 (line in Coconut source)
            p = _coconut_match_set_name_p  #222 (line in Coconut source)
            report = _coconut_match_set_name_report  #222 (line in Coconut source)
        if _coconut_case_match_check_1 is True:  #222 (line in Coconut source)
            return _coconut_tail_call_of(_watch)(report, inside(p))  #222 (line in Coconut source)
    if TYPE_CHECKING:  #223 (line in Coconut source)
        try: assert not _coconut.isinstance(node, (_Bind, _Map, _Alt, _Lazy, _Many, _Try, _Label, _LookAhead, _NotFollowedBy, _Recover, _Observe, _Watch))  #223 (line in Coconut source)
        finally: pass  #223 (line in Coconut source)
    return _coconut_tail_call_of(lift_whole)(node, example)  #223 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_within)  #207 (line in Coconut source)


@_coconut_tco  #226 (line in Coconut source)
def _watch(report: T.Any, p: T.Any) -> T.Any:  #226 (line in Coconut source)
    return _coconut_tail_call_of(over_stack)("dbg", lambda q: _Watch(asParsec(q), report), p)  #226 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_watch)  #226 (line in Coconut source)


@_coconut_tco  #229 (line in Coconut source)
def _made_of(parsers: _coconut.typing.Iterable[T.Any], p: T.Any) -> T.Any:  #229 (line in Coconut source)
    """p, whose binds only have these parsers in them, which makes it quicker to use in a transformer."""  #230 (line in Coconut source)
    if (isinstance)(p, _Bind):  #231 (line in Coconut source)
        return _coconut_tail_call_of(p._replace)(made_of=tuple(map(_parser, parsers)))  #231 (line in Coconut source)
    return p  #231 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_made_of)  #229 (line in Coconut source)


if TYPE_CHECKING:  #234 (line in Coconut source)
    _coconut_typevar_A_2 = _coconut.typing.TypeVar("_coconut_typevar_A_2", infer_variance=True)  #234 (line in Coconut source)
    _coconut_typevar_M_0 = _coconut.typing.TypeVar("_coconut_typevar_M_0", infer_variance=True)  #234 (line in Coconut source)
    @_coconut.typing.overload  #234 (line in Coconut source)
    def lazy(thunk: _coconut.typing.Callable[[], Parsec[_coconut_typevar_A_2]]) -> Parsec[_coconut_typevar_A_2]:  #234 (line in Coconut source)
        """
    lazy :: (() -> Parsec e s a) -> Parsec e s a
    -- the parser thunk() returns, built only when it runs (for recursive
    --  grammars, since Python evaluates p <|> q eagerly); that's each time
    --  it runs, so it's faster to define the parts that aren't recursive
    --  outside of it
    """  #234 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #234 (line in Coconut source)
    @_coconut.typing.overload  #234 (line in Coconut source)
    def lazy(thunk: _coconut.typing.Callable[[], _coconut_typevar_M_0]) -> _coconut_typevar_M_0:  #234 (line in Coconut source)
        """
    lazy :: (() -> Parsec e s a) -> Parsec e s a
    -- the parser thunk() returns, built only when it runs (for recursive
    --  grammars, since Python evaluates p <|> q eagerly); that's each time
    --  it runs, so it's faster to define the parts that aren't recursive
    --  outside of it
    """  #234 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #234 (line in Coconut source)
    def lazy(*_coconut_args: _coconut.typing.Any, **_coconut_kwargs: _coconut.typing.Any):  #234 (line in Coconut source)
        """
    lazy :: (() -> Parsec e s a) -> Parsec e s a
    -- the parser thunk() returns, built only when it runs (for recursive
    --  grammars, since Python evaluates p <|> q eagerly); that's each time
    --  it runs, so it's faster to define the parts that aren't recursive
    --  outside of it
    """  #234 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #234 (line in Coconut source)
else:  #234 (line in Coconut source)
    @_coconut_match_params('0 thunk')  #234 (line in Coconut source)
    def lazy(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #234 (line in Coconut source)
        """
    lazy :: (() -> Parsec e s a) -> Parsec e s a
    -- the parser thunk() returns, built only when it runs (for recursive
    --  grammars, since Python evaluates p <|> q eagerly); that's each time
    --  it runs, so it's faster to define the parts that aren't recursive
    --  outside of it
    """  #234 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #234 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #234 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #234 (line in Coconut source)
        if not _coconut_match_check_0:  #244 (line in Coconut source)
            if TYPE_CHECKING:  #244 (line in Coconut source)
                _coconut_match_set_name_thunk = _coconut_sentinel  #244 (line in Coconut source)
                thunk = _coconut_sentinel  #244 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("thunk" in _coconut_match_kwargs)):  #244 (line in Coconut source)
                _coconut_match_temp_36 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("thunk")  #244 (line in Coconut source)
                _coconut_match_set_name_thunk = _coconut_match_temp_36  #244 (line in Coconut source)
                if not _coconut_match_kwargs:  #244 (line in Coconut source)
                    _coconut_match_check_0 = True  #244 (line in Coconut source)
            if _coconut_match_check_0:  #244 (line in Coconut source)
                thunk = _coconut_match_set_name_thunk  #244 (line in Coconut source)

                return _Lazy(thunk)  #244 (line in Coconut source)


# The interpreter, which works as Text.Parsec's does: _parse runs a node,
# pushing a frame for each combinator that it goes into, and _succeed and
# _fail pop them, each frame turning its parser's reply into its own. They
# call each other in tail position, so Coconut's TCO makes them a loop. The
# most common nodes and frames come first, since a match tries them in order.



        if _coconut_match_check_0 is False:  #234 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def lazy[A, M]:', _coconut_match_args, _coconut_match_kwargs)  #234 (line in Coconut source)




class _coconut_union__Frame(_coconut.union_base):  #254 (line in Coconut source)
    __slots__ = ()  #254 (line in Coconut source)
    if TYPE_CHECKING:  #254 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[_BindK], _coconut.typing.Type[_MapK], _coconut.typing.Type[_ThenK], _coconut.typing.Type[_AltK], _coconut.typing.Type[_OrElseK], _coconut.typing.Type[_ManyK], _coconut.typing.Type[_TryK], _coconut.typing.Type[_LabelK], _coconut.typing.Type[_LookAheadK], _coconut.typing.Type[_NotFollowedByK], _coconut.typing.Type[_RecoverK], _coconut.typing.Type[_RecoveringK], _coconut.typing.Type[_ObserveK], _coconut.typing.Type[_WatchK]], ...]]'  #254 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union__Frame]]'  #254 (line in Coconut source)
    else:  #254 (line in Coconut source)
        _coconut_union_variants = ('_BindK', '_MapK', '_ThenK', '_AltK', '_OrElseK', '_ManyK', '_TryK', '_LabelK', '_LookAheadK', '_NotFollowedByK', '_RecoverK', '_RecoveringK', '_ObserveK', '_WatchK')  #254 (line in Coconut source)
_coconut.class_named(_coconut_py_str('_Frame'))(_coconut_union__Frame)  #254 (line in Coconut source)
class _BindK(_coconut_union__Frame, _coconut.typing.NamedTuple("_BindK", [("func", '_coconut.typing.Callable[[T.Any], T.Any]')]), _coconut.union_variant):  #255 (line in Coconut source)
    __slots__ = ()  #255 (line in Coconut source)
    _coconut_is_data = True  #255 (line in Coconut source)
    __match_args__ = ('func',)  #255 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #255 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #255 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #255 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #255 (line in Coconut source)
    def __eq__(self, other):  #255 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #255 (line in Coconut source)
    def __hash__(self):  #255 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #255 (line in Coconut source)
    if not TYPE_CHECKING:  #255 (line in Coconut source)
        func: _coconut.typing.Callable[[T.Any], T.Any]  #255 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #255 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #255 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #255 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #255 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #255 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (func,) = _coconut.data_field_getters(1)  #255 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #255 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('func',))  #255 (line in Coconut source)
class _MapK(_coconut_union__Frame, _coconut.typing.NamedTuple("_MapK", [("func", '_coconut.typing.Callable[[T.Any], T.Any]')]), _coconut.union_variant):  #256 (line in Coconut source)
    __slots__ = ()  #256 (line in Coconut source)
    _coconut_is_data = True  #256 (line in Coconut source)
    __match_args__ = ('func',)  #256 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #256 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #256 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #256 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #256 (line in Coconut source)
    def __eq__(self, other):  #256 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #256 (line in Coconut source)
    def __hash__(self):  #256 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #256 (line in Coconut source)
    if not TYPE_CHECKING:  #256 (line in Coconut source)
        func: _coconut.typing.Callable[[T.Any], T.Any]  #256 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #256 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #256 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #256 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #256 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #256 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (func,) = _coconut.data_field_getters(1)  #256 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #256 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('func',))  #256 (line in Coconut source)
class _ThenK(_coconut_union__Frame, _coconut.typing.NamedTuple("_ThenK", [("hints", '_Hints'), ("consumed", 'bool')]), _coconut.union_variant):  #257 (line in Coconut source)
    __slots__ = ()  #257 (line in Coconut source)
    _coconut_is_data = True  #257 (line in Coconut source)
    __match_args__ = ('hints', 'consumed')  #257 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #257 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #257 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #257 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #257 (line in Coconut source)
    def __eq__(self, other):  #257 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #257 (line in Coconut source)
    def __hash__(self):  #257 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #257 (line in Coconut source)
    if not TYPE_CHECKING:  #257 (line in Coconut source)
        hints: _Hints  #257 (line in Coconut source)
        consumed: bool  #257 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #257 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #257 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #257 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #257 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #257 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (hints, consumed,) = _coconut.data_field_getters(2)  #257 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #257 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('hints', 'consumed'))  #257 (line in Coconut source)
class _AltK(_coconut_union__Frame, _coconut.typing.NamedTuple("_AltK", [("right", 'Parsec'), ("start", 'int'), ("state", '_St')]), _coconut.union_variant):  #258 (line in Coconut source)
    __slots__ = ()  #258 (line in Coconut source)
    _coconut_is_data = True  #258 (line in Coconut source)
    __match_args__ = ('right', 'start', 'state')  #258 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #258 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #258 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #258 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #258 (line in Coconut source)
    def __eq__(self, other):  #258 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #258 (line in Coconut source)
    def __hash__(self):  #258 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #258 (line in Coconut source)
    if not TYPE_CHECKING:  #258 (line in Coconut source)
        right: Parsec  #258 (line in Coconut source)
        start: int  #258 (line in Coconut source)
        state: _St  #258 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #258 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #258 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #258 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #258 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #258 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (right, start, state,) = _coconut.data_field_getters(3)  #258 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #258 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('right', 'start', 'state'))  #258 (line in Coconut source)
class _OrElseK(_coconut_union__Frame, _coconut.typing.NamedTuple("_OrElseK", [("err", 'ParseError'), ("index", 'int'), ("state", '_St'), ("start", 'int')]), _coconut.union_variant):  #259 (line in Coconut source)
    __slots__ = ()  #259 (line in Coconut source)
    _coconut_is_data = True  #259 (line in Coconut source)
    __match_args__ = ('err', 'index', 'state', 'start')  #259 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #259 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #259 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #259 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #259 (line in Coconut source)
    def __eq__(self, other):  #259 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #259 (line in Coconut source)
    def __hash__(self):  #259 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #259 (line in Coconut source)
    if not TYPE_CHECKING:  #259 (line in Coconut source)
        err: ParseError  #259 (line in Coconut source)
        index: int  #259 (line in Coconut source)
        state: _St  #259 (line in Coconut source)
        start: int  #259 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #259 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #259 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #259 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #259 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #259 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (err, index, state, start,) = _coconut.data_field_getters(4)  #259 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #259 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('err', 'index', 'state', 'start'))  #259 (line in Coconut source)
class _ManyK(_coconut_union__Frame, _coconut.typing.NamedTuple("_ManyK", [("repeated", 'Parsec'), ("items", 'T.Any'), ("start", 'int'), ("state", '_St'), ("hints", '_Hints')]), _coconut.union_variant):  #260 (line in Coconut source)
    __slots__ = ()  #260 (line in Coconut source)
    _coconut_is_data = True  #260 (line in Coconut source)
    __match_args__ = ('repeated', 'items', 'start', 'state', 'hints')  #260 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #260 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #260 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #260 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #260 (line in Coconut source)
    def __eq__(self, other):  #260 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #260 (line in Coconut source)
    def __hash__(self):  #260 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #260 (line in Coconut source)
    if not TYPE_CHECKING:  #260 (line in Coconut source)
        repeated: Parsec  #260 (line in Coconut source)
        items: T.Any  #260 (line in Coconut source)
        start: int  #260 (line in Coconut source)
        state: _St  #260 (line in Coconut source)
        hints: _Hints  #260 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #260 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #260 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #260 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #260 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #260 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (repeated, items, start, state, hints,) = _coconut.data_field_getters(5)  #260 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #260 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('repeated', 'items', 'start', 'state', 'hints'))  #260 (line in Coconut source)
class _TryK(_coconut_union__Frame, _coconut.typing.NamedTuple("_TryK", [("start", 'int'), ("state", '_St')]), _coconut.union_variant):  #261 (line in Coconut source)
    __slots__ = ()  #261 (line in Coconut source)
    _coconut_is_data = True  #261 (line in Coconut source)
    __match_args__ = ('start', 'state')  #261 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #261 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #261 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #261 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #261 (line in Coconut source)
    def __eq__(self, other):  #261 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #261 (line in Coconut source)
    def __hash__(self):  #261 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #261 (line in Coconut source)
    if not TYPE_CHECKING:  #261 (line in Coconut source)
        start: int  #261 (line in Coconut source)
        state: _St  #261 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #261 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #261 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #261 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #261 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #261 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (start, state,) = _coconut.data_field_getters(2)  #261 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #261 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('start', 'state'))  #261 (line in Coconut source)
class _LabelK(_coconut_union__Frame, _coconut.typing.NamedTuple("_LabelK", [("name", 'str')]), _coconut.union_variant):  #262 (line in Coconut source)
    __slots__ = ()  #262 (line in Coconut source)
    _coconut_is_data = True  #262 (line in Coconut source)
    __match_args__ = ('name',)  #262 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #262 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #262 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #262 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #262 (line in Coconut source)
    def __eq__(self, other):  #262 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #262 (line in Coconut source)
    def __hash__(self):  #262 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #262 (line in Coconut source)
    if not TYPE_CHECKING:  #262 (line in Coconut source)
        name: str  #262 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #262 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #262 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #262 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #262 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #262 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (name,) = _coconut.data_field_getters(1)  #262 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #262 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('name',))  #262 (line in Coconut source)
class _LookAheadK(_coconut_union__Frame, _coconut.typing.NamedTuple("_LookAheadK", [("start", 'int'), ("state", '_St')]), _coconut.union_variant):  #263 (line in Coconut source)
    __slots__ = ()  #263 (line in Coconut source)
    _coconut_is_data = True  #263 (line in Coconut source)
    __match_args__ = ('start', 'state')  #263 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #263 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #263 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #263 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #263 (line in Coconut source)
    def __eq__(self, other):  #263 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #263 (line in Coconut source)
    def __hash__(self):  #263 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #263 (line in Coconut source)
    if not TYPE_CHECKING:  #263 (line in Coconut source)
        start: int  #263 (line in Coconut source)
        state: _St  #263 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #263 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #263 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #263 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #263 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #263 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (start, state,) = _coconut.data_field_getters(2)  #263 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #263 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('start', 'state'))  #263 (line in Coconut source)
class _NotFollowedByK(_coconut_union__Frame, _coconut.typing.NamedTuple("_NotFollowedByK", [("start", 'int'), ("state", '_St')]), _coconut.union_variant):  #264 (line in Coconut source)
    __slots__ = ()  #264 (line in Coconut source)
    _coconut_is_data = True  #264 (line in Coconut source)
    __match_args__ = ('start', 'state')  #264 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #264 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #264 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #264 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #264 (line in Coconut source)
    def __eq__(self, other):  #264 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #264 (line in Coconut source)
    def __hash__(self):  #264 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #264 (line in Coconut source)
    if not TYPE_CHECKING:  #264 (line in Coconut source)
        start: int  #264 (line in Coconut source)
        state: _St  #264 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #264 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #264 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #264 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #264 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #264 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (start, state,) = _coconut.data_field_getters(2)  #264 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #264 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('start', 'state'))  #264 (line in Coconut source)
class _RecoverK(_coconut_union__Frame, _coconut.typing.NamedTuple("_RecoverK", [("handler", '_coconut.typing.Callable[[ParseError], T.Any]')]), _coconut.union_variant):  #265 (line in Coconut source)
    __slots__ = ()  #265 (line in Coconut source)
    _coconut_is_data = True  #265 (line in Coconut source)
    __match_args__ = ('handler',)  #265 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #265 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #265 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #265 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #265 (line in Coconut source)
    def __eq__(self, other):  #265 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #265 (line in Coconut source)
    def __hash__(self):  #265 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #265 (line in Coconut source)
    if not TYPE_CHECKING:  #265 (line in Coconut source)
        handler: _coconut.typing.Callable[[ParseError], T.Any]  #265 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #265 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #265 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #265 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #265 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #265 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (handler,) = _coconut.data_field_getters(1)  #265 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #265 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('handler',))  #265 (line in Coconut source)
class _RecoveringK(_coconut_union__Frame, _coconut.typing.NamedTuple("_RecoveringK", [("failed", '_Failed')]), _coconut.union_variant):  #266 (line in Coconut source)
    __slots__ = ()  #266 (line in Coconut source)
    _coconut_is_data = True  #266 (line in Coconut source)
    __match_args__ = ('failed',)  #266 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #266 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #266 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #266 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #266 (line in Coconut source)
    def __eq__(self, other):  #266 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #266 (line in Coconut source)
    def __hash__(self):  #266 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #266 (line in Coconut source)
    if not TYPE_CHECKING:  #266 (line in Coconut source)
        failed: _Failed  #266 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #266 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #266 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #266 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #266 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #266 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (failed,) = _coconut.data_field_getters(1)  #266 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #266 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('failed',))  #266 (line in Coconut source)
class _ObserveK(_coconut_union__Frame, _coconut.collections.namedtuple("_ObserveK", ()), _coconut.union_variant):  #267 (line in Coconut source)
    __slots__ = ()  #267 (line in Coconut source)
    _coconut_is_data = True  #267 (line in Coconut source)
    __match_args__ = ()  #267 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #267 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #267 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #267 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #267 (line in Coconut source)
    def __eq__(self, other):  #267 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #267 (line in Coconut source)
    def __hash__(self):  #267 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #267 (line in Coconut source)
    if not TYPE_CHECKING:  #267 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #267 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #267 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #267 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #267 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #267 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #267 (line in Coconut source)

class _WatchK(_coconut_union__Frame, _coconut.typing.NamedTuple("_WatchK", [("report", 'T.Any'), ("start", 'int'), ("state", '_St')]), _coconut.union_variant):  #268 (line in Coconut source)
    __slots__ = ()  #268 (line in Coconut source)
    _coconut_is_data = True  #268 (line in Coconut source)
    __match_args__ = ('report', 'start', 'state')  #268 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #268 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #268 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #268 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #268 (line in Coconut source)
    def __eq__(self, other):  #268 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #268 (line in Coconut source)
    def __hash__(self):  #268 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #268 (line in Coconut source)
    if not TYPE_CHECKING:  #268 (line in Coconut source)
        report: T.Any  #268 (line in Coconut source)
        start: int  #268 (line in Coconut source)
        state: _St  #268 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #268 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #268 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #268 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #268 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #268 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (report, start, state,) = _coconut.data_field_getters(3)  #268 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #268 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('report', 'start', 'state'))  #268 (line in Coconut source)


if TYPE_CHECKING:  #254 (line in Coconut source)
    _Frame = _BindK | _MapK | _ThenK | _AltK | _OrElseK | _ManyK | _TryK | _LabelK | _LookAheadK | _NotFollowedByK | _RecoverK | _RecoveringK | _ObserveK | _WatchK  #254 (line in Coconut source)
else:  #254 (line in Coconut source)
    _coconut_union__Frame.__union_variants__ = (_BindK, _MapK, _ThenK, _AltK, _OrElseK, _ManyK, _TryK, _LabelK, _LookAheadK, _NotFollowedByK, _RecoverK, _RecoveringK, _ObserveK, _WatchK)  #254 (line in Coconut source)
    _coconut_union__Frame.__union__ = _coconut_union__Frame  #254 (line in Coconut source)
    _Frame = _coconut_union__Frame  #254 (line in Coconut source)

if TYPE_CHECKING:  #271 (line in Coconut source)
    _Stack = _coconut.TypeAliasType("_Stack", 'T.Tuple[T.Any, ...]')  # type: _coconut.typing.TypeAlias  #271 (line in Coconut source)
else:  #271 (line in Coconut source)
    _Stack = _coconut_type_alias('_Stack', 'T.Tuple[T.Any, ...]', _coconut.globals())  #271 (line in Coconut source)



@_coconut_tco  #274 (line in Coconut source)
def _parse(node: Parsec, idx: int, st: _St, stack: _Stack) -> _Reply:  #274 (line in Coconut source)
    while True:  #274 (line in Coconut source)
        _coconut_case_match_to_2 = node  #275 (line in Coconut source)
        _coconut_case_match_check_2 = False  # type: _coconut.bool  #276 (line in Coconut source)
        if TYPE_CHECKING:  #276 (line in Coconut source)
            _coconut_case_match_to_2_orig = _coconut_case_match_to_2  #276 (line in Coconut source)
            _coconut_match_set_name_run = _coconut_sentinel  #276 (line in Coconut source)
            run = _coconut_sentinel  #276 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_2, _Prim):  #276 (line in Coconut source)
            _coconut_match_temp_37 = _coconut_match_data_fields(_coconut_case_match_to_2, _Prim, '_Prim', 1)  #276 (line in Coconut source)
            if _coconut_match_temp_37 is not None:  #276 (line in Coconut source)
                _coconut_match_set_name_run = _coconut_match_temp_37[0]  #276 (line in Coconut source)
                _coconut_case_match_check_2 = True  #276 (line in Coconut source)
        if _coconut_case_match_check_2:  #276 (line in Coconut source)
            run = _coconut_match_set_name_run  #276 (line in Coconut source)
        if _coconut_case_match_check_2 is True:  #276 (line in Coconut source)
            reply = run(st, idx)  #277 (line in Coconut source)
            if (isinstance)(reply, _Ok):  #278 (line in Coconut source)
                return _coconut_tail_call_of(_succeed)(reply, stack)  #278 (line in Coconut source)
            return _coconut_tail_call_of(_fail)(T.cast(_Failed, reply), stack)  #278 (line in Coconut source)
        if _coconut_case_match_check_2 is False:  #279 (line in Coconut source)
            if TYPE_CHECKING:  #279 (line in Coconut source)
                _coconut_case_match_to_2 = _coconut_case_match_to_2_orig  #279 (line in Coconut source)
                _coconut_match_set_name_p = _coconut_sentinel  #279 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_sentinel  #279 (line in Coconut source)
                p = _coconut_sentinel  #279 (line in Coconut source)
                func = _coconut_sentinel  #279 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_2, _Bind):  #279 (line in Coconut source)
                _coconut_match_temp_38 = _coconut_match_data_fields(_coconut_case_match_to_2, _Bind, '_Bind', 3)  #279 (line in Coconut source)
                if _coconut_match_temp_38 is not None:  #279 (line in Coconut source)
                    _coconut_match_set_name_p = _coconut_match_temp_38[0]  #279 (line in Coconut source)
                    _coconut_match_set_name_func = _coconut_match_temp_38[1]  #279 (line in Coconut source)
                    _coconut_case_match_check_2 = True  #279 (line in Coconut source)
            if _coconut_case_match_check_2:  #279 (line in Coconut source)
                p = _coconut_match_set_name_p  #279 (line in Coconut source)
                func = _coconut_match_set_name_func  #279 (line in Coconut source)
            if _coconut_case_match_check_2 is True:  #279 (line in Coconut source)
                try:  #280 (line in Coconut source)
                    _coconut_tre_check_0 = _parse is _coconut_recursive_func_1  #280 (line in Coconut source)
                except _coconut.NameError:  #280 (line in Coconut source)
                    _coconut_tre_check_0 = False  #280 (line in Coconut source)
                if _coconut_tre_check_0:  #280 (line in Coconut source)
                    (node, idx, st, stack,) = (p, idx, st, (_BindK(func), stack),)  #280 (line in Coconut source)
                    continue  #280 (line in Coconut source)
                else:  #280 (line in Coconut source)
                    return _coconut_tail_call_of(_parse)(p, idx, st, (_BindK(func), stack))  #280 (line in Coconut source)

        if _coconut_case_match_check_2 is False:  #281 (line in Coconut source)
            if TYPE_CHECKING:  #281 (line in Coconut source)
                _coconut_case_match_to_2 = _coconut_case_match_to_2_orig  #281 (line in Coconut source)
                _coconut_match_set_name_mapped = _coconut_sentinel  #281 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_sentinel  #281 (line in Coconut source)
                mapped = _coconut_sentinel  #281 (line in Coconut source)
                func = _coconut_sentinel  #281 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_2, _Map):  #281 (line in Coconut source)
                _coconut_match_temp_39 = _coconut_match_data_fields(_coconut_case_match_to_2, _Map, '_Map', 2)  #281 (line in Coconut source)
                if _coconut_match_temp_39 is not None:  #281 (line in Coconut source)
                    _coconut_match_set_name_mapped = _coconut_match_temp_39[0]  #281 (line in Coconut source)
                    _coconut_match_set_name_func = _coconut_match_temp_39[1]  #281 (line in Coconut source)
                    _coconut_case_match_check_2 = True  #281 (line in Coconut source)
            if _coconut_case_match_check_2:  #281 (line in Coconut source)
                mapped = _coconut_match_set_name_mapped  #281 (line in Coconut source)
                func = _coconut_match_set_name_func  #281 (line in Coconut source)
            if _coconut_case_match_check_2 is True:  #281 (line in Coconut source)
                try:  #282 (line in Coconut source)
                    _coconut_tre_check_0 = _parse is _coconut_recursive_func_1  #282 (line in Coconut source)
                except _coconut.NameError:  #282 (line in Coconut source)
                    _coconut_tre_check_0 = False  #282 (line in Coconut source)
                if _coconut_tre_check_0:  #282 (line in Coconut source)
                    (node, idx, st, stack,) = (mapped, idx, st, (_MapK(func), stack),)  #282 (line in Coconut source)
                    continue  #282 (line in Coconut source)
                else:  #282 (line in Coconut source)
                    return _coconut_tail_call_of(_parse)(mapped, idx, st, (_MapK(func), stack))  #282 (line in Coconut source)

        if _coconut_case_match_check_2 is False:  #283 (line in Coconut source)
            if TYPE_CHECKING:  #283 (line in Coconut source)
                _coconut_case_match_to_2 = _coconut_case_match_to_2_orig  #283 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  #283 (line in Coconut source)
                x = _coconut_sentinel  #283 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_2, _Pure):  #283 (line in Coconut source)
                _coconut_match_temp_40 = _coconut_match_data_fields(_coconut_case_match_to_2, _Pure, '_Pure', 1)  #283 (line in Coconut source)
                if _coconut_match_temp_40 is not None:  #283 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_40[0]  #283 (line in Coconut source)
                    _coconut_case_match_check_2 = True  #283 (line in Coconut source)
            if _coconut_case_match_check_2:  #283 (line in Coconut source)
                x = _coconut_match_set_name_x  #283 (line in Coconut source)
            if _coconut_case_match_check_2 is True:  #283 (line in Coconut source)
                return _coconut_tail_call_of(_succeed)(_Ok(x, idx, st, _no_hints, False), stack)  #284 (line in Coconut source)
        if _coconut_case_match_check_2 is False:  #285 (line in Coconut source)
            if TYPE_CHECKING:  #285 (line in Coconut source)
                _coconut_case_match_to_2 = _coconut_case_match_to_2_orig  #285 (line in Coconut source)
                _coconut_match_set_name_left = _coconut_sentinel  #285 (line in Coconut source)
                _coconut_match_set_name_right = _coconut_sentinel  #285 (line in Coconut source)
                left = _coconut_sentinel  #285 (line in Coconut source)
                right = _coconut_sentinel  #285 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_2, _Alt):  #285 (line in Coconut source)
                _coconut_match_temp_41 = _coconut_match_data_fields(_coconut_case_match_to_2, _Alt, '_Alt', 2)  #285 (line in Coconut source)
                if _coconut_match_temp_41 is not None:  #285 (line in Coconut source)
                    _coconut_match_set_name_left = _coconut_match_temp_41[0]  #285 (line in Coconut source)
                    _coconut_match_set_name_right = _coconut_match_temp_41[1]  #285 (line in Coconut source)
                    _coconut_case_match_check_2 = True  #285 (line in Coconut source)
            if _coconut_case_match_check_2:  #285 (line in Coconut source)
                left = _coconut_match_set_name_left  #285 (line in Coconut source)
                right = _coconut_match_set_name_right  #285 (line in Coconut source)
            if _coconut_case_match_check_2 is True:  #285 (line in Coconut source)
                try:  #286 (line in Coconut source)
                    _coconut_tre_check_0 = _parse is _coconut_recursive_func_1  #286 (line in Coconut source)
                except _coconut.NameError:  #286 (line in Coconut source)
                    _coconut_tre_check_0 = False  #286 (line in Coconut source)
                if _coconut_tre_check_0:  #286 (line in Coconut source)
                    (node, idx, st, stack,) = (left, idx, st, (_AltK(right, idx, st), stack),)  #286 (line in Coconut source)
                    continue  #286 (line in Coconut source)
                else:  #286 (line in Coconut source)
                    return _coconut_tail_call_of(_parse)(left, idx, st, (_AltK(right, idx, st), stack))  #286 (line in Coconut source)

        if _coconut_case_match_check_2 is False:  #287 (line in Coconut source)
            if TYPE_CHECKING:  #287 (line in Coconut source)
                _coconut_case_match_to_2 = _coconut_case_match_to_2_orig  #287 (line in Coconut source)
                _coconut_match_set_name_labelled = _coconut_sentinel  #287 (line in Coconut source)
                _coconut_match_set_name_name = _coconut_sentinel  #287 (line in Coconut source)
                labelled = _coconut_sentinel  #287 (line in Coconut source)
                name = _coconut_sentinel  #287 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_2, _Label):  #287 (line in Coconut source)
                _coconut_match_temp_42 = _coconut_match_data_fields(_coconut_case_match_to_2, _Label, '_Label', 2)  #287 (line in Coconut source)
                if _coconut_match_temp_42 is not None:  #287 (line in Coconut source)
                    _coconut_match_set_name_labelled = _coconut_match_temp_42[0]  #287 (line in Coconut source)
                    _coconut_match_set_name_name = _coconut_match_temp_42[1]  #287 (line in Coconut source)
                    _coconut_case_match_check_2 = True  #287 (line in Coconut source)
            if _coconut_case_match_check_2:  #287 (line in Coconut source)
                labelled = _coconut_match_set_name_labelled  #287 (line in Coconut source)
                name = _coconut_match_set_name_name  #287 (line in Coconut source)
            if _coconut_case_match_check_2 is True:  #287 (line in Coconut source)
                try:  #288 (line in Coconut source)
                    _coconut_tre_check_0 = _parse is _coconut_recursive_func_1  #288 (line in Coconut source)
                except _coconut.NameError:  #288 (line in Coconut source)
                    _coconut_tre_check_0 = False  #288 (line in Coconut source)
                if _coconut_tre_check_0:  #288 (line in Coconut source)
                    (node, idx, st, stack,) = (labelled, idx, st, (_LabelK(name), stack),)  #288 (line in Coconut source)
                    continue  #288 (line in Coconut source)
                else:  #288 (line in Coconut source)
                    return _coconut_tail_call_of(_parse)(labelled, idx, st, (_LabelK(name), stack))  #288 (line in Coconut source)

        if _coconut_case_match_check_2 is False:  #289 (line in Coconut source)
            if TYPE_CHECKING:  #289 (line in Coconut source)
                _coconut_case_match_to_2 = _coconut_case_match_to_2_orig  #289 (line in Coconut source)
                _coconut_match_set_name_repeated = _coconut_sentinel  #289 (line in Coconut source)
                repeated = _coconut_sentinel  #289 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_2, _Many):  #289 (line in Coconut source)
                _coconut_match_temp_43 = _coconut_match_data_fields(_coconut_case_match_to_2, _Many, '_Many', 1)  #289 (line in Coconut source)
                if _coconut_match_temp_43 is not None:  #289 (line in Coconut source)
                    _coconut_match_set_name_repeated = _coconut_match_temp_43[0]  #289 (line in Coconut source)
                    _coconut_case_match_check_2 = True  #289 (line in Coconut source)
            if _coconut_case_match_check_2:  #289 (line in Coconut source)
                repeated = _coconut_match_set_name_repeated  #289 (line in Coconut source)
            if _coconut_case_match_check_2 is True:  #289 (line in Coconut source)
                try:  #290 (line in Coconut source)
                    _coconut_tre_check_0 = _parse is _coconut_recursive_func_1  #290 (line in Coconut source)
                except _coconut.NameError:  #290 (line in Coconut source)
                    _coconut_tre_check_0 = False  #290 (line in Coconut source)
                if _coconut_tre_check_0:  #290 (line in Coconut source)
                    (node, idx, st, stack,) = (repeated, idx, st, (_ManyK(repeated, (), idx, st, _no_hints), stack),)  #290 (line in Coconut source)
                    continue  #290 (line in Coconut source)
                else:  #290 (line in Coconut source)
                    return _coconut_tail_call_of(_parse)(repeated, idx, st, (_ManyK(repeated, (), idx, st, _no_hints), stack))  #290 (line in Coconut source)

        if _coconut_case_match_check_2 is False:  #291 (line in Coconut source)
            if TYPE_CHECKING:  #291 (line in Coconut source)
                _coconut_case_match_to_2 = _coconut_case_match_to_2_orig  #291 (line in Coconut source)
                _coconut_match_set_name_thunk = _coconut_sentinel  #291 (line in Coconut source)
                thunk = _coconut_sentinel  #291 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_2, _Lazy):  #291 (line in Coconut source)
                _coconut_match_temp_44 = _coconut_match_data_fields(_coconut_case_match_to_2, _Lazy, '_Lazy', 1)  #291 (line in Coconut source)
                if _coconut_match_temp_44 is not None:  #291 (line in Coconut source)
                    _coconut_match_set_name_thunk = _coconut_match_temp_44[0]  #291 (line in Coconut source)
                    _coconut_case_match_check_2 = True  #291 (line in Coconut source)
            if _coconut_case_match_check_2:  #291 (line in Coconut source)
                thunk = _coconut_match_set_name_thunk  #291 (line in Coconut source)
            if _coconut_case_match_check_2 is True:  #291 (line in Coconut source)
                try:  #292 (line in Coconut source)
                    _coconut_tre_check_0 = _parse is _coconut_recursive_func_1  #292 (line in Coconut source)
                except _coconut.NameError:  #292 (line in Coconut source)
                    _coconut_tre_check_0 = False  #292 (line in Coconut source)
                if _coconut_tre_check_0:  #292 (line in Coconut source)
                    (node, idx, st, stack,) = (asParsec(thunk()), idx, st, stack,)  #292 (line in Coconut source)
                    continue  #292 (line in Coconut source)
                else:  #292 (line in Coconut source)
                    return _coconut_tail_call_of(_parse)(asParsec(thunk()), idx, st, stack)  #292 (line in Coconut source)

        if _coconut_case_match_check_2 is False:  #293 (line in Coconut source)
            if TYPE_CHECKING:  #293 (line in Coconut source)
                _coconut_case_match_to_2 = _coconut_case_match_to_2_orig  #293 (line in Coconut source)
                _coconut_match_set_name_inner = _coconut_sentinel  #293 (line in Coconut source)
                inner = _coconut_sentinel  #293 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_2, _Try):  #293 (line in Coconut source)
                _coconut_match_temp_45 = _coconut_match_data_fields(_coconut_case_match_to_2, _Try, '_Try', 1)  #293 (line in Coconut source)
                if _coconut_match_temp_45 is not None:  #293 (line in Coconut source)
                    _coconut_match_set_name_inner = _coconut_match_temp_45[0]  #293 (line in Coconut source)
                    _coconut_case_match_check_2 = True  #293 (line in Coconut source)
            if _coconut_case_match_check_2:  #293 (line in Coconut source)
                inner = _coconut_match_set_name_inner  #293 (line in Coconut source)
            if _coconut_case_match_check_2 is True:  #293 (line in Coconut source)
                try:  #294 (line in Coconut source)
                    _coconut_tre_check_0 = _parse is _coconut_recursive_func_1  #294 (line in Coconut source)
                except _coconut.NameError:  #294 (line in Coconut source)
                    _coconut_tre_check_0 = False  #294 (line in Coconut source)
                if _coconut_tre_check_0:  #294 (line in Coconut source)
                    (node, idx, st, stack,) = (inner, idx, st, (_TryK(idx, st), stack),)  #294 (line in Coconut source)
                    continue  #294 (line in Coconut source)
                else:  #294 (line in Coconut source)
                    return _coconut_tail_call_of(_parse)(inner, idx, st, (_TryK(idx, st), stack))  #294 (line in Coconut source)

        if _coconut_case_match_check_2 is False:  #295 (line in Coconut source)
            if TYPE_CHECKING:  #295 (line in Coconut source)
                _coconut_case_match_to_2 = _coconut_case_match_to_2_orig  #295 (line in Coconut source)
                _coconut_match_set_name_ahead = _coconut_sentinel  #295 (line in Coconut source)
                ahead = _coconut_sentinel  #295 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_2, _LookAhead):  #295 (line in Coconut source)
                _coconut_match_temp_46 = _coconut_match_data_fields(_coconut_case_match_to_2, _LookAhead, '_LookAhead', 1)  #295 (line in Coconut source)
                if _coconut_match_temp_46 is not None:  #295 (line in Coconut source)
                    _coconut_match_set_name_ahead = _coconut_match_temp_46[0]  #295 (line in Coconut source)
                    _coconut_case_match_check_2 = True  #295 (line in Coconut source)
            if _coconut_case_match_check_2:  #295 (line in Coconut source)
                ahead = _coconut_match_set_name_ahead  #295 (line in Coconut source)
            if _coconut_case_match_check_2 is True:  #295 (line in Coconut source)
                try:  #296 (line in Coconut source)
                    _coconut_tre_check_0 = _parse is _coconut_recursive_func_1  #296 (line in Coconut source)
                except _coconut.NameError:  #296 (line in Coconut source)
                    _coconut_tre_check_0 = False  #296 (line in Coconut source)
                if _coconut_tre_check_0:  #296 (line in Coconut source)
                    (node, idx, st, stack,) = (ahead, idx, st, (_LookAheadK(idx, st), stack),)  #296 (line in Coconut source)
                    continue  #296 (line in Coconut source)
                else:  #296 (line in Coconut source)
                    return _coconut_tail_call_of(_parse)(ahead, idx, st, (_LookAheadK(idx, st), stack))  #296 (line in Coconut source)

        if _coconut_case_match_check_2 is False:  #297 (line in Coconut source)
            if TYPE_CHECKING:  #297 (line in Coconut source)
                _coconut_case_match_to_2 = _coconut_case_match_to_2_orig  #297 (line in Coconut source)
                _coconut_match_set_name_unwanted = _coconut_sentinel  #297 (line in Coconut source)
                unwanted = _coconut_sentinel  #297 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_2, _NotFollowedBy):  #297 (line in Coconut source)
                _coconut_match_temp_47 = _coconut_match_data_fields(_coconut_case_match_to_2, _NotFollowedBy, '_NotFollowedBy', 1)  #297 (line in Coconut source)
                if _coconut_match_temp_47 is not None:  #297 (line in Coconut source)
                    _coconut_match_set_name_unwanted = _coconut_match_temp_47[0]  #297 (line in Coconut source)
                    _coconut_case_match_check_2 = True  #297 (line in Coconut source)
            if _coconut_case_match_check_2:  #297 (line in Coconut source)
                unwanted = _coconut_match_set_name_unwanted  #297 (line in Coconut source)
            if _coconut_case_match_check_2 is True:  #297 (line in Coconut source)
                try:  #298 (line in Coconut source)
                    _coconut_tre_check_0 = _parse is _coconut_recursive_func_1  #298 (line in Coconut source)
                except _coconut.NameError:  #298 (line in Coconut source)
                    _coconut_tre_check_0 = False  #298 (line in Coconut source)
                if _coconut_tre_check_0:  #298 (line in Coconut source)
                    (node, idx, st, stack,) = (unwanted, idx, st, (_NotFollowedByK(idx, st), stack),)  #298 (line in Coconut source)
                    continue  #298 (line in Coconut source)
                else:  #298 (line in Coconut source)
                    return _coconut_tail_call_of(_parse)(unwanted, idx, st, (_NotFollowedByK(idx, st), stack))  #298 (line in Coconut source)

        if _coconut_case_match_check_2 is False:  #299 (line in Coconut source)
            if TYPE_CHECKING:  #299 (line in Coconut source)
                _coconut_case_match_to_2 = _coconut_case_match_to_2_orig  #299 (line in Coconut source)
                _coconut_match_set_name_risky = _coconut_sentinel  #299 (line in Coconut source)
                _coconut_match_set_name_handler = _coconut_sentinel  #299 (line in Coconut source)
                risky = _coconut_sentinel  #299 (line in Coconut source)
                handler = _coconut_sentinel  #299 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_2, _Recover):  #299 (line in Coconut source)
                _coconut_match_temp_48 = _coconut_match_data_fields(_coconut_case_match_to_2, _Recover, '_Recover', 2)  #299 (line in Coconut source)
                if _coconut_match_temp_48 is not None:  #299 (line in Coconut source)
                    _coconut_match_set_name_risky = _coconut_match_temp_48[0]  #299 (line in Coconut source)
                    _coconut_match_set_name_handler = _coconut_match_temp_48[1]  #299 (line in Coconut source)
                    _coconut_case_match_check_2 = True  #299 (line in Coconut source)
            if _coconut_case_match_check_2:  #299 (line in Coconut source)
                risky = _coconut_match_set_name_risky  #299 (line in Coconut source)
                handler = _coconut_match_set_name_handler  #299 (line in Coconut source)
            if _coconut_case_match_check_2 is True:  #299 (line in Coconut source)
                try:  #300 (line in Coconut source)
                    _coconut_tre_check_0 = _parse is _coconut_recursive_func_1  #300 (line in Coconut source)
                except _coconut.NameError:  #300 (line in Coconut source)
                    _coconut_tre_check_0 = False  #300 (line in Coconut source)
                if _coconut_tre_check_0:  #300 (line in Coconut source)
                    (node, idx, st, stack,) = (risky, idx, st, (_RecoverK(handler), stack),)  #300 (line in Coconut source)
                    continue  #300 (line in Coconut source)
                else:  #300 (line in Coconut source)
                    return _coconut_tail_call_of(_parse)(risky, idx, st, (_RecoverK(handler), stack))  #300 (line in Coconut source)

        if _coconut_case_match_check_2 is False:  #301 (line in Coconut source)
            if TYPE_CHECKING:  #301 (line in Coconut source)
                _coconut_case_match_to_2 = _coconut_case_match_to_2_orig  #301 (line in Coconut source)
                _coconut_match_set_name_observed = _coconut_sentinel  #301 (line in Coconut source)
                observed = _coconut_sentinel  #301 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_2, _Observe):  #301 (line in Coconut source)
                _coconut_match_temp_49 = _coconut_match_data_fields(_coconut_case_match_to_2, _Observe, '_Observe', 1)  #301 (line in Coconut source)
                if _coconut_match_temp_49 is not None:  #301 (line in Coconut source)
                    _coconut_match_set_name_observed = _coconut_match_temp_49[0]  #301 (line in Coconut source)
                    _coconut_case_match_check_2 = True  #301 (line in Coconut source)
            if _coconut_case_match_check_2:  #301 (line in Coconut source)
                observed = _coconut_match_set_name_observed  #301 (line in Coconut source)
            if _coconut_case_match_check_2 is True:  #301 (line in Coconut source)
                try:  #302 (line in Coconut source)
                    _coconut_tre_check_0 = _parse is _coconut_recursive_func_1  #302 (line in Coconut source)
                except _coconut.NameError:  #302 (line in Coconut source)
                    _coconut_tre_check_0 = False  #302 (line in Coconut source)
                if _coconut_tre_check_0:  #302 (line in Coconut source)
                    (node, idx, st, stack,) = (observed, idx, st, (_ObserveK(), stack),)  #302 (line in Coconut source)
                    continue  #302 (line in Coconut source)
                else:  #302 (line in Coconut source)
                    return _coconut_tail_call_of(_parse)(observed, idx, st, (_ObserveK(), stack))  #302 (line in Coconut source)

        if _coconut_case_match_check_2 is False:  #303 (line in Coconut source)
            if TYPE_CHECKING:  #303 (line in Coconut source)
                _coconut_case_match_to_2 = _coconut_case_match_to_2_orig  #303 (line in Coconut source)
                _coconut_match_set_name_watched = _coconut_sentinel  #303 (line in Coconut source)
                _coconut_match_set_name_report = _coconut_sentinel  #303 (line in Coconut source)
                watched = _coconut_sentinel  #303 (line in Coconut source)
                report = _coconut_sentinel  #303 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_2, _Watch):  #303 (line in Coconut source)
                _coconut_match_temp_50 = _coconut_match_data_fields(_coconut_case_match_to_2, _Watch, '_Watch', 2)  #303 (line in Coconut source)
                if _coconut_match_temp_50 is not None:  #303 (line in Coconut source)
                    _coconut_match_set_name_watched = _coconut_match_temp_50[0]  #303 (line in Coconut source)
                    _coconut_match_set_name_report = _coconut_match_temp_50[1]  #303 (line in Coconut source)
                    _coconut_case_match_check_2 = True  #303 (line in Coconut source)
            if _coconut_case_match_check_2:  #303 (line in Coconut source)
                watched = _coconut_match_set_name_watched  #303 (line in Coconut source)
                report = _coconut_match_set_name_report  #303 (line in Coconut source)
            if _coconut_case_match_check_2 is True:  #303 (line in Coconut source)
                try:  #304 (line in Coconut source)
                    _coconut_tre_check_0 = _parse is _coconut_recursive_func_1  #304 (line in Coconut source)
                except _coconut.NameError:  #304 (line in Coconut source)
                    _coconut_tre_check_0 = False  #304 (line in Coconut source)
                if _coconut_tre_check_0:  #304 (line in Coconut source)
                    (node, idx, st, stack,) = (watched, idx, st, (_WatchK(report, idx, st), stack),)  #304 (line in Coconut source)
                    continue  #304 (line in Coconut source)
                else:  #304 (line in Coconut source)
                    return _coconut_tail_call_of(_parse)(watched, idx, st, (_WatchK(report, idx, st), stack))  #304 (line in Coconut source)



        if _coconut_case_match_check_2 is False:  #275 (line in Coconut source)
            if TYPE_CHECKING:  #275 (line in Coconut source)
                _coconut_case_match_to_2 = _coconut_case_match_to_2_orig  #275 (line in Coconut source)
                if _coconut.isinstance(_coconut_case_match_to_2, _Prim) or _coconut.isinstance(_coconut_case_match_to_2, _Bind) or _coconut.isinstance(_coconut_case_match_to_2, _Map) or _coconut.isinstance(_coconut_case_match_to_2, _Pure) or _coconut.isinstance(_coconut_case_match_to_2, _Alt) or _coconut.isinstance(_coconut_case_match_to_2, _Label) or _coconut.isinstance(_coconut_case_match_to_2, _Many) or _coconut.isinstance(_coconut_case_match_to_2, _Lazy) or _coconut.isinstance(_coconut_case_match_to_2, _Try) or _coconut.isinstance(_coconut_case_match_to_2, _LookAhead) or _coconut.isinstance(_coconut_case_match_to_2, _NotFollowedBy) or _coconut.isinstance(_coconut_case_match_to_2, _Recover) or _coconut.isinstance(_coconut_case_match_to_2, _Observe) or _coconut.isinstance(_coconut_case_match_to_2, _Watch):  #275 (line in Coconut source)
                    _coconut.match_already_handled()  #275 (line in Coconut source)
                else:  #275 (line in Coconut source)
                    _coconut.match_must_be_total(_coconut_case_match_to_2)  #275 (line in Coconut source)
                    _coconut.match_unhandled(_coconut_case_match_to_2)  #275 (line in Coconut source)
                try: assert not _coconut.isinstance(node, (_Prim, _Bind, _Map, _Pure, _Alt, _Label, _Many, _Lazy, _Try, _LookAhead, _NotFollowedBy, _Recover, _Observe, _Watch))  #275 (line in Coconut source)
                finally: pass  #275 (line in Coconut source)
        return None  #274 (line in Coconut source)
_coconut_recursive_func_1 = _parse  #274 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_parse)  #274 (line in Coconut source)


@_coconut_tco  #307 (line in Coconut source)
def _succeed(ok: _Ok, stack: _Stack) -> _Reply:  #307 (line in Coconut source)
    while True:  #307 (line in Coconut source)
        if not stack:  #308 (line in Coconut source)
            return ok  #309 (line in Coconut source)
        frame: _Frame = stack[0]  #310 (line in Coconut source)
        above = stack[1]  #311 (line in Coconut source)
        _coconut_case_match_to_3 = frame  #312 (line in Coconut source)
        _coconut_case_match_check_3 = False  # type: _coconut.bool  #313 (line in Coconut source)
        if TYPE_CHECKING:  #313 (line in Coconut source)
            _coconut_case_match_to_3_orig = _coconut_case_match_to_3  #313 (line in Coconut source)
            _coconut_match_set_name_func = _coconut_sentinel  #313 (line in Coconut source)
            func = _coconut_sentinel  #313 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_3, _BindK):  #313 (line in Coconut source)
            _coconut_match_temp_51 = _coconut_case_match_to_3 if _coconut_type(_coconut_case_match_to_3) is _BindK and _coconut.len(_coconut_case_match_to_3) == 1 else _coconut_match_data_fields(_coconut_case_match_to_3, _BindK, '_BindK', 1)  #313 (line in Coconut source)
            if _coconut_match_temp_51 is not None:  #313 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_match_temp_51[0]  #313 (line in Coconut source)
                _coconut_case_match_check_3 = True  #313 (line in Coconut source)
        if _coconut_case_match_check_3:  #313 (line in Coconut source)
            func = _coconut_match_set_name_func  #313 (line in Coconut source)
        if _coconut_case_match_check_3 is True:  #313 (line in Coconut source)
            return _coconut_tail_call_of(_parse)(asParsec(func(ok.value)), ok.index, ok.state, _then(ok.hints, ok.consumed, above))  #314 (line in Coconut source)
        if _coconut_case_match_check_3 is False:  #315 (line in Coconut source)
            if TYPE_CHECKING:  #315 (line in Coconut source)
                _coconut_case_match_to_3 = _coconut_case_match_to_3_orig  #315 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_sentinel  #315 (line in Coconut source)
                func = _coconut_sentinel  #315 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_3, _MapK):  #315 (line in Coconut source)
                _coconut_match_temp_52 = _coconut_case_match_to_3 if _coconut_type(_coconut_case_match_to_3) is _MapK and _coconut.len(_coconut_case_match_to_3) == 1 else _coconut_match_data_fields(_coconut_case_match_to_3, _MapK, '_MapK', 1)  #315 (line in Coconut source)
                if _coconut_match_temp_52 is not None:  #315 (line in Coconut source)
                    _coconut_match_set_name_func = _coconut_match_temp_52[0]  #315 (line in Coconut source)
                    _coconut_case_match_check_3 = True  #315 (line in Coconut source)
            if _coconut_case_match_check_3:  #315 (line in Coconut source)
                func = _coconut_match_set_name_func  #315 (line in Coconut source)
            if _coconut_case_match_check_3 is True:  #315 (line in Coconut source)
                try:  #316 (line in Coconut source)
                    _coconut_tre_check_0 = _succeed is _coconut_recursive_func_2  #316 (line in Coconut source)
                except _coconut.NameError:  #316 (line in Coconut source)
                    _coconut_tre_check_0 = False  #316 (line in Coconut source)
                if _coconut_tre_check_0:  #316 (line in Coconut source)
                    (ok, stack,) = (_Ok(func(ok.value), ok.index, ok.state, ok.hints, ok.consumed), above,)  #316 (line in Coconut source)
                    continue  #316 (line in Coconut source)
                else:  #316 (line in Coconut source)
                    return _coconut_tail_call_of(_succeed)(_Ok(func(ok.value), ok.index, ok.state, ok.hints, ok.consumed), above)  #316 (line in Coconut source)

        if _coconut_case_match_check_3 is False:  #317 (line in Coconut source)
            if TYPE_CHECKING:  #317 (line in Coconut source)
                _coconut_case_match_to_3 = _coconut_case_match_to_3_orig  #317 (line in Coconut source)
                _coconut_match_set_name_hints = _coconut_sentinel  #317 (line in Coconut source)
                _coconut_match_set_name_consumed = _coconut_sentinel  #317 (line in Coconut source)
                hints = _coconut_sentinel  #317 (line in Coconut source)
                consumed = _coconut_sentinel  #317 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_3, _ThenK):  #317 (line in Coconut source)
                _coconut_match_temp_53 = _coconut_case_match_to_3 if _coconut_type(_coconut_case_match_to_3) is _ThenK and _coconut.len(_coconut_case_match_to_3) == 2 else _coconut_match_data_fields(_coconut_case_match_to_3, _ThenK, '_ThenK', 2)  #317 (line in Coconut source)
                if _coconut_match_temp_53 is not None:  #317 (line in Coconut source)
                    _coconut_match_set_name_hints = _coconut_match_temp_53[0]  #317 (line in Coconut source)
                    _coconut_match_set_name_consumed = _coconut_match_temp_53[1]  #317 (line in Coconut source)
                    _coconut_case_match_check_3 = True  #317 (line in Coconut source)
            if _coconut_case_match_check_3:  #317 (line in Coconut source)
                hints = _coconut_match_set_name_hints  #317 (line in Coconut source)
                consumed = _coconut_match_set_name_consumed  #317 (line in Coconut source)
            if _coconut_case_match_check_3 is True:  #317 (line in Coconut source)
                try:  #318 (line in Coconut source)
                    _coconut_tre_check_0 = _succeed is _coconut_recursive_func_2  #318 (line in Coconut source)
                except _coconut.NameError:  #318 (line in Coconut source)
                    _coconut_tre_check_0 = False  #318 (line in Coconut source)
                if _coconut_tre_check_0:  #318 (line in Coconut source)
                    (ok, stack,) = (  #318 (line in Coconut source)
                        ok if ok.consumed else _Ok(ok.value, ok.index, ok.state, hints | ok.hints, consumed), above,)  #319 (line in Coconut source)
                    continue  #318 (line in Coconut source)
                else:  #318 (line in Coconut source)
                    return _coconut_tail_call_of(_succeed)(  #318 (line in Coconut source)
                        ok if ok.consumed else _Ok(ok.value, ok.index, ok.state, hints | ok.hints, consumed), above)  #319 (line in Coconut source)

        if _coconut_case_match_check_3 is False:  #321 (line in Coconut source)
            if TYPE_CHECKING:  #321 (line in Coconut source)
                _coconut_case_match_to_3 = _coconut_case_match_to_3_orig  #321 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_3, _AltK):  #321 (line in Coconut source)
                _coconut_match_temp_54 = _coconut_case_match_to_3 if _coconut_type(_coconut_case_match_to_3) is _AltK and _coconut.len(_coconut_case_match_to_3) == 3 else _coconut_match_data_fields(_coconut_case_match_to_3, _AltK, '_AltK', 3)  #321 (line in Coconut source)
                if _coconut_match_temp_54 is not None:  #321 (line in Coconut source)
                    _coconut_case_match_check_3 = True  #321 (line in Coconut source)
            if _coconut_case_match_check_3 is True:  #321 (line in Coconut source)
                try:  #322 (line in Coconut source)
                    _coconut_tre_check_0 = _succeed is _coconut_recursive_func_2  #322 (line in Coconut source)
                except _coconut.NameError:  #322 (line in Coconut source)
                    _coconut_tre_check_0 = False  #322 (line in Coconut source)
                if _coconut_tre_check_0:  #322 (line in Coconut source)
                    (ok, stack,) = (ok, above,)  #322 (line in Coconut source)
                    continue  #322 (line in Coconut source)
                else:  #322 (line in Coconut source)
                    return _coconut_tail_call_of(_succeed)(ok, above)  #322 (line in Coconut source)

        if _coconut_case_match_check_3 is False:  #323 (line in Coconut source)
            if TYPE_CHECKING:  #323 (line in Coconut source)
                _coconut_case_match_to_3 = _coconut_case_match_to_3_orig  #323 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_3, _TryK):  #323 (line in Coconut source)
                _coconut_match_temp_55 = _coconut_case_match_to_3 if _coconut_type(_coconut_case_match_to_3) is _TryK and _coconut.len(_coconut_case_match_to_3) == 2 else _coconut_match_data_fields(_coconut_case_match_to_3, _TryK, '_TryK', 2)  #323 (line in Coconut source)
                if _coconut_match_temp_55 is not None:  #323 (line in Coconut source)
                    _coconut_case_match_check_3 = True  #323 (line in Coconut source)
            if _coconut_case_match_check_3 is True:  #323 (line in Coconut source)
                try:  #324 (line in Coconut source)
                    _coconut_tre_check_0 = _succeed is _coconut_recursive_func_2  #324 (line in Coconut source)
                except _coconut.NameError:  #324 (line in Coconut source)
                    _coconut_tre_check_0 = False  #324 (line in Coconut source)
                if _coconut_tre_check_0:  #324 (line in Coconut source)
                    (ok, stack,) = (ok, above,)  #324 (line in Coconut source)
                    continue  #324 (line in Coconut source)
                else:  #324 (line in Coconut source)
                    return _coconut_tail_call_of(_succeed)(ok, above)  #324 (line in Coconut source)

        if _coconut_case_match_check_3 is False:  #325 (line in Coconut source)
            if TYPE_CHECKING:  #325 (line in Coconut source)
                _coconut_case_match_to_3 = _coconut_case_match_to_3_orig  #325 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_3, _RecoverK):  #325 (line in Coconut source)
                _coconut_match_temp_56 = _coconut_case_match_to_3 if _coconut_type(_coconut_case_match_to_3) is _RecoverK and _coconut.len(_coconut_case_match_to_3) == 1 else _coconut_match_data_fields(_coconut_case_match_to_3, _RecoverK, '_RecoverK', 1)  #325 (line in Coconut source)
                if _coconut_match_temp_56 is not None:  #325 (line in Coconut source)
                    _coconut_case_match_check_3 = True  #325 (line in Coconut source)
            if _coconut_case_match_check_3 is True:  #325 (line in Coconut source)
                try:  #326 (line in Coconut source)
                    _coconut_tre_check_0 = _succeed is _coconut_recursive_func_2  #326 (line in Coconut source)
                except _coconut.NameError:  #326 (line in Coconut source)
                    _coconut_tre_check_0 = False  #326 (line in Coconut source)
                if _coconut_tre_check_0:  #326 (line in Coconut source)
                    (ok, stack,) = (ok, above,)  #326 (line in Coconut source)
                    continue  #326 (line in Coconut source)
                else:  #326 (line in Coconut source)
                    return _coconut_tail_call_of(_succeed)(ok, above)  #326 (line in Coconut source)

        if _coconut_case_match_check_3 is False:  #327 (line in Coconut source)
            if TYPE_CHECKING:  #327 (line in Coconut source)
                _coconut_case_match_to_3 = _coconut_case_match_to_3_orig  #327 (line in Coconut source)
                _coconut_match_set_name_name = _coconut_sentinel  #327 (line in Coconut source)
                name = _coconut_sentinel  #327 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_3, _LabelK):  #327 (line in Coconut source)
                _coconut_match_temp_57 = _coconut_case_match_to_3 if _coconut_type(_coconut_case_match_to_3) is _LabelK and _coconut.len(_coconut_case_match_to_3) == 1 else _coconut_match_data_fields(_coconut_case_match_to_3, _LabelK, '_LabelK', 1)  #327 (line in Coconut source)
                if _coconut_match_temp_57 is not None:  #327 (line in Coconut source)
                    _coconut_match_set_name_name = _coconut_match_temp_57[0]  #327 (line in Coconut source)
                    _coconut_case_match_check_3 = True  #327 (line in Coconut source)
            if _coconut_case_match_check_3:  #327 (line in Coconut source)
                name = _coconut_match_set_name_name  #327 (line in Coconut source)
            if _coconut_case_match_check_3 is True:  #327 (line in Coconut source)
                relabel = ok.hints and (not name or not ok.consumed)  #328 (line in Coconut source)
                try:  #329 (line in Coconut source)
                    _coconut_tre_check_0 = _succeed is _coconut_recursive_func_2  #329 (line in Coconut source)
                except _coconut.NameError:  #329 (line in Coconut source)
                    _coconut_tre_check_0 = False  #329 (line in Coconut source)
                if _coconut_tre_check_0:  #329 (line in Coconut source)
                    (ok, stack,) = (ok._replace(hints=_coconut.frozenset([Label(name)]) if name else _no_hints) if relabel else ok, above,)  #329 (line in Coconut source)
                    continue  #329 (line in Coconut source)
                else:  #329 (line in Coconut source)
                    return _coconut_tail_call_of(_succeed)(ok._replace(hints=_coconut.frozenset([Label(name)]) if name else _no_hints) if relabel else ok, above)  #329 (line in Coconut source)

        if _coconut_case_match_check_3 is False:  #330 (line in Coconut source)
            if TYPE_CHECKING:  #330 (line in Coconut source)
                _coconut_case_match_to_3 = _coconut_case_match_to_3_orig  #330 (line in Coconut source)
                _coconut_match_set_name_repeated = _coconut_sentinel  #330 (line in Coconut source)
                _coconut_match_set_name_items = _coconut_sentinel  #330 (line in Coconut source)
                repeated = _coconut_sentinel  #330 (line in Coconut source)
                items = _coconut_sentinel  #330 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_3, _ManyK):  #330 (line in Coconut source)
                _coconut_match_temp_58 = _coconut_case_match_to_3 if _coconut_type(_coconut_case_match_to_3) is _ManyK and _coconut.len(_coconut_case_match_to_3) == 5 else _coconut_match_data_fields(_coconut_case_match_to_3, _ManyK, '_ManyK', 5)  #330 (line in Coconut source)
                if _coconut_match_temp_58 is not None:  #330 (line in Coconut source)
                    _coconut_match_set_name_repeated = _coconut_match_temp_58[0]  #330 (line in Coconut source)
                    _coconut_match_set_name_items = _coconut_match_temp_58[1]  #330 (line in Coconut source)
                    _coconut_case_match_check_3 = True  #330 (line in Coconut source)
            if _coconut_case_match_check_3:  #330 (line in Coconut source)
                repeated = _coconut_match_set_name_repeated  #330 (line in Coconut source)
                items = _coconut_match_set_name_items  #330 (line in Coconut source)
            if _coconut_case_match_check_3 is True:  #330 (line in Coconut source)
                if not ok.consumed:  #331 (line in Coconut source)
                    raise ValueError("Text.Megaparsec: many is applied to a parser that succeeds without consuming input")  #332 (line in Coconut source)
                return _coconut_tail_call_of(_parse)(  #333 (line in Coconut source)
                    repeated,  #334 (line in Coconut source)
                    ok.index,  #335 (line in Coconut source)
                    ok.state,  #336 (line in Coconut source)
                    (_ManyK(repeated, (ok.value, items), ok.index, ok.state, ok.hints), above))  #337 (line in Coconut source)
        if _coconut_case_match_check_3 is False:  #339 (line in Coconut source)
            if TYPE_CHECKING:  #339 (line in Coconut source)
                _coconut_case_match_to_3 = _coconut_case_match_to_3_orig  #339 (line in Coconut source)
                _coconut_match_set_name_err = _coconut_sentinel  #339 (line in Coconut source)
                err = _coconut_sentinel  #339 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_3, _OrElseK):  #339 (line in Coconut source)
                _coconut_match_temp_59 = _coconut_case_match_to_3 if _coconut_type(_coconut_case_match_to_3) is _OrElseK and _coconut.len(_coconut_case_match_to_3) == 4 else _coconut_match_data_fields(_coconut_case_match_to_3, _OrElseK, '_OrElseK', 4)  #339 (line in Coconut source)
                if _coconut_match_temp_59 is not None:  #339 (line in Coconut source)
                    _coconut_match_set_name_err = _coconut_match_temp_59[0]  #339 (line in Coconut source)
                    _coconut_case_match_check_3 = True  #339 (line in Coconut source)
            if _coconut_case_match_check_3:  #339 (line in Coconut source)
                err = _coconut_match_set_name_err  #339 (line in Coconut source)
            if _coconut_case_match_check_3 is True:  #339 (line in Coconut source)
                try:  #340 (line in Coconut source)
                    _coconut_tre_check_0 = _succeed is _coconut_recursive_func_2  #340 (line in Coconut source)
                except _coconut.NameError:  #340 (line in Coconut source)
                    _coconut_tre_check_0 = False  #340 (line in Coconut source)
                if _coconut_tre_check_0:  #340 (line in Coconut source)
                    (ok, stack,) = (  #340 (line in Coconut source)
                        ok if ok.consumed  #341 (line in Coconut source)
                        else ok._replace(hints=_to_hints(err, ok.index + ok.state.shift) | ok.hints),  #342 (line in Coconut source)
                        above,)  #343 (line in Coconut source)
                    continue  #340 (line in Coconut source)
                else:  #340 (line in Coconut source)
                    return _coconut_tail_call_of(_succeed)(  #340 (line in Coconut source)
                        ok if ok.consumed  #341 (line in Coconut source)
                        else ok._replace(hints=_to_hints(err, ok.index + ok.state.shift) | ok.hints),  #342 (line in Coconut source)
                        above)  #343 (line in Coconut source)

        if _coconut_case_match_check_3 is False:  #345 (line in Coconut source)
            if TYPE_CHECKING:  #345 (line in Coconut source)
                _coconut_case_match_to_3 = _coconut_case_match_to_3_orig  #345 (line in Coconut source)
                _coconut_match_set_name_start = _coconut_sentinel  #345 (line in Coconut source)
                _coconut_match_set_name_st = _coconut_sentinel  #345 (line in Coconut source)
                start = _coconut_sentinel  #345 (line in Coconut source)
                st = _coconut_sentinel  #345 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_3, _LookAheadK):  #345 (line in Coconut source)
                _coconut_match_temp_60 = _coconut_case_match_to_3 if _coconut_type(_coconut_case_match_to_3) is _LookAheadK and _coconut.len(_coconut_case_match_to_3) == 2 else _coconut_match_data_fields(_coconut_case_match_to_3, _LookAheadK, '_LookAheadK', 2)  #345 (line in Coconut source)
                if _coconut_match_temp_60 is not None:  #345 (line in Coconut source)
                    _coconut_match_set_name_start = _coconut_match_temp_60[0]  #345 (line in Coconut source)
                    _coconut_match_set_name_st = _coconut_match_temp_60[1]  #345 (line in Coconut source)
                    _coconut_case_match_check_3 = True  #345 (line in Coconut source)
            if _coconut_case_match_check_3:  #345 (line in Coconut source)
                start = _coconut_match_set_name_start  #345 (line in Coconut source)
                st = _coconut_match_set_name_st  #345 (line in Coconut source)
            if _coconut_case_match_check_3 is True:  #345 (line in Coconut source)
                try:  #346 (line in Coconut source)
                    _coconut_tre_check_0 = _succeed is _coconut_recursive_func_2  #346 (line in Coconut source)
                except _coconut.NameError:  #346 (line in Coconut source)
                    _coconut_tre_check_0 = False  #346 (line in Coconut source)
                if _coconut_tre_check_0:  #346 (line in Coconut source)
                    (ok, stack,) = (_Ok(ok.value, start, st, _no_hints, False), above,)  #346 (line in Coconut source)
                    continue  #346 (line in Coconut source)
                else:  #346 (line in Coconut source)
                    return _coconut_tail_call_of(_succeed)(_Ok(ok.value, start, st, _no_hints, False), above)  #346 (line in Coconut source)

        if _coconut_case_match_check_3 is False:  #347 (line in Coconut source)
            if TYPE_CHECKING:  #347 (line in Coconut source)
                _coconut_case_match_to_3 = _coconut_case_match_to_3_orig  #347 (line in Coconut source)
                _coconut_match_set_name_start = _coconut_sentinel  #347 (line in Coconut source)
                _coconut_match_set_name_st = _coconut_sentinel  #347 (line in Coconut source)
                start = _coconut_sentinel  #347 (line in Coconut source)
                st = _coconut_sentinel  #347 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_3, _NotFollowedByK):  #347 (line in Coconut source)
                _coconut_match_temp_61 = _coconut_case_match_to_3 if _coconut_type(_coconut_case_match_to_3) is _NotFollowedByK and _coconut.len(_coconut_case_match_to_3) == 2 else _coconut_match_data_fields(_coconut_case_match_to_3, _NotFollowedByK, '_NotFollowedByK', 2)  #347 (line in Coconut source)
                if _coconut_match_temp_61 is not None:  #347 (line in Coconut source)
                    _coconut_match_set_name_start = _coconut_match_temp_61[0]  #347 (line in Coconut source)
                    _coconut_match_set_name_st = _coconut_match_temp_61[1]  #347 (line in Coconut source)
                    _coconut_case_match_check_3 = True  #347 (line in Coconut source)
            if _coconut_case_match_check_3:  #347 (line in Coconut source)
                start = _coconut_match_set_name_start  #347 (line in Coconut source)
                st = _coconut_match_set_name_st  #347 (line in Coconut source)
            if _coconut_case_match_check_3 is True:  #347 (line in Coconut source)
                return _coconut_tail_call_of(_fail)(_failed(st, start, Just(_item_at(st, start)), _no_hints), above)  #348 (line in Coconut source)
        if _coconut_case_match_check_3 is False:  #349 (line in Coconut source)
            if TYPE_CHECKING:  #349 (line in Coconut source)
                _coconut_case_match_to_3 = _coconut_case_match_to_3_orig  #349 (line in Coconut source)
                _coconut_match_set_name_failed = _coconut_sentinel  #349 (line in Coconut source)
                failed = _coconut_sentinel  #349 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_3, _RecoveringK):  #349 (line in Coconut source)
                _coconut_match_temp_62 = _coconut_case_match_to_3 if _coconut_type(_coconut_case_match_to_3) is _RecoveringK and _coconut.len(_coconut_case_match_to_3) == 1 else _coconut_match_data_fields(_coconut_case_match_to_3, _RecoveringK, '_RecoveringK', 1)  #349 (line in Coconut source)
                if _coconut_match_temp_62 is not None:  #349 (line in Coconut source)
                    _coconut_match_set_name_failed = _coconut_match_temp_62[0]  #349 (line in Coconut source)
                    _coconut_case_match_check_3 = True  #349 (line in Coconut source)
            if _coconut_case_match_check_3:  #349 (line in Coconut source)
                failed = _coconut_match_set_name_failed  #349 (line in Coconut source)
            if _coconut_case_match_check_3 is True:  #349 (line in Coconut source)
                try:  #350 (line in Coconut source)
                    _coconut_tre_check_0 = _succeed is _coconut_recursive_func_2  #350 (line in Coconut source)
                except _coconut.NameError:  #350 (line in Coconut source)
                    _coconut_tre_check_0 = False  #350 (line in Coconut source)
                if _coconut_tre_check_0:  #350 (line in Coconut source)
                    (ok, stack,) = (  #350 (line in Coconut source)
                        ok._replace(  #351 (line in Coconut source)
                            hints=(  #352 (line in Coconut source)
                                _no_hints if ok.consumed and failed.consumed  #353 (line in Coconut source)
                                else _to_hints(failed.err, ok.index + ok.state.shift))),  #354 (line in Coconut source)
                        above,)  #357 (line in Coconut source)
                    continue  #350 (line in Coconut source)
                else:  #350 (line in Coconut source)
                    return _coconut_tail_call_of(_succeed)(  #350 (line in Coconut source)
                        ok._replace(  #351 (line in Coconut source)
                            hints=(  #352 (line in Coconut source)
                                _no_hints if ok.consumed and failed.consumed  #353 (line in Coconut source)
                                else _to_hints(failed.err, ok.index + ok.state.shift))),  #354 (line in Coconut source)
                        above)  #357 (line in Coconut source)

        if _coconut_case_match_check_3 is False:  #359 (line in Coconut source)
            if TYPE_CHECKING:  #359 (line in Coconut source)
                _coconut_case_match_to_3 = _coconut_case_match_to_3_orig  #359 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_3, _ObserveK):  #359 (line in Coconut source)
                _coconut_match_temp_63 = _coconut_case_match_to_3 if _coconut_type(_coconut_case_match_to_3) is _ObserveK and _coconut.len(_coconut_case_match_to_3) == 0 else _coconut_match_data_fields(_coconut_case_match_to_3, _ObserveK, '_ObserveK', 0)  #359 (line in Coconut source)
                if _coconut_match_temp_63 is not None:  #359 (line in Coconut source)
                    _coconut_case_match_check_3 = True  #359 (line in Coconut source)
            if _coconut_case_match_check_3 is True:  #359 (line in Coconut source)
                try:  #360 (line in Coconut source)
                    _coconut_tre_check_0 = _succeed is _coconut_recursive_func_2  #360 (line in Coconut source)
                except _coconut.NameError:  #360 (line in Coconut source)
                    _coconut_tre_check_0 = False  #360 (line in Coconut source)
                if _coconut_tre_check_0:  #360 (line in Coconut source)
                    (ok, stack,) = (ok._replace(value=Right(ok.value)), above,)  #360 (line in Coconut source)
                    continue  #360 (line in Coconut source)
                else:  #360 (line in Coconut source)
                    return _coconut_tail_call_of(_succeed)(ok._replace(value=Right(ok.value)), above)  #360 (line in Coconut source)

        if _coconut_case_match_check_3 is False:  #361 (line in Coconut source)
            if TYPE_CHECKING:  #361 (line in Coconut source)
                _coconut_case_match_to_3 = _coconut_case_match_to_3_orig  #361 (line in Coconut source)
                _coconut_match_set_name_report = _coconut_sentinel  #361 (line in Coconut source)
                _coconut_match_set_name_start = _coconut_sentinel  #361 (line in Coconut source)
                _coconut_match_set_name_st = _coconut_sentinel  #361 (line in Coconut source)
                report = _coconut_sentinel  #361 (line in Coconut source)
                start = _coconut_sentinel  #361 (line in Coconut source)
                st = _coconut_sentinel  #361 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_3, _WatchK):  #361 (line in Coconut source)
                _coconut_match_temp_64 = _coconut_case_match_to_3 if _coconut_type(_coconut_case_match_to_3) is _WatchK and _coconut.len(_coconut_case_match_to_3) == 3 else _coconut_match_data_fields(_coconut_case_match_to_3, _WatchK, '_WatchK', 3)  #361 (line in Coconut source)
                if _coconut_match_temp_64 is not None:  #361 (line in Coconut source)
                    _coconut_match_set_name_report = _coconut_match_temp_64[0]  #361 (line in Coconut source)
                    _coconut_match_set_name_start = _coconut_match_temp_64[1]  #361 (line in Coconut source)
                    _coconut_match_set_name_st = _coconut_match_temp_64[2]  #361 (line in Coconut source)
                    _coconut_case_match_check_3 = True  #361 (line in Coconut source)
            if _coconut_case_match_check_3:  #361 (line in Coconut source)
                report = _coconut_match_set_name_report  #361 (line in Coconut source)
                start = _coconut_match_set_name_start  #361 (line in Coconut source)
                st = _coconut_match_set_name_st  #361 (line in Coconut source)
            if _coconut_case_match_check_3 is True:  #361 (line in Coconut source)
                report(st, start, ok)  #362 (line in Coconut source)
                try:  #363 (line in Coconut source)
                    _coconut_tre_check_0 = _succeed is _coconut_recursive_func_2  #363 (line in Coconut source)
                except _coconut.NameError:  #363 (line in Coconut source)
                    _coconut_tre_check_0 = False  #363 (line in Coconut source)
                if _coconut_tre_check_0:  #363 (line in Coconut source)
                    (ok, stack,) = (ok, above,)  #363 (line in Coconut source)
                    continue  #363 (line in Coconut source)
                else:  #363 (line in Coconut source)
                    return _coconut_tail_call_of(_succeed)(ok, above)  #363 (line in Coconut source)



        if _coconut_case_match_check_3 is False:  #312 (line in Coconut source)
            if TYPE_CHECKING:  #312 (line in Coconut source)
                _coconut_case_match_to_3 = _coconut_case_match_to_3_orig  #312 (line in Coconut source)
                if _coconut.isinstance(_coconut_case_match_to_3, _BindK) or _coconut.isinstance(_coconut_case_match_to_3, _MapK) or _coconut.isinstance(_coconut_case_match_to_3, _ThenK) or _coconut.isinstance(_coconut_case_match_to_3, _AltK) or _coconut.isinstance(_coconut_case_match_to_3, _TryK) or _coconut.isinstance(_coconut_case_match_to_3, _RecoverK) or _coconut.isinstance(_coconut_case_match_to_3, _LabelK) or _coconut.isinstance(_coconut_case_match_to_3, _ManyK) or _coconut.isinstance(_coconut_case_match_to_3, _OrElseK) or _coconut.isinstance(_coconut_case_match_to_3, _LookAheadK) or _coconut.isinstance(_coconut_case_match_to_3, _NotFollowedByK) or _coconut.isinstance(_coconut_case_match_to_3, _RecoveringK) or _coconut.isinstance(_coconut_case_match_to_3, _ObserveK) or _coconut.isinstance(_coconut_case_match_to_3, _WatchK):  #312 (line in Coconut source)
                    _coconut.match_already_handled()  #312 (line in Coconut source)
                else:  #312 (line in Coconut source)
                    _coconut.match_must_be_total(_coconut_case_match_to_3)  #312 (line in Coconut source)
                    _coconut.match_unhandled(_coconut_case_match_to_3)  #312 (line in Coconut source)
                try: assert not _coconut.isinstance(frame, (_BindK, _MapK, _ThenK, _AltK, _TryK, _RecoverK, _LabelK, _ManyK, _OrElseK, _LookAheadK, _NotFollowedByK, _RecoveringK, _ObserveK, _WatchK))  #312 (line in Coconut source)
                finally: pass  #312 (line in Coconut source)
        return None  #307 (line in Coconut source)
_coconut_recursive_func_2 = _succeed  #307 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_succeed)  #307 (line in Coconut source)


def _then(hints: _Hints, consumed: bool, stack: _Stack) -> _Stack:  #366 (line in Coconut source)
    """
    The stack for what comes after a parser with these hints. Consecutive
    frames are combined into one, so a long chain of binds takes constant space.
    """  #370 (line in Coconut source)
    if stack and (isinstance)(stack[0], _ThenK):  #371 (line in Coconut source)
        above, rest = stack  #372 (line in Coconut source)
        return (_ThenK(hints if consumed else above.hints | hints, consumed or above.consumed), rest)  #373 (line in Coconut source)
    return (_ThenK(hints, consumed), stack) if hints or consumed else stack  #374 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_then)  #366 (line in Coconut source)


@_coconut_tco  #377 (line in Coconut source)
def _fail(failed: _Failed, stack: _Stack) -> _Reply:  #377 (line in Coconut source)
    while True:  #377 (line in Coconut source)
        if not stack:  #378 (line in Coconut source)
            return failed  #379 (line in Coconut source)
        frame: _Frame = stack[0]  #380 (line in Coconut source)
        above = stack[1]  #381 (line in Coconut source)
        _coconut_case_match_to_4 = frame  #382 (line in Coconut source)
        _coconut_case_match_check_4 = False  # type: _coconut.bool  #383 (line in Coconut source)
        if TYPE_CHECKING:  #383 (line in Coconut source)
            _coconut_case_match_to_4_orig = _coconut_case_match_to_4  #383 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_4, _BindK):  #383 (line in Coconut source)
            _coconut_match_temp_65 = _coconut_case_match_to_4 if _coconut_type(_coconut_case_match_to_4) is _BindK and _coconut.len(_coconut_case_match_to_4) == 1 else _coconut_match_data_fields(_coconut_case_match_to_4, _BindK, '_BindK', 1)  #383 (line in Coconut source)
            if _coconut_match_temp_65 is not None:  #383 (line in Coconut source)
                _coconut_case_match_check_4 = True  #383 (line in Coconut source)
        if _coconut_case_match_check_4 is True:  #383 (line in Coconut source)
            try:  #384 (line in Coconut source)
                _coconut_tre_check_0 = _fail is _coconut_recursive_func_3  #384 (line in Coconut source)
            except _coconut.NameError:  #384 (line in Coconut source)
                _coconut_tre_check_0 = False  #384 (line in Coconut source)
            if _coconut_tre_check_0:  #384 (line in Coconut source)
                (failed, stack,) = (failed, above,)  #384 (line in Coconut source)
                continue  #384 (line in Coconut source)
            else:  #384 (line in Coconut source)
                return _coconut_tail_call_of(_fail)(failed, above)  #384 (line in Coconut source)

        if _coconut_case_match_check_4 is False:  #385 (line in Coconut source)
            if TYPE_CHECKING:  #385 (line in Coconut source)
                _coconut_case_match_to_4 = _coconut_case_match_to_4_orig  #385 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_4, _MapK):  #385 (line in Coconut source)
                _coconut_match_temp_66 = _coconut_case_match_to_4 if _coconut_type(_coconut_case_match_to_4) is _MapK and _coconut.len(_coconut_case_match_to_4) == 1 else _coconut_match_data_fields(_coconut_case_match_to_4, _MapK, '_MapK', 1)  #385 (line in Coconut source)
                if _coconut_match_temp_66 is not None:  #385 (line in Coconut source)
                    _coconut_case_match_check_4 = True  #385 (line in Coconut source)
            if _coconut_case_match_check_4 is True:  #385 (line in Coconut source)
                try:  #386 (line in Coconut source)
                    _coconut_tre_check_0 = _fail is _coconut_recursive_func_3  #386 (line in Coconut source)
                except _coconut.NameError:  #386 (line in Coconut source)
                    _coconut_tre_check_0 = False  #386 (line in Coconut source)
                if _coconut_tre_check_0:  #386 (line in Coconut source)
                    (failed, stack,) = (failed, above,)  #386 (line in Coconut source)
                    continue  #386 (line in Coconut source)
                else:  #386 (line in Coconut source)
                    return _coconut_tail_call_of(_fail)(failed, above)  #386 (line in Coconut source)

        if _coconut_case_match_check_4 is False:  #387 (line in Coconut source)
            if TYPE_CHECKING:  #387 (line in Coconut source)
                _coconut_case_match_to_4 = _coconut_case_match_to_4_orig  #387 (line in Coconut source)
                _coconut_match_set_name_hints = _coconut_sentinel  #387 (line in Coconut source)
                _coconut_match_set_name_consumed = _coconut_sentinel  #387 (line in Coconut source)
                hints = _coconut_sentinel  #387 (line in Coconut source)
                consumed = _coconut_sentinel  #387 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_4, _ThenK):  #387 (line in Coconut source)
                _coconut_match_temp_67 = _coconut_case_match_to_4 if _coconut_type(_coconut_case_match_to_4) is _ThenK and _coconut.len(_coconut_case_match_to_4) == 2 else _coconut_match_data_fields(_coconut_case_match_to_4, _ThenK, '_ThenK', 2)  #387 (line in Coconut source)
                if _coconut_match_temp_67 is not None:  #387 (line in Coconut source)
                    _coconut_match_set_name_hints = _coconut_match_temp_67[0]  #387 (line in Coconut source)
                    _coconut_match_set_name_consumed = _coconut_match_temp_67[1]  #387 (line in Coconut source)
                    _coconut_case_match_check_4 = True  #387 (line in Coconut source)
            if _coconut_case_match_check_4:  #387 (line in Coconut source)
                hints = _coconut_match_set_name_hints  #387 (line in Coconut source)
                consumed = _coconut_match_set_name_consumed  #387 (line in Coconut source)
            if _coconut_case_match_check_4 is True:  #387 (line in Coconut source)
                try:  #388 (line in Coconut source)
                    _coconut_tre_check_0 = _fail is _coconut_recursive_func_3  #388 (line in Coconut source)
                except _coconut.NameError:  #388 (line in Coconut source)
                    _coconut_tre_check_0 = False  #388 (line in Coconut source)
                if _coconut_tre_check_0:  #388 (line in Coconut source)
                    (failed, stack,) = (  #388 (line in Coconut source)
                        failed if failed.consumed  #389 (line in Coconut source)
                        else _Failed(_with_hints(hints, failed.err), failed.index, failed.state, consumed),  #390 (line in Coconut source)
                        above,)  #391 (line in Coconut source)
                    continue  #388 (line in Coconut source)
                else:  #388 (line in Coconut source)
                    return _coconut_tail_call_of(_fail)(  #388 (line in Coconut source)
                        failed if failed.consumed  #389 (line in Coconut source)
                        else _Failed(_with_hints(hints, failed.err), failed.index, failed.state, consumed),  #390 (line in Coconut source)
                        above)  #391 (line in Coconut source)

        if _coconut_case_match_check_4 is False:  #393 (line in Coconut source)
            if TYPE_CHECKING:  #393 (line in Coconut source)
                _coconut_case_match_to_4 = _coconut_case_match_to_4_orig  #393 (line in Coconut source)
                _coconut_match_set_name_right = _coconut_sentinel  #393 (line in Coconut source)
                _coconut_match_set_name_start = _coconut_sentinel  #393 (line in Coconut source)
                _coconut_match_set_name_st = _coconut_sentinel  #393 (line in Coconut source)
                right = _coconut_sentinel  #393 (line in Coconut source)
                start = _coconut_sentinel  #393 (line in Coconut source)
                st = _coconut_sentinel  #393 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_4, _AltK):  #393 (line in Coconut source)
                _coconut_match_temp_68 = _coconut_case_match_to_4 if _coconut_type(_coconut_case_match_to_4) is _AltK and _coconut.len(_coconut_case_match_to_4) == 3 else _coconut_match_data_fields(_coconut_case_match_to_4, _AltK, '_AltK', 3)  #393 (line in Coconut source)
                if _coconut_match_temp_68 is not None:  #393 (line in Coconut source)
                    _coconut_match_set_name_right = _coconut_match_temp_68[0]  #393 (line in Coconut source)
                    _coconut_match_set_name_start = _coconut_match_temp_68[1]  #393 (line in Coconut source)
                    _coconut_match_set_name_st = _coconut_match_temp_68[2]  #393 (line in Coconut source)
                    _coconut_case_match_check_4 = True  #393 (line in Coconut source)
            if _coconut_case_match_check_4:  #393 (line in Coconut source)
                right = _coconut_match_set_name_right  #393 (line in Coconut source)
                start = _coconut_match_set_name_start  #393 (line in Coconut source)
                st = _coconut_match_set_name_st  #393 (line in Coconut source)
            if _coconut_case_match_check_4 is True:  #393 (line in Coconut source)
                if failed.consumed:  #394 (line in Coconut source)
                    try:  #395 (line in Coconut source)
                        _coconut_tre_check_0 = _fail is _coconut_recursive_func_3  #395 (line in Coconut source)
                    except _coconut.NameError:  #395 (line in Coconut source)
                        _coconut_tre_check_0 = False  #395 (line in Coconut source)
                    if _coconut_tre_check_0:  #395 (line in Coconut source)
                        (failed, stack,) = (failed, above,)  #395 (line in Coconut source)
                        continue  #395 (line in Coconut source)
                    else:  #395 (line in Coconut source)
                        return _coconut_tail_call_of(_fail)(failed, above)  #395 (line in Coconut source)

                return _coconut_tail_call_of(_parse)(  #396 (line in Coconut source)
                    right, start, st, (_OrElseK(failed.err, failed.index, failed.state, start + st.shift), above))  #397 (line in Coconut source)
        if _coconut_case_match_check_4 is False:  #399 (line in Coconut source)
            if TYPE_CHECKING:  #399 (line in Coconut source)
                _coconut_case_match_to_4 = _coconut_case_match_to_4_orig  #399 (line in Coconut source)
                _coconut_match_set_name_name = _coconut_sentinel  #399 (line in Coconut source)
                name = _coconut_sentinel  #399 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_4, _LabelK):  #399 (line in Coconut source)
                _coconut_match_temp_69 = _coconut_case_match_to_4 if _coconut_type(_coconut_case_match_to_4) is _LabelK and _coconut.len(_coconut_case_match_to_4) == 1 else _coconut_match_data_fields(_coconut_case_match_to_4, _LabelK, '_LabelK', 1)  #399 (line in Coconut source)
                if _coconut_match_temp_69 is not None:  #399 (line in Coconut source)
                    _coconut_match_set_name_name = _coconut_match_temp_69[0]  #399 (line in Coconut source)
                    _coconut_case_match_check_4 = True  #399 (line in Coconut source)
            if _coconut_case_match_check_4:  #399 (line in Coconut source)
                name = _coconut_match_set_name_name  #399 (line in Coconut source)
            if _coconut_case_match_check_4 is True:  #399 (line in Coconut source)
                try:  #400 (line in Coconut source)
                    _coconut_tre_check_0 = _fail is _coconut_recursive_func_3  #400 (line in Coconut source)
                except _coconut.NameError:  #400 (line in Coconut source)
                    _coconut_tre_check_0 = False  #400 (line in Coconut source)
                if _coconut_tre_check_0:  #400 (line in Coconut source)
                    (failed, stack,) = (failed if failed.consumed else failed._replace(err=_relabel(name, failed.err)), above,)  #400 (line in Coconut source)
                    continue  #400 (line in Coconut source)
                else:  #400 (line in Coconut source)
                    return _coconut_tail_call_of(_fail)(failed if failed.consumed else failed._replace(err=_relabel(name, failed.err)), above)  #400 (line in Coconut source)

        if _coconut_case_match_check_4 is False:  #401 (line in Coconut source)
            if TYPE_CHECKING:  #401 (line in Coconut source)
                _coconut_case_match_to_4 = _coconut_case_match_to_4_orig  #401 (line in Coconut source)
                _coconut_match_set_name_err = _coconut_sentinel  #401 (line in Coconut source)
                _coconut_match_set_name_index = _coconut_sentinel  #401 (line in Coconut source)
                _coconut_match_set_name_st = _coconut_sentinel  #401 (line in Coconut source)
                _coconut_match_set_name_start = _coconut_sentinel  #401 (line in Coconut source)
                err = _coconut_sentinel  #401 (line in Coconut source)
                index = _coconut_sentinel  #401 (line in Coconut source)
                st = _coconut_sentinel  #401 (line in Coconut source)
                start = _coconut_sentinel  #401 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_4, _OrElseK):  #401 (line in Coconut source)
                _coconut_match_temp_70 = _coconut_case_match_to_4 if _coconut_type(_coconut_case_match_to_4) is _OrElseK and _coconut.len(_coconut_case_match_to_4) == 4 else _coconut_match_data_fields(_coconut_case_match_to_4, _OrElseK, '_OrElseK', 4)  #401 (line in Coconut source)
                if _coconut_match_temp_70 is not None:  #401 (line in Coconut source)
                    _coconut_match_set_name_err = _coconut_match_temp_70[0]  #401 (line in Coconut source)
                    _coconut_match_set_name_index = _coconut_match_temp_70[1]  #401 (line in Coconut source)
                    _coconut_match_set_name_st = _coconut_match_temp_70[2]  #401 (line in Coconut source)
                    _coconut_match_set_name_start = _coconut_match_temp_70[3]  #401 (line in Coconut source)
                    _coconut_case_match_check_4 = True  #401 (line in Coconut source)
            if _coconut_case_match_check_4:  #401 (line in Coconut source)
                err = _coconut_match_set_name_err  #401 (line in Coconut source)
                index = _coconut_match_set_name_index  #401 (line in Coconut source)
                st = _coconut_match_set_name_st  #401 (line in Coconut source)
                start = _coconut_match_set_name_start  #401 (line in Coconut source)
            if _coconut_case_match_check_4 is True:  #401 (line in Coconut source)
                further = index + st.shift > failed.index + failed.state.shift  #402 (line in Coconut source)
                try:  #403 (line in Coconut source)
                    _coconut_tre_check_0 = _fail is _coconut_recursive_func_3  #403 (line in Coconut source)
                except _coconut.NameError:  #403 (line in Coconut source)
                    _coconut_tre_check_0 = False  #403 (line in Coconut source)
                if _coconut_tre_check_0:  #403 (line in Coconut source)
                    (failed, stack,) = (  #403 (line in Coconut source)
                        _Failed(  #404 (line in Coconut source)
                            mergeError(failed.err, err) if failed.consumed else _combine(start, err, failed.err),  #405 (line in Coconut source)
                            index if further else failed.index,  #406 (line in Coconut source)
                            st if further else failed.state,  #407 (line in Coconut source)
                            failed.consumed),  #408 (line in Coconut source)
                        above,)  #410 (line in Coconut source)
                    continue  #403 (line in Coconut source)
                else:  #403 (line in Coconut source)
                    return _coconut_tail_call_of(_fail)(  #403 (line in Coconut source)
                        _Failed(  #404 (line in Coconut source)
                            mergeError(failed.err, err) if failed.consumed else _combine(start, err, failed.err),  #405 (line in Coconut source)
                            index if further else failed.index,  #406 (line in Coconut source)
                            st if further else failed.state,  #407 (line in Coconut source)
                            failed.consumed),  #408 (line in Coconut source)
                        above)  #410 (line in Coconut source)

        if _coconut_case_match_check_4 is False:  #412 (line in Coconut source)
            if TYPE_CHECKING:  #412 (line in Coconut source)
                _coconut_case_match_to_4 = _coconut_case_match_to_4_orig  #412 (line in Coconut source)
                _coconut_match_set_name_items = _coconut_sentinel  #412 (line in Coconut source)
                _coconut_match_set_name_start = _coconut_sentinel  #412 (line in Coconut source)
                _coconut_match_set_name_st = _coconut_sentinel  #412 (line in Coconut source)
                _coconut_match_set_name_hints = _coconut_sentinel  #412 (line in Coconut source)
                items = _coconut_sentinel  #412 (line in Coconut source)
                start = _coconut_sentinel  #412 (line in Coconut source)
                st = _coconut_sentinel  #412 (line in Coconut source)
                hints = _coconut_sentinel  #412 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_4, _ManyK):  #412 (line in Coconut source)
                _coconut_match_temp_71 = _coconut_case_match_to_4 if _coconut_type(_coconut_case_match_to_4) is _ManyK and _coconut.len(_coconut_case_match_to_4) == 5 else _coconut_match_data_fields(_coconut_case_match_to_4, _ManyK, '_ManyK', 5)  #412 (line in Coconut source)
                if _coconut_match_temp_71 is not None:  #412 (line in Coconut source)
                    _coconut_match_set_name_items = _coconut_match_temp_71[1]  #412 (line in Coconut source)
                    _coconut_match_set_name_start = _coconut_match_temp_71[2]  #412 (line in Coconut source)
                    _coconut_match_set_name_st = _coconut_match_temp_71[3]  #412 (line in Coconut source)
                    _coconut_match_set_name_hints = _coconut_match_temp_71[4]  #412 (line in Coconut source)
                    _coconut_case_match_check_4 = True  #412 (line in Coconut source)
            if _coconut_case_match_check_4:  #412 (line in Coconut source)
                items = _coconut_match_set_name_items  #412 (line in Coconut source)
                start = _coconut_match_set_name_start  #412 (line in Coconut source)
                st = _coconut_match_set_name_st  #412 (line in Coconut source)
                hints = _coconut_match_set_name_hints  #412 (line in Coconut source)
            if _coconut_case_match_check_4 is True:  #412 (line in Coconut source)
                if failed.consumed:  #413 (line in Coconut source)
                    try:  #414 (line in Coconut source)
                        _coconut_tre_check_0 = _fail is _coconut_recursive_func_3  #414 (line in Coconut source)
                    except _coconut.NameError:  #414 (line in Coconut source)
                        _coconut_tre_check_0 = False  #414 (line in Coconut source)
                    if _coconut_tre_check_0:  #414 (line in Coconut source)
                        (failed, stack,) = (failed, above,)  #414 (line in Coconut source)
                        continue  #414 (line in Coconut source)
                    else:  #414 (line in Coconut source)
                        return _coconut_tail_call_of(_fail)(failed, above)  #414 (line in Coconut source)

                return _coconut_tail_call_of(_succeed)(  #415 (line in Coconut source)
                    _Ok(_pushed(items), start, st, hints | _to_hints(failed.err, start + st.shift), items != ()), above)  #416 (line in Coconut source)
        if _coconut_case_match_check_4 is False:  #418 (line in Coconut source)
            if TYPE_CHECKING:  #418 (line in Coconut source)
                _coconut_case_match_to_4 = _coconut_case_match_to_4_orig  #418 (line in Coconut source)
                _coconut_match_set_name_start = _coconut_sentinel  #418 (line in Coconut source)
                _coconut_match_set_name_st = _coconut_sentinel  #418 (line in Coconut source)
                start = _coconut_sentinel  #418 (line in Coconut source)
                st = _coconut_sentinel  #418 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_4, _TryK):  #418 (line in Coconut source)
                _coconut_match_temp_72 = _coconut_case_match_to_4 if _coconut_type(_coconut_case_match_to_4) is _TryK and _coconut.len(_coconut_case_match_to_4) == 2 else _coconut_match_data_fields(_coconut_case_match_to_4, _TryK, '_TryK', 2)  #418 (line in Coconut source)
                if _coconut_match_temp_72 is not None:  #418 (line in Coconut source)
                    _coconut_match_set_name_start = _coconut_match_temp_72[0]  #418 (line in Coconut source)
                    _coconut_match_set_name_st = _coconut_match_temp_72[1]  #418 (line in Coconut source)
                    _coconut_case_match_check_4 = True  #418 (line in Coconut source)
            if _coconut_case_match_check_4:  #418 (line in Coconut source)
                start = _coconut_match_set_name_start  #418 (line in Coconut source)
                st = _coconut_match_set_name_st  #418 (line in Coconut source)
            if _coconut_case_match_check_4 is True:  #418 (line in Coconut source)
                try:  #419 (line in Coconut source)
                    _coconut_tre_check_0 = _fail is _coconut_recursive_func_3  #419 (line in Coconut source)
                except _coconut.NameError:  #419 (line in Coconut source)
                    _coconut_tre_check_0 = False  #419 (line in Coconut source)
                if _coconut_tre_check_0:  #419 (line in Coconut source)
                    (failed, stack,) = (_Failed(failed.err, start, st, False), above,)  #419 (line in Coconut source)
                    continue  #419 (line in Coconut source)
                else:  #419 (line in Coconut source)
                    return _coconut_tail_call_of(_fail)(_Failed(failed.err, start, st, False), above)  #419 (line in Coconut source)

        if _coconut_case_match_check_4 is False:  #420 (line in Coconut source)
            if TYPE_CHECKING:  #420 (line in Coconut source)
                _coconut_case_match_to_4 = _coconut_case_match_to_4_orig  #420 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_4, _LookAheadK):  #420 (line in Coconut source)
                _coconut_match_temp_73 = _coconut_case_match_to_4 if _coconut_type(_coconut_case_match_to_4) is _LookAheadK and _coconut.len(_coconut_case_match_to_4) == 2 else _coconut_match_data_fields(_coconut_case_match_to_4, _LookAheadK, '_LookAheadK', 2)  #420 (line in Coconut source)
                if _coconut_match_temp_73 is not None:  #420 (line in Coconut source)
                    _coconut_case_match_check_4 = True  #420 (line in Coconut source)
            if _coconut_case_match_check_4 is True:  #420 (line in Coconut source)
                try:  #421 (line in Coconut source)
                    _coconut_tre_check_0 = _fail is _coconut_recursive_func_3  #421 (line in Coconut source)
                except _coconut.NameError:  #421 (line in Coconut source)
                    _coconut_tre_check_0 = False  #421 (line in Coconut source)
                if _coconut_tre_check_0:  #421 (line in Coconut source)
                    (failed, stack,) = (failed, above,)  #421 (line in Coconut source)
                    continue  #421 (line in Coconut source)
                else:  #421 (line in Coconut source)
                    return _coconut_tail_call_of(_fail)(failed, above)  #421 (line in Coconut source)

        if _coconut_case_match_check_4 is False:  #422 (line in Coconut source)
            if TYPE_CHECKING:  #422 (line in Coconut source)
                _coconut_case_match_to_4 = _coconut_case_match_to_4_orig  #422 (line in Coconut source)
                _coconut_match_set_name_start = _coconut_sentinel  #422 (line in Coconut source)
                _coconut_match_set_name_st = _coconut_sentinel  #422 (line in Coconut source)
                start = _coconut_sentinel  #422 (line in Coconut source)
                st = _coconut_sentinel  #422 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_4, _NotFollowedByK):  #422 (line in Coconut source)
                _coconut_match_temp_74 = _coconut_case_match_to_4 if _coconut_type(_coconut_case_match_to_4) is _NotFollowedByK and _coconut.len(_coconut_case_match_to_4) == 2 else _coconut_match_data_fields(_coconut_case_match_to_4, _NotFollowedByK, '_NotFollowedByK', 2)  #422 (line in Coconut source)
                if _coconut_match_temp_74 is not None:  #422 (line in Coconut source)
                    _coconut_match_set_name_start = _coconut_match_temp_74[0]  #422 (line in Coconut source)
                    _coconut_match_set_name_st = _coconut_match_temp_74[1]  #422 (line in Coconut source)
                    _coconut_case_match_check_4 = True  #422 (line in Coconut source)
            if _coconut_case_match_check_4:  #422 (line in Coconut source)
                start = _coconut_match_set_name_start  #422 (line in Coconut source)
                st = _coconut_match_set_name_st  #422 (line in Coconut source)
            if _coconut_case_match_check_4 is True:  #422 (line in Coconut source)
                return _coconut_tail_call_of(_succeed)(_Ok((), start, st, _no_hints, False), above)  #423 (line in Coconut source)
        if _coconut_case_match_check_4 is False:  #424 (line in Coconut source)
            if TYPE_CHECKING:  #424 (line in Coconut source)
                _coconut_case_match_to_4 = _coconut_case_match_to_4_orig  #424 (line in Coconut source)
                _coconut_match_set_name_handler = _coconut_sentinel  #424 (line in Coconut source)
                handler = _coconut_sentinel  #424 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_4, _RecoverK):  #424 (line in Coconut source)
                _coconut_match_temp_75 = _coconut_case_match_to_4 if _coconut_type(_coconut_case_match_to_4) is _RecoverK and _coconut.len(_coconut_case_match_to_4) == 1 else _coconut_match_data_fields(_coconut_case_match_to_4, _RecoverK, '_RecoverK', 1)  #424 (line in Coconut source)
                if _coconut_match_temp_75 is not None:  #424 (line in Coconut source)
                    _coconut_match_set_name_handler = _coconut_match_temp_75[0]  #424 (line in Coconut source)
                    _coconut_case_match_check_4 = True  #424 (line in Coconut source)
            if _coconut_case_match_check_4:  #424 (line in Coconut source)
                handler = _coconut_match_set_name_handler  #424 (line in Coconut source)
            if _coconut_case_match_check_4 is True:  #424 (line in Coconut source)
                return _coconut_tail_call_of(_parse)(asParsec(handler(failed.err)), failed.index, failed.state, (_RecoveringK(failed), above))  #425 (line in Coconut source)
        if _coconut_case_match_check_4 is False:  #426 (line in Coconut source)
            if TYPE_CHECKING:  #426 (line in Coconut source)
                _coconut_case_match_to_4 = _coconut_case_match_to_4_orig  #426 (line in Coconut source)
                _coconut_match_set_name_first = _coconut_sentinel  #426 (line in Coconut source)
                first = _coconut_sentinel  #426 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_4, _RecoveringK):  #426 (line in Coconut source)
                _coconut_match_temp_76 = _coconut_case_match_to_4 if _coconut_type(_coconut_case_match_to_4) is _RecoveringK and _coconut.len(_coconut_case_match_to_4) == 1 else _coconut_match_data_fields(_coconut_case_match_to_4, _RecoveringK, '_RecoveringK', 1)  #426 (line in Coconut source)
                if _coconut_match_temp_76 is not None:  #426 (line in Coconut source)
                    _coconut_match_set_name_first = _coconut_match_temp_76[0]  #426 (line in Coconut source)
                    _coconut_case_match_check_4 = True  #426 (line in Coconut source)
            if _coconut_case_match_check_4:  #426 (line in Coconut source)
                first = _coconut_match_set_name_first  #426 (line in Coconut source)
            if _coconut_case_match_check_4 is True:  #426 (line in Coconut source)
                try:  #427 (line in Coconut source)
                    _coconut_tre_check_0 = _fail is _coconut_recursive_func_3  #427 (line in Coconut source)
                except _coconut.NameError:  #427 (line in Coconut source)
                    _coconut_tre_check_0 = False  #427 (line in Coconut source)
                if _coconut_tre_check_0:  #427 (line in Coconut source)
                    (failed, stack,) = (first, above,)  #427 (line in Coconut source)
                    continue  #427 (line in Coconut source)
                else:  #427 (line in Coconut source)
                    return _coconut_tail_call_of(_fail)(first, above)  #427 (line in Coconut source)

        if _coconut_case_match_check_4 is False:  #428 (line in Coconut source)
            if TYPE_CHECKING:  #428 (line in Coconut source)
                _coconut_case_match_to_4 = _coconut_case_match_to_4_orig  #428 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_4, _ObserveK):  #428 (line in Coconut source)
                _coconut_match_temp_77 = _coconut_case_match_to_4 if _coconut_type(_coconut_case_match_to_4) is _ObserveK and _coconut.len(_coconut_case_match_to_4) == 0 else _coconut_match_data_fields(_coconut_case_match_to_4, _ObserveK, '_ObserveK', 0)  #428 (line in Coconut source)
                if _coconut_match_temp_77 is not None:  #428 (line in Coconut source)
                    _coconut_case_match_check_4 = True  #428 (line in Coconut source)
            if _coconut_case_match_check_4 is True:  #428 (line in Coconut source)
                return _coconut_tail_call_of(_succeed)(  #429 (line in Coconut source)
                    _Ok(  #430 (line in Coconut source)
                        Left(failed.err),  #431 (line in Coconut source)
                        failed.index,  #432 (line in Coconut source)
                        failed.state,  #433 (line in Coconut source)
                        _no_hints if failed.consumed else _to_hints(failed.err, failed.index + failed.state.shift),  #434 (line in Coconut source)
                        failed.consumed),  #435 (line in Coconut source)
                    above)  #437 (line in Coconut source)
        if _coconut_case_match_check_4 is False:  #439 (line in Coconut source)
            if TYPE_CHECKING:  #439 (line in Coconut source)
                _coconut_case_match_to_4 = _coconut_case_match_to_4_orig  #439 (line in Coconut source)
                _coconut_match_set_name_report = _coconut_sentinel  #439 (line in Coconut source)
                _coconut_match_set_name_start = _coconut_sentinel  #439 (line in Coconut source)
                _coconut_match_set_name_st = _coconut_sentinel  #439 (line in Coconut source)
                report = _coconut_sentinel  #439 (line in Coconut source)
                start = _coconut_sentinel  #439 (line in Coconut source)
                st = _coconut_sentinel  #439 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_4, _WatchK):  #439 (line in Coconut source)
                _coconut_match_temp_78 = _coconut_case_match_to_4 if _coconut_type(_coconut_case_match_to_4) is _WatchK and _coconut.len(_coconut_case_match_to_4) == 3 else _coconut_match_data_fields(_coconut_case_match_to_4, _WatchK, '_WatchK', 3)  #439 (line in Coconut source)
                if _coconut_match_temp_78 is not None:  #439 (line in Coconut source)
                    _coconut_match_set_name_report = _coconut_match_temp_78[0]  #439 (line in Coconut source)
                    _coconut_match_set_name_start = _coconut_match_temp_78[1]  #439 (line in Coconut source)
                    _coconut_match_set_name_st = _coconut_match_temp_78[2]  #439 (line in Coconut source)
                    _coconut_case_match_check_4 = True  #439 (line in Coconut source)
            if _coconut_case_match_check_4:  #439 (line in Coconut source)
                report = _coconut_match_set_name_report  #439 (line in Coconut source)
                start = _coconut_match_set_name_start  #439 (line in Coconut source)
                st = _coconut_match_set_name_st  #439 (line in Coconut source)
            if _coconut_case_match_check_4 is True:  #439 (line in Coconut source)
                report(st, start, failed)  #440 (line in Coconut source)
                try:  #441 (line in Coconut source)
                    _coconut_tre_check_0 = _fail is _coconut_recursive_func_3  #441 (line in Coconut source)
                except _coconut.NameError:  #441 (line in Coconut source)
                    _coconut_tre_check_0 = False  #441 (line in Coconut source)
                if _coconut_tre_check_0:  #441 (line in Coconut source)
                    (failed, stack,) = (failed, above,)  #441 (line in Coconut source)
                    continue  #441 (line in Coconut source)
                else:  #441 (line in Coconut source)
                    return _coconut_tail_call_of(_fail)(failed, above)  #441 (line in Coconut source)



        if _coconut_case_match_check_4 is False:  #382 (line in Coconut source)
            if TYPE_CHECKING:  #382 (line in Coconut source)
                _coconut_case_match_to_4 = _coconut_case_match_to_4_orig  #382 (line in Coconut source)
                if _coconut.isinstance(_coconut_case_match_to_4, _BindK) or _coconut.isinstance(_coconut_case_match_to_4, _MapK) or _coconut.isinstance(_coconut_case_match_to_4, _ThenK) or _coconut.isinstance(_coconut_case_match_to_4, _AltK) or _coconut.isinstance(_coconut_case_match_to_4, _LabelK) or _coconut.isinstance(_coconut_case_match_to_4, _OrElseK) or _coconut.isinstance(_coconut_case_match_to_4, _ManyK) or _coconut.isinstance(_coconut_case_match_to_4, _TryK) or _coconut.isinstance(_coconut_case_match_to_4, _LookAheadK) or _coconut.isinstance(_coconut_case_match_to_4, _NotFollowedByK) or _coconut.isinstance(_coconut_case_match_to_4, _RecoverK) or _coconut.isinstance(_coconut_case_match_to_4, _RecoveringK) or _coconut.isinstance(_coconut_case_match_to_4, _ObserveK) or _coconut.isinstance(_coconut_case_match_to_4, _WatchK):  #382 (line in Coconut source)
                    _coconut.match_already_handled()  #382 (line in Coconut source)
                else:  #382 (line in Coconut source)
                    _coconut.match_must_be_total(_coconut_case_match_to_4)  #382 (line in Coconut source)
                    _coconut.match_unhandled(_coconut_case_match_to_4)  #382 (line in Coconut source)
                try: assert not _coconut.isinstance(frame, (_BindK, _MapK, _ThenK, _AltK, _LabelK, _OrElseK, _ManyK, _TryK, _LookAheadK, _NotFollowedByK, _RecoverK, _RecoveringK, _ObserveK, _WatchK))  #382 (line in Coconut source)
                finally: pass  #382 (line in Coconut source)
        return None  #377 (line in Coconut source)
_coconut_recursive_func_3 = _fail  #377 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_fail)  #377 (line in Coconut source)


def _to_hints(err: ParseError, offset: int) -> _Hints:  #444 (line in Coconut source)
    return err.expected if (isinstance)(err, TrivialError) and err.offset == offset else _no_hints  #445 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_to_hints)  #444 (line in Coconut source)


@_coconut_tco  #448 (line in Coconut source)
def _with_hints(hints: _Hints, err: ParseError) -> ParseError:  #448 (line in Coconut source)
    if hints and (isinstance)(err, TrivialError):  #449 (line in Coconut source)
        return _coconut_tail_call_of(err._replace)(expected=err.expected | hints)  #449 (line in Coconut source)
    return err  #449 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_with_hints)  #448 (line in Coconut source)


@_coconut_tco  #452 (line in Coconut source)
def _relabel(name: str, err: ParseError) -> ParseError:  #452 (line in Coconut source)
    if (isinstance)(err, TrivialError):  #453 (line in Coconut source)
        return _coconut_tail_call_of(err._replace)(expected=_coconut.frozenset([Label(name)]) if name else _no_hints)  #453 (line in Coconut source)
    return err  #453 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_relabel)  #452 (line in Coconut source)


@_coconut_tco  #456 (line in Coconut source)
def _combine(start: int, e1: ParseError, e2: ParseError) -> ParseError:  #456 (line in Coconut source)
    """
    Combines the errors of two alternatives that failed without consuming
    input. One that failed where they started wins over one that failed
    later (which only happens if it was wrapped in try_).
    """  #461 (line in Coconut source)
    _coconut_case_match_to_5 = (e1, e2)  #462 (line in Coconut source)
    _coconut_case_match_check_5 = False  # type: _coconut.bool  #463 (line in Coconut source)
    if TYPE_CHECKING:  #463 (line in Coconut source)
        _coconut_case_match_to_5_orig = _coconut_case_match_to_5  #463 (line in Coconut source)
        _coconut_match_set_name_o1 = _coconut_sentinel  #463 (line in Coconut source)
        _coconut_match_set_name_o2 = _coconut_sentinel  #463 (line in Coconut source)
        o1 = _coconut_sentinel  #463 (line in Coconut source)
        o2 = _coconut_sentinel  #463 (line in Coconut source)
    if ((_coconut.isinstance(_coconut_case_match_to_5, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_5, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_5, _coconut.abc.Sequence))) and (_coconut.len(_coconut_case_match_to_5) == 2):  #463 (line in Coconut source)
        _coconut_match_temp_79 = _coconut_case_match_to_5[0]  #463 (line in Coconut source)
        _coconut_match_temp_80 = _coconut_case_match_to_5[1]  #463 (line in Coconut source)
        if (_coconut.isinstance(_coconut_match_temp_79, TrivialError)) and (_coconut.isinstance(_coconut_match_temp_80, TrivialError)):  #463 (line in Coconut source)
            _coconut_match_temp_81 = _coconut_match_fields(_coconut_match_temp_79, TrivialError, 'TrivialError', 3)  # type: _coconut_matched_fields  #463 (line in Coconut source)
            _coconut_match_temp_82 = _coconut_match_fields(_coconut_match_temp_80, TrivialError, 'TrivialError', 3)  # type: _coconut_matched_fields  #463 (line in Coconut source)
            if (_coconut_match_temp_81 is not None) and (_coconut_match_temp_82 is not None):  #463 (line in Coconut source)
                _coconut_match_set_name_o1 = _coconut_match_temp_81[0]  #463 (line in Coconut source)
                _coconut_match_set_name_o2 = _coconut_match_temp_82[0]  #463 (line in Coconut source)
                _coconut_case_match_check_5 = True  #463 (line in Coconut source)
    if _coconut_case_match_check_5:  #463 (line in Coconut source)
        o1 = _coconut_match_set_name_o1  #463 (line in Coconut source)
        o2 = _coconut_match_set_name_o2  #463 (line in Coconut source)
    if _coconut_case_match_check_5 and not (o1 == start < o2):  #463 (line in Coconut source)
        _coconut_case_match_check_5 = False  #463 (line in Coconut source)
    if _coconut_case_match_check_5 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_case_match_to_5, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_5, _coconut.list)) and _coconut.isinstance(_coconut_case_match_to_5, _coconut.str_like_types)):  #463 (line in Coconut source)
        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case (TrivialError(o1, _, _), TrivialError(o2, _, _)) if o1 == start < o2:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #463 (line in Coconut source)
    if _coconut_case_match_check_5 is True:  #463 (line in Coconut source)
        if TYPE_CHECKING:  #463 (line in Coconut source)
            assert o1 == start < o2  #463 (line in Coconut source)
        return e1  #464 (line in Coconut source)
    if _coconut_case_match_check_5 is False:  #465 (line in Coconut source)
        if TYPE_CHECKING:  #465 (line in Coconut source)
            _coconut_case_match_to_5 = _coconut_case_match_to_5_orig  #465 (line in Coconut source)
            _coconut_match_set_name_o1 = _coconut_sentinel  #465 (line in Coconut source)
            _coconut_match_set_name_o2 = _coconut_sentinel  #465 (line in Coconut source)
            o1 = _coconut_sentinel  #465 (line in Coconut source)
            o2 = _coconut_sentinel  #465 (line in Coconut source)
        if ((_coconut.isinstance(_coconut_case_match_to_5, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_5, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_5, _coconut.abc.Sequence))) and (_coconut.len(_coconut_case_match_to_5) == 2):  #465 (line in Coconut source)
            _coconut_match_temp_83 = _coconut_case_match_to_5[0]  #465 (line in Coconut source)
            _coconut_match_temp_84 = _coconut_case_match_to_5[1]  #465 (line in Coconut source)
            if (_coconut.isinstance(_coconut_match_temp_83, TrivialError)) and (_coconut.isinstance(_coconut_match_temp_84, TrivialError)):  #465 (line in Coconut source)
                _coconut_match_temp_85 = _coconut_match_fields(_coconut_match_temp_83, TrivialError, 'TrivialError', 3)  # type: _coconut_matched_fields  #465 (line in Coconut source)
                _coconut_match_temp_86 = _coconut_match_fields(_coconut_match_temp_84, TrivialError, 'TrivialError', 3)  # type: _coconut_matched_fields  #465 (line in Coconut source)
                if (_coconut_match_temp_85 is not None) and (_coconut_match_temp_86 is not None):  #465 (line in Coconut source)
                    _coconut_match_set_name_o1 = _coconut_match_temp_85[0]  #465 (line in Coconut source)
                    _coconut_match_set_name_o2 = _coconut_match_temp_86[0]  #465 (line in Coconut source)
                    _coconut_case_match_check_5 = True  #465 (line in Coconut source)
        if _coconut_case_match_check_5:  #465 (line in Coconut source)
            o1 = _coconut_match_set_name_o1  #465 (line in Coconut source)
            o2 = _coconut_match_set_name_o2  #465 (line in Coconut source)
        if _coconut_case_match_check_5 and not (o2 == start < o1):  #465 (line in Coconut source)
            _coconut_case_match_check_5 = False  #465 (line in Coconut source)
        if _coconut_case_match_check_5 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_case_match_to_5, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_5, _coconut.list)) and _coconut.isinstance(_coconut_case_match_to_5, _coconut.str_like_types)):  #465 (line in Coconut source)
            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case (TrivialError(o1, _, _), TrivialError(o2, _, _)) if o2 == start < o1:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #465 (line in Coconut source)
        if _coconut_case_match_check_5 is True:  #465 (line in Coconut source)
            if TYPE_CHECKING:  #465 (line in Coconut source)
                assert o2 == start < o1  #465 (line in Coconut source)
            return e2  #466 (line in Coconut source)
    if _coconut_case_match_check_5 is False:  #467 (line in Coconut source)
        return _coconut_tail_call_of(mergeError)(e2, e1)  #468 (line in Coconut source)


# Running parsers:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_combine)  #456 (line in Coconut source)


_coconut_typevar_A_3 = _coconut.typing.TypeVar("_coconut_typevar_A_3", infer_variance=True)  #474 (line in Coconut source)

def runParser(p: Parsec[_coconut_typevar_A_3], name: str, inp: T.Any) -> Either[ParseErrorBundle, _coconut_typevar_A_3]:  #474 (line in Coconut source)
    """
    runParser :: Parsec e s a -> String -> s -> Either (ParseErrorBundle s e) a
    -- runs a parser on the input from the file (or whatever else) name
    """  #478 (line in Coconut source)
    return runParser_(p, initialState(name, inp))[1]  #479 (line in Coconut source)


#: parse :: Parsec e s a -> String -> s -> Either (ParseErrorBundle s e) a
if not TYPE_CHECKING: _coconut_lazy_annotate_def(runParser)  #474 (line in Coconut source)


parse = runParser  #483 (line in Coconut source)


_coconut_typevar_A_4 = _coconut.typing.TypeVar("_coconut_typevar_A_4", infer_variance=True)  #486 (line in Coconut source)

def runParser_(p: Parsec[_coconut_typevar_A_4], state: State) -> (_coconut.typing.Tuple[State, Either[ParseErrorBundle, _coconut_typevar_A_4]]):  #486 (line in Coconut source)
    """
    runParser' :: Parsec e s a -> State s e -> (State s e, Either (ParseErrorBundle s e) a)
    -- starts from any state, and also returns the final one
    """  #490 (line in Coconut source)
    _coconut_where_start_0 = _from_state(state)  #492 (line in Coconut source)
    _coconut_where_reply_0 = _parse(asParsec(p), 0, _coconut_where_start_0, ())  #493 (line in Coconut source)


    return (_state(_coconut_where_reply_0.state, _coconut_where_reply_0.index), _result(_coconut_where_reply_0, state.statePosState))  #491 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(runParser_)  #486 (line in Coconut source)


if TYPE_CHECKING:  #496 (line in Coconut source)
    @_coconut_tco  #496 (line in Coconut source)
    def _result(reply: _Reply, pst: PosState) -> Either[ParseErrorBundle, T.Any]:  #496 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #496 (line in Coconut source)
    def _coconut_case_def_exhaustiveness_check_0_0(reply: _Reply, pst: PosState) -> None:  #496 (line in Coconut source)
        if _coconut.isinstance(reply, _Failed) or _coconut.isinstance(reply, _Ok):  #496 (line in Coconut source)
            pass  #496 (line in Coconut source)
        else:  #496 (line in Coconut source)
            _coconut.match_must_be_total(reply)  #496 (line in Coconut source)

else:  #496 (line in Coconut source)
    @_coconut_tco  #496 (line in Coconut source)
    @_coconut_match_params('1 reply, pst', {"reply": '_Reply', "pst": 'PosState', "return": 'Either[ParseErrorBundle, T.Any]'})  #497 (line in Coconut source)
    def _result(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #496 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #496 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #496 (line in Coconut source)

        if TYPE_CHECKING:  #496 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #496 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #496 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #496 (line in Coconut source)
        if not _coconut_match_check_1:  #498 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #498 (line in Coconut source)
            if TYPE_CHECKING:  #498 (line in Coconut source)
                _coconut_match_set_name_err = _coconut_sentinel  #498 (line in Coconut source)
                _coconut_match_set_name_st = _coconut_sentinel  #498 (line in Coconut source)
                _coconut_match_set_name_pst = _coconut_sentinel  #498 (line in Coconut source)
                err = _coconut_sentinel  #498 (line in Coconut source)
                st = _coconut_sentinel  #498 (line in Coconut source)
                pst = _coconut_sentinel  #498 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("pst" in _coconut_match_kwargs)):  #498 (line in Coconut source)
                _coconut_match_temp_87 = _coconut_match_args[0]  #498 (line in Coconut source)
                _coconut_match_temp_88 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("pst")  #498 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_87, _Failed):  #498 (line in Coconut source)
                    _coconut_match_temp_89 = _coconut_match_temp_87 if _coconut_type(_coconut_match_temp_87) is _Failed and _coconut.len(_coconut_match_temp_87) == 4 else _coconut_match_data_fields(_coconut_match_temp_87, _Failed, '_Failed', 4)  #498 (line in Coconut source)
                    _coconut_match_set_name_pst = _coconut_match_temp_88  #498 (line in Coconut source)
                    if _coconut_match_temp_89 is not None:  #498 (line in Coconut source)
                        _coconut_match_set_name_err = _coconut_match_temp_89[0]  #498 (line in Coconut source)
                        _coconut_match_set_name_st = _coconut_match_temp_89[2]  #498 (line in Coconut source)
                        if not _coconut_match_kwargs:  #498 (line in Coconut source)
                            _coconut_match_check_1 = True  #498 (line in Coconut source)
            if _coconut_match_check_1:  #498 (line in Coconut source)
                err = _coconut_match_set_name_err  #498 (line in Coconut source)
                st = _coconut_match_set_name_st  #498 (line in Coconut source)
                pst = _coconut_match_set_name_pst  #498 (line in Coconut source)

                return _coconut_tail_call_of(Left)(_bundle([err,] + st.errors, pst))  #498 (line in Coconut source)

        if not _coconut_match_check_1:  #499 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #499 (line in Coconut source)
            if TYPE_CHECKING:  #499 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #499 (line in Coconut source)
                _coconut_match_set_name_st = _coconut_sentinel  #499 (line in Coconut source)
                _coconut_match_set_name_pst = _coconut_sentinel  #499 (line in Coconut source)
                st = _coconut_sentinel  #499 (line in Coconut source)
                pst = _coconut_sentinel  #499 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("pst" in _coconut_match_kwargs)):  #499 (line in Coconut source)
                _coconut_match_temp_90 = _coconut_match_args[0]  #499 (line in Coconut source)
                _coconut_match_temp_91 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("pst")  #499 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_90, _Ok):  #499 (line in Coconut source)
                    _coconut_match_temp_92 = _coconut_match_temp_90 if _coconut_type(_coconut_match_temp_90) is _Ok and _coconut.len(_coconut_match_temp_90) == 5 else _coconut_match_data_fields(_coconut_match_temp_90, _Ok, '_Ok', 5)  #499 (line in Coconut source)
                    _coconut_match_set_name_pst = _coconut_match_temp_91  #499 (line in Coconut source)
                    if _coconut_match_temp_92 is not None:  #499 (line in Coconut source)
                        _coconut_match_set_name_st = _coconut_match_temp_92[2]  #499 (line in Coconut source)
                        if not _coconut_match_kwargs:  #499 (line in Coconut source)
                            _coconut_match_check_1 = True  #499 (line in Coconut source)
            if _coconut_match_check_1:  #499 (line in Coconut source)
                st = _coconut_match_set_name_st  #499 (line in Coconut source)
                pst = _coconut_match_set_name_pst  #499 (line in Coconut source)
                if st.errors:  #499 (line in Coconut source)

                    return _coconut_tail_call_of(Left)(_bundle(st.errors, pst))  #499 (line in Coconut source)
                else:  #499 (line in Coconut source)
                    _coconut_match_check_1 = False  #499 (line in Coconut source)

        if not _coconut_match_check_1:  #500 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #500 (line in Coconut source)
            if TYPE_CHECKING:  #500 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #500 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  #500 (line in Coconut source)
                x = _coconut_sentinel  #500 (line in Coconut source)
            if _coconut_match_args_len == 2:  #500 (line in Coconut source)
                _coconut_match_temp_93 = _coconut_match_args[0]  #500 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_93, _Ok):  #500 (line in Coconut source)
                    _coconut_match_temp_94 = _coconut_match_temp_93 if _coconut_type(_coconut_match_temp_93) is _Ok and _coconut.len(_coconut_match_temp_93) == 5 else _coconut_match_data_fields(_coconut_match_temp_93, _Ok, '_Ok', 5)  #500 (line in Coconut source)
                    if _coconut_match_temp_94 is not None:  #500 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_94[0]  #500 (line in Coconut source)
                        if not _coconut_match_kwargs:  #500 (line in Coconut source)
                            _coconut_match_check_1 = True  #500 (line in Coconut source)
            if _coconut_match_check_1:  #500 (line in Coconut source)
                x = _coconut_match_set_name_x  #500 (line in Coconut source)

                return _coconut_tail_call_of(Right)(x)  #500 (line in Coconut source)



        if _coconut_match_check_1 is False:  #496 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _result:', _coconut_match_args, _coconut_match_kwargs)  #496 (line in Coconut source)




@_coconut_tco  #503 (line in Coconut source)
def _bundle(errors: T.List[ParseError], pst: PosState) -> ParseErrorBundle:  #503 (line in Coconut source)
    return _coconut_tail_call_of(ParseErrorBundle)(fromList(sorted(errors, key=errorOffset)), pst)  #504 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_bundle)  #503 (line in Coconut source)


_coconut_typevar_A_5 = _coconut.typing.TypeVar("_coconut_typevar_A_5", infer_variance=True)  #507 (line in Coconut source)

@_coconut_tco  #507 (line in Coconut source)
def parseMaybe(p: Parsec[_coconut_typevar_A_5], inp: T.Any) -> Maybe[_coconut_typevar_A_5]:  #507 (line in Coconut source)
    """
    parseMaybe :: Parsec e s a -> s -> Maybe a
    -- p has to parse all of the input
    """  #511 (line in Coconut source)
    _coconut_case_match_to_6 = parse(asParsec(p).__bind__(lambda x: eof.__fmap__(const(x))), "", inp)  #512 (line in Coconut source)
    _coconut_case_match_check_6 = False  # type: _coconut.bool  #513 (line in Coconut source)
    if TYPE_CHECKING:  #513 (line in Coconut source)
        _coconut_case_match_to_6_orig = _coconut_case_match_to_6  #513 (line in Coconut source)
        _coconut_match_set_name_x = _coconut_sentinel  #513 (line in Coconut source)
        x = _coconut_sentinel  #513 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_6, Right):  #513 (line in Coconut source)
        _coconut_match_temp_95 = _coconut_match_fields(_coconut_case_match_to_6, Right, 'Right', 1)  # type: _coconut_matched_fields  #513 (line in Coconut source)
        if _coconut_match_temp_95 is not None:  #513 (line in Coconut source)
            _coconut_match_set_name_x = _coconut_match_temp_95[0]  #513 (line in Coconut source)
            _coconut_case_match_check_6 = True  #513 (line in Coconut source)
    if _coconut_case_match_check_6:  #513 (line in Coconut source)
        x = _coconut_match_set_name_x  #513 (line in Coconut source)
    if _coconut_case_match_check_6 is True:  #513 (line in Coconut source)
        return _coconut_tail_call_of(Just)(x)  #513 (line in Coconut source)
    if _coconut_case_match_check_6 is False:  #514 (line in Coconut source)
        if TYPE_CHECKING:  #514 (line in Coconut source)
            _coconut_case_match_to_6 = _coconut_case_match_to_6_orig  #514 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_6, Left):  #514 (line in Coconut source)
            _coconut_match_temp_96 = _coconut_match_fields(_coconut_case_match_to_6, Left, 'Left', 1)  # type: _coconut_matched_fields  #514 (line in Coconut source)
            if _coconut_match_temp_96 is not None:  #514 (line in Coconut source)
                _coconut_case_match_check_6 = True  #514 (line in Coconut source)
        if _coconut_case_match_check_6 is True:  #514 (line in Coconut source)
            return nothing  #514 (line in Coconut source)


    if _coconut_case_match_check_6 is False:  #512 (line in Coconut source)
        if TYPE_CHECKING:  #512 (line in Coconut source)
            _coconut_case_match_to_6 = _coconut_case_match_to_6_orig  #512 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_6, _coconut.unhandled_data_type(Right, 1)[0] or Right) or _coconut.isinstance(_coconut_case_match_to_6, _coconut.unhandled_data_type(Left, 1)[0] or Left):  #512 (line in Coconut source)
                _coconut.match_already_handled()  #512 (line in Coconut source)
            else:  #512 (line in Coconut source)
                _coconut.match_must_be_total(_coconut_case_match_to_6)  #512 (line in Coconut source)
                _coconut.match_unhandled(_coconut_case_match_to_6)  #512 (line in Coconut source)

    raise _coconut_MatchError('return match parse(asParsec(p).__bind__(x => eof.__fmap__(const(x))), "", inp):', _coconut_case_match_to_6)  #512 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(parseMaybe)  #507 (line in Coconut source)


@_coconut_tco  #517 (line in Coconut source)
def parseTest(p: Parsec[T.Any], inp: T.Any) -> IO[Unit]:  #517 (line in Coconut source)
    """
    parseTest :: (ShowErrorComponent e, Show a, ...) => Parsec e s a -> s -> IO ()
    -- prints the result, or the error
    """  #521 (line in Coconut source)
    _coconut_case_match_to_7 = parse(p, "", inp)  #522 (line in Coconut source)
    _coconut_case_match_check_7 = False  # type: _coconut.bool  #523 (line in Coconut source)
    if TYPE_CHECKING:  #523 (line in Coconut source)
        _coconut_case_match_to_7_orig = _coconut_case_match_to_7  #523 (line in Coconut source)
        _coconut_match_set_name_x = _coconut_sentinel  #523 (line in Coconut source)
        x = _coconut_sentinel  #523 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_7, Right):  #523 (line in Coconut source)
        _coconut_match_temp_97 = _coconut_match_fields(_coconut_case_match_to_7, Right, 'Right', 1)  # type: _coconut_matched_fields  #523 (line in Coconut source)
        if _coconut_match_temp_97 is not None:  #523 (line in Coconut source)
            _coconut_match_set_name_x = _coconut_match_temp_97[0]  #523 (line in Coconut source)
            _coconut_case_match_check_7 = True  #523 (line in Coconut source)
    if _coconut_case_match_check_7:  #523 (line in Coconut source)
        x = _coconut_match_set_name_x  #523 (line in Coconut source)
    if _coconut_case_match_check_7 is True:  #523 (line in Coconut source)
        return _coconut_tail_call_of(putStrLn)(show(x))  #523 (line in Coconut source)
    if _coconut_case_match_check_7 is False:  #524 (line in Coconut source)
        if TYPE_CHECKING:  #524 (line in Coconut source)
            _coconut_case_match_to_7 = _coconut_case_match_to_7_orig  #524 (line in Coconut source)
            _coconut_match_set_name_bundle = _coconut_sentinel  #524 (line in Coconut source)
            bundle = _coconut_sentinel  #524 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_7, Left):  #524 (line in Coconut source)
            _coconut_match_temp_98 = _coconut_match_fields(_coconut_case_match_to_7, Left, 'Left', 1)  # type: _coconut_matched_fields  #524 (line in Coconut source)
            if _coconut_match_temp_98 is not None:  #524 (line in Coconut source)
                _coconut_match_set_name_bundle = _coconut_match_temp_98[0]  #524 (line in Coconut source)
                _coconut_case_match_check_7 = True  #524 (line in Coconut source)
        if _coconut_case_match_check_7:  #524 (line in Coconut source)
            bundle = _coconut_match_set_name_bundle  #524 (line in Coconut source)
        if _coconut_case_match_check_7 is True:  #524 (line in Coconut source)
            return _coconut_tail_call_of(putStr)(errorBundlePretty(bundle))  #524 (line in Coconut source)


# Failing:


    if _coconut_case_match_check_7 is False:  #522 (line in Coconut source)
        if TYPE_CHECKING:  #522 (line in Coconut source)
            _coconut_case_match_to_7 = _coconut_case_match_to_7_orig  #522 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_7, _coconut.unhandled_data_type(Right, 1)[0] or Right) or _coconut.isinstance(_coconut_case_match_to_7, _coconut.unhandled_data_type(Left, 1)[0] or Left):  #522 (line in Coconut source)
                _coconut.match_already_handled()  #522 (line in Coconut source)
            else:  #522 (line in Coconut source)
                _coconut.match_must_be_total(_coconut_case_match_to_7)  #522 (line in Coconut source)
                _coconut.match_unhandled(_coconut_case_match_to_7)  #522 (line in Coconut source)

    raise _coconut_MatchError('return match parse(p, "", inp):', _coconut_case_match_to_7)  #522 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(parseTest)  #517 (line in Coconut source)


def parseError(err: ParseError) -> Parsec[T.Any]:  #530 (line in Coconut source)
    """
    parseError :: MonadParsec e s m => ParseError s e -> m a
    -- fails with err
    """  #534 (line in Coconut source)
    return _Prim(lambda st, idx: _Failed(err, idx, st, False))  #535 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(parseError)  #530 (line in Coconut source)


def failure(unexpected: Maybe[ErrorItem], expected: _coconut.typing.Iterable[ErrorItem]) -> Parsec[T.Any]:  #538 (line in Coconut source)
    """
    failure :: MonadParsec e s m => Maybe (ErrorItem (Token s)) -> Set (ErrorItem (Token s)) -> m a
    """  #541 (line in Coconut source)
    return _Prim(lambda st, idx: _failed(st, idx, unexpected, frozenset(expected)))  #542 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(failure)  #538 (line in Coconut source)


def fancyFailure(errors: _coconut.typing.Iterable[ErrorFancy]) -> Parsec[T.Any]:  #545 (line in Coconut source)
    """
    fancyFailure :: MonadParsec e s m => Set (ErrorFancy e) -> m a
    """  #548 (line in Coconut source)
    return _Prim(lambda st, idx: _Failed(FancyError(idx + st.shift, frozenset(errors)), idx, st, False))  #549 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fancyFailure)  #545 (line in Coconut source)


@_coconut_tco  #552 (line in Coconut source)
def unexpected(item: ErrorItem) -> Parsec[T.Any]:  #552 (line in Coconut source)
    """
    unexpected :: MonadParsec e s m => ErrorItem (Token s) -> m a
    """  #555 (line in Coconut source)
    return _coconut_tail_call_of(failure)(Just(item), ())  #556 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(unexpected)  #552 (line in Coconut source)


@_coconut_tco  #559 (line in Coconut source)
def customFailure(error: T.Any) -> Parsec[T.Any]:  #559 (line in Coconut source)
    """
    customFailure :: MonadParsec e s m => e -> m a
    -- fails with any (hashable) data, which is shown with str, or with its
    --  __showErrorComponent__
    """  #564 (line in Coconut source)
    return _coconut_tail_call_of(fancyFailure)({ErrorCustom(error)})  #565 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(customFailure)  #559 (line in Coconut source)


if TYPE_CHECKING:  #568 (line in Coconut source)
    _coconut_typevar_A_6 = _coconut.typing.TypeVar("_coconut_typevar_A_6", infer_variance=True)  #568 (line in Coconut source)
    _coconut_typevar_M_1 = _coconut.typing.TypeVar("_coconut_typevar_M_1", infer_variance=True)  #568 (line in Coconut source)
    @_coconut.typing.overload  #568 (line in Coconut source)
    @_coconut_tco  #568 (line in Coconut source)
    def region(func: _coconut.typing.Callable[[ParseError], ParseError], p: Parsec[_coconut_typevar_A_6]) -> Parsec[_coconut_typevar_A_6]:  #568 (line in Coconut source)
        """
    region :: MonadParsec e s m => (ParseError s e -> ParseError s e) -> m a -> m a
    -- changes all of the errors of p, the registered ones too
    """  #568 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #568 (line in Coconut source)
    @_coconut.typing.overload  #568 (line in Coconut source)
    @_coconut_tco  #568 (line in Coconut source)
    def region(func: _coconut.typing.Callable[[ParseError], ParseError], p: _coconut_typevar_M_1) -> _coconut_typevar_M_1:  #568 (line in Coconut source)
        """
    region :: MonadParsec e s m => (ParseError s e -> ParseError s e) -> m a -> m a
    -- changes all of the errors of p, the registered ones too
    """  #568 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #568 (line in Coconut source)
    @_coconut_tco  #568 (line in Coconut source)
    def region(*_coconut_args: _coconut.typing.Any, **_coconut_kwargs: _coconut.typing.Any):  #568 (line in Coconut source)
        """
    region :: MonadParsec e s m => (ParseError s e -> ParseError s e) -> m a -> m a
    -- changes all of the errors of p, the registered ones too
    """  #568 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #568 (line in Coconut source)
else:  #568 (line in Coconut source)
    @_coconut_tco  #568 (line in Coconut source)
    @_coconut_match_params('0 func, p')  #572 (line in Coconut source)
    def region(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #568 (line in Coconut source)
        """
    region :: MonadParsec e s m => (ParseError s e -> ParseError s e) -> m a -> m a
    -- changes all of the errors of p, the registered ones too
    """  #568 (line in Coconut source)

        _coconut_match_check_2 = False  # type: _coconut.bool  #568 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #568 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #568 (line in Coconut source)
        if not _coconut_match_check_2:  #575 (line in Coconut source)
            if TYPE_CHECKING:  #575 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_sentinel  #575 (line in Coconut source)
                _coconut_match_set_name_p = _coconut_sentinel  #575 (line in Coconut source)
                func = _coconut_sentinel  #575 (line in Coconut source)
                p = _coconut_sentinel  #575 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("func" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("p" in _coconut_match_kwargs)):  #575 (line in Coconut source)
                _coconut_match_temp_99 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("func")  #575 (line in Coconut source)
                _coconut_match_temp_100 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("p")  #575 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_match_temp_99  #575 (line in Coconut source)
                _coconut_match_set_name_p = _coconut_match_temp_100  #575 (line in Coconut source)
                if not _coconut_match_kwargs:  #575 (line in Coconut source)
                    _coconut_match_check_2 = True  #575 (line in Coconut source)
            if _coconut_match_check_2:  #575 (line in Coconut source)
                func = _coconut_match_set_name_func  #575 (line in Coconut source)
                p = _coconut_match_set_name_p  #575 (line in Coconut source)

                return _coconut_tail_call_of(_errors.__bind__)(lambda before: _set_errors([]).__bind__(lambda _: (bind)(observing(p),  #576 (line in Coconut source)
                    (lambda result: _errors.__bind__(  #577 (line in Coconut source)
                        lambda during: _set_errors(list(map(func, during)) + before).__bind__(lambda _: _region_result(func, result)))))))  #578 (line in Coconut source)



        if _coconut_match_check_2 is False:  #568 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def region[A, M]:', _coconut_match_args, _coconut_match_kwargs)  #568 (line in Coconut source)




if TYPE_CHECKING:  #583 (line in Coconut source)
    @_coconut_tco  #583 (line in Coconut source)
    def _region_result(func: _coconut.typing.Callable[[ParseError], ParseError], result: Either[ParseError, T.Any]) -> Parsec[T.Any]:  #583 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #583 (line in Coconut source)
    def _coconut_case_def_exhaustiveness_check_0_1(func: _coconut.typing.Callable[[ParseError], ParseError], result: Either[ParseError, T.Any]) -> None:  #583 (line in Coconut source)
        if _coconut.isinstance(result, _coconut.unhandled_data_type(Left, 1)[0] or Left) or _coconut.isinstance(result, _coconut.unhandled_data_type(Right, 1)[0] or Right):  #583 (line in Coconut source)
            pass  #583 (line in Coconut source)
        else:  #583 (line in Coconut source)
            _coconut.match_must_be_total(result)  #583 (line in Coconut source)

else:  #583 (line in Coconut source)
    @_coconut_tco  #583 (line in Coconut source)
    @_coconut_match_params('2 func, result', {"func": '_coconut.typing.Callable[[ParseError], ParseError]', "result": 'Either[ParseError, T.Any]', "return": 'Parsec[T.Any]'})  #584 (line in Coconut source)
    def _region_result(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #583 (line in Coconut source)

        _coconut_match_check_3 = False  # type: _coconut.bool  #583 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #583 (line in Coconut source)

        if TYPE_CHECKING:  #583 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #583 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #583 (line in Coconut source)
        if not _coconut_match_check_3:  #585 (line in Coconut source)
            if TYPE_CHECKING:  #585 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_sentinel  #585 (line in Coconut source)
                _coconut_match_set_name_err = _coconut_sentinel  #585 (line in Coconut source)
                func = _coconut_sentinel  #585 (line in Coconut source)
                err = _coconut_sentinel  #585 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("func" not in _coconut_match_kwargs):  #585 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_match_args[0]  #585 (line in Coconut source)
                _coconut_match_temp_101 = _coconut_match_args[1]  #585 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_101, Left):  #585 (line in Coconut source)
                    _coconut_match_temp_102 = _coconut_match_fields(_coconut_match_temp_101, Left, 'Left', 1)  # type: _coconut_matched_fields  #585 (line in Coconut source)
                    if _coconut_match_temp_102 is not None:  #585 (line in Coconut source)
                        _coconut_match_set_name_err = _coconut_match_temp_102[0]  #585 (line in Coconut source)
                        if not _coconut_match_kwargs:  #585 (line in Coconut source)
                            _coconut_match_check_3 = True  #585 (line in Coconut source)
            if _coconut_match_check_3:  #585 (line in Coconut source)
                func = _coconut_match_set_name_func  #585 (line in Coconut source)
                err = _coconut_match_set_name_err  #585 (line in Coconut source)

                return _coconut_tail_call_of(parseError)(func(err))  #585 (line in Coconut source)

        if not _coconut_match_check_3:  #586 (line in Coconut source)
            if TYPE_CHECKING:  #586 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #586 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  #586 (line in Coconut source)
                x = _coconut_sentinel  #586 (line in Coconut source)
            if _coconut_match_args_len == 2:  #586 (line in Coconut source)
                _coconut_match_temp_103 = _coconut_match_args[1]  #586 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_103, Right):  #586 (line in Coconut source)
                    _coconut_match_temp_104 = _coconut_match_fields(_coconut_match_temp_103, Right, 'Right', 1)  # type: _coconut_matched_fields  #586 (line in Coconut source)
                    if _coconut_match_temp_104 is not None:  #586 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_104[0]  #586 (line in Coconut source)
                        if not _coconut_match_kwargs:  #586 (line in Coconut source)
                            _coconut_match_check_3 = True  #586 (line in Coconut source)
            if _coconut_match_check_3:  #586 (line in Coconut source)
                x = _coconut_match_set_name_x  #586 (line in Coconut source)

                return _Pure(x)  #586 (line in Coconut source)



        if _coconut_match_check_3 is False:  #583 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _region_result:', _coconut_match_args, _coconut_match_kwargs)  #583 (line in Coconut source)




@_coconut_tco  #589 (line in Coconut source)
def registerParseError(err: ParseError) -> Parsec[Unit]:  #589 (line in Coconut source)
    """
    registerParseError :: MonadParsec e s m => ParseError s e -> m ()
    -- records an error and goes on parsing: the parse fails at its end, with
    --  all of the recorded errors
    """  #594 (line in Coconut source)
    return _coconut_tail_call_of(_errors.__bind__)(lambda errors: _set_errors([err,] + errors))  #595 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(registerParseError)  #589 (line in Coconut source)


@_coconut_tco  #598 (line in Coconut source)
def registerFailure(unexpected: Maybe[ErrorItem], expected: _coconut.typing.Iterable[ErrorItem]) -> Parsec[Unit]:  #598 (line in Coconut source)
    """
    registerFailure :: MonadParsec e s m => Maybe (ErrorItem (Token s)) -> Set (ErrorItem (Token s)) -> m ()
    """  #601 (line in Coconut source)
    return _coconut_tail_call_of(getOffset.__bind__)(lambda offset: registerParseError(TrivialError(offset, unexpected, frozenset(expected))))  #602 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(registerFailure)  #598 (line in Coconut source)


@_coconut_tco  #605 (line in Coconut source)
def registerFancyFailure(errors: _coconut.typing.Iterable[ErrorFancy]) -> Parsec[Unit]:  #605 (line in Coconut source)
    """
    registerFancyFailure :: MonadParsec e s m => Set (ErrorFancy e) -> m ()
    """  #608 (line in Coconut source)
    return _coconut_tail_call_of(getOffset.__bind__)(lambda offset: registerParseError(FancyError(offset, frozenset(errors))))  #609 (line in Coconut source)


# Changing how a parser behaves:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(registerFancyFailure)  #605 (line in Coconut source)


if TYPE_CHECKING:  #615 (line in Coconut source)
    _coconut_typevar_A_7 = _coconut.typing.TypeVar("_coconut_typevar_A_7", infer_variance=True)  #615 (line in Coconut source)
    _coconut_typevar_M_2 = _coconut.typing.TypeVar("_coconut_typevar_M_2", infer_variance=True)  #615 (line in Coconut source)
    @_coconut.typing.overload  #615 (line in Coconut source)
    @_coconut_tco  #615 (line in Coconut source)
    def label(name: str, p: Parsec[_coconut_typevar_A_7]) -> Parsec[_coconut_typevar_A_7]:  #615 (line in Coconut source)
        """
    label :: MonadParsec e s m => String -> m a -> m a
    -- if p fails without consuming input, it says that it expected name
    """  #615 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #615 (line in Coconut source)
    @_coconut.typing.overload  #615 (line in Coconut source)
    @_coconut_tco  #615 (line in Coconut source)
    def label(name: str, p: _coconut_typevar_M_2) -> _coconut_typevar_M_2:  #615 (line in Coconut source)
        """
    label :: MonadParsec e s m => String -> m a -> m a
    -- if p fails without consuming input, it says that it expected name
    """  #615 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #615 (line in Coconut source)
    @_coconut_tco  #615 (line in Coconut source)
    def label(*_coconut_args: _coconut.typing.Any, **_coconut_kwargs: _coconut.typing.Any):  #615 (line in Coconut source)
        """
    label :: MonadParsec e s m => String -> m a -> m a
    -- if p fails without consuming input, it says that it expected name
    """  #615 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #615 (line in Coconut source)
else:  #615 (line in Coconut source)
    @_coconut_tco  #615 (line in Coconut source)
    @_coconut_match_params('0 name, p')  #619 (line in Coconut source)
    def label(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #615 (line in Coconut source)
        """
    label :: MonadParsec e s m => String -> m a -> m a
    -- if p fails without consuming input, it says that it expected name
    """  #615 (line in Coconut source)

        _coconut_match_check_4 = False  # type: _coconut.bool  #615 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #615 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #615 (line in Coconut source)
        if not _coconut_match_check_4:  #622 (line in Coconut source)
            if TYPE_CHECKING:  #622 (line in Coconut source)
                _coconut_match_set_name_name = _coconut_sentinel  #622 (line in Coconut source)
                _coconut_match_set_name_p = _coconut_sentinel  #622 (line in Coconut source)
                name = _coconut_sentinel  #622 (line in Coconut source)
                p = _coconut_sentinel  #622 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("name" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("p" in _coconut_match_kwargs)):  #622 (line in Coconut source)
                _coconut_match_temp_105 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("name")  #622 (line in Coconut source)
                _coconut_match_temp_106 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("p")  #622 (line in Coconut source)
                _coconut_match_set_name_name = _coconut_match_temp_105  #622 (line in Coconut source)
                _coconut_match_set_name_p = _coconut_match_temp_106  #622 (line in Coconut source)
                if not _coconut_match_kwargs:  #622 (line in Coconut source)
                    _coconut_match_check_4 = True  #622 (line in Coconut source)
            if _coconut_match_check_4:  #622 (line in Coconut source)
                name = _coconut_match_set_name_name  #622 (line in Coconut source)
                p = _coconut_match_set_name_p  #622 (line in Coconut source)

                return _coconut_tail_call_of(over_stack)("label", lambda q: _Label(asParsec(q), name), _parser(p))  #622 (line in Coconut source)





        if _coconut_match_check_4 is False:  #615 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def label[A, M]:', _coconut_match_args, _coconut_match_kwargs)  #615 (line in Coconut source)




@_coconut_tco  #628 (line in Coconut source)
def _coconut_op_U3c_U3f_U3e(p: T.Any, name: str) -> T.Any:  #628 (line in Coconut source)
    """
    (<?>) :: MonadParsec e s m => m a -> String -> m a
    """  #631 (line in Coconut source)
    return _coconut_tail_call_of(label)(name, p)  #632 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_op_U3c_U3f_U3e)  #628 (line in Coconut source)


if TYPE_CHECKING:  #635 (line in Coconut source)
    _coconut_typevar_A_8 = _coconut.typing.TypeVar("_coconut_typevar_A_8", infer_variance=True)  #635 (line in Coconut source)
    _coconut_typevar_M_3 = _coconut.typing.TypeVar("_coconut_typevar_M_3", infer_variance=True)  #635 (line in Coconut source)
    @_coconut.typing.overload  #635 (line in Coconut source)
    @_coconut_tco  #635 (line in Coconut source)
    def hidden(p: Parsec[_coconut_typevar_A_8]) -> Parsec[_coconut_typevar_A_8]:  #635 (line in Coconut source)
        """
    hidden :: MonadParsec e s m => m a -> m a
    -- leaves p out of what errors say was expected
    """  #635 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #635 (line in Coconut source)
    @_coconut.typing.overload  #635 (line in Coconut source)
    @_coconut_tco  #635 (line in Coconut source)
    def hidden(p: _coconut_typevar_M_3) -> _coconut_typevar_M_3:  #635 (line in Coconut source)
        """
    hidden :: MonadParsec e s m => m a -> m a
    -- leaves p out of what errors say was expected
    """  #635 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #635 (line in Coconut source)
    @_coconut_tco  #635 (line in Coconut source)
    def hidden(*_coconut_args: _coconut.typing.Any, **_coconut_kwargs: _coconut.typing.Any):  #635 (line in Coconut source)
        """
    hidden :: MonadParsec e s m => m a -> m a
    -- leaves p out of what errors say was expected
    """  #635 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #635 (line in Coconut source)
else:  #635 (line in Coconut source)
    @_coconut_tco  #635 (line in Coconut source)
    @_coconut_match_params('0 p')  #639 (line in Coconut source)
    def hidden(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #635 (line in Coconut source)
        """
    hidden :: MonadParsec e s m => m a -> m a
    -- leaves p out of what errors say was expected
    """  #635 (line in Coconut source)

        _coconut_match_check_5 = False  # type: _coconut.bool  #635 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #635 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #635 (line in Coconut source)
        if not _coconut_match_check_5:  #642 (line in Coconut source)
            if TYPE_CHECKING:  #642 (line in Coconut source)
                _coconut_match_set_name_p = _coconut_sentinel  #642 (line in Coconut source)
                p = _coconut_sentinel  #642 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("p" in _coconut_match_kwargs)):  #642 (line in Coconut source)
                _coconut_match_temp_107 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("p")  #642 (line in Coconut source)
                _coconut_match_set_name_p = _coconut_match_temp_107  #642 (line in Coconut source)
                if not _coconut_match_kwargs:  #642 (line in Coconut source)
                    _coconut_match_check_5 = True  #642 (line in Coconut source)
            if _coconut_match_check_5:  #642 (line in Coconut source)
                p = _coconut_match_set_name_p  #642 (line in Coconut source)

                return _coconut_tail_call_of(label)("", p)  #642 (line in Coconut source)



        if _coconut_match_check_5 is False:  #635 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def hidden[A, M]:', _coconut_match_args, _coconut_match_kwargs)  #635 (line in Coconut source)




if TYPE_CHECKING:  #645 (line in Coconut source)
    _coconut_typevar_A_9 = _coconut.typing.TypeVar("_coconut_typevar_A_9", infer_variance=True)  #645 (line in Coconut source)
    _coconut_typevar_M_4 = _coconut.typing.TypeVar("_coconut_typevar_M_4", infer_variance=True)  #645 (line in Coconut source)
    @_coconut.typing.overload  #645 (line in Coconut source)
    @_coconut_tco  #645 (line in Coconut source)
    def try_(p: Parsec[_coconut_typevar_A_9]) -> Parsec[_coconut_typevar_A_9]:  #645 (line in Coconut source)
        """
    try :: MonadParsec e s m => m a -> m a
    -- p, but if p fails after consuming input, as if it hadn't consumed any
    """  #645 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #645 (line in Coconut source)
    @_coconut.typing.overload  #645 (line in Coconut source)
    @_coconut_tco  #645 (line in Coconut source)
    def try_(p: _coconut_typevar_M_4) -> _coconut_typevar_M_4:  #645 (line in Coconut source)
        """
    try :: MonadParsec e s m => m a -> m a
    -- p, but if p fails after consuming input, as if it hadn't consumed any
    """  #645 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #645 (line in Coconut source)
    @_coconut_tco  #645 (line in Coconut source)
    def try_(*_coconut_args: _coconut.typing.Any, **_coconut_kwargs: _coconut.typing.Any):  #645 (line in Coconut source)
        """
    try :: MonadParsec e s m => m a -> m a
    -- p, but if p fails after consuming input, as if it hadn't consumed any
    """  #645 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #645 (line in Coconut source)
else:  #645 (line in Coconut source)
    @_coconut_tco  #645 (line in Coconut source)
    @_coconut_match_params('0 p')  #649 (line in Coconut source)
    def try_(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #645 (line in Coconut source)
        """
    try :: MonadParsec e s m => m a -> m a
    -- p, but if p fails after consuming input, as if it hadn't consumed any
    """  #645 (line in Coconut source)

        _coconut_match_check_6 = False  # type: _coconut.bool  #645 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #645 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #645 (line in Coconut source)
        if not _coconut_match_check_6:  #652 (line in Coconut source)
            if TYPE_CHECKING:  #652 (line in Coconut source)
                _coconut_match_set_name_p = _coconut_sentinel  #652 (line in Coconut source)
                p = _coconut_sentinel  #652 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("p" in _coconut_match_kwargs)):  #652 (line in Coconut source)
                _coconut_match_temp_108 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("p")  #652 (line in Coconut source)
                _coconut_match_set_name_p = _coconut_match_temp_108  #652 (line in Coconut source)
                if not _coconut_match_kwargs:  #652 (line in Coconut source)
                    _coconut_match_check_6 = True  #652 (line in Coconut source)
            if _coconut_match_check_6:  #652 (line in Coconut source)
                p = _coconut_match_set_name_p  #652 (line in Coconut source)

                return _coconut_tail_call_of(over_stack)("try_", _coconut_base_compose(asParsec, (_Try, 0, False)), _parser(p))  #652 (line in Coconut source)



        if _coconut_match_check_6 is False:  #645 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def try_[A, M]:', _coconut_match_args, _coconut_match_kwargs)  #645 (line in Coconut source)




if TYPE_CHECKING:  #655 (line in Coconut source)
    _coconut_typevar_A_10 = _coconut.typing.TypeVar("_coconut_typevar_A_10", infer_variance=True)  #655 (line in Coconut source)
    _coconut_typevar_M_5 = _coconut.typing.TypeVar("_coconut_typevar_M_5", infer_variance=True)  #655 (line in Coconut source)
    @_coconut.typing.overload  #655 (line in Coconut source)
    @_coconut_tco  #655 (line in Coconut source)
    def lookAhead(p: Parsec[_coconut_typevar_A_10]) -> Parsec[_coconut_typevar_A_10]:  #655 (line in Coconut source)
        """
    lookAhead :: MonadParsec e s m => m a -> m a
    -- p's result, without consuming input (if p fails after consuming
    --  input, lookAhead does too)
    """  #655 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #655 (line in Coconut source)
    @_coconut.typing.overload  #655 (line in Coconut source)
    @_coconut_tco  #655 (line in Coconut source)
    def lookAhead(p: _coconut_typevar_M_5) -> _coconut_typevar_M_5:  #655 (line in Coconut source)
        """
    lookAhead :: MonadParsec e s m => m a -> m a
    -- p's result, without consuming input (if p fails after consuming
    --  input, lookAhead does too)
    """  #655 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #655 (line in Coconut source)
    @_coconut_tco  #655 (line in Coconut source)
    def lookAhead(*_coconut_args: _coconut.typing.Any, **_coconut_kwargs: _coconut.typing.Any):  #655 (line in Coconut source)
        """
    lookAhead :: MonadParsec e s m => m a -> m a
    -- p's result, without consuming input (if p fails after consuming
    --  input, lookAhead does too)
    """  #655 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #655 (line in Coconut source)
else:  #655 (line in Coconut source)
    @_coconut_tco  #655 (line in Coconut source)
    @_coconut_match_params('0 p')  #660 (line in Coconut source)
    def lookAhead(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #655 (line in Coconut source)
        """
    lookAhead :: MonadParsec e s m => m a -> m a
    -- p's result, without consuming input (if p fails after consuming
    --  input, lookAhead does too)
    """  #655 (line in Coconut source)

        _coconut_match_check_7 = False  # type: _coconut.bool  #655 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #655 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #655 (line in Coconut source)
        if not _coconut_match_check_7:  #663 (line in Coconut source)
            if TYPE_CHECKING:  #663 (line in Coconut source)
                _coconut_match_set_name_p = _coconut_sentinel  #663 (line in Coconut source)
                p = _coconut_sentinel  #663 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("p" in _coconut_match_kwargs)):  #663 (line in Coconut source)
                _coconut_match_temp_109 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("p")  #663 (line in Coconut source)
                _coconut_match_set_name_p = _coconut_match_temp_109  #663 (line in Coconut source)
                if not _coconut_match_kwargs:  #663 (line in Coconut source)
                    _coconut_match_check_7 = True  #663 (line in Coconut source)
            if _coconut_match_check_7:  #663 (line in Coconut source)
                p = _coconut_match_set_name_p  #663 (line in Coconut source)

                return _coconut_tail_call_of(over_looking)("lookAhead", _coconut_base_compose(asParsec, (_LookAhead, 0, False)), _parser(p))  #663 (line in Coconut source)



        if _coconut_match_check_7 is False:  #655 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def lookAhead[A, M]:', _coconut_match_args, _coconut_match_kwargs)  #655 (line in Coconut source)




if TYPE_CHECKING:  #666 (line in Coconut source)
    @_coconut.typing.overload  #666 (line in Coconut source)
    @_coconut_tco  #666 (line in Coconut source)
    def notFollowedBy(p: Parsec[T.Any]) -> Parsec[Unit]:  #666 (line in Coconut source)
        """
    notFollowedBy :: MonadParsec e s m => m a -> m ()
    -- succeeds only if p fails, and never consumes input
    """  #666 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #666 (line in Coconut source)
    @_coconut.typing.overload  #666 (line in Coconut source)
    @_coconut_tco  #666 (line in Coconut source)
    def notFollowedBy(p: T.Any) -> T.Any:  #666 (line in Coconut source)
        """
    notFollowedBy :: MonadParsec e s m => m a -> m ()
    -- succeeds only if p fails, and never consumes input
    """  #666 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #666 (line in Coconut source)
    @_coconut_tco  #666 (line in Coconut source)
    def notFollowedBy(*_coconut_args: _coconut.typing.Any, **_coconut_kwargs: _coconut.typing.Any):  #666 (line in Coconut source)
        """
    notFollowedBy :: MonadParsec e s m => m a -> m ()
    -- succeeds only if p fails, and never consumes input
    """  #666 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #666 (line in Coconut source)
else:  #666 (line in Coconut source)
    @_coconut_tco  #666 (line in Coconut source)
    @_coconut_match_params('0 p')  #670 (line in Coconut source)
    def notFollowedBy(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #666 (line in Coconut source)
        """
    notFollowedBy :: MonadParsec e s m => m a -> m ()
    -- succeeds only if p fails, and never consumes input
    """  #666 (line in Coconut source)

        _coconut_match_check_8 = False  # type: _coconut.bool  #666 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #666 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #666 (line in Coconut source)
        if not _coconut_match_check_8:  #673 (line in Coconut source)
            if TYPE_CHECKING:  #673 (line in Coconut source)
                _coconut_match_set_name_p = _coconut_sentinel  #673 (line in Coconut source)
                p = _coconut_sentinel  #673 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("p" in _coconut_match_kwargs)):  #673 (line in Coconut source)
                _coconut_match_temp_110 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("p")  #673 (line in Coconut source)
                _coconut_match_set_name_p = _coconut_match_temp_110  #673 (line in Coconut source)
                if not _coconut_match_kwargs:  #673 (line in Coconut source)
                    _coconut_match_check_8 = True  #673 (line in Coconut source)
            if _coconut_match_check_8:  #673 (line in Coconut source)
                p = _coconut_match_set_name_p  #673 (line in Coconut source)

                return _coconut_tail_call_of(over_discarding)("notFollowedBy", _coconut_base_compose(asParsec, (_NotFollowedBy, 0, False)), _parser(p))  #673 (line in Coconut source)



        if _coconut_match_check_8 is False:  #666 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def notFollowedBy:', _coconut_match_args, _coconut_match_kwargs)  #666 (line in Coconut source)




if TYPE_CHECKING:  #676 (line in Coconut source)
    _coconut_typevar_A_11 = _coconut.typing.TypeVar("_coconut_typevar_A_11", infer_variance=True)  #676 (line in Coconut source)
    _coconut_typevar_B_3 = _coconut.typing.TypeVar("_coconut_typevar_B_3", infer_variance=True)  #676 (line in Coconut source)
    @_coconut.typing.overload  #676 (line in Coconut source)
    @_coconut_tco  #676 (line in Coconut source)
    def withRecovery(handler: _coconut.typing.Callable[[ParseError], Parsec[_coconut_typevar_B_3]], p: Parsec[_coconut_typevar_A_11]) -> Parsec[_coconut.typing.Union[_coconut_typevar_A_11, _coconut_typevar_B_3]]:  #676 (line in Coconut source)
        """
    withRecovery :: MonadParsec e s m => (ParseError s e -> m a) -> m a -> m a
    -- if p fails, goes on with handler from where it failed; to report
    --  several errors, handler can register the error and skip to a place
    --  where parsing makes sense again
    """  #676 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #676 (line in Coconut source)
    @_coconut.typing.overload  #676 (line in Coconut source)
    @_coconut_tco  #676 (line in Coconut source)
    def withRecovery(handler: _coconut.typing.Callable[[ParseError], T.Any], p: T.Any) -> T.Any:  #676 (line in Coconut source)
        """
    withRecovery :: MonadParsec e s m => (ParseError s e -> m a) -> m a -> m a
    -- if p fails, goes on with handler from where it failed; to report
    --  several errors, handler can register the error and skip to a place
    --  where parsing makes sense again
    """  #676 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #676 (line in Coconut source)
    @_coconut_tco  #676 (line in Coconut source)
    def withRecovery(*_coconut_args: _coconut.typing.Any, **_coconut_kwargs: _coconut.typing.Any):  #676 (line in Coconut source)
        """
    withRecovery :: MonadParsec e s m => (ParseError s e -> m a) -> m a -> m a
    -- if p fails, goes on with handler from where it failed; to report
    --  several errors, handler can register the error and skip to a place
    --  where parsing makes sense again
    """  #676 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #676 (line in Coconut source)
else:  #676 (line in Coconut source)
    @_coconut_tco  #676 (line in Coconut source)
    @_coconut_match_params('0 handler, p')  #682 (line in Coconut source)
    def withRecovery(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #676 (line in Coconut source)
        """
    withRecovery :: MonadParsec e s m => (ParseError s e -> m a) -> m a -> m a
    -- if p fails, goes on with handler from where it failed; to report
    --  several errors, handler can register the error and skip to a place
    --  where parsing makes sense again
    """  #676 (line in Coconut source)

        _coconut_match_check_9 = False  # type: _coconut.bool  #676 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #676 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #676 (line in Coconut source)
        if not _coconut_match_check_9:  #685 (line in Coconut source)
            if TYPE_CHECKING:  #685 (line in Coconut source)
                _coconut_match_set_name_handler = _coconut_sentinel  #685 (line in Coconut source)
                _coconut_match_set_name_p = _coconut_sentinel  #685 (line in Coconut source)
                handler = _coconut_sentinel  #685 (line in Coconut source)
                p = _coconut_sentinel  #685 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("handler" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("p" in _coconut_match_kwargs)):  #685 (line in Coconut source)
                _coconut_match_temp_111 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("handler")  #685 (line in Coconut source)
                _coconut_match_temp_112 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("p")  #685 (line in Coconut source)
                _coconut_match_set_name_handler = _coconut_match_temp_111  #685 (line in Coconut source)
                _coconut_match_set_name_p = _coconut_match_temp_112  #685 (line in Coconut source)
                if not _coconut_match_kwargs:  #685 (line in Coconut source)
                    _coconut_match_check_9 = True  #685 (line in Coconut source)
            if _coconut_match_check_9:  #685 (line in Coconut source)
                handler = _coconut_match_set_name_handler  #685 (line in Coconut source)
                p = _coconut_match_set_name_p  #685 (line in Coconut source)

                return _coconut_tail_call_of(over_recovery)("withRecovery", lambda h, q: _Recover(asParsec(q), h), handler, _parser(p))  #685 (line in Coconut source)



        if _coconut_match_check_9 is False:  #676 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def withRecovery[A, B]:', _coconut_match_args, _coconut_match_kwargs)  #676 (line in Coconut source)




if TYPE_CHECKING:  #688 (line in Coconut source)
    _coconut_typevar_A_12 = _coconut.typing.TypeVar("_coconut_typevar_A_12", infer_variance=True)  #688 (line in Coconut source)
    @_coconut.typing.overload  #688 (line in Coconut source)
    @_coconut_tco  #688 (line in Coconut source)
    def observing(p: Parsec[_coconut_typevar_A_12]) -> Parsec[Either[ParseError, _coconut_typevar_A_12]]:  #688 (line in Coconut source)
        """
    observing :: MonadParsec e s m => m a -> m (Either (ParseError s e) a)
    -- gives p's error as a Left, instead of failing (wherever p stopped)
    """  #688 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #688 (line in Coconut source)
    @_coconut.typing.overload  #688 (line in Coconut source)
    @_coconut_tco  #688 (line in Coconut source)
    def observing(p: T.Any) -> T.Any:  #688 (line in Coconut source)
        """
    observing :: MonadParsec e s m => m a -> m (Either (ParseError s e) a)
    -- gives p's error as a Left, instead of failing (wherever p stopped)
    """  #688 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #688 (line in Coconut source)
    @_coconut_tco  #688 (line in Coconut source)
    def observing(*_coconut_args: _coconut.typing.Any, **_coconut_kwargs: _coconut.typing.Any):  #688 (line in Coconut source)
        """
    observing :: MonadParsec e s m => m a -> m (Either (ParseError s e) a)
    -- gives p's error as a Left, instead of failing (wherever p stopped)
    """  #688 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #688 (line in Coconut source)
else:  #688 (line in Coconut source)
    @_coconut_tco  #688 (line in Coconut source)
    @_coconut_match_params('0 p')  #692 (line in Coconut source)
    def observing(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #688 (line in Coconut source)
        """
    observing :: MonadParsec e s m => m a -> m (Either (ParseError s e) a)
    -- gives p's error as a Left, instead of failing (wherever p stopped)
    """  #688 (line in Coconut source)

        _coconut_match_check_10 = False  # type: _coconut.bool  #688 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #688 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #688 (line in Coconut source)
        if not _coconut_match_check_10:  #695 (line in Coconut source)
            if TYPE_CHECKING:  #695 (line in Coconut source)
                _coconut_match_set_name_p = _coconut_sentinel  #695 (line in Coconut source)
                p = _coconut_sentinel  #695 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("p" in _coconut_match_kwargs)):  #695 (line in Coconut source)
                _coconut_match_temp_113 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("p")  #695 (line in Coconut source)
                _coconut_match_set_name_p = _coconut_match_temp_113  #695 (line in Coconut source)
                if not _coconut_match_kwargs:  #695 (line in Coconut source)
                    _coconut_match_check_10 = True  #695 (line in Coconut source)
            if _coconut_match_check_10:  #695 (line in Coconut source)
                p = _coconut_match_set_name_p  #695 (line in Coconut source)

                return _coconut_tail_call_of(over_observing)("observing", _coconut_base_compose(asParsec, (_Observe, 0, False)), _parser(p))  #695 (line in Coconut source)


# Primitive parsers:



        if _coconut_match_check_10 is False:  #688 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def observing[A]:', _coconut_match_args, _coconut_match_kwargs)  #688 (line in Coconut source)




@_coconut_tco  #701 (line in Coconut source)
def _chunk(inp: T.Any, start: int, end: int) -> T.Any:  #701 (line in Coconut source)
    """Some tokens, as they are in a Tokens (hashable)."""  #702 (line in Coconut source)
    _coconut_where_chunk_0 = inp[start:end]  #704 (line in Coconut source)


    if (isinstance)(_coconut_where_chunk_0, (str, bytes)):  #703 (line in Coconut source)
        return _coconut_where_chunk_0  #703 (line in Coconut source)
    return _coconut_tail_call_of(tuple)(_coconut_where_chunk_0)  #703 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_chunk)  #701 (line in Coconut source)


@_coconut_tco  #707 (line in Coconut source)
def _item_at(st: _St, idx: int) -> ErrorItem:  #707 (line in Coconut source)
    if idx < len(st.inp):  #708 (line in Coconut source)
        return _coconut_tail_call_of(Tokens)(_chunk(st.inp, idx, idx + 1))  #708 (line in Coconut source)
    return _coconut_tail_call_of(EndOfInput)()  #708 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_item_at)  #707 (line in Coconut source)


if TYPE_CHECKING:  #711 (line in Coconut source)
    @_coconut_tco  #711 (line in Coconut source)
    def _token_like(inp: T.Any, tok: T.Any) -> T.Any:  #711 (line in Coconut source)
        """A token as a chunk of the same type as the input."""  #711 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #711 (line in Coconut source)
else:  #711 (line in Coconut source)
    @_coconut_tco  #711 (line in Coconut source)
    @_coconut_match_params('1 inp, tok', {"inp": 'T.Any', "tok": 'T.Any', "return": 'T.Any'})  #712 (line in Coconut source)
    def _token_like(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #711 (line in Coconut source)
        """A token as a chunk of the same type as the input."""  #711 (line in Coconut source)

        _coconut_match_check_11 = False  # type: _coconut.bool  #711 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #711 (line in Coconut source)

        if TYPE_CHECKING:  #711 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #711 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #711 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #711 (line in Coconut source)
        if not _coconut_match_check_11:  #714 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #714 (line in Coconut source)
            if TYPE_CHECKING:  #714 (line in Coconut source)
                _coconut_match_set_name_tok = _coconut_sentinel  #714 (line in Coconut source)
                tok = _coconut_sentinel  #714 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("tok" in _coconut_match_kwargs)):  #714 (line in Coconut source)
                if (isinstance)(_coconut_match_args[0], str):  #714 (line in Coconut source)
                    _coconut_match_temp_114 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("tok")  #714 (line in Coconut source)
                    _coconut_match_set_name_tok = _coconut_match_temp_114  #714 (line in Coconut source)
                    if not _coconut_match_kwargs:  #714 (line in Coconut source)
                        _coconut_match_check_11 = True  #714 (line in Coconut source)
            if _coconut_match_check_11:  #714 (line in Coconut source)
                tok = _coconut_match_set_name_tok  #714 (line in Coconut source)

                return tok  #714 (line in Coconut source)

        if not _coconut_match_check_11:  #715 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #715 (line in Coconut source)
            if TYPE_CHECKING:  #715 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #715 (line in Coconut source)
                _coconut_match_set_name_tok = _coconut_sentinel  #715 (line in Coconut source)
                tok = _coconut_sentinel  #715 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("tok" in _coconut_match_kwargs)):  #715 (line in Coconut source)
                if (isinstance)(_coconut_match_args[0], bytes):  #715 (line in Coconut source)
                    _coconut_match_temp_115 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("tok")  #715 (line in Coconut source)
                    _coconut_match_set_name_tok = _coconut_match_temp_115  #715 (line in Coconut source)
                    if not _coconut_match_kwargs:  #715 (line in Coconut source)
                        _coconut_match_check_11 = True  #715 (line in Coconut source)
            if _coconut_match_check_11:  #715 (line in Coconut source)
                tok = _coconut_match_set_name_tok  #715 (line in Coconut source)

                if (isinstance)(tok, bytes):  #715 (line in Coconut source)
                    return tok  #715 (line in Coconut source)
                return _coconut_tail_call_of(bytes)([tok,])  #715 (line in Coconut source)

        if not _coconut_match_check_11:  #716 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #716 (line in Coconut source)
            if TYPE_CHECKING:  #716 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #716 (line in Coconut source)
                _coconut_match_set_name_tok = _coconut_sentinel  #716 (line in Coconut source)
                tok = _coconut_sentinel  #716 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("tok" in _coconut_match_kwargs)):  #716 (line in Coconut source)
                _coconut_match_temp_116 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("tok")  #716 (line in Coconut source)
                _coconut_match_set_name_tok = _coconut_match_temp_116  #716 (line in Coconut source)
                if not _coconut_match_kwargs:  #716 (line in Coconut source)
                    _coconut_match_check_11 = True  #716 (line in Coconut source)
            if _coconut_match_check_11:  #716 (line in Coconut source)
                tok = _coconut_match_set_name_tok  #716 (line in Coconut source)

                return (tok,)  #716 (line in Coconut source)


#: eof :: MonadParsec e s m => m ()
#: -- succeeds only at the end of the input

        if _coconut_match_check_11 is False:  #711 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _token_like:', _coconut_match_args, _coconut_match_kwargs)  #711 (line in Coconut source)




eof: Parsec[Unit] = _Prim(lambda st, idx: (  #721 (line in Coconut source)
    _Ok((), idx, st, _no_hints, False) if idx >= len(st.inp)  #722 (line in Coconut source)
    else _failed(st, idx, Just(_item_at(st, idx)), _coconut.frozenset([EndOfInput()]))))  #723 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #721 (line in Coconut source)


_coconut_typevar_A_13 = _coconut.typing.TypeVar("_coconut_typevar_A_13", infer_variance=True)  #727 (line in Coconut source)

def token(test: _coconut.typing.Callable[[T.Any], Maybe[_coconut_typevar_A_13]], expected: _coconut.typing.Iterable[ErrorItem]) -> Parsec[_coconut_typevar_A_13]:  #727 (line in Coconut source)
    """
    token :: MonadParsec e s m => (Token s -> Maybe a) -> Set (ErrorItem (Token s)) -> m a
    -- accepts one token, if test returns a Just for it
    """  #731 (line in Coconut source)
    return _Prim(_coconut_partial(_token, test, frozenset(expected)))  #732 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(token)  #727 (line in Coconut source)


@_coconut_tco  #735 (line in Coconut source)
def _token(test: _coconut.typing.Callable[[T.Any], Maybe[T.Any]], expected: _Hints, st: _St, idx: int) -> _Reply:  #735 (line in Coconut source)
    _coconut_case_match_to_8 = test(st.inp[idx]) if idx < len(st.inp) else nothing  #736 (line in Coconut source)
    _coconut_case_match_check_8 = False  # type: _coconut.bool  #737 (line in Coconut source)
    if TYPE_CHECKING:  #737 (line in Coconut source)
        _coconut_case_match_to_8_orig = _coconut_case_match_to_8  #737 (line in Coconut source)
        _coconut_match_set_name_x = _coconut_sentinel  #737 (line in Coconut source)
        x = _coconut_sentinel  #737 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_8, Just):  #737 (line in Coconut source)
        _coconut_match_temp_117 = _coconut_match_fields(_coconut_case_match_to_8, Just, 'Just', 1)  # type: _coconut_matched_fields  #737 (line in Coconut source)
        if _coconut_match_temp_117 is not None:  #737 (line in Coconut source)
            _coconut_match_set_name_x = _coconut_match_temp_117[0]  #737 (line in Coconut source)
            _coconut_case_match_check_8 = True  #737 (line in Coconut source)
    if _coconut_case_match_check_8:  #737 (line in Coconut source)
        x = _coconut_match_set_name_x  #737 (line in Coconut source)
    if _coconut_case_match_check_8 is True:  #737 (line in Coconut source)
        return _Ok(x, idx + 1, st, _no_hints, True)  #737 (line in Coconut source)
    if _coconut_case_match_check_8 is False:  #738 (line in Coconut source)
        if TYPE_CHECKING:  #738 (line in Coconut source)
            _coconut_case_match_to_8 = _coconut_case_match_to_8_orig  #738 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_8, Nothing):  #738 (line in Coconut source)
            _coconut_match_temp_118 = _coconut_match_fields(_coconut_case_match_to_8, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #738 (line in Coconut source)
            if _coconut_match_temp_118 is not None:  #738 (line in Coconut source)
                _coconut_case_match_check_8 = True  #738 (line in Coconut source)
        if _coconut_case_match_check_8 is True:  #738 (line in Coconut source)
            return _coconut_tail_call_of(_failed)(st, idx, Just(_item_at(st, idx)), expected)  #738 (line in Coconut source)


    if _coconut_case_match_check_8 is False:  #736 (line in Coconut source)
        if TYPE_CHECKING:  #736 (line in Coconut source)
            _coconut_case_match_to_8 = _coconut_case_match_to_8_orig  #736 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_8, _coconut.unhandled_data_type(Just, 1)[0] or Just) or _coconut.isinstance(_coconut_case_match_to_8, _coconut.unhandled_data_type(Nothing, 0)[0] or Nothing):  #736 (line in Coconut source)
                _coconut.match_already_handled()  #736 (line in Coconut source)
            else:  #736 (line in Coconut source)
                _coconut.match_must_be_total(_coconut_case_match_to_8)  #736 (line in Coconut source)
                _coconut.match_unhandled(_coconut_case_match_to_8)  #736 (line in Coconut source)

    raise _coconut_MatchError('return match test(st.inp[idx]) if idx < len(st.inp) else nothing:', _coconut_case_match_to_8)  #736 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_token)  #735 (line in Coconut source)


def satisfy(pred: _coconut.typing.Callable[[T.Any], bool]) -> Parsec[T.Any]:  #741 (line in Coconut source)
    """
    satisfy :: MonadParsec e s m => (Token s -> Bool) -> m (Token s)
    """  #744 (line in Coconut source)
    return _Prim(lambda st, idx: (  #745 (line in Coconut source)
        _Ok(st.inp[idx], idx + 1, st, _no_hints, True) if idx < len(st.inp) and pred(st.inp[idx])  #746 (line in Coconut source)
        else _failed(st, idx, Just(_item_at(st, idx)), _no_hints)))  #747 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(satisfy)  #741 (line in Coconut source)


def single(tok: T.Any) -> Parsec[T.Any]:  #751 (line in Coconut source)
    """
    single :: MonadParsec e s m => Token s -> m (Token s)
    -- exactly the token tok
    """  #755 (line in Coconut source)
    return _Prim(lambda st, idx: (  #756 (line in Coconut source)
        _Ok(tok, idx + 1, st, _no_hints, True) if idx < len(st.inp) and st.inp[idx] == tok  #757 (line in Coconut source)
        else _failed(st, idx, Just(_item_at(st, idx)), _coconut.frozenset([Tokens(_token_like(st.inp, tok))]))))  #758 (line in Coconut source)


#: anySingle :: MonadParsec e s m => m (Token s)
if not TYPE_CHECKING: _coconut_lazy_annotate_def(single)  #751 (line in Coconut source)


anySingle: Parsec[T.Any] = satisfy(const(True))  #763 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #763 (line in Coconut source)


@_coconut_tco  #766 (line in Coconut source)
def anySingleBut(tok: T.Any) -> Parsec[T.Any]:  #766 (line in Coconut source)
    """
    anySingleBut :: MonadParsec e s m => Token s -> m (Token s)
    """  #769 (line in Coconut source)
    return _coconut_tail_call_of(satisfy)(((lambda _: _ != tok) if TYPE_CHECKING else _coconut_implicit_lambda(lambda _=None: _ != tok)))  #770 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(anySingleBut)  #766 (line in Coconut source)


@_coconut_tco  #773 (line in Coconut source)
def oneOf(toks: T.Any) -> Parsec[T.Any]:  #773 (line in Coconut source)
    """
    oneOf :: (Foldable f, MonadParsec e s m) => f (Token s) -> m (Token s)
    """  #776 (line in Coconut source)
    return _coconut_tail_call_of(satisfy)(((lambda _: _ in toks) if TYPE_CHECKING else _coconut_implicit_lambda(lambda _=None: _ in toks)))  #777 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(oneOf)  #773 (line in Coconut source)


@_coconut_tco  #780 (line in Coconut source)
def noneOf(toks: T.Any) -> Parsec[T.Any]:  #780 (line in Coconut source)
    """
    noneOf :: (Foldable f, MonadParsec e s m) => f (Token s) -> m (Token s)
    """  #783 (line in Coconut source)
    return _coconut_tail_call_of(satisfy)(((lambda _: _ not in toks) if TYPE_CHECKING else _coconut_implicit_lambda(lambda _=None: _ not in toks)))  #784 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(noneOf)  #780 (line in Coconut source)


def tokens(same: _coconut.typing.Callable[[T.Any, T.Any], bool], toks: T.Any) -> Parsec[T.Any]:  #787 (line in Coconut source)
    """
    tokens :: MonadParsec e s m => (Tokens s -> Tokens s -> Bool) -> Tokens s -> m (Tokens s)
    -- as many tokens as toks has, if same(toks, those tokens); it gives the
    --  ones in the input, and never consumes input if it fails
    """  #792 (line in Coconut source)
    return _Prim(_coconut_partial(_tokens, same, toks))  #793 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(tokens)  #787 (line in Coconut source)


@_coconut_tco  #796 (line in Coconut source)
def _tokens(same: _coconut.typing.Callable[[T.Any, T.Any], bool], toks: T.Any, st: _St, idx: int) -> _Reply:  #796 (line in Coconut source)
    _coconut_where_end_0 = idx + len(toks)  #806 (line in Coconut source)
    _coconut_where_found_0 = st.inp[idx:_coconut_where_end_0]  #807 (line in Coconut source)


    if len(_coconut_where_found_0) == len(toks) and same(toks, _coconut_where_found_0):  #798 (line in Coconut source)
        return _Ok(_coconut_where_found_0, _coconut_where_end_0, st, _no_hints, _coconut_where_end_0 > idx)  #798 (line in Coconut source)
    return _coconut_tail_call_of(_failed)(  #799 (line in Coconut source)
            st,  #800 (line in Coconut source)
            idx,  #801 (line in Coconut source)
            Just(Tokens(_chunk(st.inp, idx, _coconut_where_end_0)) if len(_coconut_where_found_0) else EndOfInput()),  #802 (line in Coconut source)
            _coconut.frozenset([Tokens(_chunk(toks, 0, len(toks)))]))  #803 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_tokens)  #796 (line in Coconut source)


@_coconut_tco  #810 (line in Coconut source)
def chunk(toks: T.Any) -> Parsec[T.Any]:  #810 (line in Coconut source)
    """
    chunk :: MonadParsec e s m => Tokens s -> m (Tokens s)
    -- exactly the tokens toks
    """  #814 (line in Coconut source)
    return _coconut_tail_call_of(tokens)((_coconut.operator.eq), toks)  #815 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(chunk)  #810 (line in Coconut source)


def takeWhileP(name: Maybe[str], pred: _coconut.typing.Callable[[T.Any], bool]) -> Parsec[T.Any]:  #818 (line in Coconut source)
    """
    takeWhileP :: MonadParsec e s m => Maybe String -> (Token s -> Bool) -> m (Tokens s)
    -- as many tokens as satisfy pred, in one chunk (which is much faster
    --  than many(satisfy(pred))); name is what errors call one of them
    """  #823 (line in Coconut source)
    _coconut_where_hints_0 = _named(name)  #827 (line in Coconut source)


    return _Prim(lambda st, idx: ((lambda end: (  #824 (line in Coconut source)
        _Ok(st.inp[idx:end], end, st, _coconut_where_hints_0, end >  #825 (line in Coconut source)
        idx))))(_span(pred, st.inp, idx)))  #824 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(takeWhileP)  #818 (line in Coconut source)


def takeWhile1P(name: Maybe[str], pred: _coconut.typing.Callable[[T.Any], bool]) -> Parsec[T.Any]:  #830 (line in Coconut source)
    """
    takeWhile1P :: MonadParsec e s m => Maybe String -> (Token s -> Bool) -> m (Tokens s)
    -- like takeWhileP, but fails if there aren't any
    """  #834 (line in Coconut source)
    _coconut_where_hints_1 = _named(name)  #839 (line in Coconut source)


    return _Prim(lambda st, idx: ((lambda end: (  #835 (line in Coconut source)
        _Ok(st.inp[idx:end], end, st, _coconut_where_hints_1, True) if end > idx  #836 (line in Coconut source)
        else _failed(st, idx, Just(_item_at(st, idx)), _coconut_where_hints_1))))(  #837 (line in Coconut source)
        _span(pred, st.inp, idx)))  #835 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(takeWhile1P)  #830 (line in Coconut source)


def takeP(name: Maybe[str], n: int) -> Parsec[T.Any]:  #842 (line in Coconut source)
    """
    takeP :: MonadParsec e s m => Maybe String -> Int -> m (Tokens s)
    -- exactly n tokens, whatever they are
    """  #846 (line in Coconut source)
    _coconut_where_size_0 = max(n, 0)  #851 (line in Coconut source)


    return _Prim(lambda st, idx: (  #847 (line in Coconut source)
        _Ok(st.inp[idx:idx + _coconut_where_size_0], idx + _coconut_where_size_0, st, _no_hints, _coconut_where_size_0 > 0) if idx + _coconut_where_size_0 <= len(st.inp)  #848 (line in Coconut source)
        else _Failed(TrivialError(len(st.inp) + st.shift, Just(EndOfInput()), _named(name)), idx, st, False)))  #849 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(takeP)  #842 (line in Coconut source)


if TYPE_CHECKING:  #854 (line in Coconut source)
    def _named(name: Maybe[str]) -> _Hints:  #854 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #854 (line in Coconut source)
else:  #854 (line in Coconut source)
    @_coconut_match_params('1 name', {"name": 'Maybe[str]', "return": '_Hints'})  #854 (line in Coconut source)
    def _named(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #854 (line in Coconut source)

        _coconut_match_check_12 = False  # type: _coconut.bool  #854 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #854 (line in Coconut source)

        if TYPE_CHECKING:  #854 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #854 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #854 (line in Coconut source)
        if not _coconut_match_check_12:  #856 (line in Coconut source)
            if TYPE_CHECKING:  #856 (line in Coconut source)
                _coconut_match_set_name_name = _coconut_sentinel  #856 (line in Coconut source)
                name = _coconut_sentinel  #856 (line in Coconut source)
            if _coconut_match_args_len == 1:  #856 (line in Coconut source)
                _coconut_match_temp_119 = _coconut_match_args[0]  #856 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_119, Just):  #856 (line in Coconut source)
                    _coconut_match_temp_120 = _coconut_match_fields(_coconut_match_temp_119, Just, 'Just', 1)  # type: _coconut_matched_fields  #856 (line in Coconut source)
                    if _coconut_match_temp_120 is not None:  #856 (line in Coconut source)
                        _coconut_match_set_name_name = _coconut_match_temp_120[0]  #856 (line in Coconut source)
                        if not _coconut_match_kwargs:  #856 (line in Coconut source)
                            _coconut_match_check_12 = True  #856 (line in Coconut source)
            if _coconut_match_check_12:  #856 (line in Coconut source)
                name = _coconut_match_set_name_name  #856 (line in Coconut source)
                if name:  #856 (line in Coconut source)

                    return _coconut.frozenset([Label(name)])  #856 (line in Coconut source)
                else:  #856 (line in Coconut source)
                    _coconut_match_check_12 = False  #856 (line in Coconut source)

        if not _coconut_match_check_12:  #857 (line in Coconut source)
            if TYPE_CHECKING:  #857 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #857 (line in Coconut source)
            if _coconut_match_args_len == 1:  #857 (line in Coconut source)
                if not _coconut_match_kwargs:  #857 (line in Coconut source)
                    _coconut_match_check_12 = True  #857 (line in Coconut source)
            if _coconut_match_check_12:  #857 (line in Coconut source)

                return _no_hints  #857 (line in Coconut source)


#: takeRest :: MonadParsec e s m => m (Tokens s)
#: -- the rest of the input

        if _coconut_match_check_12 is False:  #854 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _named:', _coconut_match_args, _coconut_match_kwargs)  #854 (line in Coconut source)




takeRest: Parsec[T.Any] = takeWhileP(nothing, const(True))  #862 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #862 (line in Coconut source)

#: atEnd :: MonadParsec e s m => m Bool
atEnd: Parsec[bool] = _Prim(lambda st, idx: _Ok(idx >= len(st.inp), idx, st, _no_hints, False))  #865 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #865 (line in Coconut source)


# The parser's state:


@_coconut_tco  #871 (line in Coconut source)
def _state(st: _St, idx: int) -> State:  #871 (line in Coconut source)
    return _coconut_tail_call_of(State)(st.inp[idx:], idx + st.shift, _pos_state(st.source), st.errors)  #872 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_state)  #871 (line in Coconut source)


def _from_state(state: State) -> _St:  #875 (line in Coconut source)
    return _St(state.stateInput, state.stateOffset, _source(state.statePosState), list(state.stateParseErrors))  #876 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_from_state)  #875 (line in Coconut source)


_coconut_typevar_A_14 = _coconut.typing.TypeVar("_coconut_typevar_A_14", infer_variance=True)  #879 (line in Coconut source)

def _query(func: _coconut.typing.Callable[[_St, int], _coconut_typevar_A_14]) -> Parsec[_coconut_typevar_A_14]:  #879 (line in Coconut source)
    return _Prim(lambda st, idx: _Ok(func(st, idx), idx, st, _no_hints, False))  #880 (line in Coconut source)


#: getParserState :: MonadParsec e s m => m (State s e)
if not TYPE_CHECKING: _coconut_lazy_annotate_def(_query)  #879 (line in Coconut source)


getParserState: Parsec[State] = _query(_state)  #884 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #884 (line in Coconut source)

#: getInput :: MonadParsec e s m => m s
#: -- the rest of the input
getInput: Parsec[T.Any] = _query(lambda st, idx: st.inp[idx:])  #888 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #888 (line in Coconut source)

#: getOffset :: MonadParsec e s m => m Int
#: -- how many tokens have been parsed (much faster than getSourcePos)
getOffset: Parsec[int] = _query(lambda st, idx: idx + st.shift)  #892 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #892 (line in Coconut source)

_errors: Parsec[T.List[ParseError]] = _query(lambda st, _: st.errors)  #894 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #894 (line in Coconut source)


def _set_errors(errors: T.List[ParseError]) -> Parsec[Unit]:  #897 (line in Coconut source)
    return _Prim(lambda st, idx: _Ok((), idx, st._replace(errors=errors), _no_hints, False))  #898 (line in Coconut source)


#: getSourcePos :: MonadParsec e s m => m SourcePos
#: -- the current line and column (which takes time to find)
if not TYPE_CHECKING: _coconut_lazy_annotate_def(_set_errors)  #897 (line in Coconut source)


getSourcePos: Parsec[SourcePos] = _Prim(lambda st, idx:  #903 (line in Coconut source)
    ((lambda source: _Ok(source.pos, idx, st._replace(source=source), _no_hints, False)))(  #904 (line in Coconut source)
    _move_to(idx + st.shift, st.source)))  #903 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #903 (line in Coconut source)


def updateParserState(func: _coconut.typing.Callable[[State], State]) -> Parsec[Unit]:  #908 (line in Coconut source)
    """
    updateParserState :: MonadParsec e s m => (State s e -> State s e) -> m ()
    """  #911 (line in Coconut source)
    return _Prim(lambda st, idx: _Ok((), 0, _from_state(func(_state(st, idx))), _no_hints, False))  #912 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(updateParserState)  #908 (line in Coconut source)


@_coconut_tco  #915 (line in Coconut source)
def setParserState(state: State) -> Parsec[Unit]:  #915 (line in Coconut source)
    """
    setParserState :: MonadParsec e s m => State s e -> m ()
    """  #918 (line in Coconut source)
    return _coconut_tail_call_of(updateParserState)(const(state))  #919 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(setParserState)  #915 (line in Coconut source)


def setInput(inp: T.Any) -> Parsec[Unit]:  #922 (line in Coconut source)
    """
    setInput :: MonadParsec e s m => s -> m ()
    -- goes on with inp in place of the rest of the input
    """  #926 (line in Coconut source)
    return _Prim(lambda st, idx: _Ok((), 0, st._replace(inp=inp, shift=idx + st.shift), _no_hints, False))  #927 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(setInput)  #922 (line in Coconut source)


def setOffset(offset: int) -> Parsec[Unit]:  #930 (line in Coconut source)
    """
    setOffset :: MonadParsec e s m => Int -> m ()
    """  #933 (line in Coconut source)
    return _Prim(lambda st, idx: _Ok((), idx, st._replace(shift=offset - idx), _no_hints, False))  #934 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(setOffset)  #930 (line in Coconut source)


if TYPE_CHECKING:  #937 (line in Coconut source)
    _coconut_typevar_A_15 = _coconut.typing.TypeVar("_coconut_typevar_A_15", infer_variance=True)  #937 (line in Coconut source)
    @_coconut.typing.overload  #937 (line in Coconut source)
    @_coconut_tco  #937 (line in Coconut source)
    def match_(p: Parsec[_coconut_typevar_A_15]) -> Parsec[(_coconut.typing.Tuple[T.Any, _coconut_typevar_A_15])]:  #937 (line in Coconut source)
        """
    match :: MonadParsec e s m => m a -> m (Tokens s, a)
    -- p's result, along with the part of the input that it parsed
    """  #937 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #937 (line in Coconut source)
    @_coconut.typing.overload  #937 (line in Coconut source)
    @_coconut_tco  #937 (line in Coconut source)
    def match_(p: T.Any) -> T.Any:  #937 (line in Coconut source)
        """
    match :: MonadParsec e s m => m a -> m (Tokens s, a)
    -- p's result, along with the part of the input that it parsed
    """  #937 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #937 (line in Coconut source)
    @_coconut_tco  #937 (line in Coconut source)
    def match_(*_coconut_args: _coconut.typing.Any, **_coconut_kwargs: _coconut.typing.Any):  #937 (line in Coconut source)
        """
    match :: MonadParsec e s m => m a -> m (Tokens s, a)
    -- p's result, along with the part of the input that it parsed
    """  #937 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #937 (line in Coconut source)
else:  #937 (line in Coconut source)
    @_coconut_tco  #937 (line in Coconut source)
    @_coconut_match_params('0 p')  #941 (line in Coconut source)
    def match_(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #937 (line in Coconut source)
        """
    match :: MonadParsec e s m => m a -> m (Tokens s, a)
    -- p's result, along with the part of the input that it parsed
    """  #937 (line in Coconut source)

        _coconut_match_check_13 = False  # type: _coconut.bool  #937 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #937 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #937 (line in Coconut source)
        if not _coconut_match_check_13:  #944 (line in Coconut source)
            if TYPE_CHECKING:  #944 (line in Coconut source)
                _coconut_match_set_name_p = _coconut_sentinel  #944 (line in Coconut source)
                p = _coconut_sentinel  #944 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("p" in _coconut_match_kwargs)):  #944 (line in Coconut source)
                _coconut_match_temp_121 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("p")  #944 (line in Coconut source)
                _coconut_match_set_name_p = _coconut_match_temp_121  #944 (line in Coconut source)
                if not _coconut_match_kwargs:  #944 (line in Coconut source)
                    _coconut_match_check_13 = True  #944 (line in Coconut source)
            if _coconut_match_check_13:  #944 (line in Coconut source)
                p = _coconut_match_set_name_p  #944 (line in Coconut source)

                if TYPE_CHECKING:  #947 (line in Coconut source)
                    _coconut_lambda_0 = (lambda _coconut_lambda_arg_0: ([(((bind)(p, (lambda x: getOffset.__fmap__(lambda end: (inp[start:start + end - offset], x)))))) for [inp, start, offset] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #947 (line in Coconut source)
                else:  #947 (line in Coconut source)
                    @_coconut_tco  #947 (line in Coconut source)
                    @_coconut_match_params('1 _coconut_match_arg_0')  #947 (line in Coconut source)
                    def _coconut_lambda_0(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #947 (line in Coconut source)
                        _coconut_match_check_14 = False  #947 (line in Coconut source)
                        if TYPE_CHECKING:  #947 (line in Coconut source)
                            _coconut_match_set_name_inp = _coconut_sentinel  #947 (line in Coconut source)
                            _coconut_match_set_name_start = _coconut_sentinel  #947 (line in Coconut source)
                            _coconut_match_set_name_offset = _coconut_sentinel  #947 (line in Coconut source)
                            inp = _coconut_sentinel  #947 (line in Coconut source)
                            start = _coconut_sentinel  #947 (line in Coconut source)
                            offset = _coconut_sentinel  #947 (line in Coconut source)
                        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #947 (line in Coconut source)

                        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #947 (line in Coconut source)
                        if _coconut_match_args_len == 1:  #947 (line in Coconut source)
                            _coconut_match_temp_122 = _coconut_match_args[0]  #947 (line in Coconut source)
                            if ((_coconut.isinstance(_coconut_match_temp_122, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_122, _coconut.list) or _coconut.isinstance(_coconut_match_temp_122, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_122) == 3):  #947 (line in Coconut source)
                                _coconut_match_set_name_inp = _coconut_match_temp_122[0]  #947 (line in Coconut source)
                                _coconut_match_set_name_start = _coconut_match_temp_122[1]  #947 (line in Coconut source)
                                _coconut_match_set_name_offset = _coconut_match_temp_122[2]  #947 (line in Coconut source)
                                if not _coconut_match_kwargs:  #947 (line in Coconut source)
                                    _coconut_match_check_14 = True  #947 (line in Coconut source)
                        if _coconut_match_check_14:  #947 (line in Coconut source)
                            inp = _coconut_match_set_name_inp  #947 (line in Coconut source)
                            start = _coconut_match_set_name_start  #947 (line in Coconut source)
                            offset = _coconut_match_set_name_offset  #947 (line in Coconut source)
                        if _coconut_match_check_14 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_122, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_122, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_122, _coconut.str_like_types)):  #947 (line in Coconut source)
                            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case(p) = _query((st, idx) => (st.inp, idx, idx + st.shift)).__bind__(def ((inp, start, offset)) => (\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #947 (line in Coconut source)
                        if _coconut_match_check_14 is False:  #947 (line in Coconut source)
                            raise _coconut_FunctionMatchError('case(p) = _query((st, idx) => (st.inp, idx, idx + st.shift)).__bind__(def ((inp, start, offset)) => (', _coconut_match_args, _coconut_match_kwargs)  #947 (line in Coconut source)
                        return _coconut_tail_call_of((bind))(p, (lambda x: getOffset.__fmap__(lambda end: (inp[start:start + end - offset], x))))  #947 (line in Coconut source)

                return _coconut_tail_call_of(_query(lambda st, idx: (st.inp, idx, idx + st.shift)).__bind__)(  #944 (line in Coconut source)
                    ((lambda _coconut_lambda_arg_0: ([(((bind)(p, (lambda x: getOffset.__fmap__(lambda end: (inp[start:start + end - offset], x)))))) for  #945 (line in Coconut source)
                    [inp, start, offset] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_0))  #944 (line in Coconut source)


# Control.Monad.Combinators, with the types that they have for Parsec (and any for a transformer over it):



        if _coconut_match_check_13 is False:  #937 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def match_[A]:', _coconut_match_args, _coconut_match_kwargs)  #937 (line in Coconut source)




if TYPE_CHECKING:  #952 (line in Coconut source)
    _coconut_typevar_A_16 = _coconut.typing.TypeVar("_coconut_typevar_A_16", infer_variance=True)  #952 (line in Coconut source)
    @_coconut.typing.overload  #952 (line in Coconut source)
    @_coconut_tco  #952 (line in Coconut source)
    def many(p: Parsec[_coconut_typevar_A_16]) -> Parsec[T.List[_coconut_typevar_A_16]]:  #952 (line in Coconut source)
        """
    many :: Parsec e s a -> Parsec e s [a]
    -- p zero or more times (p must consume input when it succeeds)
    """  #952 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #952 (line in Coconut source)
    @_coconut.typing.overload  #952 (line in Coconut source)
    @_coconut_tco  #952 (line in Coconut source)
    def many(p: T.Any) -> T.Any:  #952 (line in Coconut source)
        """
    many :: Parsec e s a -> Parsec e s [a]
    -- p zero or more times (p must consume input when it succeeds)
    """  #952 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #952 (line in Coconut source)
    @_coconut_tco  #952 (line in Coconut source)
    def many(*_coconut_args: _coconut.typing.Any, **_coconut_kwargs: _coconut.typing.Any):  #952 (line in Coconut source)
        """
    many :: Parsec e s a -> Parsec e s [a]
    -- p zero or more times (p must consume input when it succeeds)
    """  #952 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #952 (line in Coconut source)
else:  #952 (line in Coconut source)
    @_coconut_tco  #952 (line in Coconut source)
    @_coconut_match_params('0 p')  #956 (line in Coconut source)
    def many(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #952 (line in Coconut source)
        """
    many :: Parsec e s a -> Parsec e s [a]
    -- p zero or more times (p must consume input when it succeeds)
    """  #952 (line in Coconut source)

        _coconut_match_check_15 = False  # type: _coconut.bool  #952 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #952 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #952 (line in Coconut source)
        if not _coconut_match_check_15:  #959 (line in Coconut source)
            if TYPE_CHECKING:  #959 (line in Coconut source)
                _coconut_match_set_name_p = _coconut_sentinel  #959 (line in Coconut source)
                p = _coconut_sentinel  #959 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("p" in _coconut_match_kwargs)):  #959 (line in Coconut source)
                _coconut_match_temp_123 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("p")  #959 (line in Coconut source)
                _coconut_match_set_name_p = _coconut_match_temp_123  #959 (line in Coconut source)
                if not _coconut_match_kwargs:  #959 (line in Coconut source)
                    _coconut_match_check_15 = True  #959 (line in Coconut source)
            if _coconut_match_check_15:  #959 (line in Coconut source)
                p = _coconut_match_set_name_p  #959 (line in Coconut source)

                _coconut_where_q_0 = _parser(p)  #960 (line in Coconut source)


                if (isinstance)(_coconut_where_q_0, Liftable):  #959 (line in Coconut source)
                    return _Many(_coconut_where_q_0)  #959 (line in Coconut source)
                return _coconut_tail_call_of(_A.many)(_coconut_where_q_0)  #959 (line in Coconut source)


        if _coconut_match_check_15 is False:  #952 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def many[A]:', _coconut_match_args, _coconut_match_kwargs)  #952 (line in Coconut source)




if TYPE_CHECKING:  #963 (line in Coconut source)
    _coconut_typevar_A_17 = _coconut.typing.TypeVar("_coconut_typevar_A_17", infer_variance=True)  #963 (line in Coconut source)
    @_coconut.typing.overload  #963 (line in Coconut source)
    @_coconut_tco  #963 (line in Coconut source)
    def some(p: Parsec[_coconut_typevar_A_17]) -> Parsec[T.List[_coconut_typevar_A_17]]:  #963 (line in Coconut source)
        """
    some :: Parsec e s a -> Parsec e s [a]
    -- p one or more times
    """  #963 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #963 (line in Coconut source)
    @_coconut.typing.overload  #963 (line in Coconut source)
    @_coconut_tco  #963 (line in Coconut source)
    def some(p: T.Any) -> T.Any:  #963 (line in Coconut source)
        """
    some :: Parsec e s a -> Parsec e s [a]
    -- p one or more times
    """  #963 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #963 (line in Coconut source)
    @_coconut_tco  #963 (line in Coconut source)
    def some(*_coconut_args: _coconut.typing.Any, **_coconut_kwargs: _coconut.typing.Any):  #963 (line in Coconut source)
        """
    some :: Parsec e s a -> Parsec e s [a]
    -- p one or more times
    """  #963 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #963 (line in Coconut source)
else:  #963 (line in Coconut source)
    @_coconut_tco  #963 (line in Coconut source)
    @_coconut_match_params('0 p')  #967 (line in Coconut source)
    def some(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #963 (line in Coconut source)
        """
    some :: Parsec e s a -> Parsec e s [a]
    -- p one or more times
    """  #963 (line in Coconut source)

        _coconut_match_check_16 = False  # type: _coconut.bool  #963 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #963 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #963 (line in Coconut source)
        if not _coconut_match_check_16:  #970 (line in Coconut source)
            if TYPE_CHECKING:  #970 (line in Coconut source)
                _coconut_match_set_name_p = _coconut_sentinel  #970 (line in Coconut source)
                p = _coconut_sentinel  #970 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("p" in _coconut_match_kwargs)):  #970 (line in Coconut source)
                _coconut_match_temp_124 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("p")  #970 (line in Coconut source)
                _coconut_match_set_name_p = _coconut_match_temp_124  #970 (line in Coconut source)
                if not _coconut_match_kwargs:  #970 (line in Coconut source)
                    _coconut_match_check_16 = True  #970 (line in Coconut source)
            if _coconut_match_check_16:  #970 (line in Coconut source)
                p = _coconut_match_set_name_p  #970 (line in Coconut source)

                _coconut_where_q_1 = _parser(p)  #973 (line in Coconut source)


                if (isinstance)(_coconut_where_q_1, Liftable):  #971 (line in Coconut source)
                    return _Bind(_coconut_where_q_1, lambda x: many(_coconut_where_q_1).__fmap__(lambda xs: [x,] + xs), (_coconut_where_q_1,))  #971 (line in Coconut source)
                return _coconut_tail_call_of(_A.some)(_coconut_where_q_1)  #971 (line in Coconut source)


        if _coconut_match_check_16 is False:  #963 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def some[A]:', _coconut_match_args, _coconut_match_kwargs)  #963 (line in Coconut source)




if TYPE_CHECKING:  #976 (line in Coconut source)
    _coconut_typevar_A_18 = _coconut.typing.TypeVar("_coconut_typevar_A_18", infer_variance=True)  #976 (line in Coconut source)
    @_coconut.typing.overload  #976 (line in Coconut source)
    @_coconut_tco  #976 (line in Coconut source)
    def optional(p: Parsec[_coconut_typevar_A_18]) -> Parsec[Maybe[_coconut_typevar_A_18]]:  #976 (line in Coconut source)
        """
    optional :: Parsec e s a -> Parsec e s (Maybe a)
    """  #976 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #976 (line in Coconut source)
    @_coconut.typing.overload  #976 (line in Coconut source)
    @_coconut_tco  #976 (line in Coconut source)
    def optional(p: T.Any) -> T.Any:  #976 (line in Coconut source)
        """
    optional :: Parsec e s a -> Parsec e s (Maybe a)
    """  #976 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #976 (line in Coconut source)
    @_coconut_tco  #976 (line in Coconut source)
    def optional(*_coconut_args: _coconut.typing.Any, **_coconut_kwargs: _coconut.typing.Any):  #976 (line in Coconut source)
        """
    optional :: Parsec e s a -> Parsec e s (Maybe a)
    """  #976 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #976 (line in Coconut source)
else:  #976 (line in Coconut source)
    @_coconut_tco  #976 (line in Coconut source)
    @_coconut_match_params('0 p')  #979 (line in Coconut source)
    def optional(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #976 (line in Coconut source)
        """
    optional :: Parsec e s a -> Parsec e s (Maybe a)
    """  #976 (line in Coconut source)

        _coconut_match_check_17 = False  # type: _coconut.bool  #976 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #976 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #976 (line in Coconut source)
        if not _coconut_match_check_17:  #982 (line in Coconut source)
            if TYPE_CHECKING:  #982 (line in Coconut source)
                _coconut_match_set_name_p = _coconut_sentinel  #982 (line in Coconut source)
                p = _coconut_sentinel  #982 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("p" in _coconut_match_kwargs)):  #982 (line in Coconut source)
                _coconut_match_temp_125 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("p")  #982 (line in Coconut source)
                _coconut_match_set_name_p = _coconut_match_temp_125  #982 (line in Coconut source)
                if not _coconut_match_kwargs:  #982 (line in Coconut source)
                    _coconut_match_check_17 = True  #982 (line in Coconut source)
            if _coconut_match_check_17:  #982 (line in Coconut source)
                p = _coconut_match_set_name_p  #982 (line in Coconut source)

                return _coconut_tail_call_of(_made_of)((p,), _C.optional(_parser(p)))  #982 (line in Coconut source)



        if _coconut_match_check_17 is False:  #976 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def \\optional[A]:', _coconut_match_args, _coconut_match_kwargs)  #976 (line in Coconut source)




if TYPE_CHECKING:  #985 (line in Coconut source)
    _coconut_typevar_A_19 = _coconut.typing.TypeVar("_coconut_typevar_A_19", infer_variance=True)  #985 (line in Coconut source)
    _coconut_typevar_B_4 = _coconut.typing.TypeVar("_coconut_typevar_B_4", infer_variance=True)  #985 (line in Coconut source)
    @_coconut.typing.overload  #985 (line in Coconut source)
    @_coconut_tco  #985 (line in Coconut source)
    def option(x: _coconut_typevar_A_19, p: Parsec[_coconut_typevar_B_4]) -> Parsec[_coconut.typing.Union[_coconut_typevar_A_19, _coconut_typevar_B_4]]:  #985 (line in Coconut source)
        """
    option :: a -> Parsec e s a -> Parsec e s a
    -- p, or x if it fails without consuming input
    """  #985 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #985 (line in Coconut source)
    @_coconut.typing.overload  #985 (line in Coconut source)
    @_coconut_tco  #985 (line in Coconut source)
    def option(x: _coconut_typevar_A_19, p: T.Any) -> T.Any:  #985 (line in Coconut source)
        """
    option :: a -> Parsec e s a -> Parsec e s a
    -- p, or x if it fails without consuming input
    """  #985 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #985 (line in Coconut source)
    @_coconut_tco  #985 (line in Coconut source)
    def option(*_coconut_args: _coconut.typing.Any, **_coconut_kwargs: _coconut.typing.Any):  #985 (line in Coconut source)
        """
    option :: a -> Parsec e s a -> Parsec e s a
    -- p, or x if it fails without consuming input
    """  #985 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #985 (line in Coconut source)
else:  #985 (line in Coconut source)
    @_coconut_tco  #985 (line in Coconut source)
    @_coconut_match_params('0 x, p')  #989 (line in Coconut source)
    def option(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #985 (line in Coconut source)
        """
    option :: a -> Parsec e s a -> Parsec e s a
    -- p, or x if it fails without consuming input
    """  #985 (line in Coconut source)

        _coconut_match_check_18 = False  # type: _coconut.bool  #985 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #985 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #985 (line in Coconut source)
        if not _coconut_match_check_18:  #992 (line in Coconut source)
            if TYPE_CHECKING:  #992 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  #992 (line in Coconut source)
                _coconut_match_set_name_p = _coconut_sentinel  #992 (line in Coconut source)
                x = _coconut_sentinel  #992 (line in Coconut source)
                p = _coconut_sentinel  #992 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("p" in _coconut_match_kwargs)):  #992 (line in Coconut source)
                _coconut_match_temp_126 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #992 (line in Coconut source)
                _coconut_match_temp_127 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("p")  #992 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_126  #992 (line in Coconut source)
                _coconut_match_set_name_p = _coconut_match_temp_127  #992 (line in Coconut source)
                if not _coconut_match_kwargs:  #992 (line in Coconut source)
                    _coconut_match_check_18 = True  #992 (line in Coconut source)
            if _coconut_match_check_18:  #992 (line in Coconut source)
                x = _coconut_match_set_name_x  #992 (line in Coconut source)
                p = _coconut_match_set_name_p  #992 (line in Coconut source)

                return _coconut_tail_call_of(_C.option)(x, _parser(p))  #992 (line in Coconut source)



        if _coconut_match_check_18 is False:  #985 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def option[A, B]:', _coconut_match_args, _coconut_match_kwargs)  #985 (line in Coconut source)




if TYPE_CHECKING:  #995 (line in Coconut source)
    _coconut_typevar_A_20 = _coconut.typing.TypeVar("_coconut_typevar_A_20", infer_variance=True)  #995 (line in Coconut source)
    @_coconut.typing.overload  #995 (line in Coconut source)
    @_coconut_tco  #995 (line in Coconut source)
    def choice(ps: _coconut.typing.Iterable[Parsec[_coconut_typevar_A_20]]) -> Parsec[_coconut_typevar_A_20]:  #995 (line in Coconut source)
        """
    choice :: Foldable f => f (Parsec e s a) -> Parsec e s a
    """  #995 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #995 (line in Coconut source)
    @_coconut.typing.overload  #995 (line in Coconut source)
    @_coconut_tco  #995 (line in Coconut source)
    def choice(ps: T.Any) -> T.Any:  #995 (line in Coconut source)
        """
    choice :: Foldable f => f (Parsec e s a) -> Parsec e s a
    """  #995 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #995 (line in Coconut source)
    @_coconut_tco  #995 (line in Coconut source)
    def choice(*_coconut_args: _coconut.typing.Any, **_coconut_kwargs: _coconut.typing.Any):  #995 (line in Coconut source)
        """
    choice :: Foldable f => f (Parsec e s a) -> Parsec e s a
    """  #995 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #995 (line in Coconut source)
else:  #995 (line in Coconut source)
    @_coconut_tco  #995 (line in Coconut source)
    @_coconut_match_params('0 ps')  #998 (line in Coconut source)
    def choice(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #995 (line in Coconut source)
        """
    choice :: Foldable f => f (Parsec e s a) -> Parsec e s a
    """  #995 (line in Coconut source)

        _coconut_match_check_19 = False  # type: _coconut.bool  #995 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #995 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #995 (line in Coconut source)
        if not _coconut_match_check_19:  #1001 (line in Coconut source)
            if TYPE_CHECKING:  #1001 (line in Coconut source)
                _coconut_match_set_name_ps = _coconut_sentinel  #1001 (line in Coconut source)
                ps = _coconut_sentinel  #1001 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("ps" in _coconut_match_kwargs)):  #1001 (line in Coconut source)
                _coconut_match_temp_128 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("ps")  #1001 (line in Coconut source)
                _coconut_match_set_name_ps = _coconut_match_temp_128  #1001 (line in Coconut source)
                if not _coconut_match_kwargs:  #1001 (line in Coconut source)
                    _coconut_match_check_19 = True  #1001 (line in Coconut source)
            if _coconut_match_check_19:  #1001 (line in Coconut source)
                ps = _coconut_match_set_name_ps  #1001 (line in Coconut source)

                return _coconut_tail_call_of(_parser)(_C.choice(ps))  #1001 (line in Coconut source)



        if _coconut_match_check_19 is False:  #995 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def choice[A]:', _coconut_match_args, _coconut_match_kwargs)  #995 (line in Coconut source)




if TYPE_CHECKING:  #1004 (line in Coconut source)
    _coconut_typevar_A_21 = _coconut.typing.TypeVar("_coconut_typevar_A_21", infer_variance=True)  #1004 (line in Coconut source)
    @_coconut.typing.overload  #1004 (line in Coconut source)
    @_coconut_tco  #1004 (line in Coconut source)
    def between(open: Parsec[T.Any], close: Parsec[T.Any], p: Parsec[_coconut_typevar_A_21]) -> Parsec[_coconut_typevar_A_21]:  #1004 (line in Coconut source)
        """
    between :: Parsec e s open -> Parsec e s close -> Parsec e s a -> Parsec e s a
    """  #1004 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #1004 (line in Coconut source)
    @_coconut.typing.overload  #1004 (line in Coconut source)
    @_coconut_tco  #1004 (line in Coconut source)
    def between(open: T.Any, close: T.Any, p: T.Any) -> T.Any:  #1004 (line in Coconut source)
        """
    between :: Parsec e s open -> Parsec e s close -> Parsec e s a -> Parsec e s a
    """  #1004 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #1004 (line in Coconut source)
    @_coconut_tco  #1004 (line in Coconut source)
    def between(*_coconut_args: _coconut.typing.Any, **_coconut_kwargs: _coconut.typing.Any):  #1004 (line in Coconut source)
        """
    between :: Parsec e s open -> Parsec e s close -> Parsec e s a -> Parsec e s a
    """  #1004 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #1004 (line in Coconut source)
else:  #1004 (line in Coconut source)
    @_coconut_tco  #1004 (line in Coconut source)
    @_coconut_match_params('0 open, close, p')  #1007 (line in Coconut source)
    def between(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #1004 (line in Coconut source)
        """
    between :: Parsec e s open -> Parsec e s close -> Parsec e s a -> Parsec e s a
    """  #1004 (line in Coconut source)

        _coconut_match_check_20 = False  # type: _coconut.bool  #1004 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #1004 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #1004 (line in Coconut source)
        if not _coconut_match_check_20:  #1010 (line in Coconut source)
            if TYPE_CHECKING:  #1010 (line in Coconut source)
                _coconut_match_set_name_open = _coconut_sentinel  #1010 (line in Coconut source)
                _coconut_match_set_name_close = _coconut_sentinel  #1010 (line in Coconut source)
                _coconut_match_set_name_p = _coconut_sentinel  #1010 (line in Coconut source)
                open = _coconut_sentinel  #1010 (line in Coconut source)
                close = _coconut_sentinel  #1010 (line in Coconut source)
                p = _coconut_sentinel  #1010 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("open" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("close" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("p" in _coconut_match_kwargs)):  #1010 (line in Coconut source)
                _coconut_match_temp_129 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("open")  #1010 (line in Coconut source)
                _coconut_match_temp_130 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("close")  #1010 (line in Coconut source)
                _coconut_match_temp_131 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("p")  #1010 (line in Coconut source)
                _coconut_match_set_name_open = _coconut_match_temp_129  #1010 (line in Coconut source)
                _coconut_match_set_name_close = _coconut_match_temp_130  #1010 (line in Coconut source)
                _coconut_match_set_name_p = _coconut_match_temp_131  #1010 (line in Coconut source)
                if not _coconut_match_kwargs:  #1010 (line in Coconut source)
                    _coconut_match_check_20 = True  #1010 (line in Coconut source)
            if _coconut_match_check_20:  #1010 (line in Coconut source)
                open = _coconut_match_set_name_open  #1010 (line in Coconut source)
                close = _coconut_match_set_name_close  #1010 (line in Coconut source)
                p = _coconut_match_set_name_p  #1010 (line in Coconut source)

                return _coconut_tail_call_of(_C.between)(_parser(open), _parser(close), _parser(p))  #1010 (line in Coconut source)



        if _coconut_match_check_20 is False:  #1004 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def between[A]:', _coconut_match_args, _coconut_match_kwargs)  #1004 (line in Coconut source)




if TYPE_CHECKING:  #1013 (line in Coconut source)
    _coconut_typevar_A_22 = _coconut.typing.TypeVar("_coconut_typevar_A_22", infer_variance=True)  #1013 (line in Coconut source)
    _coconut_typevar_B_5 = _coconut.typing.TypeVar("_coconut_typevar_B_5", infer_variance=True)  #1013 (line in Coconut source)
    @_coconut.typing.overload  #1013 (line in Coconut source)
    @_coconut_tco  #1013 (line in Coconut source)
    def eitherP(p: Parsec[_coconut_typevar_A_22], q: Parsec[_coconut_typevar_B_5]) -> Parsec[Either[_coconut_typevar_A_22, _coconut_typevar_B_5]]:  #1013 (line in Coconut source)
        """
    eitherP :: Parsec e s a -> Parsec e s b -> Parsec e s (Either a b)
    """  #1013 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #1013 (line in Coconut source)
    @_coconut.typing.overload  #1013 (line in Coconut source)
    @_coconut_tco  #1013 (line in Coconut source)
    def eitherP(p: T.Any, q: T.Any) -> T.Any:  #1013 (line in Coconut source)
        """
    eitherP :: Parsec e s a -> Parsec e s b -> Parsec e s (Either a b)
    """  #1013 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #1013 (line in Coconut source)
    @_coconut_tco  #1013 (line in Coconut source)
    def eitherP(*_coconut_args: _coconut.typing.Any, **_coconut_kwargs: _coconut.typing.Any):  #1013 (line in Coconut source)
        """
    eitherP :: Parsec e s a -> Parsec e s b -> Parsec e s (Either a b)
    """  #1013 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #1013 (line in Coconut source)
else:  #1013 (line in Coconut source)
    @_coconut_tco  #1013 (line in Coconut source)
    @_coconut_match_params('0 p, q')  #1016 (line in Coconut source)
    def eitherP(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #1013 (line in Coconut source)
        """
    eitherP :: Parsec e s a -> Parsec e s b -> Parsec e s (Either a b)
    """  #1013 (line in Coconut source)

        _coconut_match_check_21 = False  # type: _coconut.bool  #1013 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #1013 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #1013 (line in Coconut source)
        if not _coconut_match_check_21:  #1019 (line in Coconut source)
            if TYPE_CHECKING:  #1019 (line in Coconut source)
                _coconut_match_set_name_p = _coconut_sentinel  #1019 (line in Coconut source)
                _coconut_match_set_name_q = _coconut_sentinel  #1019 (line in Coconut source)
                p = _coconut_sentinel  #1019 (line in Coconut source)
                q = _coconut_sentinel  #1019 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("p" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("q" in _coconut_match_kwargs)):  #1019 (line in Coconut source)
                _coconut_match_temp_132 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("p")  #1019 (line in Coconut source)
                _coconut_match_temp_133 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("q")  #1019 (line in Coconut source)
                _coconut_match_set_name_p = _coconut_match_temp_132  #1019 (line in Coconut source)
                _coconut_match_set_name_q = _coconut_match_temp_133  #1019 (line in Coconut source)
                if not _coconut_match_kwargs:  #1019 (line in Coconut source)
                    _coconut_match_check_21 = True  #1019 (line in Coconut source)
            if _coconut_match_check_21:  #1019 (line in Coconut source)
                p = _coconut_match_set_name_p  #1019 (line in Coconut source)
                q = _coconut_match_set_name_q  #1019 (line in Coconut source)

                return _coconut_tail_call_of(_made_of)((p, q), _C.eitherP(_parser(p), _parser(q)))  #1019 (line in Coconut source)



        if _coconut_match_check_21 is False:  #1013 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def eitherP[A, B]:', _coconut_match_args, _coconut_match_kwargs)  #1013 (line in Coconut source)




if TYPE_CHECKING:  #1022 (line in Coconut source)
    _coconut_typevar_A_23 = _coconut.typing.TypeVar("_coconut_typevar_A_23", infer_variance=True)  #1022 (line in Coconut source)
    @_coconut.typing.overload  #1022 (line in Coconut source)
    @_coconut_tco  #1022 (line in Coconut source)
    def count(n: int, p: Parsec[_coconut_typevar_A_23]) -> Parsec[T.List[_coconut_typevar_A_23]]:  #1022 (line in Coconut source)
        """
    count :: Int -> Parsec e s a -> Parsec e s [a]
    -- p exactly n times
    """  #1022 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #1022 (line in Coconut source)
    @_coconut.typing.overload  #1022 (line in Coconut source)
    @_coconut_tco  #1022 (line in Coconut source)
    def count(n: int, p: T.Any) -> T.Any:  #1022 (line in Coconut source)
        """
    count :: Int -> Parsec e s a -> Parsec e s [a]
    -- p exactly n times
    """  #1022 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #1022 (line in Coconut source)
    @_coconut_tco  #1022 (line in Coconut source)
    def count(*_coconut_args: _coconut.typing.Any, **_coconut_kwargs: _coconut.typing.Any):  #1022 (line in Coconut source)
        """
    count :: Int -> Parsec e s a -> Parsec e s [a]
    -- p exactly n times
    """  #1022 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #1022 (line in Coconut source)
else:  #1022 (line in Coconut source)
    @_coconut_tco  #1022 (line in Coconut source)
    @_coconut_match_params('0 n, p')  #1026 (line in Coconut source)
    def count(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #1022 (line in Coconut source)
        """
    count :: Int -> Parsec e s a -> Parsec e s [a]
    -- p exactly n times
    """  #1022 (line in Coconut source)

        _coconut_match_check_22 = False  # type: _coconut.bool  #1022 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #1022 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #1022 (line in Coconut source)
        if not _coconut_match_check_22:  #1029 (line in Coconut source)
            if TYPE_CHECKING:  #1029 (line in Coconut source)
                _coconut_match_set_name_n = _coconut_sentinel  #1029 (line in Coconut source)
                _coconut_match_set_name_p = _coconut_sentinel  #1029 (line in Coconut source)
                n = _coconut_sentinel  #1029 (line in Coconut source)
                p = _coconut_sentinel  #1029 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("n" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("p" in _coconut_match_kwargs)):  #1029 (line in Coconut source)
                _coconut_match_temp_134 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("n")  #1029 (line in Coconut source)
                _coconut_match_temp_135 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("p")  #1029 (line in Coconut source)
                _coconut_match_set_name_n = _coconut_match_temp_134  #1029 (line in Coconut source)
                _coconut_match_set_name_p = _coconut_match_temp_135  #1029 (line in Coconut source)
                if not _coconut_match_kwargs:  #1029 (line in Coconut source)
                    _coconut_match_check_22 = True  #1029 (line in Coconut source)
            if _coconut_match_check_22:  #1029 (line in Coconut source)
                n = _coconut_match_set_name_n  #1029 (line in Coconut source)
                p = _coconut_match_set_name_p  #1029 (line in Coconut source)

                return _coconut_tail_call_of(_made_of)((p,), _C.count(n, _parser(p)))  #1029 (line in Coconut source)



        if _coconut_match_check_22 is False:  #1022 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def \\count[A]:', _coconut_match_args, _coconut_match_kwargs)  #1022 (line in Coconut source)




if TYPE_CHECKING:  #1032 (line in Coconut source)
    _coconut_typevar_A_24 = _coconut.typing.TypeVar("_coconut_typevar_A_24", infer_variance=True)  #1032 (line in Coconut source)
    @_coconut.typing.overload  #1032 (line in Coconut source)
    @_coconut_tco  #1032 (line in Coconut source)
    def count_(least: int, most: int, p: Parsec[_coconut_typevar_A_24]) -> Parsec[T.List[_coconut_typevar_A_24]]:  #1032 (line in Coconut source)
        """
    count' :: Int -> Int -> Parsec e s a -> Parsec e s [a]
    -- p from least to most times
    """  #1032 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #1032 (line in Coconut source)
    @_coconut.typing.overload  #1032 (line in Coconut source)
    @_coconut_tco  #1032 (line in Coconut source)
    def count_(least: int, most: int, p: T.Any) -> T.Any:  #1032 (line in Coconut source)
        """
    count' :: Int -> Int -> Parsec e s a -> Parsec e s [a]
    -- p from least to most times
    """  #1032 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #1032 (line in Coconut source)
    @_coconut_tco  #1032 (line in Coconut source)
    def count_(*_coconut_args: _coconut.typing.Any, **_coconut_kwargs: _coconut.typing.Any):  #1032 (line in Coconut source)
        """
    count' :: Int -> Int -> Parsec e s a -> Parsec e s [a]
    -- p from least to most times
    """  #1032 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #1032 (line in Coconut source)
else:  #1032 (line in Coconut source)
    @_coconut_tco  #1032 (line in Coconut source)
    @_coconut_match_params('0 least, most, p')  #1036 (line in Coconut source)
    def count_(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #1032 (line in Coconut source)
        """
    count' :: Int -> Int -> Parsec e s a -> Parsec e s [a]
    -- p from least to most times
    """  #1032 (line in Coconut source)

        _coconut_match_check_23 = False  # type: _coconut.bool  #1032 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #1032 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #1032 (line in Coconut source)
        if not _coconut_match_check_23:  #1039 (line in Coconut source)
            if TYPE_CHECKING:  #1039 (line in Coconut source)
                _coconut_match_set_name_least = _coconut_sentinel  #1039 (line in Coconut source)
                _coconut_match_set_name_most = _coconut_sentinel  #1039 (line in Coconut source)
                _coconut_match_set_name_p = _coconut_sentinel  #1039 (line in Coconut source)
                least = _coconut_sentinel  #1039 (line in Coconut source)
                most = _coconut_sentinel  #1039 (line in Coconut source)
                p = _coconut_sentinel  #1039 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("least" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("most" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("p" in _coconut_match_kwargs)):  #1039 (line in Coconut source)
                _coconut_match_temp_136 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("least")  #1039 (line in Coconut source)
                _coconut_match_temp_137 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("most")  #1039 (line in Coconut source)
                _coconut_match_temp_138 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("p")  #1039 (line in Coconut source)
                _coconut_match_set_name_least = _coconut_match_temp_136  #1039 (line in Coconut source)
                _coconut_match_set_name_most = _coconut_match_temp_137  #1039 (line in Coconut source)
                _coconut_match_set_name_p = _coconut_match_temp_138  #1039 (line in Coconut source)
                if not _coconut_match_kwargs:  #1039 (line in Coconut source)
                    _coconut_match_check_23 = True  #1039 (line in Coconut source)
            if _coconut_match_check_23:  #1039 (line in Coconut source)
                least = _coconut_match_set_name_least  #1039 (line in Coconut source)
                most = _coconut_match_set_name_most  #1039 (line in Coconut source)
                p = _coconut_match_set_name_p  #1039 (line in Coconut source)

                return _coconut_tail_call_of(_made_of)((p,), _C.count_(least, most, _parser(p)))  #1039 (line in Coconut source)



        if _coconut_match_check_23 is False:  #1032 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def count_[A]:', _coconut_match_args, _coconut_match_kwargs)  #1032 (line in Coconut source)




if TYPE_CHECKING:  #1042 (line in Coconut source)
    _coconut_typevar_A_25 = _coconut.typing.TypeVar("_coconut_typevar_A_25", infer_variance=True)  #1042 (line in Coconut source)
    @_coconut.typing.overload  #1042 (line in Coconut source)
    @_coconut_tco  #1042 (line in Coconut source)
    def sepBy(p: Parsec[_coconut_typevar_A_25], sep: Parsec[T.Any]) -> Parsec[T.List[_coconut_typevar_A_25]]:  #1042 (line in Coconut source)
        """
    sepBy :: Parsec e s a -> Parsec e s sep -> Parsec e s [a]
    """  #1042 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #1042 (line in Coconut source)
    @_coconut.typing.overload  #1042 (line in Coconut source)
    @_coconut_tco  #1042 (line in Coconut source)
    def sepBy(p: T.Any, sep: T.Any) -> T.Any:  #1042 (line in Coconut source)
        """
    sepBy :: Parsec e s a -> Parsec e s sep -> Parsec e s [a]
    """  #1042 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #1042 (line in Coconut source)
    @_coconut_tco  #1042 (line in Coconut source)
    def sepBy(*_coconut_args: _coconut.typing.Any, **_coconut_kwargs: _coconut.typing.Any):  #1042 (line in Coconut source)
        """
    sepBy :: Parsec e s a -> Parsec e s sep -> Parsec e s [a]
    """  #1042 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #1042 (line in Coconut source)
else:  #1042 (line in Coconut source)
    @_coconut_tco  #1042 (line in Coconut source)
    @_coconut_match_params('0 p, sep')  #1045 (line in Coconut source)
    def sepBy(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #1042 (line in Coconut source)
        """
    sepBy :: Parsec e s a -> Parsec e s sep -> Parsec e s [a]
    """  #1042 (line in Coconut source)

        _coconut_match_check_24 = False  # type: _coconut.bool  #1042 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #1042 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #1042 (line in Coconut source)
        if not _coconut_match_check_24:  #1048 (line in Coconut source)
            if TYPE_CHECKING:  #1048 (line in Coconut source)
                _coconut_match_set_name_p = _coconut_sentinel  #1048 (line in Coconut source)
                _coconut_match_set_name_sep = _coconut_sentinel  #1048 (line in Coconut source)
                p = _coconut_sentinel  #1048 (line in Coconut source)
                sep = _coconut_sentinel  #1048 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("p" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("sep" in _coconut_match_kwargs)):  #1048 (line in Coconut source)
                _coconut_match_temp_139 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("p")  #1048 (line in Coconut source)
                _coconut_match_temp_140 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("sep")  #1048 (line in Coconut source)
                _coconut_match_set_name_p = _coconut_match_temp_139  #1048 (line in Coconut source)
                _coconut_match_set_name_sep = _coconut_match_temp_140  #1048 (line in Coconut source)
                if not _coconut_match_kwargs:  #1048 (line in Coconut source)
                    _coconut_match_check_24 = True  #1048 (line in Coconut source)
            if _coconut_match_check_24:  #1048 (line in Coconut source)
                p = _coconut_match_set_name_p  #1048 (line in Coconut source)
                sep = _coconut_match_set_name_sep  #1048 (line in Coconut source)

                return _coconut_tail_call_of(_made_of)((p, sep), _C.sepBy(_parser(p), _parser(sep)))  #1048 (line in Coconut source)



        if _coconut_match_check_24 is False:  #1042 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def sepBy[A]:', _coconut_match_args, _coconut_match_kwargs)  #1042 (line in Coconut source)




if TYPE_CHECKING:  #1051 (line in Coconut source)
    _coconut_typevar_A_26 = _coconut.typing.TypeVar("_coconut_typevar_A_26", infer_variance=True)  #1051 (line in Coconut source)
    @_coconut.typing.overload  #1051 (line in Coconut source)
    @_coconut_tco  #1051 (line in Coconut source)
    def sepBy1(p: Parsec[_coconut_typevar_A_26], sep: Parsec[T.Any]) -> Parsec[T.List[_coconut_typevar_A_26]]:  #1051 (line in Coconut source)
        """
    sepBy1 :: Parsec e s a -> Parsec e s sep -> Parsec e s [a]
    """  #1051 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #1051 (line in Coconut source)
    @_coconut.typing.overload  #1051 (line in Coconut source)
    @_coconut_tco  #1051 (line in Coconut source)
    def sepBy1(p: T.Any, sep: T.Any) -> T.Any:  #1051 (line in Coconut source)
        """
    sepBy1 :: Parsec e s a -> Parsec e s sep -> Parsec e s [a]
    """  #1051 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #1051 (line in Coconut source)
    @_coconut_tco  #1051 (line in Coconut source)
    def sepBy1(*_coconut_args: _coconut.typing.Any, **_coconut_kwargs: _coconut.typing.Any):  #1051 (line in Coconut source)
        """
    sepBy1 :: Parsec e s a -> Parsec e s sep -> Parsec e s [a]
    """  #1051 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #1051 (line in Coconut source)
else:  #1051 (line in Coconut source)
    @_coconut_tco  #1051 (line in Coconut source)
    @_coconut_match_params('0 p, sep')  #1054 (line in Coconut source)
    def sepBy1(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #1051 (line in Coconut source)
        """
    sepBy1 :: Parsec e s a -> Parsec e s sep -> Parsec e s [a]
    """  #1051 (line in Coconut source)

        _coconut_match_check_25 = False  # type: _coconut.bool  #1051 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #1051 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #1051 (line in Coconut source)
        if not _coconut_match_check_25:  #1057 (line in Coconut source)
            if TYPE_CHECKING:  #1057 (line in Coconut source)
                _coconut_match_set_name_p = _coconut_sentinel  #1057 (line in Coconut source)
                _coconut_match_set_name_sep = _coconut_sentinel  #1057 (line in Coconut source)
                p = _coconut_sentinel  #1057 (line in Coconut source)
                sep = _coconut_sentinel  #1057 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("p" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("sep" in _coconut_match_kwargs)):  #1057 (line in Coconut source)
                _coconut_match_temp_141 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("p")  #1057 (line in Coconut source)
                _coconut_match_temp_142 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("sep")  #1057 (line in Coconut source)
                _coconut_match_set_name_p = _coconut_match_temp_141  #1057 (line in Coconut source)
                _coconut_match_set_name_sep = _coconut_match_temp_142  #1057 (line in Coconut source)
                if not _coconut_match_kwargs:  #1057 (line in Coconut source)
                    _coconut_match_check_25 = True  #1057 (line in Coconut source)
            if _coconut_match_check_25:  #1057 (line in Coconut source)
                p = _coconut_match_set_name_p  #1057 (line in Coconut source)
                sep = _coconut_match_set_name_sep  #1057 (line in Coconut source)

                return _coconut_tail_call_of(_made_of)((p, sep), _C.sepBy1(_parser(p), _parser(sep)))  #1057 (line in Coconut source)



        if _coconut_match_check_25 is False:  #1051 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def sepBy1[A]:', _coconut_match_args, _coconut_match_kwargs)  #1051 (line in Coconut source)




if TYPE_CHECKING:  #1060 (line in Coconut source)
    _coconut_typevar_A_27 = _coconut.typing.TypeVar("_coconut_typevar_A_27", infer_variance=True)  #1060 (line in Coconut source)
    @_coconut.typing.overload  #1060 (line in Coconut source)
    @_coconut_tco  #1060 (line in Coconut source)
    def endBy(p: Parsec[_coconut_typevar_A_27], sep: Parsec[T.Any]) -> Parsec[T.List[_coconut_typevar_A_27]]:  #1060 (line in Coconut source)
        """
    endBy :: Parsec e s a -> Parsec e s sep -> Parsec e s [a]
    """  #1060 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #1060 (line in Coconut source)
    @_coconut.typing.overload  #1060 (line in Coconut source)
    @_coconut_tco  #1060 (line in Coconut source)
    def endBy(p: T.Any, sep: T.Any) -> T.Any:  #1060 (line in Coconut source)
        """
    endBy :: Parsec e s a -> Parsec e s sep -> Parsec e s [a]
    """  #1060 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #1060 (line in Coconut source)
    @_coconut_tco  #1060 (line in Coconut source)
    def endBy(*_coconut_args: _coconut.typing.Any, **_coconut_kwargs: _coconut.typing.Any):  #1060 (line in Coconut source)
        """
    endBy :: Parsec e s a -> Parsec e s sep -> Parsec e s [a]
    """  #1060 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #1060 (line in Coconut source)
else:  #1060 (line in Coconut source)
    @_coconut_tco  #1060 (line in Coconut source)
    @_coconut_match_params('0 p, sep')  #1063 (line in Coconut source)
    def endBy(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #1060 (line in Coconut source)
        """
    endBy :: Parsec e s a -> Parsec e s sep -> Parsec e s [a]
    """  #1060 (line in Coconut source)

        _coconut_match_check_26 = False  # type: _coconut.bool  #1060 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #1060 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #1060 (line in Coconut source)
        if not _coconut_match_check_26:  #1066 (line in Coconut source)
            if TYPE_CHECKING:  #1066 (line in Coconut source)
                _coconut_match_set_name_p = _coconut_sentinel  #1066 (line in Coconut source)
                _coconut_match_set_name_sep = _coconut_sentinel  #1066 (line in Coconut source)
                p = _coconut_sentinel  #1066 (line in Coconut source)
                sep = _coconut_sentinel  #1066 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("p" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("sep" in _coconut_match_kwargs)):  #1066 (line in Coconut source)
                _coconut_match_temp_143 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("p")  #1066 (line in Coconut source)
                _coconut_match_temp_144 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("sep")  #1066 (line in Coconut source)
                _coconut_match_set_name_p = _coconut_match_temp_143  #1066 (line in Coconut source)
                _coconut_match_set_name_sep = _coconut_match_temp_144  #1066 (line in Coconut source)
                if not _coconut_match_kwargs:  #1066 (line in Coconut source)
                    _coconut_match_check_26 = True  #1066 (line in Coconut source)
            if _coconut_match_check_26:  #1066 (line in Coconut source)
                p = _coconut_match_set_name_p  #1066 (line in Coconut source)
                sep = _coconut_match_set_name_sep  #1066 (line in Coconut source)

                return _coconut_tail_call_of(_made_of)((p, sep), _C.endBy(_parser(p), _parser(sep)))  #1066 (line in Coconut source)



        if _coconut_match_check_26 is False:  #1060 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def endBy[A]:', _coconut_match_args, _coconut_match_kwargs)  #1060 (line in Coconut source)




if TYPE_CHECKING:  #1069 (line in Coconut source)
    _coconut_typevar_A_28 = _coconut.typing.TypeVar("_coconut_typevar_A_28", infer_variance=True)  #1069 (line in Coconut source)
    @_coconut.typing.overload  #1069 (line in Coconut source)
    @_coconut_tco  #1069 (line in Coconut source)
    def endBy1(p: Parsec[_coconut_typevar_A_28], sep: Parsec[T.Any]) -> Parsec[T.List[_coconut_typevar_A_28]]:  #1069 (line in Coconut source)
        """
    endBy1 :: Parsec e s a -> Parsec e s sep -> Parsec e s [a]
    """  #1069 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #1069 (line in Coconut source)
    @_coconut.typing.overload  #1069 (line in Coconut source)
    @_coconut_tco  #1069 (line in Coconut source)
    def endBy1(p: T.Any, sep: T.Any) -> T.Any:  #1069 (line in Coconut source)
        """
    endBy1 :: Parsec e s a -> Parsec e s sep -> Parsec e s [a]
    """  #1069 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #1069 (line in Coconut source)
    @_coconut_tco  #1069 (line in Coconut source)
    def endBy1(*_coconut_args: _coconut.typing.Any, **_coconut_kwargs: _coconut.typing.Any):  #1069 (line in Coconut source)
        """
    endBy1 :: Parsec e s a -> Parsec e s sep -> Parsec e s [a]
    """  #1069 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #1069 (line in Coconut source)
else:  #1069 (line in Coconut source)
    @_coconut_tco  #1069 (line in Coconut source)
    @_coconut_match_params('0 p, sep')  #1072 (line in Coconut source)
    def endBy1(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #1069 (line in Coconut source)
        """
    endBy1 :: Parsec e s a -> Parsec e s sep -> Parsec e s [a]
    """  #1069 (line in Coconut source)

        _coconut_match_check_27 = False  # type: _coconut.bool  #1069 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #1069 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #1069 (line in Coconut source)
        if not _coconut_match_check_27:  #1075 (line in Coconut source)
            if TYPE_CHECKING:  #1075 (line in Coconut source)
                _coconut_match_set_name_p = _coconut_sentinel  #1075 (line in Coconut source)
                _coconut_match_set_name_sep = _coconut_sentinel  #1075 (line in Coconut source)
                p = _coconut_sentinel  #1075 (line in Coconut source)
                sep = _coconut_sentinel  #1075 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("p" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("sep" in _coconut_match_kwargs)):  #1075 (line in Coconut source)
                _coconut_match_temp_145 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("p")  #1075 (line in Coconut source)
                _coconut_match_temp_146 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("sep")  #1075 (line in Coconut source)
                _coconut_match_set_name_p = _coconut_match_temp_145  #1075 (line in Coconut source)
                _coconut_match_set_name_sep = _coconut_match_temp_146  #1075 (line in Coconut source)
                if not _coconut_match_kwargs:  #1075 (line in Coconut source)
                    _coconut_match_check_27 = True  #1075 (line in Coconut source)
            if _coconut_match_check_27:  #1075 (line in Coconut source)
                p = _coconut_match_set_name_p  #1075 (line in Coconut source)
                sep = _coconut_match_set_name_sep  #1075 (line in Coconut source)

                return _coconut_tail_call_of(_made_of)((p, sep), _C.endBy1(_parser(p), _parser(sep)))  #1075 (line in Coconut source)



        if _coconut_match_check_27 is False:  #1069 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def endBy1[A]:', _coconut_match_args, _coconut_match_kwargs)  #1069 (line in Coconut source)




if TYPE_CHECKING:  #1078 (line in Coconut source)
    _coconut_typevar_A_29 = _coconut.typing.TypeVar("_coconut_typevar_A_29", infer_variance=True)  #1078 (line in Coconut source)
    @_coconut.typing.overload  #1078 (line in Coconut source)
    @_coconut_tco  #1078 (line in Coconut source)
    def sepEndBy(p: Parsec[_coconut_typevar_A_29], sep: Parsec[T.Any]) -> Parsec[T.List[_coconut_typevar_A_29]]:  #1078 (line in Coconut source)
        """
    sepEndBy :: Parsec e s a -> Parsec e s sep -> Parsec e s [a]
    -- separated by sep, optionally ending with it
    """  #1078 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #1078 (line in Coconut source)
    @_coconut.typing.overload  #1078 (line in Coconut source)
    @_coconut_tco  #1078 (line in Coconut source)
    def sepEndBy(p: T.Any, sep: T.Any) -> T.Any:  #1078 (line in Coconut source)
        """
    sepEndBy :: Parsec e s a -> Parsec e s sep -> Parsec e s [a]
    -- separated by sep, optionally ending with it
    """  #1078 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #1078 (line in Coconut source)
    @_coconut_tco  #1078 (line in Coconut source)
    def sepEndBy(*_coconut_args: _coconut.typing.Any, **_coconut_kwargs: _coconut.typing.Any):  #1078 (line in Coconut source)
        """
    sepEndBy :: Parsec e s a -> Parsec e s sep -> Parsec e s [a]
    -- separated by sep, optionally ending with it
    """  #1078 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #1078 (line in Coconut source)
else:  #1078 (line in Coconut source)
    @_coconut_tco  #1078 (line in Coconut source)
    @_coconut_match_params('0 p, sep')  #1082 (line in Coconut source)
    def sepEndBy(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #1078 (line in Coconut source)
        """
    sepEndBy :: Parsec e s a -> Parsec e s sep -> Parsec e s [a]
    -- separated by sep, optionally ending with it
    """  #1078 (line in Coconut source)

        _coconut_match_check_28 = False  # type: _coconut.bool  #1078 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #1078 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #1078 (line in Coconut source)
        if not _coconut_match_check_28:  #1085 (line in Coconut source)
            if TYPE_CHECKING:  #1085 (line in Coconut source)
                _coconut_match_set_name_p = _coconut_sentinel  #1085 (line in Coconut source)
                _coconut_match_set_name_sep = _coconut_sentinel  #1085 (line in Coconut source)
                p = _coconut_sentinel  #1085 (line in Coconut source)
                sep = _coconut_sentinel  #1085 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("p" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("sep" in _coconut_match_kwargs)):  #1085 (line in Coconut source)
                _coconut_match_temp_147 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("p")  #1085 (line in Coconut source)
                _coconut_match_temp_148 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("sep")  #1085 (line in Coconut source)
                _coconut_match_set_name_p = _coconut_match_temp_147  #1085 (line in Coconut source)
                _coconut_match_set_name_sep = _coconut_match_temp_148  #1085 (line in Coconut source)
                if not _coconut_match_kwargs:  #1085 (line in Coconut source)
                    _coconut_match_check_28 = True  #1085 (line in Coconut source)
            if _coconut_match_check_28:  #1085 (line in Coconut source)
                p = _coconut_match_set_name_p  #1085 (line in Coconut source)
                sep = _coconut_match_set_name_sep  #1085 (line in Coconut source)

                return _coconut_tail_call_of(_made_of)((p, sep), _C.sepEndBy(_parser(p), _parser(sep)))  #1085 (line in Coconut source)



        if _coconut_match_check_28 is False:  #1078 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def sepEndBy[A]:', _coconut_match_args, _coconut_match_kwargs)  #1078 (line in Coconut source)




if TYPE_CHECKING:  #1088 (line in Coconut source)
    _coconut_typevar_A_30 = _coconut.typing.TypeVar("_coconut_typevar_A_30", infer_variance=True)  #1088 (line in Coconut source)
    @_coconut.typing.overload  #1088 (line in Coconut source)
    @_coconut_tco  #1088 (line in Coconut source)
    def sepEndBy1(p: Parsec[_coconut_typevar_A_30], sep: Parsec[T.Any]) -> Parsec[T.List[_coconut_typevar_A_30]]:  #1088 (line in Coconut source)
        """
    sepEndBy1 :: Parsec e s a -> Parsec e s sep -> Parsec e s [a]
    """  #1088 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #1088 (line in Coconut source)
    @_coconut.typing.overload  #1088 (line in Coconut source)
    @_coconut_tco  #1088 (line in Coconut source)
    def sepEndBy1(p: T.Any, sep: T.Any) -> T.Any:  #1088 (line in Coconut source)
        """
    sepEndBy1 :: Parsec e s a -> Parsec e s sep -> Parsec e s [a]
    """  #1088 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #1088 (line in Coconut source)
    @_coconut_tco  #1088 (line in Coconut source)
    def sepEndBy1(*_coconut_args: _coconut.typing.Any, **_coconut_kwargs: _coconut.typing.Any):  #1088 (line in Coconut source)
        """
    sepEndBy1 :: Parsec e s a -> Parsec e s sep -> Parsec e s [a]
    """  #1088 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #1088 (line in Coconut source)
else:  #1088 (line in Coconut source)
    @_coconut_tco  #1088 (line in Coconut source)
    @_coconut_match_params('0 p, sep')  #1091 (line in Coconut source)
    def sepEndBy1(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #1088 (line in Coconut source)
        """
    sepEndBy1 :: Parsec e s a -> Parsec e s sep -> Parsec e s [a]
    """  #1088 (line in Coconut source)

        _coconut_match_check_29 = False  # type: _coconut.bool  #1088 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #1088 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #1088 (line in Coconut source)
        if not _coconut_match_check_29:  #1094 (line in Coconut source)
            if TYPE_CHECKING:  #1094 (line in Coconut source)
                _coconut_match_set_name_p = _coconut_sentinel  #1094 (line in Coconut source)
                _coconut_match_set_name_sep = _coconut_sentinel  #1094 (line in Coconut source)
                p = _coconut_sentinel  #1094 (line in Coconut source)
                sep = _coconut_sentinel  #1094 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("p" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("sep" in _coconut_match_kwargs)):  #1094 (line in Coconut source)
                _coconut_match_temp_149 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("p")  #1094 (line in Coconut source)
                _coconut_match_temp_150 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("sep")  #1094 (line in Coconut source)
                _coconut_match_set_name_p = _coconut_match_temp_149  #1094 (line in Coconut source)
                _coconut_match_set_name_sep = _coconut_match_temp_150  #1094 (line in Coconut source)
                if not _coconut_match_kwargs:  #1094 (line in Coconut source)
                    _coconut_match_check_29 = True  #1094 (line in Coconut source)
            if _coconut_match_check_29:  #1094 (line in Coconut source)
                p = _coconut_match_set_name_p  #1094 (line in Coconut source)
                sep = _coconut_match_set_name_sep  #1094 (line in Coconut source)

                return _coconut_tail_call_of(_made_of)((p, sep), _C.sepEndBy1(_parser(p), _parser(sep)))  #1094 (line in Coconut source)



        if _coconut_match_check_29 is False:  #1088 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def sepEndBy1[A]:', _coconut_match_args, _coconut_match_kwargs)  #1088 (line in Coconut source)




if TYPE_CHECKING:  #1097 (line in Coconut source)
    _coconut_typevar_A_31 = _coconut.typing.TypeVar("_coconut_typevar_A_31", infer_variance=True)  #1097 (line in Coconut source)
    @_coconut.typing.overload  #1097 (line in Coconut source)
    @_coconut_tco  #1097 (line in Coconut source)
    def manyTill(p: Parsec[_coconut_typevar_A_31], end: Parsec[T.Any]) -> Parsec[T.List[_coconut_typevar_A_31]]:  #1097 (line in Coconut source)
        """
    manyTill :: Parsec e s a -> Parsec e s end -> Parsec e s [a]
    -- p until end succeeds
    """  #1097 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #1097 (line in Coconut source)
    @_coconut.typing.overload  #1097 (line in Coconut source)
    @_coconut_tco  #1097 (line in Coconut source)
    def manyTill(p: T.Any, end: T.Any) -> T.Any:  #1097 (line in Coconut source)
        """
    manyTill :: Parsec e s a -> Parsec e s end -> Parsec e s [a]
    -- p until end succeeds
    """  #1097 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #1097 (line in Coconut source)
    @_coconut_tco  #1097 (line in Coconut source)
    def manyTill(*_coconut_args: _coconut.typing.Any, **_coconut_kwargs: _coconut.typing.Any):  #1097 (line in Coconut source)
        """
    manyTill :: Parsec e s a -> Parsec e s end -> Parsec e s [a]
    -- p until end succeeds
    """  #1097 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #1097 (line in Coconut source)
else:  #1097 (line in Coconut source)
    @_coconut_tco  #1097 (line in Coconut source)
    @_coconut_match_params('0 p, end')  #1101 (line in Coconut source)
    def manyTill(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #1097 (line in Coconut source)
        """
    manyTill :: Parsec e s a -> Parsec e s end -> Parsec e s [a]
    -- p until end succeeds
    """  #1097 (line in Coconut source)

        _coconut_match_check_30 = False  # type: _coconut.bool  #1097 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #1097 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #1097 (line in Coconut source)
        if not _coconut_match_check_30:  #1104 (line in Coconut source)
            if TYPE_CHECKING:  #1104 (line in Coconut source)
                _coconut_match_set_name_p = _coconut_sentinel  #1104 (line in Coconut source)
                _coconut_match_set_name_end = _coconut_sentinel  #1104 (line in Coconut source)
                p = _coconut_sentinel  #1104 (line in Coconut source)
                end = _coconut_sentinel  #1104 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("p" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("end" in _coconut_match_kwargs)):  #1104 (line in Coconut source)
                _coconut_match_temp_151 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("p")  #1104 (line in Coconut source)
                _coconut_match_temp_152 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("end")  #1104 (line in Coconut source)
                _coconut_match_set_name_p = _coconut_match_temp_151  #1104 (line in Coconut source)
                _coconut_match_set_name_end = _coconut_match_temp_152  #1104 (line in Coconut source)
                if not _coconut_match_kwargs:  #1104 (line in Coconut source)
                    _coconut_match_check_30 = True  #1104 (line in Coconut source)
            if _coconut_match_check_30:  #1104 (line in Coconut source)
                p = _coconut_match_set_name_p  #1104 (line in Coconut source)
                end = _coconut_match_set_name_end  #1104 (line in Coconut source)

                return _coconut_tail_call_of(_made_of)((p, end), _C.manyTill(_parser(p), _parser(end)))  #1104 (line in Coconut source)



        if _coconut_match_check_30 is False:  #1097 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def manyTill[A]:', _coconut_match_args, _coconut_match_kwargs)  #1097 (line in Coconut source)




if TYPE_CHECKING:  #1107 (line in Coconut source)
    _coconut_typevar_A_32 = _coconut.typing.TypeVar("_coconut_typevar_A_32", infer_variance=True)  #1107 (line in Coconut source)
    _coconut_typevar_B_6 = _coconut.typing.TypeVar("_coconut_typevar_B_6", infer_variance=True)  #1107 (line in Coconut source)
    @_coconut.typing.overload  #1107 (line in Coconut source)
    @_coconut_tco  #1107 (line in Coconut source)
    def manyTill_(p: Parsec[_coconut_typevar_A_32], end: Parsec[_coconut_typevar_B_6]) -> Parsec[(_coconut.typing.Tuple[T.List[_coconut_typevar_A_32], _coconut_typevar_B_6])]:  #1107 (line in Coconut source)
        """
    manyTill_ :: Parsec e s a -> Parsec e s end -> Parsec e s ([a], end)
    """  #1107 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #1107 (line in Coconut source)
    @_coconut.typing.overload  #1107 (line in Coconut source)
    @_coconut_tco  #1107 (line in Coconut source)
    def manyTill_(p: T.Any, end: T.Any) -> T.Any:  #1107 (line in Coconut source)
        """
    manyTill_ :: Parsec e s a -> Parsec e s end -> Parsec e s ([a], end)
    """  #1107 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #1107 (line in Coconut source)
    @_coconut_tco  #1107 (line in Coconut source)
    def manyTill_(*_coconut_args: _coconut.typing.Any, **_coconut_kwargs: _coconut.typing.Any):  #1107 (line in Coconut source)
        """
    manyTill_ :: Parsec e s a -> Parsec e s end -> Parsec e s ([a], end)
    """  #1107 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #1107 (line in Coconut source)
else:  #1107 (line in Coconut source)
    @_coconut_tco  #1107 (line in Coconut source)
    @_coconut_match_params('0 p, end')  #1110 (line in Coconut source)
    def manyTill_(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #1107 (line in Coconut source)
        """
    manyTill_ :: Parsec e s a -> Parsec e s end -> Parsec e s ([a], end)
    """  #1107 (line in Coconut source)

        _coconut_match_check_31 = False  # type: _coconut.bool  #1107 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #1107 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #1107 (line in Coconut source)
        if not _coconut_match_check_31:  #1113 (line in Coconut source)
            if TYPE_CHECKING:  #1113 (line in Coconut source)
                _coconut_match_set_name_p = _coconut_sentinel  #1113 (line in Coconut source)
                _coconut_match_set_name_end = _coconut_sentinel  #1113 (line in Coconut source)
                p = _coconut_sentinel  #1113 (line in Coconut source)
                end = _coconut_sentinel  #1113 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("p" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("end" in _coconut_match_kwargs)):  #1113 (line in Coconut source)
                _coconut_match_temp_153 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("p")  #1113 (line in Coconut source)
                _coconut_match_temp_154 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("end")  #1113 (line in Coconut source)
                _coconut_match_set_name_p = _coconut_match_temp_153  #1113 (line in Coconut source)
                _coconut_match_set_name_end = _coconut_match_temp_154  #1113 (line in Coconut source)
                if not _coconut_match_kwargs:  #1113 (line in Coconut source)
                    _coconut_match_check_31 = True  #1113 (line in Coconut source)
            if _coconut_match_check_31:  #1113 (line in Coconut source)
                p = _coconut_match_set_name_p  #1113 (line in Coconut source)
                end = _coconut_match_set_name_end  #1113 (line in Coconut source)

                return _coconut_tail_call_of(_made_of)((p, end), _C.manyTill_(_parser(p), _parser(end)))  #1113 (line in Coconut source)



        if _coconut_match_check_31 is False:  #1107 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def manyTill_[A, B]:', _coconut_match_args, _coconut_match_kwargs)  #1107 (line in Coconut source)




if TYPE_CHECKING:  #1116 (line in Coconut source)
    _coconut_typevar_A_33 = _coconut.typing.TypeVar("_coconut_typevar_A_33", infer_variance=True)  #1116 (line in Coconut source)
    @_coconut.typing.overload  #1116 (line in Coconut source)
    @_coconut_tco  #1116 (line in Coconut source)
    def someTill(p: Parsec[_coconut_typevar_A_33], end: Parsec[T.Any]) -> Parsec[T.List[_coconut_typevar_A_33]]:  #1116 (line in Coconut source)
        """
    someTill :: Parsec e s a -> Parsec e s end -> Parsec e s [a]
    """  #1116 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #1116 (line in Coconut source)
    @_coconut.typing.overload  #1116 (line in Coconut source)
    @_coconut_tco  #1116 (line in Coconut source)
    def someTill(p: T.Any, end: T.Any) -> T.Any:  #1116 (line in Coconut source)
        """
    someTill :: Parsec e s a -> Parsec e s end -> Parsec e s [a]
    """  #1116 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #1116 (line in Coconut source)
    @_coconut_tco  #1116 (line in Coconut source)
    def someTill(*_coconut_args: _coconut.typing.Any, **_coconut_kwargs: _coconut.typing.Any):  #1116 (line in Coconut source)
        """
    someTill :: Parsec e s a -> Parsec e s end -> Parsec e s [a]
    """  #1116 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #1116 (line in Coconut source)
else:  #1116 (line in Coconut source)
    @_coconut_tco  #1116 (line in Coconut source)
    @_coconut_match_params('0 p, end')  #1119 (line in Coconut source)
    def someTill(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #1116 (line in Coconut source)
        """
    someTill :: Parsec e s a -> Parsec e s end -> Parsec e s [a]
    """  #1116 (line in Coconut source)

        _coconut_match_check_32 = False  # type: _coconut.bool  #1116 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #1116 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #1116 (line in Coconut source)
        if not _coconut_match_check_32:  #1122 (line in Coconut source)
            if TYPE_CHECKING:  #1122 (line in Coconut source)
                _coconut_match_set_name_p = _coconut_sentinel  #1122 (line in Coconut source)
                _coconut_match_set_name_end = _coconut_sentinel  #1122 (line in Coconut source)
                p = _coconut_sentinel  #1122 (line in Coconut source)
                end = _coconut_sentinel  #1122 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("p" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("end" in _coconut_match_kwargs)):  #1122 (line in Coconut source)
                _coconut_match_temp_155 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("p")  #1122 (line in Coconut source)
                _coconut_match_temp_156 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("end")  #1122 (line in Coconut source)
                _coconut_match_set_name_p = _coconut_match_temp_155  #1122 (line in Coconut source)
                _coconut_match_set_name_end = _coconut_match_temp_156  #1122 (line in Coconut source)
                if not _coconut_match_kwargs:  #1122 (line in Coconut source)
                    _coconut_match_check_32 = True  #1122 (line in Coconut source)
            if _coconut_match_check_32:  #1122 (line in Coconut source)
                p = _coconut_match_set_name_p  #1122 (line in Coconut source)
                end = _coconut_match_set_name_end  #1122 (line in Coconut source)

                return _coconut_tail_call_of(_made_of)((p, end), _C.someTill(_parser(p), _parser(end)))  #1122 (line in Coconut source)



        if _coconut_match_check_32 is False:  #1116 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def someTill[A]:', _coconut_match_args, _coconut_match_kwargs)  #1116 (line in Coconut source)




if TYPE_CHECKING:  #1125 (line in Coconut source)
    _coconut_typevar_A_34 = _coconut.typing.TypeVar("_coconut_typevar_A_34", infer_variance=True)  #1125 (line in Coconut source)
    _coconut_typevar_B_7 = _coconut.typing.TypeVar("_coconut_typevar_B_7", infer_variance=True)  #1125 (line in Coconut source)
    @_coconut.typing.overload  #1125 (line in Coconut source)
    @_coconut_tco  #1125 (line in Coconut source)
    def someTill_(p: Parsec[_coconut_typevar_A_34], end: Parsec[_coconut_typevar_B_7]) -> Parsec[(_coconut.typing.Tuple[T.List[_coconut_typevar_A_34], _coconut_typevar_B_7])]:  #1125 (line in Coconut source)
        """
    someTill_ :: Parsec e s a -> Parsec e s end -> Parsec e s ([a], end)
    """  #1125 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #1125 (line in Coconut source)
    @_coconut.typing.overload  #1125 (line in Coconut source)
    @_coconut_tco  #1125 (line in Coconut source)
    def someTill_(p: T.Any, end: T.Any) -> T.Any:  #1125 (line in Coconut source)
        """
    someTill_ :: Parsec e s a -> Parsec e s end -> Parsec e s ([a], end)
    """  #1125 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #1125 (line in Coconut source)
    @_coconut_tco  #1125 (line in Coconut source)
    def someTill_(*_coconut_args: _coconut.typing.Any, **_coconut_kwargs: _coconut.typing.Any):  #1125 (line in Coconut source)
        """
    someTill_ :: Parsec e s a -> Parsec e s end -> Parsec e s ([a], end)
    """  #1125 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #1125 (line in Coconut source)
else:  #1125 (line in Coconut source)
    @_coconut_tco  #1125 (line in Coconut source)
    @_coconut_match_params('0 p, end')  #1128 (line in Coconut source)
    def someTill_(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #1125 (line in Coconut source)
        """
    someTill_ :: Parsec e s a -> Parsec e s end -> Parsec e s ([a], end)
    """  #1125 (line in Coconut source)

        _coconut_match_check_33 = False  # type: _coconut.bool  #1125 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #1125 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #1125 (line in Coconut source)
        if not _coconut_match_check_33:  #1131 (line in Coconut source)
            if TYPE_CHECKING:  #1131 (line in Coconut source)
                _coconut_match_set_name_p = _coconut_sentinel  #1131 (line in Coconut source)
                _coconut_match_set_name_end = _coconut_sentinel  #1131 (line in Coconut source)
                p = _coconut_sentinel  #1131 (line in Coconut source)
                end = _coconut_sentinel  #1131 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("p" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("end" in _coconut_match_kwargs)):  #1131 (line in Coconut source)
                _coconut_match_temp_157 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("p")  #1131 (line in Coconut source)
                _coconut_match_temp_158 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("end")  #1131 (line in Coconut source)
                _coconut_match_set_name_p = _coconut_match_temp_157  #1131 (line in Coconut source)
                _coconut_match_set_name_end = _coconut_match_temp_158  #1131 (line in Coconut source)
                if not _coconut_match_kwargs:  #1131 (line in Coconut source)
                    _coconut_match_check_33 = True  #1131 (line in Coconut source)
            if _coconut_match_check_33:  #1131 (line in Coconut source)
                p = _coconut_match_set_name_p  #1131 (line in Coconut source)
                end = _coconut_match_set_name_end  #1131 (line in Coconut source)

                return _coconut_tail_call_of(_made_of)((p, end), _C.someTill_(_parser(p), _parser(end)))  #1131 (line in Coconut source)



        if _coconut_match_check_33 is False:  #1125 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def someTill_[A, B]:', _coconut_match_args, _coconut_match_kwargs)  #1125 (line in Coconut source)




if TYPE_CHECKING:  #1134 (line in Coconut source)
    @_coconut.typing.overload  #1134 (line in Coconut source)
    @_coconut_tco  #1134 (line in Coconut source)
    def skipMany(p: Parsec[T.Any]) -> Parsec[Unit]:  #1134 (line in Coconut source)
        """
    skipMany :: Parsec e s a -> Parsec e s ()
    """  #1134 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #1134 (line in Coconut source)
    @_coconut.typing.overload  #1134 (line in Coconut source)
    @_coconut_tco  #1134 (line in Coconut source)
    def skipMany(p: T.Any) -> T.Any:  #1134 (line in Coconut source)
        """
    skipMany :: Parsec e s a -> Parsec e s ()
    """  #1134 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #1134 (line in Coconut source)
    @_coconut_tco  #1134 (line in Coconut source)
    def skipMany(*_coconut_args: _coconut.typing.Any, **_coconut_kwargs: _coconut.typing.Any):  #1134 (line in Coconut source)
        """
    skipMany :: Parsec e s a -> Parsec e s ()
    """  #1134 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #1134 (line in Coconut source)
else:  #1134 (line in Coconut source)
    @_coconut_tco  #1134 (line in Coconut source)
    @_coconut_match_params('0 p')  #1137 (line in Coconut source)
    def skipMany(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #1134 (line in Coconut source)
        """
    skipMany :: Parsec e s a -> Parsec e s ()
    """  #1134 (line in Coconut source)

        _coconut_match_check_34 = False  # type: _coconut.bool  #1134 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #1134 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #1134 (line in Coconut source)
        if not _coconut_match_check_34:  #1140 (line in Coconut source)
            if TYPE_CHECKING:  #1140 (line in Coconut source)
                _coconut_match_set_name_p = _coconut_sentinel  #1140 (line in Coconut source)
                p = _coconut_sentinel  #1140 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("p" in _coconut_match_kwargs)):  #1140 (line in Coconut source)
                _coconut_match_temp_159 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("p")  #1140 (line in Coconut source)
                _coconut_match_set_name_p = _coconut_match_temp_159  #1140 (line in Coconut source)
                if not _coconut_match_kwargs:  #1140 (line in Coconut source)
                    _coconut_match_check_34 = True  #1140 (line in Coconut source)
            if _coconut_match_check_34:  #1140 (line in Coconut source)
                p = _coconut_match_set_name_p  #1140 (line in Coconut source)

                return _coconut_tail_call_of(_made_of)((p,), _C.skipMany(_parser(p)))  #1140 (line in Coconut source)



        if _coconut_match_check_34 is False:  #1134 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def skipMany:', _coconut_match_args, _coconut_match_kwargs)  #1134 (line in Coconut source)




if TYPE_CHECKING:  #1143 (line in Coconut source)
    @_coconut.typing.overload  #1143 (line in Coconut source)
    @_coconut_tco  #1143 (line in Coconut source)
    def skipSome(p: Parsec[T.Any]) -> Parsec[Unit]:  #1143 (line in Coconut source)
        """
    skipSome :: Parsec e s a -> Parsec e s ()
    """  #1143 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #1143 (line in Coconut source)
    @_coconut.typing.overload  #1143 (line in Coconut source)
    @_coconut_tco  #1143 (line in Coconut source)
    def skipSome(p: T.Any) -> T.Any:  #1143 (line in Coconut source)
        """
    skipSome :: Parsec e s a -> Parsec e s ()
    """  #1143 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #1143 (line in Coconut source)
    @_coconut_tco  #1143 (line in Coconut source)
    def skipSome(*_coconut_args: _coconut.typing.Any, **_coconut_kwargs: _coconut.typing.Any):  #1143 (line in Coconut source)
        """
    skipSome :: Parsec e s a -> Parsec e s ()
    """  #1143 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #1143 (line in Coconut source)
else:  #1143 (line in Coconut source)
    @_coconut_tco  #1143 (line in Coconut source)
    @_coconut_match_params('0 p')  #1146 (line in Coconut source)
    def skipSome(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #1143 (line in Coconut source)
        """
    skipSome :: Parsec e s a -> Parsec e s ()
    """  #1143 (line in Coconut source)

        _coconut_match_check_35 = False  # type: _coconut.bool  #1143 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #1143 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #1143 (line in Coconut source)
        if not _coconut_match_check_35:  #1149 (line in Coconut source)
            if TYPE_CHECKING:  #1149 (line in Coconut source)
                _coconut_match_set_name_p = _coconut_sentinel  #1149 (line in Coconut source)
                p = _coconut_sentinel  #1149 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("p" in _coconut_match_kwargs)):  #1149 (line in Coconut source)
                _coconut_match_temp_160 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("p")  #1149 (line in Coconut source)
                _coconut_match_set_name_p = _coconut_match_temp_160  #1149 (line in Coconut source)
                if not _coconut_match_kwargs:  #1149 (line in Coconut source)
                    _coconut_match_check_35 = True  #1149 (line in Coconut source)
            if _coconut_match_check_35:  #1149 (line in Coconut source)
                p = _coconut_match_set_name_p  #1149 (line in Coconut source)

                return _coconut_tail_call_of(_made_of)((p,), _C.skipSome(_parser(p)))  #1149 (line in Coconut source)



        if _coconut_match_check_35 is False:  #1143 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def skipSome:', _coconut_match_args, _coconut_match_kwargs)  #1143 (line in Coconut source)




if TYPE_CHECKING:  #1152 (line in Coconut source)
    @_coconut.typing.overload  #1152 (line in Coconut source)
    @_coconut_tco  #1152 (line in Coconut source)
    def skipCount(n: int, p: Parsec[T.Any]) -> Parsec[Unit]:  #1152 (line in Coconut source)
        """
    skipCount :: Int -> Parsec e s a -> Parsec e s ()
    """  #1152 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #1152 (line in Coconut source)
    @_coconut.typing.overload  #1152 (line in Coconut source)
    @_coconut_tco  #1152 (line in Coconut source)
    def skipCount(n: int, p: T.Any) -> T.Any:  #1152 (line in Coconut source)
        """
    skipCount :: Int -> Parsec e s a -> Parsec e s ()
    """  #1152 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #1152 (line in Coconut source)
    @_coconut_tco  #1152 (line in Coconut source)
    def skipCount(*_coconut_args: _coconut.typing.Any, **_coconut_kwargs: _coconut.typing.Any):  #1152 (line in Coconut source)
        """
    skipCount :: Int -> Parsec e s a -> Parsec e s ()
    """  #1152 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #1152 (line in Coconut source)
else:  #1152 (line in Coconut source)
    @_coconut_tco  #1152 (line in Coconut source)
    @_coconut_match_params('0 n, p')  #1155 (line in Coconut source)
    def skipCount(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #1152 (line in Coconut source)
        """
    skipCount :: Int -> Parsec e s a -> Parsec e s ()
    """  #1152 (line in Coconut source)

        _coconut_match_check_36 = False  # type: _coconut.bool  #1152 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #1152 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #1152 (line in Coconut source)
        if not _coconut_match_check_36:  #1158 (line in Coconut source)
            if TYPE_CHECKING:  #1158 (line in Coconut source)
                _coconut_match_set_name_n = _coconut_sentinel  #1158 (line in Coconut source)
                _coconut_match_set_name_p = _coconut_sentinel  #1158 (line in Coconut source)
                n = _coconut_sentinel  #1158 (line in Coconut source)
                p = _coconut_sentinel  #1158 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("n" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("p" in _coconut_match_kwargs)):  #1158 (line in Coconut source)
                _coconut_match_temp_161 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("n")  #1158 (line in Coconut source)
                _coconut_match_temp_162 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("p")  #1158 (line in Coconut source)
                _coconut_match_set_name_n = _coconut_match_temp_161  #1158 (line in Coconut source)
                _coconut_match_set_name_p = _coconut_match_temp_162  #1158 (line in Coconut source)
                if not _coconut_match_kwargs:  #1158 (line in Coconut source)
                    _coconut_match_check_36 = True  #1158 (line in Coconut source)
            if _coconut_match_check_36:  #1158 (line in Coconut source)
                n = _coconut_match_set_name_n  #1158 (line in Coconut source)
                p = _coconut_match_set_name_p  #1158 (line in Coconut source)

                return _coconut_tail_call_of(_made_of)((p,), _C.skipCount(n, _parser(p)))  #1158 (line in Coconut source)



        if _coconut_match_check_36 is False:  #1152 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def skipCount:', _coconut_match_args, _coconut_match_kwargs)  #1152 (line in Coconut source)




if TYPE_CHECKING:  #1161 (line in Coconut source)
    _coconut_typevar_B_8 = _coconut.typing.TypeVar("_coconut_typevar_B_8", infer_variance=True)  #1161 (line in Coconut source)
    @_coconut.typing.overload  #1161 (line in Coconut source)
    @_coconut_tco  #1161 (line in Coconut source)
    def skipManyTill(p: Parsec[T.Any], end: Parsec[_coconut_typevar_B_8]) -> Parsec[_coconut_typevar_B_8]:  #1161 (line in Coconut source)
        """
    skipManyTill :: Parsec e s a -> Parsec e s end -> Parsec e s end
    -- p until end succeeds, giving end's result
    """  #1161 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #1161 (line in Coconut source)
    @_coconut.typing.overload  #1161 (line in Coconut source)
    @_coconut_tco  #1161 (line in Coconut source)
    def skipManyTill(p: T.Any, end: T.Any) -> T.Any:  #1161 (line in Coconut source)
        """
    skipManyTill :: Parsec e s a -> Parsec e s end -> Parsec e s end
    -- p until end succeeds, giving end's result
    """  #1161 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #1161 (line in Coconut source)
    @_coconut_tco  #1161 (line in Coconut source)
    def skipManyTill(*_coconut_args: _coconut.typing.Any, **_coconut_kwargs: _coconut.typing.Any):  #1161 (line in Coconut source)
        """
    skipManyTill :: Parsec e s a -> Parsec e s end -> Parsec e s end
    -- p until end succeeds, giving end's result
    """  #1161 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #1161 (line in Coconut source)
else:  #1161 (line in Coconut source)
    @_coconut_tco  #1161 (line in Coconut source)
    @_coconut_match_params('0 p, end')  #1165 (line in Coconut source)
    def skipManyTill(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #1161 (line in Coconut source)
        """
    skipManyTill :: Parsec e s a -> Parsec e s end -> Parsec e s end
    -- p until end succeeds, giving end's result
    """  #1161 (line in Coconut source)

        _coconut_match_check_37 = False  # type: _coconut.bool  #1161 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #1161 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #1161 (line in Coconut source)
        if not _coconut_match_check_37:  #1168 (line in Coconut source)
            if TYPE_CHECKING:  #1168 (line in Coconut source)
                _coconut_match_set_name_p = _coconut_sentinel  #1168 (line in Coconut source)
                _coconut_match_set_name_end = _coconut_sentinel  #1168 (line in Coconut source)
                p = _coconut_sentinel  #1168 (line in Coconut source)
                end = _coconut_sentinel  #1168 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("p" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("end" in _coconut_match_kwargs)):  #1168 (line in Coconut source)
                _coconut_match_temp_163 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("p")  #1168 (line in Coconut source)
                _coconut_match_temp_164 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("end")  #1168 (line in Coconut source)
                _coconut_match_set_name_p = _coconut_match_temp_163  #1168 (line in Coconut source)
                _coconut_match_set_name_end = _coconut_match_temp_164  #1168 (line in Coconut source)
                if not _coconut_match_kwargs:  #1168 (line in Coconut source)
                    _coconut_match_check_37 = True  #1168 (line in Coconut source)
            if _coconut_match_check_37:  #1168 (line in Coconut source)
                p = _coconut_match_set_name_p  #1168 (line in Coconut source)
                end = _coconut_match_set_name_end  #1168 (line in Coconut source)

                return _coconut_tail_call_of(_made_of)((p, end), _C.skipManyTill(_parser(p), _parser(end)))  #1168 (line in Coconut source)



        if _coconut_match_check_37 is False:  #1161 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def skipManyTill[B]:', _coconut_match_args, _coconut_match_kwargs)  #1161 (line in Coconut source)




if TYPE_CHECKING:  #1171 (line in Coconut source)
    _coconut_typevar_B_9 = _coconut.typing.TypeVar("_coconut_typevar_B_9", infer_variance=True)  #1171 (line in Coconut source)
    @_coconut.typing.overload  #1171 (line in Coconut source)
    @_coconut_tco  #1171 (line in Coconut source)
    def skipSomeTill(p: Parsec[T.Any], end: Parsec[_coconut_typevar_B_9]) -> Parsec[_coconut_typevar_B_9]:  #1171 (line in Coconut source)
        """
    skipSomeTill :: Parsec e s a -> Parsec e s end -> Parsec e s end
    """  #1171 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #1171 (line in Coconut source)
    @_coconut.typing.overload  #1171 (line in Coconut source)
    @_coconut_tco  #1171 (line in Coconut source)
    def skipSomeTill(p: T.Any, end: T.Any) -> T.Any:  #1171 (line in Coconut source)
        """
    skipSomeTill :: Parsec e s a -> Parsec e s end -> Parsec e s end
    """  #1171 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #1171 (line in Coconut source)
    @_coconut_tco  #1171 (line in Coconut source)
    def skipSomeTill(*_coconut_args: _coconut.typing.Any, **_coconut_kwargs: _coconut.typing.Any):  #1171 (line in Coconut source)
        """
    skipSomeTill :: Parsec e s a -> Parsec e s end -> Parsec e s end
    """  #1171 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #1171 (line in Coconut source)
else:  #1171 (line in Coconut source)
    @_coconut_tco  #1171 (line in Coconut source)
    @_coconut_match_params('0 p, end')  #1174 (line in Coconut source)
    def skipSomeTill(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #1171 (line in Coconut source)
        """
    skipSomeTill :: Parsec e s a -> Parsec e s end -> Parsec e s end
    """  #1171 (line in Coconut source)

        _coconut_match_check_38 = False  # type: _coconut.bool  #1171 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #1171 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #1171 (line in Coconut source)
        if not _coconut_match_check_38:  #1177 (line in Coconut source)
            if TYPE_CHECKING:  #1177 (line in Coconut source)
                _coconut_match_set_name_p = _coconut_sentinel  #1177 (line in Coconut source)
                _coconut_match_set_name_end = _coconut_sentinel  #1177 (line in Coconut source)
                p = _coconut_sentinel  #1177 (line in Coconut source)
                end = _coconut_sentinel  #1177 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("p" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("end" in _coconut_match_kwargs)):  #1177 (line in Coconut source)
                _coconut_match_temp_165 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("p")  #1177 (line in Coconut source)
                _coconut_match_temp_166 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("end")  #1177 (line in Coconut source)
                _coconut_match_set_name_p = _coconut_match_temp_165  #1177 (line in Coconut source)
                _coconut_match_set_name_end = _coconut_match_temp_166  #1177 (line in Coconut source)
                if not _coconut_match_kwargs:  #1177 (line in Coconut source)
                    _coconut_match_check_38 = True  #1177 (line in Coconut source)
            if _coconut_match_check_38:  #1177 (line in Coconut source)
                p = _coconut_match_set_name_p  #1177 (line in Coconut source)
                end = _coconut_match_set_name_end  #1177 (line in Coconut source)

                return _coconut_tail_call_of(_made_of)((p, end), _C.skipSomeTill(_parser(p), _parser(end)))  #1177 (line in Coconut source)



        if _coconut_match_check_38 is False:  #1171 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def skipSomeTill[B]:', _coconut_match_args, _coconut_match_kwargs)  #1171 (line in Coconut source)




__all__ = [  #1180 (line in Coconut source)
    "tokens",  #1181 (line in Coconut source)
    "Parsec",  #1182 (line in Coconut source)
    "asParsec",  #1183 (line in Coconut source)
    "lazy",  #1184 (line in Coconut source)
    "runParser",  #1185 (line in Coconut source)
    "parse",  #1186 (line in Coconut source)
    "runParser_",  #1187 (line in Coconut source)
    "parseMaybe",  #1188 (line in Coconut source)
    "parseTest",  #1189 (line in Coconut source)
    "parseError",  #1190 (line in Coconut source)
    "failure",  #1191 (line in Coconut source)
    "fancyFailure",  #1192 (line in Coconut source)
    "unexpected",  #1193 (line in Coconut source)
    "customFailure",  #1194 (line in Coconut source)
    "region",  #1195 (line in Coconut source)
    "registerParseError",  #1196 (line in Coconut source)
    "registerFailure",  #1197 (line in Coconut source)
    "registerFancyFailure",  #1198 (line in Coconut source)
    "label",  #1199 (line in Coconut source)
    "hidden",  #1200 (line in Coconut source)
    "try_",  #1201 (line in Coconut source)
    "lookAhead",  #1202 (line in Coconut source)
    "notFollowedBy",  #1203 (line in Coconut source)
    "withRecovery",  #1204 (line in Coconut source)
    "observing",  #1205 (line in Coconut source)
    "eof",  #1206 (line in Coconut source)
    "token",  #1207 (line in Coconut source)
    "satisfy",  #1208 (line in Coconut source)
    "single",  #1209 (line in Coconut source)
    "anySingle",  #1210 (line in Coconut source)
    "anySingleBut",  #1211 (line in Coconut source)
    "oneOf",  #1212 (line in Coconut source)
    "noneOf",  #1213 (line in Coconut source)
    "chunk",  #1214 (line in Coconut source)
    "takeWhileP",  #1215 (line in Coconut source)
    "takeWhile1P",  #1216 (line in Coconut source)
    "takeP",  #1217 (line in Coconut source)
    "takeRest",  #1218 (line in Coconut source)
    "atEnd",  #1219 (line in Coconut source)
    "getParserState",  #1220 (line in Coconut source)
    "getInput",  #1221 (line in Coconut source)
    "getOffset",  #1222 (line in Coconut source)
    "getSourcePos",  #1223 (line in Coconut source)
    "updateParserState",  #1224 (line in Coconut source)
    "setParserState",  #1225 (line in Coconut source)
    "setInput",  #1226 (line in Coconut source)
    "setOffset",  #1227 (line in Coconut source)
    "match_",  #1228 (line in Coconut source)
    "many",  #1229 (line in Coconut source)
    "some",  #1230 (line in Coconut source)
    "optional",  #1231 (line in Coconut source)
    "option",  #1232 (line in Coconut source)
    "choice",  #1233 (line in Coconut source)
    "between",  #1234 (line in Coconut source)
    "eitherP",  #1235 (line in Coconut source)
    "count",  #1236 (line in Coconut source)
    "count_",  #1237 (line in Coconut source)
    "sepBy",  #1238 (line in Coconut source)
    "sepBy1",  #1239 (line in Coconut source)
    "endBy",  #1240 (line in Coconut source)
    "endBy1",  #1241 (line in Coconut source)
    "sepEndBy",  #1242 (line in Coconut source)
    "sepEndBy1",  #1243 (line in Coconut source)
    "manyTill",  #1244 (line in Coconut source)
    "manyTill_",  #1245 (line in Coconut source)
    "someTill",  #1246 (line in Coconut source)
    "someTill_",  #1247 (line in Coconut source)
    "skipMany",  #1248 (line in Coconut source)
    "skipSome",  #1249 (line in Coconut source)
    "skipCount",  #1250 (line in Coconut source)
    "skipManyTill",  #1251 (line in Coconut source)
    "skipSomeTill", "_coconut_op_U3c_U3f_U3e"]  #1252 (line in Coconut source)

__all__.extend(_Pos.__all__)  # NOQA (re-exported; pyright reads this form)  #1256 (line in Coconut source)
__all__.extend(_State_.__all__)  # NOQA  #1257 (line in Coconut source)
__all__.extend(_Stream.__all__)  # NOQA  #1258 (line in Coconut source)
__all__.extend(_Error_.__all__)  # NOQA  #1259 (line in Coconut source)
