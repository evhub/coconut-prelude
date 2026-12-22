#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x395b8051

# Compiled with Coconut version 3.4.0-post_dev14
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

Haskell's ParsecT e s m only comes as Parsec e s here: put a transformer
over the parser instead (such as StateT, with lift for the parsers in it).
Names with a prime in Haskell end in an underscore (runParser_).
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
import os as _coconut_os
_coconut_header_info = ('3.4.0-post_dev14', '39', True)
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



if TYPE_CHECKING:  #42 (line in Coconut source)
    import typing as T  #42 (line in Coconut source)
else:  #42 (line in Coconut source)
    try:  #42 (line in Coconut source)
        T = _coconut.typing  #42 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #42 (line in Coconut source)
        raise _coconut.ImportError(_coconut.str(_coconut_imp_err))  #42 (line in Coconut source)

from prelude.base.classes import Monadic  #44 (line in Coconut source)
from prelude.base.classes import asTypeOf  #44 (line in Coconut source)
from prelude.base.foldable import _pushed  #45 (line in Coconut source)
from prelude.base.io import IO  #46 (line in Coconut source)
from prelude.base.io import putStr  #46 (line in Coconut source)
from prelude.base.io import putStrLn  #46 (line in Coconut source)
from prelude.base.show import show  #47 (line in Coconut source)
from prelude.base.types import Maybe  #48 (line in Coconut source)
from prelude.base.types import Unit  #48 (line in Coconut source)
from prelude.base.types import Just  #48 (line in Coconut source)
from prelude.base.types import Nothing  #48 (line in Coconut source)
from prelude.base.types import nothing  #48 (line in Coconut source)
from prelude.base.types import Left  #48 (line in Coconut source)
from prelude.base.types import Right  #48 (line in Coconut source)
from prelude.base.types import Either  #48 (line in Coconut source)
import prelude.Control.Monad.Combinators as _C  #49 (line in Coconut source)
from prelude.Data.List.NonEmpty import fromList  #50 (line in Coconut source)
# (before the names that they define, since State is also a type)
import prelude.Text.Megaparsec.Pos as _Pos  #52 (line in Coconut source)
import prelude.Text.Megaparsec.State as _State_  #53 (line in Coconut source)
import prelude.Text.Megaparsec.Stream as _Stream  #54 (line in Coconut source)
import prelude.Text.Megaparsec.Error as _Error_  #55 (line in Coconut source)
from prelude.Text.Megaparsec.Pos import *  # NOQA (re-exported)  #56 (line in Coconut source)
from prelude.Text.Megaparsec.State import *  # NOQA (re-exported)  #57 (line in Coconut source)
from prelude.Text.Megaparsec.Stream import *  # NOQA (re-exported)  #58 (line in Coconut source)
from prelude.Text.Megaparsec.Stream import _Source  #59 (line in Coconut source)
from prelude.Text.Megaparsec.Stream import _source  #59 (line in Coconut source)
from prelude.Text.Megaparsec.Stream import _pos_state  #59 (line in Coconut source)
from prelude.Text.Megaparsec.Stream import _move_to  #59 (line in Coconut source)
from prelude.Text.Megaparsec.Stream import _span  #59 (line in Coconut source)
from prelude.Text.Megaparsec.Error import *  # NOQA (re-exported)  #60 (line in Coconut source)


# Parsers. Inside of the interpreter, the state is an index into the input
# and a _St: the token at index i is at the offset i + shift, so parsers move
# through the input without copying the rest of it. Hints are what would
# also have been accepted at the current position (such as another digit
# after a number), which the next parser adds to its error if it fails there.

if TYPE_CHECKING:  #69 (line in Coconut source)
    _Hints: _coconut.typing.TypeAlias = 'T.FrozenSet[ErrorItem]'  #69 (line in Coconut source)
else:  #69 (line in Coconut source)
    _Hints = _coconut_type_alias('_Hints', 'T.FrozenSet[ErrorItem]', _coconut.globals())  #69 (line in Coconut source)


_no_hints: _Hints = _coconut.frozenset()  #71 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #71 (line in Coconut source)


class _St(_coconut.typing.NamedTuple("_St", [("inp", 'T.Any'), ("shift", 'int'), ("source", '_Source'), ("errors", 'T.Any')])):  #74 (line in Coconut source)
    __slots__ = ()  #74 (line in Coconut source)
    _coconut_is_data = True  #74 (line in Coconut source)
    __match_args__ = ('inp', 'shift', 'source', 'errors')  #74 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #74 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #74 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #74 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #74 (line in Coconut source)
    def __eq__(self, other):  #74 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #74 (line in Coconut source)
    def __hash__(self):  #74 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #74 (line in Coconut source)
    if not TYPE_CHECKING:  #74 (line in Coconut source)
        inp: T.Any  #74 (line in Coconut source)
        shift: int  #74 (line in Coconut source)
        source: _Source  #74 (line in Coconut source)
        errors: T.Any  #74 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #74 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #74 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #74 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #74 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #74 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (inp, shift, source, errors,) = _coconut.data_field_getters(4)  #74 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #74 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('inp', 'shift', 'source', 'errors'))  #74 (line in Coconut source)


class _coconut_union__Reply(_coconut.union_base):  #77 (line in Coconut source)
    __slots__ = ()  #77 (line in Coconut source)
    if TYPE_CHECKING:  #77 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[_Ok], _coconut.typing.Type[_Failed]], ...]]'  #77 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union__Reply]]'  #77 (line in Coconut source)
    else:  #77 (line in Coconut source)
        _coconut_union_variants = ('_Ok', '_Failed')  #77 (line in Coconut source)
_coconut.class_named(_coconut_py_str('_Reply'))(_coconut_union__Reply)  #77 (line in Coconut source)
class _Ok(_coconut_union__Reply, _coconut.typing.NamedTuple("_Ok", [("value", 'T.Any'), ("index", 'int'), ("state", '_St'), ("hints", '_Hints'), ("consumed", 'bool')]), _coconut.union_variant):  #78 (line in Coconut source)
    __slots__ = ()  #78 (line in Coconut source)
    _coconut_is_data = True  #78 (line in Coconut source)
    __match_args__ = ('value', 'index', 'state', 'hints', 'consumed')  #78 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #78 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #78 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #78 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #78 (line in Coconut source)
    def __eq__(self, other):  #78 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #78 (line in Coconut source)
    def __hash__(self):  #78 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #78 (line in Coconut source)
    if not TYPE_CHECKING:  #78 (line in Coconut source)
        value: T.Any  #78 (line in Coconut source)
        index: int  #78 (line in Coconut source)
        state: _St  #78 (line in Coconut source)
        hints: _Hints  #78 (line in Coconut source)
        consumed: bool  #78 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #78 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #78 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #78 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #78 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #78 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (value, index, state, hints, consumed,) = _coconut.data_field_getters(5)  #78 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #78 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('value', 'index', 'state', 'hints', 'consumed'))  #78 (line in Coconut source)
class _Failed(_coconut_union__Reply, _coconut.typing.NamedTuple("_Failed", [("err", 'ParseError'), ("index", 'int'), ("state", '_St'), ("consumed", 'bool')]), _coconut.union_variant):  #79 (line in Coconut source)
    __slots__ = ()  #79 (line in Coconut source)
    _coconut_is_data = True  #79 (line in Coconut source)
    __match_args__ = ('err', 'index', 'state', 'consumed')  #79 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #79 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #79 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #79 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #79 (line in Coconut source)
    def __eq__(self, other):  #79 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #79 (line in Coconut source)
    def __hash__(self):  #79 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #79 (line in Coconut source)
    if not TYPE_CHECKING:  #79 (line in Coconut source)
        err: ParseError  #79 (line in Coconut source)
        index: int  #79 (line in Coconut source)
        state: _St  #79 (line in Coconut source)
        consumed: bool  #79 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #79 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #79 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #79 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #79 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #79 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (err, index, state, consumed,) = _coconut.data_field_getters(4)  #79 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #79 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('err', 'index', 'state', 'consumed'))  #79 (line in Coconut source)


if TYPE_CHECKING:  #77 (line in Coconut source)
    _Reply = _Ok | _Failed  #77 (line in Coconut source)
else:  #77 (line in Coconut source)
    _coconut_union__Reply.__union_variants__ = (_Ok, _Failed)  #77 (line in Coconut source)
    _coconut_union__Reply.__union__ = _coconut_union__Reply  #77 (line in Coconut source)
    _Reply = _coconut_union__Reply  #77 (line in Coconut source)

_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #82 (line in Coconut source)
_coconut_typevar_B_0 = _coconut.typing.TypeVar("_coconut_typevar_B_0", infer_variance=True)  #111 (line in Coconut source)
_coconut_typevar_B_1 = _coconut.typing.TypeVar("_coconut_typevar_B_1", infer_variance=True)  #117 (line in Coconut source)
_coconut_typevar_B_2 = _coconut.typing.TypeVar("_coconut_typevar_B_2", infer_variance=True)  #120 (line in Coconut source)
class _coconut_union_Parsec(_coconut.union_base, Monadic[_coconut_typevar_A_0], _coconut.typing.Generic[_coconut_typevar_A_0]):  #82 (line in Coconut source)
    """
    data Parsec e s a
    -- a parser; a Functor, Applicative, Monad, MonadFail, and Alternative
    """  #86 (line in Coconut source)
    __slots__ = ()  #82 (line in Coconut source)
    if TYPE_CHECKING:  #82 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Type[_coconut_union_Parsec[_coconut.typing.Any]], ...]]'  #82 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_Parsec[_coconut.typing.Any]]]'  #82 (line in Coconut source)
    else:  #82 (line in Coconut source)
        _coconut_union_variants = ('_Prim', '_Pure', '_Lazy', '_Bind', '_Alt', '_Many', '_Try', '_Label', '_LookAhead', '_NotFollowedBy', '_Recover', '_Observe', '_Watch')  #82 (line in Coconut source)

    @staticmethod  #102 (line in Coconut source)
    def __pure__(x: T.Any) -> Parsec:  #103 (line in Coconut source)
        return _Pure(x)  #103 (line in Coconut source)


    @staticmethod  #105 (line in Coconut source)
    @_coconut_tco  #106 (line in Coconut source)
    def __fail__(msg: str) -> Parsec:  #106 (line in Coconut source)
        return _coconut_tail_call_of(fancyFailure)({ErrorFail(msg)})  #106 (line in Coconut source)


    @staticmethod  #108 (line in Coconut source)
    def __empty__() -> Parsec:  #109 (line in Coconut source)
        return _zero  #109 (line in Coconut source)


    def __fmap__(self: _coconut.typing.Union[_Prim[_coconut_typevar_A_0], _Pure[_coconut_typevar_A_0], _Lazy[_coconut_typevar_A_0], _Bind[_coconut_typevar_A_0], _Alt[_coconut_typevar_A_0], _Many[_coconut_typevar_A_0], _Try[_coconut_typevar_A_0], _Label[_coconut_typevar_A_0], _LookAhead[_coconut_typevar_A_0], _NotFollowedBy[_coconut_typevar_A_0], _Recover[_coconut_typevar_A_0], _Observe[_coconut_typevar_A_0], _Watch[_coconut_typevar_A_0]], func: _coconut.typing.Callable[[_coconut_typevar_A_0], _coconut_typevar_B_0]) -> Parsec[_coconut_typevar_B_0]:  # pyright: ignore[reportGeneralTypeIssues]  #111 (line in Coconut source)
        return _Bind(self, _coconut_base_compose(func, (_Pure, 0, False)))  #112 (line in Coconut source)


    def __ap__(self: _coconut.typing.Union[_Prim[_coconut_typevar_A_0], _Pure[_coconut_typevar_A_0], _Lazy[_coconut_typevar_A_0], _Bind[_coconut_typevar_A_0], _Alt[_coconut_typevar_A_0], _Many[_coconut_typevar_A_0], _Try[_coconut_typevar_A_0], _Label[_coconut_typevar_A_0], _LookAhead[_coconut_typevar_A_0], _NotFollowedBy[_coconut_typevar_A_0], _Recover[_coconut_typevar_A_0], _Observe[_coconut_typevar_A_0], _Watch[_coconut_typevar_A_0]], other: T.Any) -> Parsec:  # pyright: ignore[reportGeneralTypeIssues]  #114 (line in Coconut source)
        return _Bind(self, lambda f: asParsec(other).__fmap__(f))  #115 (line in Coconut source)


    def __bind__(self: _coconut.typing.Union[_Prim[_coconut_typevar_A_0], _Pure[_coconut_typevar_A_0], _Lazy[_coconut_typevar_A_0], _Bind[_coconut_typevar_A_0], _Alt[_coconut_typevar_A_0], _Many[_coconut_typevar_A_0], _Try[_coconut_typevar_A_0], _Label[_coconut_typevar_A_0], _LookAhead[_coconut_typevar_A_0], _NotFollowedBy[_coconut_typevar_A_0], _Recover[_coconut_typevar_A_0], _Observe[_coconut_typevar_A_0], _Watch[_coconut_typevar_A_0]], func: _coconut.typing.Callable[[_coconut_typevar_A_0], Parsec[_coconut_typevar_B_1]]) -> Parsec[_coconut_typevar_B_1]:  # pyright: ignore[reportGeneralTypeIssues]  #117 (line in Coconut source)
        return _Bind(self, func)  #118 (line in Coconut source)


    def __alt__(self: _coconut.typing.Union[_Prim[_coconut_typevar_A_0], _Pure[_coconut_typevar_A_0], _Lazy[_coconut_typevar_A_0], _Bind[_coconut_typevar_A_0], _Alt[_coconut_typevar_A_0], _Many[_coconut_typevar_A_0], _Try[_coconut_typevar_A_0], _Label[_coconut_typevar_A_0], _LookAhead[_coconut_typevar_A_0], _NotFollowedBy[_coconut_typevar_A_0], _Recover[_coconut_typevar_A_0], _Observe[_coconut_typevar_A_0], _Watch[_coconut_typevar_A_0]], other: Parsec[_coconut_typevar_B_2]) -> Parsec[_coconut.typing.Union[_coconut_typevar_A_0, _coconut_typevar_B_2]]:  # pyright: ignore[reportGeneralTypeIssues]  #120 (line in Coconut source)
        return _Alt(self, asParsec(other))  #121 (line in Coconut source)


    def __many__(self: _coconut.typing.Union[_Prim[_coconut_typevar_A_0], _Pure[_coconut_typevar_A_0], _Lazy[_coconut_typevar_A_0], _Bind[_coconut_typevar_A_0], _Alt[_coconut_typevar_A_0], _Many[_coconut_typevar_A_0], _Try[_coconut_typevar_A_0], _Label[_coconut_typevar_A_0], _LookAhead[_coconut_typevar_A_0], _NotFollowedBy[_coconut_typevar_A_0], _Recover[_coconut_typevar_A_0], _Observe[_coconut_typevar_A_0], _Watch[_coconut_typevar_A_0]]) -> Parsec:  # pyright: ignore[reportGeneralTypeIssues]  #123 (line in Coconut source)
        return _Many(self)  #123 (line in Coconut source)


    @_coconut_tco  #125 (line in Coconut source)
    def __some__(self: _coconut.typing.Union[_Prim[_coconut_typevar_A_0], _Pure[_coconut_typevar_A_0], _Lazy[_coconut_typevar_A_0], _Bind[_coconut_typevar_A_0], _Alt[_coconut_typevar_A_0], _Many[_coconut_typevar_A_0], _Try[_coconut_typevar_A_0], _Label[_coconut_typevar_A_0], _LookAhead[_coconut_typevar_A_0], _NotFollowedBy[_coconut_typevar_A_0], _Recover[_coconut_typevar_A_0], _Observe[_coconut_typevar_A_0], _Watch[_coconut_typevar_A_0]]) -> Parsec:  # pyright: ignore[reportGeneralTypeIssues]  #125 (line in Coconut source)
        return _coconut_tail_call_of(some)(self)  #125 (line in Coconut source)


    def __repr__(self: _coconut.typing.Union[_Prim[_coconut_typevar_A_0], _Pure[_coconut_typevar_A_0], _Lazy[_coconut_typevar_A_0], _Bind[_coconut_typevar_A_0], _Alt[_coconut_typevar_A_0], _Many[_coconut_typevar_A_0], _Try[_coconut_typevar_A_0], _Label[_coconut_typevar_A_0], _LookAhead[_coconut_typevar_A_0], _NotFollowedBy[_coconut_typevar_A_0], _Recover[_coconut_typevar_A_0], _Observe[_coconut_typevar_A_0], _Watch[_coconut_typevar_A_0]]) -> str:  # pyright: ignore[reportGeneralTypeIssues]  #127 (line in Coconut source)
        return "<Parsec>"  #127 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #82 (line in Coconut source)
_coconut.class_named(_coconut_py_str('Parsec'))(_coconut_union_Parsec)  #82 (line in Coconut source)
if TYPE_CHECKING:  #87 (line in Coconut source)
    class _coconut_data_fields__Prim(_coconut.typing.Tuple['_coconut.typing.Callable[[_St, int], _Reply]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_0]):  #87 (line in Coconut source)
        __match_args__ = ('run',)  #87 (line in Coconut source)
        def __new__(cls, run: '_coconut.typing.Callable[[_St, int], _Reply]') -> '_Prim[_coconut.typing.Any]':  #87 (line in Coconut source)
            raise _coconut.NotImplementedError()  #87 (line in Coconut source)
        @_coconut.property  #87 (line in Coconut source)
        def run(self) -> '_coconut.typing.Callable[[_St, int], _Reply]':  #87 (line in Coconut source)
            raise _coconut.NotImplementedError()  #87 (line in Coconut source)
else:  #87 (line in Coconut source)
    class _coconut_data_fields__Prim(_coconut.typing.NamedTuple("_Prim", [("run", '_coconut.typing.Callable[[_St, int], _Reply]')]), _coconut.typing.Generic[_coconut_typevar_A_0]):  #87 (line in Coconut source)
        __slots__ = ()  #87 (line in Coconut source)
class _Prim(_coconut_union_Parsec[_coconut_typevar_A_0], _coconut_data_fields__Prim[_coconut_typevar_A_0], _coconut.union_variant, Monadic[_coconut_typevar_A_0]):  #87 (line in Coconut source)
    __slots__ = ()  #87 (line in Coconut source)
    _coconut_is_data = True  #87 (line in Coconut source)
    __match_args__ = ('run',)  #87 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #87 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #87 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #87 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #87 (line in Coconut source)
    def __eq__(self, other):  #87 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #87 (line in Coconut source)
    def __hash__(self):  #87 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #87 (line in Coconut source)
    if not TYPE_CHECKING:  #87 (line in Coconut source)
        run: _coconut.typing.Callable[[_St, int], _Reply]  #87 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #87 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #87 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #87 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #87 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (run,) = _coconut.data_field_getters(1)  #87 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #87 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('run',))  #87 (line in Coconut source)
if TYPE_CHECKING:  #88 (line in Coconut source)
    class _coconut_data_fields__Pure(_coconut.typing.Tuple['T.Any'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_0]):  #88 (line in Coconut source)
        __match_args__ = ('x',)  #88 (line in Coconut source)
        def __new__(cls, x: 'T.Any') -> '_Pure[_coconut.typing.Any]':  #88 (line in Coconut source)
            raise _coconut.NotImplementedError()  #88 (line in Coconut source)
        @_coconut.property  #88 (line in Coconut source)
        def x(self) -> 'T.Any':  #88 (line in Coconut source)
            raise _coconut.NotImplementedError()  #88 (line in Coconut source)
else:  #88 (line in Coconut source)
    class _coconut_data_fields__Pure(_coconut.typing.NamedTuple("_Pure", [("x", 'T.Any')]), _coconut.typing.Generic[_coconut_typevar_A_0]):  #88 (line in Coconut source)
        __slots__ = ()  #88 (line in Coconut source)
class _Pure(_coconut_union_Parsec[_coconut_typevar_A_0], _coconut_data_fields__Pure[_coconut_typevar_A_0], _coconut.union_variant, Monadic[_coconut_typevar_A_0]):  #88 (line in Coconut source)
    __slots__ = ()  #88 (line in Coconut source)
    _coconut_is_data = True  #88 (line in Coconut source)
    __match_args__ = ('x',)  #88 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #88 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #88 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #88 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #88 (line in Coconut source)
    def __eq__(self, other):  #88 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #88 (line in Coconut source)
    def __hash__(self):  #88 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #88 (line in Coconut source)
    if not TYPE_CHECKING:  #88 (line in Coconut source)
        x: T.Any  #88 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #88 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #88 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #88 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #88 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (x,) = _coconut.data_field_getters(1)  #88 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #88 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('x',))  #88 (line in Coconut source)
if TYPE_CHECKING:  #89 (line in Coconut source)
    class _coconut_data_fields__Lazy(_coconut.typing.Tuple['_coconut.typing.Callable[[], T.Any]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_0]):  #89 (line in Coconut source)
        __match_args__ = ('thunk',)  #89 (line in Coconut source)
        def __new__(cls, thunk: '_coconut.typing.Callable[[], T.Any]') -> '_Lazy[_coconut.typing.Any]':  #89 (line in Coconut source)
            raise _coconut.NotImplementedError()  #89 (line in Coconut source)
        @_coconut.property  #89 (line in Coconut source)
        def thunk(self) -> '_coconut.typing.Callable[[], T.Any]':  #89 (line in Coconut source)
            raise _coconut.NotImplementedError()  #89 (line in Coconut source)
else:  #89 (line in Coconut source)
    class _coconut_data_fields__Lazy(_coconut.typing.NamedTuple("_Lazy", [("thunk", '_coconut.typing.Callable[[], T.Any]')]), _coconut.typing.Generic[_coconut_typevar_A_0]):  #89 (line in Coconut source)
        __slots__ = ()  #89 (line in Coconut source)
class _Lazy(_coconut_union_Parsec[_coconut_typevar_A_0], _coconut_data_fields__Lazy[_coconut_typevar_A_0], _coconut.union_variant, Monadic[_coconut_typevar_A_0]):  #89 (line in Coconut source)
    __slots__ = ()  #89 (line in Coconut source)
    _coconut_is_data = True  #89 (line in Coconut source)
    __match_args__ = ('thunk',)  #89 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #89 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #89 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #89 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #89 (line in Coconut source)
    def __eq__(self, other):  #89 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #89 (line in Coconut source)
    def __hash__(self):  #89 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #89 (line in Coconut source)
    if not TYPE_CHECKING:  #89 (line in Coconut source)
        thunk: _coconut.typing.Callable[[], T.Any]  #89 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #89 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #89 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #89 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #89 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (thunk,) = _coconut.data_field_getters(1)  #89 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #89 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('thunk',))  #89 (line in Coconut source)
if TYPE_CHECKING:  #90 (line in Coconut source)
    class _coconut_data_fields__Bind(_coconut.typing.Tuple['Parsec', '_coconut.typing.Callable[[T.Any], T.Any]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_0]):  #90 (line in Coconut source)
        __match_args__ = ('p', 'func')  #90 (line in Coconut source)
        def __new__(cls, p: 'Parsec', func: '_coconut.typing.Callable[[T.Any], T.Any]') -> '_Bind[_coconut.typing.Any]':  #90 (line in Coconut source)
            raise _coconut.NotImplementedError()  #90 (line in Coconut source)
        @_coconut.property  #90 (line in Coconut source)
        def p(self) -> 'Parsec':  #90 (line in Coconut source)
            raise _coconut.NotImplementedError()  #90 (line in Coconut source)
        @_coconut.property  #90 (line in Coconut source)
        def func(self) -> '_coconut.typing.Callable[[T.Any], T.Any]':  #90 (line in Coconut source)
            raise _coconut.NotImplementedError()  #90 (line in Coconut source)
else:  #90 (line in Coconut source)
    class _coconut_data_fields__Bind(_coconut.typing.NamedTuple("_Bind", [("p", 'Parsec'), ("func", '_coconut.typing.Callable[[T.Any], T.Any]')]), _coconut.typing.Generic[_coconut_typevar_A_0]):  #90 (line in Coconut source)
        __slots__ = ()  #90 (line in Coconut source)
class _Bind(_coconut_union_Parsec[_coconut_typevar_A_0], _coconut_data_fields__Bind[_coconut_typevar_A_0], _coconut.union_variant, Monadic[_coconut_typevar_A_0]):  #90 (line in Coconut source)
    __slots__ = ()  #90 (line in Coconut source)
    _coconut_is_data = True  #90 (line in Coconut source)
    __match_args__ = ('p', 'func')  #90 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #90 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #90 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #90 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #90 (line in Coconut source)
    def __eq__(self, other):  #90 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #90 (line in Coconut source)
    def __hash__(self):  #90 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #90 (line in Coconut source)
    if not TYPE_CHECKING:  #90 (line in Coconut source)
        p: Parsec  #90 (line in Coconut source)
        func: _coconut.typing.Callable[[T.Any], T.Any]  #90 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #90 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #90 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #90 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #90 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (p, func,) = _coconut.data_field_getters(2)  #90 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #90 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('p', 'func'))  #90 (line in Coconut source)
if TYPE_CHECKING:  #91 (line in Coconut source)
    class _coconut_data_fields__Alt(_coconut.typing.Tuple['Parsec', 'Parsec'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_0]):  #91 (line in Coconut source)
        __match_args__ = ('left', 'right')  #91 (line in Coconut source)
        def __new__(cls, left: 'Parsec', right: 'Parsec') -> '_Alt[_coconut.typing.Any]':  #91 (line in Coconut source)
            raise _coconut.NotImplementedError()  #91 (line in Coconut source)
        @_coconut.property  #91 (line in Coconut source)
        def left(self) -> 'Parsec':  #91 (line in Coconut source)
            raise _coconut.NotImplementedError()  #91 (line in Coconut source)
        @_coconut.property  #91 (line in Coconut source)
        def right(self) -> 'Parsec':  #91 (line in Coconut source)
            raise _coconut.NotImplementedError()  #91 (line in Coconut source)
else:  #91 (line in Coconut source)
    class _coconut_data_fields__Alt(_coconut.typing.NamedTuple("_Alt", [("left", 'Parsec'), ("right", 'Parsec')]), _coconut.typing.Generic[_coconut_typevar_A_0]):  #91 (line in Coconut source)
        __slots__ = ()  #91 (line in Coconut source)
class _Alt(_coconut_union_Parsec[_coconut_typevar_A_0], _coconut_data_fields__Alt[_coconut_typevar_A_0], _coconut.union_variant, Monadic[_coconut_typevar_A_0]):  #91 (line in Coconut source)
    __slots__ = ()  #91 (line in Coconut source)
    _coconut_is_data = True  #91 (line in Coconut source)
    __match_args__ = ('left', 'right')  #91 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #91 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #91 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #91 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #91 (line in Coconut source)
    def __eq__(self, other):  #91 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #91 (line in Coconut source)
    def __hash__(self):  #91 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #91 (line in Coconut source)
    if not TYPE_CHECKING:  #91 (line in Coconut source)
        left: Parsec  #91 (line in Coconut source)
        right: Parsec  #91 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #91 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #91 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #91 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #91 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (left, right,) = _coconut.data_field_getters(2)  #91 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #91 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('left', 'right'))  #91 (line in Coconut source)
if TYPE_CHECKING:  #92 (line in Coconut source)
    class _coconut_data_fields__Many(_coconut.typing.Tuple['Parsec'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_0]):  #92 (line in Coconut source)
        __match_args__ = ('repeated',)  #92 (line in Coconut source)
        def __new__(cls, repeated: 'Parsec') -> '_Many[_coconut.typing.Any]':  #92 (line in Coconut source)
            raise _coconut.NotImplementedError()  #92 (line in Coconut source)
        @_coconut.property  #92 (line in Coconut source)
        def repeated(self) -> 'Parsec':  #92 (line in Coconut source)
            raise _coconut.NotImplementedError()  #92 (line in Coconut source)
else:  #92 (line in Coconut source)
    class _coconut_data_fields__Many(_coconut.typing.NamedTuple("_Many", [("repeated", 'Parsec')]), _coconut.typing.Generic[_coconut_typevar_A_0]):  #92 (line in Coconut source)
        __slots__ = ()  #92 (line in Coconut source)
class _Many(_coconut_union_Parsec[_coconut_typevar_A_0], _coconut_data_fields__Many[_coconut_typevar_A_0], _coconut.union_variant, Monadic[_coconut_typevar_A_0]):  #92 (line in Coconut source)
    __slots__ = ()  #92 (line in Coconut source)
    _coconut_is_data = True  #92 (line in Coconut source)
    __match_args__ = ('repeated',)  #92 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #92 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #92 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #92 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #92 (line in Coconut source)
    def __eq__(self, other):  #92 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #92 (line in Coconut source)
    def __hash__(self):  #92 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #92 (line in Coconut source)
    if not TYPE_CHECKING:  #92 (line in Coconut source)
        repeated: Parsec  #92 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #92 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #92 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #92 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #92 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (repeated,) = _coconut.data_field_getters(1)  #92 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #92 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('repeated',))  #92 (line in Coconut source)
if TYPE_CHECKING:  #93 (line in Coconut source)
    class _coconut_data_fields__Try(_coconut.typing.Tuple['Parsec'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_0]):  #93 (line in Coconut source)
        __match_args__ = ('inner',)  #93 (line in Coconut source)
        def __new__(cls, inner: 'Parsec') -> '_Try[_coconut.typing.Any]':  #93 (line in Coconut source)
            raise _coconut.NotImplementedError()  #93 (line in Coconut source)
        @_coconut.property  #93 (line in Coconut source)
        def inner(self) -> 'Parsec':  #93 (line in Coconut source)
            raise _coconut.NotImplementedError()  #93 (line in Coconut source)
else:  #93 (line in Coconut source)
    class _coconut_data_fields__Try(_coconut.typing.NamedTuple("_Try", [("inner", 'Parsec')]), _coconut.typing.Generic[_coconut_typevar_A_0]):  #93 (line in Coconut source)
        __slots__ = ()  #93 (line in Coconut source)
class _Try(_coconut_union_Parsec[_coconut_typevar_A_0], _coconut_data_fields__Try[_coconut_typevar_A_0], _coconut.union_variant, Monadic[_coconut_typevar_A_0]):  #93 (line in Coconut source)
    __slots__ = ()  #93 (line in Coconut source)
    _coconut_is_data = True  #93 (line in Coconut source)
    __match_args__ = ('inner',)  #93 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #93 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #93 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #93 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #93 (line in Coconut source)
    def __eq__(self, other):  #93 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #93 (line in Coconut source)
    def __hash__(self):  #93 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #93 (line in Coconut source)
    if not TYPE_CHECKING:  #93 (line in Coconut source)
        inner: Parsec  #93 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #93 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #93 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #93 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #93 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (inner,) = _coconut.data_field_getters(1)  #93 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #93 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('inner',))  #93 (line in Coconut source)
if TYPE_CHECKING:  #94 (line in Coconut source)
    class _coconut_data_fields__Label(_coconut.typing.Tuple['Parsec', 'str'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_0]):  #94 (line in Coconut source)
        __match_args__ = ('labelled', 'name')  #94 (line in Coconut source)
        def __new__(cls, labelled: 'Parsec', name: 'str') -> '_Label[_coconut.typing.Any]':  #94 (line in Coconut source)
            raise _coconut.NotImplementedError()  #94 (line in Coconut source)
        @_coconut.property  #94 (line in Coconut source)
        def labelled(self) -> 'Parsec':  #94 (line in Coconut source)
            raise _coconut.NotImplementedError()  #94 (line in Coconut source)
        @_coconut.property  #94 (line in Coconut source)
        def name(self) -> 'str':  #94 (line in Coconut source)
            raise _coconut.NotImplementedError()  #94 (line in Coconut source)
else:  #94 (line in Coconut source)
    class _coconut_data_fields__Label(_coconut.typing.NamedTuple("_Label", [("labelled", 'Parsec'), ("name", 'str')]), _coconut.typing.Generic[_coconut_typevar_A_0]):  #94 (line in Coconut source)
        __slots__ = ()  #94 (line in Coconut source)
class _Label(_coconut_union_Parsec[_coconut_typevar_A_0], _coconut_data_fields__Label[_coconut_typevar_A_0], _coconut.union_variant, Monadic[_coconut_typevar_A_0]):  #94 (line in Coconut source)
    __slots__ = ()  #94 (line in Coconut source)
    _coconut_is_data = True  #94 (line in Coconut source)
    __match_args__ = ('labelled', 'name')  #94 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #94 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #94 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #94 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #94 (line in Coconut source)
    def __eq__(self, other):  #94 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #94 (line in Coconut source)
    def __hash__(self):  #94 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #94 (line in Coconut source)
    if not TYPE_CHECKING:  #94 (line in Coconut source)
        labelled: Parsec  #94 (line in Coconut source)
        name: str  #94 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #94 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #94 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #94 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #94 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (labelled, name,) = _coconut.data_field_getters(2)  #94 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #94 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('labelled', 'name'))  #94 (line in Coconut source)
if TYPE_CHECKING:  #95 (line in Coconut source)
    class _coconut_data_fields__LookAhead(_coconut.typing.Tuple['Parsec'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_0]):  #95 (line in Coconut source)
        __match_args__ = ('ahead',)  #95 (line in Coconut source)
        def __new__(cls, ahead: 'Parsec') -> '_LookAhead[_coconut.typing.Any]':  #95 (line in Coconut source)
            raise _coconut.NotImplementedError()  #95 (line in Coconut source)
        @_coconut.property  #95 (line in Coconut source)
        def ahead(self) -> 'Parsec':  #95 (line in Coconut source)
            raise _coconut.NotImplementedError()  #95 (line in Coconut source)
else:  #95 (line in Coconut source)
    class _coconut_data_fields__LookAhead(_coconut.typing.NamedTuple("_LookAhead", [("ahead", 'Parsec')]), _coconut.typing.Generic[_coconut_typevar_A_0]):  #95 (line in Coconut source)
        __slots__ = ()  #95 (line in Coconut source)
class _LookAhead(_coconut_union_Parsec[_coconut_typevar_A_0], _coconut_data_fields__LookAhead[_coconut_typevar_A_0], _coconut.union_variant, Monadic[_coconut_typevar_A_0]):  #95 (line in Coconut source)
    __slots__ = ()  #95 (line in Coconut source)
    _coconut_is_data = True  #95 (line in Coconut source)
    __match_args__ = ('ahead',)  #95 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #95 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #95 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #95 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #95 (line in Coconut source)
    def __eq__(self, other):  #95 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #95 (line in Coconut source)
    def __hash__(self):  #95 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #95 (line in Coconut source)
    if not TYPE_CHECKING:  #95 (line in Coconut source)
        ahead: Parsec  #95 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #95 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #95 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #95 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #95 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (ahead,) = _coconut.data_field_getters(1)  #95 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #95 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('ahead',))  #95 (line in Coconut source)
if TYPE_CHECKING:  #96 (line in Coconut source)
    class _coconut_data_fields__NotFollowedBy(_coconut.typing.Tuple['Parsec'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_0]):  #96 (line in Coconut source)
        __match_args__ = ('unwanted',)  #96 (line in Coconut source)
        def __new__(cls, unwanted: 'Parsec') -> '_NotFollowedBy[_coconut.typing.Any]':  #96 (line in Coconut source)
            raise _coconut.NotImplementedError()  #96 (line in Coconut source)
        @_coconut.property  #96 (line in Coconut source)
        def unwanted(self) -> 'Parsec':  #96 (line in Coconut source)
            raise _coconut.NotImplementedError()  #96 (line in Coconut source)
else:  #96 (line in Coconut source)
    class _coconut_data_fields__NotFollowedBy(_coconut.typing.NamedTuple("_NotFollowedBy", [("unwanted", 'Parsec')]), _coconut.typing.Generic[_coconut_typevar_A_0]):  #96 (line in Coconut source)
        __slots__ = ()  #96 (line in Coconut source)
class _NotFollowedBy(_coconut_union_Parsec[_coconut_typevar_A_0], _coconut_data_fields__NotFollowedBy[_coconut_typevar_A_0], _coconut.union_variant, Monadic[_coconut_typevar_A_0]):  #96 (line in Coconut source)
    __slots__ = ()  #96 (line in Coconut source)
    _coconut_is_data = True  #96 (line in Coconut source)
    __match_args__ = ('unwanted',)  #96 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #96 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #96 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #96 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #96 (line in Coconut source)
    def __eq__(self, other):  #96 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #96 (line in Coconut source)
    def __hash__(self):  #96 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #96 (line in Coconut source)
    if not TYPE_CHECKING:  #96 (line in Coconut source)
        unwanted: Parsec  #96 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #96 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #96 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #96 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #96 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (unwanted,) = _coconut.data_field_getters(1)  #96 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #96 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('unwanted',))  #96 (line in Coconut source)
if TYPE_CHECKING:  #97 (line in Coconut source)
    class _coconut_data_fields__Recover(_coconut.typing.Tuple['Parsec', '_coconut.typing.Callable[[ParseError], T.Any]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_0]):  #97 (line in Coconut source)
        __match_args__ = ('risky', 'handler')  #97 (line in Coconut source)
        def __new__(cls, risky: 'Parsec', handler: '_coconut.typing.Callable[[ParseError], T.Any]') -> '_Recover[_coconut.typing.Any]':  #97 (line in Coconut source)
            raise _coconut.NotImplementedError()  #97 (line in Coconut source)
        @_coconut.property  #97 (line in Coconut source)
        def risky(self) -> 'Parsec':  #97 (line in Coconut source)
            raise _coconut.NotImplementedError()  #97 (line in Coconut source)
        @_coconut.property  #97 (line in Coconut source)
        def handler(self) -> '_coconut.typing.Callable[[ParseError], T.Any]':  #97 (line in Coconut source)
            raise _coconut.NotImplementedError()  #97 (line in Coconut source)
else:  #97 (line in Coconut source)
    class _coconut_data_fields__Recover(_coconut.typing.NamedTuple("_Recover", [("risky", 'Parsec'), ("handler", '_coconut.typing.Callable[[ParseError], T.Any]')]), _coconut.typing.Generic[_coconut_typevar_A_0]):  #97 (line in Coconut source)
        __slots__ = ()  #97 (line in Coconut source)
class _Recover(_coconut_union_Parsec[_coconut_typevar_A_0], _coconut_data_fields__Recover[_coconut_typevar_A_0], _coconut.union_variant, Monadic[_coconut_typevar_A_0]):  #97 (line in Coconut source)
    __slots__ = ()  #97 (line in Coconut source)
    _coconut_is_data = True  #97 (line in Coconut source)
    __match_args__ = ('risky', 'handler')  #97 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #97 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #97 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #97 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #97 (line in Coconut source)
    def __eq__(self, other):  #97 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #97 (line in Coconut source)
    def __hash__(self):  #97 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #97 (line in Coconut source)
    if not TYPE_CHECKING:  #97 (line in Coconut source)
        risky: Parsec  #97 (line in Coconut source)
        handler: _coconut.typing.Callable[[ParseError], T.Any]  #97 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #97 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #97 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #97 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #97 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (risky, handler,) = _coconut.data_field_getters(2)  #97 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #97 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('risky', 'handler'))  #97 (line in Coconut source)
if TYPE_CHECKING:  #98 (line in Coconut source)
    class _coconut_data_fields__Observe(_coconut.typing.Tuple['Parsec'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_0]):  #98 (line in Coconut source)
        __match_args__ = ('observed',)  #98 (line in Coconut source)
        def __new__(cls, observed: 'Parsec') -> '_Observe[_coconut.typing.Any]':  #98 (line in Coconut source)
            raise _coconut.NotImplementedError()  #98 (line in Coconut source)
        @_coconut.property  #98 (line in Coconut source)
        def observed(self) -> 'Parsec':  #98 (line in Coconut source)
            raise _coconut.NotImplementedError()  #98 (line in Coconut source)
else:  #98 (line in Coconut source)
    class _coconut_data_fields__Observe(_coconut.typing.NamedTuple("_Observe", [("observed", 'Parsec')]), _coconut.typing.Generic[_coconut_typevar_A_0]):  #98 (line in Coconut source)
        __slots__ = ()  #98 (line in Coconut source)
class _Observe(_coconut_union_Parsec[_coconut_typevar_A_0], _coconut_data_fields__Observe[_coconut_typevar_A_0], _coconut.union_variant, Monadic[_coconut_typevar_A_0]):  #98 (line in Coconut source)
    __slots__ = ()  #98 (line in Coconut source)
    _coconut_is_data = True  #98 (line in Coconut source)
    __match_args__ = ('observed',)  #98 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #98 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #98 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #98 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #98 (line in Coconut source)
    def __eq__(self, other):  #98 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #98 (line in Coconut source)
    def __hash__(self):  #98 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #98 (line in Coconut source)
    if not TYPE_CHECKING:  #98 (line in Coconut source)
        observed: Parsec  #98 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #98 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #98 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #98 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #98 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (observed,) = _coconut.data_field_getters(1)  #98 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #98 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('observed',))  #98 (line in Coconut source)
if TYPE_CHECKING:  #99 (line in Coconut source)
    class _coconut_data_fields__Watch(_coconut.typing.Tuple['Parsec', '_coconut.typing.Callable[[_St, int, _Reply], T.Any]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_0]):  #99 (line in Coconut source)
        __match_args__ = ('watched', 'report')  #99 (line in Coconut source)
        def __new__(cls, watched: 'Parsec', report: '_coconut.typing.Callable[[_St, int, _Reply], T.Any]') -> '_Watch[_coconut.typing.Any]':  #99 (line in Coconut source)
            raise _coconut.NotImplementedError()  #99 (line in Coconut source)
        @_coconut.property  #99 (line in Coconut source)
        def watched(self) -> 'Parsec':  #99 (line in Coconut source)
            raise _coconut.NotImplementedError()  #99 (line in Coconut source)
        @_coconut.property  #99 (line in Coconut source)
        def report(self) -> '_coconut.typing.Callable[[_St, int, _Reply], T.Any]':  #99 (line in Coconut source)
            raise _coconut.NotImplementedError()  #99 (line in Coconut source)
else:  #99 (line in Coconut source)
    class _coconut_data_fields__Watch(_coconut.typing.NamedTuple("_Watch", [("watched", 'Parsec'), ("report", '_coconut.typing.Callable[[_St, int, _Reply], T.Any]')]), _coconut.typing.Generic[_coconut_typevar_A_0]):  #99 (line in Coconut source)
        __slots__ = ()  #99 (line in Coconut source)
class _Watch(_coconut_union_Parsec[_coconut_typevar_A_0], _coconut_data_fields__Watch[_coconut_typevar_A_0], _coconut.union_variant, Monadic[_coconut_typevar_A_0]):  #99 (line in Coconut source)
    __slots__ = ()  #99 (line in Coconut source)
    _coconut_is_data = True  #99 (line in Coconut source)
    __match_args__ = ('watched', 'report')  #99 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #99 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #99 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #99 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #99 (line in Coconut source)
    def __eq__(self, other):  #99 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #99 (line in Coconut source)
    def __hash__(self):  #99 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #99 (line in Coconut source)
    if not TYPE_CHECKING:  #99 (line in Coconut source)
        watched: Parsec  #99 (line in Coconut source)
        report: _coconut.typing.Callable[[_St, int, _Reply], T.Any]  #99 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #99 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #99 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #99 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #99 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (watched, report,) = _coconut.data_field_getters(2)  #99 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #99 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('watched', 'report'))  #99 (line in Coconut source)

if TYPE_CHECKING:  #82 (line in Coconut source)
    Parsec = _coconut.typing.Union[_Prim[_coconut_typevar_A_0], _Pure[_coconut_typevar_A_0], _Lazy[_coconut_typevar_A_0], _Bind[_coconut_typevar_A_0], _Alt[_coconut_typevar_A_0], _Many[_coconut_typevar_A_0], _Try[_coconut_typevar_A_0], _Label[_coconut_typevar_A_0], _LookAhead[_coconut_typevar_A_0], _NotFollowedBy[_coconut_typevar_A_0], _Recover[_coconut_typevar_A_0], _Observe[_coconut_typevar_A_0], _Watch[_coconut_typevar_A_0]]  #82 (line in Coconut source)
else:  #82 (line in Coconut source)
    _coconut_union_Parsec.__union_variants__ = (_Prim, _Pure, _Lazy, _Bind, _Alt, _Many, _Try, _Label, _LookAhead, _NotFollowedBy, _Recover, _Observe, _Watch)  #82 (line in Coconut source)
    _coconut_union_Parsec.__union__ = _coconut_union_Parsec  #82 (line in Coconut source)
    Parsec = _coconut_union_Parsec  #82 (line in Coconut source)

def _failed(st: _St, idx: int, unexpected: Maybe[ErrorItem], expected: _Hints) -> _Reply:  #130 (line in Coconut source)
    return _Failed(TrivialError(idx + st.shift, unexpected, expected), idx, st, False)  #131 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_failed)  #130 (line in Coconut source)


_zero: Parsec[T.Any] = _Prim(lambda st, idx: _failed(st, idx, nothing, _no_hints))  #134 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #134 (line in Coconut source)


_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #137 (line in Coconut source)

@_coconut_tco  #137 (line in Coconut source)
def asParsec(p: Parsec[_coconut_typevar_A_1]) -> Parsec[_coconut_typevar_A_1]:  #137 (line in Coconut source)
    """
    asParsec :: Parsec e s a -> Parsec e s a
    -- resolves placeholders like pure(x) and empty to Parsec
    """  #141 (line in Coconut source)
    return _coconut_tail_call_of((asTypeOf))(p, _zero)  #142 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(asParsec)  #137 (line in Coconut source)


_coconut_typevar_A_2 = _coconut.typing.TypeVar("_coconut_typevar_A_2", infer_variance=True)  #145 (line in Coconut source)

def lazy(thunk: _coconut.typing.Callable[[], Parsec[_coconut_typevar_A_2]]) -> Parsec[_coconut_typevar_A_2]:  #145 (line in Coconut source)
    """
    lazy :: (() -> Parsec e s a) -> Parsec e s a
    -- the parser thunk() returns, built only when it runs (for recursive
    --  grammars, since Python evaluates p <|> q eagerly)
    """  #150 (line in Coconut source)
    return _Lazy(thunk)  #151 (line in Coconut source)


# The interpreter, which works as Text.Parsec's does: _parse runs a node,
# pushing a frame for each combinator that it goes into, and _reply pops
# them, each frame turning its parser's reply into its own. They call each
# other in tail position, so Coconut's TCO makes them a loop.


if not TYPE_CHECKING: _coconut_lazy_annotate_def(lazy)  #145 (line in Coconut source)


class _coconut_union__Frame(_coconut.union_base):  #160 (line in Coconut source)
    __slots__ = ()  #160 (line in Coconut source)
    if TYPE_CHECKING:  #160 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[_BindK], _coconut.typing.Type[_ThenK], _coconut.typing.Type[_AltK], _coconut.typing.Type[_OrElseK], _coconut.typing.Type[_ManyK], _coconut.typing.Type[_TryK], _coconut.typing.Type[_LabelK], _coconut.typing.Type[_LookAheadK], _coconut.typing.Type[_NotFollowedByK], _coconut.typing.Type[_RecoverK], _coconut.typing.Type[_RecoveringK], _coconut.typing.Type[_ObserveK], _coconut.typing.Type[_WatchK]], ...]]'  #160 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union__Frame]]'  #160 (line in Coconut source)
    else:  #160 (line in Coconut source)
        _coconut_union_variants = ('_BindK', '_ThenK', '_AltK', '_OrElseK', '_ManyK', '_TryK', '_LabelK', '_LookAheadK', '_NotFollowedByK', '_RecoverK', '_RecoveringK', '_ObserveK', '_WatchK')  #160 (line in Coconut source)
_coconut.class_named(_coconut_py_str('_Frame'))(_coconut_union__Frame)  #160 (line in Coconut source)
class _BindK(_coconut_union__Frame, _coconut.typing.NamedTuple("_BindK", [("func", '_coconut.typing.Callable[[T.Any], T.Any]')]), _coconut.union_variant):  #161 (line in Coconut source)
    __slots__ = ()  #161 (line in Coconut source)
    _coconut_is_data = True  #161 (line in Coconut source)
    __match_args__ = ('func',)  #161 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #161 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #161 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #161 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #161 (line in Coconut source)
    def __eq__(self, other):  #161 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #161 (line in Coconut source)
    def __hash__(self):  #161 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #161 (line in Coconut source)
    if not TYPE_CHECKING:  #161 (line in Coconut source)
        func: _coconut.typing.Callable[[T.Any], T.Any]  #161 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #161 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #161 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #161 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #161 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #161 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (func,) = _coconut.data_field_getters(1)  #161 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #161 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('func',))  #161 (line in Coconut source)
class _ThenK(_coconut_union__Frame, _coconut.typing.NamedTuple("_ThenK", [("hints", '_Hints'), ("consumed", 'bool')]), _coconut.union_variant):  #162 (line in Coconut source)
    __slots__ = ()  #162 (line in Coconut source)
    _coconut_is_data = True  #162 (line in Coconut source)
    __match_args__ = ('hints', 'consumed')  #162 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #162 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #162 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #162 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #162 (line in Coconut source)
    def __eq__(self, other):  #162 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #162 (line in Coconut source)
    def __hash__(self):  #162 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #162 (line in Coconut source)
    if not TYPE_CHECKING:  #162 (line in Coconut source)
        hints: _Hints  #162 (line in Coconut source)
        consumed: bool  #162 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #162 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #162 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #162 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #162 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #162 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (hints, consumed,) = _coconut.data_field_getters(2)  #162 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #162 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('hints', 'consumed'))  #162 (line in Coconut source)
class _AltK(_coconut_union__Frame, _coconut.typing.NamedTuple("_AltK", [("right", 'Parsec'), ("start", 'int'), ("state", '_St')]), _coconut.union_variant):  #163 (line in Coconut source)
    __slots__ = ()  #163 (line in Coconut source)
    _coconut_is_data = True  #163 (line in Coconut source)
    __match_args__ = ('right', 'start', 'state')  #163 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #163 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #163 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #163 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #163 (line in Coconut source)
    def __eq__(self, other):  #163 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #163 (line in Coconut source)
    def __hash__(self):  #163 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #163 (line in Coconut source)
    if not TYPE_CHECKING:  #163 (line in Coconut source)
        right: Parsec  #163 (line in Coconut source)
        start: int  #163 (line in Coconut source)
        state: _St  #163 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #163 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #163 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #163 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #163 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #163 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (right, start, state,) = _coconut.data_field_getters(3)  #163 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #163 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('right', 'start', 'state'))  #163 (line in Coconut source)
class _OrElseK(_coconut_union__Frame, _coconut.typing.NamedTuple("_OrElseK", [("err", 'ParseError'), ("index", 'int'), ("state", '_St'), ("start", 'int')]), _coconut.union_variant):  #164 (line in Coconut source)
    __slots__ = ()  #164 (line in Coconut source)
    _coconut_is_data = True  #164 (line in Coconut source)
    __match_args__ = ('err', 'index', 'state', 'start')  #164 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #164 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #164 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #164 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #164 (line in Coconut source)
    def __eq__(self, other):  #164 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #164 (line in Coconut source)
    def __hash__(self):  #164 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #164 (line in Coconut source)
    if not TYPE_CHECKING:  #164 (line in Coconut source)
        err: ParseError  #164 (line in Coconut source)
        index: int  #164 (line in Coconut source)
        state: _St  #164 (line in Coconut source)
        start: int  #164 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #164 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #164 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #164 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #164 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #164 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (err, index, state, start,) = _coconut.data_field_getters(4)  #164 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #164 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('err', 'index', 'state', 'start'))  #164 (line in Coconut source)
class _ManyK(_coconut_union__Frame, _coconut.typing.NamedTuple("_ManyK", [("repeated", 'Parsec'), ("items", 'T.Any'), ("start", 'int'), ("state", '_St'), ("hints", '_Hints')]), _coconut.union_variant):  #165 (line in Coconut source)
    __slots__ = ()  #165 (line in Coconut source)
    _coconut_is_data = True  #165 (line in Coconut source)
    __match_args__ = ('repeated', 'items', 'start', 'state', 'hints')  #165 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #165 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #165 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #165 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #165 (line in Coconut source)
    def __eq__(self, other):  #165 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #165 (line in Coconut source)
    def __hash__(self):  #165 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #165 (line in Coconut source)
    if not TYPE_CHECKING:  #165 (line in Coconut source)
        repeated: Parsec  #165 (line in Coconut source)
        items: T.Any  #165 (line in Coconut source)
        start: int  #165 (line in Coconut source)
        state: _St  #165 (line in Coconut source)
        hints: _Hints  #165 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #165 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #165 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #165 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #165 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #165 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (repeated, items, start, state, hints,) = _coconut.data_field_getters(5)  #165 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #165 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('repeated', 'items', 'start', 'state', 'hints'))  #165 (line in Coconut source)
class _TryK(_coconut_union__Frame, _coconut.typing.NamedTuple("_TryK", [("start", 'int'), ("state", '_St')]), _coconut.union_variant):  #166 (line in Coconut source)
    __slots__ = ()  #166 (line in Coconut source)
    _coconut_is_data = True  #166 (line in Coconut source)
    __match_args__ = ('start', 'state')  #166 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #166 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #166 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #166 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #166 (line in Coconut source)
    def __eq__(self, other):  #166 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #166 (line in Coconut source)
    def __hash__(self):  #166 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #166 (line in Coconut source)
    if not TYPE_CHECKING:  #166 (line in Coconut source)
        start: int  #166 (line in Coconut source)
        state: _St  #166 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #166 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #166 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #166 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #166 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #166 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (start, state,) = _coconut.data_field_getters(2)  #166 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #166 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('start', 'state'))  #166 (line in Coconut source)
class _LabelK(_coconut_union__Frame, _coconut.typing.NamedTuple("_LabelK", [("name", 'str')]), _coconut.union_variant):  #167 (line in Coconut source)
    __slots__ = ()  #167 (line in Coconut source)
    _coconut_is_data = True  #167 (line in Coconut source)
    __match_args__ = ('name',)  #167 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #167 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #167 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #167 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #167 (line in Coconut source)
    def __eq__(self, other):  #167 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #167 (line in Coconut source)
    def __hash__(self):  #167 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #167 (line in Coconut source)
    if not TYPE_CHECKING:  #167 (line in Coconut source)
        name: str  #167 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #167 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #167 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #167 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #167 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #167 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (name,) = _coconut.data_field_getters(1)  #167 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #167 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('name',))  #167 (line in Coconut source)
class _LookAheadK(_coconut_union__Frame, _coconut.typing.NamedTuple("_LookAheadK", [("start", 'int'), ("state", '_St')]), _coconut.union_variant):  #168 (line in Coconut source)
    __slots__ = ()  #168 (line in Coconut source)
    _coconut_is_data = True  #168 (line in Coconut source)
    __match_args__ = ('start', 'state')  #168 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #168 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #168 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #168 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #168 (line in Coconut source)
    def __eq__(self, other):  #168 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #168 (line in Coconut source)
    def __hash__(self):  #168 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #168 (line in Coconut source)
    if not TYPE_CHECKING:  #168 (line in Coconut source)
        start: int  #168 (line in Coconut source)
        state: _St  #168 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #168 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #168 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #168 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #168 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #168 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (start, state,) = _coconut.data_field_getters(2)  #168 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #168 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('start', 'state'))  #168 (line in Coconut source)
class _NotFollowedByK(_coconut_union__Frame, _coconut.typing.NamedTuple("_NotFollowedByK", [("start", 'int'), ("state", '_St')]), _coconut.union_variant):  #169 (line in Coconut source)
    __slots__ = ()  #169 (line in Coconut source)
    _coconut_is_data = True  #169 (line in Coconut source)
    __match_args__ = ('start', 'state')  #169 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #169 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #169 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #169 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #169 (line in Coconut source)
    def __eq__(self, other):  #169 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #169 (line in Coconut source)
    def __hash__(self):  #169 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #169 (line in Coconut source)
    if not TYPE_CHECKING:  #169 (line in Coconut source)
        start: int  #169 (line in Coconut source)
        state: _St  #169 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #169 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #169 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #169 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #169 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #169 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (start, state,) = _coconut.data_field_getters(2)  #169 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #169 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('start', 'state'))  #169 (line in Coconut source)
class _RecoverK(_coconut_union__Frame, _coconut.typing.NamedTuple("_RecoverK", [("handler", '_coconut.typing.Callable[[ParseError], T.Any]')]), _coconut.union_variant):  #170 (line in Coconut source)
    __slots__ = ()  #170 (line in Coconut source)
    _coconut_is_data = True  #170 (line in Coconut source)
    __match_args__ = ('handler',)  #170 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #170 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #170 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #170 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #170 (line in Coconut source)
    def __eq__(self, other):  #170 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #170 (line in Coconut source)
    def __hash__(self):  #170 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #170 (line in Coconut source)
    if not TYPE_CHECKING:  #170 (line in Coconut source)
        handler: _coconut.typing.Callable[[ParseError], T.Any]  #170 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #170 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #170 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #170 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #170 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #170 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (handler,) = _coconut.data_field_getters(1)  #170 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #170 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('handler',))  #170 (line in Coconut source)
class _RecoveringK(_coconut_union__Frame, _coconut.typing.NamedTuple("_RecoveringK", [("failed", '_Failed')]), _coconut.union_variant):  #171 (line in Coconut source)
    __slots__ = ()  #171 (line in Coconut source)
    _coconut_is_data = True  #171 (line in Coconut source)
    __match_args__ = ('failed',)  #171 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #171 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #171 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #171 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #171 (line in Coconut source)
    def __eq__(self, other):  #171 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #171 (line in Coconut source)
    def __hash__(self):  #171 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #171 (line in Coconut source)
    if not TYPE_CHECKING:  #171 (line in Coconut source)
        failed: _Failed  #171 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #171 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #171 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #171 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #171 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #171 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (failed,) = _coconut.data_field_getters(1)  #171 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #171 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('failed',))  #171 (line in Coconut source)
class _ObserveK(_coconut_union__Frame, _coconut.collections.namedtuple("_ObserveK", ()), _coconut.union_variant):  #172 (line in Coconut source)
    __slots__ = ()  #172 (line in Coconut source)
    _coconut_is_data = True  #172 (line in Coconut source)
    __match_args__ = ()  #172 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #172 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #172 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #172 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #172 (line in Coconut source)
    def __eq__(self, other):  #172 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #172 (line in Coconut source)
    def __hash__(self):  #172 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #172 (line in Coconut source)
    if not TYPE_CHECKING:  #172 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #172 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #172 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #172 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #172 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #172 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #172 (line in Coconut source)

class _WatchK(_coconut_union__Frame, _coconut.typing.NamedTuple("_WatchK", [("report", 'T.Any'), ("start", 'int'), ("state", '_St')]), _coconut.union_variant):  #173 (line in Coconut source)
    __slots__ = ()  #173 (line in Coconut source)
    _coconut_is_data = True  #173 (line in Coconut source)
    __match_args__ = ('report', 'start', 'state')  #173 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #173 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #173 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #173 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #173 (line in Coconut source)
    def __eq__(self, other):  #173 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #173 (line in Coconut source)
    def __hash__(self):  #173 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #173 (line in Coconut source)
    if not TYPE_CHECKING:  #173 (line in Coconut source)
        report: T.Any  #173 (line in Coconut source)
        start: int  #173 (line in Coconut source)
        state: _St  #173 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #173 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #173 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #173 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #173 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #173 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (report, start, state,) = _coconut.data_field_getters(3)  #173 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #173 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('report', 'start', 'state'))  #173 (line in Coconut source)


if TYPE_CHECKING:  #160 (line in Coconut source)
    _Frame = _BindK | _ThenK | _AltK | _OrElseK | _ManyK | _TryK | _LabelK | _LookAheadK | _NotFollowedByK | _RecoverK | _RecoveringK | _ObserveK | _WatchK  #160 (line in Coconut source)
else:  #160 (line in Coconut source)
    _coconut_union__Frame.__union_variants__ = (_BindK, _ThenK, _AltK, _OrElseK, _ManyK, _TryK, _LabelK, _LookAheadK, _NotFollowedByK, _RecoverK, _RecoveringK, _ObserveK, _WatchK)  #160 (line in Coconut source)
    _coconut_union__Frame.__union__ = _coconut_union__Frame  #160 (line in Coconut source)
    _Frame = _coconut_union__Frame  #160 (line in Coconut source)

if TYPE_CHECKING:  #176 (line in Coconut source)
    _Stack: _coconut.typing.TypeAlias = 'T.Tuple[T.Any, ...]'  #176 (line in Coconut source)
else:  #176 (line in Coconut source)
    _Stack = _coconut_type_alias('_Stack', 'T.Tuple[T.Any, ...]', _coconut.globals())  #176 (line in Coconut source)



@_coconut_tco  #179 (line in Coconut source)
def _parse(node: Parsec, idx: int, st: _St, stack: _Stack) -> _Reply:  #179 (line in Coconut source)
    while True:  #179 (line in Coconut source)
        _coconut_case_match_to_0 = node  #180 (line in Coconut source)
        _coconut_case_match_check_0 = False  # type: _coconut.bool  #181 (line in Coconut source)
        if TYPE_CHECKING:  #181 (line in Coconut source)
            _coconut_case_match_to_0_orig = _coconut_case_match_to_0  #181 (line in Coconut source)
            _coconut_match_set_name_run = _coconut_sentinel  #181 (line in Coconut source)
            run = _coconut_sentinel  #181 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_0, _Prim):  #181 (line in Coconut source)
            _coconut_match_temp_0 = _coconut_match_data_fields(_coconut_case_match_to_0, _Prim, '_Prim', 1)  #181 (line in Coconut source)
            if _coconut_match_temp_0 is not None:  #181 (line in Coconut source)
                _coconut_match_set_name_run = _coconut_match_temp_0[0]  #181 (line in Coconut source)
                _coconut_case_match_check_0 = True  #181 (line in Coconut source)
        if _coconut_case_match_check_0:  #181 (line in Coconut source)
            run = _coconut_match_set_name_run  #181 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #181 (line in Coconut source)
            return _coconut_tail_call_of(_reply)(run(st, idx), stack)  #182 (line in Coconut source)
        if _coconut_case_match_check_0 is False:  #183 (line in Coconut source)
            if TYPE_CHECKING:  #183 (line in Coconut source)
                _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #183 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  #183 (line in Coconut source)
                x = _coconut_sentinel  #183 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_0, _Pure):  #183 (line in Coconut source)
                _coconut_match_temp_1 = _coconut_match_data_fields(_coconut_case_match_to_0, _Pure, '_Pure', 1)  #183 (line in Coconut source)
                if _coconut_match_temp_1 is not None:  #183 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_1[0]  #183 (line in Coconut source)
                    _coconut_case_match_check_0 = True  #183 (line in Coconut source)
            if _coconut_case_match_check_0:  #183 (line in Coconut source)
                x = _coconut_match_set_name_x  #183 (line in Coconut source)
            if _coconut_case_match_check_0 is True:  #183 (line in Coconut source)
                return _coconut_tail_call_of(_reply)(_Ok(x, idx, st, _no_hints, False), stack)  #184 (line in Coconut source)
        if _coconut_case_match_check_0 is False:  #185 (line in Coconut source)
            if TYPE_CHECKING:  #185 (line in Coconut source)
                _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #185 (line in Coconut source)
                _coconut_match_set_name_thunk = _coconut_sentinel  #185 (line in Coconut source)
                thunk = _coconut_sentinel  #185 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_0, _Lazy):  #185 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_data_fields(_coconut_case_match_to_0, _Lazy, '_Lazy', 1)  #185 (line in Coconut source)
                if _coconut_match_temp_2 is not None:  #185 (line in Coconut source)
                    _coconut_match_set_name_thunk = _coconut_match_temp_2[0]  #185 (line in Coconut source)
                    _coconut_case_match_check_0 = True  #185 (line in Coconut source)
            if _coconut_case_match_check_0:  #185 (line in Coconut source)
                thunk = _coconut_match_set_name_thunk  #185 (line in Coconut source)
            if _coconut_case_match_check_0 is True:  #185 (line in Coconut source)
                try:  #186 (line in Coconut source)
                    _coconut_tre_check_0 = _parse is _coconut_recursive_func_0  #186 (line in Coconut source)
                except _coconut.NameError:  #186 (line in Coconut source)
                    _coconut_tre_check_0 = False  #186 (line in Coconut source)
                if _coconut_tre_check_0:  #186 (line in Coconut source)
                    (node, idx, st, stack,) = (asParsec(thunk()), idx, st, stack,)  #186 (line in Coconut source)
                    continue  #186 (line in Coconut source)
                else:  #186 (line in Coconut source)
                    return _coconut_tail_call_of(_parse)(asParsec(thunk()), idx, st, stack)  #186 (line in Coconut source)

        if _coconut_case_match_check_0 is False:  #187 (line in Coconut source)
            if TYPE_CHECKING:  #187 (line in Coconut source)
                _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #187 (line in Coconut source)
                _coconut_match_set_name_p = _coconut_sentinel  #187 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_sentinel  #187 (line in Coconut source)
                p = _coconut_sentinel  #187 (line in Coconut source)
                func = _coconut_sentinel  #187 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_0, _Bind):  #187 (line in Coconut source)
                _coconut_match_temp_3 = _coconut_match_data_fields(_coconut_case_match_to_0, _Bind, '_Bind', 2)  #187 (line in Coconut source)
                if _coconut_match_temp_3 is not None:  #187 (line in Coconut source)
                    _coconut_match_set_name_p = _coconut_match_temp_3[0]  #187 (line in Coconut source)
                    _coconut_match_set_name_func = _coconut_match_temp_3[1]  #187 (line in Coconut source)
                    _coconut_case_match_check_0 = True  #187 (line in Coconut source)
            if _coconut_case_match_check_0:  #187 (line in Coconut source)
                p = _coconut_match_set_name_p  #187 (line in Coconut source)
                func = _coconut_match_set_name_func  #187 (line in Coconut source)
            if _coconut_case_match_check_0 is True:  #187 (line in Coconut source)
                try:  #188 (line in Coconut source)
                    _coconut_tre_check_0 = _parse is _coconut_recursive_func_0  #188 (line in Coconut source)
                except _coconut.NameError:  #188 (line in Coconut source)
                    _coconut_tre_check_0 = False  #188 (line in Coconut source)
                if _coconut_tre_check_0:  #188 (line in Coconut source)
                    (node, idx, st, stack,) = (p, idx, st, (_BindK(func), stack),)  #188 (line in Coconut source)
                    continue  #188 (line in Coconut source)
                else:  #188 (line in Coconut source)
                    return _coconut_tail_call_of(_parse)(p, idx, st, (_BindK(func), stack))  #188 (line in Coconut source)

        if _coconut_case_match_check_0 is False:  #189 (line in Coconut source)
            if TYPE_CHECKING:  #189 (line in Coconut source)
                _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #189 (line in Coconut source)
                _coconut_match_set_name_left = _coconut_sentinel  #189 (line in Coconut source)
                _coconut_match_set_name_right = _coconut_sentinel  #189 (line in Coconut source)
                left = _coconut_sentinel  #189 (line in Coconut source)
                right = _coconut_sentinel  #189 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_0, _Alt):  #189 (line in Coconut source)
                _coconut_match_temp_4 = _coconut_match_data_fields(_coconut_case_match_to_0, _Alt, '_Alt', 2)  #189 (line in Coconut source)
                if _coconut_match_temp_4 is not None:  #189 (line in Coconut source)
                    _coconut_match_set_name_left = _coconut_match_temp_4[0]  #189 (line in Coconut source)
                    _coconut_match_set_name_right = _coconut_match_temp_4[1]  #189 (line in Coconut source)
                    _coconut_case_match_check_0 = True  #189 (line in Coconut source)
            if _coconut_case_match_check_0:  #189 (line in Coconut source)
                left = _coconut_match_set_name_left  #189 (line in Coconut source)
                right = _coconut_match_set_name_right  #189 (line in Coconut source)
            if _coconut_case_match_check_0 is True:  #189 (line in Coconut source)
                try:  #190 (line in Coconut source)
                    _coconut_tre_check_0 = _parse is _coconut_recursive_func_0  #190 (line in Coconut source)
                except _coconut.NameError:  #190 (line in Coconut source)
                    _coconut_tre_check_0 = False  #190 (line in Coconut source)
                if _coconut_tre_check_0:  #190 (line in Coconut source)
                    (node, idx, st, stack,) = (left, idx, st, (_AltK(right, idx, st), stack),)  #190 (line in Coconut source)
                    continue  #190 (line in Coconut source)
                else:  #190 (line in Coconut source)
                    return _coconut_tail_call_of(_parse)(left, idx, st, (_AltK(right, idx, st), stack))  #190 (line in Coconut source)

        if _coconut_case_match_check_0 is False:  #191 (line in Coconut source)
            if TYPE_CHECKING:  #191 (line in Coconut source)
                _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #191 (line in Coconut source)
                _coconut_match_set_name_repeated = _coconut_sentinel  #191 (line in Coconut source)
                repeated = _coconut_sentinel  #191 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_0, _Many):  #191 (line in Coconut source)
                _coconut_match_temp_5 = _coconut_match_data_fields(_coconut_case_match_to_0, _Many, '_Many', 1)  #191 (line in Coconut source)
                if _coconut_match_temp_5 is not None:  #191 (line in Coconut source)
                    _coconut_match_set_name_repeated = _coconut_match_temp_5[0]  #191 (line in Coconut source)
                    _coconut_case_match_check_0 = True  #191 (line in Coconut source)
            if _coconut_case_match_check_0:  #191 (line in Coconut source)
                repeated = _coconut_match_set_name_repeated  #191 (line in Coconut source)
            if _coconut_case_match_check_0 is True:  #191 (line in Coconut source)
                try:  #192 (line in Coconut source)
                    _coconut_tre_check_0 = _parse is _coconut_recursive_func_0  #192 (line in Coconut source)
                except _coconut.NameError:  #192 (line in Coconut source)
                    _coconut_tre_check_0 = False  #192 (line in Coconut source)
                if _coconut_tre_check_0:  #192 (line in Coconut source)
                    (node, idx, st, stack,) = (repeated, idx, st, (_ManyK(repeated, (), idx, st, _no_hints), stack),)  #192 (line in Coconut source)
                    continue  #192 (line in Coconut source)
                else:  #192 (line in Coconut source)
                    return _coconut_tail_call_of(_parse)(repeated, idx, st, (_ManyK(repeated, (), idx, st, _no_hints), stack))  #192 (line in Coconut source)

        if _coconut_case_match_check_0 is False:  #193 (line in Coconut source)
            if TYPE_CHECKING:  #193 (line in Coconut source)
                _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #193 (line in Coconut source)
                _coconut_match_set_name_inner = _coconut_sentinel  #193 (line in Coconut source)
                inner = _coconut_sentinel  #193 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_0, _Try):  #193 (line in Coconut source)
                _coconut_match_temp_6 = _coconut_match_data_fields(_coconut_case_match_to_0, _Try, '_Try', 1)  #193 (line in Coconut source)
                if _coconut_match_temp_6 is not None:  #193 (line in Coconut source)
                    _coconut_match_set_name_inner = _coconut_match_temp_6[0]  #193 (line in Coconut source)
                    _coconut_case_match_check_0 = True  #193 (line in Coconut source)
            if _coconut_case_match_check_0:  #193 (line in Coconut source)
                inner = _coconut_match_set_name_inner  #193 (line in Coconut source)
            if _coconut_case_match_check_0 is True:  #193 (line in Coconut source)
                try:  #194 (line in Coconut source)
                    _coconut_tre_check_0 = _parse is _coconut_recursive_func_0  #194 (line in Coconut source)
                except _coconut.NameError:  #194 (line in Coconut source)
                    _coconut_tre_check_0 = False  #194 (line in Coconut source)
                if _coconut_tre_check_0:  #194 (line in Coconut source)
                    (node, idx, st, stack,) = (inner, idx, st, (_TryK(idx, st), stack),)  #194 (line in Coconut source)
                    continue  #194 (line in Coconut source)
                else:  #194 (line in Coconut source)
                    return _coconut_tail_call_of(_parse)(inner, idx, st, (_TryK(idx, st), stack))  #194 (line in Coconut source)

        if _coconut_case_match_check_0 is False:  #195 (line in Coconut source)
            if TYPE_CHECKING:  #195 (line in Coconut source)
                _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #195 (line in Coconut source)
                _coconut_match_set_name_labelled = _coconut_sentinel  #195 (line in Coconut source)
                _coconut_match_set_name_name = _coconut_sentinel  #195 (line in Coconut source)
                labelled = _coconut_sentinel  #195 (line in Coconut source)
                name = _coconut_sentinel  #195 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_0, _Label):  #195 (line in Coconut source)
                _coconut_match_temp_7 = _coconut_match_data_fields(_coconut_case_match_to_0, _Label, '_Label', 2)  #195 (line in Coconut source)
                if _coconut_match_temp_7 is not None:  #195 (line in Coconut source)
                    _coconut_match_set_name_labelled = _coconut_match_temp_7[0]  #195 (line in Coconut source)
                    _coconut_match_set_name_name = _coconut_match_temp_7[1]  #195 (line in Coconut source)
                    _coconut_case_match_check_0 = True  #195 (line in Coconut source)
            if _coconut_case_match_check_0:  #195 (line in Coconut source)
                labelled = _coconut_match_set_name_labelled  #195 (line in Coconut source)
                name = _coconut_match_set_name_name  #195 (line in Coconut source)
            if _coconut_case_match_check_0 is True:  #195 (line in Coconut source)
                try:  #196 (line in Coconut source)
                    _coconut_tre_check_0 = _parse is _coconut_recursive_func_0  #196 (line in Coconut source)
                except _coconut.NameError:  #196 (line in Coconut source)
                    _coconut_tre_check_0 = False  #196 (line in Coconut source)
                if _coconut_tre_check_0:  #196 (line in Coconut source)
                    (node, idx, st, stack,) = (labelled, idx, st, (_LabelK(name), stack),)  #196 (line in Coconut source)
                    continue  #196 (line in Coconut source)
                else:  #196 (line in Coconut source)
                    return _coconut_tail_call_of(_parse)(labelled, idx, st, (_LabelK(name), stack))  #196 (line in Coconut source)

        if _coconut_case_match_check_0 is False:  #197 (line in Coconut source)
            if TYPE_CHECKING:  #197 (line in Coconut source)
                _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #197 (line in Coconut source)
                _coconut_match_set_name_ahead = _coconut_sentinel  #197 (line in Coconut source)
                ahead = _coconut_sentinel  #197 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_0, _LookAhead):  #197 (line in Coconut source)
                _coconut_match_temp_8 = _coconut_match_data_fields(_coconut_case_match_to_0, _LookAhead, '_LookAhead', 1)  #197 (line in Coconut source)
                if _coconut_match_temp_8 is not None:  #197 (line in Coconut source)
                    _coconut_match_set_name_ahead = _coconut_match_temp_8[0]  #197 (line in Coconut source)
                    _coconut_case_match_check_0 = True  #197 (line in Coconut source)
            if _coconut_case_match_check_0:  #197 (line in Coconut source)
                ahead = _coconut_match_set_name_ahead  #197 (line in Coconut source)
            if _coconut_case_match_check_0 is True:  #197 (line in Coconut source)
                try:  #198 (line in Coconut source)
                    _coconut_tre_check_0 = _parse is _coconut_recursive_func_0  #198 (line in Coconut source)
                except _coconut.NameError:  #198 (line in Coconut source)
                    _coconut_tre_check_0 = False  #198 (line in Coconut source)
                if _coconut_tre_check_0:  #198 (line in Coconut source)
                    (node, idx, st, stack,) = (ahead, idx, st, (_LookAheadK(idx, st), stack),)  #198 (line in Coconut source)
                    continue  #198 (line in Coconut source)
                else:  #198 (line in Coconut source)
                    return _coconut_tail_call_of(_parse)(ahead, idx, st, (_LookAheadK(idx, st), stack))  #198 (line in Coconut source)

        if _coconut_case_match_check_0 is False:  #199 (line in Coconut source)
            if TYPE_CHECKING:  #199 (line in Coconut source)
                _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #199 (line in Coconut source)
                _coconut_match_set_name_unwanted = _coconut_sentinel  #199 (line in Coconut source)
                unwanted = _coconut_sentinel  #199 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_0, _NotFollowedBy):  #199 (line in Coconut source)
                _coconut_match_temp_9 = _coconut_match_data_fields(_coconut_case_match_to_0, _NotFollowedBy, '_NotFollowedBy', 1)  #199 (line in Coconut source)
                if _coconut_match_temp_9 is not None:  #199 (line in Coconut source)
                    _coconut_match_set_name_unwanted = _coconut_match_temp_9[0]  #199 (line in Coconut source)
                    _coconut_case_match_check_0 = True  #199 (line in Coconut source)
            if _coconut_case_match_check_0:  #199 (line in Coconut source)
                unwanted = _coconut_match_set_name_unwanted  #199 (line in Coconut source)
            if _coconut_case_match_check_0 is True:  #199 (line in Coconut source)
                try:  #200 (line in Coconut source)
                    _coconut_tre_check_0 = _parse is _coconut_recursive_func_0  #200 (line in Coconut source)
                except _coconut.NameError:  #200 (line in Coconut source)
                    _coconut_tre_check_0 = False  #200 (line in Coconut source)
                if _coconut_tre_check_0:  #200 (line in Coconut source)
                    (node, idx, st, stack,) = (unwanted, idx, st, (_NotFollowedByK(idx, st), stack),)  #200 (line in Coconut source)
                    continue  #200 (line in Coconut source)
                else:  #200 (line in Coconut source)
                    return _coconut_tail_call_of(_parse)(unwanted, idx, st, (_NotFollowedByK(idx, st), stack))  #200 (line in Coconut source)

        if _coconut_case_match_check_0 is False:  #201 (line in Coconut source)
            if TYPE_CHECKING:  #201 (line in Coconut source)
                _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #201 (line in Coconut source)
                _coconut_match_set_name_risky = _coconut_sentinel  #201 (line in Coconut source)
                _coconut_match_set_name_handler = _coconut_sentinel  #201 (line in Coconut source)
                risky = _coconut_sentinel  #201 (line in Coconut source)
                handler = _coconut_sentinel  #201 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_0, _Recover):  #201 (line in Coconut source)
                _coconut_match_temp_10 = _coconut_match_data_fields(_coconut_case_match_to_0, _Recover, '_Recover', 2)  #201 (line in Coconut source)
                if _coconut_match_temp_10 is not None:  #201 (line in Coconut source)
                    _coconut_match_set_name_risky = _coconut_match_temp_10[0]  #201 (line in Coconut source)
                    _coconut_match_set_name_handler = _coconut_match_temp_10[1]  #201 (line in Coconut source)
                    _coconut_case_match_check_0 = True  #201 (line in Coconut source)
            if _coconut_case_match_check_0:  #201 (line in Coconut source)
                risky = _coconut_match_set_name_risky  #201 (line in Coconut source)
                handler = _coconut_match_set_name_handler  #201 (line in Coconut source)
            if _coconut_case_match_check_0 is True:  #201 (line in Coconut source)
                try:  #202 (line in Coconut source)
                    _coconut_tre_check_0 = _parse is _coconut_recursive_func_0  #202 (line in Coconut source)
                except _coconut.NameError:  #202 (line in Coconut source)
                    _coconut_tre_check_0 = False  #202 (line in Coconut source)
                if _coconut_tre_check_0:  #202 (line in Coconut source)
                    (node, idx, st, stack,) = (risky, idx, st, (_RecoverK(handler), stack),)  #202 (line in Coconut source)
                    continue  #202 (line in Coconut source)
                else:  #202 (line in Coconut source)
                    return _coconut_tail_call_of(_parse)(risky, idx, st, (_RecoverK(handler), stack))  #202 (line in Coconut source)

        if _coconut_case_match_check_0 is False:  #203 (line in Coconut source)
            if TYPE_CHECKING:  #203 (line in Coconut source)
                _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #203 (line in Coconut source)
                _coconut_match_set_name_observed = _coconut_sentinel  #203 (line in Coconut source)
                observed = _coconut_sentinel  #203 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_0, _Observe):  #203 (line in Coconut source)
                _coconut_match_temp_11 = _coconut_match_data_fields(_coconut_case_match_to_0, _Observe, '_Observe', 1)  #203 (line in Coconut source)
                if _coconut_match_temp_11 is not None:  #203 (line in Coconut source)
                    _coconut_match_set_name_observed = _coconut_match_temp_11[0]  #203 (line in Coconut source)
                    _coconut_case_match_check_0 = True  #203 (line in Coconut source)
            if _coconut_case_match_check_0:  #203 (line in Coconut source)
                observed = _coconut_match_set_name_observed  #203 (line in Coconut source)
            if _coconut_case_match_check_0 is True:  #203 (line in Coconut source)
                try:  #204 (line in Coconut source)
                    _coconut_tre_check_0 = _parse is _coconut_recursive_func_0  #204 (line in Coconut source)
                except _coconut.NameError:  #204 (line in Coconut source)
                    _coconut_tre_check_0 = False  #204 (line in Coconut source)
                if _coconut_tre_check_0:  #204 (line in Coconut source)
                    (node, idx, st, stack,) = (observed, idx, st, (_ObserveK(), stack),)  #204 (line in Coconut source)
                    continue  #204 (line in Coconut source)
                else:  #204 (line in Coconut source)
                    return _coconut_tail_call_of(_parse)(observed, idx, st, (_ObserveK(), stack))  #204 (line in Coconut source)

        if _coconut_case_match_check_0 is False:  #205 (line in Coconut source)
            if TYPE_CHECKING:  #205 (line in Coconut source)
                _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #205 (line in Coconut source)
                _coconut_match_set_name_watched = _coconut_sentinel  #205 (line in Coconut source)
                _coconut_match_set_name_report = _coconut_sentinel  #205 (line in Coconut source)
                watched = _coconut_sentinel  #205 (line in Coconut source)
                report = _coconut_sentinel  #205 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_0, _Watch):  #205 (line in Coconut source)
                _coconut_match_temp_12 = _coconut_match_data_fields(_coconut_case_match_to_0, _Watch, '_Watch', 2)  #205 (line in Coconut source)
                if _coconut_match_temp_12 is not None:  #205 (line in Coconut source)
                    _coconut_match_set_name_watched = _coconut_match_temp_12[0]  #205 (line in Coconut source)
                    _coconut_match_set_name_report = _coconut_match_temp_12[1]  #205 (line in Coconut source)
                    _coconut_case_match_check_0 = True  #205 (line in Coconut source)
            if _coconut_case_match_check_0:  #205 (line in Coconut source)
                watched = _coconut_match_set_name_watched  #205 (line in Coconut source)
                report = _coconut_match_set_name_report  #205 (line in Coconut source)
            if _coconut_case_match_check_0 is True:  #205 (line in Coconut source)
                try:  #206 (line in Coconut source)
                    _coconut_tre_check_0 = _parse is _coconut_recursive_func_0  #206 (line in Coconut source)
                except _coconut.NameError:  #206 (line in Coconut source)
                    _coconut_tre_check_0 = False  #206 (line in Coconut source)
                if _coconut_tre_check_0:  #206 (line in Coconut source)
                    (node, idx, st, stack,) = (watched, idx, st, (_WatchK(report, idx, st), stack),)  #206 (line in Coconut source)
                    continue  #206 (line in Coconut source)
                else:  #206 (line in Coconut source)
                    return _coconut_tail_call_of(_parse)(watched, idx, st, (_WatchK(report, idx, st), stack))  #206 (line in Coconut source)



        if _coconut_case_match_check_0 is False:  #180 (line in Coconut source)
            if TYPE_CHECKING:  #180 (line in Coconut source)
                _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #180 (line in Coconut source)
                if _coconut.isinstance(_coconut_case_match_to_0, _Prim) or _coconut.isinstance(_coconut_case_match_to_0, _Pure) or _coconut.isinstance(_coconut_case_match_to_0, _Lazy) or _coconut.isinstance(_coconut_case_match_to_0, _Bind) or _coconut.isinstance(_coconut_case_match_to_0, _Alt) or _coconut.isinstance(_coconut_case_match_to_0, _Many) or _coconut.isinstance(_coconut_case_match_to_0, _Try) or _coconut.isinstance(_coconut_case_match_to_0, _Label) or _coconut.isinstance(_coconut_case_match_to_0, _LookAhead) or _coconut.isinstance(_coconut_case_match_to_0, _NotFollowedBy) or _coconut.isinstance(_coconut_case_match_to_0, _Recover) or _coconut.isinstance(_coconut_case_match_to_0, _Observe) or _coconut.isinstance(_coconut_case_match_to_0, _Watch):  #180 (line in Coconut source)
                    _coconut.match_already_handled()  #180 (line in Coconut source)
                else:  #180 (line in Coconut source)
                    _coconut.match_must_be_total(_coconut_case_match_to_0)  #180 (line in Coconut source)
                    _coconut.match_unhandled(_coconut_case_match_to_0)  #180 (line in Coconut source)
        return None  #179 (line in Coconut source)
_coconut_recursive_func_0 = _parse  #179 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_parse)  #179 (line in Coconut source)


@_coconut_tco  #209 (line in Coconut source)
def _reply(reply: _Reply, stack: _Stack) -> _Reply:  #209 (line in Coconut source)
    if not stack:  #210 (line in Coconut source)
        return reply  #211 (line in Coconut source)
    frame, above = stack  #212 (line in Coconut source)
    if (isinstance)(reply, _Ok):  #213 (line in Coconut source)
        return _coconut_tail_call_of(_on_ok)(frame, reply, above)  #214 (line in Coconut source)
    return _coconut_tail_call_of(_on_failed)(frame, T.cast(_Failed, reply), above)  #215 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_reply)  #209 (line in Coconut source)


@_coconut_tco  #218 (line in Coconut source)
def _on_ok(frame: _Frame, ok: _Ok, above: _Stack) -> _Reply:  #218 (line in Coconut source)
    _coconut_case_match_to_1 = frame  #219 (line in Coconut source)
    _coconut_case_match_check_1 = False  # type: _coconut.bool  #220 (line in Coconut source)
    if TYPE_CHECKING:  #220 (line in Coconut source)
        _coconut_case_match_to_1_orig = _coconut_case_match_to_1  #220 (line in Coconut source)
        _coconut_match_set_name_func = _coconut_sentinel  #220 (line in Coconut source)
        func = _coconut_sentinel  #220 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_1, _BindK):  #220 (line in Coconut source)
        _coconut_match_temp_13 = _coconut_case_match_to_1 if _coconut_type(_coconut_case_match_to_1) is _BindK and _coconut.len(_coconut_case_match_to_1) == 1 else _coconut_match_data_fields(_coconut_case_match_to_1, _BindK, '_BindK', 1)  #220 (line in Coconut source)
        if _coconut_match_temp_13 is not None:  #220 (line in Coconut source)
            _coconut_match_set_name_func = _coconut_match_temp_13[0]  #220 (line in Coconut source)
            _coconut_case_match_check_1 = True  #220 (line in Coconut source)
    if _coconut_case_match_check_1:  #220 (line in Coconut source)
        func = _coconut_match_set_name_func  #220 (line in Coconut source)
    if _coconut_case_match_check_1 is True:  #220 (line in Coconut source)
        return _coconut_tail_call_of(_parse)(asParsec(func(ok.value)), ok.index, ok.state, _then(ok.hints, ok.consumed, above))  #221 (line in Coconut source)
    if _coconut_case_match_check_1 is False:  #222 (line in Coconut source)
        if TYPE_CHECKING:  #222 (line in Coconut source)
            _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #222 (line in Coconut source)
            _coconut_match_set_name_hints = _coconut_sentinel  #222 (line in Coconut source)
            _coconut_match_set_name_consumed = _coconut_sentinel  #222 (line in Coconut source)
            hints = _coconut_sentinel  #222 (line in Coconut source)
            consumed = _coconut_sentinel  #222 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_1, _ThenK):  #222 (line in Coconut source)
            _coconut_match_temp_14 = _coconut_case_match_to_1 if _coconut_type(_coconut_case_match_to_1) is _ThenK and _coconut.len(_coconut_case_match_to_1) == 2 else _coconut_match_data_fields(_coconut_case_match_to_1, _ThenK, '_ThenK', 2)  #222 (line in Coconut source)
            if _coconut_match_temp_14 is not None:  #222 (line in Coconut source)
                _coconut_match_set_name_hints = _coconut_match_temp_14[0]  #222 (line in Coconut source)
                _coconut_match_set_name_consumed = _coconut_match_temp_14[1]  #222 (line in Coconut source)
                _coconut_case_match_check_1 = True  #222 (line in Coconut source)
        if _coconut_case_match_check_1:  #222 (line in Coconut source)
            hints = _coconut_match_set_name_hints  #222 (line in Coconut source)
            consumed = _coconut_match_set_name_consumed  #222 (line in Coconut source)
        if _coconut_case_match_check_1 and not (not ok.consumed):  #222 (line in Coconut source)
            _coconut_case_match_check_1 = False  #222 (line in Coconut source)
        if _coconut_case_match_check_1 is True:  #222 (line in Coconut source)
            if TYPE_CHECKING:  #222 (line in Coconut source)
                assert not ok.consumed  #222 (line in Coconut source)
            return _coconut_tail_call_of(_reply)(ok._replace(hints=hints | ok.hints, consumed=consumed), above)  #223 (line in Coconut source)
    if _coconut_case_match_check_1 is False:  #224 (line in Coconut source)
        if TYPE_CHECKING:  #224 (line in Coconut source)
            _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #224 (line in Coconut source)
            _coconut_match_set_name_err = _coconut_sentinel  #224 (line in Coconut source)
            err = _coconut_sentinel  #224 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_1, _OrElseK):  #224 (line in Coconut source)
            _coconut_match_temp_15 = _coconut_case_match_to_1 if _coconut_type(_coconut_case_match_to_1) is _OrElseK and _coconut.len(_coconut_case_match_to_1) == 4 else _coconut_match_data_fields(_coconut_case_match_to_1, _OrElseK, '_OrElseK', 4)  #224 (line in Coconut source)
            if _coconut_match_temp_15 is not None:  #224 (line in Coconut source)
                _coconut_match_set_name_err = _coconut_match_temp_15[0]  #224 (line in Coconut source)
                _coconut_case_match_check_1 = True  #224 (line in Coconut source)
        if _coconut_case_match_check_1:  #224 (line in Coconut source)
            err = _coconut_match_set_name_err  #224 (line in Coconut source)
        if _coconut_case_match_check_1 and not (not ok.consumed):  #224 (line in Coconut source)
            _coconut_case_match_check_1 = False  #224 (line in Coconut source)
        if _coconut_case_match_check_1 is True:  #224 (line in Coconut source)
            if TYPE_CHECKING:  #224 (line in Coconut source)
                assert not ok.consumed  #224 (line in Coconut source)
            return _coconut_tail_call_of(_reply)(ok._replace(hints=_to_hints(err, ok.index + ok.state.shift) | ok.hints), above)  #225 (line in Coconut source)
    if _coconut_case_match_check_1 is False:  #226 (line in Coconut source)
        if TYPE_CHECKING:  #226 (line in Coconut source)
            _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #226 (line in Coconut source)
            _coconut_match_set_name_repeated = _coconut_sentinel  #226 (line in Coconut source)
            _coconut_match_set_name_items = _coconut_sentinel  #226 (line in Coconut source)
            repeated = _coconut_sentinel  #226 (line in Coconut source)
            items = _coconut_sentinel  #226 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_1, _ManyK):  #226 (line in Coconut source)
            _coconut_match_temp_16 = _coconut_case_match_to_1 if _coconut_type(_coconut_case_match_to_1) is _ManyK and _coconut.len(_coconut_case_match_to_1) == 5 else _coconut_match_data_fields(_coconut_case_match_to_1, _ManyK, '_ManyK', 5)  #226 (line in Coconut source)
            if _coconut_match_temp_16 is not None:  #226 (line in Coconut source)
                _coconut_match_set_name_repeated = _coconut_match_temp_16[0]  #226 (line in Coconut source)
                _coconut_match_set_name_items = _coconut_match_temp_16[1]  #226 (line in Coconut source)
                _coconut_case_match_check_1 = True  #226 (line in Coconut source)
        if _coconut_case_match_check_1:  #226 (line in Coconut source)
            repeated = _coconut_match_set_name_repeated  #226 (line in Coconut source)
            items = _coconut_match_set_name_items  #226 (line in Coconut source)
        if _coconut_case_match_check_1 is True:  #226 (line in Coconut source)
            if not ok.consumed:  #227 (line in Coconut source)
                raise ValueError("Text.Megaparsec: many is applied to a parser that succeeds without consuming input")  #228 (line in Coconut source)
            return _coconut_tail_call_of(_parse)(repeated, ok.index, ok.state, (_ManyK(repeated, (ok.value, items), ok.index, ok.state, ok.hints), above))  #229 (line in Coconut source)
    if _coconut_case_match_check_1 is False:  #235 (line in Coconut source)
        if TYPE_CHECKING:  #235 (line in Coconut source)
            _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #235 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_1, _LabelK):  #235 (line in Coconut source)
            _coconut_match_temp_17 = _coconut_case_match_to_1 if _coconut_type(_coconut_case_match_to_1) is _LabelK and _coconut.len(_coconut_case_match_to_1) == 1 else _coconut_match_data_fields(_coconut_case_match_to_1, _LabelK, '_LabelK', 1)  #235 (line in Coconut source)
            if (_coconut_match_temp_17 is not None) and (_coconut_match_temp_17[0] == ""):  #235 (line in Coconut source)
                _coconut_case_match_check_1 = True  #235 (line in Coconut source)
        if _coconut_case_match_check_1 and not (ok.hints):  #235 (line in Coconut source)
            _coconut_case_match_check_1 = False  #235 (line in Coconut source)
        if _coconut_case_match_check_1 is True:  #235 (line in Coconut source)
            if TYPE_CHECKING:  #235 (line in Coconut source)
                assert ok.hints  #235 (line in Coconut source)
            return _coconut_tail_call_of(_reply)(ok._replace(hints=_no_hints), above)  #236 (line in Coconut source)
    if _coconut_case_match_check_1 is False:  #237 (line in Coconut source)
        if TYPE_CHECKING:  #237 (line in Coconut source)
            _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #237 (line in Coconut source)
            _coconut_match_set_name_name = _coconut_sentinel  #237 (line in Coconut source)
            name = _coconut_sentinel  #237 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_1, _LabelK):  #237 (line in Coconut source)
            _coconut_match_temp_18 = _coconut_case_match_to_1 if _coconut_type(_coconut_case_match_to_1) is _LabelK and _coconut.len(_coconut_case_match_to_1) == 1 else _coconut_match_data_fields(_coconut_case_match_to_1, _LabelK, '_LabelK', 1)  #237 (line in Coconut source)
            if _coconut_match_temp_18 is not None:  #237 (line in Coconut source)
                _coconut_match_set_name_name = _coconut_match_temp_18[0]  #237 (line in Coconut source)
                _coconut_case_match_check_1 = True  #237 (line in Coconut source)
        if _coconut_case_match_check_1:  #237 (line in Coconut source)
            name = _coconut_match_set_name_name  #237 (line in Coconut source)
        if _coconut_case_match_check_1 and not (ok.hints and not ok.consumed):  #237 (line in Coconut source)
            _coconut_case_match_check_1 = False  #237 (line in Coconut source)
        if _coconut_case_match_check_1 is True:  #237 (line in Coconut source)
            if TYPE_CHECKING:  #237 (line in Coconut source)
                assert ok.hints and not ok.consumed  #237 (line in Coconut source)
            return _coconut_tail_call_of(_reply)(ok._replace(hints=_coconut.frozenset([Label(name)])), above)  #238 (line in Coconut source)
    if _coconut_case_match_check_1 is False:  #239 (line in Coconut source)
        if TYPE_CHECKING:  #239 (line in Coconut source)
            _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #239 (line in Coconut source)
            _coconut_match_set_name_start = _coconut_sentinel  #239 (line in Coconut source)
            _coconut_match_set_name_st = _coconut_sentinel  #239 (line in Coconut source)
            start = _coconut_sentinel  #239 (line in Coconut source)
            st = _coconut_sentinel  #239 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_1, _LookAheadK):  #239 (line in Coconut source)
            _coconut_match_temp_19 = _coconut_case_match_to_1 if _coconut_type(_coconut_case_match_to_1) is _LookAheadK and _coconut.len(_coconut_case_match_to_1) == 2 else _coconut_match_data_fields(_coconut_case_match_to_1, _LookAheadK, '_LookAheadK', 2)  #239 (line in Coconut source)
            if _coconut_match_temp_19 is not None:  #239 (line in Coconut source)
                _coconut_match_set_name_start = _coconut_match_temp_19[0]  #239 (line in Coconut source)
                _coconut_match_set_name_st = _coconut_match_temp_19[1]  #239 (line in Coconut source)
                _coconut_case_match_check_1 = True  #239 (line in Coconut source)
        if _coconut_case_match_check_1:  #239 (line in Coconut source)
            start = _coconut_match_set_name_start  #239 (line in Coconut source)
            st = _coconut_match_set_name_st  #239 (line in Coconut source)
        if _coconut_case_match_check_1 is True:  #239 (line in Coconut source)
            return _coconut_tail_call_of(_reply)(_Ok(ok.value, start, st, _no_hints, False), above)  #240 (line in Coconut source)
    if _coconut_case_match_check_1 is False:  #241 (line in Coconut source)
        if TYPE_CHECKING:  #241 (line in Coconut source)
            _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #241 (line in Coconut source)
            _coconut_match_set_name_start = _coconut_sentinel  #241 (line in Coconut source)
            _coconut_match_set_name_st = _coconut_sentinel  #241 (line in Coconut source)
            start = _coconut_sentinel  #241 (line in Coconut source)
            st = _coconut_sentinel  #241 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_1, _NotFollowedByK):  #241 (line in Coconut source)
            _coconut_match_temp_20 = _coconut_case_match_to_1 if _coconut_type(_coconut_case_match_to_1) is _NotFollowedByK and _coconut.len(_coconut_case_match_to_1) == 2 else _coconut_match_data_fields(_coconut_case_match_to_1, _NotFollowedByK, '_NotFollowedByK', 2)  #241 (line in Coconut source)
            if _coconut_match_temp_20 is not None:  #241 (line in Coconut source)
                _coconut_match_set_name_start = _coconut_match_temp_20[0]  #241 (line in Coconut source)
                _coconut_match_set_name_st = _coconut_match_temp_20[1]  #241 (line in Coconut source)
                _coconut_case_match_check_1 = True  #241 (line in Coconut source)
        if _coconut_case_match_check_1:  #241 (line in Coconut source)
            start = _coconut_match_set_name_start  #241 (line in Coconut source)
            st = _coconut_match_set_name_st  #241 (line in Coconut source)
        if _coconut_case_match_check_1 is True:  #241 (line in Coconut source)
            return _coconut_tail_call_of(_reply)(_failed(st, start, Just(_item_at(st, start)), _no_hints), above)  #242 (line in Coconut source)
    if _coconut_case_match_check_1 is False:  #243 (line in Coconut source)
        if TYPE_CHECKING:  #243 (line in Coconut source)
            _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #243 (line in Coconut source)
            _coconut_match_set_name_failed = _coconut_sentinel  #243 (line in Coconut source)
            failed = _coconut_sentinel  #243 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_1, _RecoveringK):  #243 (line in Coconut source)
            _coconut_match_temp_21 = _coconut_case_match_to_1 if _coconut_type(_coconut_case_match_to_1) is _RecoveringK and _coconut.len(_coconut_case_match_to_1) == 1 else _coconut_match_data_fields(_coconut_case_match_to_1, _RecoveringK, '_RecoveringK', 1)  #243 (line in Coconut source)
            if _coconut_match_temp_21 is not None:  #243 (line in Coconut source)
                _coconut_match_set_name_failed = _coconut_match_temp_21[0]  #243 (line in Coconut source)
                _coconut_case_match_check_1 = True  #243 (line in Coconut source)
        if _coconut_case_match_check_1:  #243 (line in Coconut source)
            failed = _coconut_match_set_name_failed  #243 (line in Coconut source)
        if _coconut_case_match_check_1 is True:  #243 (line in Coconut source)
            return _coconut_tail_call_of(_reply)(ok._replace(hints=(_no_hints if ok.consumed and failed.consumed else _to_hints(failed.err, ok.index + ok.state.shift))), above)  #244 (line in Coconut source)
    if _coconut_case_match_check_1 is False:  #253 (line in Coconut source)
        if TYPE_CHECKING:  #253 (line in Coconut source)
            _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #253 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_1, _ObserveK):  #253 (line in Coconut source)
            _coconut_match_temp_22 = _coconut_case_match_to_1 if _coconut_type(_coconut_case_match_to_1) is _ObserveK and _coconut.len(_coconut_case_match_to_1) == 0 else _coconut_match_data_fields(_coconut_case_match_to_1, _ObserveK, '_ObserveK', 0)  #253 (line in Coconut source)
            if _coconut_match_temp_22 is not None:  #253 (line in Coconut source)
                _coconut_case_match_check_1 = True  #253 (line in Coconut source)
        if _coconut_case_match_check_1 is True:  #253 (line in Coconut source)
            return _coconut_tail_call_of(_reply)(ok._replace(value=Right(ok.value)), above)  #254 (line in Coconut source)
    if _coconut_case_match_check_1 is False:  #255 (line in Coconut source)
        if TYPE_CHECKING:  #255 (line in Coconut source)
            _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #255 (line in Coconut source)
            _coconut_match_set_name_report = _coconut_sentinel  #255 (line in Coconut source)
            _coconut_match_set_name_start = _coconut_sentinel  #255 (line in Coconut source)
            _coconut_match_set_name_st = _coconut_sentinel  #255 (line in Coconut source)
            report = _coconut_sentinel  #255 (line in Coconut source)
            start = _coconut_sentinel  #255 (line in Coconut source)
            st = _coconut_sentinel  #255 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_1, _WatchK):  #255 (line in Coconut source)
            _coconut_match_temp_23 = _coconut_case_match_to_1 if _coconut_type(_coconut_case_match_to_1) is _WatchK and _coconut.len(_coconut_case_match_to_1) == 3 else _coconut_match_data_fields(_coconut_case_match_to_1, _WatchK, '_WatchK', 3)  #255 (line in Coconut source)
            if _coconut_match_temp_23 is not None:  #255 (line in Coconut source)
                _coconut_match_set_name_report = _coconut_match_temp_23[0]  #255 (line in Coconut source)
                _coconut_match_set_name_start = _coconut_match_temp_23[1]  #255 (line in Coconut source)
                _coconut_match_set_name_st = _coconut_match_temp_23[2]  #255 (line in Coconut source)
                _coconut_case_match_check_1 = True  #255 (line in Coconut source)
        if _coconut_case_match_check_1:  #255 (line in Coconut source)
            report = _coconut_match_set_name_report  #255 (line in Coconut source)
            start = _coconut_match_set_name_start  #255 (line in Coconut source)
            st = _coconut_match_set_name_st  #255 (line in Coconut source)
        if _coconut_case_match_check_1 is True:  #255 (line in Coconut source)
            report(st, start, ok)  #256 (line in Coconut source)
            return _coconut_tail_call_of(_reply)(ok, above)  #257 (line in Coconut source)
    if _coconut_case_match_check_1 is False:  #258 (line in Coconut source)
        pass  #259 (line in Coconut source)
# the other frames pass a successful reply through unchanged
    return _coconut_tail_call_of(_reply)(ok, above)  #261 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_on_ok)  #218 (line in Coconut source)


def _then(hints: _Hints, consumed: bool, stack: _Stack) -> _Stack:  #264 (line in Coconut source)
    """
    The stack for what comes after a parser with these hints. Consecutive
    frames are combined into one, so a long chain of binds takes constant space.
    """  #268 (line in Coconut source)
    _coconut_case_match_to_2 = stack  #269 (line in Coconut source)
    _coconut_case_match_check_2 = False  # type: _coconut.bool  #270 (line in Coconut source)
    if TYPE_CHECKING:  #270 (line in Coconut source)
        _coconut_match_set_name_above_hints = _coconut_sentinel  #270 (line in Coconut source)
        _coconut_match_set_name_above_consumed = _coconut_sentinel  #270 (line in Coconut source)
        _coconut_match_set_name_above = _coconut_sentinel  #270 (line in Coconut source)
        above_hints = _coconut_sentinel  #270 (line in Coconut source)
        above_consumed = _coconut_sentinel  #270 (line in Coconut source)
        above = _coconut_sentinel  #270 (line in Coconut source)
    if ((_coconut.isinstance(_coconut_case_match_to_2, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_2, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_2, _coconut.abc.Sequence))) and (_coconut.len(_coconut_case_match_to_2) == 2):  #270 (line in Coconut source)
        _coconut_match_temp_24 = _coconut_case_match_to_2[0]  #270 (line in Coconut source)
        _coconut_match_set_name_above = _coconut_case_match_to_2[1]  #270 (line in Coconut source)
        if _coconut.isinstance(_coconut_match_temp_24, _ThenK):  #270 (line in Coconut source)
            _coconut_match_temp_25 = _coconut_match_temp_24 if _coconut_type(_coconut_match_temp_24) is _ThenK and _coconut.len(_coconut_match_temp_24) == 2 else _coconut_match_data_fields(_coconut_match_temp_24, _ThenK, '_ThenK', 2)  #270 (line in Coconut source)
            if _coconut_match_temp_25 is not None:  #270 (line in Coconut source)
                _coconut_match_set_name_above_hints = _coconut_match_temp_25[0]  #270 (line in Coconut source)
                _coconut_match_set_name_above_consumed = _coconut_match_temp_25[1]  #270 (line in Coconut source)
                _coconut_case_match_check_2 = True  #270 (line in Coconut source)
    if _coconut_case_match_check_2:  #270 (line in Coconut source)
        above_hints = _coconut_match_set_name_above_hints  #270 (line in Coconut source)
        above_consumed = _coconut_match_set_name_above_consumed  #270 (line in Coconut source)
        above = _coconut_match_set_name_above  #270 (line in Coconut source)
    if _coconut_case_match_check_2 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_case_match_to_2, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_2, _coconut.list)) and _coconut.isinstance(_coconut_case_match_to_2, _coconut.str_like_types)):  #270 (line in Coconut source)
        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case (_ThenK(above_hints, above_consumed), above):\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #270 (line in Coconut source)
    if _coconut_case_match_check_2 is True:  #270 (line in Coconut source)
        return (_ThenK(hints if consumed else above_hints | hints, consumed or above_consumed), above)  #271 (line in Coconut source)
    if _coconut_case_match_check_2 is False:  #272 (line in Coconut source)
        return (_ThenK(hints, consumed), stack) if hints or consumed else stack  #273 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_then)  #264 (line in Coconut source)


@_coconut_tco  #276 (line in Coconut source)
def _on_failed(frame: _Frame, failed: _Failed, above: _Stack) -> _Reply:  #276 (line in Coconut source)
    _coconut_case_match_to_3 = frame  #277 (line in Coconut source)
    _coconut_case_match_check_3 = False  # type: _coconut.bool  #278 (line in Coconut source)
    if TYPE_CHECKING:  #278 (line in Coconut source)
        _coconut_case_match_to_3_orig = _coconut_case_match_to_3  #278 (line in Coconut source)
        _coconut_match_set_name_hints = _coconut_sentinel  #278 (line in Coconut source)
        _coconut_match_set_name_consumed = _coconut_sentinel  #278 (line in Coconut source)
        hints = _coconut_sentinel  #278 (line in Coconut source)
        consumed = _coconut_sentinel  #278 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_3, _ThenK):  #278 (line in Coconut source)
        _coconut_match_temp_26 = _coconut_case_match_to_3 if _coconut_type(_coconut_case_match_to_3) is _ThenK and _coconut.len(_coconut_case_match_to_3) == 2 else _coconut_match_data_fields(_coconut_case_match_to_3, _ThenK, '_ThenK', 2)  #278 (line in Coconut source)
        if _coconut_match_temp_26 is not None:  #278 (line in Coconut source)
            _coconut_match_set_name_hints = _coconut_match_temp_26[0]  #278 (line in Coconut source)
            _coconut_match_set_name_consumed = _coconut_match_temp_26[1]  #278 (line in Coconut source)
            _coconut_case_match_check_3 = True  #278 (line in Coconut source)
    if _coconut_case_match_check_3:  #278 (line in Coconut source)
        hints = _coconut_match_set_name_hints  #278 (line in Coconut source)
        consumed = _coconut_match_set_name_consumed  #278 (line in Coconut source)
    if _coconut_case_match_check_3 and not (not failed.consumed):  #278 (line in Coconut source)
        _coconut_case_match_check_3 = False  #278 (line in Coconut source)
    if _coconut_case_match_check_3 is True:  #278 (line in Coconut source)
        if TYPE_CHECKING:  #278 (line in Coconut source)
            assert not failed.consumed  #278 (line in Coconut source)
        return _coconut_tail_call_of(_reply)(failed._replace(err=_with_hints(hints, failed.err), consumed=consumed), above)  #279 (line in Coconut source)
    if _coconut_case_match_check_3 is False:  #280 (line in Coconut source)
        if TYPE_CHECKING:  #280 (line in Coconut source)
            _coconut_case_match_to_3 = _coconut_case_match_to_3_orig  #280 (line in Coconut source)
            _coconut_match_set_name_right = _coconut_sentinel  #280 (line in Coconut source)
            _coconut_match_set_name_start = _coconut_sentinel  #280 (line in Coconut source)
            _coconut_match_set_name_st = _coconut_sentinel  #280 (line in Coconut source)
            right = _coconut_sentinel  #280 (line in Coconut source)
            start = _coconut_sentinel  #280 (line in Coconut source)
            st = _coconut_sentinel  #280 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_3, _AltK):  #280 (line in Coconut source)
            _coconut_match_temp_27 = _coconut_case_match_to_3 if _coconut_type(_coconut_case_match_to_3) is _AltK and _coconut.len(_coconut_case_match_to_3) == 3 else _coconut_match_data_fields(_coconut_case_match_to_3, _AltK, '_AltK', 3)  #280 (line in Coconut source)
            if _coconut_match_temp_27 is not None:  #280 (line in Coconut source)
                _coconut_match_set_name_right = _coconut_match_temp_27[0]  #280 (line in Coconut source)
                _coconut_match_set_name_start = _coconut_match_temp_27[1]  #280 (line in Coconut source)
                _coconut_match_set_name_st = _coconut_match_temp_27[2]  #280 (line in Coconut source)
                _coconut_case_match_check_3 = True  #280 (line in Coconut source)
        if _coconut_case_match_check_3:  #280 (line in Coconut source)
            right = _coconut_match_set_name_right  #280 (line in Coconut source)
            start = _coconut_match_set_name_start  #280 (line in Coconut source)
            st = _coconut_match_set_name_st  #280 (line in Coconut source)
        if _coconut_case_match_check_3 and not (not failed.consumed):  #280 (line in Coconut source)
            _coconut_case_match_check_3 = False  #280 (line in Coconut source)
        if _coconut_case_match_check_3 is True:  #280 (line in Coconut source)
            if TYPE_CHECKING:  #280 (line in Coconut source)
                assert not failed.consumed  #280 (line in Coconut source)
            return _coconut_tail_call_of(_parse)(right, start, st, (_OrElseK(failed.err, failed.index, failed.state, start + st.shift), above))  #281 (line in Coconut source)
    if _coconut_case_match_check_3 is False:  #284 (line in Coconut source)
        if TYPE_CHECKING:  #284 (line in Coconut source)
            _coconut_case_match_to_3 = _coconut_case_match_to_3_orig  #284 (line in Coconut source)
            _coconut_match_set_name_err = _coconut_sentinel  #284 (line in Coconut source)
            _coconut_match_set_name_index = _coconut_sentinel  #284 (line in Coconut source)
            _coconut_match_set_name_st = _coconut_sentinel  #284 (line in Coconut source)
            _coconut_match_set_name_start = _coconut_sentinel  #284 (line in Coconut source)
            err = _coconut_sentinel  #284 (line in Coconut source)
            index = _coconut_sentinel  #284 (line in Coconut source)
            st = _coconut_sentinel  #284 (line in Coconut source)
            start = _coconut_sentinel  #284 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_3, _OrElseK):  #284 (line in Coconut source)
            _coconut_match_temp_28 = _coconut_case_match_to_3 if _coconut_type(_coconut_case_match_to_3) is _OrElseK and _coconut.len(_coconut_case_match_to_3) == 4 else _coconut_match_data_fields(_coconut_case_match_to_3, _OrElseK, '_OrElseK', 4)  #284 (line in Coconut source)
            if _coconut_match_temp_28 is not None:  #284 (line in Coconut source)
                _coconut_match_set_name_err = _coconut_match_temp_28[0]  #284 (line in Coconut source)
                _coconut_match_set_name_index = _coconut_match_temp_28[1]  #284 (line in Coconut source)
                _coconut_match_set_name_st = _coconut_match_temp_28[2]  #284 (line in Coconut source)
                _coconut_match_set_name_start = _coconut_match_temp_28[3]  #284 (line in Coconut source)
                _coconut_case_match_check_3 = True  #284 (line in Coconut source)
        if _coconut_case_match_check_3:  #284 (line in Coconut source)
            err = _coconut_match_set_name_err  #284 (line in Coconut source)
            index = _coconut_match_set_name_index  #284 (line in Coconut source)
            st = _coconut_match_set_name_st  #284 (line in Coconut source)
            start = _coconut_match_set_name_start  #284 (line in Coconut source)
        if _coconut_case_match_check_3 is True:  #284 (line in Coconut source)
            further = index + st.shift > failed.index + failed.state.shift  #285 (line in Coconut source)
            return _coconut_tail_call_of(_reply)(_Failed(mergeError(failed.err, err) if failed.consumed else _combine(start, err, failed.err), index if further else failed.index, st if further else failed.state, failed.consumed), above)  #286 (line in Coconut source)
    if _coconut_case_match_check_3 is False:  #295 (line in Coconut source)
        if TYPE_CHECKING:  #295 (line in Coconut source)
            _coconut_case_match_to_3 = _coconut_case_match_to_3_orig  #295 (line in Coconut source)
            _coconut_match_set_name_items = _coconut_sentinel  #295 (line in Coconut source)
            _coconut_match_set_name_start = _coconut_sentinel  #295 (line in Coconut source)
            _coconut_match_set_name_st = _coconut_sentinel  #295 (line in Coconut source)
            _coconut_match_set_name_hints = _coconut_sentinel  #295 (line in Coconut source)
            items = _coconut_sentinel  #295 (line in Coconut source)
            start = _coconut_sentinel  #295 (line in Coconut source)
            st = _coconut_sentinel  #295 (line in Coconut source)
            hints = _coconut_sentinel  #295 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_3, _ManyK):  #295 (line in Coconut source)
            _coconut_match_temp_29 = _coconut_case_match_to_3 if _coconut_type(_coconut_case_match_to_3) is _ManyK and _coconut.len(_coconut_case_match_to_3) == 5 else _coconut_match_data_fields(_coconut_case_match_to_3, _ManyK, '_ManyK', 5)  #295 (line in Coconut source)
            if _coconut_match_temp_29 is not None:  #295 (line in Coconut source)
                _coconut_match_set_name_items = _coconut_match_temp_29[1]  #295 (line in Coconut source)
                _coconut_match_set_name_start = _coconut_match_temp_29[2]  #295 (line in Coconut source)
                _coconut_match_set_name_st = _coconut_match_temp_29[3]  #295 (line in Coconut source)
                _coconut_match_set_name_hints = _coconut_match_temp_29[4]  #295 (line in Coconut source)
                _coconut_case_match_check_3 = True  #295 (line in Coconut source)
        if _coconut_case_match_check_3:  #295 (line in Coconut source)
            items = _coconut_match_set_name_items  #295 (line in Coconut source)
            start = _coconut_match_set_name_start  #295 (line in Coconut source)
            st = _coconut_match_set_name_st  #295 (line in Coconut source)
            hints = _coconut_match_set_name_hints  #295 (line in Coconut source)
        if _coconut_case_match_check_3 and not (not failed.consumed):  #295 (line in Coconut source)
            _coconut_case_match_check_3 = False  #295 (line in Coconut source)
        if _coconut_case_match_check_3 is True:  #295 (line in Coconut source)
            if TYPE_CHECKING:  #295 (line in Coconut source)
                assert not failed.consumed  #295 (line in Coconut source)
            return _coconut_tail_call_of(_reply)(_Ok(_pushed(items), start, st, hints | _to_hints(failed.err, start + st.shift), items != ()), above)  #296 (line in Coconut source)
    if _coconut_case_match_check_3 is False:  #299 (line in Coconut source)
        if TYPE_CHECKING:  #299 (line in Coconut source)
            _coconut_case_match_to_3 = _coconut_case_match_to_3_orig  #299 (line in Coconut source)
            _coconut_match_set_name_start = _coconut_sentinel  #299 (line in Coconut source)
            _coconut_match_set_name_st = _coconut_sentinel  #299 (line in Coconut source)
            start = _coconut_sentinel  #299 (line in Coconut source)
            st = _coconut_sentinel  #299 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_3, _TryK):  #299 (line in Coconut source)
            _coconut_match_temp_30 = _coconut_case_match_to_3 if _coconut_type(_coconut_case_match_to_3) is _TryK and _coconut.len(_coconut_case_match_to_3) == 2 else _coconut_match_data_fields(_coconut_case_match_to_3, _TryK, '_TryK', 2)  #299 (line in Coconut source)
            if _coconut_match_temp_30 is not None:  #299 (line in Coconut source)
                _coconut_match_set_name_start = _coconut_match_temp_30[0]  #299 (line in Coconut source)
                _coconut_match_set_name_st = _coconut_match_temp_30[1]  #299 (line in Coconut source)
                _coconut_case_match_check_3 = True  #299 (line in Coconut source)
        if _coconut_case_match_check_3:  #299 (line in Coconut source)
            start = _coconut_match_set_name_start  #299 (line in Coconut source)
            st = _coconut_match_set_name_st  #299 (line in Coconut source)
        if _coconut_case_match_check_3 is True:  #299 (line in Coconut source)
            return _coconut_tail_call_of(_reply)(_Failed(failed.err, start, st, False), above)  #300 (line in Coconut source)
    if _coconut_case_match_check_3 is False:  #301 (line in Coconut source)
        if TYPE_CHECKING:  #301 (line in Coconut source)
            _coconut_case_match_to_3 = _coconut_case_match_to_3_orig  #301 (line in Coconut source)
            _coconut_match_set_name_name = _coconut_sentinel  #301 (line in Coconut source)
            name = _coconut_sentinel  #301 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_3, _LabelK):  #301 (line in Coconut source)
            _coconut_match_temp_31 = _coconut_case_match_to_3 if _coconut_type(_coconut_case_match_to_3) is _LabelK and _coconut.len(_coconut_case_match_to_3) == 1 else _coconut_match_data_fields(_coconut_case_match_to_3, _LabelK, '_LabelK', 1)  #301 (line in Coconut source)
            if _coconut_match_temp_31 is not None:  #301 (line in Coconut source)
                _coconut_match_set_name_name = _coconut_match_temp_31[0]  #301 (line in Coconut source)
                _coconut_case_match_check_3 = True  #301 (line in Coconut source)
        if _coconut_case_match_check_3:  #301 (line in Coconut source)
            name = _coconut_match_set_name_name  #301 (line in Coconut source)
        if _coconut_case_match_check_3 and not (not failed.consumed):  #301 (line in Coconut source)
            _coconut_case_match_check_3 = False  #301 (line in Coconut source)
        if _coconut_case_match_check_3 is True:  #301 (line in Coconut source)
            if TYPE_CHECKING:  #301 (line in Coconut source)
                assert not failed.consumed  #301 (line in Coconut source)
            return _coconut_tail_call_of(_reply)(failed._replace(err=_relabel(name, failed.err)), above)  #302 (line in Coconut source)
    if _coconut_case_match_check_3 is False:  #303 (line in Coconut source)
        if TYPE_CHECKING:  #303 (line in Coconut source)
            _coconut_case_match_to_3 = _coconut_case_match_to_3_orig  #303 (line in Coconut source)
            _coconut_match_set_name_start = _coconut_sentinel  #303 (line in Coconut source)
            _coconut_match_set_name_st = _coconut_sentinel  #303 (line in Coconut source)
            start = _coconut_sentinel  #303 (line in Coconut source)
            st = _coconut_sentinel  #303 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_3, _NotFollowedByK):  #303 (line in Coconut source)
            _coconut_match_temp_32 = _coconut_case_match_to_3 if _coconut_type(_coconut_case_match_to_3) is _NotFollowedByK and _coconut.len(_coconut_case_match_to_3) == 2 else _coconut_match_data_fields(_coconut_case_match_to_3, _NotFollowedByK, '_NotFollowedByK', 2)  #303 (line in Coconut source)
            if _coconut_match_temp_32 is not None:  #303 (line in Coconut source)
                _coconut_match_set_name_start = _coconut_match_temp_32[0]  #303 (line in Coconut source)
                _coconut_match_set_name_st = _coconut_match_temp_32[1]  #303 (line in Coconut source)
                _coconut_case_match_check_3 = True  #303 (line in Coconut source)
        if _coconut_case_match_check_3:  #303 (line in Coconut source)
            start = _coconut_match_set_name_start  #303 (line in Coconut source)
            st = _coconut_match_set_name_st  #303 (line in Coconut source)
        if _coconut_case_match_check_3 is True:  #303 (line in Coconut source)
            return _coconut_tail_call_of(_reply)(_Ok((), start, st, _no_hints, False), above)  #304 (line in Coconut source)
    if _coconut_case_match_check_3 is False:  #305 (line in Coconut source)
        if TYPE_CHECKING:  #305 (line in Coconut source)
            _coconut_case_match_to_3 = _coconut_case_match_to_3_orig  #305 (line in Coconut source)
            _coconut_match_set_name_handler = _coconut_sentinel  #305 (line in Coconut source)
            handler = _coconut_sentinel  #305 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_3, _RecoverK):  #305 (line in Coconut source)
            _coconut_match_temp_33 = _coconut_case_match_to_3 if _coconut_type(_coconut_case_match_to_3) is _RecoverK and _coconut.len(_coconut_case_match_to_3) == 1 else _coconut_match_data_fields(_coconut_case_match_to_3, _RecoverK, '_RecoverK', 1)  #305 (line in Coconut source)
            if _coconut_match_temp_33 is not None:  #305 (line in Coconut source)
                _coconut_match_set_name_handler = _coconut_match_temp_33[0]  #305 (line in Coconut source)
                _coconut_case_match_check_3 = True  #305 (line in Coconut source)
        if _coconut_case_match_check_3:  #305 (line in Coconut source)
            handler = _coconut_match_set_name_handler  #305 (line in Coconut source)
        if _coconut_case_match_check_3 is True:  #305 (line in Coconut source)
            return _coconut_tail_call_of(_parse)(asParsec(handler(failed.err)), failed.index, failed.state, (_RecoveringK(failed), above))  #306 (line in Coconut source)
    if _coconut_case_match_check_3 is False:  #307 (line in Coconut source)
        if TYPE_CHECKING:  #307 (line in Coconut source)
            _coconut_case_match_to_3 = _coconut_case_match_to_3_orig  #307 (line in Coconut source)
            _coconut_match_set_name_first = _coconut_sentinel  #307 (line in Coconut source)
            first = _coconut_sentinel  #307 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_3, _RecoveringK):  #307 (line in Coconut source)
            _coconut_match_temp_34 = _coconut_case_match_to_3 if _coconut_type(_coconut_case_match_to_3) is _RecoveringK and _coconut.len(_coconut_case_match_to_3) == 1 else _coconut_match_data_fields(_coconut_case_match_to_3, _RecoveringK, '_RecoveringK', 1)  #307 (line in Coconut source)
            if _coconut_match_temp_34 is not None:  #307 (line in Coconut source)
                _coconut_match_set_name_first = _coconut_match_temp_34[0]  #307 (line in Coconut source)
                _coconut_case_match_check_3 = True  #307 (line in Coconut source)
        if _coconut_case_match_check_3:  #307 (line in Coconut source)
            first = _coconut_match_set_name_first  #307 (line in Coconut source)
        if _coconut_case_match_check_3 is True:  #307 (line in Coconut source)
            return _coconut_tail_call_of(_reply)(first, above)  #308 (line in Coconut source)
    if _coconut_case_match_check_3 is False:  #309 (line in Coconut source)
        if TYPE_CHECKING:  #309 (line in Coconut source)
            _coconut_case_match_to_3 = _coconut_case_match_to_3_orig  #309 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_3, _ObserveK):  #309 (line in Coconut source)
            _coconut_match_temp_35 = _coconut_case_match_to_3 if _coconut_type(_coconut_case_match_to_3) is _ObserveK and _coconut.len(_coconut_case_match_to_3) == 0 else _coconut_match_data_fields(_coconut_case_match_to_3, _ObserveK, '_ObserveK', 0)  #309 (line in Coconut source)
            if _coconut_match_temp_35 is not None:  #309 (line in Coconut source)
                _coconut_case_match_check_3 = True  #309 (line in Coconut source)
        if _coconut_case_match_check_3 is True:  #309 (line in Coconut source)
            return _coconut_tail_call_of(_reply)(_Ok(Left(failed.err), failed.index, failed.state, _no_hints if failed.consumed else _to_hints(failed.err, failed.index + failed.state.shift), failed.consumed), above)  #310 (line in Coconut source)
    if _coconut_case_match_check_3 is False:  #320 (line in Coconut source)
        if TYPE_CHECKING:  #320 (line in Coconut source)
            _coconut_case_match_to_3 = _coconut_case_match_to_3_orig  #320 (line in Coconut source)
            _coconut_match_set_name_report = _coconut_sentinel  #320 (line in Coconut source)
            _coconut_match_set_name_start = _coconut_sentinel  #320 (line in Coconut source)
            _coconut_match_set_name_st = _coconut_sentinel  #320 (line in Coconut source)
            report = _coconut_sentinel  #320 (line in Coconut source)
            start = _coconut_sentinel  #320 (line in Coconut source)
            st = _coconut_sentinel  #320 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_3, _WatchK):  #320 (line in Coconut source)
            _coconut_match_temp_36 = _coconut_case_match_to_3 if _coconut_type(_coconut_case_match_to_3) is _WatchK and _coconut.len(_coconut_case_match_to_3) == 3 else _coconut_match_data_fields(_coconut_case_match_to_3, _WatchK, '_WatchK', 3)  #320 (line in Coconut source)
            if _coconut_match_temp_36 is not None:  #320 (line in Coconut source)
                _coconut_match_set_name_report = _coconut_match_temp_36[0]  #320 (line in Coconut source)
                _coconut_match_set_name_start = _coconut_match_temp_36[1]  #320 (line in Coconut source)
                _coconut_match_set_name_st = _coconut_match_temp_36[2]  #320 (line in Coconut source)
                _coconut_case_match_check_3 = True  #320 (line in Coconut source)
        if _coconut_case_match_check_3:  #320 (line in Coconut source)
            report = _coconut_match_set_name_report  #320 (line in Coconut source)
            start = _coconut_match_set_name_start  #320 (line in Coconut source)
            st = _coconut_match_set_name_st  #320 (line in Coconut source)
        if _coconut_case_match_check_3 is True:  #320 (line in Coconut source)
            report(st, start, failed)  #321 (line in Coconut source)
            return _coconut_tail_call_of(_reply)(failed, above)  #322 (line in Coconut source)
    if _coconut_case_match_check_3 is False:  #323 (line in Coconut source)
        pass  #324 (line in Coconut source)
    return _coconut_tail_call_of(_reply)(failed, above)  #325 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_on_failed)  #276 (line in Coconut source)


def _to_hints(err: ParseError, offset: int) -> _Hints:  #328 (line in Coconut source)
    return err.expected if (isinstance)(err, TrivialError) and err.offset == offset else _no_hints  #329 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_to_hints)  #328 (line in Coconut source)


@_coconut_tco  #332 (line in Coconut source)
def _with_hints(hints: _Hints, err: ParseError) -> ParseError:  #332 (line in Coconut source)
    if hints and (isinstance)(err, TrivialError):  #333 (line in Coconut source)
        return _coconut_tail_call_of(err._replace)(expected=err.expected | hints)  #333 (line in Coconut source)
    return err  #333 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_with_hints)  #332 (line in Coconut source)


@_coconut_tco  #336 (line in Coconut source)
def _relabel(name: str, err: ParseError) -> ParseError:  #336 (line in Coconut source)
    if (isinstance)(err, TrivialError):  #337 (line in Coconut source)
        return _coconut_tail_call_of(err._replace)(expected=_coconut.frozenset([Label(name)]) if name else _no_hints)  #337 (line in Coconut source)
    return err  #337 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_relabel)  #336 (line in Coconut source)


@_coconut_tco  #340 (line in Coconut source)
def _combine(start: int, e1: ParseError, e2: ParseError) -> ParseError:  #340 (line in Coconut source)
    """
    Combines the errors of two alternatives that failed without consuming
    input. One that failed where they started wins over one that failed
    later (which only happens if it was wrapped in try_).
    """  #345 (line in Coconut source)
    _coconut_case_match_to_4 = (e1, e2)  #346 (line in Coconut source)
    _coconut_case_match_check_4 = False  # type: _coconut.bool  #347 (line in Coconut source)
    if TYPE_CHECKING:  #347 (line in Coconut source)
        _coconut_case_match_to_4_orig = _coconut_case_match_to_4  #347 (line in Coconut source)
        _coconut_match_set_name_o1 = _coconut_sentinel  #347 (line in Coconut source)
        _coconut_match_set_name_o2 = _coconut_sentinel  #347 (line in Coconut source)
        o1 = _coconut_sentinel  #347 (line in Coconut source)
        o2 = _coconut_sentinel  #347 (line in Coconut source)
    if ((_coconut.isinstance(_coconut_case_match_to_4, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_4, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_4, _coconut.abc.Sequence))) and (_coconut.len(_coconut_case_match_to_4) == 2):  #347 (line in Coconut source)
        _coconut_match_temp_37 = _coconut_case_match_to_4[0]  #347 (line in Coconut source)
        _coconut_match_temp_38 = _coconut_case_match_to_4[1]  #347 (line in Coconut source)
        if (_coconut.isinstance(_coconut_match_temp_37, TrivialError)) and (_coconut.isinstance(_coconut_match_temp_38, TrivialError)):  #347 (line in Coconut source)
            _coconut_match_temp_39 = _coconut_match_fields(_coconut_match_temp_37, TrivialError, 'TrivialError', 3)  #347 (line in Coconut source)
            _coconut_match_temp_40 = _coconut_match_fields(_coconut_match_temp_38, TrivialError, 'TrivialError', 3)  #347 (line in Coconut source)
            if (_coconut_match_temp_39 is not None) and (_coconut_match_temp_40 is not None):  #347 (line in Coconut source)
                _coconut_match_set_name_o1 = _coconut_match_temp_39[0]  #347 (line in Coconut source)
                _coconut_match_set_name_o2 = _coconut_match_temp_40[0]  #347 (line in Coconut source)
                _coconut_case_match_check_4 = True  #347 (line in Coconut source)
    if _coconut_case_match_check_4:  #347 (line in Coconut source)
        o1 = _coconut_match_set_name_o1  #347 (line in Coconut source)
        o2 = _coconut_match_set_name_o2  #347 (line in Coconut source)
    if _coconut_case_match_check_4 and not (o1 == start < o2):  #347 (line in Coconut source)
        _coconut_case_match_check_4 = False  #347 (line in Coconut source)
    if _coconut_case_match_check_4 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_case_match_to_4, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_4, _coconut.list)) and _coconut.isinstance(_coconut_case_match_to_4, _coconut.str_like_types)):  #347 (line in Coconut source)
        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case (TrivialError(o1, _, _), TrivialError(o2, _, _)) if o1 == start < o2:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #347 (line in Coconut source)
    if _coconut_case_match_check_4 is True:  #347 (line in Coconut source)
        if TYPE_CHECKING:  #347 (line in Coconut source)
            assert o1 == start < o2  #347 (line in Coconut source)
        return e1  #348 (line in Coconut source)
    if _coconut_case_match_check_4 is False:  #349 (line in Coconut source)
        if TYPE_CHECKING:  #349 (line in Coconut source)
            _coconut_case_match_to_4 = _coconut_case_match_to_4_orig  #349 (line in Coconut source)
            _coconut_match_set_name_o1 = _coconut_sentinel  #349 (line in Coconut source)
            _coconut_match_set_name_o2 = _coconut_sentinel  #349 (line in Coconut source)
            o1 = _coconut_sentinel  #349 (line in Coconut source)
            o2 = _coconut_sentinel  #349 (line in Coconut source)
        if ((_coconut.isinstance(_coconut_case_match_to_4, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_4, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_4, _coconut.abc.Sequence))) and (_coconut.len(_coconut_case_match_to_4) == 2):  #349 (line in Coconut source)
            _coconut_match_temp_41 = _coconut_case_match_to_4[0]  #349 (line in Coconut source)
            _coconut_match_temp_42 = _coconut_case_match_to_4[1]  #349 (line in Coconut source)
            if (_coconut.isinstance(_coconut_match_temp_41, TrivialError)) and (_coconut.isinstance(_coconut_match_temp_42, TrivialError)):  #349 (line in Coconut source)
                _coconut_match_temp_43 = _coconut_match_fields(_coconut_match_temp_41, TrivialError, 'TrivialError', 3)  #349 (line in Coconut source)
                _coconut_match_temp_44 = _coconut_match_fields(_coconut_match_temp_42, TrivialError, 'TrivialError', 3)  #349 (line in Coconut source)
                if (_coconut_match_temp_43 is not None) and (_coconut_match_temp_44 is not None):  #349 (line in Coconut source)
                    _coconut_match_set_name_o1 = _coconut_match_temp_43[0]  #349 (line in Coconut source)
                    _coconut_match_set_name_o2 = _coconut_match_temp_44[0]  #349 (line in Coconut source)
                    _coconut_case_match_check_4 = True  #349 (line in Coconut source)
        if _coconut_case_match_check_4:  #349 (line in Coconut source)
            o1 = _coconut_match_set_name_o1  #349 (line in Coconut source)
            o2 = _coconut_match_set_name_o2  #349 (line in Coconut source)
        if _coconut_case_match_check_4 and not (o2 == start < o1):  #349 (line in Coconut source)
            _coconut_case_match_check_4 = False  #349 (line in Coconut source)
        if _coconut_case_match_check_4 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_case_match_to_4, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_4, _coconut.list)) and _coconut.isinstance(_coconut_case_match_to_4, _coconut.str_like_types)):  #349 (line in Coconut source)
            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case (TrivialError(o1, _, _), TrivialError(o2, _, _)) if o2 == start < o1:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #349 (line in Coconut source)
        if _coconut_case_match_check_4 is True:  #349 (line in Coconut source)
            if TYPE_CHECKING:  #349 (line in Coconut source)
                assert o2 == start < o1  #349 (line in Coconut source)
            return e2  #350 (line in Coconut source)
    if _coconut_case_match_check_4 is False:  #351 (line in Coconut source)
        return _coconut_tail_call_of(mergeError)(e2, e1)  #352 (line in Coconut source)


# Running parsers:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_combine)  #340 (line in Coconut source)


_coconut_typevar_A_3 = _coconut.typing.TypeVar("_coconut_typevar_A_3", infer_variance=True)  #358 (line in Coconut source)

def runParser(p: Parsec[_coconut_typevar_A_3], name: str, inp: T.Any) -> Either[ParseErrorBundle, _coconut_typevar_A_3]:  #358 (line in Coconut source)
    """
    runParser :: Parsec e s a -> String -> s -> Either (ParseErrorBundle s e) a
    -- runs a parser on the input from the file (or whatever else) name
    """  #362 (line in Coconut source)
    return runParser_(p, initialState(name, inp))[1]  #363 (line in Coconut source)


#: parse :: Parsec e s a -> String -> s -> Either (ParseErrorBundle s e) a
if not TYPE_CHECKING: _coconut_lazy_annotate_def(runParser)  #358 (line in Coconut source)


parse = runParser  #367 (line in Coconut source)


_coconut_typevar_A_4 = _coconut.typing.TypeVar("_coconut_typevar_A_4", infer_variance=True)  #370 (line in Coconut source)

def runParser_(p: Parsec[_coconut_typevar_A_4], state: State) -> (_coconut.typing.Tuple[State, Either[ParseErrorBundle, _coconut_typevar_A_4]]):  #370 (line in Coconut source)
    """
    runParser' :: Parsec e s a -> State s e -> (State s e, Either (ParseErrorBundle s e) a)
    -- starts from any state, and also returns the final one
    """  #374 (line in Coconut source)
    _coconut_where_start_0 = _from_state(state)  #376 (line in Coconut source)
    _coconut_where_reply_0 = _parse(asParsec(p), 0, _coconut_where_start_0, ())  #377 (line in Coconut source)


    return (_state(_coconut_where_reply_0.state, _coconut_where_reply_0.index), _result(_coconut_where_reply_0, state.statePosState))  #375 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(runParser_)  #370 (line in Coconut source)


if TYPE_CHECKING:  #380 (line in Coconut source)
    @_coconut_tco  #380 (line in Coconut source)
    def _result(reply: _Reply, pst: PosState) -> Either[ParseErrorBundle, T.Any]:  #380 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #380 (line in Coconut source)
    def _coconut_case_def_exhaustiveness_check_0_0(reply: _Reply, pst: PosState) -> None:  #380 (line in Coconut source)
        if _coconut.isinstance(reply, _Failed) or _coconut.isinstance(reply, _Ok):  #380 (line in Coconut source)
            pass  #380 (line in Coconut source)
        else:  #380 (line in Coconut source)
            _coconut.match_must_be_total(reply)  #380 (line in Coconut source)

else:  #380 (line in Coconut source)
    @_coconut_tco  #380 (line in Coconut source)
    @_coconut_match_params('1 reply, pst', {"reply": '_Reply', "pst": 'PosState', "return": 'Either[ParseErrorBundle, T.Any]'})  #381 (line in Coconut source)
    def _result(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #380 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #380 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #380 (line in Coconut source)

        if TYPE_CHECKING:  #380 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #380 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #380 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #380 (line in Coconut source)
        if not _coconut_match_check_0:  #382 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #382 (line in Coconut source)
            if TYPE_CHECKING:  #382 (line in Coconut source)
                _coconut_match_set_name_err = _coconut_sentinel  #382 (line in Coconut source)
                _coconut_match_set_name_st = _coconut_sentinel  #382 (line in Coconut source)
                _coconut_match_set_name_pst = _coconut_sentinel  #382 (line in Coconut source)
                err = _coconut_sentinel  #382 (line in Coconut source)
                st = _coconut_sentinel  #382 (line in Coconut source)
                pst = _coconut_sentinel  #382 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("pst" in _coconut_match_kwargs)):  #382 (line in Coconut source)
                _coconut_match_temp_45 = _coconut_match_args[0]  #382 (line in Coconut source)
                _coconut_match_temp_46 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("pst")  #382 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_45, _Failed):  #382 (line in Coconut source)
                    _coconut_match_temp_47 = _coconut_match_temp_45 if _coconut_type(_coconut_match_temp_45) is _Failed and _coconut.len(_coconut_match_temp_45) == 4 else _coconut_match_data_fields(_coconut_match_temp_45, _Failed, '_Failed', 4)  #382 (line in Coconut source)
                    _coconut_match_set_name_pst = _coconut_match_temp_46  #382 (line in Coconut source)
                    if _coconut_match_temp_47 is not None:  #382 (line in Coconut source)
                        _coconut_match_set_name_err = _coconut_match_temp_47[0]  #382 (line in Coconut source)
                        _coconut_match_set_name_st = _coconut_match_temp_47[2]  #382 (line in Coconut source)
                        if not _coconut_match_kwargs:  #382 (line in Coconut source)
                            _coconut_match_check_0 = True  #382 (line in Coconut source)
            if _coconut_match_check_0:  #382 (line in Coconut source)
                err = _coconut_match_set_name_err  #382 (line in Coconut source)
                st = _coconut_match_set_name_st  #382 (line in Coconut source)
                pst = _coconut_match_set_name_pst  #382 (line in Coconut source)

                return _coconut_tail_call_of(Left)(_bundle([err,] + st.errors, pst))  #382 (line in Coconut source)

        if not _coconut_match_check_0:  #383 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #383 (line in Coconut source)
            if TYPE_CHECKING:  #383 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #383 (line in Coconut source)
                _coconut_match_set_name_st = _coconut_sentinel  #383 (line in Coconut source)
                _coconut_match_set_name_pst = _coconut_sentinel  #383 (line in Coconut source)
                st = _coconut_sentinel  #383 (line in Coconut source)
                pst = _coconut_sentinel  #383 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("pst" in _coconut_match_kwargs)):  #383 (line in Coconut source)
                _coconut_match_temp_48 = _coconut_match_args[0]  #383 (line in Coconut source)
                _coconut_match_temp_49 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("pst")  #383 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_48, _Ok):  #383 (line in Coconut source)
                    _coconut_match_temp_50 = _coconut_match_temp_48 if _coconut_type(_coconut_match_temp_48) is _Ok and _coconut.len(_coconut_match_temp_48) == 5 else _coconut_match_data_fields(_coconut_match_temp_48, _Ok, '_Ok', 5)  #383 (line in Coconut source)
                    _coconut_match_set_name_pst = _coconut_match_temp_49  #383 (line in Coconut source)
                    if _coconut_match_temp_50 is not None:  #383 (line in Coconut source)
                        _coconut_match_set_name_st = _coconut_match_temp_50[2]  #383 (line in Coconut source)
                        if not _coconut_match_kwargs:  #383 (line in Coconut source)
                            _coconut_match_check_0 = True  #383 (line in Coconut source)
            if _coconut_match_check_0:  #383 (line in Coconut source)
                st = _coconut_match_set_name_st  #383 (line in Coconut source)
                pst = _coconut_match_set_name_pst  #383 (line in Coconut source)
                if st.errors:  #383 (line in Coconut source)

                    return _coconut_tail_call_of(Left)(_bundle(st.errors, pst))  #383 (line in Coconut source)
                else:  #383 (line in Coconut source)
                    _coconut_match_check_0 = False  #383 (line in Coconut source)

        if not _coconut_match_check_0:  #384 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #384 (line in Coconut source)
            if TYPE_CHECKING:  #384 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #384 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  #384 (line in Coconut source)
                x = _coconut_sentinel  #384 (line in Coconut source)
            if _coconut_match_args_len == 2:  #384 (line in Coconut source)
                _coconut_match_temp_51 = _coconut_match_args[0]  #384 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_51, _Ok):  #384 (line in Coconut source)
                    _coconut_match_temp_52 = _coconut_match_temp_51 if _coconut_type(_coconut_match_temp_51) is _Ok and _coconut.len(_coconut_match_temp_51) == 5 else _coconut_match_data_fields(_coconut_match_temp_51, _Ok, '_Ok', 5)  #384 (line in Coconut source)
                    if _coconut_match_temp_52 is not None:  #384 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_52[0]  #384 (line in Coconut source)
                        if not _coconut_match_kwargs:  #384 (line in Coconut source)
                            _coconut_match_check_0 = True  #384 (line in Coconut source)
            if _coconut_match_check_0:  #384 (line in Coconut source)
                x = _coconut_match_set_name_x  #384 (line in Coconut source)

                return _coconut_tail_call_of(Right)(x)  #384 (line in Coconut source)



        if _coconut_match_check_0 is False:  #380 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _result:', _coconut_match_args)  #380 (line in Coconut source)




@_coconut_tco  #387 (line in Coconut source)
def _bundle(errors: T.List[ParseError], pst: PosState) -> ParseErrorBundle:  #387 (line in Coconut source)
    return _coconut_tail_call_of(ParseErrorBundle)(fromList(sorted(errors, key=errorOffset)), pst)  #388 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_bundle)  #387 (line in Coconut source)


_coconut_typevar_A_5 = _coconut.typing.TypeVar("_coconut_typevar_A_5", infer_variance=True)  #391 (line in Coconut source)

@_coconut_tco  #391 (line in Coconut source)
def parseMaybe(p: Parsec[_coconut_typevar_A_5], inp: T.Any) -> Maybe[_coconut_typevar_A_5]:  #391 (line in Coconut source)
    """
    parseMaybe :: Parsec e s a -> s -> Maybe a
    -- p has to parse all of the input
    """  #395 (line in Coconut source)
    _coconut_case_match_to_5 = parse(asParsec(p).__bind__(lambda x: eof.__fmap__(const(x))), "", inp)  #396 (line in Coconut source)
    _coconut_case_match_check_5 = False  # type: _coconut.bool  #397 (line in Coconut source)
    if TYPE_CHECKING:  #397 (line in Coconut source)
        _coconut_case_match_to_5_orig = _coconut_case_match_to_5  #397 (line in Coconut source)
        _coconut_match_set_name_x = _coconut_sentinel  #397 (line in Coconut source)
        x = _coconut_sentinel  #397 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_5, Right):  #397 (line in Coconut source)
        _coconut_match_temp_53 = _coconut_match_fields(_coconut_case_match_to_5, Right, 'Right', 1)  #397 (line in Coconut source)
        if _coconut_match_temp_53 is not None:  #397 (line in Coconut source)
            _coconut_match_set_name_x = _coconut_match_temp_53[0]  #397 (line in Coconut source)
            _coconut_case_match_check_5 = True  #397 (line in Coconut source)
    if _coconut_case_match_check_5:  #397 (line in Coconut source)
        x = _coconut_match_set_name_x  #397 (line in Coconut source)
    if _coconut_case_match_check_5 is True:  #397 (line in Coconut source)
        return _coconut_tail_call_of(Just)(x)  #397 (line in Coconut source)
    if _coconut_case_match_check_5 is False:  #398 (line in Coconut source)
        if TYPE_CHECKING:  #398 (line in Coconut source)
            _coconut_case_match_to_5 = _coconut_case_match_to_5_orig  #398 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_5, Left):  #398 (line in Coconut source)
            _coconut_match_temp_54 = _coconut_match_fields(_coconut_case_match_to_5, Left, 'Left', 1)  #398 (line in Coconut source)
            if _coconut_match_temp_54 is not None:  #398 (line in Coconut source)
                _coconut_case_match_check_5 = True  #398 (line in Coconut source)
        if _coconut_case_match_check_5 is True:  #398 (line in Coconut source)
            return nothing  #398 (line in Coconut source)


    if _coconut_case_match_check_5 is False:  #396 (line in Coconut source)
        if TYPE_CHECKING:  #396 (line in Coconut source)
            _coconut_case_match_to_5 = _coconut_case_match_to_5_orig  #396 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_5, Right) or _coconut.isinstance(_coconut_case_match_to_5, Left):  #396 (line in Coconut source)
                _coconut.match_already_handled()  #396 (line in Coconut source)
            else:  #396 (line in Coconut source)
                _coconut.match_must_be_total(_coconut_case_match_to_5)  #396 (line in Coconut source)
                _coconut.match_unhandled(_coconut_case_match_to_5)  #396 (line in Coconut source)

    raise _coconut_MatchError('return match parse(asParsec(p).__bind__(x => eof.__fmap__(const(x))), "", inp):', _coconut_case_match_to_5)  #396 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(parseMaybe)  #391 (line in Coconut source)


@_coconut_tco  #401 (line in Coconut source)
def parseTest(p: Parsec[T.Any], inp: T.Any) -> IO[Unit]:  #401 (line in Coconut source)
    """
    parseTest :: (ShowErrorComponent e, Show a, ...) => Parsec e s a -> s -> IO ()
    -- prints the result, or the error
    """  #405 (line in Coconut source)
    _coconut_case_match_to_6 = parse(p, "", inp)  #406 (line in Coconut source)
    _coconut_case_match_check_6 = False  # type: _coconut.bool  #407 (line in Coconut source)
    if TYPE_CHECKING:  #407 (line in Coconut source)
        _coconut_case_match_to_6_orig = _coconut_case_match_to_6  #407 (line in Coconut source)
        _coconut_match_set_name_x = _coconut_sentinel  #407 (line in Coconut source)
        x = _coconut_sentinel  #407 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_6, Right):  #407 (line in Coconut source)
        _coconut_match_temp_55 = _coconut_match_fields(_coconut_case_match_to_6, Right, 'Right', 1)  #407 (line in Coconut source)
        if _coconut_match_temp_55 is not None:  #407 (line in Coconut source)
            _coconut_match_set_name_x = _coconut_match_temp_55[0]  #407 (line in Coconut source)
            _coconut_case_match_check_6 = True  #407 (line in Coconut source)
    if _coconut_case_match_check_6:  #407 (line in Coconut source)
        x = _coconut_match_set_name_x  #407 (line in Coconut source)
    if _coconut_case_match_check_6 is True:  #407 (line in Coconut source)
        return _coconut_tail_call_of(putStrLn)(show(x))  #407 (line in Coconut source)
    if _coconut_case_match_check_6 is False:  #408 (line in Coconut source)
        if TYPE_CHECKING:  #408 (line in Coconut source)
            _coconut_case_match_to_6 = _coconut_case_match_to_6_orig  #408 (line in Coconut source)
            _coconut_match_set_name_bundle = _coconut_sentinel  #408 (line in Coconut source)
            bundle = _coconut_sentinel  #408 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_6, Left):  #408 (line in Coconut source)
            _coconut_match_temp_56 = _coconut_match_fields(_coconut_case_match_to_6, Left, 'Left', 1)  #408 (line in Coconut source)
            if _coconut_match_temp_56 is not None:  #408 (line in Coconut source)
                _coconut_match_set_name_bundle = _coconut_match_temp_56[0]  #408 (line in Coconut source)
                _coconut_case_match_check_6 = True  #408 (line in Coconut source)
        if _coconut_case_match_check_6:  #408 (line in Coconut source)
            bundle = _coconut_match_set_name_bundle  #408 (line in Coconut source)
        if _coconut_case_match_check_6 is True:  #408 (line in Coconut source)
            return _coconut_tail_call_of(putStr)(errorBundlePretty(bundle))  #408 (line in Coconut source)


# Failing:


    if _coconut_case_match_check_6 is False:  #406 (line in Coconut source)
        if TYPE_CHECKING:  #406 (line in Coconut source)
            _coconut_case_match_to_6 = _coconut_case_match_to_6_orig  #406 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_6, Right) or _coconut.isinstance(_coconut_case_match_to_6, Left):  #406 (line in Coconut source)
                _coconut.match_already_handled()  #406 (line in Coconut source)
            else:  #406 (line in Coconut source)
                _coconut.match_must_be_total(_coconut_case_match_to_6)  #406 (line in Coconut source)
                _coconut.match_unhandled(_coconut_case_match_to_6)  #406 (line in Coconut source)

    raise _coconut_MatchError('return match parse(p, "", inp):', _coconut_case_match_to_6)  #406 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(parseTest)  #401 (line in Coconut source)


def parseError(err: ParseError) -> Parsec[T.Any]:  #414 (line in Coconut source)
    """
    parseError :: MonadParsec e s m => ParseError s e -> m a
    -- fails with err
    """  #418 (line in Coconut source)
    return _Prim(lambda st, idx: _Failed(err, idx, st, False))  #419 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(parseError)  #414 (line in Coconut source)


def failure(unexpected: Maybe[ErrorItem], expected: _coconut.typing.Iterable[ErrorItem]) -> Parsec[T.Any]:  #422 (line in Coconut source)
    """
    failure :: MonadParsec e s m => Maybe (ErrorItem (Token s)) -> Set (ErrorItem (Token s)) -> m a
    """  #425 (line in Coconut source)
    return _Prim(lambda st, idx: _failed(st, idx, unexpected, frozenset(expected)))  #426 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(failure)  #422 (line in Coconut source)


def fancyFailure(errors: _coconut.typing.Iterable[ErrorFancy]) -> Parsec[T.Any]:  #429 (line in Coconut source)
    """
    fancyFailure :: MonadParsec e s m => Set (ErrorFancy e) -> m a
    """  #432 (line in Coconut source)
    return _Prim(lambda st, idx: _Failed(FancyError(idx + st.shift, frozenset(errors)), idx, st, False))  #433 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fancyFailure)  #429 (line in Coconut source)


@_coconut_tco  #436 (line in Coconut source)
def unexpected(item: ErrorItem) -> Parsec[T.Any]:  #436 (line in Coconut source)
    """
    unexpected :: MonadParsec e s m => ErrorItem (Token s) -> m a
    """  #439 (line in Coconut source)
    return _coconut_tail_call_of(failure)(Just(item), ())  #440 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(unexpected)  #436 (line in Coconut source)


@_coconut_tco  #443 (line in Coconut source)
def customFailure(error: T.Any) -> Parsec[T.Any]:  #443 (line in Coconut source)
    """
    customFailure :: MonadParsec e s m => e -> m a
    -- fails with any (hashable) data, which is shown with str, or with its
    --  __showErrorComponent__
    """  #448 (line in Coconut source)
    return _coconut_tail_call_of(fancyFailure)({ErrorCustom(error)})  #449 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(customFailure)  #443 (line in Coconut source)


_coconut_typevar_A_6 = _coconut.typing.TypeVar("_coconut_typevar_A_6", infer_variance=True)  #452 (line in Coconut source)

@_coconut_tco  #452 (line in Coconut source)
def region(func: _coconut.typing.Callable[[ParseError], ParseError], p: Parsec[_coconut_typevar_A_6]) -> Parsec[_coconut_typevar_A_6]:  #452 (line in Coconut source)
    """
    region :: MonadParsec e s m => (ParseError s e -> ParseError s e) -> m a -> m a
    -- changes all of the errors of p, the registered ones too
    """  #456 (line in Coconut source)
    return _coconut_tail_call_of(_errors.__bind__)(lambda before: _set_errors([]).__bind__(lambda _: observing(p).__bind__(lambda result: _errors.__bind__(lambda during: _set_errors(list(map(func, during)) + before).__bind__(lambda _: _region_result(func, result))))))  #457 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(region)  #452 (line in Coconut source)


if TYPE_CHECKING:  #464 (line in Coconut source)
    @_coconut_tco  #464 (line in Coconut source)
    def _region_result(func: _coconut.typing.Callable[[ParseError], ParseError], result: Either[ParseError, T.Any]) -> Parsec[T.Any]:  #464 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #464 (line in Coconut source)
    def _coconut_case_def_exhaustiveness_check_0_1(func: _coconut.typing.Callable[[ParseError], ParseError], result: Either[ParseError, T.Any]) -> None:  #464 (line in Coconut source)
        if _coconut.isinstance(result, Left) or _coconut.isinstance(result, Right):  #464 (line in Coconut source)
            pass  #464 (line in Coconut source)
        else:  #464 (line in Coconut source)
            _coconut.match_must_be_total(result)  #464 (line in Coconut source)

else:  #464 (line in Coconut source)
    @_coconut_tco  #464 (line in Coconut source)
    @_coconut_match_params('2 func, result', {"func": '_coconut.typing.Callable[[ParseError], ParseError]', "result": 'Either[ParseError, T.Any]', "return": 'Parsec[T.Any]'})  #465 (line in Coconut source)
    def _region_result(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #464 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #464 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #464 (line in Coconut source)

        if TYPE_CHECKING:  #464 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #464 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #464 (line in Coconut source)
        if not _coconut_match_check_1:  #466 (line in Coconut source)
            if TYPE_CHECKING:  #466 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_sentinel  #466 (line in Coconut source)
                _coconut_match_set_name_err = _coconut_sentinel  #466 (line in Coconut source)
                func = _coconut_sentinel  #466 (line in Coconut source)
                err = _coconut_sentinel  #466 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("func" not in _coconut_match_kwargs):  #466 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_match_args[0]  #466 (line in Coconut source)
                _coconut_match_temp_57 = _coconut_match_args[1]  #466 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_57, Left):  #466 (line in Coconut source)
                    _coconut_match_temp_58 = _coconut_match_fields(_coconut_match_temp_57, Left, 'Left', 1)  #466 (line in Coconut source)
                    if _coconut_match_temp_58 is not None:  #466 (line in Coconut source)
                        _coconut_match_set_name_err = _coconut_match_temp_58[0]  #466 (line in Coconut source)
                        if not _coconut_match_kwargs:  #466 (line in Coconut source)
                            _coconut_match_check_1 = True  #466 (line in Coconut source)
            if _coconut_match_check_1:  #466 (line in Coconut source)
                func = _coconut_match_set_name_func  #466 (line in Coconut source)
                err = _coconut_match_set_name_err  #466 (line in Coconut source)

                return _coconut_tail_call_of(parseError)(func(err))  #466 (line in Coconut source)

        if not _coconut_match_check_1:  #467 (line in Coconut source)
            if TYPE_CHECKING:  #467 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #467 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  #467 (line in Coconut source)
                x = _coconut_sentinel  #467 (line in Coconut source)
            if _coconut_match_args_len == 2:  #467 (line in Coconut source)
                _coconut_match_temp_59 = _coconut_match_args[1]  #467 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_59, Right):  #467 (line in Coconut source)
                    _coconut_match_temp_60 = _coconut_match_fields(_coconut_match_temp_59, Right, 'Right', 1)  #467 (line in Coconut source)
                    if _coconut_match_temp_60 is not None:  #467 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_60[0]  #467 (line in Coconut source)
                        if not _coconut_match_kwargs:  #467 (line in Coconut source)
                            _coconut_match_check_1 = True  #467 (line in Coconut source)
            if _coconut_match_check_1:  #467 (line in Coconut source)
                x = _coconut_match_set_name_x  #467 (line in Coconut source)

                return _Pure(x)  #467 (line in Coconut source)



        if _coconut_match_check_1 is False:  #464 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _region_result:', _coconut_match_args)  #464 (line in Coconut source)




@_coconut_tco  #470 (line in Coconut source)
def registerParseError(err: ParseError) -> Parsec[Unit]:  #470 (line in Coconut source)
    """
    registerParseError :: MonadParsec e s m => ParseError s e -> m ()
    -- records an error and goes on parsing: the parse fails at its end, with
    --  all of the recorded errors
    """  #475 (line in Coconut source)
    return _coconut_tail_call_of(_errors.__bind__)(lambda errors: _set_errors([err,] + errors))  #476 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(registerParseError)  #470 (line in Coconut source)


@_coconut_tco  #479 (line in Coconut source)
def registerFailure(unexpected: Maybe[ErrorItem], expected: _coconut.typing.Iterable[ErrorItem]) -> Parsec[Unit]:  #479 (line in Coconut source)
    """
    registerFailure :: MonadParsec e s m => Maybe (ErrorItem (Token s)) -> Set (ErrorItem (Token s)) -> m ()
    """  #482 (line in Coconut source)
    return _coconut_tail_call_of(getOffset.__bind__)(lambda offset: registerParseError(TrivialError(offset, unexpected, frozenset(expected))))  #483 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(registerFailure)  #479 (line in Coconut source)


@_coconut_tco  #486 (line in Coconut source)
def registerFancyFailure(errors: _coconut.typing.Iterable[ErrorFancy]) -> Parsec[Unit]:  #486 (line in Coconut source)
    """
    registerFancyFailure :: MonadParsec e s m => Set (ErrorFancy e) -> m ()
    """  #489 (line in Coconut source)
    return _coconut_tail_call_of(getOffset.__bind__)(lambda offset: registerParseError(FancyError(offset, frozenset(errors))))  #490 (line in Coconut source)


# Changing how a parser behaves:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(registerFancyFailure)  #486 (line in Coconut source)


_coconut_typevar_A_7 = _coconut.typing.TypeVar("_coconut_typevar_A_7", infer_variance=True)  #496 (line in Coconut source)

def label(name: str, p: Parsec[_coconut_typevar_A_7]) -> Parsec[_coconut_typevar_A_7]:  #496 (line in Coconut source)
    """
    label :: MonadParsec e s m => String -> m a -> m a
    -- if p fails without consuming input, it says that it expected name
    """  #500 (line in Coconut source)
    return _Label(asParsec(p), name)  #501 (line in Coconut source)




if not TYPE_CHECKING: _coconut_lazy_annotate_def(label)  #496 (line in Coconut source)


@_coconut_tco  #507 (line in Coconut source)
def _coconut_op_U3c_U3f_U3e(p: Parsec[T.Any], name: str) -> Parsec[T.Any]:  #507 (line in Coconut source)
    """
    (<?>) :: MonadParsec e s m => m a -> String -> m a
    """  #510 (line in Coconut source)
    return _coconut_tail_call_of(label)(name, p)  #511 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_op_U3c_U3f_U3e)  #507 (line in Coconut source)


_coconut_typevar_A_8 = _coconut.typing.TypeVar("_coconut_typevar_A_8", infer_variance=True)  #514 (line in Coconut source)

@_coconut_tco  #514 (line in Coconut source)
def hidden(p: Parsec[_coconut_typevar_A_8]) -> Parsec[_coconut_typevar_A_8]:  #514 (line in Coconut source)
    """
    hidden :: MonadParsec e s m => m a -> m a
    -- leaves p out of what errors say was expected
    """  #518 (line in Coconut source)
    return _coconut_tail_call_of(label)("", p)  #519 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(hidden)  #514 (line in Coconut source)


_coconut_typevar_A_9 = _coconut.typing.TypeVar("_coconut_typevar_A_9", infer_variance=True)  #522 (line in Coconut source)

def try_(p: Parsec[_coconut_typevar_A_9]) -> Parsec[_coconut_typevar_A_9]:  #522 (line in Coconut source)
    """
    try :: MonadParsec e s m => m a -> m a
    -- p, but if p fails after consuming input, as if it hadn't consumed any
    """  #526 (line in Coconut source)
    return _Try(asParsec(p))  #527 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(try_)  #522 (line in Coconut source)


_coconut_typevar_A_10 = _coconut.typing.TypeVar("_coconut_typevar_A_10", infer_variance=True)  #530 (line in Coconut source)

def lookAhead(p: Parsec[_coconut_typevar_A_10]) -> Parsec[_coconut_typevar_A_10]:  #530 (line in Coconut source)
    """
    lookAhead :: MonadParsec e s m => m a -> m a
    -- p's result, without consuming input (if p fails after consuming
    --  input, lookAhead does too)
    """  #535 (line in Coconut source)
    return _LookAhead(asParsec(p))  #536 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(lookAhead)  #530 (line in Coconut source)


def notFollowedBy(p: Parsec[T.Any]) -> Parsec[Unit]:  #539 (line in Coconut source)
    """
    notFollowedBy :: MonadParsec e s m => m a -> m ()
    -- succeeds only if p fails, and never consumes input
    """  #543 (line in Coconut source)
    return _NotFollowedBy(asParsec(p))  #544 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(notFollowedBy)  #539 (line in Coconut source)


_coconut_typevar_A_11 = _coconut.typing.TypeVar("_coconut_typevar_A_11", infer_variance=True)  #547 (line in Coconut source)
_coconut_typevar_B_3 = _coconut.typing.TypeVar("_coconut_typevar_B_3", infer_variance=True)  #547 (line in Coconut source)

def withRecovery(handler: _coconut.typing.Callable[[ParseError], Parsec[_coconut_typevar_B_3]], p: Parsec[_coconut_typevar_A_11]) -> Parsec[_coconut.typing.Union[_coconut_typevar_A_11, _coconut_typevar_B_3]]:  #547 (line in Coconut source)
    """
    withRecovery :: MonadParsec e s m => (ParseError s e -> m a) -> m a -> m a
    -- if p fails, goes on with handler from where it failed; to report
    --  several errors, handler can register the error and skip to a place
    --  where parsing makes sense again
    """  #553 (line in Coconut source)
    return _Recover(asParsec(p), handler)  #554 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(withRecovery)  #547 (line in Coconut source)


_coconut_typevar_A_12 = _coconut.typing.TypeVar("_coconut_typevar_A_12", infer_variance=True)  #557 (line in Coconut source)

def observing(p: Parsec[_coconut_typevar_A_12]) -> Parsec[Either[ParseError, _coconut_typevar_A_12]]:  #557 (line in Coconut source)
    """
    observing :: MonadParsec e s m => m a -> m (Either (ParseError s e) a)
    -- gives p's error as a Left, instead of failing (wherever p stopped)
    """  #561 (line in Coconut source)
    return _Observe(asParsec(p))  #562 (line in Coconut source)


# Primitive parsers:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(observing)  #557 (line in Coconut source)


def _chunk(inp: T.Any, start: int, end: int) -> T.Any:  #568 (line in Coconut source)
    """Some tokens, as they are in a Tokens (hashable)."""  #569 (line in Coconut source)
    _coconut_where_chunk_0 = inp[start:end]  #571 (line in Coconut source)


    return _coconut_where_chunk_0 if (isinstance)(_coconut_where_chunk_0, (str, bytes)) else tuple(_coconut_where_chunk_0)  #570 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_chunk)  #568 (line in Coconut source)


@_coconut_tco  #570 (line in Coconut source)
def _item_at(st: _St, idx: int) -> ErrorItem:  #574 (line in Coconut source)
    if idx < len(st.inp):  #575 (line in Coconut source)
        return _coconut_tail_call_of(Tokens)(_chunk(st.inp, idx, idx + 1))  #575 (line in Coconut source)
    return _coconut_tail_call_of(EndOfInput)()  #575 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_item_at)  #574 (line in Coconut source)


if TYPE_CHECKING:  #578 (line in Coconut source)
    @_coconut_tco  #578 (line in Coconut source)
    def _token_like(inp: T.Any, tok: T.Any) -> T.Any:  #578 (line in Coconut source)
        """A token as a chunk of the same type as the input."""  #578 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #578 (line in Coconut source)
else:  #578 (line in Coconut source)
    @_coconut_tco  #578 (line in Coconut source)
    @_coconut_match_params('1 inp, tok', {"inp": 'T.Any', "tok": 'T.Any', "return": 'T.Any'})  #579 (line in Coconut source)
    def _token_like(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #578 (line in Coconut source)
        """A token as a chunk of the same type as the input."""  #578 (line in Coconut source)

        _coconut_match_check_2 = False  # type: _coconut.bool  #578 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #578 (line in Coconut source)

        if TYPE_CHECKING:  #578 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #578 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #578 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #578 (line in Coconut source)
        if not _coconut_match_check_2:  #581 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #581 (line in Coconut source)
            if TYPE_CHECKING:  #581 (line in Coconut source)
                _coconut_match_set_name_tok = _coconut_sentinel  #581 (line in Coconut source)
                tok = _coconut_sentinel  #581 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("tok" in _coconut_match_kwargs)):  #581 (line in Coconut source)
                if (isinstance)(_coconut_match_args[0], str):  #581 (line in Coconut source)
                    _coconut_match_temp_61 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("tok")  #581 (line in Coconut source)
                    _coconut_match_set_name_tok = _coconut_match_temp_61  #581 (line in Coconut source)
                    if not _coconut_match_kwargs:  #581 (line in Coconut source)
                        _coconut_match_check_2 = True  #581 (line in Coconut source)
            if _coconut_match_check_2:  #581 (line in Coconut source)
                tok = _coconut_match_set_name_tok  #581 (line in Coconut source)

                return tok  #581 (line in Coconut source)

        if not _coconut_match_check_2:  #582 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #582 (line in Coconut source)
            if TYPE_CHECKING:  #582 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #582 (line in Coconut source)
                _coconut_match_set_name_tok = _coconut_sentinel  #582 (line in Coconut source)
                tok = _coconut_sentinel  #582 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("tok" in _coconut_match_kwargs)):  #582 (line in Coconut source)
                if (isinstance)(_coconut_match_args[0], bytes):  #582 (line in Coconut source)
                    _coconut_match_temp_62 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("tok")  #582 (line in Coconut source)
                    _coconut_match_set_name_tok = _coconut_match_temp_62  #582 (line in Coconut source)
                    if not _coconut_match_kwargs:  #582 (line in Coconut source)
                        _coconut_match_check_2 = True  #582 (line in Coconut source)
            if _coconut_match_check_2:  #582 (line in Coconut source)
                tok = _coconut_match_set_name_tok  #582 (line in Coconut source)

                if (isinstance)(tok, bytes):  #582 (line in Coconut source)
                    return tok  #582 (line in Coconut source)
                return _coconut_tail_call_of(bytes)([tok,])  #582 (line in Coconut source)

        if not _coconut_match_check_2:  #583 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #583 (line in Coconut source)
            if TYPE_CHECKING:  #583 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #583 (line in Coconut source)
                _coconut_match_set_name_tok = _coconut_sentinel  #583 (line in Coconut source)
                tok = _coconut_sentinel  #583 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("tok" in _coconut_match_kwargs)):  #583 (line in Coconut source)
                _coconut_match_temp_63 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("tok")  #583 (line in Coconut source)
                _coconut_match_set_name_tok = _coconut_match_temp_63  #583 (line in Coconut source)
                if not _coconut_match_kwargs:  #583 (line in Coconut source)
                    _coconut_match_check_2 = True  #583 (line in Coconut source)
            if _coconut_match_check_2:  #583 (line in Coconut source)
                tok = _coconut_match_set_name_tok  #583 (line in Coconut source)

                return (tok,)  #583 (line in Coconut source)


#: eof :: MonadParsec e s m => m ()
#: -- succeeds only at the end of the input

        if _coconut_match_check_2 is False:  #578 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _token_like:', _coconut_match_args)  #578 (line in Coconut source)




eof: Parsec[Unit] = _Prim(lambda st, idx: (_Ok((), idx, st, _no_hints, False) if idx >= len(st.inp) else _failed(st, idx, Just(_item_at(st, idx)), _coconut.frozenset([EndOfInput()]))))  #588 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #588 (line in Coconut source)


_coconut_typevar_A_13 = _coconut.typing.TypeVar("_coconut_typevar_A_13", infer_variance=True)  #594 (line in Coconut source)

def token(test: _coconut.typing.Callable[[T.Any], Maybe[_coconut_typevar_A_13]], expected: _coconut.typing.Iterable[ErrorItem]) -> Parsec[_coconut_typevar_A_13]:  #594 (line in Coconut source)
    """
    token :: MonadParsec e s m => (Token s -> Maybe a) -> Set (ErrorItem (Token s)) -> m a
    -- accepts one token, if test returns a Just for it
    """  #598 (line in Coconut source)
    return _Prim(_coconut_partial(_token, test, frozenset(expected)))  #599 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(token)  #594 (line in Coconut source)


@_coconut_tco  #602 (line in Coconut source)
def _token(test: _coconut.typing.Callable[[T.Any], Maybe[T.Any]], expected: _Hints, st: _St, idx: int) -> _Reply:  #602 (line in Coconut source)
    _coconut_case_match_to_7 = test(st.inp[idx]) if idx < len(st.inp) else nothing  #603 (line in Coconut source)
    _coconut_case_match_check_7 = False  # type: _coconut.bool  #604 (line in Coconut source)
    if TYPE_CHECKING:  #604 (line in Coconut source)
        _coconut_case_match_to_7_orig = _coconut_case_match_to_7  #604 (line in Coconut source)
        _coconut_match_set_name_x = _coconut_sentinel  #604 (line in Coconut source)
        x = _coconut_sentinel  #604 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_7, Just):  #604 (line in Coconut source)
        _coconut_match_temp_64 = _coconut_match_fields(_coconut_case_match_to_7, Just, 'Just', 1)  #604 (line in Coconut source)
        if _coconut_match_temp_64 is not None:  #604 (line in Coconut source)
            _coconut_match_set_name_x = _coconut_match_temp_64[0]  #604 (line in Coconut source)
            _coconut_case_match_check_7 = True  #604 (line in Coconut source)
    if _coconut_case_match_check_7:  #604 (line in Coconut source)
        x = _coconut_match_set_name_x  #604 (line in Coconut source)
    if _coconut_case_match_check_7 is True:  #604 (line in Coconut source)
        return _Ok(x, idx + 1, st, _no_hints, True)  #604 (line in Coconut source)
    if _coconut_case_match_check_7 is False:  #605 (line in Coconut source)
        if TYPE_CHECKING:  #605 (line in Coconut source)
            _coconut_case_match_to_7 = _coconut_case_match_to_7_orig  #605 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_7, Nothing):  #605 (line in Coconut source)
            _coconut_match_temp_65 = _coconut_match_fields(_coconut_case_match_to_7, Nothing, 'Nothing', 0)  #605 (line in Coconut source)
            if _coconut_match_temp_65 is not None:  #605 (line in Coconut source)
                _coconut_case_match_check_7 = True  #605 (line in Coconut source)
        if _coconut_case_match_check_7 is True:  #605 (line in Coconut source)
            return _coconut_tail_call_of(_failed)(st, idx, Just(_item_at(st, idx)), expected)  #605 (line in Coconut source)


    if _coconut_case_match_check_7 is False:  #603 (line in Coconut source)
        if TYPE_CHECKING:  #603 (line in Coconut source)
            _coconut_case_match_to_7 = _coconut_case_match_to_7_orig  #603 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_7, Just) or _coconut.isinstance(_coconut_case_match_to_7, Nothing):  #603 (line in Coconut source)
                _coconut.match_already_handled()  #603 (line in Coconut source)
            else:  #603 (line in Coconut source)
                _coconut.match_must_be_total(_coconut_case_match_to_7)  #603 (line in Coconut source)
                _coconut.match_unhandled(_coconut_case_match_to_7)  #603 (line in Coconut source)

    raise _coconut_MatchError('return match test(st.inp[idx]) if idx < len(st.inp) else nothing:', _coconut_case_match_to_7)  #603 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_token)  #602 (line in Coconut source)


def satisfy(pred: _coconut.typing.Callable[[T.Any], bool]) -> Parsec[T.Any]:  #608 (line in Coconut source)
    """
    satisfy :: MonadParsec e s m => (Token s -> Bool) -> m (Token s)
    """  #611 (line in Coconut source)
    return _Prim(lambda st, idx: (_Ok(st.inp[idx], idx + 1, st, _no_hints, True) if idx < len(st.inp) and pred(st.inp[idx]) else _failed(st, idx, Just(_item_at(st, idx)), _no_hints)))  #612 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(satisfy)  #608 (line in Coconut source)


def single(tok: T.Any) -> Parsec[T.Any]:  #618 (line in Coconut source)
    """
    single :: MonadParsec e s m => Token s -> m (Token s)
    -- exactly the token tok
    """  #622 (line in Coconut source)
    return _Prim(lambda st, idx: (_Ok(tok, idx + 1, st, _no_hints, True) if idx < len(st.inp) and st.inp[idx] == tok else _failed(st, idx, Just(_item_at(st, idx)), _coconut.frozenset([Tokens(_token_like(st.inp, tok))]))))  #623 (line in Coconut source)


#: anySingle :: MonadParsec e s m => m (Token s)
if not TYPE_CHECKING: _coconut_lazy_annotate_def(single)  #618 (line in Coconut source)


anySingle: Parsec[T.Any] = satisfy(const(True))  #630 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #630 (line in Coconut source)


@_coconut_tco  #633 (line in Coconut source)
def anySingleBut(tok: T.Any) -> Parsec[T.Any]:  #633 (line in Coconut source)
    """
    anySingleBut :: MonadParsec e s m => Token s -> m (Token s)
    """  #636 (line in Coconut source)
    return _coconut_tail_call_of(satisfy)(((lambda _: _ != tok) if TYPE_CHECKING else _coconut_implicit_lambda(lambda _=None: _ != tok)))  #637 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(anySingleBut)  #633 (line in Coconut source)


@_coconut_tco  #640 (line in Coconut source)
def oneOf(toks: T.Any) -> Parsec[T.Any]:  #640 (line in Coconut source)
    """
    oneOf :: (Foldable f, MonadParsec e s m) => f (Token s) -> m (Token s)
    """  #643 (line in Coconut source)
    return _coconut_tail_call_of(satisfy)(((lambda _: _ in toks) if TYPE_CHECKING else _coconut_implicit_lambda(lambda _=None: _ in toks)))  #644 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(oneOf)  #640 (line in Coconut source)


@_coconut_tco  #647 (line in Coconut source)
def noneOf(toks: T.Any) -> Parsec[T.Any]:  #647 (line in Coconut source)
    """
    noneOf :: (Foldable f, MonadParsec e s m) => f (Token s) -> m (Token s)
    """  #650 (line in Coconut source)
    return _coconut_tail_call_of(satisfy)(((lambda _: _ not in toks) if TYPE_CHECKING else _coconut_implicit_lambda(lambda _=None: _ not in toks)))  #651 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(noneOf)  #647 (line in Coconut source)


def tokens(same: _coconut.typing.Callable[[T.Any, T.Any], bool], toks: T.Any) -> Parsec[T.Any]:  #654 (line in Coconut source)
    """
    tokens :: MonadParsec e s m => (Tokens s -> Tokens s -> Bool) -> Tokens s -> m (Tokens s)
    -- as many tokens as toks has, if same(toks, those tokens); it gives the
    --  ones in the input, and never consumes input if it fails
    """  #659 (line in Coconut source)
    return _Prim(_coconut_partial(_tokens, same, toks))  #660 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(tokens)  #654 (line in Coconut source)


def _tokens(same: _coconut.typing.Callable[[T.Any, T.Any], bool], toks: T.Any, st: _St, idx: int) -> _Reply:  #663 (line in Coconut source)
    _coconut_where_end_0 = idx + len(toks)  #673 (line in Coconut source)
    _coconut_where_found_0 = st.inp[idx:_coconut_where_end_0]  #674 (line in Coconut source)


    return (_Ok(_coconut_where_found_0, _coconut_where_end_0, st, _no_hints, _coconut_where_end_0 > idx) if len(_coconut_where_found_0) == len(toks) and same(toks, _coconut_where_found_0) else _failed(st, idx, Just(Tokens(_chunk(st.inp, idx, _coconut_where_end_0)) if len(_coconut_where_found_0) else EndOfInput()), _coconut.frozenset([Tokens(_chunk(toks, 0, len(toks)))])))  #664 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_tokens)  #663 (line in Coconut source)


@_coconut_tco  #664 (line in Coconut source)
def chunk(toks: T.Any) -> Parsec[T.Any]:  #677 (line in Coconut source)
    """
    chunk :: MonadParsec e s m => Tokens s -> m (Tokens s)
    -- exactly the tokens toks
    """  #681 (line in Coconut source)
    return _coconut_tail_call_of(tokens)((_coconut.operator.eq), toks)  #682 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(chunk)  #677 (line in Coconut source)


def takeWhileP(name: Maybe[str], pred: _coconut.typing.Callable[[T.Any], bool]) -> Parsec[T.Any]:  #685 (line in Coconut source)
    """
    takeWhileP :: MonadParsec e s m => Maybe String -> (Token s -> Bool) -> m (Tokens s)
    -- as many tokens as satisfy pred, in one chunk (which is much faster
    --  than many(satisfy(pred))); name is what errors call one of them
    """  #690 (line in Coconut source)
    _coconut_where_hints_0 = _named(name)  #694 (line in Coconut source)


    return _Prim(lambda st, idx: ((lambda end: (_Ok(st.inp[idx:end], end, st, _coconut_where_hints_0, end > idx))))(_span(pred, st.inp, idx)))  #691 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(takeWhileP)  #685 (line in Coconut source)


def takeWhile1P(name: Maybe[str], pred: _coconut.typing.Callable[[T.Any], bool]) -> Parsec[T.Any]:  #697 (line in Coconut source)
    """
    takeWhile1P :: MonadParsec e s m => Maybe String -> (Token s -> Bool) -> m (Tokens s)
    -- like takeWhileP, but fails if there aren't any
    """  #701 (line in Coconut source)
    _coconut_where_hints_1 = _named(name)  #706 (line in Coconut source)


    return _Prim(lambda st, idx: ((lambda end: (_Ok(st.inp[idx:end], end, st, _coconut_where_hints_1, True) if end > idx else _failed(st, idx, Just(_item_at(st, idx)), _coconut_where_hints_1))))(_span(pred, st.inp, idx)))  #702 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(takeWhile1P)  #697 (line in Coconut source)


def takeP(name: Maybe[str], n: int) -> Parsec[T.Any]:  #709 (line in Coconut source)
    """
    takeP :: MonadParsec e s m => Maybe String -> Int -> m (Tokens s)
    -- exactly n tokens, whatever they are
    """  #713 (line in Coconut source)
    _coconut_where_size_0 = max(n, 0)  #718 (line in Coconut source)


    return _Prim(lambda st, idx: (_Ok(st.inp[idx:idx + _coconut_where_size_0], idx + _coconut_where_size_0, st, _no_hints, _coconut_where_size_0 > 0) if idx + _coconut_where_size_0 <= len(st.inp) else _Failed(TrivialError(len(st.inp) + st.shift, Just(EndOfInput()), _named(name)), idx, st, False)))  #714 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(takeP)  #709 (line in Coconut source)


if TYPE_CHECKING:  #721 (line in Coconut source)
    def _named(name: Maybe[str]) -> _Hints:  #721 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #721 (line in Coconut source)
else:  #721 (line in Coconut source)
    @_coconut_match_params('1 name', {"name": 'Maybe[str]', "return": '_Hints'})  #721 (line in Coconut source)
    def _named(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #721 (line in Coconut source)

        _coconut_match_check_3 = False  # type: _coconut.bool  #721 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #721 (line in Coconut source)

        if TYPE_CHECKING:  #721 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #721 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #721 (line in Coconut source)
        if not _coconut_match_check_3:  #723 (line in Coconut source)
            if TYPE_CHECKING:  #723 (line in Coconut source)
                _coconut_match_set_name_name = _coconut_sentinel  #723 (line in Coconut source)
                name = _coconut_sentinel  #723 (line in Coconut source)
            if _coconut_match_args_len == 1:  #723 (line in Coconut source)
                _coconut_match_temp_66 = _coconut_match_args[0]  #723 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_66, Just):  #723 (line in Coconut source)
                    _coconut_match_temp_67 = _coconut_match_fields(_coconut_match_temp_66, Just, 'Just', 1)  #723 (line in Coconut source)
                    if _coconut_match_temp_67 is not None:  #723 (line in Coconut source)
                        _coconut_match_set_name_name = _coconut_match_temp_67[0]  #723 (line in Coconut source)
                        if not _coconut_match_kwargs:  #723 (line in Coconut source)
                            _coconut_match_check_3 = True  #723 (line in Coconut source)
            if _coconut_match_check_3:  #723 (line in Coconut source)
                name = _coconut_match_set_name_name  #723 (line in Coconut source)
                if name:  #723 (line in Coconut source)

                    return _coconut.frozenset([Label(name)])  #723 (line in Coconut source)
                else:  #723 (line in Coconut source)
                    _coconut_match_check_3 = False  #723 (line in Coconut source)

        if not _coconut_match_check_3:  #724 (line in Coconut source)
            if TYPE_CHECKING:  #724 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #724 (line in Coconut source)
            if _coconut_match_args_len == 1:  #724 (line in Coconut source)
                if not _coconut_match_kwargs:  #724 (line in Coconut source)
                    _coconut_match_check_3 = True  #724 (line in Coconut source)
            if _coconut_match_check_3:  #724 (line in Coconut source)

                return _no_hints  #724 (line in Coconut source)


#: takeRest :: MonadParsec e s m => m (Tokens s)
#: -- the rest of the input

        if _coconut_match_check_3 is False:  #721 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _named:', _coconut_match_args)  #721 (line in Coconut source)




takeRest: Parsec[T.Any] = takeWhileP(nothing, const(True))  #729 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #729 (line in Coconut source)

#: atEnd :: MonadParsec e s m => m Bool
atEnd: Parsec[bool] = _Prim(lambda st, idx: _Ok(idx >= len(st.inp), idx, st, _no_hints, False))  #732 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #732 (line in Coconut source)


# The parser's state:


@_coconut_tco  #738 (line in Coconut source)
def _state(st: _St, idx: int) -> State:  #738 (line in Coconut source)
    return _coconut_tail_call_of(State)(st.inp[idx:], idx + st.shift, _pos_state(st.source), st.errors)  #739 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_state)  #738 (line in Coconut source)


def _from_state(state: State) -> _St:  #742 (line in Coconut source)
    return _St(state.stateInput, state.stateOffset, _source(state.statePosState), list(state.stateParseErrors))  #743 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_from_state)  #742 (line in Coconut source)


_coconut_typevar_A_14 = _coconut.typing.TypeVar("_coconut_typevar_A_14", infer_variance=True)  #746 (line in Coconut source)

def _query(func: _coconut.typing.Callable[[_St, int], _coconut_typevar_A_14]) -> Parsec[_coconut_typevar_A_14]:  #746 (line in Coconut source)
    return _Prim(lambda st, idx: _Ok(func(st, idx), idx, st, _no_hints, False))  #747 (line in Coconut source)


#: getParserState :: MonadParsec e s m => m (State s e)
if not TYPE_CHECKING: _coconut_lazy_annotate_def(_query)  #746 (line in Coconut source)


getParserState: Parsec[State] = _query(_state)  #751 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #751 (line in Coconut source)

#: getInput :: MonadParsec e s m => m s
#: -- the rest of the input
getInput: Parsec[T.Any] = _query(lambda st, idx: st.inp[idx:])  #755 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #755 (line in Coconut source)

#: getOffset :: MonadParsec e s m => m Int
#: -- how many tokens have been parsed (much faster than getSourcePos)
getOffset: Parsec[int] = _query(lambda st, idx: idx + st.shift)  #759 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #759 (line in Coconut source)

_errors: Parsec[T.List[ParseError]] = _query(lambda st, _: st.errors)  #761 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #761 (line in Coconut source)


def _set_errors(errors: T.List[ParseError]) -> Parsec[Unit]:  #764 (line in Coconut source)
    return _Prim(lambda st, idx: _Ok((), idx, st._replace(errors=errors), _no_hints, False))  #765 (line in Coconut source)


#: getSourcePos :: MonadParsec e s m => m SourcePos
#: -- the current line and column (which takes time to find)
if not TYPE_CHECKING: _coconut_lazy_annotate_def(_set_errors)  #764 (line in Coconut source)


getSourcePos: Parsec[SourcePos] = _Prim(lambda st, idx: ((lambda source: _Ok(source.pos, idx, st._replace(source=source), _no_hints, False)))(_move_to(idx + st.shift, st.source)))  #770 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #770 (line in Coconut source)


def updateParserState(func: _coconut.typing.Callable[[State], State]) -> Parsec[Unit]:  #775 (line in Coconut source)
    """
    updateParserState :: MonadParsec e s m => (State s e -> State s e) -> m ()
    """  #778 (line in Coconut source)
    return _Prim(lambda st, idx: _Ok((), 0, _from_state(func(_state(st, idx))), _no_hints, False))  #779 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(updateParserState)  #775 (line in Coconut source)


@_coconut_tco  #782 (line in Coconut source)
def setParserState(state: State) -> Parsec[Unit]:  #782 (line in Coconut source)
    """
    setParserState :: MonadParsec e s m => State s e -> m ()
    """  #785 (line in Coconut source)
    return _coconut_tail_call_of(updateParserState)(const(state))  #786 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(setParserState)  #782 (line in Coconut source)


def setInput(inp: T.Any) -> Parsec[Unit]:  #789 (line in Coconut source)
    """
    setInput :: MonadParsec e s m => s -> m ()
    -- goes on with inp in place of the rest of the input
    """  #793 (line in Coconut source)
    return _Prim(lambda st, idx: _Ok((), 0, st._replace(inp=inp, shift=idx + st.shift), _no_hints, False))  #794 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(setInput)  #789 (line in Coconut source)


def setOffset(offset: int) -> Parsec[Unit]:  #797 (line in Coconut source)
    """
    setOffset :: MonadParsec e s m => Int -> m ()
    """  #800 (line in Coconut source)
    return _Prim(lambda st, idx: _Ok((), idx, st._replace(shift=offset - idx), _no_hints, False))  #801 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(setOffset)  #797 (line in Coconut source)


_coconut_typevar_A_15 = _coconut.typing.TypeVar("_coconut_typevar_A_15", infer_variance=True)  #804 (line in Coconut source)

@_coconut_tco  #804 (line in Coconut source)
def match_(p: Parsec[_coconut_typevar_A_15]) -> Parsec[(_coconut.typing.Tuple[T.Any, _coconut_typevar_A_15])]:  #804 (line in Coconut source)
    """
    match :: MonadParsec e s m => m a -> m (Tokens s, a)
    -- p's result, along with the part of the input that it parsed
    """  #808 (line in Coconut source)
    if TYPE_CHECKING:  #809 (line in Coconut source)
        _coconut_lambda_0 = (lambda _coconut_lambda_arg_0: ([((asParsec(p).__bind__(lambda x: getOffset.__fmap__(lambda end: (inp[start:start + end - offset], x))))) for [inp, start, offset] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #809 (line in Coconut source)
    else:  #809 (line in Coconut source)
        @_coconut_tco  #809 (line in Coconut source)
        @_coconut_match_params('1 _coconut_match_arg_0')  #809 (line in Coconut source)
        def _coconut_lambda_0(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #809 (line in Coconut source)
            _coconut_match_check_4 = False  #809 (line in Coconut source)
            if TYPE_CHECKING:  #809 (line in Coconut source)
                _coconut_match_set_name_inp = _coconut_sentinel  #809 (line in Coconut source)
                _coconut_match_set_name_start = _coconut_sentinel  #809 (line in Coconut source)
                _coconut_match_set_name_offset = _coconut_sentinel  #809 (line in Coconut source)
                inp = _coconut_sentinel  #809 (line in Coconut source)
                start = _coconut_sentinel  #809 (line in Coconut source)
                offset = _coconut_sentinel  #809 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #809 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #809 (line in Coconut source)
            if _coconut_match_args_len == 1:  #809 (line in Coconut source)
                _coconut_match_temp_68 = _coconut_match_args[0]  #809 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_68, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_68, _coconut.list) or _coconut.isinstance(_coconut_match_temp_68, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_68) == 3):  #809 (line in Coconut source)
                    _coconut_match_set_name_inp = _coconut_match_temp_68[0]  #809 (line in Coconut source)
                    _coconut_match_set_name_start = _coconut_match_temp_68[1]  #809 (line in Coconut source)
                    _coconut_match_set_name_offset = _coconut_match_temp_68[2]  #809 (line in Coconut source)
                    if not _coconut_match_kwargs:  #809 (line in Coconut source)
                        _coconut_match_check_4 = True  #809 (line in Coconut source)
            if _coconut_match_check_4:  #809 (line in Coconut source)
                inp = _coconut_match_set_name_inp  #809 (line in Coconut source)
                start = _coconut_match_set_name_start  #809 (line in Coconut source)
                offset = _coconut_match_set_name_offset  #809 (line in Coconut source)
            if _coconut_match_check_4 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_68, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_68, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_68, _coconut.str_like_types)):  #809 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'_query((st, idx) => (st.inp, idx, idx + st.shift)).__bind__(def ((inp, start, offset)) => (\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #809 (line in Coconut source)
            if _coconut_match_check_4 is False:  #809 (line in Coconut source)
                raise _coconut_FunctionMatchError('_query((st, idx) => (st.inp, idx, idx + st.shift)).__bind__(def ((inp, start, offset)) => (', _coconut_match_args)  #809 (line in Coconut source)
            return _coconut_tail_call_of(asParsec(p).__bind__)(lambda x: getOffset.__fmap__(lambda end: (inp[start:start + end - offset], x)))  #809 (line in Coconut source)

    return _coconut_tail_call_of(_query(lambda st, idx: (st.inp, idx, idx + st.shift)).__bind__)(((lambda _coconut_lambda_arg_0: ([((asParsec(p).__bind__(lambda x: getOffset.__fmap__(lambda end: (inp[start:start + end - offset], x))))) for [inp, start, offset] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_0))  #809 (line in Coconut source)


# Control.Monad.Combinators, with the types that they have for Parsec:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(match_)  #804 (line in Coconut source)


_coconut_typevar_A_16 = _coconut.typing.TypeVar("_coconut_typevar_A_16", infer_variance=True)  #817 (line in Coconut source)

def many(p: Parsec[_coconut_typevar_A_16]) -> Parsec[T.List[_coconut_typevar_A_16]]:  #817 (line in Coconut source)
    """
    many :: Parsec e s a -> Parsec e s [a]
    -- p zero or more times (p must consume input when it succeeds)
    """  #821 (line in Coconut source)
    return _Many(asParsec(p))  #822 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(many)  #817 (line in Coconut source)


_coconut_typevar_A_17 = _coconut.typing.TypeVar("_coconut_typevar_A_17", infer_variance=True)  #825 (line in Coconut source)

@_coconut_tco  #825 (line in Coconut source)
def some(p: Parsec[_coconut_typevar_A_17]) -> Parsec[T.List[_coconut_typevar_A_17]]:  #825 (line in Coconut source)
    """
    some :: Parsec e s a -> Parsec e s [a]
    -- p one or more times
    """  #829 (line in Coconut source)
    return _coconut_tail_call_of(asParsec(p).__bind__)(lambda x: many(p).__fmap__(lambda xs: [x,] + xs))  #830 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(some)  #825 (line in Coconut source)


_coconut_typevar_A_18 = _coconut.typing.TypeVar("_coconut_typevar_A_18", infer_variance=True)  #833 (line in Coconut source)

@_coconut_tco  #833 (line in Coconut source)
def optional(p: Parsec[_coconut_typevar_A_18]) -> Parsec[Maybe[_coconut_typevar_A_18]]:  #833 (line in Coconut source)
    """
    optional :: Parsec e s a -> Parsec e s (Maybe a)
    """  #836 (line in Coconut source)
    return _coconut_tail_call_of(_C.optional)(asParsec(p))  #837 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(optional)  #833 (line in Coconut source)


_coconut_typevar_A_19 = _coconut.typing.TypeVar("_coconut_typevar_A_19", infer_variance=True)  #840 (line in Coconut source)
_coconut_typevar_B_4 = _coconut.typing.TypeVar("_coconut_typevar_B_4", infer_variance=True)  #840 (line in Coconut source)

def option(x: _coconut_typevar_A_19, p: Parsec[_coconut_typevar_B_4]) -> Parsec[_coconut.typing.Union[_coconut_typevar_A_19, _coconut_typevar_B_4]]:  #840 (line in Coconut source)
    """
    option :: a -> Parsec e s a -> Parsec e s a
    -- p, or x if it fails without consuming input
    """  #844 (line in Coconut source)
    return _Alt(asParsec(p), _Pure(x))  #845 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(option)  #840 (line in Coconut source)


_coconut_typevar_A_20 = _coconut.typing.TypeVar("_coconut_typevar_A_20", infer_variance=True)  #848 (line in Coconut source)

@_coconut_tco  #848 (line in Coconut source)
def choice(ps: _coconut.typing.Iterable[Parsec[_coconut_typevar_A_20]]) -> Parsec[_coconut_typevar_A_20]:  #848 (line in Coconut source)
    """
    choice :: Foldable f => f (Parsec e s a) -> Parsec e s a
    """  #851 (line in Coconut source)
    return _coconut_tail_call_of(asParsec)(_C.choice(ps))  #852 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(choice)  #848 (line in Coconut source)


_coconut_typevar_A_21 = _coconut.typing.TypeVar("_coconut_typevar_A_21", infer_variance=True)  #855 (line in Coconut source)

@_coconut_tco  #855 (line in Coconut source)
def between(open: Parsec[T.Any], close: Parsec[T.Any], p: Parsec[_coconut_typevar_A_21]) -> Parsec[_coconut_typevar_A_21]:  #855 (line in Coconut source)
    """
    between :: Parsec e s open -> Parsec e s close -> Parsec e s a -> Parsec e s a
    """  #858 (line in Coconut source)
    return _coconut_tail_call_of(_C.between)(asParsec(open), asParsec(close), asParsec(p))  #859 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(between)  #855 (line in Coconut source)


_coconut_typevar_A_22 = _coconut.typing.TypeVar("_coconut_typevar_A_22", infer_variance=True)  #862 (line in Coconut source)
_coconut_typevar_B_5 = _coconut.typing.TypeVar("_coconut_typevar_B_5", infer_variance=True)  #862 (line in Coconut source)

@_coconut_tco  #862 (line in Coconut source)
def eitherP(p: Parsec[_coconut_typevar_A_22], q: Parsec[_coconut_typevar_B_5]) -> Parsec[Either[_coconut_typevar_A_22, _coconut_typevar_B_5]]:  #862 (line in Coconut source)
    """
    eitherP :: Parsec e s a -> Parsec e s b -> Parsec e s (Either a b)
    """  #865 (line in Coconut source)
    return _coconut_tail_call_of(_C.eitherP)(asParsec(p), asParsec(q))  #866 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(eitherP)  #862 (line in Coconut source)


_coconut_typevar_A_23 = _coconut.typing.TypeVar("_coconut_typevar_A_23", infer_variance=True)  #869 (line in Coconut source)

@_coconut_tco  #869 (line in Coconut source)
def count(n: int, p: Parsec[_coconut_typevar_A_23]) -> Parsec[T.List[_coconut_typevar_A_23]]:  #869 (line in Coconut source)
    """
    count :: Int -> Parsec e s a -> Parsec e s [a]
    -- p exactly n times
    """  #873 (line in Coconut source)
    return _coconut_tail_call_of(asParsec)(_C.count(n, asParsec(p)))  #874 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(count)  #869 (line in Coconut source)


_coconut_typevar_A_24 = _coconut.typing.TypeVar("_coconut_typevar_A_24", infer_variance=True)  #877 (line in Coconut source)

@_coconut_tco  #877 (line in Coconut source)
def count_(least: int, most: int, p: Parsec[_coconut_typevar_A_24]) -> Parsec[T.List[_coconut_typevar_A_24]]:  #877 (line in Coconut source)
    """
    count' :: Int -> Int -> Parsec e s a -> Parsec e s [a]
    -- p from least to most times
    """  #881 (line in Coconut source)
    return _coconut_tail_call_of(asParsec)(_C.count_(least, most, asParsec(p)))  #882 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(count_)  #877 (line in Coconut source)


_coconut_typevar_A_25 = _coconut.typing.TypeVar("_coconut_typevar_A_25", infer_variance=True)  #885 (line in Coconut source)

@_coconut_tco  #885 (line in Coconut source)
def sepBy(p: Parsec[_coconut_typevar_A_25], sep: Parsec[T.Any]) -> Parsec[T.List[_coconut_typevar_A_25]]:  #885 (line in Coconut source)
    """
    sepBy :: Parsec e s a -> Parsec e s sep -> Parsec e s [a]
    """  #888 (line in Coconut source)
    return _coconut_tail_call_of(_C.sepBy)(asParsec(p), asParsec(sep))  #889 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(sepBy)  #885 (line in Coconut source)


_coconut_typevar_A_26 = _coconut.typing.TypeVar("_coconut_typevar_A_26", infer_variance=True)  #892 (line in Coconut source)

@_coconut_tco  #892 (line in Coconut source)
def sepBy1(p: Parsec[_coconut_typevar_A_26], sep: Parsec[T.Any]) -> Parsec[T.List[_coconut_typevar_A_26]]:  #892 (line in Coconut source)
    """
    sepBy1 :: Parsec e s a -> Parsec e s sep -> Parsec e s [a]
    """  #895 (line in Coconut source)
    return _coconut_tail_call_of(_C.sepBy1)(asParsec(p), asParsec(sep))  #896 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(sepBy1)  #892 (line in Coconut source)


_coconut_typevar_A_27 = _coconut.typing.TypeVar("_coconut_typevar_A_27", infer_variance=True)  #899 (line in Coconut source)

@_coconut_tco  #899 (line in Coconut source)
def endBy(p: Parsec[_coconut_typevar_A_27], sep: Parsec[T.Any]) -> Parsec[T.List[_coconut_typevar_A_27]]:  #899 (line in Coconut source)
    """
    endBy :: Parsec e s a -> Parsec e s sep -> Parsec e s [a]
    """  #902 (line in Coconut source)
    return _coconut_tail_call_of(_C.endBy)(asParsec(p), asParsec(sep))  #903 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(endBy)  #899 (line in Coconut source)


_coconut_typevar_A_28 = _coconut.typing.TypeVar("_coconut_typevar_A_28", infer_variance=True)  #906 (line in Coconut source)

@_coconut_tco  #906 (line in Coconut source)
def endBy1(p: Parsec[_coconut_typevar_A_28], sep: Parsec[T.Any]) -> Parsec[T.List[_coconut_typevar_A_28]]:  #906 (line in Coconut source)
    """
    endBy1 :: Parsec e s a -> Parsec e s sep -> Parsec e s [a]
    """  #909 (line in Coconut source)
    return _coconut_tail_call_of(_C.endBy1)(asParsec(p), asParsec(sep))  #910 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(endBy1)  #906 (line in Coconut source)


_coconut_typevar_A_29 = _coconut.typing.TypeVar("_coconut_typevar_A_29", infer_variance=True)  #913 (line in Coconut source)

@_coconut_tco  #913 (line in Coconut source)
def sepEndBy(p: Parsec[_coconut_typevar_A_29], sep: Parsec[T.Any]) -> Parsec[T.List[_coconut_typevar_A_29]]:  #913 (line in Coconut source)
    """
    sepEndBy :: Parsec e s a -> Parsec e s sep -> Parsec e s [a]
    -- separated by sep, optionally ending with it
    """  #917 (line in Coconut source)
    return _coconut_tail_call_of(_C.sepEndBy)(asParsec(p), asParsec(sep))  #918 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(sepEndBy)  #913 (line in Coconut source)


_coconut_typevar_A_30 = _coconut.typing.TypeVar("_coconut_typevar_A_30", infer_variance=True)  #921 (line in Coconut source)

@_coconut_tco  #921 (line in Coconut source)
def sepEndBy1(p: Parsec[_coconut_typevar_A_30], sep: Parsec[T.Any]) -> Parsec[T.List[_coconut_typevar_A_30]]:  #921 (line in Coconut source)
    """
    sepEndBy1 :: Parsec e s a -> Parsec e s sep -> Parsec e s [a]
    """  #924 (line in Coconut source)
    return _coconut_tail_call_of(_C.sepEndBy1)(asParsec(p), asParsec(sep))  #925 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(sepEndBy1)  #921 (line in Coconut source)


_coconut_typevar_A_31 = _coconut.typing.TypeVar("_coconut_typevar_A_31", infer_variance=True)  #928 (line in Coconut source)

@_coconut_tco  #928 (line in Coconut source)
def manyTill(p: Parsec[_coconut_typevar_A_31], end: Parsec[T.Any]) -> Parsec[T.List[_coconut_typevar_A_31]]:  #928 (line in Coconut source)
    """
    manyTill :: Parsec e s a -> Parsec e s end -> Parsec e s [a]
    -- p until end succeeds
    """  #932 (line in Coconut source)
    return _coconut_tail_call_of(_C.manyTill)(asParsec(p), asParsec(end))  #933 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(manyTill)  #928 (line in Coconut source)


_coconut_typevar_A_32 = _coconut.typing.TypeVar("_coconut_typevar_A_32", infer_variance=True)  #936 (line in Coconut source)
_coconut_typevar_B_6 = _coconut.typing.TypeVar("_coconut_typevar_B_6", infer_variance=True)  #936 (line in Coconut source)

@_coconut_tco  #936 (line in Coconut source)
def manyTill_(p: Parsec[_coconut_typevar_A_32], end: Parsec[_coconut_typevar_B_6]) -> Parsec[(_coconut.typing.Tuple[T.List[_coconut_typevar_A_32], _coconut_typevar_B_6])]:  #936 (line in Coconut source)
    """
    manyTill_ :: Parsec e s a -> Parsec e s end -> Parsec e s ([a], end)
    """  #939 (line in Coconut source)
    return _coconut_tail_call_of(_C.manyTill_)(asParsec(p), asParsec(end))  #940 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(manyTill_)  #936 (line in Coconut source)


_coconut_typevar_A_33 = _coconut.typing.TypeVar("_coconut_typevar_A_33", infer_variance=True)  #943 (line in Coconut source)

@_coconut_tco  #943 (line in Coconut source)
def someTill(p: Parsec[_coconut_typevar_A_33], end: Parsec[T.Any]) -> Parsec[T.List[_coconut_typevar_A_33]]:  #943 (line in Coconut source)
    """
    someTill :: Parsec e s a -> Parsec e s end -> Parsec e s [a]
    """  #946 (line in Coconut source)
    return _coconut_tail_call_of(_C.someTill)(asParsec(p), asParsec(end))  #947 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(someTill)  #943 (line in Coconut source)


_coconut_typevar_A_34 = _coconut.typing.TypeVar("_coconut_typevar_A_34", infer_variance=True)  #950 (line in Coconut source)
_coconut_typevar_B_7 = _coconut.typing.TypeVar("_coconut_typevar_B_7", infer_variance=True)  #950 (line in Coconut source)

@_coconut_tco  #950 (line in Coconut source)
def someTill_(p: Parsec[_coconut_typevar_A_34], end: Parsec[_coconut_typevar_B_7]) -> Parsec[(_coconut.typing.Tuple[T.List[_coconut_typevar_A_34], _coconut_typevar_B_7])]:  #950 (line in Coconut source)
    """
    someTill_ :: Parsec e s a -> Parsec e s end -> Parsec e s ([a], end)
    """  #953 (line in Coconut source)
    return _coconut_tail_call_of(_C.someTill_)(asParsec(p), asParsec(end))  #954 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(someTill_)  #950 (line in Coconut source)


@_coconut_tco  #957 (line in Coconut source)
def skipMany(p: Parsec[T.Any]) -> Parsec[Unit]:  #957 (line in Coconut source)
    """
    skipMany :: Parsec e s a -> Parsec e s ()
    """  #960 (line in Coconut source)
    return _coconut_tail_call_of(_C.skipMany)(asParsec(p))  #961 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(skipMany)  #957 (line in Coconut source)


@_coconut_tco  #964 (line in Coconut source)
def skipSome(p: Parsec[T.Any]) -> Parsec[Unit]:  #964 (line in Coconut source)
    """
    skipSome :: Parsec e s a -> Parsec e s ()
    """  #967 (line in Coconut source)
    return _coconut_tail_call_of(_C.skipSome)(asParsec(p))  #968 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(skipSome)  #964 (line in Coconut source)


@_coconut_tco  #971 (line in Coconut source)
def skipCount(n: int, p: Parsec[T.Any]) -> Parsec[Unit]:  #971 (line in Coconut source)
    """
    skipCount :: Int -> Parsec e s a -> Parsec e s ()
    """  #974 (line in Coconut source)
    return _coconut_tail_call_of(asParsec)(_C.skipCount(n, asParsec(p)))  #975 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(skipCount)  #971 (line in Coconut source)


_coconut_typevar_B_8 = _coconut.typing.TypeVar("_coconut_typevar_B_8", infer_variance=True)  #978 (line in Coconut source)

@_coconut_tco  #978 (line in Coconut source)
def skipManyTill(p: Parsec[T.Any], end: Parsec[_coconut_typevar_B_8]) -> Parsec[_coconut_typevar_B_8]:  #978 (line in Coconut source)
    """
    skipManyTill :: Parsec e s a -> Parsec e s end -> Parsec e s end
    -- p until end succeeds, giving end's result
    """  #982 (line in Coconut source)
    return _coconut_tail_call_of(_C.skipManyTill)(asParsec(p), asParsec(end))  #983 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(skipManyTill)  #978 (line in Coconut source)


_coconut_typevar_B_9 = _coconut.typing.TypeVar("_coconut_typevar_B_9", infer_variance=True)  #986 (line in Coconut source)

@_coconut_tco  #986 (line in Coconut source)
def skipSomeTill(p: Parsec[T.Any], end: Parsec[_coconut_typevar_B_9]) -> Parsec[_coconut_typevar_B_9]:  #986 (line in Coconut source)
    """
    skipSomeTill :: Parsec e s a -> Parsec e s end -> Parsec e s end
    """  #989 (line in Coconut source)
    return _coconut_tail_call_of(_C.skipSomeTill)(asParsec(p), asParsec(end))  #990 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(skipSomeTill)  #986 (line in Coconut source)


__all__ = ["tokens", "Parsec", "asParsec", "lazy", "runParser", "parse", "runParser_", "parseMaybe", "parseTest", "parseError", "failure", "fancyFailure", "unexpected", "customFailure", "region", "registerParseError", "registerFailure", "registerFancyFailure", "label", "hidden", "try_", "lookAhead", "notFollowedBy", "withRecovery", "observing", "eof", "token", "satisfy", "single", "anySingle", "anySingleBut", "oneOf", "noneOf", "chunk", "takeWhileP", "takeWhile1P", "takeP", "takeRest", "atEnd", "getParserState", "getInput", "getOffset", "getSourcePos", "updateParserState", "setParserState", "setInput", "setOffset", "match_", "many", "some", "optional", "option", "choice", "between", "eitherP", "count", "count_", "sepBy", "sepBy1", "endBy", "endBy1", "sepEndBy", "sepEndBy1", "manyTill", "manyTill_", "someTill", "someTill_", "skipMany", "skipSome", "skipCount", "skipManyTill", "skipSomeTill", "_coconut_op_U3c_U3f_U3e"]  #993 (line in Coconut source)

__all__.extend(_Pos.__all__)  # NOQA (re-exported; pyright reads this form)  #1069 (line in Coconut source)
__all__.extend(_State_.__all__)  # NOQA  #1070 (line in Coconut source)
__all__.extend(_Stream.__all__)  # NOQA  #1071 (line in Coconut source)
__all__.extend(_Error_.__all__)  # NOQA  #1072 (line in Coconut source)
