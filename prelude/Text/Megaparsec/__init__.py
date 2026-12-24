#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x8796a085

# Compiled with Coconut version 3.4.0-post_dev39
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
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev39', '39', True)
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
from prelude.base.show import show  #74 (line in Coconut source)
from prelude.base.types import Maybe  #75 (line in Coconut source)
from prelude.base.types import Unit  #75 (line in Coconut source)
from prelude.base.types import Just  #75 (line in Coconut source)
from prelude.base.types import Nothing  #75 (line in Coconut source)
from prelude.base.types import nothing  #75 (line in Coconut source)
from prelude.base.types import Left  #75 (line in Coconut source)
from prelude.base.types import Right  #75 (line in Coconut source)
from prelude.base.types import Either  #75 (line in Coconut source)
import prelude.Control.Applicative as _A  #76 (line in Coconut source)
from prelude.Control.Monad.Trans.Control import control  #77 (line in Coconut source)
import prelude.Control.Monad.Combinators as _C  #78 (line in Coconut source)
from prelude.Data.List.NonEmpty import fromList  #79 (line in Coconut source)
# (before the names that they define, since State is also a type)
import prelude.Text.Megaparsec.Pos as _Pos  #81 (line in Coconut source)
import prelude.Text.Megaparsec.State as _State_  #82 (line in Coconut source)
import prelude.Text.Megaparsec.Stream as _Stream  #83 (line in Coconut source)
import prelude.Text.Megaparsec.Error as _Error_  #84 (line in Coconut source)
from prelude.Text.Megaparsec.Pos import *  # NOQA (re-exported)  #85 (line in Coconut source)
from prelude.Text.Megaparsec.State import *  # NOQA (re-exported)  #86 (line in Coconut source)
from prelude.Text.Megaparsec.Stream import *  # NOQA (re-exported)  #87 (line in Coconut source)
from prelude.Text.Megaparsec.Stream import _Source  #88 (line in Coconut source)
from prelude.Text.Megaparsec.Stream import _source  #88 (line in Coconut source)
from prelude.Text.Megaparsec.Stream import _pos_state  #88 (line in Coconut source)
from prelude.Text.Megaparsec.Stream import _move_to  #88 (line in Coconut source)
from prelude.Text.Megaparsec.Stream import _span  #88 (line in Coconut source)
from prelude.Text.Megaparsec.Error import *  # NOQA (re-exported)  #89 (line in Coconut source)


# Parsers. Inside of the interpreter, the state is an index into the input
# and a _St: the token at index i is at the offset i + shift, so parsers move
# through the input without copying the rest of it. Hints are what would
# also have been accepted at the current position (such as another digit
# after a number), which the next parser adds to its error if it fails there.

if TYPE_CHECKING:  #98 (line in Coconut source)
    _Hints = _coconut.TypeAliasType("_Hints", 'T.FrozenSet[ErrorItem]')  # type: _coconut.typing.TypeAlias  #98 (line in Coconut source)
else:  #98 (line in Coconut source)
    _Hints = _coconut_type_alias('_Hints', 'T.FrozenSet[ErrorItem]', _coconut.globals())  #98 (line in Coconut source)


_no_hints: _Hints = _coconut.frozenset()  #100 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #100 (line in Coconut source)


class _St(_coconut.typing.NamedTuple("_St", [("inp", 'T.Any'), ("shift", 'int'), ("source", '_Source'), ("errors", 'T.Any')])):  #103 (line in Coconut source)
    __slots__ = ()  #103 (line in Coconut source)
    _coconut_is_data = True  #103 (line in Coconut source)
    __match_args__ = ('inp', 'shift', 'source', 'errors')  #103 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #103 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #103 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #103 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #103 (line in Coconut source)
    def __eq__(self, other):  #103 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #103 (line in Coconut source)
    def __hash__(self):  #103 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #103 (line in Coconut source)
    if not TYPE_CHECKING:  #103 (line in Coconut source)
        inp: T.Any  #103 (line in Coconut source)
        shift: int  #103 (line in Coconut source)
        source: _Source  #103 (line in Coconut source)
        errors: T.Any  #103 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #103 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #103 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #103 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #103 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #103 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (inp, shift, source, errors,) = _coconut.data_field_getters(4)  #103 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #103 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('inp', 'shift', 'source', 'errors'))  #103 (line in Coconut source)


class _coconut_union__Reply(_coconut.union_base):  #106 (line in Coconut source)
    __slots__ = ()  #106 (line in Coconut source)
    if TYPE_CHECKING:  #106 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[_Ok], _coconut.typing.Type[_Failed]], ...]]'  #106 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union__Reply]]'  #106 (line in Coconut source)
    else:  #106 (line in Coconut source)
        _coconut_union_variants = ('_Ok', '_Failed')  #106 (line in Coconut source)
_coconut.class_named(_coconut_py_str('_Reply'))(_coconut_union__Reply)  #106 (line in Coconut source)
class _Ok(_coconut_union__Reply, _coconut.typing.NamedTuple("_Ok", [("value", 'T.Any'), ("index", 'int'), ("state", '_St'), ("hints", '_Hints'), ("consumed", 'bool')]), _coconut.union_variant):  #107 (line in Coconut source)
    __slots__ = ()  #107 (line in Coconut source)
    _coconut_is_data = True  #107 (line in Coconut source)
    __match_args__ = ('value', 'index', 'state', 'hints', 'consumed')  #107 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #107 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #107 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #107 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #107 (line in Coconut source)
    def __eq__(self, other):  #107 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #107 (line in Coconut source)
    def __hash__(self):  #107 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #107 (line in Coconut source)
    if not TYPE_CHECKING:  #107 (line in Coconut source)
        value: T.Any  #107 (line in Coconut source)
        index: int  #107 (line in Coconut source)
        state: _St  #107 (line in Coconut source)
        hints: _Hints  #107 (line in Coconut source)
        consumed: bool  #107 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #107 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #107 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #107 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #107 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #107 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (value, index, state, hints, consumed,) = _coconut.data_field_getters(5)  #107 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #107 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('value', 'index', 'state', 'hints', 'consumed'))  #107 (line in Coconut source)
class _Failed(_coconut_union__Reply, _coconut.typing.NamedTuple("_Failed", [("err", 'ParseError'), ("index", 'int'), ("state", '_St'), ("consumed", 'bool')]), _coconut.union_variant):  #108 (line in Coconut source)
    __slots__ = ()  #108 (line in Coconut source)
    _coconut_is_data = True  #108 (line in Coconut source)
    __match_args__ = ('err', 'index', 'state', 'consumed')  #108 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #108 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #108 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #108 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #108 (line in Coconut source)
    def __eq__(self, other):  #108 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #108 (line in Coconut source)
    def __hash__(self):  #108 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #108 (line in Coconut source)
    if not TYPE_CHECKING:  #108 (line in Coconut source)
        err: ParseError  #108 (line in Coconut source)
        index: int  #108 (line in Coconut source)
        state: _St  #108 (line in Coconut source)
        consumed: bool  #108 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #108 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #108 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #108 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #108 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #108 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (err, index, state, consumed,) = _coconut.data_field_getters(4)  #108 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #108 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('err', 'index', 'state', 'consumed'))  #108 (line in Coconut source)


if TYPE_CHECKING:  #106 (line in Coconut source)
    _Reply = _Ok | _Failed  #106 (line in Coconut source)
else:  #106 (line in Coconut source)
    _coconut_union__Reply.__union_variants__ = (_Ok, _Failed)  #106 (line in Coconut source)
    _coconut_union__Reply.__union__ = _coconut_union__Reply  #106 (line in Coconut source)
    _Reply = _coconut_union__Reply  #106 (line in Coconut source)

_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #111 (line in Coconut source)
_coconut_typevar_B_0 = _coconut.typing.TypeVar("_coconut_typevar_B_0", infer_variance=True)  #142 (line in Coconut source)
_coconut_typevar_B_1 = _coconut.typing.TypeVar("_coconut_typevar_B_1", infer_variance=True)  #149 (line in Coconut source)
_coconut_typevar_B_2 = _coconut.typing.TypeVar("_coconut_typevar_B_2", infer_variance=True)  #152 (line in Coconut source)
if TYPE_CHECKING: _coconut_union_type_Parsec: 'Parsec[_coconut.typing.Any]'  #111 (line in Coconut source)
class _coconut_union_Parsec(_coconut.union_base, Monadic[_coconut_typevar_A_0], Liftable, _coconut.typing.Generic[_coconut_typevar_A_0]):  #111 (line in Coconut source)
    """
    data Parsec e s a
    -- a parser; a Functor, Applicative, Monad, MonadFail, and Alternative
    """  #115 (line in Coconut source)
    __slots__ = ()  #111 (line in Coconut source)
    if TYPE_CHECKING:  #111 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Type[_coconut_union_Parsec[_coconut.typing.Any]], ...]]'  #111 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_Parsec[_coconut.typing.Any]]]'  #111 (line in Coconut source)
    else:  #111 (line in Coconut source)
        _coconut_union_variants = ('_Prim', '_Pure', '_Lazy', '_Map', '_Bind', '_Alt', '_Many', '_Try', '_Label', '_LookAhead', '_NotFollowedBy', '_Recover', '_Observe', '_Watch')  #111 (line in Coconut source)

    @staticmethod  #133 (line in Coconut source)
    def __pure__(x: T.Any) -> Parsec:  #134 (line in Coconut source)
        return _Pure(x)  #134 (line in Coconut source)


    @staticmethod  #136 (line in Coconut source)
    @_coconut_tco  #137 (line in Coconut source)
    def __fail__(msg: str) -> Parsec:  #137 (line in Coconut source)
        return _coconut_tail_call_of(fancyFailure)({ErrorFail(msg)})  #137 (line in Coconut source)


    @staticmethod  #139 (line in Coconut source)
    def __empty__() -> Parsec:  #140 (line in Coconut source)
        return _zero  #140 (line in Coconut source)


    def __fmap__(self: _coconut.typing.Union[_Prim[_coconut_typevar_A_0], _Pure[_coconut_typevar_A_0], _Lazy[_coconut_typevar_A_0], _Map[_coconut_typevar_A_0], _Bind[_coconut_typevar_A_0], _Alt[_coconut_typevar_A_0], _Many[_coconut_typevar_A_0], _Try[_coconut_typevar_A_0], _Label[_coconut_typevar_A_0], _LookAhead[_coconut_typevar_A_0], _NotFollowedBy[_coconut_typevar_A_0], _Recover[_coconut_typevar_A_0], _Observe[_coconut_typevar_A_0], _Watch[_coconut_typevar_A_0]], func: _coconut.typing.Callable[[_coconut_typevar_A_0], _coconut_typevar_B_0]) -> Parsec[_coconut_typevar_B_0]:  # pyright: ignore[reportGeneralTypeIssues]  #142 (line in Coconut source)
        return _Map(self, func)  #143 (line in Coconut source)


    def __ap__(self: _coconut.typing.Union[_Prim[_coconut_typevar_A_0], _Pure[_coconut_typevar_A_0], _Lazy[_coconut_typevar_A_0], _Map[_coconut_typevar_A_0], _Bind[_coconut_typevar_A_0], _Alt[_coconut_typevar_A_0], _Many[_coconut_typevar_A_0], _Try[_coconut_typevar_A_0], _Label[_coconut_typevar_A_0], _LookAhead[_coconut_typevar_A_0], _NotFollowedBy[_coconut_typevar_A_0], _Recover[_coconut_typevar_A_0], _Observe[_coconut_typevar_A_0], _Watch[_coconut_typevar_A_0]], other: T.Any) -> Parsec:  # pyright: ignore[reportGeneralTypeIssues]  #145 (line in Coconut source)
        _coconut_where_p_0 = _parser(other)  #147 (line in Coconut source)

        return _Bind(self, lambda f: _coconut_where_p_0.__fmap__(f), (_coconut_where_p_0,))  #146 (line in Coconut source)


    def __bind__(self: _coconut.typing.Union[_Prim[_coconut_typevar_A_0], _Pure[_coconut_typevar_A_0], _Lazy[_coconut_typevar_A_0], _Map[_coconut_typevar_A_0], _Bind[_coconut_typevar_A_0], _Alt[_coconut_typevar_A_0], _Many[_coconut_typevar_A_0], _Try[_coconut_typevar_A_0], _Label[_coconut_typevar_A_0], _LookAhead[_coconut_typevar_A_0], _NotFollowedBy[_coconut_typevar_A_0], _Recover[_coconut_typevar_A_0], _Observe[_coconut_typevar_A_0], _Watch[_coconut_typevar_A_0]], func: _coconut.typing.Callable[[_coconut_typevar_A_0], Parsec[_coconut_typevar_B_1]]) -> Parsec[_coconut_typevar_B_1]:  # pyright: ignore[reportGeneralTypeIssues]  #149 (line in Coconut source)
        return _Bind(self, func)  #150 (line in Coconut source)


    @_coconut_tco  #152 (line in Coconut source)
    def __alt__(self: _coconut.typing.Union[_Prim[_coconut_typevar_A_0], _Pure[_coconut_typevar_A_0], _Lazy[_coconut_typevar_A_0], _Map[_coconut_typevar_A_0], _Bind[_coconut_typevar_A_0], _Alt[_coconut_typevar_A_0], _Many[_coconut_typevar_A_0], _Try[_coconut_typevar_A_0], _Label[_coconut_typevar_A_0], _LookAhead[_coconut_typevar_A_0], _NotFollowedBy[_coconut_typevar_A_0], _Recover[_coconut_typevar_A_0], _Observe[_coconut_typevar_A_0], _Watch[_coconut_typevar_A_0]], other: Parsec[_coconut_typevar_B_2]) -> Parsec[_coconut.typing.Union[_coconut_typevar_A_0, _coconut_typevar_B_2]]:  # pyright: ignore[reportGeneralTypeIssues]  #152 (line in Coconut source)
        _coconut_where_p_1 = _parser(other)  #154 (line in Coconut source)

        if (isinstance)(_coconut_where_p_1, Liftable):  #153 (line in Coconut source)
            return _Alt(self, T.cast(T.Any, _coconut_where_p_1))  #153 (line in Coconut source)
        return _coconut_tail_call_of(T.cast)(T.Any, _A.alt(self.generalize(), _coconut_where_p_1))  #153 (line in Coconut source)


    def __many__(self: _coconut.typing.Union[_Prim[_coconut_typevar_A_0], _Pure[_coconut_typevar_A_0], _Lazy[_coconut_typevar_A_0], _Map[_coconut_typevar_A_0], _Bind[_coconut_typevar_A_0], _Alt[_coconut_typevar_A_0], _Many[_coconut_typevar_A_0], _Try[_coconut_typevar_A_0], _Label[_coconut_typevar_A_0], _LookAhead[_coconut_typevar_A_0], _NotFollowedBy[_coconut_typevar_A_0], _Recover[_coconut_typevar_A_0], _Observe[_coconut_typevar_A_0], _Watch[_coconut_typevar_A_0]]) -> Parsec:  # pyright: ignore[reportGeneralTypeIssues]  #156 (line in Coconut source)
        return _Many(self)  #156 (line in Coconut source)


    @_coconut_tco  #158 (line in Coconut source)
    def __some__(self: _coconut.typing.Union[_Prim[_coconut_typevar_A_0], _Pure[_coconut_typevar_A_0], _Lazy[_coconut_typevar_A_0], _Map[_coconut_typevar_A_0], _Bind[_coconut_typevar_A_0], _Alt[_coconut_typevar_A_0], _Many[_coconut_typevar_A_0], _Try[_coconut_typevar_A_0], _Label[_coconut_typevar_A_0], _LookAhead[_coconut_typevar_A_0], _NotFollowedBy[_coconut_typevar_A_0], _Recover[_coconut_typevar_A_0], _Observe[_coconut_typevar_A_0], _Watch[_coconut_typevar_A_0]]) -> Parsec:  # pyright: ignore[reportGeneralTypeIssues]  #158 (line in Coconut source)
        return _coconut_tail_call_of(some)(self)  #158 (line in Coconut source)


    @_coconut_tco  #160 (line in Coconut source)
    def __within__(self: _coconut.typing.Union[_Prim[_coconut_typevar_A_0], _Pure[_coconut_typevar_A_0], _Lazy[_coconut_typevar_A_0], _Map[_coconut_typevar_A_0], _Bind[_coconut_typevar_A_0], _Alt[_coconut_typevar_A_0], _Many[_coconut_typevar_A_0], _Try[_coconut_typevar_A_0], _Label[_coconut_typevar_A_0], _LookAhead[_coconut_typevar_A_0], _NotFollowedBy[_coconut_typevar_A_0], _Recover[_coconut_typevar_A_0], _Observe[_coconut_typevar_A_0], _Watch[_coconut_typevar_A_0]], example: T.Any) -> T.Any:  # pyright: ignore[reportGeneralTypeIssues]  #160 (line in Coconut source)
        if _is_open((self, ())):  #161 (line in Coconut source)
            return _coconut_tail_call_of(_within)(self, example)  #161 (line in Coconut source)
        return _coconut_tail_call_of(lift_whole)(self, example)  #161 (line in Coconut source)


    def __repr__(self: _coconut.typing.Union[_Prim[_coconut_typevar_A_0], _Pure[_coconut_typevar_A_0], _Lazy[_coconut_typevar_A_0], _Map[_coconut_typevar_A_0], _Bind[_coconut_typevar_A_0], _Alt[_coconut_typevar_A_0], _Many[_coconut_typevar_A_0], _Try[_coconut_typevar_A_0], _Label[_coconut_typevar_A_0], _LookAhead[_coconut_typevar_A_0], _NotFollowedBy[_coconut_typevar_A_0], _Recover[_coconut_typevar_A_0], _Observe[_coconut_typevar_A_0], _Watch[_coconut_typevar_A_0]]) -> str:  # pyright: ignore[reportGeneralTypeIssues]  #163 (line in Coconut source)
        return "<Parsec>"  #163 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #111 (line in Coconut source)
_coconut.class_named(_coconut_py_str('Parsec'))(_coconut_union_Parsec)  #111 (line in Coconut source)
if TYPE_CHECKING:  #116 (line in Coconut source)
    class _coconut_data_fields__Prim(_coconut.typing.Tuple['_coconut.typing.Callable[[_St, int], _Reply]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_0]):  #116 (line in Coconut source)
        __match_args__ = ('run',)  #116 (line in Coconut source)
        def __new__(cls, run: '_coconut.typing.Callable[[_St, int], _Reply]') -> '_Prim[_coconut.typing.Any]':  #116 (line in Coconut source)
            raise _coconut.NotImplementedError()  #116 (line in Coconut source)
        @_coconut.property  #116 (line in Coconut source)
        def run(self) -> '_coconut.typing.Callable[[_St, int], _Reply]':  #116 (line in Coconut source)
            raise _coconut.NotImplementedError()  #116 (line in Coconut source)
else:  #116 (line in Coconut source)
    class _coconut_data_fields__Prim(_coconut.typing.NamedTuple("_Prim", [("run", '_coconut.typing.Callable[[_St, int], _Reply]')]), _coconut.typing.Generic[_coconut_typevar_A_0]):  #116 (line in Coconut source)
        __slots__ = ()  #116 (line in Coconut source)
class _Prim(_coconut_union_Parsec[_coconut_typevar_A_0], _coconut_data_fields__Prim[_coconut_typevar_A_0], _coconut.union_variant, Monadic[_coconut_typevar_A_0], Liftable):  #116 (line in Coconut source)
    __slots__ = ()  #116 (line in Coconut source)
    _coconut_is_data = True  #116 (line in Coconut source)
    __match_args__ = ('run',)  #116 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #116 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #116 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #116 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #116 (line in Coconut source)
    def __eq__(self, other):  #116 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #116 (line in Coconut source)
    def __hash__(self):  #116 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #116 (line in Coconut source)
    if not TYPE_CHECKING:  #116 (line in Coconut source)
        run: _coconut.typing.Callable[[_St, int], _Reply]  #116 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #116 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #116 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #116 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #116 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (run,) = _coconut.data_field_getters(1)  #116 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #116 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('run',))  #116 (line in Coconut source)
if TYPE_CHECKING:  #117 (line in Coconut source)
    class _coconut_data_fields__Pure(_coconut.typing.Tuple['T.Any'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_0]):  #117 (line in Coconut source)
        __match_args__ = ('x',)  #117 (line in Coconut source)
        def __new__(cls, x: 'T.Any') -> '_Pure[_coconut.typing.Any]':  #117 (line in Coconut source)
            raise _coconut.NotImplementedError()  #117 (line in Coconut source)
        @_coconut.property  #117 (line in Coconut source)
        def x(self) -> 'T.Any':  #117 (line in Coconut source)
            raise _coconut.NotImplementedError()  #117 (line in Coconut source)
else:  #117 (line in Coconut source)
    class _coconut_data_fields__Pure(_coconut.typing.NamedTuple("_Pure", [("x", 'T.Any')]), _coconut.typing.Generic[_coconut_typevar_A_0]):  #117 (line in Coconut source)
        __slots__ = ()  #117 (line in Coconut source)
class _Pure(_coconut_union_Parsec[_coconut_typevar_A_0], _coconut_data_fields__Pure[_coconut_typevar_A_0], _coconut.union_variant, Monadic[_coconut_typevar_A_0], Liftable):  #117 (line in Coconut source)
    __slots__ = ()  #117 (line in Coconut source)
    _coconut_is_data = True  #117 (line in Coconut source)
    __match_args__ = ('x',)  #117 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #117 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #117 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #117 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #117 (line in Coconut source)
    def __eq__(self, other):  #117 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #117 (line in Coconut source)
    def __hash__(self):  #117 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #117 (line in Coconut source)
    if not TYPE_CHECKING:  #117 (line in Coconut source)
        x: T.Any  #117 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #117 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #117 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #117 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #117 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (x,) = _coconut.data_field_getters(1)  #117 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #117 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('x',))  #117 (line in Coconut source)
if TYPE_CHECKING:  #118 (line in Coconut source)
    class _coconut_data_fields__Lazy(_coconut.typing.Tuple['_coconut.typing.Callable[[], T.Any]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_0]):  #118 (line in Coconut source)
        __match_args__ = ('thunk',)  #118 (line in Coconut source)
        def __new__(cls, thunk: '_coconut.typing.Callable[[], T.Any]') -> '_Lazy[_coconut.typing.Any]':  #118 (line in Coconut source)
            raise _coconut.NotImplementedError()  #118 (line in Coconut source)
        @_coconut.property  #118 (line in Coconut source)
        def thunk(self) -> '_coconut.typing.Callable[[], T.Any]':  #118 (line in Coconut source)
            raise _coconut.NotImplementedError()  #118 (line in Coconut source)
else:  #118 (line in Coconut source)
    class _coconut_data_fields__Lazy(_coconut.typing.NamedTuple("_Lazy", [("thunk", '_coconut.typing.Callable[[], T.Any]')]), _coconut.typing.Generic[_coconut_typevar_A_0]):  #118 (line in Coconut source)
        __slots__ = ()  #118 (line in Coconut source)
class _Lazy(_coconut_union_Parsec[_coconut_typevar_A_0], _coconut_data_fields__Lazy[_coconut_typevar_A_0], _coconut.union_variant, Monadic[_coconut_typevar_A_0], Liftable):  #118 (line in Coconut source)
    __slots__ = ()  #118 (line in Coconut source)
    _coconut_is_data = True  #118 (line in Coconut source)
    __match_args__ = ('thunk',)  #118 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #118 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #118 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #118 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #118 (line in Coconut source)
    def __eq__(self, other):  #118 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #118 (line in Coconut source)
    def __hash__(self):  #118 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #118 (line in Coconut source)
    if not TYPE_CHECKING:  #118 (line in Coconut source)
        thunk: _coconut.typing.Callable[[], T.Any]  #118 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #118 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #118 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #118 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #118 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (thunk,) = _coconut.data_field_getters(1)  #118 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #118 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('thunk',))  #118 (line in Coconut source)
if TYPE_CHECKING:  #119 (line in Coconut source)
    class _coconut_data_fields__Map(_coconut.typing.Tuple['Parsec', '_coconut.typing.Callable[[T.Any], T.Any]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_0]):  #119 (line in Coconut source)
        __match_args__ = ('mapped', 'func')  #119 (line in Coconut source)
        def __new__(cls, mapped: 'Parsec', func: '_coconut.typing.Callable[[T.Any], T.Any]') -> '_Map[_coconut.typing.Any]':  #119 (line in Coconut source)
            raise _coconut.NotImplementedError()  #119 (line in Coconut source)
        @_coconut.property  #119 (line in Coconut source)
        def mapped(self) -> 'Parsec':  #119 (line in Coconut source)
            raise _coconut.NotImplementedError()  #119 (line in Coconut source)
        @_coconut.property  #119 (line in Coconut source)
        def func(self) -> '_coconut.typing.Callable[[T.Any], T.Any]':  #119 (line in Coconut source)
            raise _coconut.NotImplementedError()  #119 (line in Coconut source)
else:  #119 (line in Coconut source)
    class _coconut_data_fields__Map(_coconut.typing.NamedTuple("_Map", [("mapped", 'Parsec'), ("func", '_coconut.typing.Callable[[T.Any], T.Any]')]), _coconut.typing.Generic[_coconut_typevar_A_0]):  #119 (line in Coconut source)
        __slots__ = ()  #119 (line in Coconut source)
class _Map(_coconut_union_Parsec[_coconut_typevar_A_0], _coconut_data_fields__Map[_coconut_typevar_A_0], _coconut.union_variant, Monadic[_coconut_typevar_A_0], Liftable):  #119 (line in Coconut source)
    __slots__ = ()  #119 (line in Coconut source)
    _coconut_is_data = True  #119 (line in Coconut source)
    __match_args__ = ('mapped', 'func')  #119 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #119 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #119 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #119 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #119 (line in Coconut source)
    def __eq__(self, other):  #119 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #119 (line in Coconut source)
    def __hash__(self):  #119 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #119 (line in Coconut source)
    if not TYPE_CHECKING:  #119 (line in Coconut source)
        mapped: Parsec  #119 (line in Coconut source)
        func: _coconut.typing.Callable[[T.Any], T.Any]  #119 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #119 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #119 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #119 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #119 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (mapped, func,) = _coconut.data_field_getters(2)  #119 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #119 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('mapped', 'func'))  #119 (line in Coconut source)
# (made_of is the parsers that func's results are made from, if that's known)
if TYPE_CHECKING:  #121 (line in Coconut source)
    class _coconut_data_fields__Bind(_coconut.typing.Tuple['Parsec', '_coconut.typing.Callable[[T.Any], T.Any]', '_coconut.typing.Optional[T.Tuple[T.Any, ...]]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_0]):  #121 (line in Coconut source)
        __match_args__ = ('p', 'func', 'made_of')  #121 (line in Coconut source)
        def __new__(cls, p: 'Parsec', func: '_coconut.typing.Callable[[T.Any], T.Any]', made_of: '_coconut.typing.Optional[T.Tuple[T.Any, ...]]') -> '_Bind[_coconut.typing.Any]':  #121 (line in Coconut source)
            raise _coconut.NotImplementedError()  #121 (line in Coconut source)
        @_coconut.property  #121 (line in Coconut source)
        def p(self) -> 'Parsec':  #121 (line in Coconut source)
            raise _coconut.NotImplementedError()  #121 (line in Coconut source)
        @_coconut.property  #121 (line in Coconut source)
        def func(self) -> '_coconut.typing.Callable[[T.Any], T.Any]':  #121 (line in Coconut source)
            raise _coconut.NotImplementedError()  #121 (line in Coconut source)
        @_coconut.property  #121 (line in Coconut source)
        def made_of(self) -> '_coconut.typing.Optional[T.Tuple[T.Any, ...]]':  #121 (line in Coconut source)
            raise _coconut.NotImplementedError()  #121 (line in Coconut source)
else:  #121 (line in Coconut source)
    class _coconut_data_fields__Bind(_coconut.typing.NamedTuple("_Bind", [("p", 'Parsec'), ("func", '_coconut.typing.Callable[[T.Any], T.Any]'), ("made_of", '_coconut.typing.Optional[T.Tuple[T.Any, ...]]')]), _coconut.typing.Generic[_coconut_typevar_A_0]):  #121 (line in Coconut source)
        __slots__ = ()  #121 (line in Coconut source)
class _Bind(_coconut_union_Parsec[_coconut_typevar_A_0], _coconut_data_fields__Bind[_coconut_typevar_A_0], _coconut.union_variant, Monadic[_coconut_typevar_A_0], Liftable):  #121 (line in Coconut source)
    __slots__ = ()  #121 (line in Coconut source)
    _coconut_is_data = True  #121 (line in Coconut source)
    __match_args__ = ('p', 'func', 'made_of')  #121 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #121 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #121 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #121 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #121 (line in Coconut source)
    def __eq__(self, other):  #121 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #121 (line in Coconut source)
    def __hash__(self):  #121 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #121 (line in Coconut source)
    if not TYPE_CHECKING:  #121 (line in Coconut source)
        p: Parsec  #121 (line in Coconut source)
        func: _coconut.typing.Callable[[T.Any], T.Any]  #121 (line in Coconut source)
        made_of: _coconut.typing.Optional[T.Tuple[T.Any, ...]]  #121 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #121 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #121 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #121 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #121 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (p, func, made_of,) = _coconut.data_field_getters(3)  #121 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #121 (line in Coconut source)
    def __new__(cls, p: Parsec, func: _coconut.typing.Callable[[T.Any], T.Any], made_of: _coconut.typing.Optional[T.Tuple[T.Any, ...]]=None) -> '_Bind[_coconut.typing.Any]':  #121 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (p, func, made_of))  #121 (line in Coconut source)
    if not TYPE_CHECKING:  #121 (line in Coconut source)
        _coconut_data_defaults = {2: __new__.__defaults__[0]}  #121 (line in Coconut source)
        _field_defaults = {"made_of": __new__.__defaults__[0]}  #121 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('p', 'func', 'made_of'))  #121 (line in Coconut source)
if TYPE_CHECKING:  #122 (line in Coconut source)
    class _coconut_data_fields__Alt(_coconut.typing.Tuple['Parsec', 'Parsec'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_0]):  #122 (line in Coconut source)
        __match_args__ = ('left', 'right')  #122 (line in Coconut source)
        def __new__(cls, left: 'Parsec', right: 'Parsec') -> '_Alt[_coconut.typing.Any]':  #122 (line in Coconut source)
            raise _coconut.NotImplementedError()  #122 (line in Coconut source)
        @_coconut.property  #122 (line in Coconut source)
        def left(self) -> 'Parsec':  #122 (line in Coconut source)
            raise _coconut.NotImplementedError()  #122 (line in Coconut source)
        @_coconut.property  #122 (line in Coconut source)
        def right(self) -> 'Parsec':  #122 (line in Coconut source)
            raise _coconut.NotImplementedError()  #122 (line in Coconut source)
else:  #122 (line in Coconut source)
    class _coconut_data_fields__Alt(_coconut.typing.NamedTuple("_Alt", [("left", 'Parsec'), ("right", 'Parsec')]), _coconut.typing.Generic[_coconut_typevar_A_0]):  #122 (line in Coconut source)
        __slots__ = ()  #122 (line in Coconut source)
class _Alt(_coconut_union_Parsec[_coconut_typevar_A_0], _coconut_data_fields__Alt[_coconut_typevar_A_0], _coconut.union_variant, Monadic[_coconut_typevar_A_0], Liftable):  #122 (line in Coconut source)
    __slots__ = ()  #122 (line in Coconut source)
    _coconut_is_data = True  #122 (line in Coconut source)
    __match_args__ = ('left', 'right')  #122 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #122 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #122 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #122 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #122 (line in Coconut source)
    def __eq__(self, other):  #122 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #122 (line in Coconut source)
    def __hash__(self):  #122 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #122 (line in Coconut source)
    if not TYPE_CHECKING:  #122 (line in Coconut source)
        left: Parsec  #122 (line in Coconut source)
        right: Parsec  #122 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #122 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #122 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #122 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #122 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (left, right,) = _coconut.data_field_getters(2)  #122 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #122 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('left', 'right'))  #122 (line in Coconut source)
if TYPE_CHECKING:  #123 (line in Coconut source)
    class _coconut_data_fields__Many(_coconut.typing.Tuple['Parsec'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_0]):  #123 (line in Coconut source)
        __match_args__ = ('repeated',)  #123 (line in Coconut source)
        def __new__(cls, repeated: 'Parsec') -> '_Many[_coconut.typing.Any]':  #123 (line in Coconut source)
            raise _coconut.NotImplementedError()  #123 (line in Coconut source)
        @_coconut.property  #123 (line in Coconut source)
        def repeated(self) -> 'Parsec':  #123 (line in Coconut source)
            raise _coconut.NotImplementedError()  #123 (line in Coconut source)
else:  #123 (line in Coconut source)
    class _coconut_data_fields__Many(_coconut.typing.NamedTuple("_Many", [("repeated", 'Parsec')]), _coconut.typing.Generic[_coconut_typevar_A_0]):  #123 (line in Coconut source)
        __slots__ = ()  #123 (line in Coconut source)
class _Many(_coconut_union_Parsec[_coconut_typevar_A_0], _coconut_data_fields__Many[_coconut_typevar_A_0], _coconut.union_variant, Monadic[_coconut_typevar_A_0], Liftable):  #123 (line in Coconut source)
    __slots__ = ()  #123 (line in Coconut source)
    _coconut_is_data = True  #123 (line in Coconut source)
    __match_args__ = ('repeated',)  #123 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #123 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #123 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #123 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #123 (line in Coconut source)
    def __eq__(self, other):  #123 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #123 (line in Coconut source)
    def __hash__(self):  #123 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #123 (line in Coconut source)
    if not TYPE_CHECKING:  #123 (line in Coconut source)
        repeated: Parsec  #123 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #123 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #123 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #123 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #123 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (repeated,) = _coconut.data_field_getters(1)  #123 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #123 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('repeated',))  #123 (line in Coconut source)
if TYPE_CHECKING:  #124 (line in Coconut source)
    class _coconut_data_fields__Try(_coconut.typing.Tuple['Parsec'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_0]):  #124 (line in Coconut source)
        __match_args__ = ('inner',)  #124 (line in Coconut source)
        def __new__(cls, inner: 'Parsec') -> '_Try[_coconut.typing.Any]':  #124 (line in Coconut source)
            raise _coconut.NotImplementedError()  #124 (line in Coconut source)
        @_coconut.property  #124 (line in Coconut source)
        def inner(self) -> 'Parsec':  #124 (line in Coconut source)
            raise _coconut.NotImplementedError()  #124 (line in Coconut source)
else:  #124 (line in Coconut source)
    class _coconut_data_fields__Try(_coconut.typing.NamedTuple("_Try", [("inner", 'Parsec')]), _coconut.typing.Generic[_coconut_typevar_A_0]):  #124 (line in Coconut source)
        __slots__ = ()  #124 (line in Coconut source)
class _Try(_coconut_union_Parsec[_coconut_typevar_A_0], _coconut_data_fields__Try[_coconut_typevar_A_0], _coconut.union_variant, Monadic[_coconut_typevar_A_0], Liftable):  #124 (line in Coconut source)
    __slots__ = ()  #124 (line in Coconut source)
    _coconut_is_data = True  #124 (line in Coconut source)
    __match_args__ = ('inner',)  #124 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #124 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #124 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #124 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #124 (line in Coconut source)
    def __eq__(self, other):  #124 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #124 (line in Coconut source)
    def __hash__(self):  #124 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #124 (line in Coconut source)
    if not TYPE_CHECKING:  #124 (line in Coconut source)
        inner: Parsec  #124 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #124 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #124 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #124 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #124 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (inner,) = _coconut.data_field_getters(1)  #124 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #124 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('inner',))  #124 (line in Coconut source)
if TYPE_CHECKING:  #125 (line in Coconut source)
    class _coconut_data_fields__Label(_coconut.typing.Tuple['Parsec', 'str'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_0]):  #125 (line in Coconut source)
        __match_args__ = ('labelled', 'name')  #125 (line in Coconut source)
        def __new__(cls, labelled: 'Parsec', name: 'str') -> '_Label[_coconut.typing.Any]':  #125 (line in Coconut source)
            raise _coconut.NotImplementedError()  #125 (line in Coconut source)
        @_coconut.property  #125 (line in Coconut source)
        def labelled(self) -> 'Parsec':  #125 (line in Coconut source)
            raise _coconut.NotImplementedError()  #125 (line in Coconut source)
        @_coconut.property  #125 (line in Coconut source)
        def name(self) -> 'str':  #125 (line in Coconut source)
            raise _coconut.NotImplementedError()  #125 (line in Coconut source)
else:  #125 (line in Coconut source)
    class _coconut_data_fields__Label(_coconut.typing.NamedTuple("_Label", [("labelled", 'Parsec'), ("name", 'str')]), _coconut.typing.Generic[_coconut_typevar_A_0]):  #125 (line in Coconut source)
        __slots__ = ()  #125 (line in Coconut source)
class _Label(_coconut_union_Parsec[_coconut_typevar_A_0], _coconut_data_fields__Label[_coconut_typevar_A_0], _coconut.union_variant, Monadic[_coconut_typevar_A_0], Liftable):  #125 (line in Coconut source)
    __slots__ = ()  #125 (line in Coconut source)
    _coconut_is_data = True  #125 (line in Coconut source)
    __match_args__ = ('labelled', 'name')  #125 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #125 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #125 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #125 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #125 (line in Coconut source)
    def __eq__(self, other):  #125 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #125 (line in Coconut source)
    def __hash__(self):  #125 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #125 (line in Coconut source)
    if not TYPE_CHECKING:  #125 (line in Coconut source)
        labelled: Parsec  #125 (line in Coconut source)
        name: str  #125 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #125 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #125 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #125 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #125 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (labelled, name,) = _coconut.data_field_getters(2)  #125 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #125 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('labelled', 'name'))  #125 (line in Coconut source)
if TYPE_CHECKING:  #126 (line in Coconut source)
    class _coconut_data_fields__LookAhead(_coconut.typing.Tuple['Parsec'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_0]):  #126 (line in Coconut source)
        __match_args__ = ('ahead',)  #126 (line in Coconut source)
        def __new__(cls, ahead: 'Parsec') -> '_LookAhead[_coconut.typing.Any]':  #126 (line in Coconut source)
            raise _coconut.NotImplementedError()  #126 (line in Coconut source)
        @_coconut.property  #126 (line in Coconut source)
        def ahead(self) -> 'Parsec':  #126 (line in Coconut source)
            raise _coconut.NotImplementedError()  #126 (line in Coconut source)
else:  #126 (line in Coconut source)
    class _coconut_data_fields__LookAhead(_coconut.typing.NamedTuple("_LookAhead", [("ahead", 'Parsec')]), _coconut.typing.Generic[_coconut_typevar_A_0]):  #126 (line in Coconut source)
        __slots__ = ()  #126 (line in Coconut source)
class _LookAhead(_coconut_union_Parsec[_coconut_typevar_A_0], _coconut_data_fields__LookAhead[_coconut_typevar_A_0], _coconut.union_variant, Monadic[_coconut_typevar_A_0], Liftable):  #126 (line in Coconut source)
    __slots__ = ()  #126 (line in Coconut source)
    _coconut_is_data = True  #126 (line in Coconut source)
    __match_args__ = ('ahead',)  #126 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #126 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #126 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #126 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #126 (line in Coconut source)
    def __eq__(self, other):  #126 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #126 (line in Coconut source)
    def __hash__(self):  #126 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #126 (line in Coconut source)
    if not TYPE_CHECKING:  #126 (line in Coconut source)
        ahead: Parsec  #126 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #126 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #126 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #126 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #126 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (ahead,) = _coconut.data_field_getters(1)  #126 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #126 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('ahead',))  #126 (line in Coconut source)
if TYPE_CHECKING:  #127 (line in Coconut source)
    class _coconut_data_fields__NotFollowedBy(_coconut.typing.Tuple['Parsec'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_0]):  #127 (line in Coconut source)
        __match_args__ = ('unwanted',)  #127 (line in Coconut source)
        def __new__(cls, unwanted: 'Parsec') -> '_NotFollowedBy[_coconut.typing.Any]':  #127 (line in Coconut source)
            raise _coconut.NotImplementedError()  #127 (line in Coconut source)
        @_coconut.property  #127 (line in Coconut source)
        def unwanted(self) -> 'Parsec':  #127 (line in Coconut source)
            raise _coconut.NotImplementedError()  #127 (line in Coconut source)
else:  #127 (line in Coconut source)
    class _coconut_data_fields__NotFollowedBy(_coconut.typing.NamedTuple("_NotFollowedBy", [("unwanted", 'Parsec')]), _coconut.typing.Generic[_coconut_typevar_A_0]):  #127 (line in Coconut source)
        __slots__ = ()  #127 (line in Coconut source)
class _NotFollowedBy(_coconut_union_Parsec[_coconut_typevar_A_0], _coconut_data_fields__NotFollowedBy[_coconut_typevar_A_0], _coconut.union_variant, Monadic[_coconut_typevar_A_0], Liftable):  #127 (line in Coconut source)
    __slots__ = ()  #127 (line in Coconut source)
    _coconut_is_data = True  #127 (line in Coconut source)
    __match_args__ = ('unwanted',)  #127 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #127 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #127 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #127 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #127 (line in Coconut source)
    def __eq__(self, other):  #127 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #127 (line in Coconut source)
    def __hash__(self):  #127 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #127 (line in Coconut source)
    if not TYPE_CHECKING:  #127 (line in Coconut source)
        unwanted: Parsec  #127 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #127 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #127 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #127 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #127 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (unwanted,) = _coconut.data_field_getters(1)  #127 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #127 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('unwanted',))  #127 (line in Coconut source)
if TYPE_CHECKING:  #128 (line in Coconut source)
    class _coconut_data_fields__Recover(_coconut.typing.Tuple['Parsec', '_coconut.typing.Callable[[ParseError], T.Any]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_0]):  #128 (line in Coconut source)
        __match_args__ = ('risky', 'handler')  #128 (line in Coconut source)
        def __new__(cls, risky: 'Parsec', handler: '_coconut.typing.Callable[[ParseError], T.Any]') -> '_Recover[_coconut.typing.Any]':  #128 (line in Coconut source)
            raise _coconut.NotImplementedError()  #128 (line in Coconut source)
        @_coconut.property  #128 (line in Coconut source)
        def risky(self) -> 'Parsec':  #128 (line in Coconut source)
            raise _coconut.NotImplementedError()  #128 (line in Coconut source)
        @_coconut.property  #128 (line in Coconut source)
        def handler(self) -> '_coconut.typing.Callable[[ParseError], T.Any]':  #128 (line in Coconut source)
            raise _coconut.NotImplementedError()  #128 (line in Coconut source)
else:  #128 (line in Coconut source)
    class _coconut_data_fields__Recover(_coconut.typing.NamedTuple("_Recover", [("risky", 'Parsec'), ("handler", '_coconut.typing.Callable[[ParseError], T.Any]')]), _coconut.typing.Generic[_coconut_typevar_A_0]):  #128 (line in Coconut source)
        __slots__ = ()  #128 (line in Coconut source)
class _Recover(_coconut_union_Parsec[_coconut_typevar_A_0], _coconut_data_fields__Recover[_coconut_typevar_A_0], _coconut.union_variant, Monadic[_coconut_typevar_A_0], Liftable):  #128 (line in Coconut source)
    __slots__ = ()  #128 (line in Coconut source)
    _coconut_is_data = True  #128 (line in Coconut source)
    __match_args__ = ('risky', 'handler')  #128 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #128 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #128 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #128 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #128 (line in Coconut source)
    def __eq__(self, other):  #128 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #128 (line in Coconut source)
    def __hash__(self):  #128 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #128 (line in Coconut source)
    if not TYPE_CHECKING:  #128 (line in Coconut source)
        risky: Parsec  #128 (line in Coconut source)
        handler: _coconut.typing.Callable[[ParseError], T.Any]  #128 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #128 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #128 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #128 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #128 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (risky, handler,) = _coconut.data_field_getters(2)  #128 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #128 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('risky', 'handler'))  #128 (line in Coconut source)
if TYPE_CHECKING:  #129 (line in Coconut source)
    class _coconut_data_fields__Observe(_coconut.typing.Tuple['Parsec'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_0]):  #129 (line in Coconut source)
        __match_args__ = ('observed',)  #129 (line in Coconut source)
        def __new__(cls, observed: 'Parsec') -> '_Observe[_coconut.typing.Any]':  #129 (line in Coconut source)
            raise _coconut.NotImplementedError()  #129 (line in Coconut source)
        @_coconut.property  #129 (line in Coconut source)
        def observed(self) -> 'Parsec':  #129 (line in Coconut source)
            raise _coconut.NotImplementedError()  #129 (line in Coconut source)
else:  #129 (line in Coconut source)
    class _coconut_data_fields__Observe(_coconut.typing.NamedTuple("_Observe", [("observed", 'Parsec')]), _coconut.typing.Generic[_coconut_typevar_A_0]):  #129 (line in Coconut source)
        __slots__ = ()  #129 (line in Coconut source)
class _Observe(_coconut_union_Parsec[_coconut_typevar_A_0], _coconut_data_fields__Observe[_coconut_typevar_A_0], _coconut.union_variant, Monadic[_coconut_typevar_A_0], Liftable):  #129 (line in Coconut source)
    __slots__ = ()  #129 (line in Coconut source)
    _coconut_is_data = True  #129 (line in Coconut source)
    __match_args__ = ('observed',)  #129 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #129 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #129 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #129 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #129 (line in Coconut source)
    def __eq__(self, other):  #129 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #129 (line in Coconut source)
    def __hash__(self):  #129 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #129 (line in Coconut source)
    if not TYPE_CHECKING:  #129 (line in Coconut source)
        observed: Parsec  #129 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #129 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #129 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #129 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #129 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (observed,) = _coconut.data_field_getters(1)  #129 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #129 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('observed',))  #129 (line in Coconut source)
if TYPE_CHECKING:  #130 (line in Coconut source)
    class _coconut_data_fields__Watch(_coconut.typing.Tuple['Parsec', '_coconut.typing.Callable[[_St, int, _Reply], T.Any]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_0]):  #130 (line in Coconut source)
        __match_args__ = ('watched', 'report')  #130 (line in Coconut source)
        def __new__(cls, watched: 'Parsec', report: '_coconut.typing.Callable[[_St, int, _Reply], T.Any]') -> '_Watch[_coconut.typing.Any]':  #130 (line in Coconut source)
            raise _coconut.NotImplementedError()  #130 (line in Coconut source)
        @_coconut.property  #130 (line in Coconut source)
        def watched(self) -> 'Parsec':  #130 (line in Coconut source)
            raise _coconut.NotImplementedError()  #130 (line in Coconut source)
        @_coconut.property  #130 (line in Coconut source)
        def report(self) -> '_coconut.typing.Callable[[_St, int, _Reply], T.Any]':  #130 (line in Coconut source)
            raise _coconut.NotImplementedError()  #130 (line in Coconut source)
else:  #130 (line in Coconut source)
    class _coconut_data_fields__Watch(_coconut.typing.NamedTuple("_Watch", [("watched", 'Parsec'), ("report", '_coconut.typing.Callable[[_St, int, _Reply], T.Any]')]), _coconut.typing.Generic[_coconut_typevar_A_0]):  #130 (line in Coconut source)
        __slots__ = ()  #130 (line in Coconut source)
class _Watch(_coconut_union_Parsec[_coconut_typevar_A_0], _coconut_data_fields__Watch[_coconut_typevar_A_0], _coconut.union_variant, Monadic[_coconut_typevar_A_0], Liftable):  #130 (line in Coconut source)
    __slots__ = ()  #130 (line in Coconut source)
    _coconut_is_data = True  #130 (line in Coconut source)
    __match_args__ = ('watched', 'report')  #130 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #130 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #130 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #130 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #130 (line in Coconut source)
    def __eq__(self, other):  #130 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #130 (line in Coconut source)
    def __hash__(self):  #130 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #130 (line in Coconut source)
    if not TYPE_CHECKING:  #130 (line in Coconut source)
        watched: Parsec  #130 (line in Coconut source)
        report: _coconut.typing.Callable[[_St, int, _Reply], T.Any]  #130 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #130 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #130 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #130 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #130 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (watched, report,) = _coconut.data_field_getters(2)  #130 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #130 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('watched', 'report'))  #130 (line in Coconut source)

if TYPE_CHECKING:  #111 (line in Coconut source)
    Parsec = _coconut.typing.Union[_Prim[_coconut_typevar_A_0], _Pure[_coconut_typevar_A_0], _Lazy[_coconut_typevar_A_0], _Map[_coconut_typevar_A_0], _Bind[_coconut_typevar_A_0], _Alt[_coconut_typevar_A_0], _Many[_coconut_typevar_A_0], _Try[_coconut_typevar_A_0], _Label[_coconut_typevar_A_0], _LookAhead[_coconut_typevar_A_0], _NotFollowedBy[_coconut_typevar_A_0], _Recover[_coconut_typevar_A_0], _Observe[_coconut_typevar_A_0], _Watch[_coconut_typevar_A_0]]  #111 (line in Coconut source)
else:  #111 (line in Coconut source)
    _coconut_union_Parsec.__union_variants__ = (_Prim, _Pure, _Lazy, _Map, _Bind, _Alt, _Many, _Try, _Label, _LookAhead, _NotFollowedBy, _Recover, _Observe, _Watch)  #111 (line in Coconut source)
    _coconut_union_Parsec.__union__ = _coconut_union_Parsec  #111 (line in Coconut source)
    Parsec = _coconut_union_Parsec  #111 (line in Coconut source)

def _failed(  #166 (line in Coconut source)
    st: _St,  #167 (line in Coconut source)
    idx: int,  #168 (line in Coconut source)
    unexpected: Maybe[ErrorItem],  #169 (line in Coconut source)
    expected: _Hints  #170 (line in Coconut source)
    ) -> _Failed:  #171 (line in Coconut source)
    return _Failed(TrivialError(idx + st.shift, unexpected, expected), idx, st, False)  #172 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_failed)  #166 (line in Coconut source)


_zero: Parsec[T.Any] = _Prim(lambda st, idx: _failed(st, idx, nothing, _no_hints))  #175 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #175 (line in Coconut source)


_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #178 (line in Coconut source)

def asParsec(p: Parsec[_coconut_typevar_A_1]) -> Parsec[_coconut_typevar_A_1]:  #178 (line in Coconut source)
    """
    asParsec :: Parsec e s a -> Parsec e s a
    -- resolves placeholders like pure(x) and empty to Parsec
    """  #182 (line in Coconut source)
    resolved = p if (isinstance)(p, Liftable) else (asTypeOf)(p, _zero)  #183 (line in Coconut source)
    if not (isinstance)(resolved, Liftable):  #184 (line in Coconut source)
        raise TypeError(  #185 (line in Coconut source)
            f"expected a Parsec, but got {resolved!r} (to parse with an action of a monad transformer over "  #186 (line in Coconut source)
            + "Parsec, first run it, such as with runStateT)")  #187 (line in Coconut source)
    return resolved  #189 (line in Coconut source)


# Using parsers in a transformer over them (see base/parsers.coco):


if not TYPE_CHECKING: _coconut_lazy_annotate_def(asParsec)  #178 (line in Coconut source)


@_coconut_tco  #195 (line in Coconut source)
def _parser(p: T.Any) -> T.Any:  #195 (line in Coconut source)
    """p, which might be an action of a transformer over Parsec, or a placeholder for one."""  #196 (line in Coconut source)
    if is_simple(p):  #197 (line in Coconut source)
        return _coconut_tail_call_of(asParsec)(p)  #197 (line in Coconut source)
    return p  #197 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_parser)  #195 (line in Coconut source)


@_coconut_tco  #200 (line in Coconut source)
def _is_open(nodes: T.Any) -> bool:  #200 (line in Coconut source)
    """Whether any of some parsers (in a linked list) might give an action of a transformer when it runs."""  #201 (line in Coconut source)
    while True:  #200 (line in Coconut source)
        _coconut_case_match_to_0 = nodes  #201 (line in Coconut source)
        _coconut_case_match_check_0 = False  # type: _coconut.bool  #203 (line in Coconut source)
        if TYPE_CHECKING:  #203 (line in Coconut source)
            _coconut_case_match_to_0_orig = _coconut_case_match_to_0  #203 (line in Coconut source)
        if ((_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.abc.Sequence))) and (_coconut.len(_coconut_case_match_to_0) == 0):  #203 (line in Coconut source)
            _coconut_case_match_check_0 = True  #203 (line in Coconut source)
        if _coconut_case_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list)) and _coconut.isinstance(_coconut_case_match_to_0, _coconut.str_like_types)):  #203 (line in Coconut source)
            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case ():\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #203 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #203 (line in Coconut source)
            return False  #204 (line in Coconut source)
        if _coconut_case_match_check_0 is False:  #205 (line in Coconut source)
            if not TYPE_CHECKING:  #205 (line in Coconut source)
                _coconut_case_fact_0 = _coconut.len(_coconut_case_match_to_0) if (_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.abc.Sequence)) else -1  #205 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_0 == 2:  #205 (line in Coconut source)
                if TYPE_CHECKING:  #205 (line in Coconut source)
                    _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #205 (line in Coconut source)
                    _coconut_match_set_name_rest = _coconut_sentinel  #205 (line in Coconut source)
                    _coconut_match_temp_0 = _coconut_sentinel  #205 (line in Coconut source)
                    rest = _coconut_sentinel  #205 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.abc.Sequence))) and (_coconut.len(_coconut_case_match_to_0) == 2):  #205 (line in Coconut source)
                    _coconut_match_temp_0 = _coconut_case_match_to_0[0]  #205 (line in Coconut source)
                    _coconut_match_set_name_rest = _coconut_case_match_to_0[1]  #205 (line in Coconut source)
                    _coconut_case_match_check_0 = True  #205 (line in Coconut source)
                if _coconut_case_match_check_0:  #205 (line in Coconut source)
                    _coconut_case_match_check_0 = False  #205 (line in Coconut source)
                    if not _coconut_case_match_check_0:  #205 (line in Coconut source)
                        if _coconut.isinstance(_coconut_match_temp_0, _Prim):  #205 (line in Coconut source)
                            _coconut_match_temp_1 = _coconut_match_data_fields(_coconut_match_temp_0, _Prim, '_Prim', 1)  #205 (line in Coconut source)
                            if _coconut_match_temp_1 is not None:  #205 (line in Coconut source)
                                _coconut_case_match_check_0 = True  #205 (line in Coconut source)

                    if not _coconut_case_match_check_0:  #205 (line in Coconut source)
                        _coconut_match_temp_2 = _coconut_match_temp_0  #205 (line in Coconut source)
                        if _coconut.isinstance(_coconut_match_temp_2, _Pure):  #205 (line in Coconut source)
                            _coconut_match_temp_3 = _coconut_match_data_fields(_coconut_match_temp_2, _Pure, '_Pure', 1)  #205 (line in Coconut source)
                            if _coconut_match_temp_3 is not None:  #205 (line in Coconut source)
                                _coconut_case_match_check_0 = True  #205 (line in Coconut source)


                if _coconut_case_match_check_0:  #205 (line in Coconut source)
                    rest = _coconut_match_set_name_rest  #205 (line in Coconut source)
                if _coconut_case_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list)) and _coconut.isinstance(_coconut_case_match_to_0, _coconut.str_like_types)):  #205 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case (_Prim(_) | _Pure(_), rest):\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #205 (line in Coconut source)
            if _coconut_case_match_check_0 is True:  #205 (line in Coconut source)
                try:  #206 (line in Coconut source)
                    _coconut_tre_check_0 = _is_open is _coconut_recursive_func_0  #206 (line in Coconut source)
                except _coconut.NameError:  #206 (line in Coconut source)
                    _coconut_tre_check_0 = False  #206 (line in Coconut source)
                if _coconut_tre_check_0:  #206 (line in Coconut source)
                    (nodes,) = (rest,)  #206 (line in Coconut source)
                    continue  #206 (line in Coconut source)
                else:  #206 (line in Coconut source)
                    return _coconut_tail_call_of(_is_open)(rest)  #206 (line in Coconut source)

        if _coconut_case_match_check_0 is False:  #207 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_0 == 2:  #207 (line in Coconut source)
                if TYPE_CHECKING:  #207 (line in Coconut source)
                    _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #207 (line in Coconut source)
                    _coconut_match_set_name_p = _coconut_sentinel  #207 (line in Coconut source)
                    _coconut_match_set_name_made_of = _coconut_sentinel  #207 (line in Coconut source)
                    _coconut_match_set_name_rest = _coconut_sentinel  #207 (line in Coconut source)
                    p = _coconut_sentinel  #207 (line in Coconut source)
                    made_of = _coconut_sentinel  #207 (line in Coconut source)
                    rest = _coconut_sentinel  #207 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.abc.Sequence))) and (_coconut.len(_coconut_case_match_to_0) == 2):  #207 (line in Coconut source)
                    _coconut_match_temp_4 = _coconut_case_match_to_0[0]  #207 (line in Coconut source)
                    _coconut_match_set_name_rest = _coconut_case_match_to_0[1]  #207 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_4, _Bind):  #207 (line in Coconut source)
                        _coconut_match_temp_5 = _coconut_match_data_fields(_coconut_match_temp_4, _Bind, '_Bind', 3)  #207 (line in Coconut source)
                        if _coconut_match_temp_5 is not None:  #207 (line in Coconut source)
                            _coconut_match_set_name_p = _coconut_match_temp_5[0]  #207 (line in Coconut source)
                            _coconut_match_set_name_made_of = _coconut_match_temp_5[2]  #207 (line in Coconut source)
                            _coconut_case_match_check_0 = True  #207 (line in Coconut source)
                if _coconut_case_match_check_0:  #207 (line in Coconut source)
                    p = _coconut_match_set_name_p  #207 (line in Coconut source)
                    made_of = _coconut_match_set_name_made_of  #207 (line in Coconut source)
                    rest = _coconut_match_set_name_rest  #207 (line in Coconut source)
                if _coconut_case_match_check_0 and not (made_of is not None):  #207 (line in Coconut source)
                    _coconut_case_match_check_0 = False  #207 (line in Coconut source)
                if _coconut_case_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list)) and _coconut.isinstance(_coconut_case_match_to_0, _coconut.str_like_types)):  #207 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case (_Bind(p, _, made_of), rest) if made_of is not None:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #207 (line in Coconut source)
            if _coconut_case_match_check_0 is True:  #207 (line in Coconut source)
                if TYPE_CHECKING:  #207 (line in Coconut source)
                    assert made_of is not None  #207 (line in Coconut source)
                return _coconut_tail_call_of(_is_open)((p, reduce(lambda acc, q: (q, acc), made_of, rest)))  #208 (line in Coconut source)
        if _coconut_case_match_check_0 is False:  #209 (line in Coconut source)
            if TYPE_CHECKING:  #209 (line in Coconut source)
                _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #209 (line in Coconut source)
                _coconut_match_set_name_left = _coconut_sentinel  #209 (line in Coconut source)
                _coconut_match_set_name_right = _coconut_sentinel  #209 (line in Coconut source)
                _coconut_match_set_name_rest = _coconut_sentinel  #209 (line in Coconut source)
                left = _coconut_sentinel  #209 (line in Coconut source)
                right = _coconut_sentinel  #209 (line in Coconut source)
                rest = _coconut_sentinel  #209 (line in Coconut source)
            if ((_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.abc.Sequence))) and (_coconut.len(_coconut_case_match_to_0) == 2):  #209 (line in Coconut source)
                _coconut_match_temp_6 = _coconut_case_match_to_0[0]  #209 (line in Coconut source)
                _coconut_match_set_name_rest = _coconut_case_match_to_0[1]  #209 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_6, _Alt):  #209 (line in Coconut source)
                    _coconut_match_temp_7 = _coconut_match_data_fields(_coconut_match_temp_6, _Alt, '_Alt', 2)  #209 (line in Coconut source)
                    if _coconut_match_temp_7 is not None:  #209 (line in Coconut source)
                        _coconut_match_set_name_left = _coconut_match_temp_7[0]  #209 (line in Coconut source)
                        _coconut_match_set_name_right = _coconut_match_temp_7[1]  #209 (line in Coconut source)
                        _coconut_case_match_check_0 = True  #209 (line in Coconut source)
            if _coconut_case_match_check_0:  #209 (line in Coconut source)
                left = _coconut_match_set_name_left  #209 (line in Coconut source)
                right = _coconut_match_set_name_right  #209 (line in Coconut source)
                rest = _coconut_match_set_name_rest  #209 (line in Coconut source)
            if _coconut_case_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list)) and _coconut.isinstance(_coconut_case_match_to_0, _coconut.str_like_types)):  #209 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case (_Alt(left, right), rest):\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #209 (line in Coconut source)
            if _coconut_case_match_check_0 is True:  #209 (line in Coconut source)
                return _coconut_tail_call_of(_is_open)((left, (right, rest)))  #210 (line in Coconut source)
        if _coconut_case_match_check_0 is False:  #211 (line in Coconut source)
            if not TYPE_CHECKING:  #211 (line in Coconut source)
                _coconut_case_fact_1 = _coconut.len(_coconut_case_match_to_0) if (_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.abc.Sequence)) else -1  #211 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_1 == 2:  #211 (line in Coconut source)
                if TYPE_CHECKING:  #211 (line in Coconut source)
                    _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #211 (line in Coconut source)
                    _coconut_match_set_name_p = _coconut_sentinel  #211 (line in Coconut source)
                    _coconut_match_set_name_rest = _coconut_sentinel  #211 (line in Coconut source)
                    p = _coconut_sentinel  #211 (line in Coconut source)
                    rest = _coconut_sentinel  #211 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.abc.Sequence))) and (_coconut.len(_coconut_case_match_to_0) == 2):  #211 (line in Coconut source)
                    _coconut_match_temp_8 = _coconut_case_match_to_0[0]  #211 (line in Coconut source)
                    _coconut_match_set_name_rest = _coconut_case_match_to_0[1]  #211 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_8, _Map):  #211 (line in Coconut source)
                        _coconut_match_temp_9 = _coconut_match_data_fields(_coconut_match_temp_8, _Map, '_Map', 2)  #211 (line in Coconut source)
                        if _coconut_match_temp_9 is not None:  #211 (line in Coconut source)
                            _coconut_match_set_name_p = _coconut_match_temp_9[0]  #211 (line in Coconut source)
                            _coconut_case_match_check_0 = True  #211 (line in Coconut source)
                if _coconut_case_match_check_0:  #211 (line in Coconut source)
                    p = _coconut_match_set_name_p  #211 (line in Coconut source)
                    rest = _coconut_match_set_name_rest  #211 (line in Coconut source)
                if _coconut_case_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list)) and _coconut.isinstance(_coconut_case_match_to_0, _coconut.str_like_types)):  #211 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case (_Map(p, _), rest):\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #211 (line in Coconut source)
            if _coconut_case_match_check_0 is True:  #211 (line in Coconut source)
                return _coconut_tail_call_of(_is_open)((p, rest))  #212 (line in Coconut source)
        if _coconut_case_match_check_0 is False:  #213 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_1 == 2:  #213 (line in Coconut source)
                if TYPE_CHECKING:  #213 (line in Coconut source)
                    _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #213 (line in Coconut source)
                    _coconut_match_set_name_rest = _coconut_sentinel  #213 (line in Coconut source)
                    _coconut_match_temp_10 = _coconut_sentinel  #213 (line in Coconut source)
                    _coconut_match_set_name_p = _coconut_sentinel  #213 (line in Coconut source)
                    rest = _coconut_sentinel  #213 (line in Coconut source)
                    p = _coconut_sentinel  #213 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.abc.Sequence))) and (_coconut.len(_coconut_case_match_to_0) == 2):  #213 (line in Coconut source)
                    _coconut_match_temp_10 = _coconut_case_match_to_0[0]  #213 (line in Coconut source)
                    _coconut_match_set_name_rest = _coconut_case_match_to_0[1]  #213 (line in Coconut source)
                    _coconut_case_match_check_0 = True  #213 (line in Coconut source)
                if _coconut_case_match_check_0:  #213 (line in Coconut source)
                    _coconut_case_match_check_0 = False  #213 (line in Coconut source)
                    if not _coconut_case_match_check_0:  #213 (line in Coconut source)
                        if _coconut.isinstance(_coconut_match_temp_10, _Many):  #213 (line in Coconut source)
                            _coconut_match_temp_11 = _coconut_match_data_fields(_coconut_match_temp_10, _Many, '_Many', 1)  #213 (line in Coconut source)
                            if _coconut_match_temp_11 is not None:  #213 (line in Coconut source)
                                _coconut_match_set_name_p = _coconut_match_temp_11[0]  #213 (line in Coconut source)
                                _coconut_case_match_check_0 = True  #213 (line in Coconut source)
                        if _coconut_case_match_check_0:  #213 (line in Coconut source)
                            p = _coconut_match_set_name_p  #213 (line in Coconut source)

                    if not _coconut_case_match_check_0:  #213 (line in Coconut source)
                        _coconut_match_temp_12 = _coconut_match_temp_10  #213 (line in Coconut source)
                        if _coconut.isinstance(_coconut_match_temp_12, _Try):  #213 (line in Coconut source)
                            _coconut_match_temp_13 = _coconut_match_data_fields(_coconut_match_temp_12, _Try, '_Try', 1)  #213 (line in Coconut source)
                            if _coconut_match_temp_13 is not None:  #213 (line in Coconut source)
                                _coconut_match_set_name_p = _coconut_match_temp_13[0]  #213 (line in Coconut source)
                                _coconut_case_match_check_0 = True  #213 (line in Coconut source)
                        if _coconut_case_match_check_0:  #213 (line in Coconut source)
                            p = _coconut_match_set_name_p  #213 (line in Coconut source)

                    if not _coconut_case_match_check_0:  #213 (line in Coconut source)
                        _coconut_match_temp_14 = _coconut_match_temp_10  #213 (line in Coconut source)
                        if _coconut.isinstance(_coconut_match_temp_14, _Label):  #213 (line in Coconut source)
                            _coconut_match_temp_15 = _coconut_match_data_fields(_coconut_match_temp_14, _Label, '_Label', 2)  #213 (line in Coconut source)
                            if _coconut_match_temp_15 is not None:  #213 (line in Coconut source)
                                _coconut_match_set_name_p = _coconut_match_temp_15[0]  #213 (line in Coconut source)
                                _coconut_case_match_check_0 = True  #213 (line in Coconut source)
                        if _coconut_case_match_check_0:  #213 (line in Coconut source)
                            p = _coconut_match_set_name_p  #213 (line in Coconut source)

                    if not _coconut_case_match_check_0:  #213 (line in Coconut source)
                        _coconut_match_temp_16 = _coconut_match_temp_10  #213 (line in Coconut source)
                        if _coconut.isinstance(_coconut_match_temp_16, _LookAhead):  #213 (line in Coconut source)
                            _coconut_match_temp_17 = _coconut_match_data_fields(_coconut_match_temp_16, _LookAhead, '_LookAhead', 1)  #213 (line in Coconut source)
                            if _coconut_match_temp_17 is not None:  #213 (line in Coconut source)
                                _coconut_match_set_name_p = _coconut_match_temp_17[0]  #213 (line in Coconut source)
                                _coconut_case_match_check_0 = True  #213 (line in Coconut source)
                        if _coconut_case_match_check_0:  #213 (line in Coconut source)
                            p = _coconut_match_set_name_p  #213 (line in Coconut source)

                    if not _coconut_case_match_check_0:  #213 (line in Coconut source)
                        _coconut_match_temp_18 = _coconut_match_temp_10  #213 (line in Coconut source)
                        if _coconut.isinstance(_coconut_match_temp_18, _NotFollowedBy):  #213 (line in Coconut source)
                            _coconut_match_temp_19 = _coconut_match_data_fields(_coconut_match_temp_18, _NotFollowedBy, '_NotFollowedBy', 1)  #213 (line in Coconut source)
                            if _coconut_match_temp_19 is not None:  #213 (line in Coconut source)
                                _coconut_match_set_name_p = _coconut_match_temp_19[0]  #213 (line in Coconut source)
                                _coconut_case_match_check_0 = True  #213 (line in Coconut source)
                        if _coconut_case_match_check_0:  #213 (line in Coconut source)
                            p = _coconut_match_set_name_p  #213 (line in Coconut source)

                    if not _coconut_case_match_check_0:  #213 (line in Coconut source)
                        _coconut_match_temp_20 = _coconut_match_temp_10  #213 (line in Coconut source)
                        if _coconut.isinstance(_coconut_match_temp_20, _Observe):  #213 (line in Coconut source)
                            _coconut_match_temp_21 = _coconut_match_data_fields(_coconut_match_temp_20, _Observe, '_Observe', 1)  #213 (line in Coconut source)
                            if _coconut_match_temp_21 is not None:  #213 (line in Coconut source)
                                _coconut_match_set_name_p = _coconut_match_temp_21[0]  #213 (line in Coconut source)
                                _coconut_case_match_check_0 = True  #213 (line in Coconut source)
                        if _coconut_case_match_check_0:  #213 (line in Coconut source)
                            p = _coconut_match_set_name_p  #213 (line in Coconut source)

                    if not _coconut_case_match_check_0:  #213 (line in Coconut source)
                        _coconut_match_temp_22 = _coconut_match_temp_10  #213 (line in Coconut source)
                        if _coconut.isinstance(_coconut_match_temp_22, _Watch):  #213 (line in Coconut source)
                            _coconut_match_temp_23 = _coconut_match_data_fields(_coconut_match_temp_22, _Watch, '_Watch', 2)  #213 (line in Coconut source)
                            if _coconut_match_temp_23 is not None:  #213 (line in Coconut source)
                                _coconut_match_set_name_p = _coconut_match_temp_23[0]  #213 (line in Coconut source)
                                _coconut_case_match_check_0 = True  #213 (line in Coconut source)
                        if _coconut_case_match_check_0:  #213 (line in Coconut source)
                            p = _coconut_match_set_name_p  #213 (line in Coconut source)


                if _coconut_case_match_check_0:  #213 (line in Coconut source)
                    rest = _coconut_match_set_name_rest  #213 (line in Coconut source)
                if _coconut_case_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list)) and _coconut.isinstance(_coconut_case_match_to_0, _coconut.str_like_types)):  #213 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case ((_Many(p) | _Try(p) | _Label(p, _) | _LookAhead(p) | _NotFollowedBy(p) | _Observe(p) | _Watch(p, _)), rest):\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #213 (line in Coconut source)
            if _coconut_case_match_check_0 is True:  #213 (line in Coconut source)
                return _coconut_tail_call_of(_is_open)((p, rest))  #214 (line in Coconut source)
        if _coconut_case_match_check_0 is False:  #215 (line in Coconut source)
            return True  #216 (line in Coconut source)
        return None  #200 (line in Coconut source)

_coconut_recursive_func_0 = _is_open  #200 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_is_open)  #200 (line in Coconut source)


@_coconut_tco  #219 (line in Coconut source)
def _within(node: Parsec, example: T.Any) -> T.Any:  #219 (line in Coconut source)
    """An open parser as an action of a transformer (that example is an action of)."""  #220 (line in Coconut source)
    inside = lambda p: (asTypeOf)(p, example)  #221 (line in Coconut source)
    _coconut_case_match_to_1 = node  #222 (line in Coconut source)
    _coconut_case_match_check_1 = False  # type: _coconut.bool  #223 (line in Coconut source)
    if TYPE_CHECKING:  #223 (line in Coconut source)
        _coconut_case_match_to_1_orig = _coconut_case_match_to_1  #223 (line in Coconut source)
        _coconut_match_set_name_p = _coconut_sentinel  #223 (line in Coconut source)
        _coconut_match_set_name_func = _coconut_sentinel  #223 (line in Coconut source)
        p = _coconut_sentinel  #223 (line in Coconut source)
        func = _coconut_sentinel  #223 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_1, _Bind):  #223 (line in Coconut source)
        _coconut_match_temp_24 = _coconut_match_data_fields(_coconut_case_match_to_1, _Bind, '_Bind', 3)  #223 (line in Coconut source)
        if _coconut_match_temp_24 is not None:  #223 (line in Coconut source)
            _coconut_match_set_name_p = _coconut_match_temp_24[0]  #223 (line in Coconut source)
            _coconut_match_set_name_func = _coconut_match_temp_24[1]  #223 (line in Coconut source)
            _coconut_case_match_check_1 = True  #223 (line in Coconut source)
    if _coconut_case_match_check_1:  #223 (line in Coconut source)
        p = _coconut_match_set_name_p  #223 (line in Coconut source)
        func = _coconut_match_set_name_func  #223 (line in Coconut source)
    if _coconut_case_match_check_1 is True:  #223 (line in Coconut source)
        return _coconut_tail_call_of((bind))(inside(p), func)  #223 (line in Coconut source)
    if _coconut_case_match_check_1 is False:  #224 (line in Coconut source)
        if TYPE_CHECKING:  #224 (line in Coconut source)
            _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #224 (line in Coconut source)
            _coconut_match_set_name_p = _coconut_sentinel  #224 (line in Coconut source)
            _coconut_match_set_name_func = _coconut_sentinel  #224 (line in Coconut source)
            p = _coconut_sentinel  #224 (line in Coconut source)
            func = _coconut_sentinel  #224 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_1, _Map):  #224 (line in Coconut source)
            _coconut_match_temp_25 = _coconut_match_data_fields(_coconut_case_match_to_1, _Map, '_Map', 2)  #224 (line in Coconut source)
            if _coconut_match_temp_25 is not None:  #224 (line in Coconut source)
                _coconut_match_set_name_p = _coconut_match_temp_25[0]  #224 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_match_temp_25[1]  #224 (line in Coconut source)
                _coconut_case_match_check_1 = True  #224 (line in Coconut source)
        if _coconut_case_match_check_1:  #224 (line in Coconut source)
            p = _coconut_match_set_name_p  #224 (line in Coconut source)
            func = _coconut_match_set_name_func  #224 (line in Coconut source)
        if _coconut_case_match_check_1 is True:  #224 (line in Coconut source)
            return _coconut_tail_call_of((fmap))(func, inside(p))  #224 (line in Coconut source)
    if _coconut_case_match_check_1 is False:  #225 (line in Coconut source)
        if TYPE_CHECKING:  #225 (line in Coconut source)
            _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #225 (line in Coconut source)
            _coconut_match_set_name_left = _coconut_sentinel  #225 (line in Coconut source)
            _coconut_match_set_name_right = _coconut_sentinel  #225 (line in Coconut source)
            left = _coconut_sentinel  #225 (line in Coconut source)
            right = _coconut_sentinel  #225 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_1, _Alt):  #225 (line in Coconut source)
            _coconut_match_temp_26 = _coconut_match_data_fields(_coconut_case_match_to_1, _Alt, '_Alt', 2)  #225 (line in Coconut source)
            if _coconut_match_temp_26 is not None:  #225 (line in Coconut source)
                _coconut_match_set_name_left = _coconut_match_temp_26[0]  #225 (line in Coconut source)
                _coconut_match_set_name_right = _coconut_match_temp_26[1]  #225 (line in Coconut source)
                _coconut_case_match_check_1 = True  #225 (line in Coconut source)
        if _coconut_case_match_check_1:  #225 (line in Coconut source)
            left = _coconut_match_set_name_left  #225 (line in Coconut source)
            right = _coconut_match_set_name_right  #225 (line in Coconut source)
        if _coconut_case_match_check_1 is True:  #225 (line in Coconut source)
            return _coconut_tail_call_of((_A.alt))(inside(left), inside(right))  #225 (line in Coconut source)
    if _coconut_case_match_check_1 is False:  #226 (line in Coconut source)
        if TYPE_CHECKING:  #226 (line in Coconut source)
            _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #226 (line in Coconut source)
            _coconut_match_set_name_thunk = _coconut_sentinel  #226 (line in Coconut source)
            thunk = _coconut_sentinel  #226 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_1, _Lazy):  #226 (line in Coconut source)
            _coconut_match_temp_27 = _coconut_match_data_fields(_coconut_case_match_to_1, _Lazy, '_Lazy', 1)  #226 (line in Coconut source)
            if _coconut_match_temp_27 is not None:  #226 (line in Coconut source)
                _coconut_match_set_name_thunk = _coconut_match_temp_27[0]  #226 (line in Coconut source)
                _coconut_case_match_check_1 = True  #226 (line in Coconut source)
        if _coconut_case_match_check_1:  #226 (line in Coconut source)
            thunk = _coconut_match_set_name_thunk  #226 (line in Coconut source)
        if _coconut_case_match_check_1 is True:  #226 (line in Coconut source)
            return _coconut_tail_call_of(inside)(control(lambda run: _Lazy(lambda: run(thunk()))))  #226 (line in Coconut source)
    if _coconut_case_match_check_1 is False:  #227 (line in Coconut source)
        if TYPE_CHECKING:  #227 (line in Coconut source)
            _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #227 (line in Coconut source)
            _coconut_match_set_name_p = _coconut_sentinel  #227 (line in Coconut source)
            p = _coconut_sentinel  #227 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_1, _Many):  #227 (line in Coconut source)
            _coconut_match_temp_28 = _coconut_match_data_fields(_coconut_case_match_to_1, _Many, '_Many', 1)  #227 (line in Coconut source)
            if _coconut_match_temp_28 is not None:  #227 (line in Coconut source)
                _coconut_match_set_name_p = _coconut_match_temp_28[0]  #227 (line in Coconut source)
                _coconut_case_match_check_1 = True  #227 (line in Coconut source)
        if _coconut_case_match_check_1:  #227 (line in Coconut source)
            p = _coconut_match_set_name_p  #227 (line in Coconut source)
        if _coconut_case_match_check_1 is True:  #227 (line in Coconut source)
            return _coconut_tail_call_of(_A.many)(inside(p))  #227 (line in Coconut source)
    if _coconut_case_match_check_1 is False:  #228 (line in Coconut source)
        if TYPE_CHECKING:  #228 (line in Coconut source)
            _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #228 (line in Coconut source)
            _coconut_match_set_name_p = _coconut_sentinel  #228 (line in Coconut source)
            p = _coconut_sentinel  #228 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_1, _Try):  #228 (line in Coconut source)
            _coconut_match_temp_29 = _coconut_match_data_fields(_coconut_case_match_to_1, _Try, '_Try', 1)  #228 (line in Coconut source)
            if _coconut_match_temp_29 is not None:  #228 (line in Coconut source)
                _coconut_match_set_name_p = _coconut_match_temp_29[0]  #228 (line in Coconut source)
                _coconut_case_match_check_1 = True  #228 (line in Coconut source)
        if _coconut_case_match_check_1:  #228 (line in Coconut source)
            p = _coconut_match_set_name_p  #228 (line in Coconut source)
        if _coconut_case_match_check_1 is True:  #228 (line in Coconut source)
            return _coconut_tail_call_of(try_)(inside(p))  #228 (line in Coconut source)
    if _coconut_case_match_check_1 is False:  #229 (line in Coconut source)
        if TYPE_CHECKING:  #229 (line in Coconut source)
            _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #229 (line in Coconut source)
            _coconut_match_set_name_p = _coconut_sentinel  #229 (line in Coconut source)
            _coconut_match_set_name_name = _coconut_sentinel  #229 (line in Coconut source)
            p = _coconut_sentinel  #229 (line in Coconut source)
            name = _coconut_sentinel  #229 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_1, _Label):  #229 (line in Coconut source)
            _coconut_match_temp_30 = _coconut_match_data_fields(_coconut_case_match_to_1, _Label, '_Label', 2)  #229 (line in Coconut source)
            if _coconut_match_temp_30 is not None:  #229 (line in Coconut source)
                _coconut_match_set_name_p = _coconut_match_temp_30[0]  #229 (line in Coconut source)
                _coconut_match_set_name_name = _coconut_match_temp_30[1]  #229 (line in Coconut source)
                _coconut_case_match_check_1 = True  #229 (line in Coconut source)
        if _coconut_case_match_check_1:  #229 (line in Coconut source)
            p = _coconut_match_set_name_p  #229 (line in Coconut source)
            name = _coconut_match_set_name_name  #229 (line in Coconut source)
        if _coconut_case_match_check_1 is True:  #229 (line in Coconut source)
            return _coconut_tail_call_of(label)(name, inside(p))  #229 (line in Coconut source)
    if _coconut_case_match_check_1 is False:  #230 (line in Coconut source)
        if TYPE_CHECKING:  #230 (line in Coconut source)
            _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #230 (line in Coconut source)
            _coconut_match_set_name_p = _coconut_sentinel  #230 (line in Coconut source)
            p = _coconut_sentinel  #230 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_1, _LookAhead):  #230 (line in Coconut source)
            _coconut_match_temp_31 = _coconut_match_data_fields(_coconut_case_match_to_1, _LookAhead, '_LookAhead', 1)  #230 (line in Coconut source)
            if _coconut_match_temp_31 is not None:  #230 (line in Coconut source)
                _coconut_match_set_name_p = _coconut_match_temp_31[0]  #230 (line in Coconut source)
                _coconut_case_match_check_1 = True  #230 (line in Coconut source)
        if _coconut_case_match_check_1:  #230 (line in Coconut source)
            p = _coconut_match_set_name_p  #230 (line in Coconut source)
        if _coconut_case_match_check_1 is True:  #230 (line in Coconut source)
            return _coconut_tail_call_of(lookAhead)(inside(p))  #230 (line in Coconut source)
    if _coconut_case_match_check_1 is False:  #231 (line in Coconut source)
        if TYPE_CHECKING:  #231 (line in Coconut source)
            _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #231 (line in Coconut source)
            _coconut_match_set_name_p = _coconut_sentinel  #231 (line in Coconut source)
            p = _coconut_sentinel  #231 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_1, _NotFollowedBy):  #231 (line in Coconut source)
            _coconut_match_temp_32 = _coconut_match_data_fields(_coconut_case_match_to_1, _NotFollowedBy, '_NotFollowedBy', 1)  #231 (line in Coconut source)
            if _coconut_match_temp_32 is not None:  #231 (line in Coconut source)
                _coconut_match_set_name_p = _coconut_match_temp_32[0]  #231 (line in Coconut source)
                _coconut_case_match_check_1 = True  #231 (line in Coconut source)
        if _coconut_case_match_check_1:  #231 (line in Coconut source)
            p = _coconut_match_set_name_p  #231 (line in Coconut source)
        if _coconut_case_match_check_1 is True:  #231 (line in Coconut source)
            return _coconut_tail_call_of(notFollowedBy)(inside(p))  #231 (line in Coconut source)
    if _coconut_case_match_check_1 is False:  #232 (line in Coconut source)
        if TYPE_CHECKING:  #232 (line in Coconut source)
            _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #232 (line in Coconut source)
            _coconut_match_set_name_p = _coconut_sentinel  #232 (line in Coconut source)
            _coconut_match_set_name_handler = _coconut_sentinel  #232 (line in Coconut source)
            p = _coconut_sentinel  #232 (line in Coconut source)
            handler = _coconut_sentinel  #232 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_1, _Recover):  #232 (line in Coconut source)
            _coconut_match_temp_33 = _coconut_match_data_fields(_coconut_case_match_to_1, _Recover, '_Recover', 2)  #232 (line in Coconut source)
            if _coconut_match_temp_33 is not None:  #232 (line in Coconut source)
                _coconut_match_set_name_p = _coconut_match_temp_33[0]  #232 (line in Coconut source)
                _coconut_match_set_name_handler = _coconut_match_temp_33[1]  #232 (line in Coconut source)
                _coconut_case_match_check_1 = True  #232 (line in Coconut source)
        if _coconut_case_match_check_1:  #232 (line in Coconut source)
            p = _coconut_match_set_name_p  #232 (line in Coconut source)
            handler = _coconut_match_set_name_handler  #232 (line in Coconut source)
        if _coconut_case_match_check_1 is True:  #232 (line in Coconut source)
            return _coconut_tail_call_of(withRecovery)(handler, inside(p))  #232 (line in Coconut source)
    if _coconut_case_match_check_1 is False:  #233 (line in Coconut source)
        if TYPE_CHECKING:  #233 (line in Coconut source)
            _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #233 (line in Coconut source)
            _coconut_match_set_name_p = _coconut_sentinel  #233 (line in Coconut source)
            p = _coconut_sentinel  #233 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_1, _Observe):  #233 (line in Coconut source)
            _coconut_match_temp_34 = _coconut_match_data_fields(_coconut_case_match_to_1, _Observe, '_Observe', 1)  #233 (line in Coconut source)
            if _coconut_match_temp_34 is not None:  #233 (line in Coconut source)
                _coconut_match_set_name_p = _coconut_match_temp_34[0]  #233 (line in Coconut source)
                _coconut_case_match_check_1 = True  #233 (line in Coconut source)
        if _coconut_case_match_check_1:  #233 (line in Coconut source)
            p = _coconut_match_set_name_p  #233 (line in Coconut source)
        if _coconut_case_match_check_1 is True:  #233 (line in Coconut source)
            return _coconut_tail_call_of(observing)(inside(p))  #233 (line in Coconut source)
    if _coconut_case_match_check_1 is False:  #234 (line in Coconut source)
        if TYPE_CHECKING:  #234 (line in Coconut source)
            _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #234 (line in Coconut source)
            _coconut_match_set_name_p = _coconut_sentinel  #234 (line in Coconut source)
            _coconut_match_set_name_report = _coconut_sentinel  #234 (line in Coconut source)
            p = _coconut_sentinel  #234 (line in Coconut source)
            report = _coconut_sentinel  #234 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_1, _Watch):  #234 (line in Coconut source)
            _coconut_match_temp_35 = _coconut_match_data_fields(_coconut_case_match_to_1, _Watch, '_Watch', 2)  #234 (line in Coconut source)
            if _coconut_match_temp_35 is not None:  #234 (line in Coconut source)
                _coconut_match_set_name_p = _coconut_match_temp_35[0]  #234 (line in Coconut source)
                _coconut_match_set_name_report = _coconut_match_temp_35[1]  #234 (line in Coconut source)
                _coconut_case_match_check_1 = True  #234 (line in Coconut source)
        if _coconut_case_match_check_1:  #234 (line in Coconut source)
            p = _coconut_match_set_name_p  #234 (line in Coconut source)
            report = _coconut_match_set_name_report  #234 (line in Coconut source)
        if _coconut_case_match_check_1 is True:  #234 (line in Coconut source)
            return _coconut_tail_call_of(_watch)(report, inside(p))  #234 (line in Coconut source)
    if TYPE_CHECKING:  #235 (line in Coconut source)
        try: assert not _coconut.isinstance(node, (_Bind, _Map, _Alt, _Lazy, _Many, _Try, _Label, _LookAhead, _NotFollowedBy, _Recover, _Observe, _Watch))  #235 (line in Coconut source)
        finally: pass  #235 (line in Coconut source)
    return _coconut_tail_call_of(lift_whole)(node, example)  #235 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_within)  #219 (line in Coconut source)


@_coconut_tco  #238 (line in Coconut source)
def _watch(report: T.Any, p: T.Any) -> T.Any:  #238 (line in Coconut source)
    return _coconut_tail_call_of(over_stack)(  #238 (line in Coconut source)
        "dbg", lambda q: _Watch(asParsec(q), report), p)  #239 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_watch)  #238 (line in Coconut source)


@_coconut_tco  #243 (line in Coconut source)
def _made_of(parsers: _coconut.typing.Iterable[T.Any], p: T.Any) -> T.Any:  #243 (line in Coconut source)
    """p, whose binds only have these parsers in them, which makes it quicker to use in a transformer."""  #244 (line in Coconut source)
    if (isinstance)(p, _Bind):  #245 (line in Coconut source)
        return _coconut_tail_call_of(p._replace)(made_of=tuple(map(_parser, parsers)))  #245 (line in Coconut source)
    return p  #245 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_made_of)  #243 (line in Coconut source)


if TYPE_CHECKING:  #248 (line in Coconut source)
    _coconut_typevar_A_2 = _coconut.typing.TypeVar("_coconut_typevar_A_2", infer_variance=True)  #248 (line in Coconut source)
    _coconut_typevar_M_0 = _coconut.typing.TypeVar("_coconut_typevar_M_0", infer_variance=True)  #248 (line in Coconut source)
    @_coconut.typing.overload  #248 (line in Coconut source)
    def lazy(thunk: _coconut.typing.Callable[[], Parsec[_coconut_typevar_A_2]]) -> Parsec[_coconut_typevar_A_2]:  #248 (line in Coconut source)
        """
    lazy :: (() -> Parsec e s a) -> Parsec e s a
    -- the parser thunk() returns, built only when it runs (for recursive
    --  grammars, since Python evaluates p <|> q eagerly); that's each time
    --  it runs, so it's faster to define the parts that aren't recursive
    --  outside of it
    """  #248 (line in Coconut source)

        return _Lazy(thunk)  # type: ignore  #258 (line in Coconut source)


# The interpreter, which works as Text.Parsec's does: _parse runs a node,
# pushing a frame for each combinator that it goes into, and _succeed and
# _fail pop them, each frame turning its parser's reply into its own. They
# call each other in tail position, so Coconut's TCO makes them a loop. The
# most common nodes and frames come first, since a match tries them in order.


    @_coconut.typing.overload  #248 (line in Coconut source)
    def lazy(thunk: _coconut.typing.Callable[[], _coconut_typevar_M_0]) -> _coconut_typevar_M_0:  #248 (line in Coconut source)
        """
    lazy :: (() -> Parsec e s a) -> Parsec e s a
    -- the parser thunk() returns, built only when it runs (for recursive
    --  grammars, since Python evaluates p <|> q eagerly); that's each time
    --  it runs, so it's faster to define the parts that aren't recursive
    --  outside of it
    """  #248 (line in Coconut source)

        return _Lazy(thunk)  # type: ignore  #258 (line in Coconut source)









    def lazy(*_coconut_args: _coconut.typing.Any, **_coconut_kwargs: _coconut.typing.Any):  #248 (line in Coconut source)
        """
    lazy :: (() -> Parsec e s a) -> Parsec e s a
    -- the parser thunk() returns, built only when it runs (for recursive
    --  grammars, since Python evaluates p <|> q eagerly); that's each time
    --  it runs, so it's faster to define the parts that aren't recursive
    --  outside of it
    """  #248 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #248 (line in Coconut source)
else:  #248 (line in Coconut source)
    @_coconut_match_params('0 thunk')  #248 (line in Coconut source)
    def lazy(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #248 (line in Coconut source)
        """
    lazy :: (() -> Parsec e s a) -> Parsec e s a
    -- the parser thunk() returns, built only when it runs (for recursive
    --  grammars, since Python evaluates p <|> q eagerly); that's each time
    --  it runs, so it's faster to define the parts that aren't recursive
    --  outside of it
    """  #248 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #248 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #248 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #248 (line in Coconut source)
        if not _coconut_match_check_0:  # type: ignore  #258 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("thunk" in _coconut_match_kwargs)):  # type: ignore  #258 (line in Coconut source)
                _coconut_match_temp_36 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("thunk")  # type: ignore  #258 (line in Coconut source)
                _coconut_match_set_name_thunk = _coconut_match_temp_36  # type: ignore  #258 (line in Coconut source)
                if not _coconut_match_kwargs:  # type: ignore  #258 (line in Coconut source)
                    _coconut_match_check_0 = True  # type: ignore  #258 (line in Coconut source)
            if _coconut_match_check_0:  # type: ignore  #258 (line in Coconut source)
                thunk = _coconut_match_set_name_thunk  # type: ignore  #258 (line in Coconut source)

                return _Lazy(thunk)  # type: ignore  #258 (line in Coconut source)










        if _coconut_match_check_0 is False:  #248 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def lazy[A, M]:', _coconut_match_args, _coconut_match_kwargs)  #248 (line in Coconut source)




class _coconut_union__Frame(_coconut.union_base):  #268 (line in Coconut source)
    __slots__ = ()  #268 (line in Coconut source)
    if TYPE_CHECKING:  #268 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[_BindK], _coconut.typing.Type[_MapK], _coconut.typing.Type[_ThenK], _coconut.typing.Type[_AltK], _coconut.typing.Type[_OrElseK], _coconut.typing.Type[_ManyK], _coconut.typing.Type[_TryK], _coconut.typing.Type[_LabelK], _coconut.typing.Type[_LookAheadK], _coconut.typing.Type[_NotFollowedByK], _coconut.typing.Type[_RecoverK], _coconut.typing.Type[_RecoveringK], _coconut.typing.Type[_ObserveK], _coconut.typing.Type[_WatchK]], ...]]'  #268 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union__Frame]]'  #268 (line in Coconut source)
    else:  #268 (line in Coconut source)
        _coconut_union_variants = ('_BindK', '_MapK', '_ThenK', '_AltK', '_OrElseK', '_ManyK', '_TryK', '_LabelK', '_LookAheadK', '_NotFollowedByK', '_RecoverK', '_RecoveringK', '_ObserveK', '_WatchK')  #268 (line in Coconut source)
_coconut.class_named(_coconut_py_str('_Frame'))(_coconut_union__Frame)  #268 (line in Coconut source)
class _BindK(_coconut_union__Frame, _coconut.typing.NamedTuple("_BindK", [("func", '_coconut.typing.Callable[[T.Any], T.Any]')]), _coconut.union_variant):  #269 (line in Coconut source)
    __slots__ = ()  #269 (line in Coconut source)
    _coconut_is_data = True  #269 (line in Coconut source)
    __match_args__ = ('func',)  #269 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #269 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #269 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #269 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #269 (line in Coconut source)
    def __eq__(self, other):  #269 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #269 (line in Coconut source)
    def __hash__(self):  #269 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #269 (line in Coconut source)
    if not TYPE_CHECKING:  #269 (line in Coconut source)
        func: _coconut.typing.Callable[[T.Any], T.Any]  #269 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #269 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #269 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #269 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #269 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #269 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (func,) = _coconut.data_field_getters(1)  #269 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #269 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('func',))  #269 (line in Coconut source)
class _MapK(_coconut_union__Frame, _coconut.typing.NamedTuple("_MapK", [("func", '_coconut.typing.Callable[[T.Any], T.Any]')]), _coconut.union_variant):  #270 (line in Coconut source)
    __slots__ = ()  #270 (line in Coconut source)
    _coconut_is_data = True  #270 (line in Coconut source)
    __match_args__ = ('func',)  #270 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #270 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #270 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #270 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #270 (line in Coconut source)
    def __eq__(self, other):  #270 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #270 (line in Coconut source)
    def __hash__(self):  #270 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #270 (line in Coconut source)
    if not TYPE_CHECKING:  #270 (line in Coconut source)
        func: _coconut.typing.Callable[[T.Any], T.Any]  #270 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #270 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #270 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #270 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #270 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #270 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (func,) = _coconut.data_field_getters(1)  #270 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #270 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('func',))  #270 (line in Coconut source)
class _ThenK(_coconut_union__Frame, _coconut.typing.NamedTuple("_ThenK", [("hints", '_Hints'), ("consumed", 'bool')]), _coconut.union_variant):  #271 (line in Coconut source)
    __slots__ = ()  #271 (line in Coconut source)
    _coconut_is_data = True  #271 (line in Coconut source)
    __match_args__ = ('hints', 'consumed')  #271 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #271 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #271 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #271 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #271 (line in Coconut source)
    def __eq__(self, other):  #271 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #271 (line in Coconut source)
    def __hash__(self):  #271 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #271 (line in Coconut source)
    if not TYPE_CHECKING:  #271 (line in Coconut source)
        hints: _Hints  #271 (line in Coconut source)
        consumed: bool  #271 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #271 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #271 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #271 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #271 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #271 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (hints, consumed,) = _coconut.data_field_getters(2)  #271 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #271 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('hints', 'consumed'))  #271 (line in Coconut source)
class _AltK(_coconut_union__Frame, _coconut.typing.NamedTuple("_AltK", [("right", 'Parsec'), ("start", 'int'), ("state", '_St')]), _coconut.union_variant):  #272 (line in Coconut source)
    __slots__ = ()  #272 (line in Coconut source)
    _coconut_is_data = True  #272 (line in Coconut source)
    __match_args__ = ('right', 'start', 'state')  #272 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #272 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #272 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #272 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #272 (line in Coconut source)
    def __eq__(self, other):  #272 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #272 (line in Coconut source)
    def __hash__(self):  #272 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #272 (line in Coconut source)
    if not TYPE_CHECKING:  #272 (line in Coconut source)
        right: Parsec  #272 (line in Coconut source)
        start: int  #272 (line in Coconut source)
        state: _St  #272 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #272 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #272 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #272 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #272 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #272 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (right, start, state,) = _coconut.data_field_getters(3)  #272 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #272 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('right', 'start', 'state'))  #272 (line in Coconut source)
class _OrElseK(_coconut_union__Frame, _coconut.typing.NamedTuple("_OrElseK", [("err", 'ParseError'), ("index", 'int'), ("state", '_St'), ("start", 'int')]), _coconut.union_variant):  #273 (line in Coconut source)
    __slots__ = ()  #273 (line in Coconut source)
    _coconut_is_data = True  #273 (line in Coconut source)
    __match_args__ = ('err', 'index', 'state', 'start')  #273 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #273 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #273 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #273 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #273 (line in Coconut source)
    def __eq__(self, other):  #273 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #273 (line in Coconut source)
    def __hash__(self):  #273 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #273 (line in Coconut source)
    if not TYPE_CHECKING:  #273 (line in Coconut source)
        err: ParseError  #273 (line in Coconut source)
        index: int  #273 (line in Coconut source)
        state: _St  #273 (line in Coconut source)
        start: int  #273 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #273 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #273 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #273 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #273 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #273 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (err, index, state, start,) = _coconut.data_field_getters(4)  #273 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #273 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('err', 'index', 'state', 'start'))  #273 (line in Coconut source)
class _ManyK(_coconut_union__Frame, _coconut.typing.NamedTuple("_ManyK", [("repeated", 'Parsec'), ("items", 'T.Any'), ("start", 'int'), ("state", '_St'), ("hints", '_Hints')]), _coconut.union_variant):  #274 (line in Coconut source)
    __slots__ = ()  #274 (line in Coconut source)
    _coconut_is_data = True  #274 (line in Coconut source)
    __match_args__ = ('repeated', 'items', 'start', 'state', 'hints')  #274 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #274 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #274 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #274 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #274 (line in Coconut source)
    def __eq__(self, other):  #274 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #274 (line in Coconut source)
    def __hash__(self):  #274 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #274 (line in Coconut source)
    if not TYPE_CHECKING:  #274 (line in Coconut source)
        repeated: Parsec  #274 (line in Coconut source)
        items: T.Any  #274 (line in Coconut source)
        start: int  #274 (line in Coconut source)
        state: _St  #274 (line in Coconut source)
        hints: _Hints  #274 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #274 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #274 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #274 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #274 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #274 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (repeated, items, start, state, hints,) = _coconut.data_field_getters(5)  #274 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #274 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('repeated', 'items', 'start', 'state', 'hints'))  #274 (line in Coconut source)
class _TryK(_coconut_union__Frame, _coconut.typing.NamedTuple("_TryK", [("start", 'int'), ("state", '_St')]), _coconut.union_variant):  #275 (line in Coconut source)
    __slots__ = ()  #275 (line in Coconut source)
    _coconut_is_data = True  #275 (line in Coconut source)
    __match_args__ = ('start', 'state')  #275 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #275 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #275 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #275 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #275 (line in Coconut source)
    def __eq__(self, other):  #275 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #275 (line in Coconut source)
    def __hash__(self):  #275 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #275 (line in Coconut source)
    if not TYPE_CHECKING:  #275 (line in Coconut source)
        start: int  #275 (line in Coconut source)
        state: _St  #275 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #275 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #275 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #275 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #275 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #275 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (start, state,) = _coconut.data_field_getters(2)  #275 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #275 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('start', 'state'))  #275 (line in Coconut source)
class _LabelK(_coconut_union__Frame, _coconut.typing.NamedTuple("_LabelK", [("name", 'str')]), _coconut.union_variant):  #276 (line in Coconut source)
    __slots__ = ()  #276 (line in Coconut source)
    _coconut_is_data = True  #276 (line in Coconut source)
    __match_args__ = ('name',)  #276 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #276 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #276 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #276 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #276 (line in Coconut source)
    def __eq__(self, other):  #276 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #276 (line in Coconut source)
    def __hash__(self):  #276 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #276 (line in Coconut source)
    if not TYPE_CHECKING:  #276 (line in Coconut source)
        name: str  #276 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #276 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #276 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #276 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #276 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #276 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (name,) = _coconut.data_field_getters(1)  #276 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #276 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('name',))  #276 (line in Coconut source)
class _LookAheadK(_coconut_union__Frame, _coconut.typing.NamedTuple("_LookAheadK", [("start", 'int'), ("state", '_St')]), _coconut.union_variant):  #277 (line in Coconut source)
    __slots__ = ()  #277 (line in Coconut source)
    _coconut_is_data = True  #277 (line in Coconut source)
    __match_args__ = ('start', 'state')  #277 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #277 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #277 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #277 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #277 (line in Coconut source)
    def __eq__(self, other):  #277 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #277 (line in Coconut source)
    def __hash__(self):  #277 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #277 (line in Coconut source)
    if not TYPE_CHECKING:  #277 (line in Coconut source)
        start: int  #277 (line in Coconut source)
        state: _St  #277 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #277 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #277 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #277 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #277 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #277 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (start, state,) = _coconut.data_field_getters(2)  #277 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #277 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('start', 'state'))  #277 (line in Coconut source)
class _NotFollowedByK(_coconut_union__Frame, _coconut.typing.NamedTuple("_NotFollowedByK", [("start", 'int'), ("state", '_St')]), _coconut.union_variant):  #278 (line in Coconut source)
    __slots__ = ()  #278 (line in Coconut source)
    _coconut_is_data = True  #278 (line in Coconut source)
    __match_args__ = ('start', 'state')  #278 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #278 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #278 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #278 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #278 (line in Coconut source)
    def __eq__(self, other):  #278 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #278 (line in Coconut source)
    def __hash__(self):  #278 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #278 (line in Coconut source)
    if not TYPE_CHECKING:  #278 (line in Coconut source)
        start: int  #278 (line in Coconut source)
        state: _St  #278 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #278 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #278 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #278 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #278 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #278 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (start, state,) = _coconut.data_field_getters(2)  #278 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #278 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('start', 'state'))  #278 (line in Coconut source)
class _RecoverK(_coconut_union__Frame, _coconut.typing.NamedTuple("_RecoverK", [("handler", '_coconut.typing.Callable[[ParseError], T.Any]')]), _coconut.union_variant):  #279 (line in Coconut source)
    __slots__ = ()  #279 (line in Coconut source)
    _coconut_is_data = True  #279 (line in Coconut source)
    __match_args__ = ('handler',)  #279 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #279 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #279 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #279 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #279 (line in Coconut source)
    def __eq__(self, other):  #279 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #279 (line in Coconut source)
    def __hash__(self):  #279 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #279 (line in Coconut source)
    if not TYPE_CHECKING:  #279 (line in Coconut source)
        handler: _coconut.typing.Callable[[ParseError], T.Any]  #279 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #279 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #279 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #279 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #279 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #279 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (handler,) = _coconut.data_field_getters(1)  #279 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #279 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('handler',))  #279 (line in Coconut source)
class _RecoveringK(_coconut_union__Frame, _coconut.typing.NamedTuple("_RecoveringK", [("failed", '_Failed')]), _coconut.union_variant):  #280 (line in Coconut source)
    __slots__ = ()  #280 (line in Coconut source)
    _coconut_is_data = True  #280 (line in Coconut source)
    __match_args__ = ('failed',)  #280 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #280 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #280 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #280 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #280 (line in Coconut source)
    def __eq__(self, other):  #280 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #280 (line in Coconut source)
    def __hash__(self):  #280 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #280 (line in Coconut source)
    if not TYPE_CHECKING:  #280 (line in Coconut source)
        failed: _Failed  #280 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #280 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #280 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #280 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #280 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #280 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (failed,) = _coconut.data_field_getters(1)  #280 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #280 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('failed',))  #280 (line in Coconut source)
class _ObserveK(_coconut_union__Frame, _coconut.collections.namedtuple("_ObserveK", ()), _coconut.union_variant):  #281 (line in Coconut source)
    __slots__ = ()  #281 (line in Coconut source)
    _coconut_is_data = True  #281 (line in Coconut source)
    __match_args__ = ()  #281 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #281 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #281 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #281 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #281 (line in Coconut source)
    def __eq__(self, other):  #281 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #281 (line in Coconut source)
    def __hash__(self):  #281 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #281 (line in Coconut source)
    if not TYPE_CHECKING:  #281 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #281 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #281 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #281 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #281 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #281 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #281 (line in Coconut source)

class _WatchK(_coconut_union__Frame, _coconut.typing.NamedTuple("_WatchK", [("report", 'T.Any'), ("start", 'int'), ("state", '_St')]), _coconut.union_variant):  #282 (line in Coconut source)
    __slots__ = ()  #282 (line in Coconut source)
    _coconut_is_data = True  #282 (line in Coconut source)
    __match_args__ = ('report', 'start', 'state')  #282 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #282 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #282 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #282 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #282 (line in Coconut source)
    def __eq__(self, other):  #282 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #282 (line in Coconut source)
    def __hash__(self):  #282 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #282 (line in Coconut source)
    if not TYPE_CHECKING:  #282 (line in Coconut source)
        report: T.Any  #282 (line in Coconut source)
        start: int  #282 (line in Coconut source)
        state: _St  #282 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #282 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #282 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #282 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #282 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #282 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (report, start, state,) = _coconut.data_field_getters(3)  #282 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #282 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('report', 'start', 'state'))  #282 (line in Coconut source)


if TYPE_CHECKING:  #268 (line in Coconut source)
    _Frame = _BindK | _MapK | _ThenK | _AltK | _OrElseK | _ManyK | _TryK | _LabelK | _LookAheadK | _NotFollowedByK | _RecoverK | _RecoveringK | _ObserveK | _WatchK  #268 (line in Coconut source)
else:  #268 (line in Coconut source)
    _coconut_union__Frame.__union_variants__ = (_BindK, _MapK, _ThenK, _AltK, _OrElseK, _ManyK, _TryK, _LabelK, _LookAheadK, _NotFollowedByK, _RecoverK, _RecoveringK, _ObserveK, _WatchK)  #268 (line in Coconut source)
    _coconut_union__Frame.__union__ = _coconut_union__Frame  #268 (line in Coconut source)
    _Frame = _coconut_union__Frame  #268 (line in Coconut source)

if TYPE_CHECKING:  #285 (line in Coconut source)
    _Stack = _coconut.TypeAliasType("_Stack", 'T.Tuple[T.Any, ...]')  # type: _coconut.typing.TypeAlias  #285 (line in Coconut source)
else:  #285 (line in Coconut source)
    _Stack = _coconut_type_alias('_Stack', 'T.Tuple[T.Any, ...]', _coconut.globals())  #285 (line in Coconut source)



@_coconut_tco  #288 (line in Coconut source)
def _parse(node: Parsec, idx: int, st: _St, stack: _Stack) -> _Reply:  #288 (line in Coconut source)
    while True:  #288 (line in Coconut source)
        _coconut_case_match_to_2 = node  #289 (line in Coconut source)
        _coconut_case_match_check_2 = False  # type: _coconut.bool  #290 (line in Coconut source)
        if TYPE_CHECKING:  #290 (line in Coconut source)
            _coconut_case_match_to_2_orig = _coconut_case_match_to_2  #290 (line in Coconut source)
            _coconut_match_set_name_run = _coconut_sentinel  #290 (line in Coconut source)
            run = _coconut_sentinel  #290 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_2, _Prim):  #290 (line in Coconut source)
            _coconut_match_temp_37 = _coconut_match_data_fields(_coconut_case_match_to_2, _Prim, '_Prim', 1)  #290 (line in Coconut source)
            if _coconut_match_temp_37 is not None:  #290 (line in Coconut source)
                _coconut_match_set_name_run = _coconut_match_temp_37[0]  #290 (line in Coconut source)
                _coconut_case_match_check_2 = True  #290 (line in Coconut source)
        if _coconut_case_match_check_2:  #290 (line in Coconut source)
            run = _coconut_match_set_name_run  #290 (line in Coconut source)
        if _coconut_case_match_check_2 is True:  #290 (line in Coconut source)
            reply = run(st, idx)  #291 (line in Coconut source)
            if (isinstance)(reply, _Ok):  #294 (line in Coconut source)
                return _coconut_tail_call_of(_succeed)(reply, stack)  #293 (line in Coconut source)
            return _coconut_tail_call_of(_fail)(T.cast(_Failed, reply), stack)  #295 (line in Coconut source)
        if _coconut_case_match_check_2 is False:  #297 (line in Coconut source)
            if TYPE_CHECKING:  #297 (line in Coconut source)
                _coconut_case_match_to_2 = _coconut_case_match_to_2_orig  #297 (line in Coconut source)
                _coconut_match_set_name_p = _coconut_sentinel  #297 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_sentinel  #297 (line in Coconut source)
                p = _coconut_sentinel  #297 (line in Coconut source)
                func = _coconut_sentinel  #297 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_2, _Bind):  #297 (line in Coconut source)
                _coconut_match_temp_38 = _coconut_match_data_fields(_coconut_case_match_to_2, _Bind, '_Bind', 3)  #297 (line in Coconut source)
                if _coconut_match_temp_38 is not None:  #297 (line in Coconut source)
                    _coconut_match_set_name_p = _coconut_match_temp_38[0]  #297 (line in Coconut source)
                    _coconut_match_set_name_func = _coconut_match_temp_38[1]  #297 (line in Coconut source)
                    _coconut_case_match_check_2 = True  #297 (line in Coconut source)
            if _coconut_case_match_check_2:  #297 (line in Coconut source)
                p = _coconut_match_set_name_p  #297 (line in Coconut source)
                func = _coconut_match_set_name_func  #297 (line in Coconut source)
            if _coconut_case_match_check_2 is True:  #297 (line in Coconut source)
                try:  #298 (line in Coconut source)
                    _coconut_tre_check_0 = _parse is _coconut_recursive_func_1  #298 (line in Coconut source)
                except _coconut.NameError:  #298 (line in Coconut source)
                    _coconut_tre_check_0 = False  #298 (line in Coconut source)
                if _coconut_tre_check_0:  #298 (line in Coconut source)
                    (node, idx, st, stack,) = (p, idx, st, (_BindK(func), stack),)  #298 (line in Coconut source)
                    continue  #298 (line in Coconut source)
                else:  #298 (line in Coconut source)
                    return _coconut_tail_call_of(_parse)(p, idx, st, (_BindK(func), stack))  #298 (line in Coconut source)

        if _coconut_case_match_check_2 is False:  #299 (line in Coconut source)
            if TYPE_CHECKING:  #299 (line in Coconut source)
                _coconut_case_match_to_2 = _coconut_case_match_to_2_orig  #299 (line in Coconut source)
                _coconut_match_set_name_mapped = _coconut_sentinel  #299 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_sentinel  #299 (line in Coconut source)
                mapped = _coconut_sentinel  #299 (line in Coconut source)
                func = _coconut_sentinel  #299 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_2, _Map):  #299 (line in Coconut source)
                _coconut_match_temp_39 = _coconut_match_data_fields(_coconut_case_match_to_2, _Map, '_Map', 2)  #299 (line in Coconut source)
                if _coconut_match_temp_39 is not None:  #299 (line in Coconut source)
                    _coconut_match_set_name_mapped = _coconut_match_temp_39[0]  #299 (line in Coconut source)
                    _coconut_match_set_name_func = _coconut_match_temp_39[1]  #299 (line in Coconut source)
                    _coconut_case_match_check_2 = True  #299 (line in Coconut source)
            if _coconut_case_match_check_2:  #299 (line in Coconut source)
                mapped = _coconut_match_set_name_mapped  #299 (line in Coconut source)
                func = _coconut_match_set_name_func  #299 (line in Coconut source)
            if _coconut_case_match_check_2 is True:  #299 (line in Coconut source)
                try:  #300 (line in Coconut source)
                    _coconut_tre_check_0 = _parse is _coconut_recursive_func_1  #300 (line in Coconut source)
                except _coconut.NameError:  #300 (line in Coconut source)
                    _coconut_tre_check_0 = False  #300 (line in Coconut source)
                if _coconut_tre_check_0:  #300 (line in Coconut source)
                    (node, idx, st, stack,) = (mapped, idx, st, (_MapK(func), stack),)  #300 (line in Coconut source)
                    continue  #300 (line in Coconut source)
                else:  #300 (line in Coconut source)
                    return _coconut_tail_call_of(_parse)(mapped, idx, st, (_MapK(func), stack))  #300 (line in Coconut source)

        if _coconut_case_match_check_2 is False:  #301 (line in Coconut source)
            if TYPE_CHECKING:  #301 (line in Coconut source)
                _coconut_case_match_to_2 = _coconut_case_match_to_2_orig  #301 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  #301 (line in Coconut source)
                x = _coconut_sentinel  #301 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_2, _Pure):  #301 (line in Coconut source)
                _coconut_match_temp_40 = _coconut_match_data_fields(_coconut_case_match_to_2, _Pure, '_Pure', 1)  #301 (line in Coconut source)
                if _coconut_match_temp_40 is not None:  #301 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_40[0]  #301 (line in Coconut source)
                    _coconut_case_match_check_2 = True  #301 (line in Coconut source)
            if _coconut_case_match_check_2:  #301 (line in Coconut source)
                x = _coconut_match_set_name_x  #301 (line in Coconut source)
            if _coconut_case_match_check_2 is True:  #301 (line in Coconut source)
                return _coconut_tail_call_of(_succeed)(_Ok(x, idx, st, _no_hints, False), stack)  #302 (line in Coconut source)
        if _coconut_case_match_check_2 is False:  #303 (line in Coconut source)
            if TYPE_CHECKING:  #303 (line in Coconut source)
                _coconut_case_match_to_2 = _coconut_case_match_to_2_orig  #303 (line in Coconut source)
                _coconut_match_set_name_left = _coconut_sentinel  #303 (line in Coconut source)
                _coconut_match_set_name_right = _coconut_sentinel  #303 (line in Coconut source)
                left = _coconut_sentinel  #303 (line in Coconut source)
                right = _coconut_sentinel  #303 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_2, _Alt):  #303 (line in Coconut source)
                _coconut_match_temp_41 = _coconut_match_data_fields(_coconut_case_match_to_2, _Alt, '_Alt', 2)  #303 (line in Coconut source)
                if _coconut_match_temp_41 is not None:  #303 (line in Coconut source)
                    _coconut_match_set_name_left = _coconut_match_temp_41[0]  #303 (line in Coconut source)
                    _coconut_match_set_name_right = _coconut_match_temp_41[1]  #303 (line in Coconut source)
                    _coconut_case_match_check_2 = True  #303 (line in Coconut source)
            if _coconut_case_match_check_2:  #303 (line in Coconut source)
                left = _coconut_match_set_name_left  #303 (line in Coconut source)
                right = _coconut_match_set_name_right  #303 (line in Coconut source)
            if _coconut_case_match_check_2 is True:  #303 (line in Coconut source)
                try:  #304 (line in Coconut source)
                    _coconut_tre_check_0 = _parse is _coconut_recursive_func_1  #304 (line in Coconut source)
                except _coconut.NameError:  #304 (line in Coconut source)
                    _coconut_tre_check_0 = False  #304 (line in Coconut source)
                if _coconut_tre_check_0:  #304 (line in Coconut source)
                    (node, idx, st, stack,) = (left, idx, st, (_AltK(right, idx, st), stack),)  #304 (line in Coconut source)
                    continue  #304 (line in Coconut source)
                else:  #304 (line in Coconut source)
                    return _coconut_tail_call_of(_parse)(left, idx, st, (_AltK(right, idx, st), stack))  #304 (line in Coconut source)

        if _coconut_case_match_check_2 is False:  #305 (line in Coconut source)
            if TYPE_CHECKING:  #305 (line in Coconut source)
                _coconut_case_match_to_2 = _coconut_case_match_to_2_orig  #305 (line in Coconut source)
                _coconut_match_set_name_labelled = _coconut_sentinel  #305 (line in Coconut source)
                _coconut_match_set_name_name = _coconut_sentinel  #305 (line in Coconut source)
                labelled = _coconut_sentinel  #305 (line in Coconut source)
                name = _coconut_sentinel  #305 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_2, _Label):  #305 (line in Coconut source)
                _coconut_match_temp_42 = _coconut_match_data_fields(_coconut_case_match_to_2, _Label, '_Label', 2)  #305 (line in Coconut source)
                if _coconut_match_temp_42 is not None:  #305 (line in Coconut source)
                    _coconut_match_set_name_labelled = _coconut_match_temp_42[0]  #305 (line in Coconut source)
                    _coconut_match_set_name_name = _coconut_match_temp_42[1]  #305 (line in Coconut source)
                    _coconut_case_match_check_2 = True  #305 (line in Coconut source)
            if _coconut_case_match_check_2:  #305 (line in Coconut source)
                labelled = _coconut_match_set_name_labelled  #305 (line in Coconut source)
                name = _coconut_match_set_name_name  #305 (line in Coconut source)
            if _coconut_case_match_check_2 is True:  #305 (line in Coconut source)
                try:  #306 (line in Coconut source)
                    _coconut_tre_check_0 = _parse is _coconut_recursive_func_1  #306 (line in Coconut source)
                except _coconut.NameError:  #306 (line in Coconut source)
                    _coconut_tre_check_0 = False  #306 (line in Coconut source)
                if _coconut_tre_check_0:  #306 (line in Coconut source)
                    (node, idx, st, stack,) = (labelled, idx, st, (_LabelK(name), stack),)  #306 (line in Coconut source)
                    continue  #306 (line in Coconut source)
                else:  #306 (line in Coconut source)
                    return _coconut_tail_call_of(_parse)(labelled, idx, st, (_LabelK(name), stack))  #306 (line in Coconut source)

        if _coconut_case_match_check_2 is False:  #307 (line in Coconut source)
            if TYPE_CHECKING:  #307 (line in Coconut source)
                _coconut_case_match_to_2 = _coconut_case_match_to_2_orig  #307 (line in Coconut source)
                _coconut_match_set_name_repeated = _coconut_sentinel  #307 (line in Coconut source)
                repeated = _coconut_sentinel  #307 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_2, _Many):  #307 (line in Coconut source)
                _coconut_match_temp_43 = _coconut_match_data_fields(_coconut_case_match_to_2, _Many, '_Many', 1)  #307 (line in Coconut source)
                if _coconut_match_temp_43 is not None:  #307 (line in Coconut source)
                    _coconut_match_set_name_repeated = _coconut_match_temp_43[0]  #307 (line in Coconut source)
                    _coconut_case_match_check_2 = True  #307 (line in Coconut source)
            if _coconut_case_match_check_2:  #307 (line in Coconut source)
                repeated = _coconut_match_set_name_repeated  #307 (line in Coconut source)
            if _coconut_case_match_check_2 is True:  #307 (line in Coconut source)
                try:  #308 (line in Coconut source)
                    _coconut_tre_check_0 = _parse is _coconut_recursive_func_1  #308 (line in Coconut source)
                except _coconut.NameError:  #308 (line in Coconut source)
                    _coconut_tre_check_0 = False  #308 (line in Coconut source)
                if _coconut_tre_check_0:  #308 (line in Coconut source)
                    (node, idx, st, stack,) = (  #308 (line in Coconut source)
                        repeated, idx, st, (_ManyK(repeated, (), idx, st, _no_hints), stack),)  #309 (line in Coconut source)
                    continue  #308 (line in Coconut source)
                else:  #308 (line in Coconut source)
                    return _coconut_tail_call_of(_parse)(  #308 (line in Coconut source)
                        repeated, idx, st, (_ManyK(repeated, (), idx, st, _no_hints), stack))  #309 (line in Coconut source)

        if _coconut_case_match_check_2 is False:  #311 (line in Coconut source)
            if TYPE_CHECKING:  #311 (line in Coconut source)
                _coconut_case_match_to_2 = _coconut_case_match_to_2_orig  #311 (line in Coconut source)
                _coconut_match_set_name_thunk = _coconut_sentinel  #311 (line in Coconut source)
                thunk = _coconut_sentinel  #311 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_2, _Lazy):  #311 (line in Coconut source)
                _coconut_match_temp_44 = _coconut_match_data_fields(_coconut_case_match_to_2, _Lazy, '_Lazy', 1)  #311 (line in Coconut source)
                if _coconut_match_temp_44 is not None:  #311 (line in Coconut source)
                    _coconut_match_set_name_thunk = _coconut_match_temp_44[0]  #311 (line in Coconut source)
                    _coconut_case_match_check_2 = True  #311 (line in Coconut source)
            if _coconut_case_match_check_2:  #311 (line in Coconut source)
                thunk = _coconut_match_set_name_thunk  #311 (line in Coconut source)
            if _coconut_case_match_check_2 is True:  #311 (line in Coconut source)
                try:  #312 (line in Coconut source)
                    _coconut_tre_check_0 = _parse is _coconut_recursive_func_1  #312 (line in Coconut source)
                except _coconut.NameError:  #312 (line in Coconut source)
                    _coconut_tre_check_0 = False  #312 (line in Coconut source)
                if _coconut_tre_check_0:  #312 (line in Coconut source)
                    (node, idx, st, stack,) = (asParsec(thunk()), idx, st, stack,)  #312 (line in Coconut source)
                    continue  #312 (line in Coconut source)
                else:  #312 (line in Coconut source)
                    return _coconut_tail_call_of(_parse)(asParsec(thunk()), idx, st, stack)  #312 (line in Coconut source)

        if _coconut_case_match_check_2 is False:  #313 (line in Coconut source)
            if TYPE_CHECKING:  #313 (line in Coconut source)
                _coconut_case_match_to_2 = _coconut_case_match_to_2_orig  #313 (line in Coconut source)
                _coconut_match_set_name_inner = _coconut_sentinel  #313 (line in Coconut source)
                inner = _coconut_sentinel  #313 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_2, _Try):  #313 (line in Coconut source)
                _coconut_match_temp_45 = _coconut_match_data_fields(_coconut_case_match_to_2, _Try, '_Try', 1)  #313 (line in Coconut source)
                if _coconut_match_temp_45 is not None:  #313 (line in Coconut source)
                    _coconut_match_set_name_inner = _coconut_match_temp_45[0]  #313 (line in Coconut source)
                    _coconut_case_match_check_2 = True  #313 (line in Coconut source)
            if _coconut_case_match_check_2:  #313 (line in Coconut source)
                inner = _coconut_match_set_name_inner  #313 (line in Coconut source)
            if _coconut_case_match_check_2 is True:  #313 (line in Coconut source)
                try:  #314 (line in Coconut source)
                    _coconut_tre_check_0 = _parse is _coconut_recursive_func_1  #314 (line in Coconut source)
                except _coconut.NameError:  #314 (line in Coconut source)
                    _coconut_tre_check_0 = False  #314 (line in Coconut source)
                if _coconut_tre_check_0:  #314 (line in Coconut source)
                    (node, idx, st, stack,) = (inner, idx, st, (_TryK(idx, st), stack),)  #314 (line in Coconut source)
                    continue  #314 (line in Coconut source)
                else:  #314 (line in Coconut source)
                    return _coconut_tail_call_of(_parse)(inner, idx, st, (_TryK(idx, st), stack))  #314 (line in Coconut source)

        if _coconut_case_match_check_2 is False:  #315 (line in Coconut source)
            if TYPE_CHECKING:  #315 (line in Coconut source)
                _coconut_case_match_to_2 = _coconut_case_match_to_2_orig  #315 (line in Coconut source)
                _coconut_match_set_name_ahead = _coconut_sentinel  #315 (line in Coconut source)
                ahead = _coconut_sentinel  #315 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_2, _LookAhead):  #315 (line in Coconut source)
                _coconut_match_temp_46 = _coconut_match_data_fields(_coconut_case_match_to_2, _LookAhead, '_LookAhead', 1)  #315 (line in Coconut source)
                if _coconut_match_temp_46 is not None:  #315 (line in Coconut source)
                    _coconut_match_set_name_ahead = _coconut_match_temp_46[0]  #315 (line in Coconut source)
                    _coconut_case_match_check_2 = True  #315 (line in Coconut source)
            if _coconut_case_match_check_2:  #315 (line in Coconut source)
                ahead = _coconut_match_set_name_ahead  #315 (line in Coconut source)
            if _coconut_case_match_check_2 is True:  #315 (line in Coconut source)
                try:  #316 (line in Coconut source)
                    _coconut_tre_check_0 = _parse is _coconut_recursive_func_1  #316 (line in Coconut source)
                except _coconut.NameError:  #316 (line in Coconut source)
                    _coconut_tre_check_0 = False  #316 (line in Coconut source)
                if _coconut_tre_check_0:  #316 (line in Coconut source)
                    (node, idx, st, stack,) = (ahead, idx, st, (_LookAheadK(idx, st), stack),)  #316 (line in Coconut source)
                    continue  #316 (line in Coconut source)
                else:  #316 (line in Coconut source)
                    return _coconut_tail_call_of(_parse)(ahead, idx, st, (_LookAheadK(idx, st), stack))  #316 (line in Coconut source)

        if _coconut_case_match_check_2 is False:  #317 (line in Coconut source)
            if TYPE_CHECKING:  #317 (line in Coconut source)
                _coconut_case_match_to_2 = _coconut_case_match_to_2_orig  #317 (line in Coconut source)
                _coconut_match_set_name_unwanted = _coconut_sentinel  #317 (line in Coconut source)
                unwanted = _coconut_sentinel  #317 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_2, _NotFollowedBy):  #317 (line in Coconut source)
                _coconut_match_temp_47 = _coconut_match_data_fields(_coconut_case_match_to_2, _NotFollowedBy, '_NotFollowedBy', 1)  #317 (line in Coconut source)
                if _coconut_match_temp_47 is not None:  #317 (line in Coconut source)
                    _coconut_match_set_name_unwanted = _coconut_match_temp_47[0]  #317 (line in Coconut source)
                    _coconut_case_match_check_2 = True  #317 (line in Coconut source)
            if _coconut_case_match_check_2:  #317 (line in Coconut source)
                unwanted = _coconut_match_set_name_unwanted  #317 (line in Coconut source)
            if _coconut_case_match_check_2 is True:  #317 (line in Coconut source)
                try:  #318 (line in Coconut source)
                    _coconut_tre_check_0 = _parse is _coconut_recursive_func_1  #318 (line in Coconut source)
                except _coconut.NameError:  #318 (line in Coconut source)
                    _coconut_tre_check_0 = False  #318 (line in Coconut source)
                if _coconut_tre_check_0:  #318 (line in Coconut source)
                    (node, idx, st, stack,) = (unwanted, idx, st, (_NotFollowedByK(idx, st), stack),)  #318 (line in Coconut source)
                    continue  #318 (line in Coconut source)
                else:  #318 (line in Coconut source)
                    return _coconut_tail_call_of(_parse)(unwanted, idx, st, (_NotFollowedByK(idx, st), stack))  #318 (line in Coconut source)

        if _coconut_case_match_check_2 is False:  #319 (line in Coconut source)
            if TYPE_CHECKING:  #319 (line in Coconut source)
                _coconut_case_match_to_2 = _coconut_case_match_to_2_orig  #319 (line in Coconut source)
                _coconut_match_set_name_risky = _coconut_sentinel  #319 (line in Coconut source)
                _coconut_match_set_name_handler = _coconut_sentinel  #319 (line in Coconut source)
                risky = _coconut_sentinel  #319 (line in Coconut source)
                handler = _coconut_sentinel  #319 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_2, _Recover):  #319 (line in Coconut source)
                _coconut_match_temp_48 = _coconut_match_data_fields(_coconut_case_match_to_2, _Recover, '_Recover', 2)  #319 (line in Coconut source)
                if _coconut_match_temp_48 is not None:  #319 (line in Coconut source)
                    _coconut_match_set_name_risky = _coconut_match_temp_48[0]  #319 (line in Coconut source)
                    _coconut_match_set_name_handler = _coconut_match_temp_48[1]  #319 (line in Coconut source)
                    _coconut_case_match_check_2 = True  #319 (line in Coconut source)
            if _coconut_case_match_check_2:  #319 (line in Coconut source)
                risky = _coconut_match_set_name_risky  #319 (line in Coconut source)
                handler = _coconut_match_set_name_handler  #319 (line in Coconut source)
            if _coconut_case_match_check_2 is True:  #319 (line in Coconut source)
                try:  #320 (line in Coconut source)
                    _coconut_tre_check_0 = _parse is _coconut_recursive_func_1  #320 (line in Coconut source)
                except _coconut.NameError:  #320 (line in Coconut source)
                    _coconut_tre_check_0 = False  #320 (line in Coconut source)
                if _coconut_tre_check_0:  #320 (line in Coconut source)
                    (node, idx, st, stack,) = (risky, idx, st, (_RecoverK(handler), stack),)  #320 (line in Coconut source)
                    continue  #320 (line in Coconut source)
                else:  #320 (line in Coconut source)
                    return _coconut_tail_call_of(_parse)(risky, idx, st, (_RecoverK(handler), stack))  #320 (line in Coconut source)

        if _coconut_case_match_check_2 is False:  #321 (line in Coconut source)
            if TYPE_CHECKING:  #321 (line in Coconut source)
                _coconut_case_match_to_2 = _coconut_case_match_to_2_orig  #321 (line in Coconut source)
                _coconut_match_set_name_observed = _coconut_sentinel  #321 (line in Coconut source)
                observed = _coconut_sentinel  #321 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_2, _Observe):  #321 (line in Coconut source)
                _coconut_match_temp_49 = _coconut_match_data_fields(_coconut_case_match_to_2, _Observe, '_Observe', 1)  #321 (line in Coconut source)
                if _coconut_match_temp_49 is not None:  #321 (line in Coconut source)
                    _coconut_match_set_name_observed = _coconut_match_temp_49[0]  #321 (line in Coconut source)
                    _coconut_case_match_check_2 = True  #321 (line in Coconut source)
            if _coconut_case_match_check_2:  #321 (line in Coconut source)
                observed = _coconut_match_set_name_observed  #321 (line in Coconut source)
            if _coconut_case_match_check_2 is True:  #321 (line in Coconut source)
                try:  #322 (line in Coconut source)
                    _coconut_tre_check_0 = _parse is _coconut_recursive_func_1  #322 (line in Coconut source)
                except _coconut.NameError:  #322 (line in Coconut source)
                    _coconut_tre_check_0 = False  #322 (line in Coconut source)
                if _coconut_tre_check_0:  #322 (line in Coconut source)
                    (node, idx, st, stack,) = (observed, idx, st, (_ObserveK(), stack),)  #322 (line in Coconut source)
                    continue  #322 (line in Coconut source)
                else:  #322 (line in Coconut source)
                    return _coconut_tail_call_of(_parse)(observed, idx, st, (_ObserveK(), stack))  #322 (line in Coconut source)

        if _coconut_case_match_check_2 is False:  #323 (line in Coconut source)
            if TYPE_CHECKING:  #323 (line in Coconut source)
                _coconut_case_match_to_2 = _coconut_case_match_to_2_orig  #323 (line in Coconut source)
                _coconut_match_set_name_watched = _coconut_sentinel  #323 (line in Coconut source)
                _coconut_match_set_name_report = _coconut_sentinel  #323 (line in Coconut source)
                watched = _coconut_sentinel  #323 (line in Coconut source)
                report = _coconut_sentinel  #323 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_2, _Watch):  #323 (line in Coconut source)
                _coconut_match_temp_50 = _coconut_match_data_fields(_coconut_case_match_to_2, _Watch, '_Watch', 2)  #323 (line in Coconut source)
                if _coconut_match_temp_50 is not None:  #323 (line in Coconut source)
                    _coconut_match_set_name_watched = _coconut_match_temp_50[0]  #323 (line in Coconut source)
                    _coconut_match_set_name_report = _coconut_match_temp_50[1]  #323 (line in Coconut source)
                    _coconut_case_match_check_2 = True  #323 (line in Coconut source)
            if _coconut_case_match_check_2:  #323 (line in Coconut source)
                watched = _coconut_match_set_name_watched  #323 (line in Coconut source)
                report = _coconut_match_set_name_report  #323 (line in Coconut source)
            if _coconut_case_match_check_2 is True:  #323 (line in Coconut source)
                try:  #324 (line in Coconut source)
                    _coconut_tre_check_0 = _parse is _coconut_recursive_func_1  #324 (line in Coconut source)
                except _coconut.NameError:  #324 (line in Coconut source)
                    _coconut_tre_check_0 = False  #324 (line in Coconut source)
                if _coconut_tre_check_0:  #324 (line in Coconut source)
                    (node, idx, st, stack,) = (watched, idx, st, (_WatchK(report, idx, st), stack),)  #324 (line in Coconut source)
                    continue  #324 (line in Coconut source)
                else:  #324 (line in Coconut source)
                    return _coconut_tail_call_of(_parse)(watched, idx, st, (_WatchK(report, idx, st), stack))  #324 (line in Coconut source)



        if _coconut_case_match_check_2 is False:  #289 (line in Coconut source)
            if TYPE_CHECKING:  #289 (line in Coconut source)
                _coconut_case_match_to_2 = _coconut_case_match_to_2_orig  #289 (line in Coconut source)
                if _coconut.isinstance(_coconut_case_match_to_2, _Prim) or _coconut.isinstance(_coconut_case_match_to_2, _Bind) or _coconut.isinstance(_coconut_case_match_to_2, _Map) or _coconut.isinstance(_coconut_case_match_to_2, _Pure) or _coconut.isinstance(_coconut_case_match_to_2, _Alt) or _coconut.isinstance(_coconut_case_match_to_2, _Label) or _coconut.isinstance(_coconut_case_match_to_2, _Many) or _coconut.isinstance(_coconut_case_match_to_2, _Lazy) or _coconut.isinstance(_coconut_case_match_to_2, _Try) or _coconut.isinstance(_coconut_case_match_to_2, _LookAhead) or _coconut.isinstance(_coconut_case_match_to_2, _NotFollowedBy) or _coconut.isinstance(_coconut_case_match_to_2, _Recover) or _coconut.isinstance(_coconut_case_match_to_2, _Observe) or _coconut.isinstance(_coconut_case_match_to_2, _Watch):  #289 (line in Coconut source)
                    _coconut.match_already_handled()  #289 (line in Coconut source)
                else:  #289 (line in Coconut source)
                    _coconut.match_must_be_total(_coconut_case_match_to_2)  #289 (line in Coconut source)
                    _coconut.match_unhandled(_coconut_case_match_to_2)  #289 (line in Coconut source)
                try: assert not _coconut.isinstance(node, (_Prim, _Bind, _Map, _Pure, _Alt, _Label, _Many, _Lazy, _Try, _LookAhead, _NotFollowedBy, _Recover, _Observe, _Watch))  #289 (line in Coconut source)
                finally: pass  #289 (line in Coconut source)
        return None  #288 (line in Coconut source)
_coconut_recursive_func_1 = _parse  #288 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_parse)  #288 (line in Coconut source)


@_coconut_tco  #327 (line in Coconut source)
def _succeed(ok: _Ok, stack: _Stack) -> _Reply:  #327 (line in Coconut source)
    while True:  #327 (line in Coconut source)
        if not stack:  #328 (line in Coconut source)
            return ok  #329 (line in Coconut source)
        frame: _Frame = stack[0]  #330 (line in Coconut source)
        above = stack[1]  #331 (line in Coconut source)
        _coconut_case_match_to_3 = frame  #332 (line in Coconut source)
        _coconut_case_match_check_3 = False  # type: _coconut.bool  #333 (line in Coconut source)
        if TYPE_CHECKING:  #333 (line in Coconut source)
            _coconut_case_match_to_3_orig = _coconut_case_match_to_3  #333 (line in Coconut source)
            _coconut_match_set_name_func = _coconut_sentinel  #333 (line in Coconut source)
            func = _coconut_sentinel  #333 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_3, _BindK):  #333 (line in Coconut source)
            _coconut_match_temp_51 = _coconut_case_match_to_3 if _coconut_type(_coconut_case_match_to_3) is _BindK and _coconut.len(_coconut_case_match_to_3) == 1 else _coconut_match_data_fields(_coconut_case_match_to_3, _BindK, '_BindK', 1)  #333 (line in Coconut source)
            if _coconut_match_temp_51 is not None:  #333 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_match_temp_51[0]  #333 (line in Coconut source)
                _coconut_case_match_check_3 = True  #333 (line in Coconut source)
        if _coconut_case_match_check_3:  #333 (line in Coconut source)
            func = _coconut_match_set_name_func  #333 (line in Coconut source)
        if _coconut_case_match_check_3 is True:  #333 (line in Coconut source)
            return _coconut_tail_call_of(_parse)(  #334 (line in Coconut source)
                asParsec(func(ok.value)),  #335 (line in Coconut source)
                ok.index,  #336 (line in Coconut source)
                ok.state,  #337 (line in Coconut source)
                _then(ok.hints, ok.consumed, above))  #338 (line in Coconut source)
        if _coconut_case_match_check_3 is False:  #340 (line in Coconut source)
            if TYPE_CHECKING:  #340 (line in Coconut source)
                _coconut_case_match_to_3 = _coconut_case_match_to_3_orig  #340 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_sentinel  #340 (line in Coconut source)
                func = _coconut_sentinel  #340 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_3, _MapK):  #340 (line in Coconut source)
                _coconut_match_temp_52 = _coconut_case_match_to_3 if _coconut_type(_coconut_case_match_to_3) is _MapK and _coconut.len(_coconut_case_match_to_3) == 1 else _coconut_match_data_fields(_coconut_case_match_to_3, _MapK, '_MapK', 1)  #340 (line in Coconut source)
                if _coconut_match_temp_52 is not None:  #340 (line in Coconut source)
                    _coconut_match_set_name_func = _coconut_match_temp_52[0]  #340 (line in Coconut source)
                    _coconut_case_match_check_3 = True  #340 (line in Coconut source)
            if _coconut_case_match_check_3:  #340 (line in Coconut source)
                func = _coconut_match_set_name_func  #340 (line in Coconut source)
            if _coconut_case_match_check_3 is True:  #340 (line in Coconut source)
                try:  #341 (line in Coconut source)
                    _coconut_tre_check_0 = _succeed is _coconut_recursive_func_2  #341 (line in Coconut source)
                except _coconut.NameError:  #341 (line in Coconut source)
                    _coconut_tre_check_0 = False  #341 (line in Coconut source)
                if _coconut_tre_check_0:  #341 (line in Coconut source)
                    (ok, stack,) = (  #341 (line in Coconut source)
                        _Ok(func(ok.value), ok.index, ok.state, ok.hints, ok.consumed), above,)  #342 (line in Coconut source)
                    continue  #341 (line in Coconut source)
                else:  #341 (line in Coconut source)
                    return _coconut_tail_call_of(_succeed)(  #341 (line in Coconut source)
                        _Ok(func(ok.value), ok.index, ok.state, ok.hints, ok.consumed), above)  #342 (line in Coconut source)

        if _coconut_case_match_check_3 is False:  #344 (line in Coconut source)
            if TYPE_CHECKING:  #344 (line in Coconut source)
                _coconut_case_match_to_3 = _coconut_case_match_to_3_orig  #344 (line in Coconut source)
                _coconut_match_set_name_hints = _coconut_sentinel  #344 (line in Coconut source)
                _coconut_match_set_name_consumed = _coconut_sentinel  #344 (line in Coconut source)
                hints = _coconut_sentinel  #344 (line in Coconut source)
                consumed = _coconut_sentinel  #344 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_3, _ThenK):  #344 (line in Coconut source)
                _coconut_match_temp_53 = _coconut_case_match_to_3 if _coconut_type(_coconut_case_match_to_3) is _ThenK and _coconut.len(_coconut_case_match_to_3) == 2 else _coconut_match_data_fields(_coconut_case_match_to_3, _ThenK, '_ThenK', 2)  #344 (line in Coconut source)
                if _coconut_match_temp_53 is not None:  #344 (line in Coconut source)
                    _coconut_match_set_name_hints = _coconut_match_temp_53[0]  #344 (line in Coconut source)
                    _coconut_match_set_name_consumed = _coconut_match_temp_53[1]  #344 (line in Coconut source)
                    _coconut_case_match_check_3 = True  #344 (line in Coconut source)
            if _coconut_case_match_check_3:  #344 (line in Coconut source)
                hints = _coconut_match_set_name_hints  #344 (line in Coconut source)
                consumed = _coconut_match_set_name_consumed  #344 (line in Coconut source)
            if _coconut_case_match_check_3 is True:  #344 (line in Coconut source)
                try:  #345 (line in Coconut source)
                    _coconut_tre_check_0 = _succeed is _coconut_recursive_func_2  #345 (line in Coconut source)
                except _coconut.NameError:  #345 (line in Coconut source)
                    _coconut_tre_check_0 = False  #345 (line in Coconut source)
                if _coconut_tre_check_0:  #345 (line in Coconut source)
                    (ok, stack,) = (  #345 (line in Coconut source)
                        ok if ok.consumed else _Ok(  #346 (line in Coconut source)
                            ok.value, ok.index, ok.state, hints | ok.hints, consumed),  #347 (line in Coconut source)
                        above,)  #349 (line in Coconut source)
                    continue  #345 (line in Coconut source)
                else:  #345 (line in Coconut source)
                    return _coconut_tail_call_of(_succeed)(  #345 (line in Coconut source)
                        ok if ok.consumed else _Ok(  #346 (line in Coconut source)
                            ok.value, ok.index, ok.state, hints | ok.hints, consumed),  #347 (line in Coconut source)
                        above)  #349 (line in Coconut source)

        if _coconut_case_match_check_3 is False:  #351 (line in Coconut source)
            if TYPE_CHECKING:  #351 (line in Coconut source)
                _coconut_case_match_to_3 = _coconut_case_match_to_3_orig  #351 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_3, _AltK):  #351 (line in Coconut source)
                _coconut_match_temp_54 = _coconut_case_match_to_3 if _coconut_type(_coconut_case_match_to_3) is _AltK and _coconut.len(_coconut_case_match_to_3) == 3 else _coconut_match_data_fields(_coconut_case_match_to_3, _AltK, '_AltK', 3)  #351 (line in Coconut source)
                if _coconut_match_temp_54 is not None:  #351 (line in Coconut source)
                    _coconut_case_match_check_3 = True  #351 (line in Coconut source)
            if _coconut_case_match_check_3 is True:  #351 (line in Coconut source)
                try:  #352 (line in Coconut source)
                    _coconut_tre_check_0 = _succeed is _coconut_recursive_func_2  #352 (line in Coconut source)
                except _coconut.NameError:  #352 (line in Coconut source)
                    _coconut_tre_check_0 = False  #352 (line in Coconut source)
                if _coconut_tre_check_0:  #352 (line in Coconut source)
                    (ok, stack,) = (ok, above,)  #352 (line in Coconut source)
                    continue  #352 (line in Coconut source)
                else:  #352 (line in Coconut source)
                    return _coconut_tail_call_of(_succeed)(ok, above)  #352 (line in Coconut source)

        if _coconut_case_match_check_3 is False:  #353 (line in Coconut source)
            if TYPE_CHECKING:  #353 (line in Coconut source)
                _coconut_case_match_to_3 = _coconut_case_match_to_3_orig  #353 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_3, _TryK):  #353 (line in Coconut source)
                _coconut_match_temp_55 = _coconut_case_match_to_3 if _coconut_type(_coconut_case_match_to_3) is _TryK and _coconut.len(_coconut_case_match_to_3) == 2 else _coconut_match_data_fields(_coconut_case_match_to_3, _TryK, '_TryK', 2)  #353 (line in Coconut source)
                if _coconut_match_temp_55 is not None:  #353 (line in Coconut source)
                    _coconut_case_match_check_3 = True  #353 (line in Coconut source)
            if _coconut_case_match_check_3 is True:  #353 (line in Coconut source)
                try:  #354 (line in Coconut source)
                    _coconut_tre_check_0 = _succeed is _coconut_recursive_func_2  #354 (line in Coconut source)
                except _coconut.NameError:  #354 (line in Coconut source)
                    _coconut_tre_check_0 = False  #354 (line in Coconut source)
                if _coconut_tre_check_0:  #354 (line in Coconut source)
                    (ok, stack,) = (ok, above,)  #354 (line in Coconut source)
                    continue  #354 (line in Coconut source)
                else:  #354 (line in Coconut source)
                    return _coconut_tail_call_of(_succeed)(ok, above)  #354 (line in Coconut source)

        if _coconut_case_match_check_3 is False:  #355 (line in Coconut source)
            if TYPE_CHECKING:  #355 (line in Coconut source)
                _coconut_case_match_to_3 = _coconut_case_match_to_3_orig  #355 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_3, _RecoverK):  #355 (line in Coconut source)
                _coconut_match_temp_56 = _coconut_case_match_to_3 if _coconut_type(_coconut_case_match_to_3) is _RecoverK and _coconut.len(_coconut_case_match_to_3) == 1 else _coconut_match_data_fields(_coconut_case_match_to_3, _RecoverK, '_RecoverK', 1)  #355 (line in Coconut source)
                if _coconut_match_temp_56 is not None:  #355 (line in Coconut source)
                    _coconut_case_match_check_3 = True  #355 (line in Coconut source)
            if _coconut_case_match_check_3 is True:  #355 (line in Coconut source)
                try:  #356 (line in Coconut source)
                    _coconut_tre_check_0 = _succeed is _coconut_recursive_func_2  #356 (line in Coconut source)
                except _coconut.NameError:  #356 (line in Coconut source)
                    _coconut_tre_check_0 = False  #356 (line in Coconut source)
                if _coconut_tre_check_0:  #356 (line in Coconut source)
                    (ok, stack,) = (ok, above,)  #356 (line in Coconut source)
                    continue  #356 (line in Coconut source)
                else:  #356 (line in Coconut source)
                    return _coconut_tail_call_of(_succeed)(ok, above)  #356 (line in Coconut source)

        if _coconut_case_match_check_3 is False:  #357 (line in Coconut source)
            if TYPE_CHECKING:  #357 (line in Coconut source)
                _coconut_case_match_to_3 = _coconut_case_match_to_3_orig  #357 (line in Coconut source)
                _coconut_match_set_name_name = _coconut_sentinel  #357 (line in Coconut source)
                name = _coconut_sentinel  #357 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_3, _LabelK):  #357 (line in Coconut source)
                _coconut_match_temp_57 = _coconut_case_match_to_3 if _coconut_type(_coconut_case_match_to_3) is _LabelK and _coconut.len(_coconut_case_match_to_3) == 1 else _coconut_match_data_fields(_coconut_case_match_to_3, _LabelK, '_LabelK', 1)  #357 (line in Coconut source)
                if _coconut_match_temp_57 is not None:  #357 (line in Coconut source)
                    _coconut_match_set_name_name = _coconut_match_temp_57[0]  #357 (line in Coconut source)
                    _coconut_case_match_check_3 = True  #357 (line in Coconut source)
            if _coconut_case_match_check_3:  #357 (line in Coconut source)
                name = _coconut_match_set_name_name  #357 (line in Coconut source)
            if _coconut_case_match_check_3 is True:  #357 (line in Coconut source)
                relabel = ok.hints and (not name or not ok.consumed)  #358 (line in Coconut source)
                try:  #359 (line in Coconut source)
                    _coconut_tre_check_0 = _succeed is _coconut_recursive_func_2  #359 (line in Coconut source)
                except _coconut.NameError:  #359 (line in Coconut source)
                    _coconut_tre_check_0 = False  #359 (line in Coconut source)
                if _coconut_tre_check_0:  #359 (line in Coconut source)
                    (ok, stack,) = (  #359 (line in Coconut source)
                        ok._replace(  #360 (line in Coconut source)
                            hints=_coconut.frozenset([Label(name)]) if name else _no_hints  #361 (line in Coconut source)
                        ) if relabel else ok,  #362 (line in Coconut source)
                        above,)  #363 (line in Coconut source)
                    continue  #359 (line in Coconut source)
                else:  #359 (line in Coconut source)
                    return _coconut_tail_call_of(_succeed)(  #359 (line in Coconut source)
                        ok._replace(  #360 (line in Coconut source)
                            hints=_coconut.frozenset([Label(name)]) if name else _no_hints  #361 (line in Coconut source)
                        ) if relabel else ok,  #362 (line in Coconut source)
                        above)  #363 (line in Coconut source)

        if _coconut_case_match_check_3 is False:  #365 (line in Coconut source)
            if TYPE_CHECKING:  #365 (line in Coconut source)
                _coconut_case_match_to_3 = _coconut_case_match_to_3_orig  #365 (line in Coconut source)
                _coconut_match_set_name_repeated = _coconut_sentinel  #365 (line in Coconut source)
                _coconut_match_set_name_items = _coconut_sentinel  #365 (line in Coconut source)
                repeated = _coconut_sentinel  #365 (line in Coconut source)
                items = _coconut_sentinel  #365 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_3, _ManyK):  #365 (line in Coconut source)
                _coconut_match_temp_58 = _coconut_case_match_to_3 if _coconut_type(_coconut_case_match_to_3) is _ManyK and _coconut.len(_coconut_case_match_to_3) == 5 else _coconut_match_data_fields(_coconut_case_match_to_3, _ManyK, '_ManyK', 5)  #365 (line in Coconut source)
                if _coconut_match_temp_58 is not None:  #365 (line in Coconut source)
                    _coconut_match_set_name_repeated = _coconut_match_temp_58[0]  #365 (line in Coconut source)
                    _coconut_match_set_name_items = _coconut_match_temp_58[1]  #365 (line in Coconut source)
                    _coconut_case_match_check_3 = True  #365 (line in Coconut source)
            if _coconut_case_match_check_3:  #365 (line in Coconut source)
                repeated = _coconut_match_set_name_repeated  #365 (line in Coconut source)
                items = _coconut_match_set_name_items  #365 (line in Coconut source)
            if _coconut_case_match_check_3 is True:  #365 (line in Coconut source)
                if not ok.consumed:  #366 (line in Coconut source)
                    raise ValueError(  #367 (line in Coconut source)
                        "Text.Megaparsec: many is applied to a parser that succeeds without consuming input")  #368 (line in Coconut source)
                return _coconut_tail_call_of(_parse)(  #370 (line in Coconut source)
                    repeated,  #371 (line in Coconut source)
                    ok.index,  #372 (line in Coconut source)
                    ok.state, (  #373 (line in Coconut source)
                        _ManyK(repeated, (ok.value, items), ok.index, ok.state, ok.hints),  #375 (line in Coconut source)
                        above))  #376 (line in Coconut source)
        if _coconut_case_match_check_3 is False:  #379 (line in Coconut source)
            if TYPE_CHECKING:  #379 (line in Coconut source)
                _coconut_case_match_to_3 = _coconut_case_match_to_3_orig  #379 (line in Coconut source)
                _coconut_match_set_name_err = _coconut_sentinel  #379 (line in Coconut source)
                err = _coconut_sentinel  #379 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_3, _OrElseK):  #379 (line in Coconut source)
                _coconut_match_temp_59 = _coconut_case_match_to_3 if _coconut_type(_coconut_case_match_to_3) is _OrElseK and _coconut.len(_coconut_case_match_to_3) == 4 else _coconut_match_data_fields(_coconut_case_match_to_3, _OrElseK, '_OrElseK', 4)  #379 (line in Coconut source)
                if _coconut_match_temp_59 is not None:  #379 (line in Coconut source)
                    _coconut_match_set_name_err = _coconut_match_temp_59[0]  #379 (line in Coconut source)
                    _coconut_case_match_check_3 = True  #379 (line in Coconut source)
            if _coconut_case_match_check_3:  #379 (line in Coconut source)
                err = _coconut_match_set_name_err  #379 (line in Coconut source)
            if _coconut_case_match_check_3 is True:  #379 (line in Coconut source)
                try:  #380 (line in Coconut source)
                    _coconut_tre_check_0 = _succeed is _coconut_recursive_func_2  #380 (line in Coconut source)
                except _coconut.NameError:  #380 (line in Coconut source)
                    _coconut_tre_check_0 = False  #380 (line in Coconut source)
                if _coconut_tre_check_0:  #380 (line in Coconut source)
                    (ok, stack,) = (  #380 (line in Coconut source)
                        ok if ok.consumed  #381 (line in Coconut source)
                        else ok._replace(  #382 (line in Coconut source)
                            hints=_to_hints(err, ok.index + ok.state.shift) | ok.hints),  #383 (line in Coconut source)
                        above,)  #385 (line in Coconut source)
                    continue  #380 (line in Coconut source)
                else:  #380 (line in Coconut source)
                    return _coconut_tail_call_of(_succeed)(  #380 (line in Coconut source)
                        ok if ok.consumed  #381 (line in Coconut source)
                        else ok._replace(  #382 (line in Coconut source)
                            hints=_to_hints(err, ok.index + ok.state.shift) | ok.hints),  #383 (line in Coconut source)
                        above)  #385 (line in Coconut source)

        if _coconut_case_match_check_3 is False:  #387 (line in Coconut source)
            if TYPE_CHECKING:  #387 (line in Coconut source)
                _coconut_case_match_to_3 = _coconut_case_match_to_3_orig  #387 (line in Coconut source)
                _coconut_match_set_name_start = _coconut_sentinel  #387 (line in Coconut source)
                _coconut_match_set_name_st = _coconut_sentinel  #387 (line in Coconut source)
                start = _coconut_sentinel  #387 (line in Coconut source)
                st = _coconut_sentinel  #387 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_3, _LookAheadK):  #387 (line in Coconut source)
                _coconut_match_temp_60 = _coconut_case_match_to_3 if _coconut_type(_coconut_case_match_to_3) is _LookAheadK and _coconut.len(_coconut_case_match_to_3) == 2 else _coconut_match_data_fields(_coconut_case_match_to_3, _LookAheadK, '_LookAheadK', 2)  #387 (line in Coconut source)
                if _coconut_match_temp_60 is not None:  #387 (line in Coconut source)
                    _coconut_match_set_name_start = _coconut_match_temp_60[0]  #387 (line in Coconut source)
                    _coconut_match_set_name_st = _coconut_match_temp_60[1]  #387 (line in Coconut source)
                    _coconut_case_match_check_3 = True  #387 (line in Coconut source)
            if _coconut_case_match_check_3:  #387 (line in Coconut source)
                start = _coconut_match_set_name_start  #387 (line in Coconut source)
                st = _coconut_match_set_name_st  #387 (line in Coconut source)
            if _coconut_case_match_check_3 is True:  #387 (line in Coconut source)
                try:  #388 (line in Coconut source)
                    _coconut_tre_check_0 = _succeed is _coconut_recursive_func_2  #388 (line in Coconut source)
                except _coconut.NameError:  #388 (line in Coconut source)
                    _coconut_tre_check_0 = False  #388 (line in Coconut source)
                if _coconut_tre_check_0:  #388 (line in Coconut source)
                    (ok, stack,) = (_Ok(ok.value, start, st, _no_hints, False), above,)  #388 (line in Coconut source)
                    continue  #388 (line in Coconut source)
                else:  #388 (line in Coconut source)
                    return _coconut_tail_call_of(_succeed)(_Ok(ok.value, start, st, _no_hints, False), above)  #388 (line in Coconut source)

        if _coconut_case_match_check_3 is False:  #389 (line in Coconut source)
            if TYPE_CHECKING:  #389 (line in Coconut source)
                _coconut_case_match_to_3 = _coconut_case_match_to_3_orig  #389 (line in Coconut source)
                _coconut_match_set_name_start = _coconut_sentinel  #389 (line in Coconut source)
                _coconut_match_set_name_st = _coconut_sentinel  #389 (line in Coconut source)
                start = _coconut_sentinel  #389 (line in Coconut source)
                st = _coconut_sentinel  #389 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_3, _NotFollowedByK):  #389 (line in Coconut source)
                _coconut_match_temp_61 = _coconut_case_match_to_3 if _coconut_type(_coconut_case_match_to_3) is _NotFollowedByK and _coconut.len(_coconut_case_match_to_3) == 2 else _coconut_match_data_fields(_coconut_case_match_to_3, _NotFollowedByK, '_NotFollowedByK', 2)  #389 (line in Coconut source)
                if _coconut_match_temp_61 is not None:  #389 (line in Coconut source)
                    _coconut_match_set_name_start = _coconut_match_temp_61[0]  #389 (line in Coconut source)
                    _coconut_match_set_name_st = _coconut_match_temp_61[1]  #389 (line in Coconut source)
                    _coconut_case_match_check_3 = True  #389 (line in Coconut source)
            if _coconut_case_match_check_3:  #389 (line in Coconut source)
                start = _coconut_match_set_name_start  #389 (line in Coconut source)
                st = _coconut_match_set_name_st  #389 (line in Coconut source)
            if _coconut_case_match_check_3 is True:  #389 (line in Coconut source)
                return _coconut_tail_call_of(_fail)(_failed(st, start, Just(_item_at(st, start)), _no_hints), above)  #390 (line in Coconut source)
        if _coconut_case_match_check_3 is False:  #391 (line in Coconut source)
            if TYPE_CHECKING:  #391 (line in Coconut source)
                _coconut_case_match_to_3 = _coconut_case_match_to_3_orig  #391 (line in Coconut source)
                _coconut_match_set_name_failed = _coconut_sentinel  #391 (line in Coconut source)
                failed = _coconut_sentinel  #391 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_3, _RecoveringK):  #391 (line in Coconut source)
                _coconut_match_temp_62 = _coconut_case_match_to_3 if _coconut_type(_coconut_case_match_to_3) is _RecoveringK and _coconut.len(_coconut_case_match_to_3) == 1 else _coconut_match_data_fields(_coconut_case_match_to_3, _RecoveringK, '_RecoveringK', 1)  #391 (line in Coconut source)
                if _coconut_match_temp_62 is not None:  #391 (line in Coconut source)
                    _coconut_match_set_name_failed = _coconut_match_temp_62[0]  #391 (line in Coconut source)
                    _coconut_case_match_check_3 = True  #391 (line in Coconut source)
            if _coconut_case_match_check_3:  #391 (line in Coconut source)
                failed = _coconut_match_set_name_failed  #391 (line in Coconut source)
            if _coconut_case_match_check_3 is True:  #391 (line in Coconut source)
                try:  #392 (line in Coconut source)
                    _coconut_tre_check_0 = _succeed is _coconut_recursive_func_2  #392 (line in Coconut source)
                except _coconut.NameError:  #392 (line in Coconut source)
                    _coconut_tre_check_0 = False  #392 (line in Coconut source)
                if _coconut_tre_check_0:  #392 (line in Coconut source)
                    (ok, stack,) = (  #392 (line in Coconut source)
                        ok._replace(  #393 (line in Coconut source)
                            hints=(  #394 (line in Coconut source)
                                _no_hints if ok.consumed and failed.consumed  #395 (line in Coconut source)
                                else _to_hints(failed.err, ok.index + ok.state.shift))),  #396 (line in Coconut source)
                        above,)  #399 (line in Coconut source)
                    continue  #392 (line in Coconut source)
                else:  #392 (line in Coconut source)
                    return _coconut_tail_call_of(_succeed)(  #392 (line in Coconut source)
                        ok._replace(  #393 (line in Coconut source)
                            hints=(  #394 (line in Coconut source)
                                _no_hints if ok.consumed and failed.consumed  #395 (line in Coconut source)
                                else _to_hints(failed.err, ok.index + ok.state.shift))),  #396 (line in Coconut source)
                        above)  #399 (line in Coconut source)

        if _coconut_case_match_check_3 is False:  #401 (line in Coconut source)
            if TYPE_CHECKING:  #401 (line in Coconut source)
                _coconut_case_match_to_3 = _coconut_case_match_to_3_orig  #401 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_3, _ObserveK):  #401 (line in Coconut source)
                _coconut_match_temp_63 = _coconut_case_match_to_3 if _coconut_type(_coconut_case_match_to_3) is _ObserveK and _coconut.len(_coconut_case_match_to_3) == 0 else _coconut_match_data_fields(_coconut_case_match_to_3, _ObserveK, '_ObserveK', 0)  #401 (line in Coconut source)
                if _coconut_match_temp_63 is not None:  #401 (line in Coconut source)
                    _coconut_case_match_check_3 = True  #401 (line in Coconut source)
            if _coconut_case_match_check_3 is True:  #401 (line in Coconut source)
                try:  #402 (line in Coconut source)
                    _coconut_tre_check_0 = _succeed is _coconut_recursive_func_2  #402 (line in Coconut source)
                except _coconut.NameError:  #402 (line in Coconut source)
                    _coconut_tre_check_0 = False  #402 (line in Coconut source)
                if _coconut_tre_check_0:  #402 (line in Coconut source)
                    (ok, stack,) = (ok._replace(value=Right(ok.value)), above,)  #402 (line in Coconut source)
                    continue  #402 (line in Coconut source)
                else:  #402 (line in Coconut source)
                    return _coconut_tail_call_of(_succeed)(ok._replace(value=Right(ok.value)), above)  #402 (line in Coconut source)

        if _coconut_case_match_check_3 is False:  #403 (line in Coconut source)
            if TYPE_CHECKING:  #403 (line in Coconut source)
                _coconut_case_match_to_3 = _coconut_case_match_to_3_orig  #403 (line in Coconut source)
                _coconut_match_set_name_report = _coconut_sentinel  #403 (line in Coconut source)
                _coconut_match_set_name_start = _coconut_sentinel  #403 (line in Coconut source)
                _coconut_match_set_name_st = _coconut_sentinel  #403 (line in Coconut source)
                report = _coconut_sentinel  #403 (line in Coconut source)
                start = _coconut_sentinel  #403 (line in Coconut source)
                st = _coconut_sentinel  #403 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_3, _WatchK):  #403 (line in Coconut source)
                _coconut_match_temp_64 = _coconut_case_match_to_3 if _coconut_type(_coconut_case_match_to_3) is _WatchK and _coconut.len(_coconut_case_match_to_3) == 3 else _coconut_match_data_fields(_coconut_case_match_to_3, _WatchK, '_WatchK', 3)  #403 (line in Coconut source)
                if _coconut_match_temp_64 is not None:  #403 (line in Coconut source)
                    _coconut_match_set_name_report = _coconut_match_temp_64[0]  #403 (line in Coconut source)
                    _coconut_match_set_name_start = _coconut_match_temp_64[1]  #403 (line in Coconut source)
                    _coconut_match_set_name_st = _coconut_match_temp_64[2]  #403 (line in Coconut source)
                    _coconut_case_match_check_3 = True  #403 (line in Coconut source)
            if _coconut_case_match_check_3:  #403 (line in Coconut source)
                report = _coconut_match_set_name_report  #403 (line in Coconut source)
                start = _coconut_match_set_name_start  #403 (line in Coconut source)
                st = _coconut_match_set_name_st  #403 (line in Coconut source)
            if _coconut_case_match_check_3 is True:  #403 (line in Coconut source)
                report(st, start, ok)  #404 (line in Coconut source)
                try:  #405 (line in Coconut source)
                    _coconut_tre_check_0 = _succeed is _coconut_recursive_func_2  #405 (line in Coconut source)
                except _coconut.NameError:  #405 (line in Coconut source)
                    _coconut_tre_check_0 = False  #405 (line in Coconut source)
                if _coconut_tre_check_0:  #405 (line in Coconut source)
                    (ok, stack,) = (ok, above,)  #405 (line in Coconut source)
                    continue  #405 (line in Coconut source)
                else:  #405 (line in Coconut source)
                    return _coconut_tail_call_of(_succeed)(ok, above)  #405 (line in Coconut source)



        if _coconut_case_match_check_3 is False:  #332 (line in Coconut source)
            if TYPE_CHECKING:  #332 (line in Coconut source)
                _coconut_case_match_to_3 = _coconut_case_match_to_3_orig  #332 (line in Coconut source)
                if _coconut.isinstance(_coconut_case_match_to_3, _BindK) or _coconut.isinstance(_coconut_case_match_to_3, _MapK) or _coconut.isinstance(_coconut_case_match_to_3, _ThenK) or _coconut.isinstance(_coconut_case_match_to_3, _AltK) or _coconut.isinstance(_coconut_case_match_to_3, _TryK) or _coconut.isinstance(_coconut_case_match_to_3, _RecoverK) or _coconut.isinstance(_coconut_case_match_to_3, _LabelK) or _coconut.isinstance(_coconut_case_match_to_3, _ManyK) or _coconut.isinstance(_coconut_case_match_to_3, _OrElseK) or _coconut.isinstance(_coconut_case_match_to_3, _LookAheadK) or _coconut.isinstance(_coconut_case_match_to_3, _NotFollowedByK) or _coconut.isinstance(_coconut_case_match_to_3, _RecoveringK) or _coconut.isinstance(_coconut_case_match_to_3, _ObserveK) or _coconut.isinstance(_coconut_case_match_to_3, _WatchK):  #332 (line in Coconut source)
                    _coconut.match_already_handled()  #332 (line in Coconut source)
                else:  #332 (line in Coconut source)
                    _coconut.match_must_be_total(_coconut_case_match_to_3)  #332 (line in Coconut source)
                    _coconut.match_unhandled(_coconut_case_match_to_3)  #332 (line in Coconut source)
                try: assert not _coconut.isinstance(frame, (_BindK, _MapK, _ThenK, _AltK, _TryK, _RecoverK, _LabelK, _ManyK, _OrElseK, _LookAheadK, _NotFollowedByK, _RecoveringK, _ObserveK, _WatchK))  #332 (line in Coconut source)
                finally: pass  #332 (line in Coconut source)
        return None  #327 (line in Coconut source)
_coconut_recursive_func_2 = _succeed  #327 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_succeed)  #327 (line in Coconut source)


def _then(hints: _Hints, consumed: bool, stack: _Stack) -> _Stack:  #408 (line in Coconut source)
    """
    The stack for what comes after a parser with these hints. Consecutive
    frames are combined into one, so a long chain of binds takes constant space.
    """  #412 (line in Coconut source)
    if stack and (isinstance)(stack[0], _ThenK):  #413 (line in Coconut source)
        above, rest = stack  #414 (line in Coconut source)
        return (  #415 (line in Coconut source)
            _ThenK(  #416 (line in Coconut source)
                hints if consumed else above.hints | hints, consumed or above.consumed),  #417 (line in Coconut source)
            rest)  #419 (line in Coconut source)
    return (_ThenK(hints, consumed), stack) if hints or consumed else stack  #421 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_then)  #408 (line in Coconut source)


@_coconut_tco  #424 (line in Coconut source)
def _fail(failed: _Failed, stack: _Stack) -> _Reply:  #424 (line in Coconut source)
    while True:  #424 (line in Coconut source)
        if not stack:  #425 (line in Coconut source)
            return failed  #426 (line in Coconut source)
        frame: _Frame = stack[0]  #427 (line in Coconut source)
        above = stack[1]  #428 (line in Coconut source)
        _coconut_case_match_to_4 = frame  #429 (line in Coconut source)
        _coconut_case_match_check_4 = False  # type: _coconut.bool  #430 (line in Coconut source)
        if TYPE_CHECKING:  #430 (line in Coconut source)
            _coconut_case_match_to_4_orig = _coconut_case_match_to_4  #430 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_4, _BindK):  #430 (line in Coconut source)
            _coconut_match_temp_65 = _coconut_case_match_to_4 if _coconut_type(_coconut_case_match_to_4) is _BindK and _coconut.len(_coconut_case_match_to_4) == 1 else _coconut_match_data_fields(_coconut_case_match_to_4, _BindK, '_BindK', 1)  #430 (line in Coconut source)
            if _coconut_match_temp_65 is not None:  #430 (line in Coconut source)
                _coconut_case_match_check_4 = True  #430 (line in Coconut source)
        if _coconut_case_match_check_4 is True:  #430 (line in Coconut source)
            try:  #431 (line in Coconut source)
                _coconut_tre_check_0 = _fail is _coconut_recursive_func_3  #431 (line in Coconut source)
            except _coconut.NameError:  #431 (line in Coconut source)
                _coconut_tre_check_0 = False  #431 (line in Coconut source)
            if _coconut_tre_check_0:  #431 (line in Coconut source)
                (failed, stack,) = (failed, above,)  #431 (line in Coconut source)
                continue  #431 (line in Coconut source)
            else:  #431 (line in Coconut source)
                return _coconut_tail_call_of(_fail)(failed, above)  #431 (line in Coconut source)

        if _coconut_case_match_check_4 is False:  #432 (line in Coconut source)
            if TYPE_CHECKING:  #432 (line in Coconut source)
                _coconut_case_match_to_4 = _coconut_case_match_to_4_orig  #432 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_4, _MapK):  #432 (line in Coconut source)
                _coconut_match_temp_66 = _coconut_case_match_to_4 if _coconut_type(_coconut_case_match_to_4) is _MapK and _coconut.len(_coconut_case_match_to_4) == 1 else _coconut_match_data_fields(_coconut_case_match_to_4, _MapK, '_MapK', 1)  #432 (line in Coconut source)
                if _coconut_match_temp_66 is not None:  #432 (line in Coconut source)
                    _coconut_case_match_check_4 = True  #432 (line in Coconut source)
            if _coconut_case_match_check_4 is True:  #432 (line in Coconut source)
                try:  #433 (line in Coconut source)
                    _coconut_tre_check_0 = _fail is _coconut_recursive_func_3  #433 (line in Coconut source)
                except _coconut.NameError:  #433 (line in Coconut source)
                    _coconut_tre_check_0 = False  #433 (line in Coconut source)
                if _coconut_tre_check_0:  #433 (line in Coconut source)
                    (failed, stack,) = (failed, above,)  #433 (line in Coconut source)
                    continue  #433 (line in Coconut source)
                else:  #433 (line in Coconut source)
                    return _coconut_tail_call_of(_fail)(failed, above)  #433 (line in Coconut source)

        if _coconut_case_match_check_4 is False:  #434 (line in Coconut source)
            if TYPE_CHECKING:  #434 (line in Coconut source)
                _coconut_case_match_to_4 = _coconut_case_match_to_4_orig  #434 (line in Coconut source)
                _coconut_match_set_name_hints = _coconut_sentinel  #434 (line in Coconut source)
                _coconut_match_set_name_consumed = _coconut_sentinel  #434 (line in Coconut source)
                hints = _coconut_sentinel  #434 (line in Coconut source)
                consumed = _coconut_sentinel  #434 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_4, _ThenK):  #434 (line in Coconut source)
                _coconut_match_temp_67 = _coconut_case_match_to_4 if _coconut_type(_coconut_case_match_to_4) is _ThenK and _coconut.len(_coconut_case_match_to_4) == 2 else _coconut_match_data_fields(_coconut_case_match_to_4, _ThenK, '_ThenK', 2)  #434 (line in Coconut source)
                if _coconut_match_temp_67 is not None:  #434 (line in Coconut source)
                    _coconut_match_set_name_hints = _coconut_match_temp_67[0]  #434 (line in Coconut source)
                    _coconut_match_set_name_consumed = _coconut_match_temp_67[1]  #434 (line in Coconut source)
                    _coconut_case_match_check_4 = True  #434 (line in Coconut source)
            if _coconut_case_match_check_4:  #434 (line in Coconut source)
                hints = _coconut_match_set_name_hints  #434 (line in Coconut source)
                consumed = _coconut_match_set_name_consumed  #434 (line in Coconut source)
            if _coconut_case_match_check_4 is True:  #434 (line in Coconut source)
                try:  #435 (line in Coconut source)
                    _coconut_tre_check_0 = _fail is _coconut_recursive_func_3  #435 (line in Coconut source)
                except _coconut.NameError:  #435 (line in Coconut source)
                    _coconut_tre_check_0 = False  #435 (line in Coconut source)
                if _coconut_tre_check_0:  #435 (line in Coconut source)
                    (failed, stack,) = (  #435 (line in Coconut source)
                        failed if failed.consumed  #436 (line in Coconut source)
                        else _Failed(  #437 (line in Coconut source)
                            _with_hints(hints, failed.err), failed.index, failed.state, consumed),  #438 (line in Coconut source)
                        above,)  #440 (line in Coconut source)
                    continue  #435 (line in Coconut source)
                else:  #435 (line in Coconut source)
                    return _coconut_tail_call_of(_fail)(  #435 (line in Coconut source)
                        failed if failed.consumed  #436 (line in Coconut source)
                        else _Failed(  #437 (line in Coconut source)
                            _with_hints(hints, failed.err), failed.index, failed.state, consumed),  #438 (line in Coconut source)
                        above)  #440 (line in Coconut source)

        if _coconut_case_match_check_4 is False:  #442 (line in Coconut source)
            if TYPE_CHECKING:  #442 (line in Coconut source)
                _coconut_case_match_to_4 = _coconut_case_match_to_4_orig  #442 (line in Coconut source)
                _coconut_match_set_name_right = _coconut_sentinel  #442 (line in Coconut source)
                _coconut_match_set_name_start = _coconut_sentinel  #442 (line in Coconut source)
                _coconut_match_set_name_st = _coconut_sentinel  #442 (line in Coconut source)
                right = _coconut_sentinel  #442 (line in Coconut source)
                start = _coconut_sentinel  #442 (line in Coconut source)
                st = _coconut_sentinel  #442 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_4, _AltK):  #442 (line in Coconut source)
                _coconut_match_temp_68 = _coconut_case_match_to_4 if _coconut_type(_coconut_case_match_to_4) is _AltK and _coconut.len(_coconut_case_match_to_4) == 3 else _coconut_match_data_fields(_coconut_case_match_to_4, _AltK, '_AltK', 3)  #442 (line in Coconut source)
                if _coconut_match_temp_68 is not None:  #442 (line in Coconut source)
                    _coconut_match_set_name_right = _coconut_match_temp_68[0]  #442 (line in Coconut source)
                    _coconut_match_set_name_start = _coconut_match_temp_68[1]  #442 (line in Coconut source)
                    _coconut_match_set_name_st = _coconut_match_temp_68[2]  #442 (line in Coconut source)
                    _coconut_case_match_check_4 = True  #442 (line in Coconut source)
            if _coconut_case_match_check_4:  #442 (line in Coconut source)
                right = _coconut_match_set_name_right  #442 (line in Coconut source)
                start = _coconut_match_set_name_start  #442 (line in Coconut source)
                st = _coconut_match_set_name_st  #442 (line in Coconut source)
            if _coconut_case_match_check_4 is True:  #442 (line in Coconut source)
                if failed.consumed:  #443 (line in Coconut source)
                    try:  #444 (line in Coconut source)
                        _coconut_tre_check_0 = _fail is _coconut_recursive_func_3  #444 (line in Coconut source)
                    except _coconut.NameError:  #444 (line in Coconut source)
                        _coconut_tre_check_0 = False  #444 (line in Coconut source)
                    if _coconut_tre_check_0:  #444 (line in Coconut source)
                        (failed, stack,) = (failed, above,)  #444 (line in Coconut source)
                        continue  #444 (line in Coconut source)
                    else:  #444 (line in Coconut source)
                        return _coconut_tail_call_of(_fail)(failed, above)  #444 (line in Coconut source)

                return _coconut_tail_call_of(_parse)(  #445 (line in Coconut source)
                    right,  #446 (line in Coconut source)
                    start,  #447 (line in Coconut source)
                    st, (  #448 (line in Coconut source)
                        _OrElseK(failed.err, failed.index, failed.state, start + st.shift),  #450 (line in Coconut source)
                        above))  #451 (line in Coconut source)
        if _coconut_case_match_check_4 is False:  #454 (line in Coconut source)
            if TYPE_CHECKING:  #454 (line in Coconut source)
                _coconut_case_match_to_4 = _coconut_case_match_to_4_orig  #454 (line in Coconut source)
                _coconut_match_set_name_name = _coconut_sentinel  #454 (line in Coconut source)
                name = _coconut_sentinel  #454 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_4, _LabelK):  #454 (line in Coconut source)
                _coconut_match_temp_69 = _coconut_case_match_to_4 if _coconut_type(_coconut_case_match_to_4) is _LabelK and _coconut.len(_coconut_case_match_to_4) == 1 else _coconut_match_data_fields(_coconut_case_match_to_4, _LabelK, '_LabelK', 1)  #454 (line in Coconut source)
                if _coconut_match_temp_69 is not None:  #454 (line in Coconut source)
                    _coconut_match_set_name_name = _coconut_match_temp_69[0]  #454 (line in Coconut source)
                    _coconut_case_match_check_4 = True  #454 (line in Coconut source)
            if _coconut_case_match_check_4:  #454 (line in Coconut source)
                name = _coconut_match_set_name_name  #454 (line in Coconut source)
            if _coconut_case_match_check_4 is True:  #454 (line in Coconut source)
                try:  #455 (line in Coconut source)
                    _coconut_tre_check_0 = _fail is _coconut_recursive_func_3  #455 (line in Coconut source)
                except _coconut.NameError:  #455 (line in Coconut source)
                    _coconut_tre_check_0 = False  #455 (line in Coconut source)
                if _coconut_tre_check_0:  #455 (line in Coconut source)
                    (failed, stack,) = (  #455 (line in Coconut source)
                        failed if failed.consumed else failed._replace(  #456 (line in Coconut source)
                            err=_relabel(name, failed.err)),  #457 (line in Coconut source)
                        above,)  #459 (line in Coconut source)
                    continue  #455 (line in Coconut source)
                else:  #455 (line in Coconut source)
                    return _coconut_tail_call_of(_fail)(  #455 (line in Coconut source)
                        failed if failed.consumed else failed._replace(  #456 (line in Coconut source)
                            err=_relabel(name, failed.err)),  #457 (line in Coconut source)
                        above)  #459 (line in Coconut source)

        if _coconut_case_match_check_4 is False:  #461 (line in Coconut source)
            if TYPE_CHECKING:  #461 (line in Coconut source)
                _coconut_case_match_to_4 = _coconut_case_match_to_4_orig  #461 (line in Coconut source)
                _coconut_match_set_name_err = _coconut_sentinel  #461 (line in Coconut source)
                _coconut_match_set_name_index = _coconut_sentinel  #461 (line in Coconut source)
                _coconut_match_set_name_st = _coconut_sentinel  #461 (line in Coconut source)
                _coconut_match_set_name_start = _coconut_sentinel  #461 (line in Coconut source)
                err = _coconut_sentinel  #461 (line in Coconut source)
                index = _coconut_sentinel  #461 (line in Coconut source)
                st = _coconut_sentinel  #461 (line in Coconut source)
                start = _coconut_sentinel  #461 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_4, _OrElseK):  #461 (line in Coconut source)
                _coconut_match_temp_70 = _coconut_case_match_to_4 if _coconut_type(_coconut_case_match_to_4) is _OrElseK and _coconut.len(_coconut_case_match_to_4) == 4 else _coconut_match_data_fields(_coconut_case_match_to_4, _OrElseK, '_OrElseK', 4)  #461 (line in Coconut source)
                if _coconut_match_temp_70 is not None:  #461 (line in Coconut source)
                    _coconut_match_set_name_err = _coconut_match_temp_70[0]  #461 (line in Coconut source)
                    _coconut_match_set_name_index = _coconut_match_temp_70[1]  #461 (line in Coconut source)
                    _coconut_match_set_name_st = _coconut_match_temp_70[2]  #461 (line in Coconut source)
                    _coconut_match_set_name_start = _coconut_match_temp_70[3]  #461 (line in Coconut source)
                    _coconut_case_match_check_4 = True  #461 (line in Coconut source)
            if _coconut_case_match_check_4:  #461 (line in Coconut source)
                err = _coconut_match_set_name_err  #461 (line in Coconut source)
                index = _coconut_match_set_name_index  #461 (line in Coconut source)
                st = _coconut_match_set_name_st  #461 (line in Coconut source)
                start = _coconut_match_set_name_start  #461 (line in Coconut source)
            if _coconut_case_match_check_4 is True:  #461 (line in Coconut source)
                further = index + st.shift > failed.index + failed.state.shift  #462 (line in Coconut source)
                try:  #463 (line in Coconut source)
                    _coconut_tre_check_0 = _fail is _coconut_recursive_func_3  #463 (line in Coconut source)
                except _coconut.NameError:  #463 (line in Coconut source)
                    _coconut_tre_check_0 = False  #463 (line in Coconut source)
                if _coconut_tre_check_0:  #463 (line in Coconut source)
                    (failed, stack,) = (  #463 (line in Coconut source)
                        _Failed(  #464 (line in Coconut source)
                            mergeError(failed.err, err) if failed.consumed else _combine(  #465 (line in Coconut source)
                                start, err, failed.err),  #466 (line in Coconut source)
                            index if further else failed.index,  #468 (line in Coconut source)
                            st if further else failed.state,  #469 (line in Coconut source)
                            failed.consumed),  #470 (line in Coconut source)
                        above,)  #472 (line in Coconut source)
                    continue  #463 (line in Coconut source)
                else:  #463 (line in Coconut source)
                    return _coconut_tail_call_of(_fail)(  #463 (line in Coconut source)
                        _Failed(  #464 (line in Coconut source)
                            mergeError(failed.err, err) if failed.consumed else _combine(  #465 (line in Coconut source)
                                start, err, failed.err),  #466 (line in Coconut source)
                            index if further else failed.index,  #468 (line in Coconut source)
                            st if further else failed.state,  #469 (line in Coconut source)
                            failed.consumed),  #470 (line in Coconut source)
                        above)  #472 (line in Coconut source)

        if _coconut_case_match_check_4 is False:  #474 (line in Coconut source)
            if TYPE_CHECKING:  #474 (line in Coconut source)
                _coconut_case_match_to_4 = _coconut_case_match_to_4_orig  #474 (line in Coconut source)
                _coconut_match_set_name_items = _coconut_sentinel  #474 (line in Coconut source)
                _coconut_match_set_name_start = _coconut_sentinel  #474 (line in Coconut source)
                _coconut_match_set_name_st = _coconut_sentinel  #474 (line in Coconut source)
                _coconut_match_set_name_hints = _coconut_sentinel  #474 (line in Coconut source)
                items = _coconut_sentinel  #474 (line in Coconut source)
                start = _coconut_sentinel  #474 (line in Coconut source)
                st = _coconut_sentinel  #474 (line in Coconut source)
                hints = _coconut_sentinel  #474 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_4, _ManyK):  #474 (line in Coconut source)
                _coconut_match_temp_71 = _coconut_case_match_to_4 if _coconut_type(_coconut_case_match_to_4) is _ManyK and _coconut.len(_coconut_case_match_to_4) == 5 else _coconut_match_data_fields(_coconut_case_match_to_4, _ManyK, '_ManyK', 5)  #474 (line in Coconut source)
                if _coconut_match_temp_71 is not None:  #474 (line in Coconut source)
                    _coconut_match_set_name_items = _coconut_match_temp_71[1]  #474 (line in Coconut source)
                    _coconut_match_set_name_start = _coconut_match_temp_71[2]  #474 (line in Coconut source)
                    _coconut_match_set_name_st = _coconut_match_temp_71[3]  #474 (line in Coconut source)
                    _coconut_match_set_name_hints = _coconut_match_temp_71[4]  #474 (line in Coconut source)
                    _coconut_case_match_check_4 = True  #474 (line in Coconut source)
            if _coconut_case_match_check_4:  #474 (line in Coconut source)
                items = _coconut_match_set_name_items  #474 (line in Coconut source)
                start = _coconut_match_set_name_start  #474 (line in Coconut source)
                st = _coconut_match_set_name_st  #474 (line in Coconut source)
                hints = _coconut_match_set_name_hints  #474 (line in Coconut source)
            if _coconut_case_match_check_4 is True:  #474 (line in Coconut source)
                if failed.consumed:  #475 (line in Coconut source)
                    try:  #476 (line in Coconut source)
                        _coconut_tre_check_0 = _fail is _coconut_recursive_func_3  #476 (line in Coconut source)
                    except _coconut.NameError:  #476 (line in Coconut source)
                        _coconut_tre_check_0 = False  #476 (line in Coconut source)
                    if _coconut_tre_check_0:  #476 (line in Coconut source)
                        (failed, stack,) = (failed, above,)  #476 (line in Coconut source)
                        continue  #476 (line in Coconut source)
                    else:  #476 (line in Coconut source)
                        return _coconut_tail_call_of(_fail)(failed, above)  #476 (line in Coconut source)

                return _coconut_tail_call_of(_succeed)(  #477 (line in Coconut source)
                    _Ok(  #478 (line in Coconut source)
                        _pushed(items),  #479 (line in Coconut source)
                        start,  #480 (line in Coconut source)
                        st,  #481 (line in Coconut source)
                        hints | _to_hints(failed.err, start + st.shift),  #482 (line in Coconut source)
                        items != ()),  #483 (line in Coconut source)
                    above)  #485 (line in Coconut source)
        if _coconut_case_match_check_4 is False:  #487 (line in Coconut source)
            if TYPE_CHECKING:  #487 (line in Coconut source)
                _coconut_case_match_to_4 = _coconut_case_match_to_4_orig  #487 (line in Coconut source)
                _coconut_match_set_name_start = _coconut_sentinel  #487 (line in Coconut source)
                _coconut_match_set_name_st = _coconut_sentinel  #487 (line in Coconut source)
                start = _coconut_sentinel  #487 (line in Coconut source)
                st = _coconut_sentinel  #487 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_4, _TryK):  #487 (line in Coconut source)
                _coconut_match_temp_72 = _coconut_case_match_to_4 if _coconut_type(_coconut_case_match_to_4) is _TryK and _coconut.len(_coconut_case_match_to_4) == 2 else _coconut_match_data_fields(_coconut_case_match_to_4, _TryK, '_TryK', 2)  #487 (line in Coconut source)
                if _coconut_match_temp_72 is not None:  #487 (line in Coconut source)
                    _coconut_match_set_name_start = _coconut_match_temp_72[0]  #487 (line in Coconut source)
                    _coconut_match_set_name_st = _coconut_match_temp_72[1]  #487 (line in Coconut source)
                    _coconut_case_match_check_4 = True  #487 (line in Coconut source)
            if _coconut_case_match_check_4:  #487 (line in Coconut source)
                start = _coconut_match_set_name_start  #487 (line in Coconut source)
                st = _coconut_match_set_name_st  #487 (line in Coconut source)
            if _coconut_case_match_check_4 is True:  #487 (line in Coconut source)
                try:  #488 (line in Coconut source)
                    _coconut_tre_check_0 = _fail is _coconut_recursive_func_3  #488 (line in Coconut source)
                except _coconut.NameError:  #488 (line in Coconut source)
                    _coconut_tre_check_0 = False  #488 (line in Coconut source)
                if _coconut_tre_check_0:  #488 (line in Coconut source)
                    (failed, stack,) = (_Failed(failed.err, start, st, False), above,)  #488 (line in Coconut source)
                    continue  #488 (line in Coconut source)
                else:  #488 (line in Coconut source)
                    return _coconut_tail_call_of(_fail)(_Failed(failed.err, start, st, False), above)  #488 (line in Coconut source)

        if _coconut_case_match_check_4 is False:  #489 (line in Coconut source)
            if TYPE_CHECKING:  #489 (line in Coconut source)
                _coconut_case_match_to_4 = _coconut_case_match_to_4_orig  #489 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_4, _LookAheadK):  #489 (line in Coconut source)
                _coconut_match_temp_73 = _coconut_case_match_to_4 if _coconut_type(_coconut_case_match_to_4) is _LookAheadK and _coconut.len(_coconut_case_match_to_4) == 2 else _coconut_match_data_fields(_coconut_case_match_to_4, _LookAheadK, '_LookAheadK', 2)  #489 (line in Coconut source)
                if _coconut_match_temp_73 is not None:  #489 (line in Coconut source)
                    _coconut_case_match_check_4 = True  #489 (line in Coconut source)
            if _coconut_case_match_check_4 is True:  #489 (line in Coconut source)
                try:  #490 (line in Coconut source)
                    _coconut_tre_check_0 = _fail is _coconut_recursive_func_3  #490 (line in Coconut source)
                except _coconut.NameError:  #490 (line in Coconut source)
                    _coconut_tre_check_0 = False  #490 (line in Coconut source)
                if _coconut_tre_check_0:  #490 (line in Coconut source)
                    (failed, stack,) = (failed, above,)  #490 (line in Coconut source)
                    continue  #490 (line in Coconut source)
                else:  #490 (line in Coconut source)
                    return _coconut_tail_call_of(_fail)(failed, above)  #490 (line in Coconut source)

        if _coconut_case_match_check_4 is False:  #491 (line in Coconut source)
            if TYPE_CHECKING:  #491 (line in Coconut source)
                _coconut_case_match_to_4 = _coconut_case_match_to_4_orig  #491 (line in Coconut source)
                _coconut_match_set_name_start = _coconut_sentinel  #491 (line in Coconut source)
                _coconut_match_set_name_st = _coconut_sentinel  #491 (line in Coconut source)
                start = _coconut_sentinel  #491 (line in Coconut source)
                st = _coconut_sentinel  #491 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_4, _NotFollowedByK):  #491 (line in Coconut source)
                _coconut_match_temp_74 = _coconut_case_match_to_4 if _coconut_type(_coconut_case_match_to_4) is _NotFollowedByK and _coconut.len(_coconut_case_match_to_4) == 2 else _coconut_match_data_fields(_coconut_case_match_to_4, _NotFollowedByK, '_NotFollowedByK', 2)  #491 (line in Coconut source)
                if _coconut_match_temp_74 is not None:  #491 (line in Coconut source)
                    _coconut_match_set_name_start = _coconut_match_temp_74[0]  #491 (line in Coconut source)
                    _coconut_match_set_name_st = _coconut_match_temp_74[1]  #491 (line in Coconut source)
                    _coconut_case_match_check_4 = True  #491 (line in Coconut source)
            if _coconut_case_match_check_4:  #491 (line in Coconut source)
                start = _coconut_match_set_name_start  #491 (line in Coconut source)
                st = _coconut_match_set_name_st  #491 (line in Coconut source)
            if _coconut_case_match_check_4 is True:  #491 (line in Coconut source)
                return _coconut_tail_call_of(_succeed)(_Ok((), start, st, _no_hints, False), above)  #492 (line in Coconut source)
        if _coconut_case_match_check_4 is False:  #493 (line in Coconut source)
            if TYPE_CHECKING:  #493 (line in Coconut source)
                _coconut_case_match_to_4 = _coconut_case_match_to_4_orig  #493 (line in Coconut source)
                _coconut_match_set_name_handler = _coconut_sentinel  #493 (line in Coconut source)
                handler = _coconut_sentinel  #493 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_4, _RecoverK):  #493 (line in Coconut source)
                _coconut_match_temp_75 = _coconut_case_match_to_4 if _coconut_type(_coconut_case_match_to_4) is _RecoverK and _coconut.len(_coconut_case_match_to_4) == 1 else _coconut_match_data_fields(_coconut_case_match_to_4, _RecoverK, '_RecoverK', 1)  #493 (line in Coconut source)
                if _coconut_match_temp_75 is not None:  #493 (line in Coconut source)
                    _coconut_match_set_name_handler = _coconut_match_temp_75[0]  #493 (line in Coconut source)
                    _coconut_case_match_check_4 = True  #493 (line in Coconut source)
            if _coconut_case_match_check_4:  #493 (line in Coconut source)
                handler = _coconut_match_set_name_handler  #493 (line in Coconut source)
            if _coconut_case_match_check_4 is True:  #493 (line in Coconut source)
                return _coconut_tail_call_of(_parse)(  #494 (line in Coconut source)
                    asParsec(handler(failed.err)),  #495 (line in Coconut source)
                    failed.index,  #496 (line in Coconut source)
                    failed.state,  #497 (line in Coconut source)
                    (_RecoveringK(failed), above))  #498 (line in Coconut source)
        if _coconut_case_match_check_4 is False:  #500 (line in Coconut source)
            if TYPE_CHECKING:  #500 (line in Coconut source)
                _coconut_case_match_to_4 = _coconut_case_match_to_4_orig  #500 (line in Coconut source)
                _coconut_match_set_name_first = _coconut_sentinel  #500 (line in Coconut source)
                first = _coconut_sentinel  #500 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_4, _RecoveringK):  #500 (line in Coconut source)
                _coconut_match_temp_76 = _coconut_case_match_to_4 if _coconut_type(_coconut_case_match_to_4) is _RecoveringK and _coconut.len(_coconut_case_match_to_4) == 1 else _coconut_match_data_fields(_coconut_case_match_to_4, _RecoveringK, '_RecoveringK', 1)  #500 (line in Coconut source)
                if _coconut_match_temp_76 is not None:  #500 (line in Coconut source)
                    _coconut_match_set_name_first = _coconut_match_temp_76[0]  #500 (line in Coconut source)
                    _coconut_case_match_check_4 = True  #500 (line in Coconut source)
            if _coconut_case_match_check_4:  #500 (line in Coconut source)
                first = _coconut_match_set_name_first  #500 (line in Coconut source)
            if _coconut_case_match_check_4 is True:  #500 (line in Coconut source)
                try:  #501 (line in Coconut source)
                    _coconut_tre_check_0 = _fail is _coconut_recursive_func_3  #501 (line in Coconut source)
                except _coconut.NameError:  #501 (line in Coconut source)
                    _coconut_tre_check_0 = False  #501 (line in Coconut source)
                if _coconut_tre_check_0:  #501 (line in Coconut source)
                    (failed, stack,) = (first, above,)  #501 (line in Coconut source)
                    continue  #501 (line in Coconut source)
                else:  #501 (line in Coconut source)
                    return _coconut_tail_call_of(_fail)(first, above)  #501 (line in Coconut source)

        if _coconut_case_match_check_4 is False:  #502 (line in Coconut source)
            if TYPE_CHECKING:  #502 (line in Coconut source)
                _coconut_case_match_to_4 = _coconut_case_match_to_4_orig  #502 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_4, _ObserveK):  #502 (line in Coconut source)
                _coconut_match_temp_77 = _coconut_case_match_to_4 if _coconut_type(_coconut_case_match_to_4) is _ObserveK and _coconut.len(_coconut_case_match_to_4) == 0 else _coconut_match_data_fields(_coconut_case_match_to_4, _ObserveK, '_ObserveK', 0)  #502 (line in Coconut source)
                if _coconut_match_temp_77 is not None:  #502 (line in Coconut source)
                    _coconut_case_match_check_4 = True  #502 (line in Coconut source)
            if _coconut_case_match_check_4 is True:  #502 (line in Coconut source)
                return _coconut_tail_call_of(_succeed)(  #503 (line in Coconut source)
                    _Ok(  #504 (line in Coconut source)
                        Left(failed.err),  #505 (line in Coconut source)
                        failed.index,  #506 (line in Coconut source)
                        failed.state,  #507 (line in Coconut source)
                        _no_hints if failed.consumed else _to_hints(  #508 (line in Coconut source)
                            failed.err, failed.index + failed.state.shift),  #509 (line in Coconut source)
                        failed.consumed),  #511 (line in Coconut source)
                    above)  #513 (line in Coconut source)
        if _coconut_case_match_check_4 is False:  #515 (line in Coconut source)
            if TYPE_CHECKING:  #515 (line in Coconut source)
                _coconut_case_match_to_4 = _coconut_case_match_to_4_orig  #515 (line in Coconut source)
                _coconut_match_set_name_report = _coconut_sentinel  #515 (line in Coconut source)
                _coconut_match_set_name_start = _coconut_sentinel  #515 (line in Coconut source)
                _coconut_match_set_name_st = _coconut_sentinel  #515 (line in Coconut source)
                report = _coconut_sentinel  #515 (line in Coconut source)
                start = _coconut_sentinel  #515 (line in Coconut source)
                st = _coconut_sentinel  #515 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_4, _WatchK):  #515 (line in Coconut source)
                _coconut_match_temp_78 = _coconut_case_match_to_4 if _coconut_type(_coconut_case_match_to_4) is _WatchK and _coconut.len(_coconut_case_match_to_4) == 3 else _coconut_match_data_fields(_coconut_case_match_to_4, _WatchK, '_WatchK', 3)  #515 (line in Coconut source)
                if _coconut_match_temp_78 is not None:  #515 (line in Coconut source)
                    _coconut_match_set_name_report = _coconut_match_temp_78[0]  #515 (line in Coconut source)
                    _coconut_match_set_name_start = _coconut_match_temp_78[1]  #515 (line in Coconut source)
                    _coconut_match_set_name_st = _coconut_match_temp_78[2]  #515 (line in Coconut source)
                    _coconut_case_match_check_4 = True  #515 (line in Coconut source)
            if _coconut_case_match_check_4:  #515 (line in Coconut source)
                report = _coconut_match_set_name_report  #515 (line in Coconut source)
                start = _coconut_match_set_name_start  #515 (line in Coconut source)
                st = _coconut_match_set_name_st  #515 (line in Coconut source)
            if _coconut_case_match_check_4 is True:  #515 (line in Coconut source)
                report(st, start, failed)  #516 (line in Coconut source)
                try:  #517 (line in Coconut source)
                    _coconut_tre_check_0 = _fail is _coconut_recursive_func_3  #517 (line in Coconut source)
                except _coconut.NameError:  #517 (line in Coconut source)
                    _coconut_tre_check_0 = False  #517 (line in Coconut source)
                if _coconut_tre_check_0:  #517 (line in Coconut source)
                    (failed, stack,) = (failed, above,)  #517 (line in Coconut source)
                    continue  #517 (line in Coconut source)
                else:  #517 (line in Coconut source)
                    return _coconut_tail_call_of(_fail)(failed, above)  #517 (line in Coconut source)



        if _coconut_case_match_check_4 is False:  #429 (line in Coconut source)
            if TYPE_CHECKING:  #429 (line in Coconut source)
                _coconut_case_match_to_4 = _coconut_case_match_to_4_orig  #429 (line in Coconut source)
                if _coconut.isinstance(_coconut_case_match_to_4, _BindK) or _coconut.isinstance(_coconut_case_match_to_4, _MapK) or _coconut.isinstance(_coconut_case_match_to_4, _ThenK) or _coconut.isinstance(_coconut_case_match_to_4, _AltK) or _coconut.isinstance(_coconut_case_match_to_4, _LabelK) or _coconut.isinstance(_coconut_case_match_to_4, _OrElseK) or _coconut.isinstance(_coconut_case_match_to_4, _ManyK) or _coconut.isinstance(_coconut_case_match_to_4, _TryK) or _coconut.isinstance(_coconut_case_match_to_4, _LookAheadK) or _coconut.isinstance(_coconut_case_match_to_4, _NotFollowedByK) or _coconut.isinstance(_coconut_case_match_to_4, _RecoverK) or _coconut.isinstance(_coconut_case_match_to_4, _RecoveringK) or _coconut.isinstance(_coconut_case_match_to_4, _ObserveK) or _coconut.isinstance(_coconut_case_match_to_4, _WatchK):  #429 (line in Coconut source)
                    _coconut.match_already_handled()  #429 (line in Coconut source)
                else:  #429 (line in Coconut source)
                    _coconut.match_must_be_total(_coconut_case_match_to_4)  #429 (line in Coconut source)
                    _coconut.match_unhandled(_coconut_case_match_to_4)  #429 (line in Coconut source)
                try: assert not _coconut.isinstance(frame, (_BindK, _MapK, _ThenK, _AltK, _LabelK, _OrElseK, _ManyK, _TryK, _LookAheadK, _NotFollowedByK, _RecoverK, _RecoveringK, _ObserveK, _WatchK))  #429 (line in Coconut source)
                finally: pass  #429 (line in Coconut source)
        return None  #424 (line in Coconut source)
_coconut_recursive_func_3 = _fail  #424 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_fail)  #424 (line in Coconut source)


def _to_hints(err: ParseError, offset: int) -> _Hints:  #520 (line in Coconut source)
    return err.expected if (isinstance)(err, TrivialError) and err.offset == offset else _no_hints  #521 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_to_hints)  #520 (line in Coconut source)


@_coconut_tco  #524 (line in Coconut source)
def _with_hints(hints: _Hints, err: ParseError) -> ParseError:  #524 (line in Coconut source)
    if hints and (isinstance)(err, TrivialError):  #527 (line in Coconut source)
        return _coconut_tail_call_of(err._replace)(expected=err.expected | hints)  #526 (line in Coconut source)
    return err  #527 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_with_hints)  #524 (line in Coconut source)


@_coconut_tco  #532 (line in Coconut source)
def _relabel(name: str, err: ParseError) -> ParseError:  #532 (line in Coconut source)
    if (isinstance)(err, TrivialError):  #535 (line in Coconut source)
        return _coconut_tail_call_of(err._replace)(expected=_coconut.frozenset([Label(name)]) if name else _no_hints)  #534 (line in Coconut source)
    return err  #535 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_relabel)  #532 (line in Coconut source)


@_coconut_tco  #540 (line in Coconut source)
def _combine(start: int, e1: ParseError, e2: ParseError) -> ParseError:  #540 (line in Coconut source)
    """
    Combines the errors of two alternatives that failed without consuming
    input. One that failed where they started wins over one that failed
    later (which only happens if it was wrapped in try_).
    """  #545 (line in Coconut source)
    _coconut_case_match_to_5 = (e1, e2)  #546 (line in Coconut source)
    _coconut_case_match_check_5 = False  # type: _coconut.bool  #547 (line in Coconut source)
    if TYPE_CHECKING:  #547 (line in Coconut source)
        _coconut_case_match_to_5_orig = _coconut_case_match_to_5  #547 (line in Coconut source)
        _coconut_match_set_name_o1 = _coconut_sentinel  #547 (line in Coconut source)
        _coconut_match_set_name_o2 = _coconut_sentinel  #547 (line in Coconut source)
        o1 = _coconut_sentinel  #547 (line in Coconut source)
        o2 = _coconut_sentinel  #547 (line in Coconut source)
    if ((_coconut.isinstance(_coconut_case_match_to_5, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_5, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_5, _coconut.abc.Sequence))) and (_coconut.len(_coconut_case_match_to_5) == 2):  #547 (line in Coconut source)
        _coconut_match_temp_79 = _coconut_case_match_to_5[0]  #547 (line in Coconut source)
        _coconut_match_temp_80 = _coconut_case_match_to_5[1]  #547 (line in Coconut source)
        if (_coconut.isinstance(_coconut_match_temp_79, TrivialError)) and (_coconut.isinstance(_coconut_match_temp_80, TrivialError)):  #547 (line in Coconut source)
            _coconut_match_temp_81 = _coconut_match_fields(_coconut_match_temp_79, TrivialError, 'TrivialError', 3)  # type: _coconut_matched_fields  #547 (line in Coconut source)
            _coconut_match_temp_82 = _coconut_match_fields(_coconut_match_temp_80, TrivialError, 'TrivialError', 3)  # type: _coconut_matched_fields  #547 (line in Coconut source)
            if (_coconut_match_temp_81 is not None) and (_coconut_match_temp_82 is not None):  #547 (line in Coconut source)
                _coconut_match_set_name_o1 = _coconut_match_temp_81[0]  #547 (line in Coconut source)
                _coconut_match_set_name_o2 = _coconut_match_temp_82[0]  #547 (line in Coconut source)
                _coconut_case_match_check_5 = True  #547 (line in Coconut source)
    if _coconut_case_match_check_5:  #547 (line in Coconut source)
        o1 = _coconut_match_set_name_o1  #547 (line in Coconut source)
        o2 = _coconut_match_set_name_o2  #547 (line in Coconut source)
    if _coconut_case_match_check_5 and not (o1 == start < o2):  #547 (line in Coconut source)
        _coconut_case_match_check_5 = False  #547 (line in Coconut source)
    if _coconut_case_match_check_5 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_case_match_to_5, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_5, _coconut.list)) and _coconut.isinstance(_coconut_case_match_to_5, _coconut.str_like_types)):  #547 (line in Coconut source)
        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case (TrivialError(o1, _, _), TrivialError(o2, _, _)) if o1 == start < o2:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #547 (line in Coconut source)
    if _coconut_case_match_check_5 is True:  #547 (line in Coconut source)
        if TYPE_CHECKING:  #547 (line in Coconut source)
            assert o1 == start < o2  #547 (line in Coconut source)
        return e1  #548 (line in Coconut source)
    if _coconut_case_match_check_5 is False:  #549 (line in Coconut source)
        if TYPE_CHECKING:  #549 (line in Coconut source)
            _coconut_case_match_to_5 = _coconut_case_match_to_5_orig  #549 (line in Coconut source)
            _coconut_match_set_name_o1 = _coconut_sentinel  #549 (line in Coconut source)
            _coconut_match_set_name_o2 = _coconut_sentinel  #549 (line in Coconut source)
            o1 = _coconut_sentinel  #549 (line in Coconut source)
            o2 = _coconut_sentinel  #549 (line in Coconut source)
        if ((_coconut.isinstance(_coconut_case_match_to_5, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_5, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_5, _coconut.abc.Sequence))) and (_coconut.len(_coconut_case_match_to_5) == 2):  #549 (line in Coconut source)
            _coconut_match_temp_83 = _coconut_case_match_to_5[0]  #549 (line in Coconut source)
            _coconut_match_temp_84 = _coconut_case_match_to_5[1]  #549 (line in Coconut source)
            if (_coconut.isinstance(_coconut_match_temp_83, TrivialError)) and (_coconut.isinstance(_coconut_match_temp_84, TrivialError)):  #549 (line in Coconut source)
                _coconut_match_temp_85 = _coconut_match_fields(_coconut_match_temp_83, TrivialError, 'TrivialError', 3)  # type: _coconut_matched_fields  #549 (line in Coconut source)
                _coconut_match_temp_86 = _coconut_match_fields(_coconut_match_temp_84, TrivialError, 'TrivialError', 3)  # type: _coconut_matched_fields  #549 (line in Coconut source)
                if (_coconut_match_temp_85 is not None) and (_coconut_match_temp_86 is not None):  #549 (line in Coconut source)
                    _coconut_match_set_name_o1 = _coconut_match_temp_85[0]  #549 (line in Coconut source)
                    _coconut_match_set_name_o2 = _coconut_match_temp_86[0]  #549 (line in Coconut source)
                    _coconut_case_match_check_5 = True  #549 (line in Coconut source)
        if _coconut_case_match_check_5:  #549 (line in Coconut source)
            o1 = _coconut_match_set_name_o1  #549 (line in Coconut source)
            o2 = _coconut_match_set_name_o2  #549 (line in Coconut source)
        if _coconut_case_match_check_5 and not (o2 == start < o1):  #549 (line in Coconut source)
            _coconut_case_match_check_5 = False  #549 (line in Coconut source)
        if _coconut_case_match_check_5 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_case_match_to_5, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_5, _coconut.list)) and _coconut.isinstance(_coconut_case_match_to_5, _coconut.str_like_types)):  #549 (line in Coconut source)
            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case (TrivialError(o1, _, _), TrivialError(o2, _, _)) if o2 == start < o1:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #549 (line in Coconut source)
        if _coconut_case_match_check_5 is True:  #549 (line in Coconut source)
            if TYPE_CHECKING:  #549 (line in Coconut source)
                assert o2 == start < o1  #549 (line in Coconut source)
            return e2  #550 (line in Coconut source)
    if _coconut_case_match_check_5 is False:  #551 (line in Coconut source)
        return _coconut_tail_call_of(mergeError)(e2, e1)  #552 (line in Coconut source)


# Running parsers:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_combine)  #540 (line in Coconut source)


_coconut_typevar_A_3 = _coconut.typing.TypeVar("_coconut_typevar_A_3", infer_variance=True)  #558 (line in Coconut source)

def runParser(p: Parsec[_coconut_typevar_A_3], name: str, inp: T.Any) -> Either[ParseErrorBundle, _coconut_typevar_A_3]:  #558 (line in Coconut source)
    """
    runParser :: Parsec e s a -> String -> s -> Either (ParseErrorBundle s e) a
    -- runs a parser on the input from the file (or whatever else) name
    """  #562 (line in Coconut source)
    return runParser_(p, initialState(name, inp))[1]  #563 (line in Coconut source)


#: parse :: Parsec e s a -> String -> s -> Either (ParseErrorBundle s e) a
if not TYPE_CHECKING: _coconut_lazy_annotate_def(runParser)  #558 (line in Coconut source)


parse = runParser  #567 (line in Coconut source)


_coconut_typevar_A_4 = _coconut.typing.TypeVar("_coconut_typevar_A_4", infer_variance=True)  #570 (line in Coconut source)

def runParser_(p: Parsec[_coconut_typevar_A_4], state: State) -> (_coconut.typing.Tuple[State, Either[ParseErrorBundle, _coconut_typevar_A_4]]):  #570 (line in Coconut source)
    """
    runParser' :: Parsec e s a -> State s e -> (State s e, Either (ParseErrorBundle s e) a)
    -- starts from any state, and also returns the final one
    """  #574 (line in Coconut source)
    _coconut_where_start_0 = _from_state(state)  #576 (line in Coconut source)
    _coconut_where_reply_0 = _parse(asParsec(p), 0, _coconut_where_start_0, ())  #577 (line in Coconut source)


    return (_state(_coconut_where_reply_0.state, _coconut_where_reply_0.index), _result(_coconut_where_reply_0, state.statePosState))  #575 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(runParser_)  #570 (line in Coconut source)


if TYPE_CHECKING:  #580 (line in Coconut source)
    @_coconut_tco  #580 (line in Coconut source)
    def _result(reply: _Reply, pst: PosState) -> Either[ParseErrorBundle, T.Any]:  #580 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_0() -> None:  #580 (line in Coconut source)
            if _coconut.isinstance(reply, _Failed) or _coconut.isinstance(reply, _Ok):  #580 (line in Coconut source)
                pass  #580 (line in Coconut source)
            else:  #580 (line in Coconut source)
                _coconut.match_must_be_total(reply)  #580 (line in Coconut source)
        if _coconut.isinstance(reply, _Failed):  #582 (line in Coconut source)
            err = reply.err  #582 (line in Coconut source)
            _coconut_case_st_0 = reply.state  #582 (line in Coconut source)
            return Left(_bundle([err,] + _coconut_case_st_0.errors, pst))  #582 (line in Coconut source)
        if _coconut.isinstance(reply, _Ok):  #583 (line in Coconut source)
            _coconut_case_st_1 = reply.state  #583 (line in Coconut source)
            if _coconut_case_st_1.errors:  #583 (line in Coconut source)
                return Left(_bundle(_coconut_case_st_1.errors, pst))  #583 (line in Coconut source)
        if _coconut.isinstance(reply, _Ok):  #584 (line in Coconut source)
            x = reply.value  #584 (line in Coconut source)
            return Right(x)  #584 (line in Coconut source)


        raise _coconut.NotImplementedError  #580 (line in Coconut source)
else:  #580 (line in Coconut source)
    @_coconut_tco  #580 (line in Coconut source)
    @_coconut_match_params('1 reply, pst', {"reply": '_Reply', "pst": 'PosState', "return": 'Either[ParseErrorBundle, T.Any]'})  #581 (line in Coconut source)
    def _result(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #580 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #580 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #580 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #580 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #580 (line in Coconut source)
        if not _coconut_match_check_1:  #582 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #582 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("pst" in _coconut_match_kwargs)):  #582 (line in Coconut source)
                _coconut_match_temp_87 = _coconut_match_args[0]  #582 (line in Coconut source)
                _coconut_match_temp_88 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("pst")  #582 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_87, _Failed):  #582 (line in Coconut source)
                    _coconut_match_temp_89 = _coconut_match_temp_87 if _coconut_type(_coconut_match_temp_87) is _Failed and _coconut.len(_coconut_match_temp_87) == 4 else _coconut_match_data_fields(_coconut_match_temp_87, _Failed, '_Failed', 4)  #582 (line in Coconut source)
                    _coconut_match_set_name_pst = _coconut_match_temp_88  #582 (line in Coconut source)
                    if _coconut_match_temp_89 is not None:  #582 (line in Coconut source)
                        _coconut_match_set_name_err = _coconut_match_temp_89[0]  #582 (line in Coconut source)
                        _coconut_match_set_name_st = _coconut_match_temp_89[2]  #582 (line in Coconut source)
                        if not _coconut_match_kwargs:  #582 (line in Coconut source)
                            _coconut_match_check_1 = True  #582 (line in Coconut source)
            if _coconut_match_check_1:  #582 (line in Coconut source)
                err = _coconut_match_set_name_err  #582 (line in Coconut source)
                st = _coconut_match_set_name_st  #582 (line in Coconut source)
                pst = _coconut_match_set_name_pst  #582 (line in Coconut source)

                return _coconut_tail_call_of(Left)(_bundle([err,] + st.errors, pst))  #582 (line in Coconut source)

        if not _coconut_match_check_1:  #583 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #583 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("pst" in _coconut_match_kwargs)):  #583 (line in Coconut source)
                _coconut_match_temp_90 = _coconut_match_args[0]  #583 (line in Coconut source)
                _coconut_match_temp_91 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("pst")  #583 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_90, _Ok):  #583 (line in Coconut source)
                    _coconut_match_temp_92 = _coconut_match_temp_90 if _coconut_type(_coconut_match_temp_90) is _Ok and _coconut.len(_coconut_match_temp_90) == 5 else _coconut_match_data_fields(_coconut_match_temp_90, _Ok, '_Ok', 5)  #583 (line in Coconut source)
                    _coconut_match_set_name_pst = _coconut_match_temp_91  #583 (line in Coconut source)
                    if _coconut_match_temp_92 is not None:  #583 (line in Coconut source)
                        _coconut_match_set_name_st = _coconut_match_temp_92[2]  #583 (line in Coconut source)
                        if not _coconut_match_kwargs:  #583 (line in Coconut source)
                            _coconut_match_check_1 = True  #583 (line in Coconut source)
            if _coconut_match_check_1:  #583 (line in Coconut source)
                st = _coconut_match_set_name_st  #583 (line in Coconut source)
                pst = _coconut_match_set_name_pst  #583 (line in Coconut source)
                if st.errors:  #583 (line in Coconut source)

                    return _coconut_tail_call_of(Left)(_bundle(st.errors, pst))  #583 (line in Coconut source)
                else:  #583 (line in Coconut source)
                    _coconut_match_check_1 = False  #583 (line in Coconut source)

        if not _coconut_match_check_1:  #584 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #584 (line in Coconut source)
            if _coconut_match_args_len == 2:  #584 (line in Coconut source)
                _coconut_match_temp_93 = _coconut_match_args[0]  #584 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_93, _Ok):  #584 (line in Coconut source)
                    _coconut_match_temp_94 = _coconut_match_temp_93 if _coconut_type(_coconut_match_temp_93) is _Ok and _coconut.len(_coconut_match_temp_93) == 5 else _coconut_match_data_fields(_coconut_match_temp_93, _Ok, '_Ok', 5)  #584 (line in Coconut source)
                    if _coconut_match_temp_94 is not None:  #584 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_94[0]  #584 (line in Coconut source)
                        if not _coconut_match_kwargs:  #584 (line in Coconut source)
                            _coconut_match_check_1 = True  #584 (line in Coconut source)
            if _coconut_match_check_1:  #584 (line in Coconut source)
                x = _coconut_match_set_name_x  #584 (line in Coconut source)

                return _coconut_tail_call_of(Right)(x)  #584 (line in Coconut source)



        if _coconut_match_check_1 is False:  #580 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _result:', _coconut_match_args, _coconut_match_kwargs)  #580 (line in Coconut source)




@_coconut_tco  #587 (line in Coconut source)
def _bundle(errors: T.List[ParseError], pst: PosState) -> ParseErrorBundle:  #587 (line in Coconut source)
    return _coconut_tail_call_of(ParseErrorBundle)(fromList(sorted(errors, key=errorOffset)), pst)  #588 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_bundle)  #587 (line in Coconut source)


_coconut_typevar_A_5 = _coconut.typing.TypeVar("_coconut_typevar_A_5", infer_variance=True)  #591 (line in Coconut source)

@_coconut_tco  #591 (line in Coconut source)
def parseMaybe(p: Parsec[_coconut_typevar_A_5], inp: T.Any) -> Maybe[_coconut_typevar_A_5]:  #591 (line in Coconut source)
    """
    parseMaybe :: Parsec e s a -> s -> Maybe a
    -- p has to parse all of the input
    """  #595 (line in Coconut source)
    _coconut_case_match_to_6 = parse(asParsec(p).__bind__(lambda x: eof.__fmap__(const(x))), "", inp)  #596 (line in Coconut source)
    _coconut_case_match_check_6 = False  # type: _coconut.bool  #597 (line in Coconut source)
    if TYPE_CHECKING:  #597 (line in Coconut source)
        _coconut_case_match_to_6_orig = _coconut_case_match_to_6  #597 (line in Coconut source)
        _coconut_match_set_name_x = _coconut_sentinel  #597 (line in Coconut source)
        x = _coconut_sentinel  #597 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_6, Right):  #597 (line in Coconut source)
        _coconut_match_temp_95 = _coconut_match_fields(_coconut_case_match_to_6, Right, 'Right', 1)  # type: _coconut_matched_fields  #597 (line in Coconut source)
        if _coconut_match_temp_95 is not None:  #597 (line in Coconut source)
            _coconut_match_set_name_x = _coconut_match_temp_95[0]  #597 (line in Coconut source)
            _coconut_case_match_check_6 = True  #597 (line in Coconut source)
    if _coconut_case_match_check_6:  #597 (line in Coconut source)
        x = _coconut_match_set_name_x  #597 (line in Coconut source)
    if _coconut_case_match_check_6 is True:  #597 (line in Coconut source)
        return _coconut_tail_call_of(Just)(x)  #597 (line in Coconut source)
    if _coconut_case_match_check_6 is False:  #598 (line in Coconut source)
        if TYPE_CHECKING:  #598 (line in Coconut source)
            _coconut_case_match_to_6 = _coconut_case_match_to_6_orig  #598 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_6, Left):  #598 (line in Coconut source)
            _coconut_match_temp_96 = _coconut_match_fields(_coconut_case_match_to_6, Left, 'Left', 1)  # type: _coconut_matched_fields  #598 (line in Coconut source)
            if _coconut_match_temp_96 is not None:  #598 (line in Coconut source)
                _coconut_case_match_check_6 = True  #598 (line in Coconut source)
        if _coconut_case_match_check_6 is True:  #598 (line in Coconut source)
            return nothing  #598 (line in Coconut source)


    if _coconut_case_match_check_6 is False:  #596 (line in Coconut source)
        if TYPE_CHECKING:  #596 (line in Coconut source)
            _coconut_case_match_to_6 = _coconut_case_match_to_6_orig  #596 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_6, _coconut.unhandled_data_type(Right, 1)[0] or Right) or _coconut.isinstance(_coconut_case_match_to_6, _coconut.unhandled_data_type(Left, 1)[0] or Left):  #596 (line in Coconut source)
                _coconut.match_already_handled()  #596 (line in Coconut source)
            else:  #596 (line in Coconut source)
                _coconut.match_must_be_total(_coconut_case_match_to_6)  #596 (line in Coconut source)
                _coconut.match_unhandled(_coconut_case_match_to_6)  #596 (line in Coconut source)

    raise _coconut_MatchError('return match parse(asParsec(p).__bind__(x => eof.__fmap__(const(x))), "", inp):', _coconut_case_match_to_6)  #596 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(parseMaybe)  #591 (line in Coconut source)


@_coconut_tco  #601 (line in Coconut source)
def parseTest(p: Parsec[T.Any], inp: T.Any) -> IO[Unit]:  #601 (line in Coconut source)
    """
    parseTest :: (ShowErrorComponent e, Show a, ...) => Parsec e s a -> s -> IO ()
    -- prints the result, or the error
    """  #605 (line in Coconut source)
    _coconut_case_match_to_7 = parse(p, "", inp)  #606 (line in Coconut source)
    _coconut_case_match_check_7 = False  # type: _coconut.bool  #607 (line in Coconut source)
    if TYPE_CHECKING:  #607 (line in Coconut source)
        _coconut_case_match_to_7_orig = _coconut_case_match_to_7  #607 (line in Coconut source)
        _coconut_match_set_name_x = _coconut_sentinel  #607 (line in Coconut source)
        x = _coconut_sentinel  #607 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_7, Right):  #607 (line in Coconut source)
        _coconut_match_temp_97 = _coconut_match_fields(_coconut_case_match_to_7, Right, 'Right', 1)  # type: _coconut_matched_fields  #607 (line in Coconut source)
        if _coconut_match_temp_97 is not None:  #607 (line in Coconut source)
            _coconut_match_set_name_x = _coconut_match_temp_97[0]  #607 (line in Coconut source)
            _coconut_case_match_check_7 = True  #607 (line in Coconut source)
    if _coconut_case_match_check_7:  #607 (line in Coconut source)
        x = _coconut_match_set_name_x  #607 (line in Coconut source)
    if _coconut_case_match_check_7 is True:  #607 (line in Coconut source)
        return _coconut_tail_call_of(putStrLn)(show(x))  #607 (line in Coconut source)
    if _coconut_case_match_check_7 is False:  #608 (line in Coconut source)
        if TYPE_CHECKING:  #608 (line in Coconut source)
            _coconut_case_match_to_7 = _coconut_case_match_to_7_orig  #608 (line in Coconut source)
            _coconut_match_set_name_bundle = _coconut_sentinel  #608 (line in Coconut source)
            bundle = _coconut_sentinel  #608 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_7, Left):  #608 (line in Coconut source)
            _coconut_match_temp_98 = _coconut_match_fields(_coconut_case_match_to_7, Left, 'Left', 1)  # type: _coconut_matched_fields  #608 (line in Coconut source)
            if _coconut_match_temp_98 is not None:  #608 (line in Coconut source)
                _coconut_match_set_name_bundle = _coconut_match_temp_98[0]  #608 (line in Coconut source)
                _coconut_case_match_check_7 = True  #608 (line in Coconut source)
        if _coconut_case_match_check_7:  #608 (line in Coconut source)
            bundle = _coconut_match_set_name_bundle  #608 (line in Coconut source)
        if _coconut_case_match_check_7 is True:  #608 (line in Coconut source)
            return _coconut_tail_call_of(putStr)(errorBundlePretty(bundle))  #608 (line in Coconut source)


# Failing:


    if _coconut_case_match_check_7 is False:  #606 (line in Coconut source)
        if TYPE_CHECKING:  #606 (line in Coconut source)
            _coconut_case_match_to_7 = _coconut_case_match_to_7_orig  #606 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_7, _coconut.unhandled_data_type(Right, 1)[0] or Right) or _coconut.isinstance(_coconut_case_match_to_7, _coconut.unhandled_data_type(Left, 1)[0] or Left):  #606 (line in Coconut source)
                _coconut.match_already_handled()  #606 (line in Coconut source)
            else:  #606 (line in Coconut source)
                _coconut.match_must_be_total(_coconut_case_match_to_7)  #606 (line in Coconut source)
                _coconut.match_unhandled(_coconut_case_match_to_7)  #606 (line in Coconut source)

    raise _coconut_MatchError('return match parse(p, "", inp):', _coconut_case_match_to_7)  #606 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(parseTest)  #601 (line in Coconut source)


def parseError(err: ParseError) -> Parsec[T.Any]:  #614 (line in Coconut source)
    """
    parseError :: MonadParsec e s m => ParseError s e -> m a
    -- fails with err
    """  #618 (line in Coconut source)
    return _Prim(lambda st, idx: _Failed(err, idx, st, False))  #619 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(parseError)  #614 (line in Coconut source)


def failure(unexpected: Maybe[ErrorItem], expected: _coconut.typing.Iterable[ErrorItem]) -> Parsec[T.Any]:  #622 (line in Coconut source)
    """
    failure :: MonadParsec e s m => Maybe (ErrorItem (Token s)) -> Set (ErrorItem (Token s)) -> m a
    """  #625 (line in Coconut source)
    return _Prim(lambda st, idx: _failed(st, idx, unexpected, frozenset(expected)))  #626 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(failure)  #622 (line in Coconut source)


def fancyFailure(errors: _coconut.typing.Iterable[ErrorFancy]) -> Parsec[T.Any]:  #629 (line in Coconut source)
    """
    fancyFailure :: MonadParsec e s m => Set (ErrorFancy e) -> m a
    """  #632 (line in Coconut source)
    return _Prim(  #633 (line in Coconut source)
        lambda st, idx: _Failed(  #634 (line in Coconut source)
            FancyError(idx + st.shift, frozenset(errors)), idx, st, False))  #635 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fancyFailure)  #629 (line in Coconut source)


@_coconut_tco  #640 (line in Coconut source)
def unexpected(item: ErrorItem) -> Parsec[T.Any]:  #640 (line in Coconut source)
    """
    unexpected :: MonadParsec e s m => ErrorItem (Token s) -> m a
    """  #643 (line in Coconut source)
    return _coconut_tail_call_of(failure)(Just(item), ())  #644 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(unexpected)  #640 (line in Coconut source)


@_coconut_tco  #647 (line in Coconut source)
def customFailure(error: T.Any) -> Parsec[T.Any]:  #647 (line in Coconut source)
    """
    customFailure :: MonadParsec e s m => e -> m a
    -- fails with any (hashable) data, which is shown with str, or with its
    --  __showErrorComponent__
    """  #652 (line in Coconut source)
    return _coconut_tail_call_of(fancyFailure)({ErrorCustom(error)})  #653 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(customFailure)  #647 (line in Coconut source)


if TYPE_CHECKING:  #656 (line in Coconut source)
    _coconut_typevar_A_6 = _coconut.typing.TypeVar("_coconut_typevar_A_6", infer_variance=True)  #656 (line in Coconut source)
    _coconut_typevar_M_1 = _coconut.typing.TypeVar("_coconut_typevar_M_1", infer_variance=True)  #656 (line in Coconut source)
    @_coconut.typing.overload  #656 (line in Coconut source)
    @_coconut_tco  #656 (line in Coconut source)
    def region(func: _coconut.typing.Callable[[ParseError], ParseError], p: Parsec[_coconut_typevar_A_6]) -> Parsec[_coconut_typevar_A_6]:  #656 (line in Coconut source)
        """
    region :: MonadParsec e s m => (ParseError s e -> ParseError s e) -> m a -> m a
    -- changes all of the errors of p, the registered ones too
    """  #656 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #656 (line in Coconut source)
    @_coconut.typing.overload  #656 (line in Coconut source)
    @_coconut_tco  #656 (line in Coconut source)
    def region(func: _coconut.typing.Callable[[ParseError], ParseError], p: _coconut_typevar_M_1) -> _coconut_typevar_M_1:  #656 (line in Coconut source)
        """
    region :: MonadParsec e s m => (ParseError s e -> ParseError s e) -> m a -> m a
    -- changes all of the errors of p, the registered ones too
    """  #656 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #656 (line in Coconut source)
    @_coconut_tco  #656 (line in Coconut source)
    def region(*_coconut_args: _coconut.typing.Any, **_coconut_kwargs: _coconut.typing.Any):  #656 (line in Coconut source)
        """
    region :: MonadParsec e s m => (ParseError s e -> ParseError s e) -> m a -> m a
    -- changes all of the errors of p, the registered ones too
    """  #656 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #656 (line in Coconut source)
else:  #656 (line in Coconut source)
    @_coconut_tco  #656 (line in Coconut source)
    @_coconut_match_params('0 func, p')  #660 (line in Coconut source)
    def region(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #656 (line in Coconut source)
        """
    region :: MonadParsec e s m => (ParseError s e -> ParseError s e) -> m a -> m a
    -- changes all of the errors of p, the registered ones too
    """  #656 (line in Coconut source)

        _coconut_match_check_2 = False  # type: _coconut.bool  #656 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #656 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #656 (line in Coconut source)
        if not _coconut_match_check_2:  #663 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("func" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("p" in _coconut_match_kwargs)):  #663 (line in Coconut source)
                _coconut_match_temp_99 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("func")  #663 (line in Coconut source)
                _coconut_match_temp_100 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("p")  #663 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_match_temp_99  #663 (line in Coconut source)
                _coconut_match_set_name_p = _coconut_match_temp_100  #663 (line in Coconut source)
                if not _coconut_match_kwargs:  #663 (line in Coconut source)
                    _coconut_match_check_2 = True  #663 (line in Coconut source)
            if _coconut_match_check_2:  #663 (line in Coconut source)
                func = _coconut_match_set_name_func  #663 (line in Coconut source)
                p = _coconut_match_set_name_p  #663 (line in Coconut source)

                return _coconut_tail_call_of(_errors.__bind__)(lambda before: _set_errors([]).__bind__(lambda _: (bind)(observing(p),  #664 (line in Coconut source)
                    (lambda result: _errors.__bind__(  #665 (line in Coconut source)
                        lambda during: _set_errors(list(map(func, during)) + before).__bind__(  #666 (line in Coconut source)
                            lambda _: _region_result(func, result)))))))  #667 (line in Coconut source)



        if _coconut_match_check_2 is False:  #656 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def region[A, M]:', _coconut_match_args, _coconut_match_kwargs)  #656 (line in Coconut source)




if TYPE_CHECKING:  #673 (line in Coconut source)
    @_coconut_tco  #673 (line in Coconut source)
    def _region_result(func: _coconut.typing.Callable[[ParseError], ParseError], result: Either[ParseError, T.Any]) -> Parsec[T.Any]:  #673 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_1() -> None:  #673 (line in Coconut source)
            if _coconut.isinstance(result, _coconut.unhandled_data_type(Left, 1)[0] or Left) or _coconut.isinstance(result, _coconut.unhandled_data_type(Right, 1)[0] or Right):  #673 (line in Coconut source)
                pass  #673 (line in Coconut source)
            else:  #673 (line in Coconut source)
                _coconut.match_must_be_total(result)  #673 (line in Coconut source)
        _coconut_case_fields_0 = _coconut_match_fields(None, Left, 'Left', 1)  # type: _coconut_matched_fields  #678 (line in Coconut source)
        _coconut_case_fields_1 = _coconut_match_fields(None, Right, 'Right', 1)  # type: _coconut_matched_fields  #679 (line in Coconut source)
        if _coconut.isinstance(result, Left):  #678 (line in Coconut source)
            err = _coconut.fields_of(Left)(result)[0]  #678 (line in Coconut source)
            return parseError(func(err))  #678 (line in Coconut source)
        if _coconut.isinstance(result, Right):  #679 (line in Coconut source)
            x = _coconut.fields_of(Right)(result)[0]  #679 (line in Coconut source)
            return _Pure(x)  #679 (line in Coconut source)


        raise _coconut.NotImplementedError  #673 (line in Coconut source)
else:  #673 (line in Coconut source)
    @_coconut_tco  #673 (line in Coconut source)
    @_coconut_match_params('2 func, result', {"func": '_coconut.typing.Callable[[ParseError], ParseError]', "result": 'Either[ParseError, T.Any]', "return": 'Parsec[T.Any]'})  #674 (line in Coconut source)
    def _region_result(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #673 (line in Coconut source)

        _coconut_match_check_3 = False  # type: _coconut.bool  #673 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #673 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #673 (line in Coconut source)
        if not _coconut_match_check_3:  #678 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("func" not in _coconut_match_kwargs):  #678 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_match_args[0]  #678 (line in Coconut source)
                _coconut_match_temp_101 = _coconut_match_args[1]  #678 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_101, Left):  #678 (line in Coconut source)
                    _coconut_match_temp_102 = _coconut_match_fields(_coconut_match_temp_101, Left, 'Left', 1)  # type: _coconut_matched_fields  #678 (line in Coconut source)
                    if _coconut_match_temp_102 is not None:  #678 (line in Coconut source)
                        _coconut_match_set_name_err = _coconut_match_temp_102[0]  #678 (line in Coconut source)
                        if not _coconut_match_kwargs:  #678 (line in Coconut source)
                            _coconut_match_check_3 = True  #678 (line in Coconut source)
            if _coconut_match_check_3:  #678 (line in Coconut source)
                func = _coconut_match_set_name_func  #678 (line in Coconut source)
                err = _coconut_match_set_name_err  #678 (line in Coconut source)

                return _coconut_tail_call_of(parseError)(func(err))  #678 (line in Coconut source)

        if not _coconut_match_check_3:  #679 (line in Coconut source)
            if _coconut_match_args_len == 2:  #679 (line in Coconut source)
                _coconut_match_temp_103 = _coconut_match_args[1]  #679 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_103, Right):  #679 (line in Coconut source)
                    _coconut_match_temp_104 = _coconut_match_fields(_coconut_match_temp_103, Right, 'Right', 1)  # type: _coconut_matched_fields  #679 (line in Coconut source)
                    if _coconut_match_temp_104 is not None:  #679 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_104[0]  #679 (line in Coconut source)
                        if not _coconut_match_kwargs:  #679 (line in Coconut source)
                            _coconut_match_check_3 = True  #679 (line in Coconut source)
            if _coconut_match_check_3:  #679 (line in Coconut source)
                x = _coconut_match_set_name_x  #679 (line in Coconut source)

                return _Pure(x)  #679 (line in Coconut source)



        if _coconut_match_check_3 is False:  #673 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _region_result:', _coconut_match_args, _coconut_match_kwargs)  #673 (line in Coconut source)




@_coconut_tco  #682 (line in Coconut source)
def registerParseError(err: ParseError) -> Parsec[Unit]:  #682 (line in Coconut source)
    """
    registerParseError :: MonadParsec e s m => ParseError s e -> m ()
    -- records an error and goes on parsing: the parse fails at its end, with
    --  all of the recorded errors
    """  #687 (line in Coconut source)
    return _coconut_tail_call_of(_errors.__bind__)(lambda errors: _set_errors([err,] + errors))  #688 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(registerParseError)  #682 (line in Coconut source)


@_coconut_tco  #691 (line in Coconut source)
def registerFailure(  #691 (line in Coconut source)
    unexpected: Maybe[ErrorItem],  #692 (line in Coconut source)
    expected: _coconut.typing.Iterable[ErrorItem]  #693 (line in Coconut source)
    ) -> Parsec[Unit]:  #694 (line in Coconut source)
    """
    registerFailure :: MonadParsec e s m => Maybe (ErrorItem (Token s)) -> Set (ErrorItem (Token s)) -> m ()
    """  #697 (line in Coconut source)
    return _coconut_tail_call_of(getOffset.__bind__)(  #698 (line in Coconut source)
        lambda offset: registerParseError(  #699 (line in Coconut source)
            TrivialError(offset, unexpected, frozenset(expected))))  #700 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(registerFailure)  #691 (line in Coconut source)


@_coconut_tco  #705 (line in Coconut source)
def registerFancyFailure(errors: _coconut.typing.Iterable[ErrorFancy]) -> Parsec[Unit]:  #705 (line in Coconut source)
    """
    registerFancyFailure :: MonadParsec e s m => Set (ErrorFancy e) -> m ()
    """  #708 (line in Coconut source)
    return _coconut_tail_call_of(getOffset.__bind__)(  #709 (line in Coconut source)
        lambda offset: registerParseError(FancyError(offset, frozenset(errors))))  #710 (line in Coconut source)


# Changing how a parser behaves:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(registerFancyFailure)  #705 (line in Coconut source)


if TYPE_CHECKING:  #717 (line in Coconut source)
    _coconut_typevar_A_7 = _coconut.typing.TypeVar("_coconut_typevar_A_7", infer_variance=True)  #717 (line in Coconut source)
    _coconut_typevar_M_2 = _coconut.typing.TypeVar("_coconut_typevar_M_2", infer_variance=True)  #717 (line in Coconut source)
    @_coconut.typing.overload  #717 (line in Coconut source)
    @_coconut_tco  #717 (line in Coconut source)
    def label(name: str, p: Parsec[_coconut_typevar_A_7]) -> Parsec[_coconut_typevar_A_7]:  #717 (line in Coconut source)
        """
    label :: MonadParsec e s m => String -> m a -> m a
    -- if p fails without consuming input, it says that it expected name
    """  #717 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #717 (line in Coconut source)
    @_coconut.typing.overload  #717 (line in Coconut source)
    @_coconut_tco  #717 (line in Coconut source)
    def label(name: str, p: _coconut_typevar_M_2) -> _coconut_typevar_M_2:  #717 (line in Coconut source)
        """
    label :: MonadParsec e s m => String -> m a -> m a
    -- if p fails without consuming input, it says that it expected name
    """  #717 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #717 (line in Coconut source)
    @_coconut_tco  #717 (line in Coconut source)
    def label(*_coconut_args: _coconut.typing.Any, **_coconut_kwargs: _coconut.typing.Any):  #717 (line in Coconut source)
        """
    label :: MonadParsec e s m => String -> m a -> m a
    -- if p fails without consuming input, it says that it expected name
    """  #717 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #717 (line in Coconut source)
else:  #717 (line in Coconut source)
    @_coconut_tco  #717 (line in Coconut source)
    @_coconut_match_params('0 name, p')  #721 (line in Coconut source)
    def label(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #717 (line in Coconut source)
        """
    label :: MonadParsec e s m => String -> m a -> m a
    -- if p fails without consuming input, it says that it expected name
    """  #717 (line in Coconut source)

        _coconut_match_check_4 = False  # type: _coconut.bool  #717 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #717 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #717 (line in Coconut source)
        if not _coconut_match_check_4:  #724 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("name" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("p" in _coconut_match_kwargs)):  #724 (line in Coconut source)
                _coconut_match_temp_105 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("name")  #724 (line in Coconut source)
                _coconut_match_temp_106 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("p")  #724 (line in Coconut source)
                _coconut_match_set_name_name = _coconut_match_temp_105  #724 (line in Coconut source)
                _coconut_match_set_name_p = _coconut_match_temp_106  #724 (line in Coconut source)
                if not _coconut_match_kwargs:  #724 (line in Coconut source)
                    _coconut_match_check_4 = True  #724 (line in Coconut source)
            if _coconut_match_check_4:  #724 (line in Coconut source)
                name = _coconut_match_set_name_name  #724 (line in Coconut source)
                p = _coconut_match_set_name_p  #724 (line in Coconut source)

                return _coconut_tail_call_of(over_stack)("label", lambda q: _Label(asParsec(q), name), _parser(p))  #724 (line in Coconut source)





        if _coconut_match_check_4 is False:  #717 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def label[A, M]:', _coconut_match_args, _coconut_match_kwargs)  #717 (line in Coconut source)




@_coconut_tco  #730 (line in Coconut source)
def _coconut_op_U3c_U3f_U3e(p: T.Any, name: str) -> T.Any:  #730 (line in Coconut source)
    """
    (<?>) :: MonadParsec e s m => m a -> String -> m a
    """  #733 (line in Coconut source)
    return _coconut_tail_call_of(label)(name, p)  #734 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_op_U3c_U3f_U3e)  #730 (line in Coconut source)


if TYPE_CHECKING:  #737 (line in Coconut source)
    _coconut_typevar_A_8 = _coconut.typing.TypeVar("_coconut_typevar_A_8", infer_variance=True)  #737 (line in Coconut source)
    _coconut_typevar_M_3 = _coconut.typing.TypeVar("_coconut_typevar_M_3", infer_variance=True)  #737 (line in Coconut source)
    @_coconut.typing.overload  #737 (line in Coconut source)
    @_coconut_tco  #737 (line in Coconut source)
    def hidden(p: Parsec[_coconut_typevar_A_8]) -> Parsec[_coconut_typevar_A_8]:  #737 (line in Coconut source)
        """
    hidden :: MonadParsec e s m => m a -> m a
    -- leaves p out of what errors say was expected
    """  #737 (line in Coconut source)

        return label("", p)  #744 (line in Coconut source)


    @_coconut.typing.overload  #737 (line in Coconut source)
    @_coconut_tco  #737 (line in Coconut source)
    def hidden(p: _coconut_typevar_M_3) -> _coconut_typevar_M_3:  #737 (line in Coconut source)
        """
    hidden :: MonadParsec e s m => m a -> m a
    -- leaves p out of what errors say was expected
    """  #737 (line in Coconut source)

        return label("", p)  #744 (line in Coconut source)


    @_coconut_tco  #737 (line in Coconut source)
    def hidden(*_coconut_args: _coconut.typing.Any, **_coconut_kwargs: _coconut.typing.Any):  #737 (line in Coconut source)
        """
    hidden :: MonadParsec e s m => m a -> m a
    -- leaves p out of what errors say was expected
    """  #737 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #737 (line in Coconut source)
else:  #737 (line in Coconut source)
    @_coconut_tco  #737 (line in Coconut source)
    @_coconut_match_params('0 p')  #741 (line in Coconut source)
    def hidden(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #737 (line in Coconut source)
        """
    hidden :: MonadParsec e s m => m a -> m a
    -- leaves p out of what errors say was expected
    """  #737 (line in Coconut source)

        _coconut_match_check_5 = False  # type: _coconut.bool  #737 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #737 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #737 (line in Coconut source)
        if not _coconut_match_check_5:  #744 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("p" in _coconut_match_kwargs)):  #744 (line in Coconut source)
                _coconut_match_temp_107 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("p")  #744 (line in Coconut source)
                _coconut_match_set_name_p = _coconut_match_temp_107  #744 (line in Coconut source)
                if not _coconut_match_kwargs:  #744 (line in Coconut source)
                    _coconut_match_check_5 = True  #744 (line in Coconut source)
            if _coconut_match_check_5:  #744 (line in Coconut source)
                p = _coconut_match_set_name_p  #744 (line in Coconut source)

                return _coconut_tail_call_of(label)("", p)  #744 (line in Coconut source)



        if _coconut_match_check_5 is False:  #737 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def hidden[A, M]:', _coconut_match_args, _coconut_match_kwargs)  #737 (line in Coconut source)




if TYPE_CHECKING:  #747 (line in Coconut source)
    _coconut_typevar_A_9 = _coconut.typing.TypeVar("_coconut_typevar_A_9", infer_variance=True)  #747 (line in Coconut source)
    _coconut_typevar_M_4 = _coconut.typing.TypeVar("_coconut_typevar_M_4", infer_variance=True)  #747 (line in Coconut source)
    @_coconut.typing.overload  #747 (line in Coconut source)
    @_coconut_tco  #747 (line in Coconut source)
    def try_(p: Parsec[_coconut_typevar_A_9]) -> Parsec[_coconut_typevar_A_9]:  #747 (line in Coconut source)
        """
    try :: MonadParsec e s m => m a -> m a
    -- p, but if p fails after consuming input, as if it hadn't consumed any
    """  #747 (line in Coconut source)

        return over_stack("try_", _coconut_base_compose(asParsec, (_Try, 0, False)), _parser(p))  #754 (line in Coconut source)


    @_coconut.typing.overload  #747 (line in Coconut source)
    @_coconut_tco  #747 (line in Coconut source)
    def try_(p: _coconut_typevar_M_4) -> _coconut_typevar_M_4:  #747 (line in Coconut source)
        """
    try :: MonadParsec e s m => m a -> m a
    -- p, but if p fails after consuming input, as if it hadn't consumed any
    """  #747 (line in Coconut source)

        return over_stack("try_", _coconut_base_compose(asParsec, (_Try, 0, False)), _parser(p))  #754 (line in Coconut source)


    @_coconut_tco  #747 (line in Coconut source)
    def try_(*_coconut_args: _coconut.typing.Any, **_coconut_kwargs: _coconut.typing.Any):  #747 (line in Coconut source)
        """
    try :: MonadParsec e s m => m a -> m a
    -- p, but if p fails after consuming input, as if it hadn't consumed any
    """  #747 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #747 (line in Coconut source)
else:  #747 (line in Coconut source)
    @_coconut_tco  #747 (line in Coconut source)
    @_coconut_match_params('0 p')  #751 (line in Coconut source)
    def try_(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #747 (line in Coconut source)
        """
    try :: MonadParsec e s m => m a -> m a
    -- p, but if p fails after consuming input, as if it hadn't consumed any
    """  #747 (line in Coconut source)

        _coconut_match_check_6 = False  # type: _coconut.bool  #747 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #747 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #747 (line in Coconut source)
        if not _coconut_match_check_6:  #754 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("p" in _coconut_match_kwargs)):  #754 (line in Coconut source)
                _coconut_match_temp_108 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("p")  #754 (line in Coconut source)
                _coconut_match_set_name_p = _coconut_match_temp_108  #754 (line in Coconut source)
                if not _coconut_match_kwargs:  #754 (line in Coconut source)
                    _coconut_match_check_6 = True  #754 (line in Coconut source)
            if _coconut_match_check_6:  #754 (line in Coconut source)
                p = _coconut_match_set_name_p  #754 (line in Coconut source)

                return _coconut_tail_call_of(over_stack)("try_", _coconut_base_compose(asParsec, (_Try, 0, False)), _parser(p))  #754 (line in Coconut source)



        if _coconut_match_check_6 is False:  #747 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def try_[A, M]:', _coconut_match_args, _coconut_match_kwargs)  #747 (line in Coconut source)




if TYPE_CHECKING:  #757 (line in Coconut source)
    _coconut_typevar_A_10 = _coconut.typing.TypeVar("_coconut_typevar_A_10", infer_variance=True)  #757 (line in Coconut source)
    _coconut_typevar_M_5 = _coconut.typing.TypeVar("_coconut_typevar_M_5", infer_variance=True)  #757 (line in Coconut source)
    @_coconut.typing.overload  #757 (line in Coconut source)
    @_coconut_tco  #757 (line in Coconut source)
    def lookAhead(p: Parsec[_coconut_typevar_A_10]) -> Parsec[_coconut_typevar_A_10]:  #757 (line in Coconut source)
        """
    lookAhead :: MonadParsec e s m => m a -> m a
    -- p's result, without consuming input (if p fails after consuming
    --  input, lookAhead does too)
    """  #757 (line in Coconut source)

        return over_looking("lookAhead", _coconut_base_compose(asParsec, (_LookAhead, 0, False)), _parser(p))  #765 (line in Coconut source)


    @_coconut.typing.overload  #757 (line in Coconut source)
    @_coconut_tco  #757 (line in Coconut source)
    def lookAhead(p: _coconut_typevar_M_5) -> _coconut_typevar_M_5:  #757 (line in Coconut source)
        """
    lookAhead :: MonadParsec e s m => m a -> m a
    -- p's result, without consuming input (if p fails after consuming
    --  input, lookAhead does too)
    """  #757 (line in Coconut source)

        return over_looking("lookAhead", _coconut_base_compose(asParsec, (_LookAhead, 0, False)), _parser(p))  #765 (line in Coconut source)


    @_coconut_tco  #757 (line in Coconut source)
    def lookAhead(*_coconut_args: _coconut.typing.Any, **_coconut_kwargs: _coconut.typing.Any):  #757 (line in Coconut source)
        """
    lookAhead :: MonadParsec e s m => m a -> m a
    -- p's result, without consuming input (if p fails after consuming
    --  input, lookAhead does too)
    """  #757 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #757 (line in Coconut source)
else:  #757 (line in Coconut source)
    @_coconut_tco  #757 (line in Coconut source)
    @_coconut_match_params('0 p')  #762 (line in Coconut source)
    def lookAhead(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #757 (line in Coconut source)
        """
    lookAhead :: MonadParsec e s m => m a -> m a
    -- p's result, without consuming input (if p fails after consuming
    --  input, lookAhead does too)
    """  #757 (line in Coconut source)

        _coconut_match_check_7 = False  # type: _coconut.bool  #757 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #757 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #757 (line in Coconut source)
        if not _coconut_match_check_7:  #765 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("p" in _coconut_match_kwargs)):  #765 (line in Coconut source)
                _coconut_match_temp_109 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("p")  #765 (line in Coconut source)
                _coconut_match_set_name_p = _coconut_match_temp_109  #765 (line in Coconut source)
                if not _coconut_match_kwargs:  #765 (line in Coconut source)
                    _coconut_match_check_7 = True  #765 (line in Coconut source)
            if _coconut_match_check_7:  #765 (line in Coconut source)
                p = _coconut_match_set_name_p  #765 (line in Coconut source)

                return _coconut_tail_call_of(over_looking)("lookAhead", _coconut_base_compose(asParsec, (_LookAhead, 0, False)), _parser(p))  #765 (line in Coconut source)



        if _coconut_match_check_7 is False:  #757 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def lookAhead[A, M]:', _coconut_match_args, _coconut_match_kwargs)  #757 (line in Coconut source)




if TYPE_CHECKING:  #768 (line in Coconut source)
    @_coconut.typing.overload  #768 (line in Coconut source)
    @_coconut_tco  #768 (line in Coconut source)
    def notFollowedBy(p: Parsec[T.Any]) -> Parsec[Unit]:  #768 (line in Coconut source)
        """
    notFollowedBy :: MonadParsec e s m => m a -> m ()
    -- succeeds only if p fails, and never consumes input
    """  #768 (line in Coconut source)

        return over_discarding("notFollowedBy", _coconut_base_compose(asParsec, (_NotFollowedBy, 0, False)), _parser(p))  #775 (line in Coconut source)


    @_coconut.typing.overload  #768 (line in Coconut source)
    @_coconut_tco  #768 (line in Coconut source)
    def notFollowedBy(p: T.Any) -> T.Any:  #768 (line in Coconut source)
        """
    notFollowedBy :: MonadParsec e s m => m a -> m ()
    -- succeeds only if p fails, and never consumes input
    """  #768 (line in Coconut source)

        return over_discarding("notFollowedBy", _coconut_base_compose(asParsec, (_NotFollowedBy, 0, False)), _parser(p))  #775 (line in Coconut source)


    @_coconut_tco  #768 (line in Coconut source)
    def notFollowedBy(*_coconut_args: _coconut.typing.Any, **_coconut_kwargs: _coconut.typing.Any):  #768 (line in Coconut source)
        """
    notFollowedBy :: MonadParsec e s m => m a -> m ()
    -- succeeds only if p fails, and never consumes input
    """  #768 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #768 (line in Coconut source)
else:  #768 (line in Coconut source)
    @_coconut_tco  #768 (line in Coconut source)
    @_coconut_match_params('0 p')  #772 (line in Coconut source)
    def notFollowedBy(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #768 (line in Coconut source)
        """
    notFollowedBy :: MonadParsec e s m => m a -> m ()
    -- succeeds only if p fails, and never consumes input
    """  #768 (line in Coconut source)

        _coconut_match_check_8 = False  # type: _coconut.bool  #768 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #768 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #768 (line in Coconut source)
        if not _coconut_match_check_8:  #775 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("p" in _coconut_match_kwargs)):  #775 (line in Coconut source)
                _coconut_match_temp_110 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("p")  #775 (line in Coconut source)
                _coconut_match_set_name_p = _coconut_match_temp_110  #775 (line in Coconut source)
                if not _coconut_match_kwargs:  #775 (line in Coconut source)
                    _coconut_match_check_8 = True  #775 (line in Coconut source)
            if _coconut_match_check_8:  #775 (line in Coconut source)
                p = _coconut_match_set_name_p  #775 (line in Coconut source)

                return _coconut_tail_call_of(over_discarding)("notFollowedBy", _coconut_base_compose(asParsec, (_NotFollowedBy, 0, False)), _parser(p))  #775 (line in Coconut source)



        if _coconut_match_check_8 is False:  #768 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def notFollowedBy:', _coconut_match_args, _coconut_match_kwargs)  #768 (line in Coconut source)




if TYPE_CHECKING:  #778 (line in Coconut source)
    _coconut_typevar_A_11 = _coconut.typing.TypeVar("_coconut_typevar_A_11", infer_variance=True)  #778 (line in Coconut source)
    _coconut_typevar_B_3 = _coconut.typing.TypeVar("_coconut_typevar_B_3", infer_variance=True)  #778 (line in Coconut source)
    @_coconut.typing.overload  #778 (line in Coconut source)
    @_coconut_tco  #778 (line in Coconut source)
    def withRecovery(handler: _coconut.typing.Callable[[ParseError], Parsec[_coconut_typevar_B_3]], p: Parsec[_coconut_typevar_A_11]) -> Parsec[_coconut.typing.Union[_coconut_typevar_A_11, _coconut_typevar_B_3]]:  #778 (line in Coconut source)
        """
    withRecovery :: MonadParsec e s m => (ParseError s e -> m a) -> m a -> m a
    -- if p fails, goes on with handler from where it failed; to report
    --  several errors, handler can register the error and skip to a place
    --  where parsing makes sense again
    """  #778 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #778 (line in Coconut source)
    @_coconut.typing.overload  #778 (line in Coconut source)
    @_coconut_tco  #778 (line in Coconut source)
    def withRecovery(handler: _coconut.typing.Callable[[ParseError], T.Any], p: T.Any) -> T.Any:  #778 (line in Coconut source)
        """
    withRecovery :: MonadParsec e s m => (ParseError s e -> m a) -> m a -> m a
    -- if p fails, goes on with handler from where it failed; to report
    --  several errors, handler can register the error and skip to a place
    --  where parsing makes sense again
    """  #778 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #778 (line in Coconut source)
    @_coconut_tco  #778 (line in Coconut source)
    def withRecovery(*_coconut_args: _coconut.typing.Any, **_coconut_kwargs: _coconut.typing.Any):  #778 (line in Coconut source)
        """
    withRecovery :: MonadParsec e s m => (ParseError s e -> m a) -> m a -> m a
    -- if p fails, goes on with handler from where it failed; to report
    --  several errors, handler can register the error and skip to a place
    --  where parsing makes sense again
    """  #778 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #778 (line in Coconut source)
else:  #778 (line in Coconut source)
    @_coconut_tco  #778 (line in Coconut source)
    @_coconut_match_params('0 handler, p')  #784 (line in Coconut source)
    def withRecovery(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #778 (line in Coconut source)
        """
    withRecovery :: MonadParsec e s m => (ParseError s e -> m a) -> m a -> m a
    -- if p fails, goes on with handler from where it failed; to report
    --  several errors, handler can register the error and skip to a place
    --  where parsing makes sense again
    """  #778 (line in Coconut source)

        _coconut_match_check_9 = False  # type: _coconut.bool  #778 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #778 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #778 (line in Coconut source)
        if not _coconut_match_check_9:  #787 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("handler" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("p" in _coconut_match_kwargs)):  #787 (line in Coconut source)
                _coconut_match_temp_111 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("handler")  #787 (line in Coconut source)
                _coconut_match_temp_112 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("p")  #787 (line in Coconut source)
                _coconut_match_set_name_handler = _coconut_match_temp_111  #787 (line in Coconut source)
                _coconut_match_set_name_p = _coconut_match_temp_112  #787 (line in Coconut source)
                if not _coconut_match_kwargs:  #787 (line in Coconut source)
                    _coconut_match_check_9 = True  #787 (line in Coconut source)
            if _coconut_match_check_9:  #787 (line in Coconut source)
                handler = _coconut_match_set_name_handler  #787 (line in Coconut source)
                p = _coconut_match_set_name_p  #787 (line in Coconut source)

                return _coconut_tail_call_of(over_recovery)(  #787 (line in Coconut source)
                    "withRecovery", lambda h, q: _Recover(asParsec(q), h), handler, _parser(p))  #788 (line in Coconut source)



        if _coconut_match_check_9 is False:  #778 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def withRecovery[A, B]:', _coconut_match_args, _coconut_match_kwargs)  #778 (line in Coconut source)




if TYPE_CHECKING:  #792 (line in Coconut source)
    _coconut_typevar_A_12 = _coconut.typing.TypeVar("_coconut_typevar_A_12", infer_variance=True)  #792 (line in Coconut source)
    @_coconut.typing.overload  #792 (line in Coconut source)
    @_coconut_tco  #792 (line in Coconut source)
    def observing(p: Parsec[_coconut_typevar_A_12]) -> Parsec[Either[ParseError, _coconut_typevar_A_12]]:  #792 (line in Coconut source)
        """
    observing :: MonadParsec e s m => m a -> m (Either (ParseError s e) a)
    -- gives p's error as a Left, instead of failing (wherever p stopped)
    """  #792 (line in Coconut source)

        return over_observing("observing", _coconut_base_compose(asParsec, (_Observe, 0, False)), _parser(p))  #799 (line in Coconut source)


# Primitive parsers:


    @_coconut.typing.overload  #792 (line in Coconut source)
    @_coconut_tco  #792 (line in Coconut source)
    def observing(p: T.Any) -> T.Any:  #792 (line in Coconut source)
        """
    observing :: MonadParsec e s m => m a -> m (Either (ParseError s e) a)
    -- gives p's error as a Left, instead of failing (wherever p stopped)
    """  #792 (line in Coconut source)

        return over_observing("observing", _coconut_base_compose(asParsec, (_Observe, 0, False)), _parser(p))  #799 (line in Coconut source)





    @_coconut_tco  #792 (line in Coconut source)
    def observing(*_coconut_args: _coconut.typing.Any, **_coconut_kwargs: _coconut.typing.Any):  #792 (line in Coconut source)
        """
    observing :: MonadParsec e s m => m a -> m (Either (ParseError s e) a)
    -- gives p's error as a Left, instead of failing (wherever p stopped)
    """  #792 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #792 (line in Coconut source)
else:  #792 (line in Coconut source)
    @_coconut_tco  #792 (line in Coconut source)
    @_coconut_match_params('0 p')  #796 (line in Coconut source)
    def observing(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #792 (line in Coconut source)
        """
    observing :: MonadParsec e s m => m a -> m (Either (ParseError s e) a)
    -- gives p's error as a Left, instead of failing (wherever p stopped)
    """  #792 (line in Coconut source)

        _coconut_match_check_10 = False  # type: _coconut.bool  #792 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #792 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #792 (line in Coconut source)
        if not _coconut_match_check_10:  #799 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("p" in _coconut_match_kwargs)):  #799 (line in Coconut source)
                _coconut_match_temp_113 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("p")  #799 (line in Coconut source)
                _coconut_match_set_name_p = _coconut_match_temp_113  #799 (line in Coconut source)
                if not _coconut_match_kwargs:  #799 (line in Coconut source)
                    _coconut_match_check_10 = True  #799 (line in Coconut source)
            if _coconut_match_check_10:  #799 (line in Coconut source)
                p = _coconut_match_set_name_p  #799 (line in Coconut source)

                return _coconut_tail_call_of(over_observing)("observing", _coconut_base_compose(asParsec, (_Observe, 0, False)), _parser(p))  #799 (line in Coconut source)






        if _coconut_match_check_10 is False:  #792 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def observing[A]:', _coconut_match_args, _coconut_match_kwargs)  #792 (line in Coconut source)




@_coconut_tco  #805 (line in Coconut source)
def _chunk(inp: T.Any, start: int, end: int) -> T.Any:  #805 (line in Coconut source)
    """Some tokens, as they are in a Tokens (hashable)."""  #806 (line in Coconut source)
    _coconut_where_chunk_0 = inp[start:end]  #808 (line in Coconut source)


    if (isinstance)(_coconut_where_chunk_0, (str, bytes)):  #807 (line in Coconut source)
        return _coconut_where_chunk_0  #807 (line in Coconut source)
    return _coconut_tail_call_of(tuple)(_coconut_where_chunk_0)  #807 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_chunk)  #805 (line in Coconut source)


@_coconut_tco  #811 (line in Coconut source)
def _item_at(st: _St, idx: int) -> ErrorItem:  #811 (line in Coconut source)
    if idx < len(st.inp):  #812 (line in Coconut source)
        return _coconut_tail_call_of(Tokens)(_chunk(st.inp, idx, idx + 1))  #812 (line in Coconut source)
    return _coconut_tail_call_of(EndOfInput)()  #812 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_item_at)  #811 (line in Coconut source)


if TYPE_CHECKING:  #815 (line in Coconut source)
    @_coconut_tco  #815 (line in Coconut source)
    def _token_like(inp: T.Any, tok: T.Any) -> T.Any:  #815 (line in Coconut source)
        """A token as a chunk of the same type as the input."""  #815 (line in Coconut source)

        if _coconut.isinstance(inp, str):  #818 (line in Coconut source)
            return tok  #818 (line in Coconut source)
        if _coconut.isinstance(inp, bytes):  #819 (line in Coconut source)
            return tok if (isinstance)(tok, bytes) else bytes([tok,])  #819 (line in Coconut source)
        return (tok,)  #820 (line in Coconut source)


#: eof :: MonadParsec e s m => m ()
#: -- succeeds only at the end of the input
else:  #815 (line in Coconut source)
    @_coconut_tco  #815 (line in Coconut source)
    @_coconut_match_params('1 inp, tok', {"inp": 'T.Any', "tok": 'T.Any', "return": 'T.Any'})  #816 (line in Coconut source)
    def _token_like(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #815 (line in Coconut source)
        """A token as a chunk of the same type as the input."""  #815 (line in Coconut source)

        _coconut_match_check_11 = False  # type: _coconut.bool  #815 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #815 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #815 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #815 (line in Coconut source)
        if not _coconut_match_check_11:  #818 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #818 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("tok" in _coconut_match_kwargs)):  #818 (line in Coconut source)
                if (isinstance)(_coconut_match_args[0], str):  #818 (line in Coconut source)
                    _coconut_match_temp_114 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("tok")  #818 (line in Coconut source)
                    _coconut_match_set_name_tok = _coconut_match_temp_114  #818 (line in Coconut source)
                    if not _coconut_match_kwargs:  #818 (line in Coconut source)
                        _coconut_match_check_11 = True  #818 (line in Coconut source)
            if _coconut_match_check_11:  #818 (line in Coconut source)
                tok = _coconut_match_set_name_tok  #818 (line in Coconut source)

                return tok  #818 (line in Coconut source)

        if not _coconut_match_check_11:  #819 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #819 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("tok" in _coconut_match_kwargs)):  #819 (line in Coconut source)
                if (isinstance)(_coconut_match_args[0], bytes):  #819 (line in Coconut source)
                    _coconut_match_temp_115 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("tok")  #819 (line in Coconut source)
                    _coconut_match_set_name_tok = _coconut_match_temp_115  #819 (line in Coconut source)
                    if not _coconut_match_kwargs:  #819 (line in Coconut source)
                        _coconut_match_check_11 = True  #819 (line in Coconut source)
            if _coconut_match_check_11:  #819 (line in Coconut source)
                tok = _coconut_match_set_name_tok  #819 (line in Coconut source)

                if (isinstance)(tok, bytes):  #819 (line in Coconut source)
                    return tok  #819 (line in Coconut source)
                return _coconut_tail_call_of(bytes)([tok,])  #819 (line in Coconut source)

        if not _coconut_match_check_11:  #820 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #820 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("tok" in _coconut_match_kwargs)):  #820 (line in Coconut source)
                _coconut_match_temp_116 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("tok")  #820 (line in Coconut source)
                _coconut_match_set_name_tok = _coconut_match_temp_116  #820 (line in Coconut source)
                if not _coconut_match_kwargs:  #820 (line in Coconut source)
                    _coconut_match_check_11 = True  #820 (line in Coconut source)
            if _coconut_match_check_11:  #820 (line in Coconut source)
                tok = _coconut_match_set_name_tok  #820 (line in Coconut source)

                return (tok,)  #820 (line in Coconut source)





        if _coconut_match_check_11 is False:  #815 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _token_like:', _coconut_match_args, _coconut_match_kwargs)  #815 (line in Coconut source)




eof: Parsec[Unit] = _Prim(lambda st, idx: (  #825 (line in Coconut source)
    _Ok((), idx, st, _no_hints, False) if idx >= len(st.inp)  #826 (line in Coconut source)
    else _failed(st, idx, Just(_item_at(st, idx)), _coconut.frozenset([EndOfInput()]))))  #827 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #825 (line in Coconut source)


_coconut_typevar_A_13 = _coconut.typing.TypeVar("_coconut_typevar_A_13", infer_variance=True)  #831 (line in Coconut source)

def token(test: _coconut.typing.Callable[[T.Any], Maybe[_coconut_typevar_A_13]], expected: _coconut.typing.Iterable[ErrorItem]) -> Parsec[_coconut_typevar_A_13]:  #831 (line in Coconut source)
    """
    token :: MonadParsec e s m => (Token s -> Maybe a) -> Set (ErrorItem (Token s)) -> m a
    -- accepts one token, if test returns a Just for it
    """  #835 (line in Coconut source)
    return _Prim(_coconut_partial(_token, test, frozenset(expected)))  #836 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(token)  #831 (line in Coconut source)


@_coconut_tco  #839 (line in Coconut source)
def _token(test: _coconut.typing.Callable[[T.Any], Maybe[T.Any]], expected: _Hints, st: _St, idx: int) -> _Reply:  #839 (line in Coconut source)
    _coconut_case_match_to_8 = test(st.inp[idx]) if idx < len(st.inp) else nothing  #840 (line in Coconut source)
    _coconut_case_match_check_8 = False  # type: _coconut.bool  #841 (line in Coconut source)
    if TYPE_CHECKING:  #841 (line in Coconut source)
        _coconut_case_match_to_8_orig = _coconut_case_match_to_8  #841 (line in Coconut source)
        _coconut_match_set_name_x = _coconut_sentinel  #841 (line in Coconut source)
        x = _coconut_sentinel  #841 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_8, Just):  #841 (line in Coconut source)
        _coconut_match_temp_117 = _coconut_match_fields(_coconut_case_match_to_8, Just, 'Just', 1)  # type: _coconut_matched_fields  #841 (line in Coconut source)
        if _coconut_match_temp_117 is not None:  #841 (line in Coconut source)
            _coconut_match_set_name_x = _coconut_match_temp_117[0]  #841 (line in Coconut source)
            _coconut_case_match_check_8 = True  #841 (line in Coconut source)
    if _coconut_case_match_check_8:  #841 (line in Coconut source)
        x = _coconut_match_set_name_x  #841 (line in Coconut source)
    if _coconut_case_match_check_8 is True:  #841 (line in Coconut source)
        return _Ok(x, idx + 1, st, _no_hints, True)  #841 (line in Coconut source)
    if _coconut_case_match_check_8 is False:  #842 (line in Coconut source)
        if TYPE_CHECKING:  #842 (line in Coconut source)
            _coconut_case_match_to_8 = _coconut_case_match_to_8_orig  #842 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_8, Nothing):  #842 (line in Coconut source)
            _coconut_match_temp_118 = _coconut_match_fields(_coconut_case_match_to_8, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #842 (line in Coconut source)
            if _coconut_match_temp_118 is not None:  #842 (line in Coconut source)
                _coconut_case_match_check_8 = True  #842 (line in Coconut source)
        if _coconut_case_match_check_8 is True:  #842 (line in Coconut source)
            return _coconut_tail_call_of(_failed)(st, idx, Just(_item_at(st, idx)), expected)  #842 (line in Coconut source)


    if _coconut_case_match_check_8 is False:  #840 (line in Coconut source)
        if TYPE_CHECKING:  #840 (line in Coconut source)
            _coconut_case_match_to_8 = _coconut_case_match_to_8_orig  #840 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_8, _coconut.unhandled_data_type(Just, 1)[0] or Just) or _coconut.isinstance(_coconut_case_match_to_8, _coconut.unhandled_data_type(Nothing, 0)[0] or Nothing):  #840 (line in Coconut source)
                _coconut.match_already_handled()  #840 (line in Coconut source)
            else:  #840 (line in Coconut source)
                _coconut.match_must_be_total(_coconut_case_match_to_8)  #840 (line in Coconut source)
                _coconut.match_unhandled(_coconut_case_match_to_8)  #840 (line in Coconut source)

    raise _coconut_MatchError('return match test(st.inp[idx]) if idx < len(st.inp) else nothing:', _coconut_case_match_to_8)  #840 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_token)  #839 (line in Coconut source)


def satisfy(pred: _coconut.typing.Callable[[T.Any], bool]) -> Parsec[T.Any]:  #845 (line in Coconut source)
    """
    satisfy :: MonadParsec e s m => (Token s -> Bool) -> m (Token s)
    """  #848 (line in Coconut source)
    return _Prim(lambda st, idx: (  #849 (line in Coconut source)
        _Ok(st.inp[idx], idx + 1, st, _no_hints, True)  #850 (line in Coconut source)
        if idx < len(st.inp) and pred(st.inp[idx])  #851 (line in Coconut source)
        else _failed(st, idx, Just(_item_at(st, idx)), _no_hints)))  #852 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(satisfy)  #845 (line in Coconut source)


def single(tok: T.Any) -> Parsec[T.Any]:  #856 (line in Coconut source)
    """
    single :: MonadParsec e s m => Token s -> m (Token s)
    -- exactly the token tok
    """  #860 (line in Coconut source)
    return _Prim(lambda st, idx: (  #861 (line in Coconut source)
        _Ok(tok, idx + 1, st, _no_hints, True)  #862 (line in Coconut source)
        if idx < len(st.inp) and st.inp[idx] == tok  #863 (line in Coconut source)
        else _failed(  #864 (line in Coconut source)
            st, idx, Just(_item_at(st, idx)), _coconut.frozenset([Tokens(_token_like(st.inp, tok))]))))  #865 (line in Coconut source)


#: anySingle :: MonadParsec e s m => m (Token s)
if not TYPE_CHECKING: _coconut_lazy_annotate_def(single)  #856 (line in Coconut source)


anySingle: Parsec[T.Any] = satisfy(const(True))  #871 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #871 (line in Coconut source)


@_coconut_tco  #874 (line in Coconut source)
def anySingleBut(tok: T.Any) -> Parsec[T.Any]:  #874 (line in Coconut source)
    """
    anySingleBut :: MonadParsec e s m => Token s -> m (Token s)
    """  #877 (line in Coconut source)
    return _coconut_tail_call_of(satisfy)(((lambda _: _ != tok) if TYPE_CHECKING else _coconut_implicit_lambda(lambda _=None: _ != tok)))  #878 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(anySingleBut)  #874 (line in Coconut source)


@_coconut_tco  #881 (line in Coconut source)
def oneOf(toks: T.Any) -> Parsec[T.Any]:  #881 (line in Coconut source)
    """
    oneOf :: (Foldable f, MonadParsec e s m) => f (Token s) -> m (Token s)
    """  #884 (line in Coconut source)
    return _coconut_tail_call_of(satisfy)(((lambda _: _ in toks) if TYPE_CHECKING else _coconut_implicit_lambda(lambda _=None: _ in toks)))  #885 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(oneOf)  #881 (line in Coconut source)


@_coconut_tco  #888 (line in Coconut source)
def noneOf(toks: T.Any) -> Parsec[T.Any]:  #888 (line in Coconut source)
    """
    noneOf :: (Foldable f, MonadParsec e s m) => f (Token s) -> m (Token s)
    """  #891 (line in Coconut source)
    return _coconut_tail_call_of(satisfy)(((lambda _: _ not in toks) if TYPE_CHECKING else _coconut_implicit_lambda(lambda _=None: _ not in toks)))  #892 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(noneOf)  #888 (line in Coconut source)


def tokens(same: _coconut.typing.Callable[[T.Any, T.Any], bool], toks: T.Any) -> Parsec[T.Any]:  #895 (line in Coconut source)
    """
    tokens :: MonadParsec e s m => (Tokens s -> Tokens s -> Bool) -> Tokens s -> m (Tokens s)
    -- as many tokens as toks has, if same(toks, those tokens); it gives the
    --  ones in the input, and never consumes input if it fails
    """  #900 (line in Coconut source)
    return _Prim(_coconut_partial(_tokens, same, toks))  #901 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(tokens)  #895 (line in Coconut source)


@_coconut_tco  #904 (line in Coconut source)
def _tokens(same: _coconut.typing.Callable[[T.Any, T.Any], bool], toks: T.Any, st: _St, idx: int) -> _Reply:  #904 (line in Coconut source)
    _coconut_where_end_0 = idx + len(toks)  #914 (line in Coconut source)
    _coconut_where_found_0 = st.inp[idx:_coconut_where_end_0]  #915 (line in Coconut source)


    if len(_coconut_where_found_0) == len(toks) and same(toks, _coconut_where_found_0):  #906 (line in Coconut source)
        return _Ok(_coconut_where_found_0, _coconut_where_end_0, st, _no_hints, _coconut_where_end_0 > idx)  #906 (line in Coconut source)
    return _coconut_tail_call_of(_failed)(  #907 (line in Coconut source)
            st,  #908 (line in Coconut source)
            idx,  #909 (line in Coconut source)
            Just(Tokens(_chunk(st.inp, idx, _coconut_where_end_0)) if len(_coconut_where_found_0) else EndOfInput()),  #910 (line in Coconut source)
            _coconut.frozenset([Tokens(_chunk(toks, 0, len(toks)))]))  #911 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_tokens)  #904 (line in Coconut source)


@_coconut_tco  #918 (line in Coconut source)
def chunk(toks: T.Any) -> Parsec[T.Any]:  #918 (line in Coconut source)
    """
    chunk :: MonadParsec e s m => Tokens s -> m (Tokens s)
    -- exactly the tokens toks
    """  #922 (line in Coconut source)
    return _coconut_tail_call_of(tokens)((_coconut.operator.eq), toks)  #923 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(chunk)  #918 (line in Coconut source)


def takeWhileP(name: Maybe[str], pred: _coconut.typing.Callable[[T.Any], bool]) -> Parsec[T.Any]:  #926 (line in Coconut source)
    """
    takeWhileP :: MonadParsec e s m => Maybe String -> (Token s -> Bool) -> m (Tokens s)
    -- as many tokens as satisfy pred, in one chunk (which is much faster
    --  than many(satisfy(pred))); name is what errors call one of them
    """  #931 (line in Coconut source)
    _coconut_where_hints_0 = _named(name)  #935 (line in Coconut source)


    return _Prim(lambda st, idx: ((lambda end: (  #932 (line in Coconut source)
        _Ok(st.inp[idx:end], end, st, _coconut_where_hints_0, end >  #933 (line in Coconut source)
        idx))))(_span(pred, st.inp, idx)))  #932 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(takeWhileP)  #926 (line in Coconut source)


def takeWhile1P(name: Maybe[str], pred: _coconut.typing.Callable[[T.Any], bool]) -> Parsec[T.Any]:  #938 (line in Coconut source)
    """
    takeWhile1P :: MonadParsec e s m => Maybe String -> (Token s -> Bool) -> m (Tokens s)
    -- like takeWhileP, but fails if there aren't any
    """  #942 (line in Coconut source)
    _coconut_where_hints_1 = _named(name)  #947 (line in Coconut source)


    return _Prim(lambda st, idx: ((lambda end: (  #943 (line in Coconut source)
        _Ok(st.inp[idx:end], end, st, _coconut_where_hints_1, True) if end > idx  #944 (line in Coconut source)
        else _failed(st, idx, Just(_item_at(st, idx)), _coconut_where_hints_1))))(  #945 (line in Coconut source)
        _span(pred, st.inp, idx)))  #943 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(takeWhile1P)  #938 (line in Coconut source)


_coconut_typevar_A_14 = _coconut.typing.TypeVar("_coconut_typevar_A_14", infer_variance=True)  #950 (line in Coconut source)

def scanned(name: Maybe[str], func: _coconut.typing.Callable[[T.Any, int], _coconut.typing.Optional[(_coconut.typing.Tuple[_coconut_typevar_A_14, int])]]) -> Parsec[_coconut_typevar_A_14]:  #950 (line in Coconut source)
    """
    scanned :: Maybe String -> (s -> Int -> Maybe (a, Int)) -> Parsec e s a
    -- (not from megaparsec) what a function finds at an index of the input,
    --  with the index after it, or None if there isn't anything. It's a quick
    --  way to parse a token, such as with a Python regular expression.
    """  #956 (line in Coconut source)
    _coconut_where_hints_2 = _named(name)  #961 (line in Coconut source)


    return _Prim(lambda st, idx: ((lambda found: (  #957 (line in Coconut source)
        _Ok(found[0], found[1], st, _coconut_where_hints_2 if found[1] == idx else _no_hints, found[1] > idx) if found is not None  #958 (line in Coconut source)
        else _failed(st, idx, Just(_item_at(st, idx)), _coconut_where_hints_2))))(  #959 (line in Coconut source)
        func(st.inp, idx)))  #957 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(scanned)  #950 (line in Coconut source)


def takeP(name: Maybe[str], n: int) -> Parsec[T.Any]:  #964 (line in Coconut source)
    """
    takeP :: MonadParsec e s m => Maybe String -> Int -> m (Tokens s)
    -- exactly n tokens, whatever they are
    """  #968 (line in Coconut source)
    _coconut_where_size_0 = max(n, 0)  #973 (line in Coconut source)


    return _Prim(lambda st, idx: (  #969 (line in Coconut source)
        _Ok(st.inp[idx:idx + _coconut_where_size_0], idx + _coconut_where_size_0, st, _no_hints, _coconut_where_size_0 > 0) if idx + _coconut_where_size_0 <= len(st.inp)  #970 (line in Coconut source)
        else _Failed(TrivialError(len(st.inp) + st.shift, Just(EndOfInput()), _named(name)), idx, st, False)))  #971 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(takeP)  #964 (line in Coconut source)


if TYPE_CHECKING:  #976 (line in Coconut source)
    def _named(name: Maybe[str]) -> _Hints:  #976 (line in Coconut source)

        _coconut_case_fields_2 = _coconut_match_fields(None, Just, 'Just', 1)  # type: _coconut_matched_fields  #978 (line in Coconut source)
        if _coconut.isinstance(name, Just):  #978 (line in Coconut source)
            _coconut_case_name_0 = _coconut.fields_of(Just)(name)[0]  #978 (line in Coconut source)
            if _coconut_case_name_0:  #978 (line in Coconut source)
                return _coconut.frozenset([Label(_coconut_case_name_0)])  #978 (line in Coconut source)
        return _no_hints  #979 (line in Coconut source)


#: takeRest :: MonadParsec e s m => m (Tokens s)
#: -- the rest of the input
else:  #976 (line in Coconut source)
    @_coconut_match_params('1 name', {"name": 'Maybe[str]', "return": '_Hints'})  #976 (line in Coconut source)
    def _named(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #976 (line in Coconut source)

        _coconut_match_check_12 = False  # type: _coconut.bool  #976 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #976 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #976 (line in Coconut source)
        if not _coconut_match_check_12:  #978 (line in Coconut source)
            if _coconut_match_args_len == 1:  #978 (line in Coconut source)
                _coconut_match_temp_119 = _coconut_match_args[0]  #978 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_119, Just):  #978 (line in Coconut source)
                    _coconut_match_temp_120 = _coconut_match_fields(_coconut_match_temp_119, Just, 'Just', 1)  # type: _coconut_matched_fields  #978 (line in Coconut source)
                    if _coconut_match_temp_120 is not None:  #978 (line in Coconut source)
                        _coconut_match_set_name_name = _coconut_match_temp_120[0]  #978 (line in Coconut source)
                        if not _coconut_match_kwargs:  #978 (line in Coconut source)
                            _coconut_match_check_12 = True  #978 (line in Coconut source)
            if _coconut_match_check_12:  #978 (line in Coconut source)
                name = _coconut_match_set_name_name  #978 (line in Coconut source)
                if name:  #978 (line in Coconut source)

                    return _coconut.frozenset([Label(name)])  #978 (line in Coconut source)
                else:  #978 (line in Coconut source)
                    _coconut_match_check_12 = False  #978 (line in Coconut source)

        if not _coconut_match_check_12:  #979 (line in Coconut source)
            if _coconut_match_args_len == 1:  #979 (line in Coconut source)
                if not _coconut_match_kwargs:  #979 (line in Coconut source)
                    _coconut_match_check_12 = True  #979 (line in Coconut source)
            if _coconut_match_check_12:  #979 (line in Coconut source)

                return _no_hints  #979 (line in Coconut source)





        if _coconut_match_check_12 is False:  #976 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _named:', _coconut_match_args, _coconut_match_kwargs)  #976 (line in Coconut source)




takeRest: Parsec[T.Any] = takeWhileP(nothing, const(True))  #984 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #984 (line in Coconut source)

#: atEnd :: MonadParsec e s m => m Bool
atEnd: Parsec[bool] = _Prim(  #987 (line in Coconut source)
    lambda st, idx: _Ok(idx >= len(st.inp), idx, st, _no_hints, False))  #988 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #987 (line in Coconut source)


# The parser's state:


@_coconut_tco  #995 (line in Coconut source)
def _state(st: _St, idx: int) -> State:  #995 (line in Coconut source)
    return _coconut_tail_call_of(State)(st.inp[idx:], idx + st.shift, _pos_state(st.source), st.errors)  #996 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_state)  #995 (line in Coconut source)


def _from_state(state: State) -> _St:  #999 (line in Coconut source)
    return _St(  #1000 (line in Coconut source)
        state.stateInput,  #1001 (line in Coconut source)
        state.stateOffset,  #1002 (line in Coconut source)
        _source(state.statePosState),  #1003 (line in Coconut source)
        list(state.stateParseErrors))  #1004 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_from_state)  #999 (line in Coconut source)


_coconut_typevar_A_15 = _coconut.typing.TypeVar("_coconut_typevar_A_15", infer_variance=True)  #1008 (line in Coconut source)

def _query(func: _coconut.typing.Callable[[_St, int], _coconut_typevar_A_15]) -> Parsec[_coconut_typevar_A_15]:  #1008 (line in Coconut source)
    return _Prim(lambda st, idx: _Ok(func(st, idx), idx, st, _no_hints, False))  #1009 (line in Coconut source)


#: getParserState :: MonadParsec e s m => m (State s e)
if not TYPE_CHECKING: _coconut_lazy_annotate_def(_query)  #1008 (line in Coconut source)


getParserState: Parsec[State] = _query(_state)  #1013 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #1013 (line in Coconut source)

#: getInput :: MonadParsec e s m => m s
#: -- the rest of the input
getInput: Parsec[T.Any] = _query(lambda st, idx: st.inp[idx:])  #1017 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #1017 (line in Coconut source)

#: getOffset :: MonadParsec e s m => m Int
#: -- how many tokens have been parsed (much faster than getSourcePos)
getOffset: Parsec[int] = _query(lambda st, idx: idx + st.shift)  #1021 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #1021 (line in Coconut source)

_errors: Parsec[T.List[ParseError]] = _query(lambda st, _: st.errors)  #1023 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #1023 (line in Coconut source)


def _set_errors(errors: T.List[ParseError]) -> Parsec[Unit]:  #1026 (line in Coconut source)
    return _Prim(lambda st, idx: _Ok((), idx, st._replace(errors=errors), _no_hints, False))  #1027 (line in Coconut source)


#: getSourcePos :: MonadParsec e s m => m SourcePos
#: -- the current line and column (which takes time to find)
if not TYPE_CHECKING: _coconut_lazy_annotate_def(_set_errors)  #1026 (line in Coconut source)


getSourcePos: Parsec[SourcePos] = _Prim(lambda st, idx:  #1032 (line in Coconut source)
    ((lambda source: _Ok(source.pos, idx, st._replace(source=source), _no_hints, False)))(  #1033 (line in Coconut source)
    _move_to(idx + st.shift, st.source)))  #1032 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #1032 (line in Coconut source)


def updateParserState(func: _coconut.typing.Callable[[State], State]) -> Parsec[Unit]:  #1037 (line in Coconut source)
    """
    updateParserState :: MonadParsec e s m => (State s e -> State s e) -> m ()
    """  #1040 (line in Coconut source)
    return _Prim(lambda st, idx: _Ok((), 0, _from_state(func(_state(st, idx))), _no_hints, False))  #1041 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(updateParserState)  #1037 (line in Coconut source)


@_coconut_tco  #1044 (line in Coconut source)
def setParserState(state: State) -> Parsec[Unit]:  #1044 (line in Coconut source)
    """
    setParserState :: MonadParsec e s m => State s e -> m ()
    """  #1047 (line in Coconut source)
    return _coconut_tail_call_of(updateParserState)(const(state))  #1048 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(setParserState)  #1044 (line in Coconut source)


def setInput(inp: T.Any) -> Parsec[Unit]:  #1051 (line in Coconut source)
    """
    setInput :: MonadParsec e s m => s -> m ()
    -- goes on with inp in place of the rest of the input
    """  #1055 (line in Coconut source)
    return _Prim(  #1056 (line in Coconut source)
        lambda st, idx: _Ok(  #1057 (line in Coconut source)
            (), 0, st._replace(inp=inp, shift=idx + st.shift), _no_hints, False))  #1058 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(setInput)  #1051 (line in Coconut source)


def setOffset(offset: int) -> Parsec[Unit]:  #1063 (line in Coconut source)
    """
    setOffset :: MonadParsec e s m => Int -> m ()
    """  #1066 (line in Coconut source)
    return _Prim(lambda st, idx: _Ok((), idx, st._replace(shift=offset - idx), _no_hints, False))  #1067 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(setOffset)  #1063 (line in Coconut source)


if TYPE_CHECKING:  #1070 (line in Coconut source)
    _coconut_typevar_A_16 = _coconut.typing.TypeVar("_coconut_typevar_A_16", infer_variance=True)  #1070 (line in Coconut source)
    @_coconut.typing.overload  #1070 (line in Coconut source)
    @_coconut_tco  #1070 (line in Coconut source)
    def match_(p: Parsec[_coconut_typevar_A_16]) -> Parsec[(_coconut.typing.Tuple[T.Any, _coconut_typevar_A_16])]:  #1070 (line in Coconut source)
        """
    match :: MonadParsec e s m => m a -> m (Tokens s, a)
    -- p's result, along with the part of the input that it parsed
    """  #1070 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #1070 (line in Coconut source)
    @_coconut.typing.overload  #1070 (line in Coconut source)
    @_coconut_tco  #1070 (line in Coconut source)
    def match_(p: T.Any) -> T.Any:  #1070 (line in Coconut source)
        """
    match :: MonadParsec e s m => m a -> m (Tokens s, a)
    -- p's result, along with the part of the input that it parsed
    """  #1070 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #1070 (line in Coconut source)
    @_coconut_tco  #1070 (line in Coconut source)
    def match_(*_coconut_args: _coconut.typing.Any, **_coconut_kwargs: _coconut.typing.Any):  #1070 (line in Coconut source)
        """
    match :: MonadParsec e s m => m a -> m (Tokens s, a)
    -- p's result, along with the part of the input that it parsed
    """  #1070 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #1070 (line in Coconut source)
else:  #1070 (line in Coconut source)
    @_coconut_tco  #1070 (line in Coconut source)
    @_coconut_match_params('0 p')  #1074 (line in Coconut source)
    def match_(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #1070 (line in Coconut source)
        """
    match :: MonadParsec e s m => m a -> m (Tokens s, a)
    -- p's result, along with the part of the input that it parsed
    """  #1070 (line in Coconut source)

        _coconut_match_check_13 = False  # type: _coconut.bool  #1070 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #1070 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #1070 (line in Coconut source)
        if not _coconut_match_check_13:  #1077 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("p" in _coconut_match_kwargs)):  #1077 (line in Coconut source)
                _coconut_match_temp_121 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("p")  #1077 (line in Coconut source)
                _coconut_match_set_name_p = _coconut_match_temp_121  #1077 (line in Coconut source)
                if not _coconut_match_kwargs:  #1077 (line in Coconut source)
                    _coconut_match_check_13 = True  #1077 (line in Coconut source)
            if _coconut_match_check_13:  #1077 (line in Coconut source)
                p = _coconut_match_set_name_p  #1077 (line in Coconut source)

                if TYPE_CHECKING:  #1080 (line in Coconut source)
                    _coconut_lambda_0 = (lambda _coconut_lambda_arg_0: ([(((bind)(p, (lambda x: getOffset.__fmap__(lambda end: (inp[start:start + end - offset], x)))))) for [inp, start, offset] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #1080 (line in Coconut source)
                else:  #1080 (line in Coconut source)
                    @_coconut_tco  #1080 (line in Coconut source)
                    @_coconut_match_params('1 _coconut_match_arg_0')  #1080 (line in Coconut source)
                    def _coconut_lambda_0(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #1080 (line in Coconut source)
                        _coconut_match_check_14 = False  #1080 (line in Coconut source)
                        if TYPE_CHECKING:  #1080 (line in Coconut source)
                            _coconut_match_set_name_inp = _coconut_sentinel  #1080 (line in Coconut source)
                            _coconut_match_set_name_start = _coconut_sentinel  #1080 (line in Coconut source)
                            _coconut_match_set_name_offset = _coconut_sentinel  #1080 (line in Coconut source)
                            inp = _coconut_sentinel  #1080 (line in Coconut source)
                            start = _coconut_sentinel  #1080 (line in Coconut source)
                            offset = _coconut_sentinel  #1080 (line in Coconut source)
                        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #1080 (line in Coconut source)

                        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #1080 (line in Coconut source)
                        if _coconut_match_args_len == 1:  #1080 (line in Coconut source)
                            _coconut_match_temp_122 = _coconut_match_args[0]  #1080 (line in Coconut source)
                            if ((_coconut.isinstance(_coconut_match_temp_122, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_122, _coconut.list) or _coconut.isinstance(_coconut_match_temp_122, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_122) == 3):  #1080 (line in Coconut source)
                                _coconut_match_set_name_inp = _coconut_match_temp_122[0]  #1080 (line in Coconut source)
                                _coconut_match_set_name_start = _coconut_match_temp_122[1]  #1080 (line in Coconut source)
                                _coconut_match_set_name_offset = _coconut_match_temp_122[2]  #1080 (line in Coconut source)
                                if not _coconut_match_kwargs:  #1080 (line in Coconut source)
                                    _coconut_match_check_14 = True  #1080 (line in Coconut source)
                        if _coconut_match_check_14:  #1080 (line in Coconut source)
                            inp = _coconut_match_set_name_inp  #1080 (line in Coconut source)
                            start = _coconut_match_set_name_start  #1080 (line in Coconut source)
                            offset = _coconut_match_set_name_offset  #1080 (line in Coconut source)
                        if _coconut_match_check_14 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_122, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_122, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_122, _coconut.str_like_types)):  #1080 (line in Coconut source)
                            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case(p) = _query((st, idx) => (st.inp, idx, idx + st.shift)).__bind__(def ((inp, start, offset)) => (\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #1080 (line in Coconut source)
                        if _coconut_match_check_14 is False:  #1080 (line in Coconut source)
                            raise _coconut_FunctionMatchError('case(p) = _query((st, idx) => (st.inp, idx, idx + st.shift)).__bind__(def ((inp, start, offset)) => (', _coconut_match_args, _coconut_match_kwargs)  #1080 (line in Coconut source)
                        return _coconut_tail_call_of((bind))(p, (lambda x: getOffset.__fmap__(lambda end: (inp[start:start + end - offset], x))))  #1080 (line in Coconut source)

                return _coconut_tail_call_of(_query(lambda st, idx: (st.inp, idx, idx + st.shift)).__bind__)(  #1077 (line in Coconut source)
                    ((lambda _coconut_lambda_arg_0: ([(((bind)(p, (lambda x: getOffset.__fmap__(lambda end: (inp[start:start + end - offset], x)))))) for  #1078 (line in Coconut source)
                    [inp, start, offset] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_0))  #1077 (line in Coconut source)


# Control.Monad.Combinators, with the types that they have for Parsec (and any for a transformer over it):



        if _coconut_match_check_13 is False:  #1070 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def match_[A]:', _coconut_match_args, _coconut_match_kwargs)  #1070 (line in Coconut source)




if TYPE_CHECKING:  #1085 (line in Coconut source)
    _coconut_typevar_A_17 = _coconut.typing.TypeVar("_coconut_typevar_A_17", infer_variance=True)  #1085 (line in Coconut source)
    @_coconut.typing.overload  #1085 (line in Coconut source)
    @_coconut_tco  #1085 (line in Coconut source)
    def many(p: Parsec[_coconut_typevar_A_17]) -> Parsec[T.List[_coconut_typevar_A_17]]:  #1085 (line in Coconut source)
        """
    many :: Parsec e s a -> Parsec e s [a]
    -- p zero or more times (p must consume input when it succeeds)
    """  #1085 (line in Coconut source)

        _coconut_where_q_0 = _parser(p)  #1093 (line in Coconut source)


        return _Many(_coconut_where_q_0) if (isinstance)(_coconut_where_q_0, Liftable) else _A.many(_coconut_where_q_0)  # type: ignore  #1092 (line in Coconut source)

    @_coconut.typing.overload  #1085 (line in Coconut source)
    @_coconut_tco  #1085 (line in Coconut source)
    def many(p: T.Any) -> T.Any:  #1085 (line in Coconut source)
        """
    many :: Parsec e s a -> Parsec e s [a]
    -- p zero or more times (p must consume input when it succeeds)
    """  #1085 (line in Coconut source)

        _coconut_where_q_0 = _parser(p)  #1093 (line in Coconut source)


        return _Many(_coconut_where_q_0) if (isinstance)(_coconut_where_q_0, Liftable) else _A.many(_coconut_where_q_0)  # type: ignore  #1092 (line in Coconut source)

    @_coconut_tco  #1085 (line in Coconut source)
    def many(*_coconut_args: _coconut.typing.Any, **_coconut_kwargs: _coconut.typing.Any):  #1085 (line in Coconut source)
        """
    many :: Parsec e s a -> Parsec e s [a]
    -- p zero or more times (p must consume input when it succeeds)
    """  #1085 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #1085 (line in Coconut source)
else:  #1085 (line in Coconut source)
    @_coconut_tco  #1085 (line in Coconut source)
    @_coconut_match_params('0 p')  #1089 (line in Coconut source)
    def many(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #1085 (line in Coconut source)
        """
    many :: Parsec e s a -> Parsec e s [a]
    -- p zero or more times (p must consume input when it succeeds)
    """  #1085 (line in Coconut source)

        _coconut_match_check_15 = False  # type: _coconut.bool  #1085 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #1085 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #1085 (line in Coconut source)
        if not _coconut_match_check_15:  # type: ignore  #1092 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("p" in _coconut_match_kwargs)):  # type: ignore  #1092 (line in Coconut source)
                _coconut_match_temp_123 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("p")  # type: ignore  #1092 (line in Coconut source)
                _coconut_match_set_name_p = _coconut_match_temp_123  # type: ignore  #1092 (line in Coconut source)
                if not _coconut_match_kwargs:  # type: ignore  #1092 (line in Coconut source)
                    _coconut_match_check_15 = True  # type: ignore  #1092 (line in Coconut source)
            if _coconut_match_check_15:  # type: ignore  #1092 (line in Coconut source)
                p = _coconut_match_set_name_p  # type: ignore  #1092 (line in Coconut source)

                _coconut_where_q_0 = _parser(p)  #1093 (line in Coconut source)


                if (isinstance)(_coconut_where_q_0, Liftable):  # type: ignore  #1092 (line in Coconut source)
                    return _Many(_coconut_where_q_0)  # type: ignore  #1092 (line in Coconut source)
                return _coconut_tail_call_of(_A.many)(_coconut_where_q_0)  # type: ignore  #1092 (line in Coconut source)


        if _coconut_match_check_15 is False:  #1085 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def many[A]:', _coconut_match_args, _coconut_match_kwargs)  #1085 (line in Coconut source)




if TYPE_CHECKING:  #1096 (line in Coconut source)
    _coconut_typevar_A_18 = _coconut.typing.TypeVar("_coconut_typevar_A_18", infer_variance=True)  #1096 (line in Coconut source)
    @_coconut.typing.overload  #1096 (line in Coconut source)
    @_coconut_tco  #1096 (line in Coconut source)
    def some(p: Parsec[_coconut_typevar_A_18]) -> Parsec[T.List[_coconut_typevar_A_18]]:  #1096 (line in Coconut source)
        """
    some :: Parsec e s a -> Parsec e s [a]
    -- p one or more times
    """  #1096 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #1096 (line in Coconut source)
    @_coconut.typing.overload  #1096 (line in Coconut source)
    @_coconut_tco  #1096 (line in Coconut source)
    def some(p: T.Any) -> T.Any:  #1096 (line in Coconut source)
        """
    some :: Parsec e s a -> Parsec e s [a]
    -- p one or more times
    """  #1096 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #1096 (line in Coconut source)
    @_coconut_tco  #1096 (line in Coconut source)
    def some(*_coconut_args: _coconut.typing.Any, **_coconut_kwargs: _coconut.typing.Any):  #1096 (line in Coconut source)
        """
    some :: Parsec e s a -> Parsec e s [a]
    -- p one or more times
    """  #1096 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #1096 (line in Coconut source)
else:  #1096 (line in Coconut source)
    @_coconut_tco  #1096 (line in Coconut source)
    @_coconut_match_params('0 p')  #1100 (line in Coconut source)
    def some(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #1096 (line in Coconut source)
        """
    some :: Parsec e s a -> Parsec e s [a]
    -- p one or more times
    """  #1096 (line in Coconut source)

        _coconut_match_check_16 = False  # type: _coconut.bool  #1096 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #1096 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #1096 (line in Coconut source)
        if not _coconut_match_check_16:  #1103 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("p" in _coconut_match_kwargs)):  #1103 (line in Coconut source)
                _coconut_match_temp_124 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("p")  #1103 (line in Coconut source)
                _coconut_match_set_name_p = _coconut_match_temp_124  #1103 (line in Coconut source)
                if not _coconut_match_kwargs:  #1103 (line in Coconut source)
                    _coconut_match_check_16 = True  #1103 (line in Coconut source)
            if _coconut_match_check_16:  #1103 (line in Coconut source)
                p = _coconut_match_set_name_p  #1103 (line in Coconut source)

                _coconut_where_q_1 = _parser(p)  #1106 (line in Coconut source)


                if (isinstance)(_coconut_where_q_1, Liftable):  #1104 (line in Coconut source)
                    return _Bind(_coconut_where_q_1, lambda x: many(_coconut_where_q_1).__fmap__(lambda xs: [x,] + xs), (_coconut_where_q_1,))  #1104 (line in Coconut source)
                return _coconut_tail_call_of(_A.some)(_coconut_where_q_1)  #1104 (line in Coconut source)


        if _coconut_match_check_16 is False:  #1096 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def some[A]:', _coconut_match_args, _coconut_match_kwargs)  #1096 (line in Coconut source)




if TYPE_CHECKING:  #1109 (line in Coconut source)
    _coconut_typevar_A_19 = _coconut.typing.TypeVar("_coconut_typevar_A_19", infer_variance=True)  #1109 (line in Coconut source)
    @_coconut.typing.overload  #1109 (line in Coconut source)
    @_coconut_tco  #1109 (line in Coconut source)
    def optional(p: Parsec[_coconut_typevar_A_19]) -> Parsec[Maybe[_coconut_typevar_A_19]]:  #1109 (line in Coconut source)
        """
    optional :: Parsec e s a -> Parsec e s (Maybe a)
    """  #1109 (line in Coconut source)

        return _made_of((p,), _C.optional(_parser(p)))  #1115 (line in Coconut source)


    @_coconut.typing.overload  #1109 (line in Coconut source)
    @_coconut_tco  #1109 (line in Coconut source)
    def optional(p: T.Any) -> T.Any:  #1109 (line in Coconut source)
        """
    optional :: Parsec e s a -> Parsec e s (Maybe a)
    """  #1109 (line in Coconut source)

        return _made_of((p,), _C.optional(_parser(p)))  #1115 (line in Coconut source)


    @_coconut_tco  #1109 (line in Coconut source)
    def optional(*_coconut_args: _coconut.typing.Any, **_coconut_kwargs: _coconut.typing.Any):  #1109 (line in Coconut source)
        """
    optional :: Parsec e s a -> Parsec e s (Maybe a)
    """  #1109 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #1109 (line in Coconut source)
else:  #1109 (line in Coconut source)
    @_coconut_tco  #1109 (line in Coconut source)
    @_coconut_match_params('0 p')  #1112 (line in Coconut source)
    def optional(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #1109 (line in Coconut source)
        """
    optional :: Parsec e s a -> Parsec e s (Maybe a)
    """  #1109 (line in Coconut source)

        _coconut_match_check_17 = False  # type: _coconut.bool  #1109 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #1109 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #1109 (line in Coconut source)
        if not _coconut_match_check_17:  #1115 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("p" in _coconut_match_kwargs)):  #1115 (line in Coconut source)
                _coconut_match_temp_125 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("p")  #1115 (line in Coconut source)
                _coconut_match_set_name_p = _coconut_match_temp_125  #1115 (line in Coconut source)
                if not _coconut_match_kwargs:  #1115 (line in Coconut source)
                    _coconut_match_check_17 = True  #1115 (line in Coconut source)
            if _coconut_match_check_17:  #1115 (line in Coconut source)
                p = _coconut_match_set_name_p  #1115 (line in Coconut source)

                return _coconut_tail_call_of(_made_of)((p,), _C.optional(_parser(p)))  #1115 (line in Coconut source)



        if _coconut_match_check_17 is False:  #1109 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def \\optional[A]:', _coconut_match_args, _coconut_match_kwargs)  #1109 (line in Coconut source)




if TYPE_CHECKING:  #1118 (line in Coconut source)
    _coconut_typevar_A_20 = _coconut.typing.TypeVar("_coconut_typevar_A_20", infer_variance=True)  #1118 (line in Coconut source)
    _coconut_typevar_B_4 = _coconut.typing.TypeVar("_coconut_typevar_B_4", infer_variance=True)  #1118 (line in Coconut source)
    @_coconut.typing.overload  #1118 (line in Coconut source)
    @_coconut_tco  #1118 (line in Coconut source)
    def option(x: _coconut_typevar_A_20, p: Parsec[_coconut_typevar_B_4]) -> Parsec[_coconut.typing.Union[_coconut_typevar_A_20, _coconut_typevar_B_4]]:  #1118 (line in Coconut source)
        """
    option :: a -> Parsec e s a -> Parsec e s a
    -- p, or x if it fails without consuming input
    """  #1118 (line in Coconut source)

        return _C.option(x, _parser(p))  #1125 (line in Coconut source)


    @_coconut.typing.overload  #1118 (line in Coconut source)
    @_coconut_tco  #1118 (line in Coconut source)
    def option(x: _coconut_typevar_A_20, p: T.Any) -> T.Any:  #1118 (line in Coconut source)
        """
    option :: a -> Parsec e s a -> Parsec e s a
    -- p, or x if it fails without consuming input
    """  #1118 (line in Coconut source)

        return _C.option(x, _parser(p))  #1125 (line in Coconut source)


    @_coconut_tco  #1118 (line in Coconut source)
    def option(*_coconut_args: _coconut.typing.Any, **_coconut_kwargs: _coconut.typing.Any):  #1118 (line in Coconut source)
        """
    option :: a -> Parsec e s a -> Parsec e s a
    -- p, or x if it fails without consuming input
    """  #1118 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #1118 (line in Coconut source)
else:  #1118 (line in Coconut source)
    @_coconut_tco  #1118 (line in Coconut source)
    @_coconut_match_params('0 x, p')  #1122 (line in Coconut source)
    def option(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #1118 (line in Coconut source)
        """
    option :: a -> Parsec e s a -> Parsec e s a
    -- p, or x if it fails without consuming input
    """  #1118 (line in Coconut source)

        _coconut_match_check_18 = False  # type: _coconut.bool  #1118 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #1118 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #1118 (line in Coconut source)
        if not _coconut_match_check_18:  #1125 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("p" in _coconut_match_kwargs)):  #1125 (line in Coconut source)
                _coconut_match_temp_126 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #1125 (line in Coconut source)
                _coconut_match_temp_127 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("p")  #1125 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_126  #1125 (line in Coconut source)
                _coconut_match_set_name_p = _coconut_match_temp_127  #1125 (line in Coconut source)
                if not _coconut_match_kwargs:  #1125 (line in Coconut source)
                    _coconut_match_check_18 = True  #1125 (line in Coconut source)
            if _coconut_match_check_18:  #1125 (line in Coconut source)
                x = _coconut_match_set_name_x  #1125 (line in Coconut source)
                p = _coconut_match_set_name_p  #1125 (line in Coconut source)

                return _coconut_tail_call_of(_C.option)(x, _parser(p))  #1125 (line in Coconut source)



        if _coconut_match_check_18 is False:  #1118 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def option[A, B]:', _coconut_match_args, _coconut_match_kwargs)  #1118 (line in Coconut source)




if TYPE_CHECKING:  #1128 (line in Coconut source)
    _coconut_typevar_A_21 = _coconut.typing.TypeVar("_coconut_typevar_A_21", infer_variance=True)  #1128 (line in Coconut source)
    @_coconut.typing.overload  #1128 (line in Coconut source)
    @_coconut_tco  #1128 (line in Coconut source)
    def choice(ps: _coconut.typing.Iterable[Parsec[_coconut_typevar_A_21]]) -> Parsec[_coconut_typevar_A_21]:  #1128 (line in Coconut source)
        """
    choice :: Foldable f => f (Parsec e s a) -> Parsec e s a
    """  #1128 (line in Coconut source)

        return _parser(_C.choice(ps))  #1134 (line in Coconut source)


    @_coconut.typing.overload  #1128 (line in Coconut source)
    @_coconut_tco  #1128 (line in Coconut source)
    def choice(ps: T.Any) -> T.Any:  #1128 (line in Coconut source)
        """
    choice :: Foldable f => f (Parsec e s a) -> Parsec e s a
    """  #1128 (line in Coconut source)

        return _parser(_C.choice(ps))  #1134 (line in Coconut source)


    @_coconut_tco  #1128 (line in Coconut source)
    def choice(*_coconut_args: _coconut.typing.Any, **_coconut_kwargs: _coconut.typing.Any):  #1128 (line in Coconut source)
        """
    choice :: Foldable f => f (Parsec e s a) -> Parsec e s a
    """  #1128 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #1128 (line in Coconut source)
else:  #1128 (line in Coconut source)
    @_coconut_tco  #1128 (line in Coconut source)
    @_coconut_match_params('0 ps')  #1131 (line in Coconut source)
    def choice(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #1128 (line in Coconut source)
        """
    choice :: Foldable f => f (Parsec e s a) -> Parsec e s a
    """  #1128 (line in Coconut source)

        _coconut_match_check_19 = False  # type: _coconut.bool  #1128 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #1128 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #1128 (line in Coconut source)
        if not _coconut_match_check_19:  #1134 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("ps" in _coconut_match_kwargs)):  #1134 (line in Coconut source)
                _coconut_match_temp_128 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("ps")  #1134 (line in Coconut source)
                _coconut_match_set_name_ps = _coconut_match_temp_128  #1134 (line in Coconut source)
                if not _coconut_match_kwargs:  #1134 (line in Coconut source)
                    _coconut_match_check_19 = True  #1134 (line in Coconut source)
            if _coconut_match_check_19:  #1134 (line in Coconut source)
                ps = _coconut_match_set_name_ps  #1134 (line in Coconut source)

                return _coconut_tail_call_of(_parser)(_C.choice(ps))  #1134 (line in Coconut source)



        if _coconut_match_check_19 is False:  #1128 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def choice[A]:', _coconut_match_args, _coconut_match_kwargs)  #1128 (line in Coconut source)




if TYPE_CHECKING:  #1137 (line in Coconut source)
    _coconut_typevar_A_22 = _coconut.typing.TypeVar("_coconut_typevar_A_22", infer_variance=True)  #1137 (line in Coconut source)
    @_coconut.typing.overload  #1137 (line in Coconut source)
    @_coconut_tco  #1137 (line in Coconut source)
    def between(open: Parsec[T.Any], close: Parsec[T.Any], p: Parsec[_coconut_typevar_A_22]) -> Parsec[_coconut_typevar_A_22]:  #1137 (line in Coconut source)
        """
    between :: Parsec e s open -> Parsec e s close -> Parsec e s a -> Parsec e s a
    """  #1137 (line in Coconut source)

        return _C.between(_parser(open), _parser(close), _parser(p))  #1143 (line in Coconut source)


    @_coconut.typing.overload  #1137 (line in Coconut source)
    @_coconut_tco  #1137 (line in Coconut source)
    def between(open: T.Any, close: T.Any, p: T.Any) -> T.Any:  #1137 (line in Coconut source)
        """
    between :: Parsec e s open -> Parsec e s close -> Parsec e s a -> Parsec e s a
    """  #1137 (line in Coconut source)

        return _C.between(_parser(open), _parser(close), _parser(p))  #1143 (line in Coconut source)


    @_coconut_tco  #1137 (line in Coconut source)
    def between(*_coconut_args: _coconut.typing.Any, **_coconut_kwargs: _coconut.typing.Any):  #1137 (line in Coconut source)
        """
    between :: Parsec e s open -> Parsec e s close -> Parsec e s a -> Parsec e s a
    """  #1137 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #1137 (line in Coconut source)
else:  #1137 (line in Coconut source)
    @_coconut_tco  #1137 (line in Coconut source)
    @_coconut_match_params('0 open, close, p')  #1140 (line in Coconut source)
    def between(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #1137 (line in Coconut source)
        """
    between :: Parsec e s open -> Parsec e s close -> Parsec e s a -> Parsec e s a
    """  #1137 (line in Coconut source)

        _coconut_match_check_20 = False  # type: _coconut.bool  #1137 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #1137 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #1137 (line in Coconut source)
        if not _coconut_match_check_20:  #1143 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("open" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("close" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("p" in _coconut_match_kwargs)):  #1143 (line in Coconut source)
                _coconut_match_temp_129 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("open")  #1143 (line in Coconut source)
                _coconut_match_temp_130 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("close")  #1143 (line in Coconut source)
                _coconut_match_temp_131 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("p")  #1143 (line in Coconut source)
                _coconut_match_set_name_open = _coconut_match_temp_129  #1143 (line in Coconut source)
                _coconut_match_set_name_close = _coconut_match_temp_130  #1143 (line in Coconut source)
                _coconut_match_set_name_p = _coconut_match_temp_131  #1143 (line in Coconut source)
                if not _coconut_match_kwargs:  #1143 (line in Coconut source)
                    _coconut_match_check_20 = True  #1143 (line in Coconut source)
            if _coconut_match_check_20:  #1143 (line in Coconut source)
                open = _coconut_match_set_name_open  #1143 (line in Coconut source)
                close = _coconut_match_set_name_close  #1143 (line in Coconut source)
                p = _coconut_match_set_name_p  #1143 (line in Coconut source)

                return _coconut_tail_call_of(_C.between)(_parser(open), _parser(close), _parser(p))  #1143 (line in Coconut source)



        if _coconut_match_check_20 is False:  #1137 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def between[A]:', _coconut_match_args, _coconut_match_kwargs)  #1137 (line in Coconut source)




if TYPE_CHECKING:  #1146 (line in Coconut source)
    _coconut_typevar_A_23 = _coconut.typing.TypeVar("_coconut_typevar_A_23", infer_variance=True)  #1146 (line in Coconut source)
    _coconut_typevar_B_5 = _coconut.typing.TypeVar("_coconut_typevar_B_5", infer_variance=True)  #1146 (line in Coconut source)
    @_coconut.typing.overload  #1146 (line in Coconut source)
    @_coconut_tco  #1146 (line in Coconut source)
    def eitherP(p: Parsec[_coconut_typevar_A_23], q: Parsec[_coconut_typevar_B_5]) -> Parsec[Either[_coconut_typevar_A_23, _coconut_typevar_B_5]]:  #1146 (line in Coconut source)
        """
    eitherP :: Parsec e s a -> Parsec e s b -> Parsec e s (Either a b)
    """  #1146 (line in Coconut source)

        return _made_of((p, q), _C.eitherP(_parser(p), _parser(q)))  #1152 (line in Coconut source)


    @_coconut.typing.overload  #1146 (line in Coconut source)
    @_coconut_tco  #1146 (line in Coconut source)
    def eitherP(p: T.Any, q: T.Any) -> T.Any:  #1146 (line in Coconut source)
        """
    eitherP :: Parsec e s a -> Parsec e s b -> Parsec e s (Either a b)
    """  #1146 (line in Coconut source)

        return _made_of((p, q), _C.eitherP(_parser(p), _parser(q)))  #1152 (line in Coconut source)


    @_coconut_tco  #1146 (line in Coconut source)
    def eitherP(*_coconut_args: _coconut.typing.Any, **_coconut_kwargs: _coconut.typing.Any):  #1146 (line in Coconut source)
        """
    eitherP :: Parsec e s a -> Parsec e s b -> Parsec e s (Either a b)
    """  #1146 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #1146 (line in Coconut source)
else:  #1146 (line in Coconut source)
    @_coconut_tco  #1146 (line in Coconut source)
    @_coconut_match_params('0 p, q')  #1149 (line in Coconut source)
    def eitherP(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #1146 (line in Coconut source)
        """
    eitherP :: Parsec e s a -> Parsec e s b -> Parsec e s (Either a b)
    """  #1146 (line in Coconut source)

        _coconut_match_check_21 = False  # type: _coconut.bool  #1146 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #1146 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #1146 (line in Coconut source)
        if not _coconut_match_check_21:  #1152 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("p" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("q" in _coconut_match_kwargs)):  #1152 (line in Coconut source)
                _coconut_match_temp_132 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("p")  #1152 (line in Coconut source)
                _coconut_match_temp_133 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("q")  #1152 (line in Coconut source)
                _coconut_match_set_name_p = _coconut_match_temp_132  #1152 (line in Coconut source)
                _coconut_match_set_name_q = _coconut_match_temp_133  #1152 (line in Coconut source)
                if not _coconut_match_kwargs:  #1152 (line in Coconut source)
                    _coconut_match_check_21 = True  #1152 (line in Coconut source)
            if _coconut_match_check_21:  #1152 (line in Coconut source)
                p = _coconut_match_set_name_p  #1152 (line in Coconut source)
                q = _coconut_match_set_name_q  #1152 (line in Coconut source)

                return _coconut_tail_call_of(_made_of)((p, q), _C.eitherP(_parser(p), _parser(q)))  #1152 (line in Coconut source)



        if _coconut_match_check_21 is False:  #1146 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def eitherP[A, B]:', _coconut_match_args, _coconut_match_kwargs)  #1146 (line in Coconut source)




if TYPE_CHECKING:  #1155 (line in Coconut source)
    _coconut_typevar_A_24 = _coconut.typing.TypeVar("_coconut_typevar_A_24", infer_variance=True)  #1155 (line in Coconut source)
    @_coconut.typing.overload  #1155 (line in Coconut source)
    @_coconut_tco  #1155 (line in Coconut source)
    def count(n: int, p: Parsec[_coconut_typevar_A_24]) -> Parsec[T.List[_coconut_typevar_A_24]]:  #1155 (line in Coconut source)
        """
    count :: Int -> Parsec e s a -> Parsec e s [a]
    -- p exactly n times
    """  #1155 (line in Coconut source)

        return _made_of((p,), _C.count(n, _parser(p)))  #1162 (line in Coconut source)


    @_coconut.typing.overload  #1155 (line in Coconut source)
    @_coconut_tco  #1155 (line in Coconut source)
    def count(n: int, p: T.Any) -> T.Any:  #1155 (line in Coconut source)
        """
    count :: Int -> Parsec e s a -> Parsec e s [a]
    -- p exactly n times
    """  #1155 (line in Coconut source)

        return _made_of((p,), _C.count(n, _parser(p)))  #1162 (line in Coconut source)


    @_coconut_tco  #1155 (line in Coconut source)
    def count(*_coconut_args: _coconut.typing.Any, **_coconut_kwargs: _coconut.typing.Any):  #1155 (line in Coconut source)
        """
    count :: Int -> Parsec e s a -> Parsec e s [a]
    -- p exactly n times
    """  #1155 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #1155 (line in Coconut source)
else:  #1155 (line in Coconut source)
    @_coconut_tco  #1155 (line in Coconut source)
    @_coconut_match_params('0 n, p')  #1159 (line in Coconut source)
    def count(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #1155 (line in Coconut source)
        """
    count :: Int -> Parsec e s a -> Parsec e s [a]
    -- p exactly n times
    """  #1155 (line in Coconut source)

        _coconut_match_check_22 = False  # type: _coconut.bool  #1155 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #1155 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #1155 (line in Coconut source)
        if not _coconut_match_check_22:  #1162 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("n" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("p" in _coconut_match_kwargs)):  #1162 (line in Coconut source)
                _coconut_match_temp_134 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("n")  #1162 (line in Coconut source)
                _coconut_match_temp_135 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("p")  #1162 (line in Coconut source)
                _coconut_match_set_name_n = _coconut_match_temp_134  #1162 (line in Coconut source)
                _coconut_match_set_name_p = _coconut_match_temp_135  #1162 (line in Coconut source)
                if not _coconut_match_kwargs:  #1162 (line in Coconut source)
                    _coconut_match_check_22 = True  #1162 (line in Coconut source)
            if _coconut_match_check_22:  #1162 (line in Coconut source)
                n = _coconut_match_set_name_n  #1162 (line in Coconut source)
                p = _coconut_match_set_name_p  #1162 (line in Coconut source)

                return _coconut_tail_call_of(_made_of)((p,), _C.count(n, _parser(p)))  #1162 (line in Coconut source)



        if _coconut_match_check_22 is False:  #1155 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def \\count[A]:', _coconut_match_args, _coconut_match_kwargs)  #1155 (line in Coconut source)




if TYPE_CHECKING:  #1165 (line in Coconut source)
    _coconut_typevar_A_25 = _coconut.typing.TypeVar("_coconut_typevar_A_25", infer_variance=True)  #1165 (line in Coconut source)
    @_coconut.typing.overload  #1165 (line in Coconut source)
    @_coconut_tco  #1165 (line in Coconut source)
    def count_(least: int, most: int, p: Parsec[_coconut_typevar_A_25]) -> Parsec[T.List[_coconut_typevar_A_25]]:  #1165 (line in Coconut source)
        """
    count' :: Int -> Int -> Parsec e s a -> Parsec e s [a]
    -- p from least to most times
    """  #1165 (line in Coconut source)

        return _made_of((p,), _C.count_(least, most, _parser(p)))  #1172 (line in Coconut source)


    @_coconut.typing.overload  #1165 (line in Coconut source)
    @_coconut_tco  #1165 (line in Coconut source)
    def count_(least: int, most: int, p: T.Any) -> T.Any:  #1165 (line in Coconut source)
        """
    count' :: Int -> Int -> Parsec e s a -> Parsec e s [a]
    -- p from least to most times
    """  #1165 (line in Coconut source)

        return _made_of((p,), _C.count_(least, most, _parser(p)))  #1172 (line in Coconut source)


    @_coconut_tco  #1165 (line in Coconut source)
    def count_(*_coconut_args: _coconut.typing.Any, **_coconut_kwargs: _coconut.typing.Any):  #1165 (line in Coconut source)
        """
    count' :: Int -> Int -> Parsec e s a -> Parsec e s [a]
    -- p from least to most times
    """  #1165 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #1165 (line in Coconut source)
else:  #1165 (line in Coconut source)
    @_coconut_tco  #1165 (line in Coconut source)
    @_coconut_match_params('0 least, most, p')  #1169 (line in Coconut source)
    def count_(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #1165 (line in Coconut source)
        """
    count' :: Int -> Int -> Parsec e s a -> Parsec e s [a]
    -- p from least to most times
    """  #1165 (line in Coconut source)

        _coconut_match_check_23 = False  # type: _coconut.bool  #1165 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #1165 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #1165 (line in Coconut source)
        if not _coconut_match_check_23:  #1172 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("least" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("most" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("p" in _coconut_match_kwargs)):  #1172 (line in Coconut source)
                _coconut_match_temp_136 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("least")  #1172 (line in Coconut source)
                _coconut_match_temp_137 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("most")  #1172 (line in Coconut source)
                _coconut_match_temp_138 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("p")  #1172 (line in Coconut source)
                _coconut_match_set_name_least = _coconut_match_temp_136  #1172 (line in Coconut source)
                _coconut_match_set_name_most = _coconut_match_temp_137  #1172 (line in Coconut source)
                _coconut_match_set_name_p = _coconut_match_temp_138  #1172 (line in Coconut source)
                if not _coconut_match_kwargs:  #1172 (line in Coconut source)
                    _coconut_match_check_23 = True  #1172 (line in Coconut source)
            if _coconut_match_check_23:  #1172 (line in Coconut source)
                least = _coconut_match_set_name_least  #1172 (line in Coconut source)
                most = _coconut_match_set_name_most  #1172 (line in Coconut source)
                p = _coconut_match_set_name_p  #1172 (line in Coconut source)

                return _coconut_tail_call_of(_made_of)((p,), _C.count_(least, most, _parser(p)))  #1172 (line in Coconut source)



        if _coconut_match_check_23 is False:  #1165 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def count_[A]:', _coconut_match_args, _coconut_match_kwargs)  #1165 (line in Coconut source)




if TYPE_CHECKING:  #1175 (line in Coconut source)
    _coconut_typevar_A_26 = _coconut.typing.TypeVar("_coconut_typevar_A_26", infer_variance=True)  #1175 (line in Coconut source)
    @_coconut.typing.overload  #1175 (line in Coconut source)
    @_coconut_tco  #1175 (line in Coconut source)
    def sepBy(p: Parsec[_coconut_typevar_A_26], sep: Parsec[T.Any]) -> Parsec[T.List[_coconut_typevar_A_26]]:  #1175 (line in Coconut source)
        """
    sepBy :: Parsec e s a -> Parsec e s sep -> Parsec e s [a]
    """  #1175 (line in Coconut source)

        return _made_of((p, sep), _C.sepBy(_parser(p), _parser(sep)))  #1181 (line in Coconut source)


    @_coconut.typing.overload  #1175 (line in Coconut source)
    @_coconut_tco  #1175 (line in Coconut source)
    def sepBy(p: T.Any, sep: T.Any) -> T.Any:  #1175 (line in Coconut source)
        """
    sepBy :: Parsec e s a -> Parsec e s sep -> Parsec e s [a]
    """  #1175 (line in Coconut source)

        return _made_of((p, sep), _C.sepBy(_parser(p), _parser(sep)))  #1181 (line in Coconut source)


    @_coconut_tco  #1175 (line in Coconut source)
    def sepBy(*_coconut_args: _coconut.typing.Any, **_coconut_kwargs: _coconut.typing.Any):  #1175 (line in Coconut source)
        """
    sepBy :: Parsec e s a -> Parsec e s sep -> Parsec e s [a]
    """  #1175 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #1175 (line in Coconut source)
else:  #1175 (line in Coconut source)
    @_coconut_tco  #1175 (line in Coconut source)
    @_coconut_match_params('0 p, sep')  #1178 (line in Coconut source)
    def sepBy(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #1175 (line in Coconut source)
        """
    sepBy :: Parsec e s a -> Parsec e s sep -> Parsec e s [a]
    """  #1175 (line in Coconut source)

        _coconut_match_check_24 = False  # type: _coconut.bool  #1175 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #1175 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #1175 (line in Coconut source)
        if not _coconut_match_check_24:  #1181 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("p" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("sep" in _coconut_match_kwargs)):  #1181 (line in Coconut source)
                _coconut_match_temp_139 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("p")  #1181 (line in Coconut source)
                _coconut_match_temp_140 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("sep")  #1181 (line in Coconut source)
                _coconut_match_set_name_p = _coconut_match_temp_139  #1181 (line in Coconut source)
                _coconut_match_set_name_sep = _coconut_match_temp_140  #1181 (line in Coconut source)
                if not _coconut_match_kwargs:  #1181 (line in Coconut source)
                    _coconut_match_check_24 = True  #1181 (line in Coconut source)
            if _coconut_match_check_24:  #1181 (line in Coconut source)
                p = _coconut_match_set_name_p  #1181 (line in Coconut source)
                sep = _coconut_match_set_name_sep  #1181 (line in Coconut source)

                return _coconut_tail_call_of(_made_of)((p, sep), _C.sepBy(_parser(p), _parser(sep)))  #1181 (line in Coconut source)



        if _coconut_match_check_24 is False:  #1175 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def sepBy[A]:', _coconut_match_args, _coconut_match_kwargs)  #1175 (line in Coconut source)




if TYPE_CHECKING:  #1184 (line in Coconut source)
    _coconut_typevar_A_27 = _coconut.typing.TypeVar("_coconut_typevar_A_27", infer_variance=True)  #1184 (line in Coconut source)
    @_coconut.typing.overload  #1184 (line in Coconut source)
    @_coconut_tco  #1184 (line in Coconut source)
    def sepBy1(p: Parsec[_coconut_typevar_A_27], sep: Parsec[T.Any]) -> Parsec[T.List[_coconut_typevar_A_27]]:  #1184 (line in Coconut source)
        """
    sepBy1 :: Parsec e s a -> Parsec e s sep -> Parsec e s [a]
    """  #1184 (line in Coconut source)

        return _made_of((p, sep), _C.sepBy1(_parser(p), _parser(sep)))  #1190 (line in Coconut source)


    @_coconut.typing.overload  #1184 (line in Coconut source)
    @_coconut_tco  #1184 (line in Coconut source)
    def sepBy1(p: T.Any, sep: T.Any) -> T.Any:  #1184 (line in Coconut source)
        """
    sepBy1 :: Parsec e s a -> Parsec e s sep -> Parsec e s [a]
    """  #1184 (line in Coconut source)

        return _made_of((p, sep), _C.sepBy1(_parser(p), _parser(sep)))  #1190 (line in Coconut source)


    @_coconut_tco  #1184 (line in Coconut source)
    def sepBy1(*_coconut_args: _coconut.typing.Any, **_coconut_kwargs: _coconut.typing.Any):  #1184 (line in Coconut source)
        """
    sepBy1 :: Parsec e s a -> Parsec e s sep -> Parsec e s [a]
    """  #1184 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #1184 (line in Coconut source)
else:  #1184 (line in Coconut source)
    @_coconut_tco  #1184 (line in Coconut source)
    @_coconut_match_params('0 p, sep')  #1187 (line in Coconut source)
    def sepBy1(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #1184 (line in Coconut source)
        """
    sepBy1 :: Parsec e s a -> Parsec e s sep -> Parsec e s [a]
    """  #1184 (line in Coconut source)

        _coconut_match_check_25 = False  # type: _coconut.bool  #1184 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #1184 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #1184 (line in Coconut source)
        if not _coconut_match_check_25:  #1190 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("p" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("sep" in _coconut_match_kwargs)):  #1190 (line in Coconut source)
                _coconut_match_temp_141 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("p")  #1190 (line in Coconut source)
                _coconut_match_temp_142 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("sep")  #1190 (line in Coconut source)
                _coconut_match_set_name_p = _coconut_match_temp_141  #1190 (line in Coconut source)
                _coconut_match_set_name_sep = _coconut_match_temp_142  #1190 (line in Coconut source)
                if not _coconut_match_kwargs:  #1190 (line in Coconut source)
                    _coconut_match_check_25 = True  #1190 (line in Coconut source)
            if _coconut_match_check_25:  #1190 (line in Coconut source)
                p = _coconut_match_set_name_p  #1190 (line in Coconut source)
                sep = _coconut_match_set_name_sep  #1190 (line in Coconut source)

                return _coconut_tail_call_of(_made_of)((p, sep), _C.sepBy1(_parser(p), _parser(sep)))  #1190 (line in Coconut source)



        if _coconut_match_check_25 is False:  #1184 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def sepBy1[A]:', _coconut_match_args, _coconut_match_kwargs)  #1184 (line in Coconut source)




if TYPE_CHECKING:  #1193 (line in Coconut source)
    _coconut_typevar_A_28 = _coconut.typing.TypeVar("_coconut_typevar_A_28", infer_variance=True)  #1193 (line in Coconut source)
    @_coconut.typing.overload  #1193 (line in Coconut source)
    @_coconut_tco  #1193 (line in Coconut source)
    def endBy(p: Parsec[_coconut_typevar_A_28], sep: Parsec[T.Any]) -> Parsec[T.List[_coconut_typevar_A_28]]:  #1193 (line in Coconut source)
        """
    endBy :: Parsec e s a -> Parsec e s sep -> Parsec e s [a]
    """  #1193 (line in Coconut source)

        return _made_of((p, sep), _C.endBy(_parser(p), _parser(sep)))  #1199 (line in Coconut source)


    @_coconut.typing.overload  #1193 (line in Coconut source)
    @_coconut_tco  #1193 (line in Coconut source)
    def endBy(p: T.Any, sep: T.Any) -> T.Any:  #1193 (line in Coconut source)
        """
    endBy :: Parsec e s a -> Parsec e s sep -> Parsec e s [a]
    """  #1193 (line in Coconut source)

        return _made_of((p, sep), _C.endBy(_parser(p), _parser(sep)))  #1199 (line in Coconut source)


    @_coconut_tco  #1193 (line in Coconut source)
    def endBy(*_coconut_args: _coconut.typing.Any, **_coconut_kwargs: _coconut.typing.Any):  #1193 (line in Coconut source)
        """
    endBy :: Parsec e s a -> Parsec e s sep -> Parsec e s [a]
    """  #1193 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #1193 (line in Coconut source)
else:  #1193 (line in Coconut source)
    @_coconut_tco  #1193 (line in Coconut source)
    @_coconut_match_params('0 p, sep')  #1196 (line in Coconut source)
    def endBy(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #1193 (line in Coconut source)
        """
    endBy :: Parsec e s a -> Parsec e s sep -> Parsec e s [a]
    """  #1193 (line in Coconut source)

        _coconut_match_check_26 = False  # type: _coconut.bool  #1193 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #1193 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #1193 (line in Coconut source)
        if not _coconut_match_check_26:  #1199 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("p" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("sep" in _coconut_match_kwargs)):  #1199 (line in Coconut source)
                _coconut_match_temp_143 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("p")  #1199 (line in Coconut source)
                _coconut_match_temp_144 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("sep")  #1199 (line in Coconut source)
                _coconut_match_set_name_p = _coconut_match_temp_143  #1199 (line in Coconut source)
                _coconut_match_set_name_sep = _coconut_match_temp_144  #1199 (line in Coconut source)
                if not _coconut_match_kwargs:  #1199 (line in Coconut source)
                    _coconut_match_check_26 = True  #1199 (line in Coconut source)
            if _coconut_match_check_26:  #1199 (line in Coconut source)
                p = _coconut_match_set_name_p  #1199 (line in Coconut source)
                sep = _coconut_match_set_name_sep  #1199 (line in Coconut source)

                return _coconut_tail_call_of(_made_of)((p, sep), _C.endBy(_parser(p), _parser(sep)))  #1199 (line in Coconut source)



        if _coconut_match_check_26 is False:  #1193 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def endBy[A]:', _coconut_match_args, _coconut_match_kwargs)  #1193 (line in Coconut source)




if TYPE_CHECKING:  #1202 (line in Coconut source)
    _coconut_typevar_A_29 = _coconut.typing.TypeVar("_coconut_typevar_A_29", infer_variance=True)  #1202 (line in Coconut source)
    @_coconut.typing.overload  #1202 (line in Coconut source)
    @_coconut_tco  #1202 (line in Coconut source)
    def endBy1(p: Parsec[_coconut_typevar_A_29], sep: Parsec[T.Any]) -> Parsec[T.List[_coconut_typevar_A_29]]:  #1202 (line in Coconut source)
        """
    endBy1 :: Parsec e s a -> Parsec e s sep -> Parsec e s [a]
    """  #1202 (line in Coconut source)

        return _made_of((p, sep), _C.endBy1(_parser(p), _parser(sep)))  #1208 (line in Coconut source)


    @_coconut.typing.overload  #1202 (line in Coconut source)
    @_coconut_tco  #1202 (line in Coconut source)
    def endBy1(p: T.Any, sep: T.Any) -> T.Any:  #1202 (line in Coconut source)
        """
    endBy1 :: Parsec e s a -> Parsec e s sep -> Parsec e s [a]
    """  #1202 (line in Coconut source)

        return _made_of((p, sep), _C.endBy1(_parser(p), _parser(sep)))  #1208 (line in Coconut source)


    @_coconut_tco  #1202 (line in Coconut source)
    def endBy1(*_coconut_args: _coconut.typing.Any, **_coconut_kwargs: _coconut.typing.Any):  #1202 (line in Coconut source)
        """
    endBy1 :: Parsec e s a -> Parsec e s sep -> Parsec e s [a]
    """  #1202 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #1202 (line in Coconut source)
else:  #1202 (line in Coconut source)
    @_coconut_tco  #1202 (line in Coconut source)
    @_coconut_match_params('0 p, sep')  #1205 (line in Coconut source)
    def endBy1(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #1202 (line in Coconut source)
        """
    endBy1 :: Parsec e s a -> Parsec e s sep -> Parsec e s [a]
    """  #1202 (line in Coconut source)

        _coconut_match_check_27 = False  # type: _coconut.bool  #1202 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #1202 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #1202 (line in Coconut source)
        if not _coconut_match_check_27:  #1208 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("p" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("sep" in _coconut_match_kwargs)):  #1208 (line in Coconut source)
                _coconut_match_temp_145 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("p")  #1208 (line in Coconut source)
                _coconut_match_temp_146 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("sep")  #1208 (line in Coconut source)
                _coconut_match_set_name_p = _coconut_match_temp_145  #1208 (line in Coconut source)
                _coconut_match_set_name_sep = _coconut_match_temp_146  #1208 (line in Coconut source)
                if not _coconut_match_kwargs:  #1208 (line in Coconut source)
                    _coconut_match_check_27 = True  #1208 (line in Coconut source)
            if _coconut_match_check_27:  #1208 (line in Coconut source)
                p = _coconut_match_set_name_p  #1208 (line in Coconut source)
                sep = _coconut_match_set_name_sep  #1208 (line in Coconut source)

                return _coconut_tail_call_of(_made_of)((p, sep), _C.endBy1(_parser(p), _parser(sep)))  #1208 (line in Coconut source)



        if _coconut_match_check_27 is False:  #1202 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def endBy1[A]:', _coconut_match_args, _coconut_match_kwargs)  #1202 (line in Coconut source)




if TYPE_CHECKING:  #1211 (line in Coconut source)
    _coconut_typevar_A_30 = _coconut.typing.TypeVar("_coconut_typevar_A_30", infer_variance=True)  #1211 (line in Coconut source)
    @_coconut.typing.overload  #1211 (line in Coconut source)
    @_coconut_tco  #1211 (line in Coconut source)
    def sepEndBy(p: Parsec[_coconut_typevar_A_30], sep: Parsec[T.Any]) -> Parsec[T.List[_coconut_typevar_A_30]]:  #1211 (line in Coconut source)
        """
    sepEndBy :: Parsec e s a -> Parsec e s sep -> Parsec e s [a]
    -- separated by sep, optionally ending with it
    """  #1211 (line in Coconut source)

        return _made_of((p, sep), _C.sepEndBy(_parser(p), _parser(sep)))  #1218 (line in Coconut source)


    @_coconut.typing.overload  #1211 (line in Coconut source)
    @_coconut_tco  #1211 (line in Coconut source)
    def sepEndBy(p: T.Any, sep: T.Any) -> T.Any:  #1211 (line in Coconut source)
        """
    sepEndBy :: Parsec e s a -> Parsec e s sep -> Parsec e s [a]
    -- separated by sep, optionally ending with it
    """  #1211 (line in Coconut source)

        return _made_of((p, sep), _C.sepEndBy(_parser(p), _parser(sep)))  #1218 (line in Coconut source)


    @_coconut_tco  #1211 (line in Coconut source)
    def sepEndBy(*_coconut_args: _coconut.typing.Any, **_coconut_kwargs: _coconut.typing.Any):  #1211 (line in Coconut source)
        """
    sepEndBy :: Parsec e s a -> Parsec e s sep -> Parsec e s [a]
    -- separated by sep, optionally ending with it
    """  #1211 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #1211 (line in Coconut source)
else:  #1211 (line in Coconut source)
    @_coconut_tco  #1211 (line in Coconut source)
    @_coconut_match_params('0 p, sep')  #1215 (line in Coconut source)
    def sepEndBy(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #1211 (line in Coconut source)
        """
    sepEndBy :: Parsec e s a -> Parsec e s sep -> Parsec e s [a]
    -- separated by sep, optionally ending with it
    """  #1211 (line in Coconut source)

        _coconut_match_check_28 = False  # type: _coconut.bool  #1211 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #1211 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #1211 (line in Coconut source)
        if not _coconut_match_check_28:  #1218 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("p" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("sep" in _coconut_match_kwargs)):  #1218 (line in Coconut source)
                _coconut_match_temp_147 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("p")  #1218 (line in Coconut source)
                _coconut_match_temp_148 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("sep")  #1218 (line in Coconut source)
                _coconut_match_set_name_p = _coconut_match_temp_147  #1218 (line in Coconut source)
                _coconut_match_set_name_sep = _coconut_match_temp_148  #1218 (line in Coconut source)
                if not _coconut_match_kwargs:  #1218 (line in Coconut source)
                    _coconut_match_check_28 = True  #1218 (line in Coconut source)
            if _coconut_match_check_28:  #1218 (line in Coconut source)
                p = _coconut_match_set_name_p  #1218 (line in Coconut source)
                sep = _coconut_match_set_name_sep  #1218 (line in Coconut source)

                return _coconut_tail_call_of(_made_of)((p, sep), _C.sepEndBy(_parser(p), _parser(sep)))  #1218 (line in Coconut source)



        if _coconut_match_check_28 is False:  #1211 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def sepEndBy[A]:', _coconut_match_args, _coconut_match_kwargs)  #1211 (line in Coconut source)




if TYPE_CHECKING:  #1221 (line in Coconut source)
    _coconut_typevar_A_31 = _coconut.typing.TypeVar("_coconut_typevar_A_31", infer_variance=True)  #1221 (line in Coconut source)
    @_coconut.typing.overload  #1221 (line in Coconut source)
    @_coconut_tco  #1221 (line in Coconut source)
    def sepEndBy1(p: Parsec[_coconut_typevar_A_31], sep: Parsec[T.Any]) -> Parsec[T.List[_coconut_typevar_A_31]]:  #1221 (line in Coconut source)
        """
    sepEndBy1 :: Parsec e s a -> Parsec e s sep -> Parsec e s [a]
    """  #1221 (line in Coconut source)

        return _made_of((p, sep), _C.sepEndBy1(_parser(p), _parser(sep)))  #1227 (line in Coconut source)


    @_coconut.typing.overload  #1221 (line in Coconut source)
    @_coconut_tco  #1221 (line in Coconut source)
    def sepEndBy1(p: T.Any, sep: T.Any) -> T.Any:  #1221 (line in Coconut source)
        """
    sepEndBy1 :: Parsec e s a -> Parsec e s sep -> Parsec e s [a]
    """  #1221 (line in Coconut source)

        return _made_of((p, sep), _C.sepEndBy1(_parser(p), _parser(sep)))  #1227 (line in Coconut source)


    @_coconut_tco  #1221 (line in Coconut source)
    def sepEndBy1(*_coconut_args: _coconut.typing.Any, **_coconut_kwargs: _coconut.typing.Any):  #1221 (line in Coconut source)
        """
    sepEndBy1 :: Parsec e s a -> Parsec e s sep -> Parsec e s [a]
    """  #1221 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #1221 (line in Coconut source)
else:  #1221 (line in Coconut source)
    @_coconut_tco  #1221 (line in Coconut source)
    @_coconut_match_params('0 p, sep')  #1224 (line in Coconut source)
    def sepEndBy1(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #1221 (line in Coconut source)
        """
    sepEndBy1 :: Parsec e s a -> Parsec e s sep -> Parsec e s [a]
    """  #1221 (line in Coconut source)

        _coconut_match_check_29 = False  # type: _coconut.bool  #1221 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #1221 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #1221 (line in Coconut source)
        if not _coconut_match_check_29:  #1227 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("p" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("sep" in _coconut_match_kwargs)):  #1227 (line in Coconut source)
                _coconut_match_temp_149 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("p")  #1227 (line in Coconut source)
                _coconut_match_temp_150 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("sep")  #1227 (line in Coconut source)
                _coconut_match_set_name_p = _coconut_match_temp_149  #1227 (line in Coconut source)
                _coconut_match_set_name_sep = _coconut_match_temp_150  #1227 (line in Coconut source)
                if not _coconut_match_kwargs:  #1227 (line in Coconut source)
                    _coconut_match_check_29 = True  #1227 (line in Coconut source)
            if _coconut_match_check_29:  #1227 (line in Coconut source)
                p = _coconut_match_set_name_p  #1227 (line in Coconut source)
                sep = _coconut_match_set_name_sep  #1227 (line in Coconut source)

                return _coconut_tail_call_of(_made_of)((p, sep), _C.sepEndBy1(_parser(p), _parser(sep)))  #1227 (line in Coconut source)



        if _coconut_match_check_29 is False:  #1221 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def sepEndBy1[A]:', _coconut_match_args, _coconut_match_kwargs)  #1221 (line in Coconut source)




if TYPE_CHECKING:  #1230 (line in Coconut source)
    _coconut_typevar_A_32 = _coconut.typing.TypeVar("_coconut_typevar_A_32", infer_variance=True)  #1230 (line in Coconut source)
    @_coconut.typing.overload  #1230 (line in Coconut source)
    @_coconut_tco  #1230 (line in Coconut source)
    def manyTill(p: Parsec[_coconut_typevar_A_32], end: Parsec[T.Any]) -> Parsec[T.List[_coconut_typevar_A_32]]:  #1230 (line in Coconut source)
        """
    manyTill :: Parsec e s a -> Parsec e s end -> Parsec e s [a]
    -- p until end succeeds
    """  #1230 (line in Coconut source)

        return _made_of((p, end), _C.manyTill(_parser(p), _parser(end)))  #1237 (line in Coconut source)


    @_coconut.typing.overload  #1230 (line in Coconut source)
    @_coconut_tco  #1230 (line in Coconut source)
    def manyTill(p: T.Any, end: T.Any) -> T.Any:  #1230 (line in Coconut source)
        """
    manyTill :: Parsec e s a -> Parsec e s end -> Parsec e s [a]
    -- p until end succeeds
    """  #1230 (line in Coconut source)

        return _made_of((p, end), _C.manyTill(_parser(p), _parser(end)))  #1237 (line in Coconut source)


    @_coconut_tco  #1230 (line in Coconut source)
    def manyTill(*_coconut_args: _coconut.typing.Any, **_coconut_kwargs: _coconut.typing.Any):  #1230 (line in Coconut source)
        """
    manyTill :: Parsec e s a -> Parsec e s end -> Parsec e s [a]
    -- p until end succeeds
    """  #1230 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #1230 (line in Coconut source)
else:  #1230 (line in Coconut source)
    @_coconut_tco  #1230 (line in Coconut source)
    @_coconut_match_params('0 p, end')  #1234 (line in Coconut source)
    def manyTill(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #1230 (line in Coconut source)
        """
    manyTill :: Parsec e s a -> Parsec e s end -> Parsec e s [a]
    -- p until end succeeds
    """  #1230 (line in Coconut source)

        _coconut_match_check_30 = False  # type: _coconut.bool  #1230 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #1230 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #1230 (line in Coconut source)
        if not _coconut_match_check_30:  #1237 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("p" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("end" in _coconut_match_kwargs)):  #1237 (line in Coconut source)
                _coconut_match_temp_151 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("p")  #1237 (line in Coconut source)
                _coconut_match_temp_152 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("end")  #1237 (line in Coconut source)
                _coconut_match_set_name_p = _coconut_match_temp_151  #1237 (line in Coconut source)
                _coconut_match_set_name_end = _coconut_match_temp_152  #1237 (line in Coconut source)
                if not _coconut_match_kwargs:  #1237 (line in Coconut source)
                    _coconut_match_check_30 = True  #1237 (line in Coconut source)
            if _coconut_match_check_30:  #1237 (line in Coconut source)
                p = _coconut_match_set_name_p  #1237 (line in Coconut source)
                end = _coconut_match_set_name_end  #1237 (line in Coconut source)

                return _coconut_tail_call_of(_made_of)((p, end), _C.manyTill(_parser(p), _parser(end)))  #1237 (line in Coconut source)



        if _coconut_match_check_30 is False:  #1230 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def manyTill[A]:', _coconut_match_args, _coconut_match_kwargs)  #1230 (line in Coconut source)




if TYPE_CHECKING:  #1240 (line in Coconut source)
    _coconut_typevar_A_33 = _coconut.typing.TypeVar("_coconut_typevar_A_33", infer_variance=True)  #1240 (line in Coconut source)
    _coconut_typevar_B_6 = _coconut.typing.TypeVar("_coconut_typevar_B_6", infer_variance=True)  #1240 (line in Coconut source)
    @_coconut.typing.overload  #1240 (line in Coconut source)
    @_coconut_tco  #1240 (line in Coconut source)
    def manyTill_(p: Parsec[_coconut_typevar_A_33], end: Parsec[_coconut_typevar_B_6]) -> Parsec[(_coconut.typing.Tuple[T.List[_coconut_typevar_A_33], _coconut_typevar_B_6])]:  #1240 (line in Coconut source)
        """
    manyTill_ :: Parsec e s a -> Parsec e s end -> Parsec e s ([a], end)
    """  #1240 (line in Coconut source)

        return _made_of((p, end), _C.manyTill_(_parser(p), _parser(end)))  #1246 (line in Coconut source)


    @_coconut.typing.overload  #1240 (line in Coconut source)
    @_coconut_tco  #1240 (line in Coconut source)
    def manyTill_(p: T.Any, end: T.Any) -> T.Any:  #1240 (line in Coconut source)
        """
    manyTill_ :: Parsec e s a -> Parsec e s end -> Parsec e s ([a], end)
    """  #1240 (line in Coconut source)

        return _made_of((p, end), _C.manyTill_(_parser(p), _parser(end)))  #1246 (line in Coconut source)


    @_coconut_tco  #1240 (line in Coconut source)
    def manyTill_(*_coconut_args: _coconut.typing.Any, **_coconut_kwargs: _coconut.typing.Any):  #1240 (line in Coconut source)
        """
    manyTill_ :: Parsec e s a -> Parsec e s end -> Parsec e s ([a], end)
    """  #1240 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #1240 (line in Coconut source)
else:  #1240 (line in Coconut source)
    @_coconut_tco  #1240 (line in Coconut source)
    @_coconut_match_params('0 p, end')  #1243 (line in Coconut source)
    def manyTill_(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #1240 (line in Coconut source)
        """
    manyTill_ :: Parsec e s a -> Parsec e s end -> Parsec e s ([a], end)
    """  #1240 (line in Coconut source)

        _coconut_match_check_31 = False  # type: _coconut.bool  #1240 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #1240 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #1240 (line in Coconut source)
        if not _coconut_match_check_31:  #1246 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("p" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("end" in _coconut_match_kwargs)):  #1246 (line in Coconut source)
                _coconut_match_temp_153 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("p")  #1246 (line in Coconut source)
                _coconut_match_temp_154 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("end")  #1246 (line in Coconut source)
                _coconut_match_set_name_p = _coconut_match_temp_153  #1246 (line in Coconut source)
                _coconut_match_set_name_end = _coconut_match_temp_154  #1246 (line in Coconut source)
                if not _coconut_match_kwargs:  #1246 (line in Coconut source)
                    _coconut_match_check_31 = True  #1246 (line in Coconut source)
            if _coconut_match_check_31:  #1246 (line in Coconut source)
                p = _coconut_match_set_name_p  #1246 (line in Coconut source)
                end = _coconut_match_set_name_end  #1246 (line in Coconut source)

                return _coconut_tail_call_of(_made_of)((p, end), _C.manyTill_(_parser(p), _parser(end)))  #1246 (line in Coconut source)



        if _coconut_match_check_31 is False:  #1240 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def manyTill_[A, B]:', _coconut_match_args, _coconut_match_kwargs)  #1240 (line in Coconut source)




if TYPE_CHECKING:  #1249 (line in Coconut source)
    _coconut_typevar_A_34 = _coconut.typing.TypeVar("_coconut_typevar_A_34", infer_variance=True)  #1249 (line in Coconut source)
    @_coconut.typing.overload  #1249 (line in Coconut source)
    @_coconut_tco  #1249 (line in Coconut source)
    def someTill(p: Parsec[_coconut_typevar_A_34], end: Parsec[T.Any]) -> Parsec[T.List[_coconut_typevar_A_34]]:  #1249 (line in Coconut source)
        """
    someTill :: Parsec e s a -> Parsec e s end -> Parsec e s [a]
    """  #1249 (line in Coconut source)

        return _made_of((p, end), _C.someTill(_parser(p), _parser(end)))  #1255 (line in Coconut source)


    @_coconut.typing.overload  #1249 (line in Coconut source)
    @_coconut_tco  #1249 (line in Coconut source)
    def someTill(p: T.Any, end: T.Any) -> T.Any:  #1249 (line in Coconut source)
        """
    someTill :: Parsec e s a -> Parsec e s end -> Parsec e s [a]
    """  #1249 (line in Coconut source)

        return _made_of((p, end), _C.someTill(_parser(p), _parser(end)))  #1255 (line in Coconut source)


    @_coconut_tco  #1249 (line in Coconut source)
    def someTill(*_coconut_args: _coconut.typing.Any, **_coconut_kwargs: _coconut.typing.Any):  #1249 (line in Coconut source)
        """
    someTill :: Parsec e s a -> Parsec e s end -> Parsec e s [a]
    """  #1249 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #1249 (line in Coconut source)
else:  #1249 (line in Coconut source)
    @_coconut_tco  #1249 (line in Coconut source)
    @_coconut_match_params('0 p, end')  #1252 (line in Coconut source)
    def someTill(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #1249 (line in Coconut source)
        """
    someTill :: Parsec e s a -> Parsec e s end -> Parsec e s [a]
    """  #1249 (line in Coconut source)

        _coconut_match_check_32 = False  # type: _coconut.bool  #1249 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #1249 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #1249 (line in Coconut source)
        if not _coconut_match_check_32:  #1255 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("p" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("end" in _coconut_match_kwargs)):  #1255 (line in Coconut source)
                _coconut_match_temp_155 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("p")  #1255 (line in Coconut source)
                _coconut_match_temp_156 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("end")  #1255 (line in Coconut source)
                _coconut_match_set_name_p = _coconut_match_temp_155  #1255 (line in Coconut source)
                _coconut_match_set_name_end = _coconut_match_temp_156  #1255 (line in Coconut source)
                if not _coconut_match_kwargs:  #1255 (line in Coconut source)
                    _coconut_match_check_32 = True  #1255 (line in Coconut source)
            if _coconut_match_check_32:  #1255 (line in Coconut source)
                p = _coconut_match_set_name_p  #1255 (line in Coconut source)
                end = _coconut_match_set_name_end  #1255 (line in Coconut source)

                return _coconut_tail_call_of(_made_of)((p, end), _C.someTill(_parser(p), _parser(end)))  #1255 (line in Coconut source)



        if _coconut_match_check_32 is False:  #1249 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def someTill[A]:', _coconut_match_args, _coconut_match_kwargs)  #1249 (line in Coconut source)




if TYPE_CHECKING:  #1258 (line in Coconut source)
    _coconut_typevar_A_35 = _coconut.typing.TypeVar("_coconut_typevar_A_35", infer_variance=True)  #1258 (line in Coconut source)
    _coconut_typevar_B_7 = _coconut.typing.TypeVar("_coconut_typevar_B_7", infer_variance=True)  #1258 (line in Coconut source)
    @_coconut.typing.overload  #1258 (line in Coconut source)
    @_coconut_tco  #1258 (line in Coconut source)
    def someTill_(p: Parsec[_coconut_typevar_A_35], end: Parsec[_coconut_typevar_B_7]) -> Parsec[(_coconut.typing.Tuple[T.List[_coconut_typevar_A_35], _coconut_typevar_B_7])]:  #1258 (line in Coconut source)
        """
    someTill_ :: Parsec e s a -> Parsec e s end -> Parsec e s ([a], end)
    """  #1258 (line in Coconut source)

        return _made_of((p, end), _C.someTill_(_parser(p), _parser(end)))  #1264 (line in Coconut source)


    @_coconut.typing.overload  #1258 (line in Coconut source)
    @_coconut_tco  #1258 (line in Coconut source)
    def someTill_(p: T.Any, end: T.Any) -> T.Any:  #1258 (line in Coconut source)
        """
    someTill_ :: Parsec e s a -> Parsec e s end -> Parsec e s ([a], end)
    """  #1258 (line in Coconut source)

        return _made_of((p, end), _C.someTill_(_parser(p), _parser(end)))  #1264 (line in Coconut source)


    @_coconut_tco  #1258 (line in Coconut source)
    def someTill_(*_coconut_args: _coconut.typing.Any, **_coconut_kwargs: _coconut.typing.Any):  #1258 (line in Coconut source)
        """
    someTill_ :: Parsec e s a -> Parsec e s end -> Parsec e s ([a], end)
    """  #1258 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #1258 (line in Coconut source)
else:  #1258 (line in Coconut source)
    @_coconut_tco  #1258 (line in Coconut source)
    @_coconut_match_params('0 p, end')  #1261 (line in Coconut source)
    def someTill_(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #1258 (line in Coconut source)
        """
    someTill_ :: Parsec e s a -> Parsec e s end -> Parsec e s ([a], end)
    """  #1258 (line in Coconut source)

        _coconut_match_check_33 = False  # type: _coconut.bool  #1258 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #1258 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #1258 (line in Coconut source)
        if not _coconut_match_check_33:  #1264 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("p" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("end" in _coconut_match_kwargs)):  #1264 (line in Coconut source)
                _coconut_match_temp_157 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("p")  #1264 (line in Coconut source)
                _coconut_match_temp_158 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("end")  #1264 (line in Coconut source)
                _coconut_match_set_name_p = _coconut_match_temp_157  #1264 (line in Coconut source)
                _coconut_match_set_name_end = _coconut_match_temp_158  #1264 (line in Coconut source)
                if not _coconut_match_kwargs:  #1264 (line in Coconut source)
                    _coconut_match_check_33 = True  #1264 (line in Coconut source)
            if _coconut_match_check_33:  #1264 (line in Coconut source)
                p = _coconut_match_set_name_p  #1264 (line in Coconut source)
                end = _coconut_match_set_name_end  #1264 (line in Coconut source)

                return _coconut_tail_call_of(_made_of)((p, end), _C.someTill_(_parser(p), _parser(end)))  #1264 (line in Coconut source)



        if _coconut_match_check_33 is False:  #1258 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def someTill_[A, B]:', _coconut_match_args, _coconut_match_kwargs)  #1258 (line in Coconut source)




if TYPE_CHECKING:  #1267 (line in Coconut source)
    @_coconut.typing.overload  #1267 (line in Coconut source)
    @_coconut_tco  #1267 (line in Coconut source)
    def skipMany(p: Parsec[T.Any]) -> Parsec[Unit]:  #1267 (line in Coconut source)
        """
    skipMany :: Parsec e s a -> Parsec e s ()
    """  #1267 (line in Coconut source)

        return _made_of((p,), _C.skipMany(_parser(p)))  #1273 (line in Coconut source)


    @_coconut.typing.overload  #1267 (line in Coconut source)
    @_coconut_tco  #1267 (line in Coconut source)
    def skipMany(p: T.Any) -> T.Any:  #1267 (line in Coconut source)
        """
    skipMany :: Parsec e s a -> Parsec e s ()
    """  #1267 (line in Coconut source)

        return _made_of((p,), _C.skipMany(_parser(p)))  #1273 (line in Coconut source)


    @_coconut_tco  #1267 (line in Coconut source)
    def skipMany(*_coconut_args: _coconut.typing.Any, **_coconut_kwargs: _coconut.typing.Any):  #1267 (line in Coconut source)
        """
    skipMany :: Parsec e s a -> Parsec e s ()
    """  #1267 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #1267 (line in Coconut source)
else:  #1267 (line in Coconut source)
    @_coconut_tco  #1267 (line in Coconut source)
    @_coconut_match_params('0 p')  #1270 (line in Coconut source)
    def skipMany(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #1267 (line in Coconut source)
        """
    skipMany :: Parsec e s a -> Parsec e s ()
    """  #1267 (line in Coconut source)

        _coconut_match_check_34 = False  # type: _coconut.bool  #1267 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #1267 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #1267 (line in Coconut source)
        if not _coconut_match_check_34:  #1273 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("p" in _coconut_match_kwargs)):  #1273 (line in Coconut source)
                _coconut_match_temp_159 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("p")  #1273 (line in Coconut source)
                _coconut_match_set_name_p = _coconut_match_temp_159  #1273 (line in Coconut source)
                if not _coconut_match_kwargs:  #1273 (line in Coconut source)
                    _coconut_match_check_34 = True  #1273 (line in Coconut source)
            if _coconut_match_check_34:  #1273 (line in Coconut source)
                p = _coconut_match_set_name_p  #1273 (line in Coconut source)

                return _coconut_tail_call_of(_made_of)((p,), _C.skipMany(_parser(p)))  #1273 (line in Coconut source)



        if _coconut_match_check_34 is False:  #1267 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def skipMany:', _coconut_match_args, _coconut_match_kwargs)  #1267 (line in Coconut source)




if TYPE_CHECKING:  #1276 (line in Coconut source)
    @_coconut.typing.overload  #1276 (line in Coconut source)
    @_coconut_tco  #1276 (line in Coconut source)
    def skipSome(p: Parsec[T.Any]) -> Parsec[Unit]:  #1276 (line in Coconut source)
        """
    skipSome :: Parsec e s a -> Parsec e s ()
    """  #1276 (line in Coconut source)

        return _made_of((p,), _C.skipSome(_parser(p)))  #1282 (line in Coconut source)


    @_coconut.typing.overload  #1276 (line in Coconut source)
    @_coconut_tco  #1276 (line in Coconut source)
    def skipSome(p: T.Any) -> T.Any:  #1276 (line in Coconut source)
        """
    skipSome :: Parsec e s a -> Parsec e s ()
    """  #1276 (line in Coconut source)

        return _made_of((p,), _C.skipSome(_parser(p)))  #1282 (line in Coconut source)


    @_coconut_tco  #1276 (line in Coconut source)
    def skipSome(*_coconut_args: _coconut.typing.Any, **_coconut_kwargs: _coconut.typing.Any):  #1276 (line in Coconut source)
        """
    skipSome :: Parsec e s a -> Parsec e s ()
    """  #1276 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #1276 (line in Coconut source)
else:  #1276 (line in Coconut source)
    @_coconut_tco  #1276 (line in Coconut source)
    @_coconut_match_params('0 p')  #1279 (line in Coconut source)
    def skipSome(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #1276 (line in Coconut source)
        """
    skipSome :: Parsec e s a -> Parsec e s ()
    """  #1276 (line in Coconut source)

        _coconut_match_check_35 = False  # type: _coconut.bool  #1276 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #1276 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #1276 (line in Coconut source)
        if not _coconut_match_check_35:  #1282 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("p" in _coconut_match_kwargs)):  #1282 (line in Coconut source)
                _coconut_match_temp_160 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("p")  #1282 (line in Coconut source)
                _coconut_match_set_name_p = _coconut_match_temp_160  #1282 (line in Coconut source)
                if not _coconut_match_kwargs:  #1282 (line in Coconut source)
                    _coconut_match_check_35 = True  #1282 (line in Coconut source)
            if _coconut_match_check_35:  #1282 (line in Coconut source)
                p = _coconut_match_set_name_p  #1282 (line in Coconut source)

                return _coconut_tail_call_of(_made_of)((p,), _C.skipSome(_parser(p)))  #1282 (line in Coconut source)



        if _coconut_match_check_35 is False:  #1276 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def skipSome:', _coconut_match_args, _coconut_match_kwargs)  #1276 (line in Coconut source)




if TYPE_CHECKING:  #1285 (line in Coconut source)
    @_coconut.typing.overload  #1285 (line in Coconut source)
    @_coconut_tco  #1285 (line in Coconut source)
    def skipCount(n: int, p: Parsec[T.Any]) -> Parsec[Unit]:  #1285 (line in Coconut source)
        """
    skipCount :: Int -> Parsec e s a -> Parsec e s ()
    """  #1285 (line in Coconut source)

        return _made_of((p,), _C.skipCount(n, _parser(p)))  #1291 (line in Coconut source)


    @_coconut.typing.overload  #1285 (line in Coconut source)
    @_coconut_tco  #1285 (line in Coconut source)
    def skipCount(n: int, p: T.Any) -> T.Any:  #1285 (line in Coconut source)
        """
    skipCount :: Int -> Parsec e s a -> Parsec e s ()
    """  #1285 (line in Coconut source)

        return _made_of((p,), _C.skipCount(n, _parser(p)))  #1291 (line in Coconut source)


    @_coconut_tco  #1285 (line in Coconut source)
    def skipCount(*_coconut_args: _coconut.typing.Any, **_coconut_kwargs: _coconut.typing.Any):  #1285 (line in Coconut source)
        """
    skipCount :: Int -> Parsec e s a -> Parsec e s ()
    """  #1285 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #1285 (line in Coconut source)
else:  #1285 (line in Coconut source)
    @_coconut_tco  #1285 (line in Coconut source)
    @_coconut_match_params('0 n, p')  #1288 (line in Coconut source)
    def skipCount(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #1285 (line in Coconut source)
        """
    skipCount :: Int -> Parsec e s a -> Parsec e s ()
    """  #1285 (line in Coconut source)

        _coconut_match_check_36 = False  # type: _coconut.bool  #1285 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #1285 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #1285 (line in Coconut source)
        if not _coconut_match_check_36:  #1291 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("n" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("p" in _coconut_match_kwargs)):  #1291 (line in Coconut source)
                _coconut_match_temp_161 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("n")  #1291 (line in Coconut source)
                _coconut_match_temp_162 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("p")  #1291 (line in Coconut source)
                _coconut_match_set_name_n = _coconut_match_temp_161  #1291 (line in Coconut source)
                _coconut_match_set_name_p = _coconut_match_temp_162  #1291 (line in Coconut source)
                if not _coconut_match_kwargs:  #1291 (line in Coconut source)
                    _coconut_match_check_36 = True  #1291 (line in Coconut source)
            if _coconut_match_check_36:  #1291 (line in Coconut source)
                n = _coconut_match_set_name_n  #1291 (line in Coconut source)
                p = _coconut_match_set_name_p  #1291 (line in Coconut source)

                return _coconut_tail_call_of(_made_of)((p,), _C.skipCount(n, _parser(p)))  #1291 (line in Coconut source)



        if _coconut_match_check_36 is False:  #1285 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def skipCount:', _coconut_match_args, _coconut_match_kwargs)  #1285 (line in Coconut source)




if TYPE_CHECKING:  #1294 (line in Coconut source)
    _coconut_typevar_B_8 = _coconut.typing.TypeVar("_coconut_typevar_B_8", infer_variance=True)  #1294 (line in Coconut source)
    @_coconut.typing.overload  #1294 (line in Coconut source)
    @_coconut_tco  #1294 (line in Coconut source)
    def skipManyTill(p: Parsec[T.Any], end: Parsec[_coconut_typevar_B_8]) -> Parsec[_coconut_typevar_B_8]:  #1294 (line in Coconut source)
        """
    skipManyTill :: Parsec e s a -> Parsec e s end -> Parsec e s end
    -- p until end succeeds, giving end's result
    """  #1294 (line in Coconut source)

        return _made_of((p, end), _C.skipManyTill(_parser(p), _parser(end)))  #1301 (line in Coconut source)


    @_coconut.typing.overload  #1294 (line in Coconut source)
    @_coconut_tco  #1294 (line in Coconut source)
    def skipManyTill(p: T.Any, end: T.Any) -> T.Any:  #1294 (line in Coconut source)
        """
    skipManyTill :: Parsec e s a -> Parsec e s end -> Parsec e s end
    -- p until end succeeds, giving end's result
    """  #1294 (line in Coconut source)

        return _made_of((p, end), _C.skipManyTill(_parser(p), _parser(end)))  #1301 (line in Coconut source)


    @_coconut_tco  #1294 (line in Coconut source)
    def skipManyTill(*_coconut_args: _coconut.typing.Any, **_coconut_kwargs: _coconut.typing.Any):  #1294 (line in Coconut source)
        """
    skipManyTill :: Parsec e s a -> Parsec e s end -> Parsec e s end
    -- p until end succeeds, giving end's result
    """  #1294 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #1294 (line in Coconut source)
else:  #1294 (line in Coconut source)
    @_coconut_tco  #1294 (line in Coconut source)
    @_coconut_match_params('0 p, end')  #1298 (line in Coconut source)
    def skipManyTill(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #1294 (line in Coconut source)
        """
    skipManyTill :: Parsec e s a -> Parsec e s end -> Parsec e s end
    -- p until end succeeds, giving end's result
    """  #1294 (line in Coconut source)

        _coconut_match_check_37 = False  # type: _coconut.bool  #1294 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #1294 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #1294 (line in Coconut source)
        if not _coconut_match_check_37:  #1301 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("p" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("end" in _coconut_match_kwargs)):  #1301 (line in Coconut source)
                _coconut_match_temp_163 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("p")  #1301 (line in Coconut source)
                _coconut_match_temp_164 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("end")  #1301 (line in Coconut source)
                _coconut_match_set_name_p = _coconut_match_temp_163  #1301 (line in Coconut source)
                _coconut_match_set_name_end = _coconut_match_temp_164  #1301 (line in Coconut source)
                if not _coconut_match_kwargs:  #1301 (line in Coconut source)
                    _coconut_match_check_37 = True  #1301 (line in Coconut source)
            if _coconut_match_check_37:  #1301 (line in Coconut source)
                p = _coconut_match_set_name_p  #1301 (line in Coconut source)
                end = _coconut_match_set_name_end  #1301 (line in Coconut source)

                return _coconut_tail_call_of(_made_of)((p, end), _C.skipManyTill(_parser(p), _parser(end)))  #1301 (line in Coconut source)



        if _coconut_match_check_37 is False:  #1294 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def skipManyTill[B]:', _coconut_match_args, _coconut_match_kwargs)  #1294 (line in Coconut source)




if TYPE_CHECKING:  #1304 (line in Coconut source)
    _coconut_typevar_B_9 = _coconut.typing.TypeVar("_coconut_typevar_B_9", infer_variance=True)  #1304 (line in Coconut source)
    @_coconut.typing.overload  #1304 (line in Coconut source)
    @_coconut_tco  #1304 (line in Coconut source)
    def skipSomeTill(p: Parsec[T.Any], end: Parsec[_coconut_typevar_B_9]) -> Parsec[_coconut_typevar_B_9]:  #1304 (line in Coconut source)
        """
    skipSomeTill :: Parsec e s a -> Parsec e s end -> Parsec e s end
    """  #1304 (line in Coconut source)

        return _made_of((p, end), _C.skipSomeTill(_parser(p), _parser(end)))  #1310 (line in Coconut source)


    @_coconut.typing.overload  #1304 (line in Coconut source)
    @_coconut_tco  #1304 (line in Coconut source)
    def skipSomeTill(p: T.Any, end: T.Any) -> T.Any:  #1304 (line in Coconut source)
        """
    skipSomeTill :: Parsec e s a -> Parsec e s end -> Parsec e s end
    """  #1304 (line in Coconut source)

        return _made_of((p, end), _C.skipSomeTill(_parser(p), _parser(end)))  #1310 (line in Coconut source)


    @_coconut_tco  #1304 (line in Coconut source)
    def skipSomeTill(*_coconut_args: _coconut.typing.Any, **_coconut_kwargs: _coconut.typing.Any):  #1304 (line in Coconut source)
        """
    skipSomeTill :: Parsec e s a -> Parsec e s end -> Parsec e s end
    """  #1304 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #1304 (line in Coconut source)
else:  #1304 (line in Coconut source)
    @_coconut_tco  #1304 (line in Coconut source)
    @_coconut_match_params('0 p, end')  #1307 (line in Coconut source)
    def skipSomeTill(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #1304 (line in Coconut source)
        """
    skipSomeTill :: Parsec e s a -> Parsec e s end -> Parsec e s end
    """  #1304 (line in Coconut source)

        _coconut_match_check_38 = False  # type: _coconut.bool  #1304 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #1304 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #1304 (line in Coconut source)
        if not _coconut_match_check_38:  #1310 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("p" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("end" in _coconut_match_kwargs)):  #1310 (line in Coconut source)
                _coconut_match_temp_165 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("p")  #1310 (line in Coconut source)
                _coconut_match_temp_166 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("end")  #1310 (line in Coconut source)
                _coconut_match_set_name_p = _coconut_match_temp_165  #1310 (line in Coconut source)
                _coconut_match_set_name_end = _coconut_match_temp_166  #1310 (line in Coconut source)
                if not _coconut_match_kwargs:  #1310 (line in Coconut source)
                    _coconut_match_check_38 = True  #1310 (line in Coconut source)
            if _coconut_match_check_38:  #1310 (line in Coconut source)
                p = _coconut_match_set_name_p  #1310 (line in Coconut source)
                end = _coconut_match_set_name_end  #1310 (line in Coconut source)

                return _coconut_tail_call_of(_made_of)((p, end), _C.skipSomeTill(_parser(p), _parser(end)))  #1310 (line in Coconut source)



        if _coconut_match_check_38 is False:  #1304 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def skipSomeTill[B]:', _coconut_match_args, _coconut_match_kwargs)  #1304 (line in Coconut source)




__all__ = [  #1313 (line in Coconut source)
    "tokens",  #1314 (line in Coconut source)
    "Parsec",  #1315 (line in Coconut source)
    "asParsec",  #1316 (line in Coconut source)
    "lazy",  #1317 (line in Coconut source)
    "runParser",  #1318 (line in Coconut source)
    "parse",  #1319 (line in Coconut source)
    "runParser_",  #1320 (line in Coconut source)
    "parseMaybe",  #1321 (line in Coconut source)
    "parseTest",  #1322 (line in Coconut source)
    "parseError",  #1323 (line in Coconut source)
    "failure",  #1324 (line in Coconut source)
    "fancyFailure",  #1325 (line in Coconut source)
    "unexpected",  #1326 (line in Coconut source)
    "customFailure",  #1327 (line in Coconut source)
    "region",  #1328 (line in Coconut source)
    "registerParseError",  #1329 (line in Coconut source)
    "registerFailure",  #1330 (line in Coconut source)
    "registerFancyFailure",  #1331 (line in Coconut source)
    "label",  #1332 (line in Coconut source)
    "hidden",  #1333 (line in Coconut source)
    "try_",  #1334 (line in Coconut source)
    "lookAhead",  #1335 (line in Coconut source)
    "notFollowedBy",  #1336 (line in Coconut source)
    "withRecovery",  #1337 (line in Coconut source)
    "observing",  #1338 (line in Coconut source)
    "eof",  #1339 (line in Coconut source)
    "token",  #1340 (line in Coconut source)
    "satisfy",  #1341 (line in Coconut source)
    "single",  #1342 (line in Coconut source)
    "anySingle",  #1343 (line in Coconut source)
    "anySingleBut",  #1344 (line in Coconut source)
    "oneOf",  #1345 (line in Coconut source)
    "noneOf",  #1346 (line in Coconut source)
    "chunk",  #1347 (line in Coconut source)
    "takeWhileP",  #1348 (line in Coconut source)
    "takeWhile1P",  #1349 (line in Coconut source)
    "scanned",  #1350 (line in Coconut source)
    "takeP",  #1351 (line in Coconut source)
    "takeRest",  #1352 (line in Coconut source)
    "atEnd",  #1353 (line in Coconut source)
    "getParserState",  #1354 (line in Coconut source)
    "getInput",  #1355 (line in Coconut source)
    "getOffset",  #1356 (line in Coconut source)
    "getSourcePos",  #1357 (line in Coconut source)
    "updateParserState",  #1358 (line in Coconut source)
    "setParserState",  #1359 (line in Coconut source)
    "setInput",  #1360 (line in Coconut source)
    "setOffset",  #1361 (line in Coconut source)
    "match_",  #1362 (line in Coconut source)
    "many",  #1363 (line in Coconut source)
    "some",  #1364 (line in Coconut source)
    "optional",  #1365 (line in Coconut source)
    "option",  #1366 (line in Coconut source)
    "choice",  #1367 (line in Coconut source)
    "between",  #1368 (line in Coconut source)
    "eitherP",  #1369 (line in Coconut source)
    "count",  #1370 (line in Coconut source)
    "count_",  #1371 (line in Coconut source)
    "sepBy",  #1372 (line in Coconut source)
    "sepBy1",  #1373 (line in Coconut source)
    "endBy",  #1374 (line in Coconut source)
    "endBy1",  #1375 (line in Coconut source)
    "sepEndBy",  #1376 (line in Coconut source)
    "sepEndBy1",  #1377 (line in Coconut source)
    "manyTill",  #1378 (line in Coconut source)
    "manyTill_",  #1379 (line in Coconut source)
    "someTill",  #1380 (line in Coconut source)
    "someTill_",  #1381 (line in Coconut source)
    "skipMany",  #1382 (line in Coconut source)
    "skipSome",  #1383 (line in Coconut source)
    "skipCount",  #1384 (line in Coconut source)
    "skipManyTill",  #1385 (line in Coconut source)
    "skipSomeTill", "_coconut_op_U3c_U3f_U3e"]  #1386 (line in Coconut source)

__all__.extend(_Pos.__all__)  # NOQA (re-exported; pyright reads this form)  #1390 (line in Coconut source)
__all__.extend(_State_.__all__)  # NOQA  #1391 (line in Coconut source)
__all__.extend(_Stream.__all__)  # NOQA  #1392 (line in Coconut source)
__all__.extend(_Error_.__all__)  # NOQA  #1393 (line in Coconut source)
