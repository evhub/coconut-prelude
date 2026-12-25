#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x63e507ed

# Compiled with Coconut version 3.4.0-post_dev57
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
    _coconut_header_info = ('3.4.0-post_dev57', '39', True)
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
if TYPE_CHECKING:
    from __coconut__ import TYPE_CHECKING, Expected, reduce, takewhile, dropwhile, tee, makedata, derive_data_methods, consume, process_map, thread_map, addpattern, recursive_generator, starmap, reiterable, scan, groupsof, memoize, zip_longest, override, flatten, ident, call, safe_call, flip, const, lift, lift_apart, all_equal, collectby, mapreduce, multi_enumerate, cartesian_product, multiset, frozendict, sentinel, cycle, iterate, unfold, windowsof, and_then, and_then_await, async_map, py_bytes, py_chr, py_dict, py_hex, py_input, py_int, py_map, py_object, py_oct, py_open, py_print, py_range, py_str, py_super, py_zip, py_filter, py_reversed, py_enumerate, py_repr, py_breakpoint, py_min, py_max, MatchError, CoconutWarning, MYPY, enumerate, filter, map, max, min, reversed, zip, concurrent_map, datamaker, of, parallel_map, prepattern, recursive_iterator  # pyright: ignore[reportAssignmentType]
else:
    from __coconut__ import *
from __coconut__ import _coconut_tail_call_of, _coconut_tco, _coconut_async_yield_from, _coconut_async_gen_return, _coconut_returning_async_gen, _coconut_except_star, _namedtuple_of, _coconut, _coconut_Expected, _coconut_MatchError, _coconut_SupportsAdd, _coconut_SupportsMinus, _coconut_SupportsMul, _coconut_SupportsPow, _coconut_SupportsTruediv, _coconut_SupportsFloordiv, _coconut_SupportsMod, _coconut_SupportsAnd, _coconut_SupportsXor, _coconut_SupportsOr, _coconut_SupportsLshift, _coconut_SupportsRshift, _coconut_SupportsMatmul, _coconut_SupportsInv, _coconut_SupportsLt, _coconut_SupportsLe, _coconut_SupportsGt, _coconut_SupportsGe, _coconut_StdlibProtocol, _coconut_iter_getitem, _coconut_base_compose, _coconut_forward_compose, _coconut_back_compose, _coconut_forward_star_compose, _coconut_back_star_compose, _coconut_forward_dubstar_compose, _coconut_back_dubstar_compose, _coconut_pipe, _coconut_star_pipe, _coconut_dubstar_pipe, _coconut_back_pipe, _coconut_back_star_pipe, _coconut_back_dubstar_pipe, _coconut_none_pipe, _coconut_none_star_pipe, _coconut_none_dubstar_pipe, _coconut_bool_and, _coconut_bool_or, _coconut_none_coalesce, _coconut_minus, _coconut_map, _coconut_partial, _coconut_lambda_partial, _coconut_builtin_partial, _coconut_left_section, _coconut_complex_partial, _coconut_get_function_match_error, _coconut_pattern_calls, _coconut_base_pattern_func, _coconut_addpattern, _coconut_sentinel, _coconut_assert, _coconut_raise, _coconut_mark_as_match, _coconut_mark_new_as_match, _coconut_match_params, _coconut_new_match_params, _coconut_gen_return, _coconut_returning_gen, _coconut_reiterable, _coconut_self_match_types, _coconut_self_match, _coconut_match_iterators, _coconut_pattern_call_args, _coconut_caught, _coconut_except_if, _coconut_is_data_type, _coconut_match_fields, _coconut_match_data_fields, _coconut_matched_fields, _coconut_tuple_getitem, _coconut_tuple_len, _coconut_fields_eq, _coconut_fields_hash, _coconut_all_fields, _coconut_dict_merge, _coconut_exec, _coconut_comma_op, _coconut_chain_op, _coconut_data_reduce, _coconut_arr_concat_op, _coconut_mk_anon_namedtuple, _coconut_mk_dict, _coconut_matmul, _coconut_py_str, _coconut_flatten, _coconut_multiset, _coconut_frozendict, _coconut_back_none_pipe, _coconut_back_none_star_pipe, _coconut_back_none_dubstar_pipe, _coconut_forward_none_compose, _coconut_back_none_compose, _coconut_forward_none_star_compose, _coconut_back_none_star_compose, _coconut_forward_none_dubstar_compose, _coconut_back_none_dubstar_compose, _coconut_call_or_coefficient, _coconut_in, _coconut_not_in, _coconut_attritemgetter, _coconut_if_op, _coconut_CoconutWarning, _coconut_lazy_module, _coconut_lazy_get, _coconut_type, _coconut_assert_msg, _coconut_eager_thunk, _coconut_update, _coconut_updater, _coconut_update_target, _coconut_match_signature, _coconut_implicit_lambda, _coconut_lazy_annotate_def, _coconut_lazy_annotate_namespace, _coconut_type_alias, _coconut_star_import, _coconut_header_vars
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
        raise _coconut.missing_package(_coconut_imp_err)  #59 (line in Coconut source)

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
_coconut_star_import_0 = _coconut_star_import(_coconut.globals(), "prelude.Text.Megaparsec.Pos")  # NOQA (re-exported)  #85 (line in Coconut source)
from prelude.Text.Megaparsec.Pos import *  # NOQA (re-exported)  #85 (line in Coconut source)
_coconut_star_import_0.finish()  # NOQA (re-exported)  #85 (line in Coconut source)
_coconut_star_import_1 = _coconut_star_import(_coconut.globals(), "prelude.Text.Megaparsec.State")  # NOQA (re-exported)  #86 (line in Coconut source)
from prelude.Text.Megaparsec.State import *  # NOQA (re-exported)  #86 (line in Coconut source)
_coconut_star_import_1.finish()  # NOQA (re-exported)  #86 (line in Coconut source)
_coconut_star_import_2 = _coconut_star_import(_coconut.globals(), "prelude.Text.Megaparsec.Stream")  # NOQA (re-exported)  #87 (line in Coconut source)
from prelude.Text.Megaparsec.Stream import *  # NOQA (re-exported)  #87 (line in Coconut source)
_coconut_star_import_2.finish()  # NOQA (re-exported)  #87 (line in Coconut source)
from prelude.Text.Megaparsec.Stream import _Source  #88 (line in Coconut source)
from prelude.Text.Megaparsec.Stream import _source  #88 (line in Coconut source)
from prelude.Text.Megaparsec.Stream import _pos_state  #88 (line in Coconut source)
from prelude.Text.Megaparsec.Stream import _move_to  #88 (line in Coconut source)
from prelude.Text.Megaparsec.Stream import _span  #88 (line in Coconut source)
_coconut_star_import_3 = _coconut_star_import(_coconut.globals(), "prelude.Text.Megaparsec.Error")  # NOQA (re-exported)  #89 (line in Coconut source)
from prelude.Text.Megaparsec.Error import *  # NOQA (re-exported)  #89 (line in Coconut source)
_coconut_star_import_3.finish()  # NOQA (re-exported)  #89 (line in Coconut source)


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


class _St(_coconut.NamedTuple("_St", [("inp", 'T.Any'), ("shift", 'int'), ("source", '_Source'), ("errors", 'T.Any')])):  #103 (line in Coconut source)
    __slots__ = ()  #103 (line in Coconut source)
    _coconut_is_data = True  #103 (line in Coconut source)
    __match_args__ = ('inp', 'shift', 'source', 'errors')  #103 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #103 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #103 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #103 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #103 (line in Coconut source)
    def __eq__(self, other):  #103 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #103 (line in Coconut source)
    def __hash__(self):  #103 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #103 (line in Coconut source)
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
if not TYPE_CHECKING: _coconut_union__Reply = _coconut.class_named(_coconut_py_str('_Reply'))(_coconut_union__Reply)  #106 (line in Coconut source)
class _Ok(_coconut_union__Reply, _coconut.NamedTuple("_Ok", [("value", 'T.Any'), ("index", 'int'), ("state", '_St'), ("hints", '_Hints'), ("consumed", 'bool')]), _coconut.union_variant):  #107 (line in Coconut source)
    __slots__ = ()  #107 (line in Coconut source)
    _coconut_is_data = True  #107 (line in Coconut source)
    __match_args__ = ('value', 'index', 'state', 'hints', 'consumed')  #107 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #107 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #107 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #107 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #107 (line in Coconut source)
    def __eq__(self, other):  #107 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #107 (line in Coconut source)
    def __hash__(self):  #107 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #107 (line in Coconut source)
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
class _Failed(_coconut_union__Reply, _coconut.NamedTuple("_Failed", [("err", 'ParseError'), ("index", 'int'), ("state", '_St'), ("consumed", 'bool')]), _coconut.union_variant):  #108 (line in Coconut source)
    __slots__ = ()  #108 (line in Coconut source)
    _coconut_is_data = True  #108 (line in Coconut source)
    __match_args__ = ('err', 'index', 'state', 'consumed')  #108 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #108 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #108 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #108 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #108 (line in Coconut source)
    def __eq__(self, other):  #108 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #108 (line in Coconut source)
    def __hash__(self):  #108 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #108 (line in Coconut source)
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


    def __alt__(self: _coconut.typing.Union[_Prim[_coconut_typevar_A_0], _Pure[_coconut_typevar_A_0], _Lazy[_coconut_typevar_A_0], _Map[_coconut_typevar_A_0], _Bind[_coconut_typevar_A_0], _Alt[_coconut_typevar_A_0], _Many[_coconut_typevar_A_0], _Try[_coconut_typevar_A_0], _Label[_coconut_typevar_A_0], _LookAhead[_coconut_typevar_A_0], _NotFollowedBy[_coconut_typevar_A_0], _Recover[_coconut_typevar_A_0], _Observe[_coconut_typevar_A_0], _Watch[_coconut_typevar_A_0]], other: Parsec[_coconut_typevar_B_2]) -> Parsec[_coconut.typing.Union[_coconut_typevar_A_0, _coconut_typevar_B_2]]:  # pyright: ignore[reportGeneralTypeIssues]  #152 (line in Coconut source)
        _coconut_where_p_1 = _parser(other)  #158 (line in Coconut source)

        return (  #153 (line in Coconut source)
            _Alt(self, T.cast(T.Any, _coconut_where_p_1)) if  #154 (line in Coconut source)
            (isinstance)(_coconut_where_p_1, Liftable)  #155 (line in Coconut source)
            else T.cast(T.Any, _A.alt(self.generalize(), _coconut_where_p_1)))  #156 (line in Coconut source)


    def __many__(self: _coconut.typing.Union[_Prim[_coconut_typevar_A_0], _Pure[_coconut_typevar_A_0], _Lazy[_coconut_typevar_A_0], _Map[_coconut_typevar_A_0], _Bind[_coconut_typevar_A_0], _Alt[_coconut_typevar_A_0], _Many[_coconut_typevar_A_0], _Try[_coconut_typevar_A_0], _Label[_coconut_typevar_A_0], _LookAhead[_coconut_typevar_A_0], _NotFollowedBy[_coconut_typevar_A_0], _Recover[_coconut_typevar_A_0], _Observe[_coconut_typevar_A_0], _Watch[_coconut_typevar_A_0]]) -> Parsec:  # pyright: ignore[reportGeneralTypeIssues]  #160 (line in Coconut source)
        return _Many(self)  #160 (line in Coconut source)


    @_coconut_tco  #162 (line in Coconut source)
    def __some__(self: _coconut.typing.Union[_Prim[_coconut_typevar_A_0], _Pure[_coconut_typevar_A_0], _Lazy[_coconut_typevar_A_0], _Map[_coconut_typevar_A_0], _Bind[_coconut_typevar_A_0], _Alt[_coconut_typevar_A_0], _Many[_coconut_typevar_A_0], _Try[_coconut_typevar_A_0], _Label[_coconut_typevar_A_0], _LookAhead[_coconut_typevar_A_0], _NotFollowedBy[_coconut_typevar_A_0], _Recover[_coconut_typevar_A_0], _Observe[_coconut_typevar_A_0], _Watch[_coconut_typevar_A_0]]) -> Parsec:  # pyright: ignore[reportGeneralTypeIssues]  #162 (line in Coconut source)
        return _coconut_tail_call_of(some)(self)  #162 (line in Coconut source)


    @_coconut_tco  #164 (line in Coconut source)
    def __within__(self: _coconut.typing.Union[_Prim[_coconut_typevar_A_0], _Pure[_coconut_typevar_A_0], _Lazy[_coconut_typevar_A_0], _Map[_coconut_typevar_A_0], _Bind[_coconut_typevar_A_0], _Alt[_coconut_typevar_A_0], _Many[_coconut_typevar_A_0], _Try[_coconut_typevar_A_0], _Label[_coconut_typevar_A_0], _LookAhead[_coconut_typevar_A_0], _NotFollowedBy[_coconut_typevar_A_0], _Recover[_coconut_typevar_A_0], _Observe[_coconut_typevar_A_0], _Watch[_coconut_typevar_A_0]], example: T.Any) -> T.Any:  # pyright: ignore[reportGeneralTypeIssues]  #164 (line in Coconut source)
        if _is_open((self, ())):  #165 (line in Coconut source)
            return _coconut_tail_call_of(_within)(self, example)  #165 (line in Coconut source)
        return _coconut_tail_call_of(lift_whole)(self, example)  #165 (line in Coconut source)


    def __repr__(self: _coconut.typing.Union[_Prim[_coconut_typevar_A_0], _Pure[_coconut_typevar_A_0], _Lazy[_coconut_typevar_A_0], _Map[_coconut_typevar_A_0], _Bind[_coconut_typevar_A_0], _Alt[_coconut_typevar_A_0], _Many[_coconut_typevar_A_0], _Try[_coconut_typevar_A_0], _Label[_coconut_typevar_A_0], _LookAhead[_coconut_typevar_A_0], _NotFollowedBy[_coconut_typevar_A_0], _Recover[_coconut_typevar_A_0], _Observe[_coconut_typevar_A_0], _Watch[_coconut_typevar_A_0]]) -> str:  # pyright: ignore[reportGeneralTypeIssues]  #167 (line in Coconut source)
        return "<Parsec>"  #167 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #111 (line in Coconut source)
if not TYPE_CHECKING: _coconut_union_Parsec = _coconut.class_named(_coconut_py_str('Parsec'))(_coconut_union_Parsec)  #111 (line in Coconut source)
if TYPE_CHECKING:  #116 (line in Coconut source)
    class _coconut_data_fields__Prim(_coconut.typing.Tuple['_coconut.typing.Callable[[_St, int], _Reply]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_0]):  #116 (line in Coconut source)
        __match_args__ = ('run',)  #116 (line in Coconut source)
        def __new__(cls, run: '_coconut.typing.Callable[[_St, int], _Reply]') -> '_Prim[_coconut.typing.Any]':  #116 (line in Coconut source)
            raise _coconut.NotImplementedError()  #116 (line in Coconut source)
        @_coconut.property  #116 (line in Coconut source)
        def run(self) -> '_coconut.typing.Callable[[_St, int], _Reply]':  #116 (line in Coconut source)
            raise _coconut.NotImplementedError()  #116 (line in Coconut source)
else:  #116 (line in Coconut source)
    class _coconut_data_fields__Prim(_coconut.NamedTuple("_Prim", [("run", '_coconut.typing.Callable[[_St, int], _Reply]')]), _coconut.typing.Generic[_coconut_typevar_A_0]):  #116 (line in Coconut source)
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
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #116 (line in Coconut source)
    def __hash__(self):  #116 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #116 (line in Coconut source)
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
    class _coconut_data_fields__Pure(_coconut.NamedTuple("_Pure", [("x", 'T.Any')]), _coconut.typing.Generic[_coconut_typevar_A_0]):  #117 (line in Coconut source)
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
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #117 (line in Coconut source)
    def __hash__(self):  #117 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #117 (line in Coconut source)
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
    class _coconut_data_fields__Lazy(_coconut.NamedTuple("_Lazy", [("thunk", '_coconut.typing.Callable[[], T.Any]')]), _coconut.typing.Generic[_coconut_typevar_A_0]):  #118 (line in Coconut source)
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
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #118 (line in Coconut source)
    def __hash__(self):  #118 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #118 (line in Coconut source)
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
    class _coconut_data_fields__Map(_coconut.NamedTuple("_Map", [("mapped", 'Parsec'), ("func", '_coconut.typing.Callable[[T.Any], T.Any]')]), _coconut.typing.Generic[_coconut_typevar_A_0]):  #119 (line in Coconut source)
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
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #119 (line in Coconut source)
    def __hash__(self):  #119 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #119 (line in Coconut source)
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
    class _coconut_data_fields__Bind(_coconut.NamedTuple("_Bind", [("p", 'Parsec'), ("func", '_coconut.typing.Callable[[T.Any], T.Any]'), ("made_of", '_coconut.typing.Optional[T.Tuple[T.Any, ...]]')]), _coconut.typing.Generic[_coconut_typevar_A_0]):  #121 (line in Coconut source)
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
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #121 (line in Coconut source)
    def __hash__(self):  #121 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #121 (line in Coconut source)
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
    class _coconut_data_fields__Alt(_coconut.NamedTuple("_Alt", [("left", 'Parsec'), ("right", 'Parsec')]), _coconut.typing.Generic[_coconut_typevar_A_0]):  #122 (line in Coconut source)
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
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #122 (line in Coconut source)
    def __hash__(self):  #122 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #122 (line in Coconut source)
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
    class _coconut_data_fields__Many(_coconut.NamedTuple("_Many", [("repeated", 'Parsec')]), _coconut.typing.Generic[_coconut_typevar_A_0]):  #123 (line in Coconut source)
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
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #123 (line in Coconut source)
    def __hash__(self):  #123 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #123 (line in Coconut source)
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
    class _coconut_data_fields__Try(_coconut.NamedTuple("_Try", [("inner", 'Parsec')]), _coconut.typing.Generic[_coconut_typevar_A_0]):  #124 (line in Coconut source)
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
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #124 (line in Coconut source)
    def __hash__(self):  #124 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #124 (line in Coconut source)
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
    class _coconut_data_fields__Label(_coconut.NamedTuple("_Label", [("labelled", 'Parsec'), ("name", 'str')]), _coconut.typing.Generic[_coconut_typevar_A_0]):  #125 (line in Coconut source)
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
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #125 (line in Coconut source)
    def __hash__(self):  #125 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #125 (line in Coconut source)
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
    class _coconut_data_fields__LookAhead(_coconut.NamedTuple("_LookAhead", [("ahead", 'Parsec')]), _coconut.typing.Generic[_coconut_typevar_A_0]):  #126 (line in Coconut source)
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
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #126 (line in Coconut source)
    def __hash__(self):  #126 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #126 (line in Coconut source)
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
    class _coconut_data_fields__NotFollowedBy(_coconut.NamedTuple("_NotFollowedBy", [("unwanted", 'Parsec')]), _coconut.typing.Generic[_coconut_typevar_A_0]):  #127 (line in Coconut source)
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
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #127 (line in Coconut source)
    def __hash__(self):  #127 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #127 (line in Coconut source)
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
    class _coconut_data_fields__Recover(_coconut.NamedTuple("_Recover", [("risky", 'Parsec'), ("handler", '_coconut.typing.Callable[[ParseError], T.Any]')]), _coconut.typing.Generic[_coconut_typevar_A_0]):  #128 (line in Coconut source)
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
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #128 (line in Coconut source)
    def __hash__(self):  #128 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #128 (line in Coconut source)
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
    class _coconut_data_fields__Observe(_coconut.NamedTuple("_Observe", [("observed", 'Parsec')]), _coconut.typing.Generic[_coconut_typevar_A_0]):  #129 (line in Coconut source)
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
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #129 (line in Coconut source)
    def __hash__(self):  #129 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #129 (line in Coconut source)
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
    class _coconut_data_fields__Watch(_coconut.NamedTuple("_Watch", [("watched", 'Parsec'), ("report", '_coconut.typing.Callable[[_St, int, _Reply], T.Any]')]), _coconut.typing.Generic[_coconut_typevar_A_0]):  #130 (line in Coconut source)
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
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #130 (line in Coconut source)
    def __hash__(self):  #130 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #130 (line in Coconut source)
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

def _failed(  #170 (line in Coconut source)
    st: _St,  #171 (line in Coconut source)
    idx: int,  #172 (line in Coconut source)
    unexpected: Maybe[ErrorItem],  #173 (line in Coconut source)
    expected: _Hints  #174 (line in Coconut source)
    ) -> _Failed:  #175 (line in Coconut source)
    return _Failed(TrivialError(idx + st.shift, unexpected, expected), idx, st, False)  #176 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_failed)  #170 (line in Coconut source)


_zero: Parsec[T.Any] = _Prim(lambda st, idx: _failed(st, idx, nothing, _no_hints))  #179 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #179 (line in Coconut source)


_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #182 (line in Coconut source)

def asParsec(p: Parsec[_coconut_typevar_A_1]) -> Parsec[_coconut_typevar_A_1]:  #182 (line in Coconut source)
    """
    asParsec :: Parsec e s a -> Parsec e s a
    -- resolves placeholders like pure(x) and empty to Parsec
    """  #186 (line in Coconut source)
    resolved = p if (isinstance)(p, Liftable) else (asTypeOf)(p, _zero)  #187 (line in Coconut source)
    if not (isinstance)(resolved, Liftable):  #188 (line in Coconut source)
        raise TypeError(  #189 (line in Coconut source)
            f"expected a Parsec, but got {resolved!r} (to parse with an action of a monad transformer over "  #190 (line in Coconut source)
            + "Parsec, first run it, such as with runStateT)")  #191 (line in Coconut source)
    return resolved  #193 (line in Coconut source)


# Using parsers in a transformer over them (see base/parsers.coco):


if not TYPE_CHECKING: _coconut_lazy_annotate_def(asParsec)  #182 (line in Coconut source)


@_coconut_tco  #199 (line in Coconut source)
def _parser(p: T.Any) -> T.Any:  #199 (line in Coconut source)
    """p, which might be an action of a transformer over Parsec, or a placeholder for one."""  #200 (line in Coconut source)
    if is_simple(p):  #201 (line in Coconut source)
        return _coconut_tail_call_of(asParsec)(p)  #201 (line in Coconut source)
    return p  #201 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_parser)  #199 (line in Coconut source)


@_coconut_tco  #204 (line in Coconut source)
def _is_open(nodes: T.Any) -> bool:  #204 (line in Coconut source)
    """Whether any of some parsers (in a linked list) might give an action of a transformer when it runs."""  #205 (line in Coconut source)
    while True:  #204 (line in Coconut source)
        _coconut_case_match_to_0 = nodes  #205 (line in Coconut source)
        _coconut_case_match_check_0 = False  # type: _coconut.bool  #207 (line in Coconut source)
        if TYPE_CHECKING:  #207 (line in Coconut source)
            _coconut_case_match_to_0_orig = _coconut_case_match_to_0  #207 (line in Coconut source)
        if ((_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.abc.Sequence))) and (_coconut.len(_coconut_case_match_to_0) == 0):  #207 (line in Coconut source)
            _coconut_case_match_check_0 = True  #207 (line in Coconut source)
        if _coconut_case_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list)) and _coconut.isinstance(_coconut_case_match_to_0, _coconut.str_like_types)):  #207 (line in Coconut source)
            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case ():\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #207 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #207 (line in Coconut source)
            return False  #208 (line in Coconut source)
        if _coconut_case_match_check_0 is False:  #209 (line in Coconut source)
            if not TYPE_CHECKING:  #209 (line in Coconut source)
                _coconut_case_fact_0 = _coconut.len(_coconut_case_match_to_0) if (_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.abc.Sequence)) else -1  #209 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_0 == 2:  #209 (line in Coconut source)
                if TYPE_CHECKING:  #209 (line in Coconut source)
                    _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #209 (line in Coconut source)
                    _coconut_match_set_name_rest = _coconut_sentinel  #209 (line in Coconut source)
                    _coconut_match_temp_0 = _coconut_sentinel  #209 (line in Coconut source)
                    rest = _coconut_sentinel  #209 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.abc.Sequence))) and (_coconut.len(_coconut_case_match_to_0) == 2):  #209 (line in Coconut source)
                    _coconut_match_temp_0 = _coconut_case_match_to_0[0]  #209 (line in Coconut source)
                    _coconut_match_set_name_rest = _coconut_case_match_to_0[1]  #209 (line in Coconut source)
                    _coconut_case_match_check_0 = True  #209 (line in Coconut source)
                if _coconut_case_match_check_0:  #209 (line in Coconut source)
                    _coconut_case_match_check_0 = False  #209 (line in Coconut source)
                    if not _coconut_case_match_check_0:  #209 (line in Coconut source)
                        if _coconut.isinstance(_coconut_match_temp_0, _Prim):  #209 (line in Coconut source)
                            _coconut_match_temp_1 = _coconut_match_data_fields(_coconut_match_temp_0, _Prim, '_Prim', 1)  #209 (line in Coconut source)
                            if _coconut_match_temp_1 is not None:  #209 (line in Coconut source)
                                _coconut_case_match_check_0 = True  #209 (line in Coconut source)

                    if not _coconut_case_match_check_0:  #209 (line in Coconut source)
                        _coconut_match_temp_2 = _coconut_match_temp_0  #209 (line in Coconut source)
                        if _coconut.isinstance(_coconut_match_temp_2, _Pure):  #209 (line in Coconut source)
                            _coconut_match_temp_3 = _coconut_match_data_fields(_coconut_match_temp_2, _Pure, '_Pure', 1)  #209 (line in Coconut source)
                            if _coconut_match_temp_3 is not None:  #209 (line in Coconut source)
                                _coconut_case_match_check_0 = True  #209 (line in Coconut source)

                if _coconut_case_match_check_0:  #209 (line in Coconut source)
                    rest = _coconut_match_set_name_rest  #209 (line in Coconut source)
                if _coconut_case_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list)) and _coconut.isinstance(_coconut_case_match_to_0, _coconut.str_like_types)):  #209 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case (_Prim(_) | _Pure(_), rest):\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #209 (line in Coconut source)
            if _coconut_case_match_check_0 is True:  #209 (line in Coconut source)
                try:  #210 (line in Coconut source)
                    _coconut_tre_check_0 = _is_open is _coconut_recursive_func_0  #210 (line in Coconut source)
                except _coconut.NameError:  #210 (line in Coconut source)
                    _coconut_tre_check_0 = False  #210 (line in Coconut source)
                if _coconut_tre_check_0:  #210 (line in Coconut source)
                    (nodes,) = (rest,)  #210 (line in Coconut source)
                    continue  #210 (line in Coconut source)
                else:  #210 (line in Coconut source)
                    return _coconut_tail_call_of(_is_open)(rest)  #210 (line in Coconut source)

        if _coconut_case_match_check_0 is False:  #211 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_0 == 2:  #211 (line in Coconut source)
                if TYPE_CHECKING:  #211 (line in Coconut source)
                    _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #211 (line in Coconut source)
                    _coconut_match_set_name_p = _coconut_sentinel  #211 (line in Coconut source)
                    _coconut_match_set_name_made_of = _coconut_sentinel  #211 (line in Coconut source)
                    _coconut_match_set_name_rest = _coconut_sentinel  #211 (line in Coconut source)
                    p = _coconut_sentinel  #211 (line in Coconut source)
                    made_of = _coconut_sentinel  #211 (line in Coconut source)
                    rest = _coconut_sentinel  #211 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.abc.Sequence))) and (_coconut.len(_coconut_case_match_to_0) == 2):  #211 (line in Coconut source)
                    _coconut_match_temp_4 = _coconut_case_match_to_0[0]  #211 (line in Coconut source)
                    _coconut_match_set_name_rest = _coconut_case_match_to_0[1]  #211 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_4, _Bind):  #211 (line in Coconut source)
                        _coconut_match_temp_5 = _coconut_match_data_fields(_coconut_match_temp_4, _Bind, '_Bind', 3)  #211 (line in Coconut source)
                        if _coconut_match_temp_5 is not None:  #211 (line in Coconut source)
                            _coconut_match_set_name_p = _coconut_match_temp_5[0]  #211 (line in Coconut source)
                            _coconut_match_set_name_made_of = _coconut_match_temp_5[2]  #211 (line in Coconut source)
                            _coconut_case_match_check_0 = True  #211 (line in Coconut source)
                if _coconut_case_match_check_0:  #211 (line in Coconut source)
                    p = _coconut_match_set_name_p  #211 (line in Coconut source)
                    made_of = _coconut_match_set_name_made_of  #211 (line in Coconut source)
                    rest = _coconut_match_set_name_rest  #211 (line in Coconut source)
                if _coconut_case_match_check_0 and not (made_of is not None):  #211 (line in Coconut source)
                    _coconut_case_match_check_0 = False  #211 (line in Coconut source)
                if _coconut_case_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list)) and _coconut.isinstance(_coconut_case_match_to_0, _coconut.str_like_types)):  #211 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case (_Bind(p, _, made_of), rest) if made_of is not None:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #211 (line in Coconut source)
            if _coconut_case_match_check_0 is True:  #211 (line in Coconut source)
                if TYPE_CHECKING:  #211 (line in Coconut source)
                    assert made_of is not None  #211 (line in Coconut source)
                return _coconut_tail_call_of(_is_open)((p, reduce(lambda acc, q: (q, acc), made_of, rest)))  #212 (line in Coconut source)
        if _coconut_case_match_check_0 is False:  #213 (line in Coconut source)
            if TYPE_CHECKING:  #213 (line in Coconut source)
                _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #213 (line in Coconut source)
                _coconut_match_set_name_left = _coconut_sentinel  #213 (line in Coconut source)
                _coconut_match_set_name_right = _coconut_sentinel  #213 (line in Coconut source)
                _coconut_match_set_name_rest = _coconut_sentinel  #213 (line in Coconut source)
                left = _coconut_sentinel  #213 (line in Coconut source)
                right = _coconut_sentinel  #213 (line in Coconut source)
                rest = _coconut_sentinel  #213 (line in Coconut source)
            if ((_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.abc.Sequence))) and (_coconut.len(_coconut_case_match_to_0) == 2):  #213 (line in Coconut source)
                _coconut_match_temp_6 = _coconut_case_match_to_0[0]  #213 (line in Coconut source)
                _coconut_match_set_name_rest = _coconut_case_match_to_0[1]  #213 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_6, _Alt):  #213 (line in Coconut source)
                    _coconut_match_temp_7 = _coconut_match_data_fields(_coconut_match_temp_6, _Alt, '_Alt', 2)  #213 (line in Coconut source)
                    if _coconut_match_temp_7 is not None:  #213 (line in Coconut source)
                        _coconut_match_set_name_left = _coconut_match_temp_7[0]  #213 (line in Coconut source)
                        _coconut_match_set_name_right = _coconut_match_temp_7[1]  #213 (line in Coconut source)
                        _coconut_case_match_check_0 = True  #213 (line in Coconut source)
            if _coconut_case_match_check_0:  #213 (line in Coconut source)
                left = _coconut_match_set_name_left  #213 (line in Coconut source)
                right = _coconut_match_set_name_right  #213 (line in Coconut source)
                rest = _coconut_match_set_name_rest  #213 (line in Coconut source)
            if _coconut_case_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list)) and _coconut.isinstance(_coconut_case_match_to_0, _coconut.str_like_types)):  #213 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case (_Alt(left, right), rest):\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #213 (line in Coconut source)
            if _coconut_case_match_check_0 is True:  #213 (line in Coconut source)
                return _coconut_tail_call_of(_is_open)((left, (right, rest)))  #214 (line in Coconut source)
        if _coconut_case_match_check_0 is False:  #215 (line in Coconut source)
            if not TYPE_CHECKING:  #215 (line in Coconut source)
                _coconut_case_fact_1 = _coconut.len(_coconut_case_match_to_0) if (_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.abc.Sequence)) else -1  #215 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_1 == 2:  #215 (line in Coconut source)
                if TYPE_CHECKING:  #215 (line in Coconut source)
                    _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #215 (line in Coconut source)
                    _coconut_match_set_name_p = _coconut_sentinel  #215 (line in Coconut source)
                    _coconut_match_set_name_rest = _coconut_sentinel  #215 (line in Coconut source)
                    p = _coconut_sentinel  #215 (line in Coconut source)
                    rest = _coconut_sentinel  #215 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.abc.Sequence))) and (_coconut.len(_coconut_case_match_to_0) == 2):  #215 (line in Coconut source)
                    _coconut_match_temp_8 = _coconut_case_match_to_0[0]  #215 (line in Coconut source)
                    _coconut_match_set_name_rest = _coconut_case_match_to_0[1]  #215 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_8, _Map):  #215 (line in Coconut source)
                        _coconut_match_temp_9 = _coconut_match_data_fields(_coconut_match_temp_8, _Map, '_Map', 2)  #215 (line in Coconut source)
                        if _coconut_match_temp_9 is not None:  #215 (line in Coconut source)
                            _coconut_match_set_name_p = _coconut_match_temp_9[0]  #215 (line in Coconut source)
                            _coconut_case_match_check_0 = True  #215 (line in Coconut source)
                if _coconut_case_match_check_0:  #215 (line in Coconut source)
                    p = _coconut_match_set_name_p  #215 (line in Coconut source)
                    rest = _coconut_match_set_name_rest  #215 (line in Coconut source)
                if _coconut_case_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list)) and _coconut.isinstance(_coconut_case_match_to_0, _coconut.str_like_types)):  #215 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case (_Map(p, _), rest):\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #215 (line in Coconut source)
            if _coconut_case_match_check_0 is True:  #215 (line in Coconut source)
                return _coconut_tail_call_of(_is_open)((p, rest))  #216 (line in Coconut source)
        if _coconut_case_match_check_0 is False:  #217 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_1 == 2:  #217 (line in Coconut source)
                if TYPE_CHECKING:  #217 (line in Coconut source)
                    _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #217 (line in Coconut source)
                    _coconut_match_set_name_rest = _coconut_sentinel  #217 (line in Coconut source)
                    _coconut_match_temp_10 = _coconut_sentinel  #217 (line in Coconut source)
                    _coconut_match_set_name_p = _coconut_sentinel  #217 (line in Coconut source)
                    rest = _coconut_sentinel  #217 (line in Coconut source)
                    p = _coconut_sentinel  #217 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.abc.Sequence))) and (_coconut.len(_coconut_case_match_to_0) == 2):  #217 (line in Coconut source)
                    _coconut_match_temp_10 = _coconut_case_match_to_0[0]  #217 (line in Coconut source)
                    _coconut_match_set_name_rest = _coconut_case_match_to_0[1]  #217 (line in Coconut source)
                    _coconut_case_match_check_0 = True  #217 (line in Coconut source)
                if _coconut_case_match_check_0:  #217 (line in Coconut source)
                    _coconut_case_match_check_0 = False  #217 (line in Coconut source)
                    if not _coconut_case_match_check_0:  #217 (line in Coconut source)
                        if _coconut.isinstance(_coconut_match_temp_10, _Many):  #217 (line in Coconut source)
                            _coconut_match_temp_11 = _coconut_match_data_fields(_coconut_match_temp_10, _Many, '_Many', 1)  #217 (line in Coconut source)
                            if _coconut_match_temp_11 is not None:  #217 (line in Coconut source)
                                _coconut_match_set_name_p = _coconut_match_temp_11[0]  #217 (line in Coconut source)
                                _coconut_case_match_check_0 = True  #217 (line in Coconut source)
                        if _coconut_case_match_check_0:  #217 (line in Coconut source)
                            p = _coconut_match_set_name_p  #217 (line in Coconut source)

                    if not _coconut_case_match_check_0:  #217 (line in Coconut source)
                        _coconut_match_temp_12 = _coconut_match_temp_10  #217 (line in Coconut source)
                        if _coconut.isinstance(_coconut_match_temp_12, _Try):  #217 (line in Coconut source)
                            _coconut_match_temp_13 = _coconut_match_data_fields(_coconut_match_temp_12, _Try, '_Try', 1)  #217 (line in Coconut source)
                            if _coconut_match_temp_13 is not None:  #217 (line in Coconut source)
                                _coconut_match_set_name_p = _coconut_match_temp_13[0]  #217 (line in Coconut source)
                                _coconut_case_match_check_0 = True  #217 (line in Coconut source)
                        if _coconut_case_match_check_0:  #217 (line in Coconut source)
                            p = _coconut_match_set_name_p  #217 (line in Coconut source)

                    if not _coconut_case_match_check_0:  #217 (line in Coconut source)
                        _coconut_match_temp_14 = _coconut_match_temp_10  #217 (line in Coconut source)
                        if _coconut.isinstance(_coconut_match_temp_14, _Label):  #217 (line in Coconut source)
                            _coconut_match_temp_15 = _coconut_match_data_fields(_coconut_match_temp_14, _Label, '_Label', 2)  #217 (line in Coconut source)
                            if _coconut_match_temp_15 is not None:  #217 (line in Coconut source)
                                _coconut_match_set_name_p = _coconut_match_temp_15[0]  #217 (line in Coconut source)
                                _coconut_case_match_check_0 = True  #217 (line in Coconut source)
                        if _coconut_case_match_check_0:  #217 (line in Coconut source)
                            p = _coconut_match_set_name_p  #217 (line in Coconut source)

                    if not _coconut_case_match_check_0:  #217 (line in Coconut source)
                        _coconut_match_temp_16 = _coconut_match_temp_10  #217 (line in Coconut source)
                        if _coconut.isinstance(_coconut_match_temp_16, _LookAhead):  #217 (line in Coconut source)
                            _coconut_match_temp_17 = _coconut_match_data_fields(_coconut_match_temp_16, _LookAhead, '_LookAhead', 1)  #217 (line in Coconut source)
                            if _coconut_match_temp_17 is not None:  #217 (line in Coconut source)
                                _coconut_match_set_name_p = _coconut_match_temp_17[0]  #217 (line in Coconut source)
                                _coconut_case_match_check_0 = True  #217 (line in Coconut source)
                        if _coconut_case_match_check_0:  #217 (line in Coconut source)
                            p = _coconut_match_set_name_p  #217 (line in Coconut source)

                    if not _coconut_case_match_check_0:  #217 (line in Coconut source)
                        _coconut_match_temp_18 = _coconut_match_temp_10  #217 (line in Coconut source)
                        if _coconut.isinstance(_coconut_match_temp_18, _NotFollowedBy):  #217 (line in Coconut source)
                            _coconut_match_temp_19 = _coconut_match_data_fields(_coconut_match_temp_18, _NotFollowedBy, '_NotFollowedBy', 1)  #217 (line in Coconut source)
                            if _coconut_match_temp_19 is not None:  #217 (line in Coconut source)
                                _coconut_match_set_name_p = _coconut_match_temp_19[0]  #217 (line in Coconut source)
                                _coconut_case_match_check_0 = True  #217 (line in Coconut source)
                        if _coconut_case_match_check_0:  #217 (line in Coconut source)
                            p = _coconut_match_set_name_p  #217 (line in Coconut source)

                    if not _coconut_case_match_check_0:  #217 (line in Coconut source)
                        _coconut_match_temp_20 = _coconut_match_temp_10  #217 (line in Coconut source)
                        if _coconut.isinstance(_coconut_match_temp_20, _Observe):  #217 (line in Coconut source)
                            _coconut_match_temp_21 = _coconut_match_data_fields(_coconut_match_temp_20, _Observe, '_Observe', 1)  #217 (line in Coconut source)
                            if _coconut_match_temp_21 is not None:  #217 (line in Coconut source)
                                _coconut_match_set_name_p = _coconut_match_temp_21[0]  #217 (line in Coconut source)
                                _coconut_case_match_check_0 = True  #217 (line in Coconut source)
                        if _coconut_case_match_check_0:  #217 (line in Coconut source)
                            p = _coconut_match_set_name_p  #217 (line in Coconut source)

                    if not _coconut_case_match_check_0:  #217 (line in Coconut source)
                        _coconut_match_temp_22 = _coconut_match_temp_10  #217 (line in Coconut source)
                        if _coconut.isinstance(_coconut_match_temp_22, _Watch):  #217 (line in Coconut source)
                            _coconut_match_temp_23 = _coconut_match_data_fields(_coconut_match_temp_22, _Watch, '_Watch', 2)  #217 (line in Coconut source)
                            if _coconut_match_temp_23 is not None:  #217 (line in Coconut source)
                                _coconut_match_set_name_p = _coconut_match_temp_23[0]  #217 (line in Coconut source)
                                _coconut_case_match_check_0 = True  #217 (line in Coconut source)
                        if _coconut_case_match_check_0:  #217 (line in Coconut source)
                            p = _coconut_match_set_name_p  #217 (line in Coconut source)

                if _coconut_case_match_check_0:  #217 (line in Coconut source)
                    rest = _coconut_match_set_name_rest  #217 (line in Coconut source)
                if _coconut_case_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list)) and _coconut.isinstance(_coconut_case_match_to_0, _coconut.str_like_types)):  #217 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case ((_Many(p) | _Try(p) | _Label(p, _) | _LookAhead(p) | _NotFollowedBy(p) | _Observe(p) | _Watch(p, _)), rest):\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #217 (line in Coconut source)
            if _coconut_case_match_check_0 is True:  #217 (line in Coconut source)
                return _coconut_tail_call_of(_is_open)((p, rest))  #218 (line in Coconut source)
        if _coconut_case_match_check_0 is False:  #219 (line in Coconut source)
            return True  #220 (line in Coconut source)
        return None  #204 (line in Coconut source)

_coconut_recursive_func_0 = _is_open  #204 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_is_open)  #204 (line in Coconut source)


@_coconut_tco  #223 (line in Coconut source)
def _within(node: Parsec, example: T.Any) -> T.Any:  #223 (line in Coconut source)
    """An open parser as an action of a transformer (that example is an action of)."""  #224 (line in Coconut source)
    inside = lambda p: (asTypeOf)(p, example)  #225 (line in Coconut source)
    _coconut_case_match_to_1 = node  #226 (line in Coconut source)
    _coconut_case_match_check_1 = False  # type: _coconut.bool  #227 (line in Coconut source)
    if TYPE_CHECKING:  #227 (line in Coconut source)
        _coconut_case_match_to_1_orig = _coconut_case_match_to_1  #227 (line in Coconut source)
        _coconut_match_set_name_p = _coconut_sentinel  #227 (line in Coconut source)
        _coconut_match_set_name_func = _coconut_sentinel  #227 (line in Coconut source)
        p = _coconut_sentinel  #227 (line in Coconut source)
        func = _coconut_sentinel  #227 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_1, _Bind):  #227 (line in Coconut source)
        _coconut_match_temp_24 = _coconut_match_data_fields(_coconut_case_match_to_1, _Bind, '_Bind', 3)  #227 (line in Coconut source)
        if _coconut_match_temp_24 is not None:  #227 (line in Coconut source)
            _coconut_match_set_name_p = _coconut_match_temp_24[0]  #227 (line in Coconut source)
            _coconut_match_set_name_func = _coconut_match_temp_24[1]  #227 (line in Coconut source)
            _coconut_case_match_check_1 = True  #227 (line in Coconut source)
    if _coconut_case_match_check_1:  #227 (line in Coconut source)
        p = _coconut_match_set_name_p  #227 (line in Coconut source)
        func = _coconut_match_set_name_func  #227 (line in Coconut source)
    if _coconut_case_match_check_1 is True:  #227 (line in Coconut source)
        return _coconut_tail_call_of((bind))(inside(p), func)  #227 (line in Coconut source)
    if _coconut_case_match_check_1 is False:  #228 (line in Coconut source)
        if TYPE_CHECKING:  #228 (line in Coconut source)
            _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #228 (line in Coconut source)
            _coconut_match_set_name_p = _coconut_sentinel  #228 (line in Coconut source)
            _coconut_match_set_name_func = _coconut_sentinel  #228 (line in Coconut source)
            p = _coconut_sentinel  #228 (line in Coconut source)
            func = _coconut_sentinel  #228 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_1, _Map):  #228 (line in Coconut source)
            _coconut_match_temp_25 = _coconut_match_data_fields(_coconut_case_match_to_1, _Map, '_Map', 2)  #228 (line in Coconut source)
            if _coconut_match_temp_25 is not None:  #228 (line in Coconut source)
                _coconut_match_set_name_p = _coconut_match_temp_25[0]  #228 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_match_temp_25[1]  #228 (line in Coconut source)
                _coconut_case_match_check_1 = True  #228 (line in Coconut source)
        if _coconut_case_match_check_1:  #228 (line in Coconut source)
            p = _coconut_match_set_name_p  #228 (line in Coconut source)
            func = _coconut_match_set_name_func  #228 (line in Coconut source)
        if _coconut_case_match_check_1 is True:  #228 (line in Coconut source)
            return _coconut_tail_call_of((fmap))(func, inside(p))  #228 (line in Coconut source)
    if _coconut_case_match_check_1 is False:  #229 (line in Coconut source)
        if TYPE_CHECKING:  #229 (line in Coconut source)
            _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #229 (line in Coconut source)
            _coconut_match_set_name_left = _coconut_sentinel  #229 (line in Coconut source)
            _coconut_match_set_name_right = _coconut_sentinel  #229 (line in Coconut source)
            left = _coconut_sentinel  #229 (line in Coconut source)
            right = _coconut_sentinel  #229 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_1, _Alt):  #229 (line in Coconut source)
            _coconut_match_temp_26 = _coconut_match_data_fields(_coconut_case_match_to_1, _Alt, '_Alt', 2)  #229 (line in Coconut source)
            if _coconut_match_temp_26 is not None:  #229 (line in Coconut source)
                _coconut_match_set_name_left = _coconut_match_temp_26[0]  #229 (line in Coconut source)
                _coconut_match_set_name_right = _coconut_match_temp_26[1]  #229 (line in Coconut source)
                _coconut_case_match_check_1 = True  #229 (line in Coconut source)
        if _coconut_case_match_check_1:  #229 (line in Coconut source)
            left = _coconut_match_set_name_left  #229 (line in Coconut source)
            right = _coconut_match_set_name_right  #229 (line in Coconut source)
        if _coconut_case_match_check_1 is True:  #229 (line in Coconut source)
            return _coconut_tail_call_of((_A.alt))(inside(left), inside(right))  #229 (line in Coconut source)
    if _coconut_case_match_check_1 is False:  #230 (line in Coconut source)
        if TYPE_CHECKING:  #230 (line in Coconut source)
            _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #230 (line in Coconut source)
            _coconut_match_set_name_thunk = _coconut_sentinel  #230 (line in Coconut source)
            thunk = _coconut_sentinel  #230 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_1, _Lazy):  #230 (line in Coconut source)
            _coconut_match_temp_27 = _coconut_match_data_fields(_coconut_case_match_to_1, _Lazy, '_Lazy', 1)  #230 (line in Coconut source)
            if _coconut_match_temp_27 is not None:  #230 (line in Coconut source)
                _coconut_match_set_name_thunk = _coconut_match_temp_27[0]  #230 (line in Coconut source)
                _coconut_case_match_check_1 = True  #230 (line in Coconut source)
        if _coconut_case_match_check_1:  #230 (line in Coconut source)
            thunk = _coconut_match_set_name_thunk  #230 (line in Coconut source)
        if _coconut_case_match_check_1 is True:  #230 (line in Coconut source)
            return _coconut_tail_call_of(inside)(control(lambda run: _Lazy(lambda: run(thunk()))))  #230 (line in Coconut source)
    if _coconut_case_match_check_1 is False:  #231 (line in Coconut source)
        if TYPE_CHECKING:  #231 (line in Coconut source)
            _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #231 (line in Coconut source)
            _coconut_match_set_name_p = _coconut_sentinel  #231 (line in Coconut source)
            p = _coconut_sentinel  #231 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_1, _Many):  #231 (line in Coconut source)
            _coconut_match_temp_28 = _coconut_match_data_fields(_coconut_case_match_to_1, _Many, '_Many', 1)  #231 (line in Coconut source)
            if _coconut_match_temp_28 is not None:  #231 (line in Coconut source)
                _coconut_match_set_name_p = _coconut_match_temp_28[0]  #231 (line in Coconut source)
                _coconut_case_match_check_1 = True  #231 (line in Coconut source)
        if _coconut_case_match_check_1:  #231 (line in Coconut source)
            p = _coconut_match_set_name_p  #231 (line in Coconut source)
        if _coconut_case_match_check_1 is True:  #231 (line in Coconut source)
            return _coconut_tail_call_of(_A.many)(inside(p))  #231 (line in Coconut source)
    if _coconut_case_match_check_1 is False:  #232 (line in Coconut source)
        if TYPE_CHECKING:  #232 (line in Coconut source)
            _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #232 (line in Coconut source)
            _coconut_match_set_name_p = _coconut_sentinel  #232 (line in Coconut source)
            p = _coconut_sentinel  #232 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_1, _Try):  #232 (line in Coconut source)
            _coconut_match_temp_29 = _coconut_match_data_fields(_coconut_case_match_to_1, _Try, '_Try', 1)  #232 (line in Coconut source)
            if _coconut_match_temp_29 is not None:  #232 (line in Coconut source)
                _coconut_match_set_name_p = _coconut_match_temp_29[0]  #232 (line in Coconut source)
                _coconut_case_match_check_1 = True  #232 (line in Coconut source)
        if _coconut_case_match_check_1:  #232 (line in Coconut source)
            p = _coconut_match_set_name_p  #232 (line in Coconut source)
        if _coconut_case_match_check_1 is True:  #232 (line in Coconut source)
            return _coconut_tail_call_of(try_)(inside(p))  #232 (line in Coconut source)
    if _coconut_case_match_check_1 is False:  #233 (line in Coconut source)
        if TYPE_CHECKING:  #233 (line in Coconut source)
            _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #233 (line in Coconut source)
            _coconut_match_set_name_p = _coconut_sentinel  #233 (line in Coconut source)
            _coconut_match_set_name_name = _coconut_sentinel  #233 (line in Coconut source)
            p = _coconut_sentinel  #233 (line in Coconut source)
            name = _coconut_sentinel  #233 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_1, _Label):  #233 (line in Coconut source)
            _coconut_match_temp_30 = _coconut_match_data_fields(_coconut_case_match_to_1, _Label, '_Label', 2)  #233 (line in Coconut source)
            if _coconut_match_temp_30 is not None:  #233 (line in Coconut source)
                _coconut_match_set_name_p = _coconut_match_temp_30[0]  #233 (line in Coconut source)
                _coconut_match_set_name_name = _coconut_match_temp_30[1]  #233 (line in Coconut source)
                _coconut_case_match_check_1 = True  #233 (line in Coconut source)
        if _coconut_case_match_check_1:  #233 (line in Coconut source)
            p = _coconut_match_set_name_p  #233 (line in Coconut source)
            name = _coconut_match_set_name_name  #233 (line in Coconut source)
        if _coconut_case_match_check_1 is True:  #233 (line in Coconut source)
            return _coconut_tail_call_of(label)(name, inside(p))  #233 (line in Coconut source)
    if _coconut_case_match_check_1 is False:  #234 (line in Coconut source)
        if TYPE_CHECKING:  #234 (line in Coconut source)
            _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #234 (line in Coconut source)
            _coconut_match_set_name_p = _coconut_sentinel  #234 (line in Coconut source)
            p = _coconut_sentinel  #234 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_1, _LookAhead):  #234 (line in Coconut source)
            _coconut_match_temp_31 = _coconut_match_data_fields(_coconut_case_match_to_1, _LookAhead, '_LookAhead', 1)  #234 (line in Coconut source)
            if _coconut_match_temp_31 is not None:  #234 (line in Coconut source)
                _coconut_match_set_name_p = _coconut_match_temp_31[0]  #234 (line in Coconut source)
                _coconut_case_match_check_1 = True  #234 (line in Coconut source)
        if _coconut_case_match_check_1:  #234 (line in Coconut source)
            p = _coconut_match_set_name_p  #234 (line in Coconut source)
        if _coconut_case_match_check_1 is True:  #234 (line in Coconut source)
            return _coconut_tail_call_of(lookAhead)(inside(p))  #234 (line in Coconut source)
    if _coconut_case_match_check_1 is False:  #235 (line in Coconut source)
        if TYPE_CHECKING:  #235 (line in Coconut source)
            _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #235 (line in Coconut source)
            _coconut_match_set_name_p = _coconut_sentinel  #235 (line in Coconut source)
            p = _coconut_sentinel  #235 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_1, _NotFollowedBy):  #235 (line in Coconut source)
            _coconut_match_temp_32 = _coconut_match_data_fields(_coconut_case_match_to_1, _NotFollowedBy, '_NotFollowedBy', 1)  #235 (line in Coconut source)
            if _coconut_match_temp_32 is not None:  #235 (line in Coconut source)
                _coconut_match_set_name_p = _coconut_match_temp_32[0]  #235 (line in Coconut source)
                _coconut_case_match_check_1 = True  #235 (line in Coconut source)
        if _coconut_case_match_check_1:  #235 (line in Coconut source)
            p = _coconut_match_set_name_p  #235 (line in Coconut source)
        if _coconut_case_match_check_1 is True:  #235 (line in Coconut source)
            return _coconut_tail_call_of(notFollowedBy)(inside(p))  #235 (line in Coconut source)
    if _coconut_case_match_check_1 is False:  #236 (line in Coconut source)
        if TYPE_CHECKING:  #236 (line in Coconut source)
            _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #236 (line in Coconut source)
            _coconut_match_set_name_p = _coconut_sentinel  #236 (line in Coconut source)
            _coconut_match_set_name_handler = _coconut_sentinel  #236 (line in Coconut source)
            p = _coconut_sentinel  #236 (line in Coconut source)
            handler = _coconut_sentinel  #236 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_1, _Recover):  #236 (line in Coconut source)
            _coconut_match_temp_33 = _coconut_match_data_fields(_coconut_case_match_to_1, _Recover, '_Recover', 2)  #236 (line in Coconut source)
            if _coconut_match_temp_33 is not None:  #236 (line in Coconut source)
                _coconut_match_set_name_p = _coconut_match_temp_33[0]  #236 (line in Coconut source)
                _coconut_match_set_name_handler = _coconut_match_temp_33[1]  #236 (line in Coconut source)
                _coconut_case_match_check_1 = True  #236 (line in Coconut source)
        if _coconut_case_match_check_1:  #236 (line in Coconut source)
            p = _coconut_match_set_name_p  #236 (line in Coconut source)
            handler = _coconut_match_set_name_handler  #236 (line in Coconut source)
        if _coconut_case_match_check_1 is True:  #236 (line in Coconut source)
            return _coconut_tail_call_of(withRecovery)(handler, inside(p))  #236 (line in Coconut source)
    if _coconut_case_match_check_1 is False:  #237 (line in Coconut source)
        if TYPE_CHECKING:  #237 (line in Coconut source)
            _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #237 (line in Coconut source)
            _coconut_match_set_name_p = _coconut_sentinel  #237 (line in Coconut source)
            p = _coconut_sentinel  #237 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_1, _Observe):  #237 (line in Coconut source)
            _coconut_match_temp_34 = _coconut_match_data_fields(_coconut_case_match_to_1, _Observe, '_Observe', 1)  #237 (line in Coconut source)
            if _coconut_match_temp_34 is not None:  #237 (line in Coconut source)
                _coconut_match_set_name_p = _coconut_match_temp_34[0]  #237 (line in Coconut source)
                _coconut_case_match_check_1 = True  #237 (line in Coconut source)
        if _coconut_case_match_check_1:  #237 (line in Coconut source)
            p = _coconut_match_set_name_p  #237 (line in Coconut source)
        if _coconut_case_match_check_1 is True:  #237 (line in Coconut source)
            return _coconut_tail_call_of(observing)(inside(p))  #237 (line in Coconut source)
    if _coconut_case_match_check_1 is False:  #238 (line in Coconut source)
        if TYPE_CHECKING:  #238 (line in Coconut source)
            _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #238 (line in Coconut source)
            _coconut_match_set_name_p = _coconut_sentinel  #238 (line in Coconut source)
            _coconut_match_set_name_report = _coconut_sentinel  #238 (line in Coconut source)
            p = _coconut_sentinel  #238 (line in Coconut source)
            report = _coconut_sentinel  #238 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_1, _Watch):  #238 (line in Coconut source)
            _coconut_match_temp_35 = _coconut_match_data_fields(_coconut_case_match_to_1, _Watch, '_Watch', 2)  #238 (line in Coconut source)
            if _coconut_match_temp_35 is not None:  #238 (line in Coconut source)
                _coconut_match_set_name_p = _coconut_match_temp_35[0]  #238 (line in Coconut source)
                _coconut_match_set_name_report = _coconut_match_temp_35[1]  #238 (line in Coconut source)
                _coconut_case_match_check_1 = True  #238 (line in Coconut source)
        if _coconut_case_match_check_1:  #238 (line in Coconut source)
            p = _coconut_match_set_name_p  #238 (line in Coconut source)
            report = _coconut_match_set_name_report  #238 (line in Coconut source)
        if _coconut_case_match_check_1 is True:  #238 (line in Coconut source)
            return _coconut_tail_call_of(_watch)(report, inside(p))  #238 (line in Coconut source)
    if TYPE_CHECKING:  #239 (line in Coconut source)
        try: assert not _coconut.isinstance(node, (_Bind, _Map, _Alt, _Lazy, _Many, _Try, _Label, _LookAhead, _NotFollowedBy, _Recover, _Observe, _Watch))  #239 (line in Coconut source)
        finally: pass  #239 (line in Coconut source)
    return _coconut_tail_call_of(lift_whole)(node, example)  #239 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_within)  #223 (line in Coconut source)


@_coconut_tco  #242 (line in Coconut source)
def _watch(report: T.Any, p: T.Any) -> T.Any:  #242 (line in Coconut source)
    return _coconut_tail_call_of(over_stack)(  #242 (line in Coconut source)
        "dbg", lambda q: _Watch(asParsec(q), report), p)  #243 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_watch)  #242 (line in Coconut source)


@_coconut_tco  #247 (line in Coconut source)
def _made_of(parsers: _coconut.typing.Iterable[T.Any], p: T.Any) -> T.Any:  #247 (line in Coconut source)
    """p, whose binds only have these parsers in them, which makes it quicker to use in a transformer."""  #248 (line in Coconut source)
    if (isinstance)(p, _Bind):  #249 (line in Coconut source)
        return _coconut_tail_call_of(p._replace)(made_of=tuple(map(_parser, parsers)))  #249 (line in Coconut source)
    return p  #249 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_made_of)  #247 (line in Coconut source)


if TYPE_CHECKING:  #252 (line in Coconut source)
    _coconut_typevar_A_2 = _coconut.typing.TypeVar("_coconut_typevar_A_2", infer_variance=True)  #252 (line in Coconut source)
    _coconut_typevar_M_0 = _coconut.typing.TypeVar("_coconut_typevar_M_0", infer_variance=True)  #252 (line in Coconut source)
    @_coconut.typing.overload  #252 (line in Coconut source)
    def lazy(thunk: _coconut.typing.Callable[[], Parsec[_coconut_typevar_A_2]]) -> Parsec[_coconut_typevar_A_2]:  #252 (line in Coconut source)
        """
    lazy :: (() -> Parsec e s a) -> Parsec e s a
    -- the parser thunk() returns, built only when it runs (for recursive
    --  grammars, since Python evaluates p <|> q eagerly); that's each time
    --  it runs, so it's faster to define the parts that aren't recursive
    --  outside of it
    """  #252 (line in Coconut source)

        return _Lazy(thunk)  # type: ignore  #262 (line in Coconut source)


    # The interpreter, which works as Text.Parsec's does: _parse runs a node,
    # pushing a frame for each combinator that it goes into, and _succeed and
    # _fail pop them, each frame turning its parser's reply into its own. They
    # call each other in tail position, so Coconut's TCO makes them a loop. The
    # most common nodes and frames come first, since a match tries them in order.


    @_coconut.typing.overload  #252 (line in Coconut source)
    def lazy(thunk: _coconut.typing.Callable[[], _coconut_typevar_M_0]) -> _coconut_typevar_M_0:  #252 (line in Coconut source)
        """
    lazy :: (() -> Parsec e s a) -> Parsec e s a
    -- the parser thunk() returns, built only when it runs (for recursive
    --  grammars, since Python evaluates p <|> q eagerly); that's each time
    --  it runs, so it's faster to define the parts that aren't recursive
    --  outside of it
    """  #252 (line in Coconut source)

        return _Lazy(thunk)  # type: ignore  #262 (line in Coconut source)









    def lazy(*_coconut_args: _coconut.typing.Any, **_coconut_kwargs: _coconut.typing.Any):  #252 (line in Coconut source)
        """
    lazy :: (() -> Parsec e s a) -> Parsec e s a
    -- the parser thunk() returns, built only when it runs (for recursive
    --  grammars, since Python evaluates p <|> q eagerly); that's each time
    --  it runs, so it's faster to define the parts that aren't recursive
    --  outside of it
    """  #252 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #252 (line in Coconut source)
else:  #252 (line in Coconut source)
    @_coconut_match_params('0 thunk')  #252 (line in Coconut source)
    def lazy(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #252 (line in Coconut source)
        """
    lazy :: (() -> Parsec e s a) -> Parsec e s a
    -- the parser thunk() returns, built only when it runs (for recursive
    --  grammars, since Python evaluates p <|> q eagerly); that's each time
    --  it runs, so it's faster to define the parts that aren't recursive
    --  outside of it
    """  #252 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #252 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #252 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #252 (line in Coconut source)
        if not _coconut_match_check_0:  # type: ignore  #262 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("thunk" in _coconut_match_kwargs)):  # type: ignore  #262 (line in Coconut source)
                _coconut_match_temp_36 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("thunk")  # type: ignore  #262 (line in Coconut source)
                _coconut_match_set_name_thunk = _coconut_match_temp_36  # type: ignore  #262 (line in Coconut source)
                if not _coconut_match_kwargs:  # type: ignore  #262 (line in Coconut source)
                    _coconut_match_check_0 = True  # type: ignore  #262 (line in Coconut source)
            if _coconut_match_check_0:  # type: ignore  #262 (line in Coconut source)
                thunk = _coconut_match_set_name_thunk  # type: ignore  #262 (line in Coconut source)

                return _Lazy(thunk)  # type: ignore  #262 (line in Coconut source)










        if _coconut_match_check_0 is False:  #252 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def lazy[A, M]', _coconut_match_args, _coconut_match_kwargs)  #252 (line in Coconut source)




class _coconut_union__Frame(_coconut.union_base):  #272 (line in Coconut source)
    __slots__ = ()  #272 (line in Coconut source)
    if TYPE_CHECKING:  #272 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[_BindK], _coconut.typing.Type[_MapK], _coconut.typing.Type[_ThenK], _coconut.typing.Type[_AltK], _coconut.typing.Type[_OrElseK], _coconut.typing.Type[_ManyK], _coconut.typing.Type[_TryK], _coconut.typing.Type[_LabelK], _coconut.typing.Type[_LookAheadK], _coconut.typing.Type[_NotFollowedByK], _coconut.typing.Type[_RecoverK], _coconut.typing.Type[_RecoveringK], _coconut.typing.Type[_ObserveK], _coconut.typing.Type[_WatchK]], ...]]'  #272 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union__Frame]]'  #272 (line in Coconut source)
    else:  #272 (line in Coconut source)
        _coconut_union_variants = ('_BindK', '_MapK', '_ThenK', '_AltK', '_OrElseK', '_ManyK', '_TryK', '_LabelK', '_LookAheadK', '_NotFollowedByK', '_RecoverK', '_RecoveringK', '_ObserveK', '_WatchK')  #272 (line in Coconut source)
if not TYPE_CHECKING: _coconut_union__Frame = _coconut.class_named(_coconut_py_str('_Frame'))(_coconut_union__Frame)  #272 (line in Coconut source)
class _BindK(_coconut_union__Frame, _coconut.NamedTuple("_BindK", [("func", '_coconut.typing.Callable[[T.Any], T.Any]')]), _coconut.union_variant):  #273 (line in Coconut source)
    __slots__ = ()  #273 (line in Coconut source)
    _coconut_is_data = True  #273 (line in Coconut source)
    __match_args__ = ('func',)  #273 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #273 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #273 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #273 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #273 (line in Coconut source)
    def __eq__(self, other):  #273 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #273 (line in Coconut source)
    def __hash__(self):  #273 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #273 (line in Coconut source)
    if not TYPE_CHECKING:  #273 (line in Coconut source)
        func: _coconut.typing.Callable[[T.Any], T.Any]  #273 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #273 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #273 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #273 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #273 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #273 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (func,) = _coconut.data_field_getters(1)  #273 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #273 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('func',))  #273 (line in Coconut source)
class _MapK(_coconut_union__Frame, _coconut.NamedTuple("_MapK", [("func", '_coconut.typing.Callable[[T.Any], T.Any]')]), _coconut.union_variant):  #274 (line in Coconut source)
    __slots__ = ()  #274 (line in Coconut source)
    _coconut_is_data = True  #274 (line in Coconut source)
    __match_args__ = ('func',)  #274 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #274 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #274 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #274 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #274 (line in Coconut source)
    def __eq__(self, other):  #274 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #274 (line in Coconut source)
    def __hash__(self):  #274 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #274 (line in Coconut source)
    if not TYPE_CHECKING:  #274 (line in Coconut source)
        func: _coconut.typing.Callable[[T.Any], T.Any]  #274 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #274 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #274 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #274 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #274 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #274 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (func,) = _coconut.data_field_getters(1)  #274 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #274 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('func',))  #274 (line in Coconut source)
class _ThenK(_coconut_union__Frame, _coconut.NamedTuple("_ThenK", [("hints", '_Hints'), ("consumed", 'bool')]), _coconut.union_variant):  #275 (line in Coconut source)
    __slots__ = ()  #275 (line in Coconut source)
    _coconut_is_data = True  #275 (line in Coconut source)
    __match_args__ = ('hints', 'consumed')  #275 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #275 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #275 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #275 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #275 (line in Coconut source)
    def __eq__(self, other):  #275 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #275 (line in Coconut source)
    def __hash__(self):  #275 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #275 (line in Coconut source)
    if not TYPE_CHECKING:  #275 (line in Coconut source)
        hints: _Hints  #275 (line in Coconut source)
        consumed: bool  #275 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #275 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #275 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #275 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #275 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #275 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (hints, consumed,) = _coconut.data_field_getters(2)  #275 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #275 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('hints', 'consumed'))  #275 (line in Coconut source)
class _AltK(_coconut_union__Frame, _coconut.NamedTuple("_AltK", [("right", 'Parsec'), ("start", 'int'), ("state", '_St')]), _coconut.union_variant):  #276 (line in Coconut source)
    __slots__ = ()  #276 (line in Coconut source)
    _coconut_is_data = True  #276 (line in Coconut source)
    __match_args__ = ('right', 'start', 'state')  #276 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #276 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #276 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #276 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #276 (line in Coconut source)
    def __eq__(self, other):  #276 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #276 (line in Coconut source)
    def __hash__(self):  #276 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #276 (line in Coconut source)
    if not TYPE_CHECKING:  #276 (line in Coconut source)
        right: Parsec  #276 (line in Coconut source)
        start: int  #276 (line in Coconut source)
        state: _St  #276 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #276 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #276 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #276 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #276 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #276 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (right, start, state,) = _coconut.data_field_getters(3)  #276 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #276 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('right', 'start', 'state'))  #276 (line in Coconut source)
class _OrElseK(_coconut_union__Frame, _coconut.NamedTuple("_OrElseK", [("err", 'ParseError'), ("index", 'int'), ("state", '_St'), ("start", 'int')]), _coconut.union_variant):  #277 (line in Coconut source)
    __slots__ = ()  #277 (line in Coconut source)
    _coconut_is_data = True  #277 (line in Coconut source)
    __match_args__ = ('err', 'index', 'state', 'start')  #277 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #277 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #277 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #277 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #277 (line in Coconut source)
    def __eq__(self, other):  #277 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #277 (line in Coconut source)
    def __hash__(self):  #277 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #277 (line in Coconut source)
    if not TYPE_CHECKING:  #277 (line in Coconut source)
        err: ParseError  #277 (line in Coconut source)
        index: int  #277 (line in Coconut source)
        state: _St  #277 (line in Coconut source)
        start: int  #277 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #277 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #277 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #277 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #277 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #277 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (err, index, state, start,) = _coconut.data_field_getters(4)  #277 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #277 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('err', 'index', 'state', 'start'))  #277 (line in Coconut source)
class _ManyK(_coconut_union__Frame, _coconut.NamedTuple("_ManyK", [("repeated", 'Parsec'), ("items", 'T.Any'), ("start", 'int'), ("state", '_St'), ("hints", '_Hints')]), _coconut.union_variant):  #278 (line in Coconut source)
    __slots__ = ()  #278 (line in Coconut source)
    _coconut_is_data = True  #278 (line in Coconut source)
    __match_args__ = ('repeated', 'items', 'start', 'state', 'hints')  #278 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #278 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #278 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #278 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #278 (line in Coconut source)
    def __eq__(self, other):  #278 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #278 (line in Coconut source)
    def __hash__(self):  #278 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #278 (line in Coconut source)
    if not TYPE_CHECKING:  #278 (line in Coconut source)
        repeated: Parsec  #278 (line in Coconut source)
        items: T.Any  #278 (line in Coconut source)
        start: int  #278 (line in Coconut source)
        state: _St  #278 (line in Coconut source)
        hints: _Hints  #278 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #278 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #278 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #278 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #278 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #278 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (repeated, items, start, state, hints,) = _coconut.data_field_getters(5)  #278 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #278 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('repeated', 'items', 'start', 'state', 'hints'))  #278 (line in Coconut source)
class _TryK(_coconut_union__Frame, _coconut.NamedTuple("_TryK", [("start", 'int'), ("state", '_St')]), _coconut.union_variant):  #279 (line in Coconut source)
    __slots__ = ()  #279 (line in Coconut source)
    _coconut_is_data = True  #279 (line in Coconut source)
    __match_args__ = ('start', 'state')  #279 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #279 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #279 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #279 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #279 (line in Coconut source)
    def __eq__(self, other):  #279 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #279 (line in Coconut source)
    def __hash__(self):  #279 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #279 (line in Coconut source)
    if not TYPE_CHECKING:  #279 (line in Coconut source)
        start: int  #279 (line in Coconut source)
        state: _St  #279 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #279 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #279 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #279 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #279 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #279 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (start, state,) = _coconut.data_field_getters(2)  #279 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #279 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('start', 'state'))  #279 (line in Coconut source)
class _LabelK(_coconut_union__Frame, _coconut.NamedTuple("_LabelK", [("name", 'str')]), _coconut.union_variant):  #280 (line in Coconut source)
    __slots__ = ()  #280 (line in Coconut source)
    _coconut_is_data = True  #280 (line in Coconut source)
    __match_args__ = ('name',)  #280 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #280 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #280 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #280 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #280 (line in Coconut source)
    def __eq__(self, other):  #280 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #280 (line in Coconut source)
    def __hash__(self):  #280 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #280 (line in Coconut source)
    if not TYPE_CHECKING:  #280 (line in Coconut source)
        name: str  #280 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #280 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #280 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #280 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #280 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #280 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (name,) = _coconut.data_field_getters(1)  #280 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #280 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('name',))  #280 (line in Coconut source)
class _LookAheadK(_coconut_union__Frame, _coconut.NamedTuple("_LookAheadK", [("start", 'int'), ("state", '_St')]), _coconut.union_variant):  #281 (line in Coconut source)
    __slots__ = ()  #281 (line in Coconut source)
    _coconut_is_data = True  #281 (line in Coconut source)
    __match_args__ = ('start', 'state')  #281 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #281 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #281 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #281 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #281 (line in Coconut source)
    def __eq__(self, other):  #281 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #281 (line in Coconut source)
    def __hash__(self):  #281 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #281 (line in Coconut source)
    if not TYPE_CHECKING:  #281 (line in Coconut source)
        start: int  #281 (line in Coconut source)
        state: _St  #281 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #281 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #281 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #281 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #281 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #281 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (start, state,) = _coconut.data_field_getters(2)  #281 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #281 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('start', 'state'))  #281 (line in Coconut source)
class _NotFollowedByK(_coconut_union__Frame, _coconut.NamedTuple("_NotFollowedByK", [("start", 'int'), ("state", '_St')]), _coconut.union_variant):  #282 (line in Coconut source)
    __slots__ = ()  #282 (line in Coconut source)
    _coconut_is_data = True  #282 (line in Coconut source)
    __match_args__ = ('start', 'state')  #282 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #282 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #282 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #282 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #282 (line in Coconut source)
    def __eq__(self, other):  #282 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #282 (line in Coconut source)
    def __hash__(self):  #282 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #282 (line in Coconut source)
    if not TYPE_CHECKING:  #282 (line in Coconut source)
        start: int  #282 (line in Coconut source)
        state: _St  #282 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #282 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #282 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #282 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #282 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #282 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (start, state,) = _coconut.data_field_getters(2)  #282 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #282 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('start', 'state'))  #282 (line in Coconut source)
class _RecoverK(_coconut_union__Frame, _coconut.NamedTuple("_RecoverK", [("handler", '_coconut.typing.Callable[[ParseError], T.Any]')]), _coconut.union_variant):  #283 (line in Coconut source)
    __slots__ = ()  #283 (line in Coconut source)
    _coconut_is_data = True  #283 (line in Coconut source)
    __match_args__ = ('handler',)  #283 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #283 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #283 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #283 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #283 (line in Coconut source)
    def __eq__(self, other):  #283 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #283 (line in Coconut source)
    def __hash__(self):  #283 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #283 (line in Coconut source)
    if not TYPE_CHECKING:  #283 (line in Coconut source)
        handler: _coconut.typing.Callable[[ParseError], T.Any]  #283 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #283 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #283 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #283 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #283 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #283 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (handler,) = _coconut.data_field_getters(1)  #283 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #283 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('handler',))  #283 (line in Coconut source)
class _RecoveringK(_coconut_union__Frame, _coconut.NamedTuple("_RecoveringK", [("failed", '_Failed')]), _coconut.union_variant):  #284 (line in Coconut source)
    __slots__ = ()  #284 (line in Coconut source)
    _coconut_is_data = True  #284 (line in Coconut source)
    __match_args__ = ('failed',)  #284 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #284 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #284 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #284 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #284 (line in Coconut source)
    def __eq__(self, other):  #284 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #284 (line in Coconut source)
    def __hash__(self):  #284 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #284 (line in Coconut source)
    if not TYPE_CHECKING:  #284 (line in Coconut source)
        failed: _Failed  #284 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #284 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #284 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #284 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #284 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #284 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (failed,) = _coconut.data_field_getters(1)  #284 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #284 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('failed',))  #284 (line in Coconut source)
class _ObserveK(_coconut_union__Frame, _coconut.collections.namedtuple("_ObserveK", ()), _coconut.union_variant):  #285 (line in Coconut source)
    __slots__ = ()  #285 (line in Coconut source)
    _coconut_is_data = True  #285 (line in Coconut source)
    __match_args__ = ()  #285 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #285 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #285 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #285 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #285 (line in Coconut source)
    def __eq__(self, other):  #285 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #285 (line in Coconut source)
    def __hash__(self):  #285 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #285 (line in Coconut source)
    if not TYPE_CHECKING:  #285 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #285 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #285 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #285 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #285 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #285 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #285 (line in Coconut source)

class _WatchK(_coconut_union__Frame, _coconut.NamedTuple("_WatchK", [("report", 'T.Any'), ("start", 'int'), ("state", '_St')]), _coconut.union_variant):  #286 (line in Coconut source)
    __slots__ = ()  #286 (line in Coconut source)
    _coconut_is_data = True  #286 (line in Coconut source)
    __match_args__ = ('report', 'start', 'state')  #286 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #286 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #286 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #286 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #286 (line in Coconut source)
    def __eq__(self, other):  #286 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #286 (line in Coconut source)
    def __hash__(self):  #286 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #286 (line in Coconut source)
    if not TYPE_CHECKING:  #286 (line in Coconut source)
        report: T.Any  #286 (line in Coconut source)
        start: int  #286 (line in Coconut source)
        state: _St  #286 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #286 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #286 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #286 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #286 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #286 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (report, start, state,) = _coconut.data_field_getters(3)  #286 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #286 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('report', 'start', 'state'))  #286 (line in Coconut source)


if TYPE_CHECKING:  #272 (line in Coconut source)
    _Frame = _BindK | _MapK | _ThenK | _AltK | _OrElseK | _ManyK | _TryK | _LabelK | _LookAheadK | _NotFollowedByK | _RecoverK | _RecoveringK | _ObserveK | _WatchK  #272 (line in Coconut source)
else:  #272 (line in Coconut source)
    _coconut_union__Frame.__union_variants__ = (_BindK, _MapK, _ThenK, _AltK, _OrElseK, _ManyK, _TryK, _LabelK, _LookAheadK, _NotFollowedByK, _RecoverK, _RecoveringK, _ObserveK, _WatchK)  #272 (line in Coconut source)
    _coconut_union__Frame.__union__ = _coconut_union__Frame  #272 (line in Coconut source)
    _Frame = _coconut_union__Frame  #272 (line in Coconut source)

if TYPE_CHECKING:  #289 (line in Coconut source)
    _Stack = _coconut.TypeAliasType("_Stack", 'T.Tuple[T.Any, ...]')  # type: _coconut.typing.TypeAlias  #289 (line in Coconut source)
else:  #289 (line in Coconut source)
    _Stack = _coconut_type_alias('_Stack', 'T.Tuple[T.Any, ...]', _coconut.globals())  #289 (line in Coconut source)



@_coconut_tco  #292 (line in Coconut source)
def _parse(node: Parsec, idx: int, st: _St, stack: _Stack) -> _Reply:  #292 (line in Coconut source)
    while True:  #292 (line in Coconut source)
        _coconut_case_match_to_2 = node  #293 (line in Coconut source)
        _coconut_case_match_check_2 = False  # type: _coconut.bool  #294 (line in Coconut source)
        if TYPE_CHECKING:  #294 (line in Coconut source)
            _coconut_case_match_to_2_orig = _coconut_case_match_to_2  #294 (line in Coconut source)
            _coconut_match_set_name_run = _coconut_sentinel  #294 (line in Coconut source)
            run = _coconut_sentinel  #294 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_2, _Prim):  #294 (line in Coconut source)
            _coconut_match_temp_37 = _coconut_match_data_fields(_coconut_case_match_to_2, _Prim, '_Prim', 1)  #294 (line in Coconut source)
            if _coconut_match_temp_37 is not None:  #294 (line in Coconut source)
                _coconut_match_set_name_run = _coconut_match_temp_37[0]  #294 (line in Coconut source)
                _coconut_case_match_check_2 = True  #294 (line in Coconut source)
        if _coconut_case_match_check_2:  #294 (line in Coconut source)
            run = _coconut_match_set_name_run  #294 (line in Coconut source)
        if _coconut_case_match_check_2 is True:  #294 (line in Coconut source)
            reply = run(st, idx)  #295 (line in Coconut source)
            if (isinstance)(reply, _Ok):  #298 (line in Coconut source)
                return _coconut_tail_call_of(_succeed)(reply, stack)  #297 (line in Coconut source)
            return _coconut_tail_call_of(_fail)(T.cast(_Failed, reply), stack)  #299 (line in Coconut source)
        if _coconut_case_match_check_2 is False:  #301 (line in Coconut source)
            if TYPE_CHECKING:  #301 (line in Coconut source)
                _coconut_case_match_to_2 = _coconut_case_match_to_2_orig  #301 (line in Coconut source)
                _coconut_match_set_name_p = _coconut_sentinel  #301 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_sentinel  #301 (line in Coconut source)
                p = _coconut_sentinel  #301 (line in Coconut source)
                func = _coconut_sentinel  #301 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_2, _Bind):  #301 (line in Coconut source)
                _coconut_match_temp_38 = _coconut_match_data_fields(_coconut_case_match_to_2, _Bind, '_Bind', 3)  #301 (line in Coconut source)
                if _coconut_match_temp_38 is not None:  #301 (line in Coconut source)
                    _coconut_match_set_name_p = _coconut_match_temp_38[0]  #301 (line in Coconut source)
                    _coconut_match_set_name_func = _coconut_match_temp_38[1]  #301 (line in Coconut source)
                    _coconut_case_match_check_2 = True  #301 (line in Coconut source)
            if _coconut_case_match_check_2:  #301 (line in Coconut source)
                p = _coconut_match_set_name_p  #301 (line in Coconut source)
                func = _coconut_match_set_name_func  #301 (line in Coconut source)
            if _coconut_case_match_check_2 is True:  #301 (line in Coconut source)
                try:  #302 (line in Coconut source)
                    _coconut_tre_check_0 = _parse is _coconut_recursive_func_1  #302 (line in Coconut source)
                except _coconut.NameError:  #302 (line in Coconut source)
                    _coconut_tre_check_0 = False  #302 (line in Coconut source)
                if not TYPE_CHECKING and _coconut_tre_check_0:  #302 (line in Coconut source)
                    (node, idx, st, stack,) = (p, idx, st, (_BindK(func), stack),)  #302 (line in Coconut source)
                    continue  #302 (line in Coconut source)
                else:  #302 (line in Coconut source)
                    return _coconut_tail_call_of(_parse)(p, idx, st, (_BindK(func), stack))  #302 (line in Coconut source)

        if _coconut_case_match_check_2 is False:  #303 (line in Coconut source)
            if TYPE_CHECKING:  #303 (line in Coconut source)
                _coconut_case_match_to_2 = _coconut_case_match_to_2_orig  #303 (line in Coconut source)
                _coconut_match_set_name_mapped = _coconut_sentinel  #303 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_sentinel  #303 (line in Coconut source)
                mapped = _coconut_sentinel  #303 (line in Coconut source)
                func = _coconut_sentinel  #303 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_2, _Map):  #303 (line in Coconut source)
                _coconut_match_temp_39 = _coconut_match_data_fields(_coconut_case_match_to_2, _Map, '_Map', 2)  #303 (line in Coconut source)
                if _coconut_match_temp_39 is not None:  #303 (line in Coconut source)
                    _coconut_match_set_name_mapped = _coconut_match_temp_39[0]  #303 (line in Coconut source)
                    _coconut_match_set_name_func = _coconut_match_temp_39[1]  #303 (line in Coconut source)
                    _coconut_case_match_check_2 = True  #303 (line in Coconut source)
            if _coconut_case_match_check_2:  #303 (line in Coconut source)
                mapped = _coconut_match_set_name_mapped  #303 (line in Coconut source)
                func = _coconut_match_set_name_func  #303 (line in Coconut source)
            if _coconut_case_match_check_2 is True:  #303 (line in Coconut source)
                try:  #304 (line in Coconut source)
                    _coconut_tre_check_0 = _parse is _coconut_recursive_func_1  #304 (line in Coconut source)
                except _coconut.NameError:  #304 (line in Coconut source)
                    _coconut_tre_check_0 = False  #304 (line in Coconut source)
                if not TYPE_CHECKING and _coconut_tre_check_0:  #304 (line in Coconut source)
                    (node, idx, st, stack,) = (mapped, idx, st, (_MapK(func), stack),)  #304 (line in Coconut source)
                    continue  #304 (line in Coconut source)
                else:  #304 (line in Coconut source)
                    return _coconut_tail_call_of(_parse)(mapped, idx, st, (_MapK(func), stack))  #304 (line in Coconut source)

        if _coconut_case_match_check_2 is False:  #305 (line in Coconut source)
            if TYPE_CHECKING:  #305 (line in Coconut source)
                _coconut_case_match_to_2 = _coconut_case_match_to_2_orig  #305 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  #305 (line in Coconut source)
                x = _coconut_sentinel  #305 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_2, _Pure):  #305 (line in Coconut source)
                _coconut_match_temp_40 = _coconut_match_data_fields(_coconut_case_match_to_2, _Pure, '_Pure', 1)  #305 (line in Coconut source)
                if _coconut_match_temp_40 is not None:  #305 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_40[0]  #305 (line in Coconut source)
                    _coconut_case_match_check_2 = True  #305 (line in Coconut source)
            if _coconut_case_match_check_2:  #305 (line in Coconut source)
                x = _coconut_match_set_name_x  #305 (line in Coconut source)
            if _coconut_case_match_check_2 is True:  #305 (line in Coconut source)
                return _coconut_tail_call_of(_succeed)(_Ok(x, idx, st, _no_hints, False), stack)  #306 (line in Coconut source)
        if _coconut_case_match_check_2 is False:  #307 (line in Coconut source)
            if TYPE_CHECKING:  #307 (line in Coconut source)
                _coconut_case_match_to_2 = _coconut_case_match_to_2_orig  #307 (line in Coconut source)
                _coconut_match_set_name_left = _coconut_sentinel  #307 (line in Coconut source)
                _coconut_match_set_name_right = _coconut_sentinel  #307 (line in Coconut source)
                left = _coconut_sentinel  #307 (line in Coconut source)
                right = _coconut_sentinel  #307 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_2, _Alt):  #307 (line in Coconut source)
                _coconut_match_temp_41 = _coconut_match_data_fields(_coconut_case_match_to_2, _Alt, '_Alt', 2)  #307 (line in Coconut source)
                if _coconut_match_temp_41 is not None:  #307 (line in Coconut source)
                    _coconut_match_set_name_left = _coconut_match_temp_41[0]  #307 (line in Coconut source)
                    _coconut_match_set_name_right = _coconut_match_temp_41[1]  #307 (line in Coconut source)
                    _coconut_case_match_check_2 = True  #307 (line in Coconut source)
            if _coconut_case_match_check_2:  #307 (line in Coconut source)
                left = _coconut_match_set_name_left  #307 (line in Coconut source)
                right = _coconut_match_set_name_right  #307 (line in Coconut source)
            if _coconut_case_match_check_2 is True:  #307 (line in Coconut source)
                try:  #308 (line in Coconut source)
                    _coconut_tre_check_0 = _parse is _coconut_recursive_func_1  #308 (line in Coconut source)
                except _coconut.NameError:  #308 (line in Coconut source)
                    _coconut_tre_check_0 = False  #308 (line in Coconut source)
                if not TYPE_CHECKING and _coconut_tre_check_0:  #308 (line in Coconut source)
                    (node, idx, st, stack,) = (left, idx, st, (_AltK(right, idx, st), stack),)  #308 (line in Coconut source)
                    continue  #308 (line in Coconut source)
                else:  #308 (line in Coconut source)
                    return _coconut_tail_call_of(_parse)(left, idx, st, (_AltK(right, idx, st), stack))  #308 (line in Coconut source)

        if _coconut_case_match_check_2 is False:  #309 (line in Coconut source)
            if TYPE_CHECKING:  #309 (line in Coconut source)
                _coconut_case_match_to_2 = _coconut_case_match_to_2_orig  #309 (line in Coconut source)
                _coconut_match_set_name_labelled = _coconut_sentinel  #309 (line in Coconut source)
                _coconut_match_set_name_name = _coconut_sentinel  #309 (line in Coconut source)
                labelled = _coconut_sentinel  #309 (line in Coconut source)
                name = _coconut_sentinel  #309 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_2, _Label):  #309 (line in Coconut source)
                _coconut_match_temp_42 = _coconut_match_data_fields(_coconut_case_match_to_2, _Label, '_Label', 2)  #309 (line in Coconut source)
                if _coconut_match_temp_42 is not None:  #309 (line in Coconut source)
                    _coconut_match_set_name_labelled = _coconut_match_temp_42[0]  #309 (line in Coconut source)
                    _coconut_match_set_name_name = _coconut_match_temp_42[1]  #309 (line in Coconut source)
                    _coconut_case_match_check_2 = True  #309 (line in Coconut source)
            if _coconut_case_match_check_2:  #309 (line in Coconut source)
                labelled = _coconut_match_set_name_labelled  #309 (line in Coconut source)
                name = _coconut_match_set_name_name  #309 (line in Coconut source)
            if _coconut_case_match_check_2 is True:  #309 (line in Coconut source)
                try:  #310 (line in Coconut source)
                    _coconut_tre_check_0 = _parse is _coconut_recursive_func_1  #310 (line in Coconut source)
                except _coconut.NameError:  #310 (line in Coconut source)
                    _coconut_tre_check_0 = False  #310 (line in Coconut source)
                if not TYPE_CHECKING and _coconut_tre_check_0:  #310 (line in Coconut source)
                    (node, idx, st, stack,) = (labelled, idx, st, (_LabelK(name), stack),)  #310 (line in Coconut source)
                    continue  #310 (line in Coconut source)
                else:  #310 (line in Coconut source)
                    return _coconut_tail_call_of(_parse)(labelled, idx, st, (_LabelK(name), stack))  #310 (line in Coconut source)

        if _coconut_case_match_check_2 is False:  #311 (line in Coconut source)
            if TYPE_CHECKING:  #311 (line in Coconut source)
                _coconut_case_match_to_2 = _coconut_case_match_to_2_orig  #311 (line in Coconut source)
                _coconut_match_set_name_repeated = _coconut_sentinel  #311 (line in Coconut source)
                repeated = _coconut_sentinel  #311 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_2, _Many):  #311 (line in Coconut source)
                _coconut_match_temp_43 = _coconut_match_data_fields(_coconut_case_match_to_2, _Many, '_Many', 1)  #311 (line in Coconut source)
                if _coconut_match_temp_43 is not None:  #311 (line in Coconut source)
                    _coconut_match_set_name_repeated = _coconut_match_temp_43[0]  #311 (line in Coconut source)
                    _coconut_case_match_check_2 = True  #311 (line in Coconut source)
            if _coconut_case_match_check_2:  #311 (line in Coconut source)
                repeated = _coconut_match_set_name_repeated  #311 (line in Coconut source)
            if _coconut_case_match_check_2 is True:  #311 (line in Coconut source)
                try:  #312 (line in Coconut source)
                    _coconut_tre_check_0 = _parse is _coconut_recursive_func_1  #312 (line in Coconut source)
                except _coconut.NameError:  #312 (line in Coconut source)
                    _coconut_tre_check_0 = False  #312 (line in Coconut source)
                if not TYPE_CHECKING and _coconut_tre_check_0:  #312 (line in Coconut source)
                    (node, idx, st, stack,) = (  #312 (line in Coconut source)
                        repeated, idx, st, (_ManyK(repeated, (), idx, st, _no_hints), stack),)  #313 (line in Coconut source)
                    continue  #312 (line in Coconut source)
                else:  #312 (line in Coconut source)
                    return _coconut_tail_call_of(_parse)(  #312 (line in Coconut source)
                        repeated, idx, st, (_ManyK(repeated, (), idx, st, _no_hints), stack))  #313 (line in Coconut source)

        if _coconut_case_match_check_2 is False:  #315 (line in Coconut source)
            if TYPE_CHECKING:  #315 (line in Coconut source)
                _coconut_case_match_to_2 = _coconut_case_match_to_2_orig  #315 (line in Coconut source)
                _coconut_match_set_name_thunk = _coconut_sentinel  #315 (line in Coconut source)
                thunk = _coconut_sentinel  #315 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_2, _Lazy):  #315 (line in Coconut source)
                _coconut_match_temp_44 = _coconut_match_data_fields(_coconut_case_match_to_2, _Lazy, '_Lazy', 1)  #315 (line in Coconut source)
                if _coconut_match_temp_44 is not None:  #315 (line in Coconut source)
                    _coconut_match_set_name_thunk = _coconut_match_temp_44[0]  #315 (line in Coconut source)
                    _coconut_case_match_check_2 = True  #315 (line in Coconut source)
            if _coconut_case_match_check_2:  #315 (line in Coconut source)
                thunk = _coconut_match_set_name_thunk  #315 (line in Coconut source)
            if _coconut_case_match_check_2 is True:  #315 (line in Coconut source)
                try:  #316 (line in Coconut source)
                    _coconut_tre_check_0 = _parse is _coconut_recursive_func_1  #316 (line in Coconut source)
                except _coconut.NameError:  #316 (line in Coconut source)
                    _coconut_tre_check_0 = False  #316 (line in Coconut source)
                if not TYPE_CHECKING and _coconut_tre_check_0:  #316 (line in Coconut source)
                    (node, idx, st, stack,) = (asParsec(thunk()), idx, st, stack,)  #316 (line in Coconut source)
                    continue  #316 (line in Coconut source)
                else:  #316 (line in Coconut source)
                    return _coconut_tail_call_of(_parse)(asParsec(thunk()), idx, st, stack)  #316 (line in Coconut source)

        if _coconut_case_match_check_2 is False:  #317 (line in Coconut source)
            if TYPE_CHECKING:  #317 (line in Coconut source)
                _coconut_case_match_to_2 = _coconut_case_match_to_2_orig  #317 (line in Coconut source)
                _coconut_match_set_name_inner = _coconut_sentinel  #317 (line in Coconut source)
                inner = _coconut_sentinel  #317 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_2, _Try):  #317 (line in Coconut source)
                _coconut_match_temp_45 = _coconut_match_data_fields(_coconut_case_match_to_2, _Try, '_Try', 1)  #317 (line in Coconut source)
                if _coconut_match_temp_45 is not None:  #317 (line in Coconut source)
                    _coconut_match_set_name_inner = _coconut_match_temp_45[0]  #317 (line in Coconut source)
                    _coconut_case_match_check_2 = True  #317 (line in Coconut source)
            if _coconut_case_match_check_2:  #317 (line in Coconut source)
                inner = _coconut_match_set_name_inner  #317 (line in Coconut source)
            if _coconut_case_match_check_2 is True:  #317 (line in Coconut source)
                try:  #318 (line in Coconut source)
                    _coconut_tre_check_0 = _parse is _coconut_recursive_func_1  #318 (line in Coconut source)
                except _coconut.NameError:  #318 (line in Coconut source)
                    _coconut_tre_check_0 = False  #318 (line in Coconut source)
                if not TYPE_CHECKING and _coconut_tre_check_0:  #318 (line in Coconut source)
                    (node, idx, st, stack,) = (inner, idx, st, (_TryK(idx, st), stack),)  #318 (line in Coconut source)
                    continue  #318 (line in Coconut source)
                else:  #318 (line in Coconut source)
                    return _coconut_tail_call_of(_parse)(inner, idx, st, (_TryK(idx, st), stack))  #318 (line in Coconut source)

        if _coconut_case_match_check_2 is False:  #319 (line in Coconut source)
            if TYPE_CHECKING:  #319 (line in Coconut source)
                _coconut_case_match_to_2 = _coconut_case_match_to_2_orig  #319 (line in Coconut source)
                _coconut_match_set_name_ahead = _coconut_sentinel  #319 (line in Coconut source)
                ahead = _coconut_sentinel  #319 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_2, _LookAhead):  #319 (line in Coconut source)
                _coconut_match_temp_46 = _coconut_match_data_fields(_coconut_case_match_to_2, _LookAhead, '_LookAhead', 1)  #319 (line in Coconut source)
                if _coconut_match_temp_46 is not None:  #319 (line in Coconut source)
                    _coconut_match_set_name_ahead = _coconut_match_temp_46[0]  #319 (line in Coconut source)
                    _coconut_case_match_check_2 = True  #319 (line in Coconut source)
            if _coconut_case_match_check_2:  #319 (line in Coconut source)
                ahead = _coconut_match_set_name_ahead  #319 (line in Coconut source)
            if _coconut_case_match_check_2 is True:  #319 (line in Coconut source)
                try:  #320 (line in Coconut source)
                    _coconut_tre_check_0 = _parse is _coconut_recursive_func_1  #320 (line in Coconut source)
                except _coconut.NameError:  #320 (line in Coconut source)
                    _coconut_tre_check_0 = False  #320 (line in Coconut source)
                if not TYPE_CHECKING and _coconut_tre_check_0:  #320 (line in Coconut source)
                    (node, idx, st, stack,) = (ahead, idx, st, (_LookAheadK(idx, st), stack),)  #320 (line in Coconut source)
                    continue  #320 (line in Coconut source)
                else:  #320 (line in Coconut source)
                    return _coconut_tail_call_of(_parse)(ahead, idx, st, (_LookAheadK(idx, st), stack))  #320 (line in Coconut source)

        if _coconut_case_match_check_2 is False:  #321 (line in Coconut source)
            if TYPE_CHECKING:  #321 (line in Coconut source)
                _coconut_case_match_to_2 = _coconut_case_match_to_2_orig  #321 (line in Coconut source)
                _coconut_match_set_name_unwanted = _coconut_sentinel  #321 (line in Coconut source)
                unwanted = _coconut_sentinel  #321 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_2, _NotFollowedBy):  #321 (line in Coconut source)
                _coconut_match_temp_47 = _coconut_match_data_fields(_coconut_case_match_to_2, _NotFollowedBy, '_NotFollowedBy', 1)  #321 (line in Coconut source)
                if _coconut_match_temp_47 is not None:  #321 (line in Coconut source)
                    _coconut_match_set_name_unwanted = _coconut_match_temp_47[0]  #321 (line in Coconut source)
                    _coconut_case_match_check_2 = True  #321 (line in Coconut source)
            if _coconut_case_match_check_2:  #321 (line in Coconut source)
                unwanted = _coconut_match_set_name_unwanted  #321 (line in Coconut source)
            if _coconut_case_match_check_2 is True:  #321 (line in Coconut source)
                try:  #322 (line in Coconut source)
                    _coconut_tre_check_0 = _parse is _coconut_recursive_func_1  #322 (line in Coconut source)
                except _coconut.NameError:  #322 (line in Coconut source)
                    _coconut_tre_check_0 = False  #322 (line in Coconut source)
                if not TYPE_CHECKING and _coconut_tre_check_0:  #322 (line in Coconut source)
                    (node, idx, st, stack,) = (unwanted, idx, st, (_NotFollowedByK(idx, st), stack),)  #322 (line in Coconut source)
                    continue  #322 (line in Coconut source)
                else:  #322 (line in Coconut source)
                    return _coconut_tail_call_of(_parse)(unwanted, idx, st, (_NotFollowedByK(idx, st), stack))  #322 (line in Coconut source)

        if _coconut_case_match_check_2 is False:  #323 (line in Coconut source)
            if TYPE_CHECKING:  #323 (line in Coconut source)
                _coconut_case_match_to_2 = _coconut_case_match_to_2_orig  #323 (line in Coconut source)
                _coconut_match_set_name_risky = _coconut_sentinel  #323 (line in Coconut source)
                _coconut_match_set_name_handler = _coconut_sentinel  #323 (line in Coconut source)
                risky = _coconut_sentinel  #323 (line in Coconut source)
                handler = _coconut_sentinel  #323 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_2, _Recover):  #323 (line in Coconut source)
                _coconut_match_temp_48 = _coconut_match_data_fields(_coconut_case_match_to_2, _Recover, '_Recover', 2)  #323 (line in Coconut source)
                if _coconut_match_temp_48 is not None:  #323 (line in Coconut source)
                    _coconut_match_set_name_risky = _coconut_match_temp_48[0]  #323 (line in Coconut source)
                    _coconut_match_set_name_handler = _coconut_match_temp_48[1]  #323 (line in Coconut source)
                    _coconut_case_match_check_2 = True  #323 (line in Coconut source)
            if _coconut_case_match_check_2:  #323 (line in Coconut source)
                risky = _coconut_match_set_name_risky  #323 (line in Coconut source)
                handler = _coconut_match_set_name_handler  #323 (line in Coconut source)
            if _coconut_case_match_check_2 is True:  #323 (line in Coconut source)
                try:  #324 (line in Coconut source)
                    _coconut_tre_check_0 = _parse is _coconut_recursive_func_1  #324 (line in Coconut source)
                except _coconut.NameError:  #324 (line in Coconut source)
                    _coconut_tre_check_0 = False  #324 (line in Coconut source)
                if not TYPE_CHECKING and _coconut_tre_check_0:  #324 (line in Coconut source)
                    (node, idx, st, stack,) = (risky, idx, st, (_RecoverK(handler), stack),)  #324 (line in Coconut source)
                    continue  #324 (line in Coconut source)
                else:  #324 (line in Coconut source)
                    return _coconut_tail_call_of(_parse)(risky, idx, st, (_RecoverK(handler), stack))  #324 (line in Coconut source)

        if _coconut_case_match_check_2 is False:  #325 (line in Coconut source)
            if TYPE_CHECKING:  #325 (line in Coconut source)
                _coconut_case_match_to_2 = _coconut_case_match_to_2_orig  #325 (line in Coconut source)
                _coconut_match_set_name_observed = _coconut_sentinel  #325 (line in Coconut source)
                observed = _coconut_sentinel  #325 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_2, _Observe):  #325 (line in Coconut source)
                _coconut_match_temp_49 = _coconut_match_data_fields(_coconut_case_match_to_2, _Observe, '_Observe', 1)  #325 (line in Coconut source)
                if _coconut_match_temp_49 is not None:  #325 (line in Coconut source)
                    _coconut_match_set_name_observed = _coconut_match_temp_49[0]  #325 (line in Coconut source)
                    _coconut_case_match_check_2 = True  #325 (line in Coconut source)
            if _coconut_case_match_check_2:  #325 (line in Coconut source)
                observed = _coconut_match_set_name_observed  #325 (line in Coconut source)
            if _coconut_case_match_check_2 is True:  #325 (line in Coconut source)
                try:  #326 (line in Coconut source)
                    _coconut_tre_check_0 = _parse is _coconut_recursive_func_1  #326 (line in Coconut source)
                except _coconut.NameError:  #326 (line in Coconut source)
                    _coconut_tre_check_0 = False  #326 (line in Coconut source)
                if not TYPE_CHECKING and _coconut_tre_check_0:  #326 (line in Coconut source)
                    (node, idx, st, stack,) = (observed, idx, st, (_ObserveK(), stack),)  #326 (line in Coconut source)
                    continue  #326 (line in Coconut source)
                else:  #326 (line in Coconut source)
                    return _coconut_tail_call_of(_parse)(observed, idx, st, (_ObserveK(), stack))  #326 (line in Coconut source)

        if _coconut_case_match_check_2 is False:  #327 (line in Coconut source)
            if TYPE_CHECKING:  #327 (line in Coconut source)
                _coconut_case_match_to_2 = _coconut_case_match_to_2_orig  #327 (line in Coconut source)
                _coconut_match_set_name_watched = _coconut_sentinel  #327 (line in Coconut source)
                _coconut_match_set_name_report = _coconut_sentinel  #327 (line in Coconut source)
                watched = _coconut_sentinel  #327 (line in Coconut source)
                report = _coconut_sentinel  #327 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_2, _Watch):  #327 (line in Coconut source)
                _coconut_match_temp_50 = _coconut_match_data_fields(_coconut_case_match_to_2, _Watch, '_Watch', 2)  #327 (line in Coconut source)
                if _coconut_match_temp_50 is not None:  #327 (line in Coconut source)
                    _coconut_match_set_name_watched = _coconut_match_temp_50[0]  #327 (line in Coconut source)
                    _coconut_match_set_name_report = _coconut_match_temp_50[1]  #327 (line in Coconut source)
                    _coconut_case_match_check_2 = True  #327 (line in Coconut source)
            if _coconut_case_match_check_2:  #327 (line in Coconut source)
                watched = _coconut_match_set_name_watched  #327 (line in Coconut source)
                report = _coconut_match_set_name_report  #327 (line in Coconut source)
            if _coconut_case_match_check_2 is True:  #327 (line in Coconut source)
                try:  #328 (line in Coconut source)
                    _coconut_tre_check_0 = _parse is _coconut_recursive_func_1  #328 (line in Coconut source)
                except _coconut.NameError:  #328 (line in Coconut source)
                    _coconut_tre_check_0 = False  #328 (line in Coconut source)
                if not TYPE_CHECKING and _coconut_tre_check_0:  #328 (line in Coconut source)
                    (node, idx, st, stack,) = (watched, idx, st, (_WatchK(report, idx, st), stack),)  #328 (line in Coconut source)
                    continue  #328 (line in Coconut source)
                else:  #328 (line in Coconut source)
                    return _coconut_tail_call_of(_parse)(watched, idx, st, (_WatchK(report, idx, st), stack))  #328 (line in Coconut source)



        if _coconut_case_match_check_2 is False:  #293 (line in Coconut source)
            if TYPE_CHECKING:  #293 (line in Coconut source)
                _coconut_case_match_to_2 = _coconut_case_match_to_2_orig  #293 (line in Coconut source)
                if _coconut.isinstance(_coconut_case_match_to_2, _Prim) or _coconut.isinstance(_coconut_case_match_to_2, _Bind) or _coconut.isinstance(_coconut_case_match_to_2, _Map) or _coconut.isinstance(_coconut_case_match_to_2, _Pure) or _coconut.isinstance(_coconut_case_match_to_2, _Alt) or _coconut.isinstance(_coconut_case_match_to_2, _Label) or _coconut.isinstance(_coconut_case_match_to_2, _Many) or _coconut.isinstance(_coconut_case_match_to_2, _Lazy) or _coconut.isinstance(_coconut_case_match_to_2, _Try) or _coconut.isinstance(_coconut_case_match_to_2, _LookAhead) or _coconut.isinstance(_coconut_case_match_to_2, _NotFollowedBy) or _coconut.isinstance(_coconut_case_match_to_2, _Recover) or _coconut.isinstance(_coconut_case_match_to_2, _Observe) or _coconut.isinstance(_coconut_case_match_to_2, _Watch):  #293 (line in Coconut source)
                    _coconut.match_already_handled()  #293 (line in Coconut source)
                else:  #293 (line in Coconut source)
                    _coconut.match_must_be_total(_coconut_case_match_to_2)  #293 (line in Coconut source)
                    _coconut.match_unhandled(_coconut_case_match_to_2)  #293 (line in Coconut source)
                try: assert not _coconut.isinstance(node, (_Prim, _Bind, _Map, _Pure, _Alt, _Label, _Many, _Lazy, _Try, _LookAhead, _NotFollowedBy, _Recover, _Observe, _Watch))  #293 (line in Coconut source)
                finally: pass  #293 (line in Coconut source)
        return None  #292 (line in Coconut source)
_coconut_recursive_func_1 = _parse  #292 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_parse)  #292 (line in Coconut source)


@_coconut_tco  #331 (line in Coconut source)
def _succeed(ok: _Ok, stack: _Stack) -> _Reply:  #331 (line in Coconut source)
    while True:  #331 (line in Coconut source)
        if not stack:  #332 (line in Coconut source)
            return ok  #333 (line in Coconut source)
        frame: _Frame = stack[0]  #334 (line in Coconut source)
        above = stack[1]  #335 (line in Coconut source)
        _coconut_case_match_to_3 = frame  #336 (line in Coconut source)
        _coconut_case_match_check_3 = False  # type: _coconut.bool  #337 (line in Coconut source)
        if TYPE_CHECKING:  #337 (line in Coconut source)
            _coconut_case_match_to_3_orig = _coconut_case_match_to_3  #337 (line in Coconut source)
            _coconut_match_set_name_func = _coconut_sentinel  #337 (line in Coconut source)
            func = _coconut_sentinel  #337 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_3, _BindK):  #337 (line in Coconut source)
            _coconut_match_temp_51 = _coconut_case_match_to_3 if _coconut_type(_coconut_case_match_to_3) is _BindK and _coconut.len(_coconut_case_match_to_3) == 1 else _coconut_match_data_fields(_coconut_case_match_to_3, _BindK, '_BindK', 1)  #337 (line in Coconut source)
            if _coconut_match_temp_51 is not None:  #337 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_match_temp_51[0]  #337 (line in Coconut source)
                _coconut_case_match_check_3 = True  #337 (line in Coconut source)
        if _coconut_case_match_check_3:  #337 (line in Coconut source)
            func = _coconut_match_set_name_func  #337 (line in Coconut source)
        if _coconut_case_match_check_3 is True:  #337 (line in Coconut source)
            return _coconut_tail_call_of(_parse)(  #338 (line in Coconut source)
                asParsec(func(ok.value)),  #339 (line in Coconut source)
                ok.index,  #340 (line in Coconut source)
                ok.state,  #341 (line in Coconut source)
                _then(ok.hints, ok.consumed, above))  #342 (line in Coconut source)
        if _coconut_case_match_check_3 is False:  #344 (line in Coconut source)
            if TYPE_CHECKING:  #344 (line in Coconut source)
                _coconut_case_match_to_3 = _coconut_case_match_to_3_orig  #344 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_sentinel  #344 (line in Coconut source)
                func = _coconut_sentinel  #344 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_3, _MapK):  #344 (line in Coconut source)
                _coconut_match_temp_52 = _coconut_case_match_to_3 if _coconut_type(_coconut_case_match_to_3) is _MapK and _coconut.len(_coconut_case_match_to_3) == 1 else _coconut_match_data_fields(_coconut_case_match_to_3, _MapK, '_MapK', 1)  #344 (line in Coconut source)
                if _coconut_match_temp_52 is not None:  #344 (line in Coconut source)
                    _coconut_match_set_name_func = _coconut_match_temp_52[0]  #344 (line in Coconut source)
                    _coconut_case_match_check_3 = True  #344 (line in Coconut source)
            if _coconut_case_match_check_3:  #344 (line in Coconut source)
                func = _coconut_match_set_name_func  #344 (line in Coconut source)
            if _coconut_case_match_check_3 is True:  #344 (line in Coconut source)
                try:  #345 (line in Coconut source)
                    _coconut_tre_check_0 = _succeed is _coconut_recursive_func_2  #345 (line in Coconut source)
                except _coconut.NameError:  #345 (line in Coconut source)
                    _coconut_tre_check_0 = False  #345 (line in Coconut source)
                if _coconut_tre_check_0:  #345 (line in Coconut source)
                    (ok, stack,) = (  #345 (line in Coconut source)
                        _Ok(func(ok.value), ok.index, ok.state, ok.hints, ok.consumed), above,)  #346 (line in Coconut source)
                    continue  #345 (line in Coconut source)
                else:  #345 (line in Coconut source)
                    return _coconut_tail_call_of(_succeed)(  #345 (line in Coconut source)
                        _Ok(func(ok.value), ok.index, ok.state, ok.hints, ok.consumed), above)  #346 (line in Coconut source)

        if _coconut_case_match_check_3 is False:  #348 (line in Coconut source)
            if TYPE_CHECKING:  #348 (line in Coconut source)
                _coconut_case_match_to_3 = _coconut_case_match_to_3_orig  #348 (line in Coconut source)
                _coconut_match_set_name_hints = _coconut_sentinel  #348 (line in Coconut source)
                _coconut_match_set_name_consumed = _coconut_sentinel  #348 (line in Coconut source)
                hints = _coconut_sentinel  #348 (line in Coconut source)
                consumed = _coconut_sentinel  #348 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_3, _ThenK):  #348 (line in Coconut source)
                _coconut_match_temp_53 = _coconut_case_match_to_3 if _coconut_type(_coconut_case_match_to_3) is _ThenK and _coconut.len(_coconut_case_match_to_3) == 2 else _coconut_match_data_fields(_coconut_case_match_to_3, _ThenK, '_ThenK', 2)  #348 (line in Coconut source)
                if _coconut_match_temp_53 is not None:  #348 (line in Coconut source)
                    _coconut_match_set_name_hints = _coconut_match_temp_53[0]  #348 (line in Coconut source)
                    _coconut_match_set_name_consumed = _coconut_match_temp_53[1]  #348 (line in Coconut source)
                    _coconut_case_match_check_3 = True  #348 (line in Coconut source)
            if _coconut_case_match_check_3:  #348 (line in Coconut source)
                hints = _coconut_match_set_name_hints  #348 (line in Coconut source)
                consumed = _coconut_match_set_name_consumed  #348 (line in Coconut source)
            if _coconut_case_match_check_3 is True:  #348 (line in Coconut source)
                try:  #349 (line in Coconut source)
                    _coconut_tre_check_0 = _succeed is _coconut_recursive_func_2  #349 (line in Coconut source)
                except _coconut.NameError:  #349 (line in Coconut source)
                    _coconut_tre_check_0 = False  #349 (line in Coconut source)
                if _coconut_tre_check_0:  #349 (line in Coconut source)
                    (ok, stack,) = (  #349 (line in Coconut source)
                        ok if ok.consumed else _Ok(  #350 (line in Coconut source)
                            ok.value, ok.index, ok.state, hints | ok.hints, consumed),  #351 (line in Coconut source)
                        above,)  #353 (line in Coconut source)
                    continue  #349 (line in Coconut source)
                else:  #349 (line in Coconut source)
                    return _coconut_tail_call_of(_succeed)(  #349 (line in Coconut source)
                        ok if ok.consumed else _Ok(  #350 (line in Coconut source)
                            ok.value, ok.index, ok.state, hints | ok.hints, consumed),  #351 (line in Coconut source)
                        above)  #353 (line in Coconut source)

        if _coconut_case_match_check_3 is False:  #355 (line in Coconut source)
            if TYPE_CHECKING:  #355 (line in Coconut source)
                _coconut_case_match_to_3 = _coconut_case_match_to_3_orig  #355 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_3, _AltK):  #355 (line in Coconut source)
                _coconut_match_temp_54 = _coconut_case_match_to_3 if _coconut_type(_coconut_case_match_to_3) is _AltK and _coconut.len(_coconut_case_match_to_3) == 3 else _coconut_match_data_fields(_coconut_case_match_to_3, _AltK, '_AltK', 3)  #355 (line in Coconut source)
                if _coconut_match_temp_54 is not None:  #355 (line in Coconut source)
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
            if _coconut.isinstance(_coconut_case_match_to_3, _TryK):  #357 (line in Coconut source)
                _coconut_match_temp_55 = _coconut_case_match_to_3 if _coconut_type(_coconut_case_match_to_3) is _TryK and _coconut.len(_coconut_case_match_to_3) == 2 else _coconut_match_data_fields(_coconut_case_match_to_3, _TryK, '_TryK', 2)  #357 (line in Coconut source)
                if _coconut_match_temp_55 is not None:  #357 (line in Coconut source)
                    _coconut_case_match_check_3 = True  #357 (line in Coconut source)
            if _coconut_case_match_check_3 is True:  #357 (line in Coconut source)
                try:  #358 (line in Coconut source)
                    _coconut_tre_check_0 = _succeed is _coconut_recursive_func_2  #358 (line in Coconut source)
                except _coconut.NameError:  #358 (line in Coconut source)
                    _coconut_tre_check_0 = False  #358 (line in Coconut source)
                if _coconut_tre_check_0:  #358 (line in Coconut source)
                    (ok, stack,) = (ok, above,)  #358 (line in Coconut source)
                    continue  #358 (line in Coconut source)
                else:  #358 (line in Coconut source)
                    return _coconut_tail_call_of(_succeed)(ok, above)  #358 (line in Coconut source)

        if _coconut_case_match_check_3 is False:  #359 (line in Coconut source)
            if TYPE_CHECKING:  #359 (line in Coconut source)
                _coconut_case_match_to_3 = _coconut_case_match_to_3_orig  #359 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_3, _RecoverK):  #359 (line in Coconut source)
                _coconut_match_temp_56 = _coconut_case_match_to_3 if _coconut_type(_coconut_case_match_to_3) is _RecoverK and _coconut.len(_coconut_case_match_to_3) == 1 else _coconut_match_data_fields(_coconut_case_match_to_3, _RecoverK, '_RecoverK', 1)  #359 (line in Coconut source)
                if _coconut_match_temp_56 is not None:  #359 (line in Coconut source)
                    _coconut_case_match_check_3 = True  #359 (line in Coconut source)
            if _coconut_case_match_check_3 is True:  #359 (line in Coconut source)
                try:  #360 (line in Coconut source)
                    _coconut_tre_check_0 = _succeed is _coconut_recursive_func_2  #360 (line in Coconut source)
                except _coconut.NameError:  #360 (line in Coconut source)
                    _coconut_tre_check_0 = False  #360 (line in Coconut source)
                if _coconut_tre_check_0:  #360 (line in Coconut source)
                    (ok, stack,) = (ok, above,)  #360 (line in Coconut source)
                    continue  #360 (line in Coconut source)
                else:  #360 (line in Coconut source)
                    return _coconut_tail_call_of(_succeed)(ok, above)  #360 (line in Coconut source)

        if _coconut_case_match_check_3 is False:  #361 (line in Coconut source)
            if TYPE_CHECKING:  #361 (line in Coconut source)
                _coconut_case_match_to_3 = _coconut_case_match_to_3_orig  #361 (line in Coconut source)
                _coconut_match_set_name_name = _coconut_sentinel  #361 (line in Coconut source)
                name = _coconut_sentinel  #361 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_3, _LabelK):  #361 (line in Coconut source)
                _coconut_match_temp_57 = _coconut_case_match_to_3 if _coconut_type(_coconut_case_match_to_3) is _LabelK and _coconut.len(_coconut_case_match_to_3) == 1 else _coconut_match_data_fields(_coconut_case_match_to_3, _LabelK, '_LabelK', 1)  #361 (line in Coconut source)
                if _coconut_match_temp_57 is not None:  #361 (line in Coconut source)
                    _coconut_match_set_name_name = _coconut_match_temp_57[0]  #361 (line in Coconut source)
                    _coconut_case_match_check_3 = True  #361 (line in Coconut source)
            if _coconut_case_match_check_3:  #361 (line in Coconut source)
                name = _coconut_match_set_name_name  #361 (line in Coconut source)
            if _coconut_case_match_check_3 is True:  #361 (line in Coconut source)
                relabel = ok.hints and (not name or not ok.consumed)  #362 (line in Coconut source)
                try:  #363 (line in Coconut source)
                    _coconut_tre_check_0 = _succeed is _coconut_recursive_func_2  #363 (line in Coconut source)
                except _coconut.NameError:  #363 (line in Coconut source)
                    _coconut_tre_check_0 = False  #363 (line in Coconut source)
                if _coconut_tre_check_0:  #363 (line in Coconut source)
                    (ok, stack,) = (  #363 (line in Coconut source)
                        ok._replace(  #364 (line in Coconut source)
                            hints=_coconut.frozenset([Label(name)]) if name else _no_hints  #365 (line in Coconut source)
                        ) if relabel else ok,  #366 (line in Coconut source)
                        above,)  #367 (line in Coconut source)
                    continue  #363 (line in Coconut source)
                else:  #363 (line in Coconut source)
                    return _coconut_tail_call_of(_succeed)(  #363 (line in Coconut source)
                        ok._replace(  #364 (line in Coconut source)
                            hints=_coconut.frozenset([Label(name)]) if name else _no_hints  #365 (line in Coconut source)
                        ) if relabel else ok,  #366 (line in Coconut source)
                        above)  #367 (line in Coconut source)

        if _coconut_case_match_check_3 is False:  #369 (line in Coconut source)
            if TYPE_CHECKING:  #369 (line in Coconut source)
                _coconut_case_match_to_3 = _coconut_case_match_to_3_orig  #369 (line in Coconut source)
                _coconut_match_set_name_repeated = _coconut_sentinel  #369 (line in Coconut source)
                _coconut_match_set_name_items = _coconut_sentinel  #369 (line in Coconut source)
                repeated = _coconut_sentinel  #369 (line in Coconut source)
                items = _coconut_sentinel  #369 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_3, _ManyK):  #369 (line in Coconut source)
                _coconut_match_temp_58 = _coconut_case_match_to_3 if _coconut_type(_coconut_case_match_to_3) is _ManyK and _coconut.len(_coconut_case_match_to_3) == 5 else _coconut_match_data_fields(_coconut_case_match_to_3, _ManyK, '_ManyK', 5)  #369 (line in Coconut source)
                if _coconut_match_temp_58 is not None:  #369 (line in Coconut source)
                    _coconut_match_set_name_repeated = _coconut_match_temp_58[0]  #369 (line in Coconut source)
                    _coconut_match_set_name_items = _coconut_match_temp_58[1]  #369 (line in Coconut source)
                    _coconut_case_match_check_3 = True  #369 (line in Coconut source)
            if _coconut_case_match_check_3:  #369 (line in Coconut source)
                repeated = _coconut_match_set_name_repeated  #369 (line in Coconut source)
                items = _coconut_match_set_name_items  #369 (line in Coconut source)
            if _coconut_case_match_check_3 is True:  #369 (line in Coconut source)
                if not ok.consumed:  #370 (line in Coconut source)
                    raise ValueError(  #371 (line in Coconut source)
                        "Text.Megaparsec: many is applied to a parser that succeeds without consuming input")  #372 (line in Coconut source)
                return _coconut_tail_call_of(_parse)(  #374 (line in Coconut source)
                    repeated,  #375 (line in Coconut source)
                    ok.index,  #376 (line in Coconut source)
                    ok.state, (  #377 (line in Coconut source)
                        _ManyK(repeated, (ok.value, items), ok.index, ok.state, ok.hints),  #379 (line in Coconut source)
                        above))  #380 (line in Coconut source)
        if _coconut_case_match_check_3 is False:  #383 (line in Coconut source)
            if TYPE_CHECKING:  #383 (line in Coconut source)
                _coconut_case_match_to_3 = _coconut_case_match_to_3_orig  #383 (line in Coconut source)
                _coconut_match_set_name_err = _coconut_sentinel  #383 (line in Coconut source)
                err = _coconut_sentinel  #383 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_3, _OrElseK):  #383 (line in Coconut source)
                _coconut_match_temp_59 = _coconut_case_match_to_3 if _coconut_type(_coconut_case_match_to_3) is _OrElseK and _coconut.len(_coconut_case_match_to_3) == 4 else _coconut_match_data_fields(_coconut_case_match_to_3, _OrElseK, '_OrElseK', 4)  #383 (line in Coconut source)
                if _coconut_match_temp_59 is not None:  #383 (line in Coconut source)
                    _coconut_match_set_name_err = _coconut_match_temp_59[0]  #383 (line in Coconut source)
                    _coconut_case_match_check_3 = True  #383 (line in Coconut source)
            if _coconut_case_match_check_3:  #383 (line in Coconut source)
                err = _coconut_match_set_name_err  #383 (line in Coconut source)
            if _coconut_case_match_check_3 is True:  #383 (line in Coconut source)
                try:  #384 (line in Coconut source)
                    _coconut_tre_check_0 = _succeed is _coconut_recursive_func_2  #384 (line in Coconut source)
                except _coconut.NameError:  #384 (line in Coconut source)
                    _coconut_tre_check_0 = False  #384 (line in Coconut source)
                if _coconut_tre_check_0:  #384 (line in Coconut source)
                    (ok, stack,) = (  #384 (line in Coconut source)
                        ok if ok.consumed  #385 (line in Coconut source)
                        else ok._replace(  #386 (line in Coconut source)
                            hints=_to_hints(err, ok.index + ok.state.shift) | ok.hints),  #387 (line in Coconut source)
                        above,)  #389 (line in Coconut source)
                    continue  #384 (line in Coconut source)
                else:  #384 (line in Coconut source)
                    return _coconut_tail_call_of(_succeed)(  #384 (line in Coconut source)
                        ok if ok.consumed  #385 (line in Coconut source)
                        else ok._replace(  #386 (line in Coconut source)
                            hints=_to_hints(err, ok.index + ok.state.shift) | ok.hints),  #387 (line in Coconut source)
                        above)  #389 (line in Coconut source)

        if _coconut_case_match_check_3 is False:  #391 (line in Coconut source)
            if TYPE_CHECKING:  #391 (line in Coconut source)
                _coconut_case_match_to_3 = _coconut_case_match_to_3_orig  #391 (line in Coconut source)
                _coconut_match_set_name_start = _coconut_sentinel  #391 (line in Coconut source)
                _coconut_match_set_name_st = _coconut_sentinel  #391 (line in Coconut source)
                start = _coconut_sentinel  #391 (line in Coconut source)
                st = _coconut_sentinel  #391 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_3, _LookAheadK):  #391 (line in Coconut source)
                _coconut_match_temp_60 = _coconut_case_match_to_3 if _coconut_type(_coconut_case_match_to_3) is _LookAheadK and _coconut.len(_coconut_case_match_to_3) == 2 else _coconut_match_data_fields(_coconut_case_match_to_3, _LookAheadK, '_LookAheadK', 2)  #391 (line in Coconut source)
                if _coconut_match_temp_60 is not None:  #391 (line in Coconut source)
                    _coconut_match_set_name_start = _coconut_match_temp_60[0]  #391 (line in Coconut source)
                    _coconut_match_set_name_st = _coconut_match_temp_60[1]  #391 (line in Coconut source)
                    _coconut_case_match_check_3 = True  #391 (line in Coconut source)
            if _coconut_case_match_check_3:  #391 (line in Coconut source)
                start = _coconut_match_set_name_start  #391 (line in Coconut source)
                st = _coconut_match_set_name_st  #391 (line in Coconut source)
            if _coconut_case_match_check_3 is True:  #391 (line in Coconut source)
                try:  #392 (line in Coconut source)
                    _coconut_tre_check_0 = _succeed is _coconut_recursive_func_2  #392 (line in Coconut source)
                except _coconut.NameError:  #392 (line in Coconut source)
                    _coconut_tre_check_0 = False  #392 (line in Coconut source)
                if _coconut_tre_check_0:  #392 (line in Coconut source)
                    (ok, stack,) = (_Ok(ok.value, start, st, _no_hints, False), above,)  #392 (line in Coconut source)
                    continue  #392 (line in Coconut source)
                else:  #392 (line in Coconut source)
                    return _coconut_tail_call_of(_succeed)(_Ok(ok.value, start, st, _no_hints, False), above)  #392 (line in Coconut source)

        if _coconut_case_match_check_3 is False:  #393 (line in Coconut source)
            if TYPE_CHECKING:  #393 (line in Coconut source)
                _coconut_case_match_to_3 = _coconut_case_match_to_3_orig  #393 (line in Coconut source)
                _coconut_match_set_name_start = _coconut_sentinel  #393 (line in Coconut source)
                _coconut_match_set_name_st = _coconut_sentinel  #393 (line in Coconut source)
                start = _coconut_sentinel  #393 (line in Coconut source)
                st = _coconut_sentinel  #393 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_3, _NotFollowedByK):  #393 (line in Coconut source)
                _coconut_match_temp_61 = _coconut_case_match_to_3 if _coconut_type(_coconut_case_match_to_3) is _NotFollowedByK and _coconut.len(_coconut_case_match_to_3) == 2 else _coconut_match_data_fields(_coconut_case_match_to_3, _NotFollowedByK, '_NotFollowedByK', 2)  #393 (line in Coconut source)
                if _coconut_match_temp_61 is not None:  #393 (line in Coconut source)
                    _coconut_match_set_name_start = _coconut_match_temp_61[0]  #393 (line in Coconut source)
                    _coconut_match_set_name_st = _coconut_match_temp_61[1]  #393 (line in Coconut source)
                    _coconut_case_match_check_3 = True  #393 (line in Coconut source)
            if _coconut_case_match_check_3:  #393 (line in Coconut source)
                start = _coconut_match_set_name_start  #393 (line in Coconut source)
                st = _coconut_match_set_name_st  #393 (line in Coconut source)
            if _coconut_case_match_check_3 is True:  #393 (line in Coconut source)
                return _coconut_tail_call_of(_fail)(_failed(st, start, Just(_item_at(st, start)), _no_hints), above)  #394 (line in Coconut source)
        if _coconut_case_match_check_3 is False:  #395 (line in Coconut source)
            if TYPE_CHECKING:  #395 (line in Coconut source)
                _coconut_case_match_to_3 = _coconut_case_match_to_3_orig  #395 (line in Coconut source)
                _coconut_match_set_name_failed = _coconut_sentinel  #395 (line in Coconut source)
                failed = _coconut_sentinel  #395 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_3, _RecoveringK):  #395 (line in Coconut source)
                _coconut_match_temp_62 = _coconut_case_match_to_3 if _coconut_type(_coconut_case_match_to_3) is _RecoveringK and _coconut.len(_coconut_case_match_to_3) == 1 else _coconut_match_data_fields(_coconut_case_match_to_3, _RecoveringK, '_RecoveringK', 1)  #395 (line in Coconut source)
                if _coconut_match_temp_62 is not None:  #395 (line in Coconut source)
                    _coconut_match_set_name_failed = _coconut_match_temp_62[0]  #395 (line in Coconut source)
                    _coconut_case_match_check_3 = True  #395 (line in Coconut source)
            if _coconut_case_match_check_3:  #395 (line in Coconut source)
                failed = _coconut_match_set_name_failed  #395 (line in Coconut source)
            if _coconut_case_match_check_3 is True:  #395 (line in Coconut source)
                try:  #396 (line in Coconut source)
                    _coconut_tre_check_0 = _succeed is _coconut_recursive_func_2  #396 (line in Coconut source)
                except _coconut.NameError:  #396 (line in Coconut source)
                    _coconut_tre_check_0 = False  #396 (line in Coconut source)
                if _coconut_tre_check_0:  #396 (line in Coconut source)
                    (ok, stack,) = (  #396 (line in Coconut source)
                        ok._replace(  #397 (line in Coconut source)
                            hints=(  #398 (line in Coconut source)
                                _no_hints if ok.consumed and failed.consumed  #399 (line in Coconut source)
                                else _to_hints(failed.err, ok.index + ok.state.shift))),  #400 (line in Coconut source)
                        above,)  #403 (line in Coconut source)
                    continue  #396 (line in Coconut source)
                else:  #396 (line in Coconut source)
                    return _coconut_tail_call_of(_succeed)(  #396 (line in Coconut source)
                        ok._replace(  #397 (line in Coconut source)
                            hints=(  #398 (line in Coconut source)
                                _no_hints if ok.consumed and failed.consumed  #399 (line in Coconut source)
                                else _to_hints(failed.err, ok.index + ok.state.shift))),  #400 (line in Coconut source)
                        above)  #403 (line in Coconut source)

        if _coconut_case_match_check_3 is False:  #405 (line in Coconut source)
            if TYPE_CHECKING:  #405 (line in Coconut source)
                _coconut_case_match_to_3 = _coconut_case_match_to_3_orig  #405 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_3, _ObserveK):  #405 (line in Coconut source)
                _coconut_match_temp_63 = _coconut_case_match_to_3 if _coconut_type(_coconut_case_match_to_3) is _ObserveK and _coconut.len(_coconut_case_match_to_3) == 0 else _coconut_match_data_fields(_coconut_case_match_to_3, _ObserveK, '_ObserveK', 0)  #405 (line in Coconut source)
                if _coconut_match_temp_63 is not None:  #405 (line in Coconut source)
                    _coconut_case_match_check_3 = True  #405 (line in Coconut source)
            if _coconut_case_match_check_3 is True:  #405 (line in Coconut source)
                try:  #406 (line in Coconut source)
                    _coconut_tre_check_0 = _succeed is _coconut_recursive_func_2  #406 (line in Coconut source)
                except _coconut.NameError:  #406 (line in Coconut source)
                    _coconut_tre_check_0 = False  #406 (line in Coconut source)
                if _coconut_tre_check_0:  #406 (line in Coconut source)
                    (ok, stack,) = (ok._replace(value=Right(ok.value)), above,)  #406 (line in Coconut source)
                    continue  #406 (line in Coconut source)
                else:  #406 (line in Coconut source)
                    return _coconut_tail_call_of(_succeed)(ok._replace(value=Right(ok.value)), above)  #406 (line in Coconut source)

        if _coconut_case_match_check_3 is False:  #407 (line in Coconut source)
            if TYPE_CHECKING:  #407 (line in Coconut source)
                _coconut_case_match_to_3 = _coconut_case_match_to_3_orig  #407 (line in Coconut source)
                _coconut_match_set_name_report = _coconut_sentinel  #407 (line in Coconut source)
                _coconut_match_set_name_start = _coconut_sentinel  #407 (line in Coconut source)
                _coconut_match_set_name_st = _coconut_sentinel  #407 (line in Coconut source)
                report = _coconut_sentinel  #407 (line in Coconut source)
                start = _coconut_sentinel  #407 (line in Coconut source)
                st = _coconut_sentinel  #407 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_3, _WatchK):  #407 (line in Coconut source)
                _coconut_match_temp_64 = _coconut_case_match_to_3 if _coconut_type(_coconut_case_match_to_3) is _WatchK and _coconut.len(_coconut_case_match_to_3) == 3 else _coconut_match_data_fields(_coconut_case_match_to_3, _WatchK, '_WatchK', 3)  #407 (line in Coconut source)
                if _coconut_match_temp_64 is not None:  #407 (line in Coconut source)
                    _coconut_match_set_name_report = _coconut_match_temp_64[0]  #407 (line in Coconut source)
                    _coconut_match_set_name_start = _coconut_match_temp_64[1]  #407 (line in Coconut source)
                    _coconut_match_set_name_st = _coconut_match_temp_64[2]  #407 (line in Coconut source)
                    _coconut_case_match_check_3 = True  #407 (line in Coconut source)
            if _coconut_case_match_check_3:  #407 (line in Coconut source)
                report = _coconut_match_set_name_report  #407 (line in Coconut source)
                start = _coconut_match_set_name_start  #407 (line in Coconut source)
                st = _coconut_match_set_name_st  #407 (line in Coconut source)
            if _coconut_case_match_check_3 is True:  #407 (line in Coconut source)
                report(st, start, ok)  #408 (line in Coconut source)
                try:  #409 (line in Coconut source)
                    _coconut_tre_check_0 = _succeed is _coconut_recursive_func_2  #409 (line in Coconut source)
                except _coconut.NameError:  #409 (line in Coconut source)
                    _coconut_tre_check_0 = False  #409 (line in Coconut source)
                if _coconut_tre_check_0:  #409 (line in Coconut source)
                    (ok, stack,) = (ok, above,)  #409 (line in Coconut source)
                    continue  #409 (line in Coconut source)
                else:  #409 (line in Coconut source)
                    return _coconut_tail_call_of(_succeed)(ok, above)  #409 (line in Coconut source)



        if _coconut_case_match_check_3 is False:  #336 (line in Coconut source)
            if TYPE_CHECKING:  #336 (line in Coconut source)
                _coconut_case_match_to_3 = _coconut_case_match_to_3_orig  #336 (line in Coconut source)
                if _coconut.isinstance(_coconut_case_match_to_3, _BindK) or _coconut.isinstance(_coconut_case_match_to_3, _MapK) or _coconut.isinstance(_coconut_case_match_to_3, _ThenK) or _coconut.isinstance(_coconut_case_match_to_3, _AltK) or _coconut.isinstance(_coconut_case_match_to_3, _TryK) or _coconut.isinstance(_coconut_case_match_to_3, _RecoverK) or _coconut.isinstance(_coconut_case_match_to_3, _LabelK) or _coconut.isinstance(_coconut_case_match_to_3, _ManyK) or _coconut.isinstance(_coconut_case_match_to_3, _OrElseK) or _coconut.isinstance(_coconut_case_match_to_3, _LookAheadK) or _coconut.isinstance(_coconut_case_match_to_3, _NotFollowedByK) or _coconut.isinstance(_coconut_case_match_to_3, _RecoveringK) or _coconut.isinstance(_coconut_case_match_to_3, _ObserveK) or _coconut.isinstance(_coconut_case_match_to_3, _WatchK):  #336 (line in Coconut source)
                    _coconut.match_already_handled()  #336 (line in Coconut source)
                else:  #336 (line in Coconut source)
                    _coconut.match_must_be_total(_coconut_case_match_to_3)  #336 (line in Coconut source)
                    _coconut.match_unhandled(_coconut_case_match_to_3)  #336 (line in Coconut source)
                try: assert not _coconut.isinstance(frame, (_BindK, _MapK, _ThenK, _AltK, _TryK, _RecoverK, _LabelK, _ManyK, _OrElseK, _LookAheadK, _NotFollowedByK, _RecoveringK, _ObserveK, _WatchK))  #336 (line in Coconut source)
                finally: pass  #336 (line in Coconut source)
        return None  #331 (line in Coconut source)
_coconut_recursive_func_2 = _succeed  #331 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_succeed)  #331 (line in Coconut source)


def _then(hints: _Hints, consumed: bool, stack: _Stack) -> _Stack:  #412 (line in Coconut source)
    """
    The stack for what comes after a parser with these hints. Consecutive
    frames are combined into one, so a long chain of binds takes constant space.
    """  #416 (line in Coconut source)
    if stack and (isinstance)(stack[0], _ThenK):  #417 (line in Coconut source)
        above, rest = stack  #418 (line in Coconut source)
        return (  #419 (line in Coconut source)
            _ThenK(  #420 (line in Coconut source)
                hints if consumed else above.hints | hints, consumed or above.consumed),  #421 (line in Coconut source)
            rest)  #423 (line in Coconut source)
    return (_ThenK(hints, consumed), stack) if hints or consumed else stack  #425 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_then)  #412 (line in Coconut source)


@_coconut_tco  #428 (line in Coconut source)
def _fail(failed: _Failed, stack: _Stack) -> _Reply:  #428 (line in Coconut source)
    while True:  #428 (line in Coconut source)
        if not stack:  #429 (line in Coconut source)
            return failed  #430 (line in Coconut source)
        frame: _Frame = stack[0]  #431 (line in Coconut source)
        above = stack[1]  #432 (line in Coconut source)
        _coconut_case_match_to_4 = frame  #433 (line in Coconut source)
        _coconut_case_match_check_4 = False  # type: _coconut.bool  #434 (line in Coconut source)
        if TYPE_CHECKING:  #434 (line in Coconut source)
            _coconut_case_match_to_4_orig = _coconut_case_match_to_4  #434 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_4, _BindK):  #434 (line in Coconut source)
            _coconut_match_temp_65 = _coconut_case_match_to_4 if _coconut_type(_coconut_case_match_to_4) is _BindK and _coconut.len(_coconut_case_match_to_4) == 1 else _coconut_match_data_fields(_coconut_case_match_to_4, _BindK, '_BindK', 1)  #434 (line in Coconut source)
            if _coconut_match_temp_65 is not None:  #434 (line in Coconut source)
                _coconut_case_match_check_4 = True  #434 (line in Coconut source)
        if _coconut_case_match_check_4 is True:  #434 (line in Coconut source)
            try:  #435 (line in Coconut source)
                _coconut_tre_check_0 = _fail is _coconut_recursive_func_3  #435 (line in Coconut source)
            except _coconut.NameError:  #435 (line in Coconut source)
                _coconut_tre_check_0 = False  #435 (line in Coconut source)
            if _coconut_tre_check_0:  #435 (line in Coconut source)
                (failed, stack,) = (failed, above,)  #435 (line in Coconut source)
                continue  #435 (line in Coconut source)
            else:  #435 (line in Coconut source)
                return _coconut_tail_call_of(_fail)(failed, above)  #435 (line in Coconut source)

        if _coconut_case_match_check_4 is False:  #436 (line in Coconut source)
            if TYPE_CHECKING:  #436 (line in Coconut source)
                _coconut_case_match_to_4 = _coconut_case_match_to_4_orig  #436 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_4, _MapK):  #436 (line in Coconut source)
                _coconut_match_temp_66 = _coconut_case_match_to_4 if _coconut_type(_coconut_case_match_to_4) is _MapK and _coconut.len(_coconut_case_match_to_4) == 1 else _coconut_match_data_fields(_coconut_case_match_to_4, _MapK, '_MapK', 1)  #436 (line in Coconut source)
                if _coconut_match_temp_66 is not None:  #436 (line in Coconut source)
                    _coconut_case_match_check_4 = True  #436 (line in Coconut source)
            if _coconut_case_match_check_4 is True:  #436 (line in Coconut source)
                try:  #437 (line in Coconut source)
                    _coconut_tre_check_0 = _fail is _coconut_recursive_func_3  #437 (line in Coconut source)
                except _coconut.NameError:  #437 (line in Coconut source)
                    _coconut_tre_check_0 = False  #437 (line in Coconut source)
                if _coconut_tre_check_0:  #437 (line in Coconut source)
                    (failed, stack,) = (failed, above,)  #437 (line in Coconut source)
                    continue  #437 (line in Coconut source)
                else:  #437 (line in Coconut source)
                    return _coconut_tail_call_of(_fail)(failed, above)  #437 (line in Coconut source)

        if _coconut_case_match_check_4 is False:  #438 (line in Coconut source)
            if TYPE_CHECKING:  #438 (line in Coconut source)
                _coconut_case_match_to_4 = _coconut_case_match_to_4_orig  #438 (line in Coconut source)
                _coconut_match_set_name_hints = _coconut_sentinel  #438 (line in Coconut source)
                _coconut_match_set_name_consumed = _coconut_sentinel  #438 (line in Coconut source)
                hints = _coconut_sentinel  #438 (line in Coconut source)
                consumed = _coconut_sentinel  #438 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_4, _ThenK):  #438 (line in Coconut source)
                _coconut_match_temp_67 = _coconut_case_match_to_4 if _coconut_type(_coconut_case_match_to_4) is _ThenK and _coconut.len(_coconut_case_match_to_4) == 2 else _coconut_match_data_fields(_coconut_case_match_to_4, _ThenK, '_ThenK', 2)  #438 (line in Coconut source)
                if _coconut_match_temp_67 is not None:  #438 (line in Coconut source)
                    _coconut_match_set_name_hints = _coconut_match_temp_67[0]  #438 (line in Coconut source)
                    _coconut_match_set_name_consumed = _coconut_match_temp_67[1]  #438 (line in Coconut source)
                    _coconut_case_match_check_4 = True  #438 (line in Coconut source)
            if _coconut_case_match_check_4:  #438 (line in Coconut source)
                hints = _coconut_match_set_name_hints  #438 (line in Coconut source)
                consumed = _coconut_match_set_name_consumed  #438 (line in Coconut source)
            if _coconut_case_match_check_4 is True:  #438 (line in Coconut source)
                try:  #439 (line in Coconut source)
                    _coconut_tre_check_0 = _fail is _coconut_recursive_func_3  #439 (line in Coconut source)
                except _coconut.NameError:  #439 (line in Coconut source)
                    _coconut_tre_check_0 = False  #439 (line in Coconut source)
                if _coconut_tre_check_0:  #439 (line in Coconut source)
                    (failed, stack,) = (  #439 (line in Coconut source)
                        failed if failed.consumed  #440 (line in Coconut source)
                        else _Failed(  #441 (line in Coconut source)
                            _with_hints(hints, failed.err), failed.index, failed.state, consumed),  #442 (line in Coconut source)
                        above,)  #444 (line in Coconut source)
                    continue  #439 (line in Coconut source)
                else:  #439 (line in Coconut source)
                    return _coconut_tail_call_of(_fail)(  #439 (line in Coconut source)
                        failed if failed.consumed  #440 (line in Coconut source)
                        else _Failed(  #441 (line in Coconut source)
                            _with_hints(hints, failed.err), failed.index, failed.state, consumed),  #442 (line in Coconut source)
                        above)  #444 (line in Coconut source)

        if _coconut_case_match_check_4 is False:  #446 (line in Coconut source)
            if TYPE_CHECKING:  #446 (line in Coconut source)
                _coconut_case_match_to_4 = _coconut_case_match_to_4_orig  #446 (line in Coconut source)
                _coconut_match_set_name_right = _coconut_sentinel  #446 (line in Coconut source)
                _coconut_match_set_name_start = _coconut_sentinel  #446 (line in Coconut source)
                _coconut_match_set_name_st = _coconut_sentinel  #446 (line in Coconut source)
                right = _coconut_sentinel  #446 (line in Coconut source)
                start = _coconut_sentinel  #446 (line in Coconut source)
                st = _coconut_sentinel  #446 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_4, _AltK):  #446 (line in Coconut source)
                _coconut_match_temp_68 = _coconut_case_match_to_4 if _coconut_type(_coconut_case_match_to_4) is _AltK and _coconut.len(_coconut_case_match_to_4) == 3 else _coconut_match_data_fields(_coconut_case_match_to_4, _AltK, '_AltK', 3)  #446 (line in Coconut source)
                if _coconut_match_temp_68 is not None:  #446 (line in Coconut source)
                    _coconut_match_set_name_right = _coconut_match_temp_68[0]  #446 (line in Coconut source)
                    _coconut_match_set_name_start = _coconut_match_temp_68[1]  #446 (line in Coconut source)
                    _coconut_match_set_name_st = _coconut_match_temp_68[2]  #446 (line in Coconut source)
                    _coconut_case_match_check_4 = True  #446 (line in Coconut source)
            if _coconut_case_match_check_4:  #446 (line in Coconut source)
                right = _coconut_match_set_name_right  #446 (line in Coconut source)
                start = _coconut_match_set_name_start  #446 (line in Coconut source)
                st = _coconut_match_set_name_st  #446 (line in Coconut source)
            if _coconut_case_match_check_4 is True:  #446 (line in Coconut source)
                if failed.consumed:  #447 (line in Coconut source)
                    try:  #448 (line in Coconut source)
                        _coconut_tre_check_0 = _fail is _coconut_recursive_func_3  #448 (line in Coconut source)
                    except _coconut.NameError:  #448 (line in Coconut source)
                        _coconut_tre_check_0 = False  #448 (line in Coconut source)
                    if _coconut_tre_check_0:  #448 (line in Coconut source)
                        (failed, stack,) = (failed, above,)  #448 (line in Coconut source)
                        continue  #448 (line in Coconut source)
                    else:  #448 (line in Coconut source)
                        return _coconut_tail_call_of(_fail)(failed, above)  #448 (line in Coconut source)

                return _coconut_tail_call_of(_parse)(  #449 (line in Coconut source)
                    right,  #450 (line in Coconut source)
                    start,  #451 (line in Coconut source)
                    st, (  #452 (line in Coconut source)
                        _OrElseK(failed.err, failed.index, failed.state, start + st.shift),  #454 (line in Coconut source)
                        above))  #455 (line in Coconut source)
        if _coconut_case_match_check_4 is False:  #458 (line in Coconut source)
            if TYPE_CHECKING:  #458 (line in Coconut source)
                _coconut_case_match_to_4 = _coconut_case_match_to_4_orig  #458 (line in Coconut source)
                _coconut_match_set_name_name = _coconut_sentinel  #458 (line in Coconut source)
                name = _coconut_sentinel  #458 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_4, _LabelK):  #458 (line in Coconut source)
                _coconut_match_temp_69 = _coconut_case_match_to_4 if _coconut_type(_coconut_case_match_to_4) is _LabelK and _coconut.len(_coconut_case_match_to_4) == 1 else _coconut_match_data_fields(_coconut_case_match_to_4, _LabelK, '_LabelK', 1)  #458 (line in Coconut source)
                if _coconut_match_temp_69 is not None:  #458 (line in Coconut source)
                    _coconut_match_set_name_name = _coconut_match_temp_69[0]  #458 (line in Coconut source)
                    _coconut_case_match_check_4 = True  #458 (line in Coconut source)
            if _coconut_case_match_check_4:  #458 (line in Coconut source)
                name = _coconut_match_set_name_name  #458 (line in Coconut source)
            if _coconut_case_match_check_4 is True:  #458 (line in Coconut source)
                try:  #459 (line in Coconut source)
                    _coconut_tre_check_0 = _fail is _coconut_recursive_func_3  #459 (line in Coconut source)
                except _coconut.NameError:  #459 (line in Coconut source)
                    _coconut_tre_check_0 = False  #459 (line in Coconut source)
                if _coconut_tre_check_0:  #459 (line in Coconut source)
                    (failed, stack,) = (  #459 (line in Coconut source)
                        failed if failed.consumed else failed._replace(  #460 (line in Coconut source)
                            err=_relabel(name, failed.err)),  #461 (line in Coconut source)
                        above,)  #463 (line in Coconut source)
                    continue  #459 (line in Coconut source)
                else:  #459 (line in Coconut source)
                    return _coconut_tail_call_of(_fail)(  #459 (line in Coconut source)
                        failed if failed.consumed else failed._replace(  #460 (line in Coconut source)
                            err=_relabel(name, failed.err)),  #461 (line in Coconut source)
                        above)  #463 (line in Coconut source)

        if _coconut_case_match_check_4 is False:  #465 (line in Coconut source)
            if TYPE_CHECKING:  #465 (line in Coconut source)
                _coconut_case_match_to_4 = _coconut_case_match_to_4_orig  #465 (line in Coconut source)
                _coconut_match_set_name_err = _coconut_sentinel  #465 (line in Coconut source)
                _coconut_match_set_name_index = _coconut_sentinel  #465 (line in Coconut source)
                _coconut_match_set_name_st = _coconut_sentinel  #465 (line in Coconut source)
                _coconut_match_set_name_start = _coconut_sentinel  #465 (line in Coconut source)
                err = _coconut_sentinel  #465 (line in Coconut source)
                index = _coconut_sentinel  #465 (line in Coconut source)
                st = _coconut_sentinel  #465 (line in Coconut source)
                start = _coconut_sentinel  #465 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_4, _OrElseK):  #465 (line in Coconut source)
                _coconut_match_temp_70 = _coconut_case_match_to_4 if _coconut_type(_coconut_case_match_to_4) is _OrElseK and _coconut.len(_coconut_case_match_to_4) == 4 else _coconut_match_data_fields(_coconut_case_match_to_4, _OrElseK, '_OrElseK', 4)  #465 (line in Coconut source)
                if _coconut_match_temp_70 is not None:  #465 (line in Coconut source)
                    _coconut_match_set_name_err = _coconut_match_temp_70[0]  #465 (line in Coconut source)
                    _coconut_match_set_name_index = _coconut_match_temp_70[1]  #465 (line in Coconut source)
                    _coconut_match_set_name_st = _coconut_match_temp_70[2]  #465 (line in Coconut source)
                    _coconut_match_set_name_start = _coconut_match_temp_70[3]  #465 (line in Coconut source)
                    _coconut_case_match_check_4 = True  #465 (line in Coconut source)
            if _coconut_case_match_check_4:  #465 (line in Coconut source)
                err = _coconut_match_set_name_err  #465 (line in Coconut source)
                index = _coconut_match_set_name_index  #465 (line in Coconut source)
                st = _coconut_match_set_name_st  #465 (line in Coconut source)
                start = _coconut_match_set_name_start  #465 (line in Coconut source)
            if _coconut_case_match_check_4 is True:  #465 (line in Coconut source)
                further = index + st.shift > failed.index + failed.state.shift  #466 (line in Coconut source)
                try:  #467 (line in Coconut source)
                    _coconut_tre_check_0 = _fail is _coconut_recursive_func_3  #467 (line in Coconut source)
                except _coconut.NameError:  #467 (line in Coconut source)
                    _coconut_tre_check_0 = False  #467 (line in Coconut source)
                if _coconut_tre_check_0:  #467 (line in Coconut source)
                    (failed, stack,) = (  #467 (line in Coconut source)
                        _Failed(  #468 (line in Coconut source)
                            mergeError(failed.err, err) if failed.consumed else _combine(  #469 (line in Coconut source)
                                start, err, failed.err),  #470 (line in Coconut source)
                            index if further else failed.index,  #472 (line in Coconut source)
                            st if further else failed.state,  #473 (line in Coconut source)
                            failed.consumed),  #474 (line in Coconut source)
                        above,)  #476 (line in Coconut source)
                    continue  #467 (line in Coconut source)
                else:  #467 (line in Coconut source)
                    return _coconut_tail_call_of(_fail)(  #467 (line in Coconut source)
                        _Failed(  #468 (line in Coconut source)
                            mergeError(failed.err, err) if failed.consumed else _combine(  #469 (line in Coconut source)
                                start, err, failed.err),  #470 (line in Coconut source)
                            index if further else failed.index,  #472 (line in Coconut source)
                            st if further else failed.state,  #473 (line in Coconut source)
                            failed.consumed),  #474 (line in Coconut source)
                        above)  #476 (line in Coconut source)

        if _coconut_case_match_check_4 is False:  #478 (line in Coconut source)
            if TYPE_CHECKING:  #478 (line in Coconut source)
                _coconut_case_match_to_4 = _coconut_case_match_to_4_orig  #478 (line in Coconut source)
                _coconut_match_set_name_items = _coconut_sentinel  #478 (line in Coconut source)
                _coconut_match_set_name_start = _coconut_sentinel  #478 (line in Coconut source)
                _coconut_match_set_name_st = _coconut_sentinel  #478 (line in Coconut source)
                _coconut_match_set_name_hints = _coconut_sentinel  #478 (line in Coconut source)
                items = _coconut_sentinel  #478 (line in Coconut source)
                start = _coconut_sentinel  #478 (line in Coconut source)
                st = _coconut_sentinel  #478 (line in Coconut source)
                hints = _coconut_sentinel  #478 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_4, _ManyK):  #478 (line in Coconut source)
                _coconut_match_temp_71 = _coconut_case_match_to_4 if _coconut_type(_coconut_case_match_to_4) is _ManyK and _coconut.len(_coconut_case_match_to_4) == 5 else _coconut_match_data_fields(_coconut_case_match_to_4, _ManyK, '_ManyK', 5)  #478 (line in Coconut source)
                if _coconut_match_temp_71 is not None:  #478 (line in Coconut source)
                    _coconut_match_set_name_items = _coconut_match_temp_71[1]  #478 (line in Coconut source)
                    _coconut_match_set_name_start = _coconut_match_temp_71[2]  #478 (line in Coconut source)
                    _coconut_match_set_name_st = _coconut_match_temp_71[3]  #478 (line in Coconut source)
                    _coconut_match_set_name_hints = _coconut_match_temp_71[4]  #478 (line in Coconut source)
                    _coconut_case_match_check_4 = True  #478 (line in Coconut source)
            if _coconut_case_match_check_4:  #478 (line in Coconut source)
                items = _coconut_match_set_name_items  #478 (line in Coconut source)
                start = _coconut_match_set_name_start  #478 (line in Coconut source)
                st = _coconut_match_set_name_st  #478 (line in Coconut source)
                hints = _coconut_match_set_name_hints  #478 (line in Coconut source)
            if _coconut_case_match_check_4 is True:  #478 (line in Coconut source)
                if failed.consumed:  #479 (line in Coconut source)
                    try:  #480 (line in Coconut source)
                        _coconut_tre_check_0 = _fail is _coconut_recursive_func_3  #480 (line in Coconut source)
                    except _coconut.NameError:  #480 (line in Coconut source)
                        _coconut_tre_check_0 = False  #480 (line in Coconut source)
                    if _coconut_tre_check_0:  #480 (line in Coconut source)
                        (failed, stack,) = (failed, above,)  #480 (line in Coconut source)
                        continue  #480 (line in Coconut source)
                    else:  #480 (line in Coconut source)
                        return _coconut_tail_call_of(_fail)(failed, above)  #480 (line in Coconut source)

                return _coconut_tail_call_of(_succeed)(  #481 (line in Coconut source)
                    _Ok(  #482 (line in Coconut source)
                        _pushed(items),  #483 (line in Coconut source)
                        start,  #484 (line in Coconut source)
                        st,  #485 (line in Coconut source)
                        hints | _to_hints(failed.err, start + st.shift),  #486 (line in Coconut source)
                        items != ()),  #487 (line in Coconut source)
                    above)  #489 (line in Coconut source)
        if _coconut_case_match_check_4 is False:  #491 (line in Coconut source)
            if TYPE_CHECKING:  #491 (line in Coconut source)
                _coconut_case_match_to_4 = _coconut_case_match_to_4_orig  #491 (line in Coconut source)
                _coconut_match_set_name_start = _coconut_sentinel  #491 (line in Coconut source)
                _coconut_match_set_name_st = _coconut_sentinel  #491 (line in Coconut source)
                start = _coconut_sentinel  #491 (line in Coconut source)
                st = _coconut_sentinel  #491 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_4, _TryK):  #491 (line in Coconut source)
                _coconut_match_temp_72 = _coconut_case_match_to_4 if _coconut_type(_coconut_case_match_to_4) is _TryK and _coconut.len(_coconut_case_match_to_4) == 2 else _coconut_match_data_fields(_coconut_case_match_to_4, _TryK, '_TryK', 2)  #491 (line in Coconut source)
                if _coconut_match_temp_72 is not None:  #491 (line in Coconut source)
                    _coconut_match_set_name_start = _coconut_match_temp_72[0]  #491 (line in Coconut source)
                    _coconut_match_set_name_st = _coconut_match_temp_72[1]  #491 (line in Coconut source)
                    _coconut_case_match_check_4 = True  #491 (line in Coconut source)
            if _coconut_case_match_check_4:  #491 (line in Coconut source)
                start = _coconut_match_set_name_start  #491 (line in Coconut source)
                st = _coconut_match_set_name_st  #491 (line in Coconut source)
            if _coconut_case_match_check_4 is True:  #491 (line in Coconut source)
                try:  #492 (line in Coconut source)
                    _coconut_tre_check_0 = _fail is _coconut_recursive_func_3  #492 (line in Coconut source)
                except _coconut.NameError:  #492 (line in Coconut source)
                    _coconut_tre_check_0 = False  #492 (line in Coconut source)
                if _coconut_tre_check_0:  #492 (line in Coconut source)
                    (failed, stack,) = (_Failed(failed.err, start, st, False), above,)  #492 (line in Coconut source)
                    continue  #492 (line in Coconut source)
                else:  #492 (line in Coconut source)
                    return _coconut_tail_call_of(_fail)(_Failed(failed.err, start, st, False), above)  #492 (line in Coconut source)

        if _coconut_case_match_check_4 is False:  #493 (line in Coconut source)
            if TYPE_CHECKING:  #493 (line in Coconut source)
                _coconut_case_match_to_4 = _coconut_case_match_to_4_orig  #493 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_4, _LookAheadK):  #493 (line in Coconut source)
                _coconut_match_temp_73 = _coconut_case_match_to_4 if _coconut_type(_coconut_case_match_to_4) is _LookAheadK and _coconut.len(_coconut_case_match_to_4) == 2 else _coconut_match_data_fields(_coconut_case_match_to_4, _LookAheadK, '_LookAheadK', 2)  #493 (line in Coconut source)
                if _coconut_match_temp_73 is not None:  #493 (line in Coconut source)
                    _coconut_case_match_check_4 = True  #493 (line in Coconut source)
            if _coconut_case_match_check_4 is True:  #493 (line in Coconut source)
                try:  #494 (line in Coconut source)
                    _coconut_tre_check_0 = _fail is _coconut_recursive_func_3  #494 (line in Coconut source)
                except _coconut.NameError:  #494 (line in Coconut source)
                    _coconut_tre_check_0 = False  #494 (line in Coconut source)
                if _coconut_tre_check_0:  #494 (line in Coconut source)
                    (failed, stack,) = (failed, above,)  #494 (line in Coconut source)
                    continue  #494 (line in Coconut source)
                else:  #494 (line in Coconut source)
                    return _coconut_tail_call_of(_fail)(failed, above)  #494 (line in Coconut source)

        if _coconut_case_match_check_4 is False:  #495 (line in Coconut source)
            if TYPE_CHECKING:  #495 (line in Coconut source)
                _coconut_case_match_to_4 = _coconut_case_match_to_4_orig  #495 (line in Coconut source)
                _coconut_match_set_name_start = _coconut_sentinel  #495 (line in Coconut source)
                _coconut_match_set_name_st = _coconut_sentinel  #495 (line in Coconut source)
                start = _coconut_sentinel  #495 (line in Coconut source)
                st = _coconut_sentinel  #495 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_4, _NotFollowedByK):  #495 (line in Coconut source)
                _coconut_match_temp_74 = _coconut_case_match_to_4 if _coconut_type(_coconut_case_match_to_4) is _NotFollowedByK and _coconut.len(_coconut_case_match_to_4) == 2 else _coconut_match_data_fields(_coconut_case_match_to_4, _NotFollowedByK, '_NotFollowedByK', 2)  #495 (line in Coconut source)
                if _coconut_match_temp_74 is not None:  #495 (line in Coconut source)
                    _coconut_match_set_name_start = _coconut_match_temp_74[0]  #495 (line in Coconut source)
                    _coconut_match_set_name_st = _coconut_match_temp_74[1]  #495 (line in Coconut source)
                    _coconut_case_match_check_4 = True  #495 (line in Coconut source)
            if _coconut_case_match_check_4:  #495 (line in Coconut source)
                start = _coconut_match_set_name_start  #495 (line in Coconut source)
                st = _coconut_match_set_name_st  #495 (line in Coconut source)
            if _coconut_case_match_check_4 is True:  #495 (line in Coconut source)
                return _coconut_tail_call_of(_succeed)(_Ok((), start, st, _no_hints, False), above)  #496 (line in Coconut source)
        if _coconut_case_match_check_4 is False:  #497 (line in Coconut source)
            if TYPE_CHECKING:  #497 (line in Coconut source)
                _coconut_case_match_to_4 = _coconut_case_match_to_4_orig  #497 (line in Coconut source)
                _coconut_match_set_name_handler = _coconut_sentinel  #497 (line in Coconut source)
                handler = _coconut_sentinel  #497 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_4, _RecoverK):  #497 (line in Coconut source)
                _coconut_match_temp_75 = _coconut_case_match_to_4 if _coconut_type(_coconut_case_match_to_4) is _RecoverK and _coconut.len(_coconut_case_match_to_4) == 1 else _coconut_match_data_fields(_coconut_case_match_to_4, _RecoverK, '_RecoverK', 1)  #497 (line in Coconut source)
                if _coconut_match_temp_75 is not None:  #497 (line in Coconut source)
                    _coconut_match_set_name_handler = _coconut_match_temp_75[0]  #497 (line in Coconut source)
                    _coconut_case_match_check_4 = True  #497 (line in Coconut source)
            if _coconut_case_match_check_4:  #497 (line in Coconut source)
                handler = _coconut_match_set_name_handler  #497 (line in Coconut source)
            if _coconut_case_match_check_4 is True:  #497 (line in Coconut source)
                return _coconut_tail_call_of(_parse)(  #498 (line in Coconut source)
                    asParsec(handler(failed.err)),  #499 (line in Coconut source)
                    failed.index,  #500 (line in Coconut source)
                    failed.state,  #501 (line in Coconut source)
                    (_RecoveringK(failed), above))  #502 (line in Coconut source)
        if _coconut_case_match_check_4 is False:  #504 (line in Coconut source)
            if TYPE_CHECKING:  #504 (line in Coconut source)
                _coconut_case_match_to_4 = _coconut_case_match_to_4_orig  #504 (line in Coconut source)
                _coconut_match_set_name_first = _coconut_sentinel  #504 (line in Coconut source)
                first = _coconut_sentinel  #504 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_4, _RecoveringK):  #504 (line in Coconut source)
                _coconut_match_temp_76 = _coconut_case_match_to_4 if _coconut_type(_coconut_case_match_to_4) is _RecoveringK and _coconut.len(_coconut_case_match_to_4) == 1 else _coconut_match_data_fields(_coconut_case_match_to_4, _RecoveringK, '_RecoveringK', 1)  #504 (line in Coconut source)
                if _coconut_match_temp_76 is not None:  #504 (line in Coconut source)
                    _coconut_match_set_name_first = _coconut_match_temp_76[0]  #504 (line in Coconut source)
                    _coconut_case_match_check_4 = True  #504 (line in Coconut source)
            if _coconut_case_match_check_4:  #504 (line in Coconut source)
                first = _coconut_match_set_name_first  #504 (line in Coconut source)
            if _coconut_case_match_check_4 is True:  #504 (line in Coconut source)
                try:  #505 (line in Coconut source)
                    _coconut_tre_check_0 = _fail is _coconut_recursive_func_3  #505 (line in Coconut source)
                except _coconut.NameError:  #505 (line in Coconut source)
                    _coconut_tre_check_0 = False  #505 (line in Coconut source)
                if _coconut_tre_check_0:  #505 (line in Coconut source)
                    (failed, stack,) = (first, above,)  #505 (line in Coconut source)
                    continue  #505 (line in Coconut source)
                else:  #505 (line in Coconut source)
                    return _coconut_tail_call_of(_fail)(first, above)  #505 (line in Coconut source)

        if _coconut_case_match_check_4 is False:  #506 (line in Coconut source)
            if TYPE_CHECKING:  #506 (line in Coconut source)
                _coconut_case_match_to_4 = _coconut_case_match_to_4_orig  #506 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_4, _ObserveK):  #506 (line in Coconut source)
                _coconut_match_temp_77 = _coconut_case_match_to_4 if _coconut_type(_coconut_case_match_to_4) is _ObserveK and _coconut.len(_coconut_case_match_to_4) == 0 else _coconut_match_data_fields(_coconut_case_match_to_4, _ObserveK, '_ObserveK', 0)  #506 (line in Coconut source)
                if _coconut_match_temp_77 is not None:  #506 (line in Coconut source)
                    _coconut_case_match_check_4 = True  #506 (line in Coconut source)
            if _coconut_case_match_check_4 is True:  #506 (line in Coconut source)
                return _coconut_tail_call_of(_succeed)(  #507 (line in Coconut source)
                    _Ok(  #508 (line in Coconut source)
                        Left(failed.err),  #509 (line in Coconut source)
                        failed.index,  #510 (line in Coconut source)
                        failed.state,  #511 (line in Coconut source)
                        _no_hints if failed.consumed else _to_hints(  #512 (line in Coconut source)
                            failed.err, failed.index + failed.state.shift),  #513 (line in Coconut source)
                        failed.consumed),  #515 (line in Coconut source)
                    above)  #517 (line in Coconut source)
        if _coconut_case_match_check_4 is False:  #519 (line in Coconut source)
            if TYPE_CHECKING:  #519 (line in Coconut source)
                _coconut_case_match_to_4 = _coconut_case_match_to_4_orig  #519 (line in Coconut source)
                _coconut_match_set_name_report = _coconut_sentinel  #519 (line in Coconut source)
                _coconut_match_set_name_start = _coconut_sentinel  #519 (line in Coconut source)
                _coconut_match_set_name_st = _coconut_sentinel  #519 (line in Coconut source)
                report = _coconut_sentinel  #519 (line in Coconut source)
                start = _coconut_sentinel  #519 (line in Coconut source)
                st = _coconut_sentinel  #519 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_4, _WatchK):  #519 (line in Coconut source)
                _coconut_match_temp_78 = _coconut_case_match_to_4 if _coconut_type(_coconut_case_match_to_4) is _WatchK and _coconut.len(_coconut_case_match_to_4) == 3 else _coconut_match_data_fields(_coconut_case_match_to_4, _WatchK, '_WatchK', 3)  #519 (line in Coconut source)
                if _coconut_match_temp_78 is not None:  #519 (line in Coconut source)
                    _coconut_match_set_name_report = _coconut_match_temp_78[0]  #519 (line in Coconut source)
                    _coconut_match_set_name_start = _coconut_match_temp_78[1]  #519 (line in Coconut source)
                    _coconut_match_set_name_st = _coconut_match_temp_78[2]  #519 (line in Coconut source)
                    _coconut_case_match_check_4 = True  #519 (line in Coconut source)
            if _coconut_case_match_check_4:  #519 (line in Coconut source)
                report = _coconut_match_set_name_report  #519 (line in Coconut source)
                start = _coconut_match_set_name_start  #519 (line in Coconut source)
                st = _coconut_match_set_name_st  #519 (line in Coconut source)
            if _coconut_case_match_check_4 is True:  #519 (line in Coconut source)
                report(st, start, failed)  #520 (line in Coconut source)
                try:  #521 (line in Coconut source)
                    _coconut_tre_check_0 = _fail is _coconut_recursive_func_3  #521 (line in Coconut source)
                except _coconut.NameError:  #521 (line in Coconut source)
                    _coconut_tre_check_0 = False  #521 (line in Coconut source)
                if _coconut_tre_check_0:  #521 (line in Coconut source)
                    (failed, stack,) = (failed, above,)  #521 (line in Coconut source)
                    continue  #521 (line in Coconut source)
                else:  #521 (line in Coconut source)
                    return _coconut_tail_call_of(_fail)(failed, above)  #521 (line in Coconut source)



        if _coconut_case_match_check_4 is False:  #433 (line in Coconut source)
            if TYPE_CHECKING:  #433 (line in Coconut source)
                _coconut_case_match_to_4 = _coconut_case_match_to_4_orig  #433 (line in Coconut source)
                if _coconut.isinstance(_coconut_case_match_to_4, _BindK) or _coconut.isinstance(_coconut_case_match_to_4, _MapK) or _coconut.isinstance(_coconut_case_match_to_4, _ThenK) or _coconut.isinstance(_coconut_case_match_to_4, _AltK) or _coconut.isinstance(_coconut_case_match_to_4, _LabelK) or _coconut.isinstance(_coconut_case_match_to_4, _OrElseK) or _coconut.isinstance(_coconut_case_match_to_4, _ManyK) or _coconut.isinstance(_coconut_case_match_to_4, _TryK) or _coconut.isinstance(_coconut_case_match_to_4, _LookAheadK) or _coconut.isinstance(_coconut_case_match_to_4, _NotFollowedByK) or _coconut.isinstance(_coconut_case_match_to_4, _RecoverK) or _coconut.isinstance(_coconut_case_match_to_4, _RecoveringK) or _coconut.isinstance(_coconut_case_match_to_4, _ObserveK) or _coconut.isinstance(_coconut_case_match_to_4, _WatchK):  #433 (line in Coconut source)
                    _coconut.match_already_handled()  #433 (line in Coconut source)
                else:  #433 (line in Coconut source)
                    _coconut.match_must_be_total(_coconut_case_match_to_4)  #433 (line in Coconut source)
                    _coconut.match_unhandled(_coconut_case_match_to_4)  #433 (line in Coconut source)
                try: assert not _coconut.isinstance(frame, (_BindK, _MapK, _ThenK, _AltK, _LabelK, _OrElseK, _ManyK, _TryK, _LookAheadK, _NotFollowedByK, _RecoverK, _RecoveringK, _ObserveK, _WatchK))  #433 (line in Coconut source)
                finally: pass  #433 (line in Coconut source)
        return None  #428 (line in Coconut source)
_coconut_recursive_func_3 = _fail  #428 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_fail)  #428 (line in Coconut source)


def _to_hints(err: ParseError, offset: int) -> _Hints:  #524 (line in Coconut source)
    return err.expected if (isinstance)(err, TrivialError) and err.offset == offset else _no_hints  #525 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_to_hints)  #524 (line in Coconut source)


@_coconut_tco  #528 (line in Coconut source)
def _with_hints(hints: _Hints, err: ParseError) -> ParseError:  #528 (line in Coconut source)
    if hints and (isinstance)(err, TrivialError):  #531 (line in Coconut source)
        return _coconut_tail_call_of(err._replace)(expected=err.expected | hints)  #530 (line in Coconut source)
    return err  #531 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_with_hints)  #528 (line in Coconut source)


@_coconut_tco  #536 (line in Coconut source)
def _relabel(name: str, err: ParseError) -> ParseError:  #536 (line in Coconut source)
    if (isinstance)(err, TrivialError):  #539 (line in Coconut source)
        return _coconut_tail_call_of(err._replace)(expected=_coconut.frozenset([Label(name)]) if name else _no_hints)  #538 (line in Coconut source)
    return err  #539 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_relabel)  #536 (line in Coconut source)


@_coconut_tco  #544 (line in Coconut source)
def _combine(start: int, e1: ParseError, e2: ParseError) -> ParseError:  #544 (line in Coconut source)
    """
    Combines the errors of two alternatives that failed without consuming
    input. One that failed where they started wins over one that failed
    later (which only happens if it was wrapped in try_).
    """  #549 (line in Coconut source)
    _coconut_case_match_to_5 = (e1, e2)  #550 (line in Coconut source)
    _coconut_case_match_check_5 = False  # type: _coconut.bool  #551 (line in Coconut source)
    if TYPE_CHECKING:  #551 (line in Coconut source)
        _coconut_case_match_to_5_orig = _coconut_case_match_to_5  #551 (line in Coconut source)
        _coconut_match_set_name_o1 = _coconut_sentinel  #551 (line in Coconut source)
        _coconut_match_set_name_o2 = _coconut_sentinel  #551 (line in Coconut source)
        o1 = _coconut_sentinel  #551 (line in Coconut source)
        o2 = _coconut_sentinel  #551 (line in Coconut source)
    if ((_coconut.isinstance(_coconut_case_match_to_5, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_5, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_5, _coconut.abc.Sequence))) and (_coconut.len(_coconut_case_match_to_5) == 2):  #551 (line in Coconut source)
        _coconut_match_temp_79 = _coconut_case_match_to_5[0]  #551 (line in Coconut source)
        _coconut_match_temp_80 = _coconut_case_match_to_5[1]  #551 (line in Coconut source)
        if (_coconut.isinstance(_coconut_match_temp_79, TrivialError)) and (_coconut.isinstance(_coconut_match_temp_80, TrivialError)):  #551 (line in Coconut source)
            _coconut_match_temp_81 = _coconut_match_fields(_coconut_match_temp_79, TrivialError, 'TrivialError', 3)  # type: _coconut_matched_fields  #551 (line in Coconut source)
            _coconut_match_temp_82 = _coconut_match_fields(_coconut_match_temp_80, TrivialError, 'TrivialError', 3)  # type: _coconut_matched_fields  #551 (line in Coconut source)
            if (_coconut_match_temp_81 is not None) and (_coconut_match_temp_82 is not None):  #551 (line in Coconut source)
                _coconut_match_set_name_o1 = _coconut_match_temp_81[0]  #551 (line in Coconut source)
                _coconut_match_set_name_o2 = _coconut_match_temp_82[0]  #551 (line in Coconut source)
                _coconut_case_match_check_5 = True  #551 (line in Coconut source)
    if _coconut_case_match_check_5:  #551 (line in Coconut source)
        o1 = _coconut_match_set_name_o1  #551 (line in Coconut source)
        o2 = _coconut_match_set_name_o2  #551 (line in Coconut source)
    if _coconut_case_match_check_5 and not (o1 == start < o2):  #551 (line in Coconut source)
        _coconut_case_match_check_5 = False  #551 (line in Coconut source)
    if _coconut_case_match_check_5 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_case_match_to_5, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_5, _coconut.list)) and _coconut.isinstance(_coconut_case_match_to_5, _coconut.str_like_types)):  #551 (line in Coconut source)
        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case (TrivialError(o1, _, _), TrivialError(o2, _, _)) if o1 == start < o2:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #551 (line in Coconut source)
    if _coconut_case_match_check_5 is True:  #551 (line in Coconut source)
        if TYPE_CHECKING:  #551 (line in Coconut source)
            assert o1 == start < o2  #551 (line in Coconut source)
        return e1  #552 (line in Coconut source)
    if _coconut_case_match_check_5 is False:  #553 (line in Coconut source)
        if TYPE_CHECKING:  #553 (line in Coconut source)
            _coconut_case_match_to_5 = _coconut_case_match_to_5_orig  #553 (line in Coconut source)
            _coconut_match_set_name_o1 = _coconut_sentinel  #553 (line in Coconut source)
            _coconut_match_set_name_o2 = _coconut_sentinel  #553 (line in Coconut source)
            o1 = _coconut_sentinel  #553 (line in Coconut source)
            o2 = _coconut_sentinel  #553 (line in Coconut source)
        if ((_coconut.isinstance(_coconut_case_match_to_5, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_5, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_5, _coconut.abc.Sequence))) and (_coconut.len(_coconut_case_match_to_5) == 2):  #553 (line in Coconut source)
            _coconut_match_temp_83 = _coconut_case_match_to_5[0]  #553 (line in Coconut source)
            _coconut_match_temp_84 = _coconut_case_match_to_5[1]  #553 (line in Coconut source)
            if (_coconut.isinstance(_coconut_match_temp_83, TrivialError)) and (_coconut.isinstance(_coconut_match_temp_84, TrivialError)):  #553 (line in Coconut source)
                _coconut_match_temp_85 = _coconut_match_fields(_coconut_match_temp_83, TrivialError, 'TrivialError', 3)  # type: _coconut_matched_fields  #553 (line in Coconut source)
                _coconut_match_temp_86 = _coconut_match_fields(_coconut_match_temp_84, TrivialError, 'TrivialError', 3)  # type: _coconut_matched_fields  #553 (line in Coconut source)
                if (_coconut_match_temp_85 is not None) and (_coconut_match_temp_86 is not None):  #553 (line in Coconut source)
                    _coconut_match_set_name_o1 = _coconut_match_temp_85[0]  #553 (line in Coconut source)
                    _coconut_match_set_name_o2 = _coconut_match_temp_86[0]  #553 (line in Coconut source)
                    _coconut_case_match_check_5 = True  #553 (line in Coconut source)
        if _coconut_case_match_check_5:  #553 (line in Coconut source)
            o1 = _coconut_match_set_name_o1  #553 (line in Coconut source)
            o2 = _coconut_match_set_name_o2  #553 (line in Coconut source)
        if _coconut_case_match_check_5 and not (o2 == start < o1):  #553 (line in Coconut source)
            _coconut_case_match_check_5 = False  #553 (line in Coconut source)
        if _coconut_case_match_check_5 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_case_match_to_5, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_5, _coconut.list)) and _coconut.isinstance(_coconut_case_match_to_5, _coconut.str_like_types)):  #553 (line in Coconut source)
            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case (TrivialError(o1, _, _), TrivialError(o2, _, _)) if o2 == start < o1:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #553 (line in Coconut source)
        if _coconut_case_match_check_5 is True:  #553 (line in Coconut source)
            if TYPE_CHECKING:  #553 (line in Coconut source)
                assert o2 == start < o1  #553 (line in Coconut source)
            return e2  #554 (line in Coconut source)
    if _coconut_case_match_check_5 is False:  #555 (line in Coconut source)
        return _coconut_tail_call_of(mergeError)(e2, e1)  #556 (line in Coconut source)


# Running parsers:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_combine)  #544 (line in Coconut source)


_coconut_typevar_A_3 = _coconut.typing.TypeVar("_coconut_typevar_A_3", infer_variance=True)  #562 (line in Coconut source)

def runParser(p: Parsec[_coconut_typevar_A_3], name: str, inp: T.Any) -> Either[ParseErrorBundle, _coconut_typevar_A_3]:  #562 (line in Coconut source)
    """
    runParser :: Parsec e s a -> String -> s -> Either (ParseErrorBundle s e) a
    -- runs a parser on the input from the file (or whatever else) name
    """  #566 (line in Coconut source)
    return runParser_(p, initialState(name, inp))[1]  #567 (line in Coconut source)


#: parse :: Parsec e s a -> String -> s -> Either (ParseErrorBundle s e) a
if not TYPE_CHECKING: _coconut_lazy_annotate_def(runParser)  #562 (line in Coconut source)


parse = runParser  #571 (line in Coconut source)


_coconut_typevar_A_4 = _coconut.typing.TypeVar("_coconut_typevar_A_4", infer_variance=True)  #574 (line in Coconut source)

def runParser_(p: Parsec[_coconut_typevar_A_4], state: State) -> (_coconut.typing.Tuple[State, Either[ParseErrorBundle, _coconut_typevar_A_4]]):  #574 (line in Coconut source)
    """
    runParser' :: Parsec e s a -> State s e -> (State s e, Either (ParseErrorBundle s e) a)
    -- starts from any state, and also returns the final one
    """  #578 (line in Coconut source)
    _coconut_where_start_0 = _from_state(state)  #580 (line in Coconut source)
    _coconut_where_reply_0 = _parse(asParsec(p), 0, _coconut_where_start_0, ())  #581 (line in Coconut source)


    return (_state(_coconut_where_reply_0.state, _coconut_where_reply_0.index), _result(_coconut_where_reply_0, state.statePosState))  #579 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(runParser_)  #574 (line in Coconut source)


if TYPE_CHECKING:  #584 (line in Coconut source)
    @_coconut_tco  #584 (line in Coconut source)
    def _result(reply: _Reply, pst: PosState) -> Either[ParseErrorBundle, T.Any]:  #584 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_0() -> None:  #584 (line in Coconut source)
            if _coconut.isinstance(reply, _Failed) or _coconut.isinstance(reply, _Ok):  #584 (line in Coconut source)
                pass  #584 (line in Coconut source)
            else:  #584 (line in Coconut source)
                _coconut.match_must_be_total(reply)  #584 (line in Coconut source)
        if _coconut.isinstance(reply, _Failed):  #586 (line in Coconut source)
            err = reply.err  #586 (line in Coconut source)
            _coconut_case_st_0 = reply.state  #586 (line in Coconut source)
            return Left(_bundle([err,] + _coconut_case_st_0.errors, pst))  #586 (line in Coconut source)
        if _coconut.isinstance(reply, _Ok):  #587 (line in Coconut source)
            _coconut_case_st_1 = reply.state  #587 (line in Coconut source)
            if _coconut_case_st_1.errors:  #587 (line in Coconut source)
                return Left(_bundle(_coconut_case_st_1.errors, pst))  #587 (line in Coconut source)
        if _coconut.isinstance(reply, _Ok):  #588 (line in Coconut source)
            x = reply.value  #588 (line in Coconut source)
            return Right(x)  #588 (line in Coconut source)


        raise _coconut.NotImplementedError  #584 (line in Coconut source)
else:  #584 (line in Coconut source)
    @_coconut_tco  #584 (line in Coconut source)
    @_coconut_match_params('1 reply, pst', {"reply": '_Reply', "pst": 'PosState', "return": 'Either[ParseErrorBundle, T.Any]'})  #584 (line in Coconut source)
    def _result(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #584 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #584 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #584 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #584 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #584 (line in Coconut source)
        if not _coconut_match_check_1:  #586 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #586 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("pst" in _coconut_match_kwargs)):  #586 (line in Coconut source)
                _coconut_match_temp_87 = _coconut_match_args[0]  #586 (line in Coconut source)
                _coconut_match_temp_88 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("pst")  #586 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_87, _Failed):  #586 (line in Coconut source)
                    _coconut_match_temp_89 = _coconut_match_temp_87 if _coconut_type(_coconut_match_temp_87) is _Failed and _coconut.len(_coconut_match_temp_87) == 4 else _coconut_match_data_fields(_coconut_match_temp_87, _Failed, '_Failed', 4)  #586 (line in Coconut source)
                    _coconut_match_set_name_pst = _coconut_match_temp_88  #586 (line in Coconut source)
                    if _coconut_match_temp_89 is not None:  #586 (line in Coconut source)
                        _coconut_match_set_name_err = _coconut_match_temp_89[0]  #586 (line in Coconut source)
                        _coconut_match_set_name_st = _coconut_match_temp_89[2]  #586 (line in Coconut source)
                        if not _coconut_match_kwargs:  #586 (line in Coconut source)
                            _coconut_match_check_1 = True  #586 (line in Coconut source)
            if _coconut_match_check_1:  #586 (line in Coconut source)
                err = _coconut_match_set_name_err  #586 (line in Coconut source)
                st = _coconut_match_set_name_st  #586 (line in Coconut source)
                pst = _coconut_match_set_name_pst  #586 (line in Coconut source)

                return _coconut_tail_call_of(Left)(_bundle([err,] + st.errors, pst))  #586 (line in Coconut source)

        if not _coconut_match_check_1:  #587 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #587 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("pst" in _coconut_match_kwargs)):  #587 (line in Coconut source)
                _coconut_match_temp_90 = _coconut_match_args[0]  #587 (line in Coconut source)
                _coconut_match_temp_91 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("pst")  #587 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_90, _Ok):  #587 (line in Coconut source)
                    _coconut_match_temp_92 = _coconut_match_temp_90 if _coconut_type(_coconut_match_temp_90) is _Ok and _coconut.len(_coconut_match_temp_90) == 5 else _coconut_match_data_fields(_coconut_match_temp_90, _Ok, '_Ok', 5)  #587 (line in Coconut source)
                    _coconut_match_set_name_pst = _coconut_match_temp_91  #587 (line in Coconut source)
                    if _coconut_match_temp_92 is not None:  #587 (line in Coconut source)
                        _coconut_match_set_name_st = _coconut_match_temp_92[2]  #587 (line in Coconut source)
                        if not _coconut_match_kwargs:  #587 (line in Coconut source)
                            _coconut_match_check_1 = True  #587 (line in Coconut source)
            if _coconut_match_check_1:  #587 (line in Coconut source)
                st = _coconut_match_set_name_st  #587 (line in Coconut source)
                pst = _coconut_match_set_name_pst  #587 (line in Coconut source)
                if st.errors:  #587 (line in Coconut source)

                    return _coconut_tail_call_of(Left)(_bundle(st.errors, pst))  #587 (line in Coconut source)
                else:  #587 (line in Coconut source)
                    _coconut_match_check_1 = False  #587 (line in Coconut source)

        if not _coconut_match_check_1:  #588 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #588 (line in Coconut source)
            if _coconut_match_args_len == 2:  #588 (line in Coconut source)
                _coconut_match_temp_93 = _coconut_match_args[0]  #588 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_93, _Ok):  #588 (line in Coconut source)
                    _coconut_match_temp_94 = _coconut_match_temp_93 if _coconut_type(_coconut_match_temp_93) is _Ok and _coconut.len(_coconut_match_temp_93) == 5 else _coconut_match_data_fields(_coconut_match_temp_93, _Ok, '_Ok', 5)  #588 (line in Coconut source)
                    if _coconut_match_temp_94 is not None:  #588 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_94[0]  #588 (line in Coconut source)
                        if not _coconut_match_kwargs:  #588 (line in Coconut source)
                            _coconut_match_check_1 = True  #588 (line in Coconut source)
            if _coconut_match_check_1:  #588 (line in Coconut source)
                x = _coconut_match_set_name_x  #588 (line in Coconut source)

                return _coconut_tail_call_of(Right)(x)  #588 (line in Coconut source)



        if _coconut_match_check_1 is False:  #584 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _result', _coconut_match_args, _coconut_match_kwargs)  #584 (line in Coconut source)




@_coconut_tco  #591 (line in Coconut source)
def _bundle(errors: T.List[ParseError], pst: PosState) -> ParseErrorBundle:  #591 (line in Coconut source)
    return _coconut_tail_call_of(ParseErrorBundle)(fromList(sorted(errors, key=errorOffset)), pst)  #592 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_bundle)  #591 (line in Coconut source)


_coconut_typevar_A_5 = _coconut.typing.TypeVar("_coconut_typevar_A_5", infer_variance=True)  #595 (line in Coconut source)

@_coconut_tco  #599 (line in Coconut source)
def parseMaybe(p: Parsec[_coconut_typevar_A_5], inp: T.Any) -> Maybe[_coconut_typevar_A_5]:  #595 (line in Coconut source)
    """
    parseMaybe :: Parsec e s a -> s -> Maybe a
    -- p has to parse all of the input
    """  #599 (line in Coconut source)
    _coconut_case_match_to_6 = parse(asParsec(p).__bind__(lambda x: eof.__fmap__(const(x))), "", inp)  #600 (line in Coconut source)
    _coconut_case_match_check_6 = False  # type: _coconut.bool  #601 (line in Coconut source)
    if TYPE_CHECKING:  #601 (line in Coconut source)
        _coconut_case_match_to_6_orig = _coconut_case_match_to_6  #601 (line in Coconut source)
        _coconut_match_set_name_x = _coconut_sentinel  #601 (line in Coconut source)
        x = _coconut_sentinel  #601 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_6, Right):  #601 (line in Coconut source)
        _coconut_match_temp_95 = _coconut_match_fields(_coconut_case_match_to_6, Right, 'Right', 1)  # type: _coconut_matched_fields  #601 (line in Coconut source)
        if _coconut_match_temp_95 is not None:  #601 (line in Coconut source)
            _coconut_match_set_name_x = _coconut_match_temp_95[0]  #601 (line in Coconut source)
            _coconut_case_match_check_6 = True  #601 (line in Coconut source)
    if _coconut_case_match_check_6:  #601 (line in Coconut source)
        x = _coconut_match_set_name_x  #601 (line in Coconut source)
    if _coconut_case_match_check_6 is True:  #601 (line in Coconut source)
        return _coconut_tail_call_of(Just)(x)  #601 (line in Coconut source)
    if _coconut_case_match_check_6 is False:  #602 (line in Coconut source)
        if TYPE_CHECKING:  #602 (line in Coconut source)
            _coconut_case_match_to_6 = _coconut_case_match_to_6_orig  #602 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_6, Left):  #602 (line in Coconut source)
            _coconut_match_temp_96 = _coconut_match_fields(_coconut_case_match_to_6, Left, 'Left', 1)  # type: _coconut_matched_fields  #602 (line in Coconut source)
            if _coconut_match_temp_96 is not None:  #602 (line in Coconut source)
                _coconut_case_match_check_6 = True  #602 (line in Coconut source)
        if _coconut_case_match_check_6 is True:  #602 (line in Coconut source)
            return nothing  #602 (line in Coconut source)


    if _coconut_case_match_check_6 is False:  #600 (line in Coconut source)
        if TYPE_CHECKING:  #600 (line in Coconut source)
            _coconut_case_match_to_6 = _coconut_case_match_to_6_orig  #600 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_6, _coconut.unhandled_data_type(Right, 1)[0] or Right) or _coconut.isinstance(_coconut_case_match_to_6, _coconut.unhandled_data_type(Left, 1)[0] or Left):  #600 (line in Coconut source)
                _coconut.match_already_handled()  #600 (line in Coconut source)
            else:  #600 (line in Coconut source)
                _coconut.match_must_be_total(_coconut_case_match_to_6)  #600 (line in Coconut source)
                _coconut.match_unhandled(_coconut_case_match_to_6)  #600 (line in Coconut source)

    raise _coconut_MatchError('return match parse(asParsec(p).__bind__(x => eof.__fmap__(const(x))), "", inp):', _coconut_case_match_to_6)  #600 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(parseMaybe)  #595 (line in Coconut source)


@_coconut_tco  #605 (line in Coconut source)
def parseTest(p: Parsec[T.Any], inp: T.Any) -> IO[Unit]:  #605 (line in Coconut source)
    """
    parseTest :: (ShowErrorComponent e, Show a, ...) => Parsec e s a -> s -> IO ()
    -- prints the result, or the error
    """  #609 (line in Coconut source)
    _coconut_case_match_to_7 = parse(p, "", inp)  #610 (line in Coconut source)
    _coconut_case_match_check_7 = False  # type: _coconut.bool  #611 (line in Coconut source)
    if TYPE_CHECKING:  #611 (line in Coconut source)
        _coconut_case_match_to_7_orig = _coconut_case_match_to_7  #611 (line in Coconut source)
        _coconut_match_set_name_x = _coconut_sentinel  #611 (line in Coconut source)
        x = _coconut_sentinel  #611 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_7, Right):  #611 (line in Coconut source)
        _coconut_match_temp_97 = _coconut_match_fields(_coconut_case_match_to_7, Right, 'Right', 1)  # type: _coconut_matched_fields  #611 (line in Coconut source)
        if _coconut_match_temp_97 is not None:  #611 (line in Coconut source)
            _coconut_match_set_name_x = _coconut_match_temp_97[0]  #611 (line in Coconut source)
            _coconut_case_match_check_7 = True  #611 (line in Coconut source)
    if _coconut_case_match_check_7:  #611 (line in Coconut source)
        x = _coconut_match_set_name_x  #611 (line in Coconut source)
    if _coconut_case_match_check_7 is True:  #611 (line in Coconut source)
        return _coconut_tail_call_of(putStrLn)(show(x))  #611 (line in Coconut source)
    if _coconut_case_match_check_7 is False:  #612 (line in Coconut source)
        if TYPE_CHECKING:  #612 (line in Coconut source)
            _coconut_case_match_to_7 = _coconut_case_match_to_7_orig  #612 (line in Coconut source)
            _coconut_match_set_name_bundle = _coconut_sentinel  #612 (line in Coconut source)
            bundle = _coconut_sentinel  #612 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_7, Left):  #612 (line in Coconut source)
            _coconut_match_temp_98 = _coconut_match_fields(_coconut_case_match_to_7, Left, 'Left', 1)  # type: _coconut_matched_fields  #612 (line in Coconut source)
            if _coconut_match_temp_98 is not None:  #612 (line in Coconut source)
                _coconut_match_set_name_bundle = _coconut_match_temp_98[0]  #612 (line in Coconut source)
                _coconut_case_match_check_7 = True  #612 (line in Coconut source)
        if _coconut_case_match_check_7:  #612 (line in Coconut source)
            bundle = _coconut_match_set_name_bundle  #612 (line in Coconut source)
        if _coconut_case_match_check_7 is True:  #612 (line in Coconut source)
            return _coconut_tail_call_of(putStr)(errorBundlePretty(bundle))  #612 (line in Coconut source)


    # Failing:


    if _coconut_case_match_check_7 is False:  #610 (line in Coconut source)
        if TYPE_CHECKING:  #610 (line in Coconut source)
            _coconut_case_match_to_7 = _coconut_case_match_to_7_orig  #610 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_7, _coconut.unhandled_data_type(Right, 1)[0] or Right) or _coconut.isinstance(_coconut_case_match_to_7, _coconut.unhandled_data_type(Left, 1)[0] or Left):  #610 (line in Coconut source)
                _coconut.match_already_handled()  #610 (line in Coconut source)
            else:  #610 (line in Coconut source)
                _coconut.match_must_be_total(_coconut_case_match_to_7)  #610 (line in Coconut source)
                _coconut.match_unhandled(_coconut_case_match_to_7)  #610 (line in Coconut source)

    raise _coconut_MatchError('return match parse(p, "", inp):', _coconut_case_match_to_7)  #610 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(parseTest)  #605 (line in Coconut source)


def parseError(err: ParseError) -> Parsec[T.Any]:  #618 (line in Coconut source)
    """
    parseError :: MonadParsec e s m => ParseError s e -> m a
    -- fails with err
    """  #622 (line in Coconut source)
    return _Prim(lambda st, idx: _Failed(err, idx, st, False))  #623 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(parseError)  #618 (line in Coconut source)


def failure(unexpected: Maybe[ErrorItem], expected: _coconut.typing.Iterable[ErrorItem]) -> Parsec[T.Any]:  #626 (line in Coconut source)
    """
    failure :: MonadParsec e s m => Maybe (ErrorItem (Token s)) -> Set (ErrorItem (Token s)) -> m a
    """  #629 (line in Coconut source)
    return _Prim(lambda st, idx: _failed(st, idx, unexpected, frozenset(expected)))  #630 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(failure)  #626 (line in Coconut source)


def fancyFailure(errors: _coconut.typing.Iterable[ErrorFancy]) -> Parsec[T.Any]:  #633 (line in Coconut source)
    """
    fancyFailure :: MonadParsec e s m => Set (ErrorFancy e) -> m a
    """  #636 (line in Coconut source)
    return _Prim(  #637 (line in Coconut source)
        lambda st, idx: _Failed(  #638 (line in Coconut source)
            FancyError(idx + st.shift, frozenset(errors)), idx, st, False))  #639 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fancyFailure)  #633 (line in Coconut source)


@_coconut_tco  #644 (line in Coconut source)
def unexpected(item: ErrorItem) -> Parsec[T.Any]:  #644 (line in Coconut source)
    """
    unexpected :: MonadParsec e s m => ErrorItem (Token s) -> m a
    """  #647 (line in Coconut source)
    return _coconut_tail_call_of(failure)(Just(item), ())  #648 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(unexpected)  #644 (line in Coconut source)


@_coconut_tco  #651 (line in Coconut source)
def customFailure(error: T.Any) -> Parsec[T.Any]:  #651 (line in Coconut source)
    """
    customFailure :: MonadParsec e s m => e -> m a
    -- fails with any (hashable) data, which is shown with str, or with its
    --  __showErrorComponent__
    """  #656 (line in Coconut source)
    return _coconut_tail_call_of(fancyFailure)({ErrorCustom(error)})  #657 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(customFailure)  #651 (line in Coconut source)


if TYPE_CHECKING:  #660 (line in Coconut source)
    _coconut_typevar_A_6 = _coconut.typing.TypeVar("_coconut_typevar_A_6", infer_variance=True)  #660 (line in Coconut source)
    _coconut_typevar_M_1 = _coconut.typing.TypeVar("_coconut_typevar_M_1", infer_variance=True)  #660 (line in Coconut source)
    @_coconut.typing.overload  #660 (line in Coconut source)
    @_coconut_tco  #660 (line in Coconut source)
    def region(func: _coconut.typing.Callable[[ParseError], ParseError], p: Parsec[_coconut_typevar_A_6]) -> Parsec[_coconut_typevar_A_6]:  #660 (line in Coconut source)
        """
    region :: MonadParsec e s m => (ParseError s e -> ParseError s e) -> m a -> m a
    -- changes all of the errors of p, the registered ones too
    """  #660 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #660 (line in Coconut source)
    @_coconut.typing.overload  #660 (line in Coconut source)
    @_coconut_tco  #660 (line in Coconut source)
    def region(func: _coconut.typing.Callable[[ParseError], ParseError], p: _coconut_typevar_M_1) -> _coconut_typevar_M_1:  #660 (line in Coconut source)
        """
    region :: MonadParsec e s m => (ParseError s e -> ParseError s e) -> m a -> m a
    -- changes all of the errors of p, the registered ones too
    """  #660 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #660 (line in Coconut source)
    @_coconut_tco  #660 (line in Coconut source)
    def region(*_coconut_args: _coconut.typing.Any, **_coconut_kwargs: _coconut.typing.Any):  #660 (line in Coconut source)
        """
    region :: MonadParsec e s m => (ParseError s e -> ParseError s e) -> m a -> m a
    -- changes all of the errors of p, the registered ones too
    """  #660 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #660 (line in Coconut source)
else:  #660 (line in Coconut source)
    @_coconut_tco  #660 (line in Coconut source)
    @_coconut_match_params('0 func, p')  #660 (line in Coconut source)
    def region(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #660 (line in Coconut source)
        """
    region :: MonadParsec e s m => (ParseError s e -> ParseError s e) -> m a -> m a
    -- changes all of the errors of p, the registered ones too
    """  #660 (line in Coconut source)

        _coconut_match_check_2 = False  # type: _coconut.bool  #660 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #660 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #660 (line in Coconut source)
        if not _coconut_match_check_2:  #667 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("func" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("p" in _coconut_match_kwargs)):  #667 (line in Coconut source)
                _coconut_match_temp_99 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("func")  #667 (line in Coconut source)
                _coconut_match_temp_100 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("p")  #667 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_match_temp_99  #667 (line in Coconut source)
                _coconut_match_set_name_p = _coconut_match_temp_100  #667 (line in Coconut source)
                if not _coconut_match_kwargs:  #667 (line in Coconut source)
                    _coconut_match_check_2 = True  #667 (line in Coconut source)
            if _coconut_match_check_2:  #667 (line in Coconut source)
                func = _coconut_match_set_name_func  #667 (line in Coconut source)
                p = _coconut_match_set_name_p  #667 (line in Coconut source)

                return _coconut_tail_call_of(_errors.__bind__)(lambda before: _set_errors([]).__bind__(lambda _: (bind)(observing(p),  #668 (line in Coconut source)
                    (lambda result: _errors.__bind__(  #669 (line in Coconut source)
                        lambda during: _set_errors(list(map(func, during)) + before).__bind__(  #670 (line in Coconut source)
                            lambda _: _region_result(func, result)))))))  #671 (line in Coconut source)



        if _coconut_match_check_2 is False:  #660 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def region[A, M]', _coconut_match_args, _coconut_match_kwargs)  #660 (line in Coconut source)




if TYPE_CHECKING:  #677 (line in Coconut source)
    @_coconut_tco  #677 (line in Coconut source)
    def _region_result(func: _coconut.typing.Callable[[ParseError], ParseError], result: Either[ParseError, T.Any]) -> Parsec[T.Any]:  #677 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_1() -> None:  #677 (line in Coconut source)
            if _coconut.isinstance(result, _coconut.unhandled_data_type(Left, 1)[0] or Left) or _coconut.isinstance(result, _coconut.unhandled_data_type(Right, 1)[0] or Right):  #677 (line in Coconut source)
                pass  #677 (line in Coconut source)
            else:  #677 (line in Coconut source)
                _coconut.match_must_be_total(result)  #677 (line in Coconut source)
        _coconut_case_fields_0 = _coconut_match_fields(None, Left, 'Left', 1)  # type: _coconut_matched_fields  #682 (line in Coconut source)
        _coconut_case_fields_1 = _coconut_match_fields(None, Right, 'Right', 1)  # type: _coconut_matched_fields  #683 (line in Coconut source)
        if _coconut.isinstance(result, Left):  #682 (line in Coconut source)
            err = _coconut.fields_of(Left)(result)[0]  #682 (line in Coconut source)
            return parseError(func(err))  #682 (line in Coconut source)
        if _coconut.isinstance(result, Right):  #683 (line in Coconut source)
            x = _coconut.fields_of(Right)(result)[0]  #683 (line in Coconut source)
            return _Pure(x)  #683 (line in Coconut source)


        raise _coconut.NotImplementedError  #677 (line in Coconut source)
else:  #677 (line in Coconut source)
    @_coconut_tco  #677 (line in Coconut source)
    @_coconut_match_params('2 func, result', {"func": '_coconut.typing.Callable[[ParseError], ParseError]', "result": 'Either[ParseError, T.Any]', "return": 'Parsec[T.Any]'})  #677 (line in Coconut source)
    def _region_result(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #677 (line in Coconut source)

        _coconut_match_check_3 = False  # type: _coconut.bool  #677 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #677 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #677 (line in Coconut source)
        if not _coconut_match_check_3:  #682 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("func" not in _coconut_match_kwargs):  #682 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_match_args[0]  #682 (line in Coconut source)
                _coconut_match_temp_101 = _coconut_match_args[1]  #682 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_101, Left):  #682 (line in Coconut source)
                    _coconut_match_temp_102 = _coconut_match_fields(_coconut_match_temp_101, Left, 'Left', 1)  # type: _coconut_matched_fields  #682 (line in Coconut source)
                    if _coconut_match_temp_102 is not None:  #682 (line in Coconut source)
                        _coconut_match_set_name_err = _coconut_match_temp_102[0]  #682 (line in Coconut source)
                        if not _coconut_match_kwargs:  #682 (line in Coconut source)
                            _coconut_match_check_3 = True  #682 (line in Coconut source)
            if _coconut_match_check_3:  #682 (line in Coconut source)
                func = _coconut_match_set_name_func  #682 (line in Coconut source)
                err = _coconut_match_set_name_err  #682 (line in Coconut source)

                return _coconut_tail_call_of(parseError)(func(err))  #682 (line in Coconut source)

        if not _coconut_match_check_3:  #683 (line in Coconut source)
            if _coconut_match_args_len == 2:  #683 (line in Coconut source)
                _coconut_match_temp_103 = _coconut_match_args[1]  #683 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_103, Right):  #683 (line in Coconut source)
                    _coconut_match_temp_104 = _coconut_match_fields(_coconut_match_temp_103, Right, 'Right', 1)  # type: _coconut_matched_fields  #683 (line in Coconut source)
                    if _coconut_match_temp_104 is not None:  #683 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_104[0]  #683 (line in Coconut source)
                        if not _coconut_match_kwargs:  #683 (line in Coconut source)
                            _coconut_match_check_3 = True  #683 (line in Coconut source)
            if _coconut_match_check_3:  #683 (line in Coconut source)
                x = _coconut_match_set_name_x  #683 (line in Coconut source)

                return _Pure(x)  #683 (line in Coconut source)



        if _coconut_match_check_3 is False:  #677 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _region_result', _coconut_match_args, _coconut_match_kwargs)  #677 (line in Coconut source)




@_coconut_tco  #686 (line in Coconut source)
def registerParseError(err: ParseError) -> Parsec[Unit]:  #686 (line in Coconut source)
    """
    registerParseError :: MonadParsec e s m => ParseError s e -> m ()
    -- records an error and goes on parsing: the parse fails at its end, with
    --  all of the recorded errors
    """  #691 (line in Coconut source)
    return _coconut_tail_call_of(_errors.__bind__)(lambda errors: _set_errors([err,] + errors))  #692 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(registerParseError)  #686 (line in Coconut source)


@_coconut_tco  #695 (line in Coconut source)
def registerFailure(  #695 (line in Coconut source)
    unexpected: Maybe[ErrorItem],  #696 (line in Coconut source)
    expected: _coconut.typing.Iterable[ErrorItem]  #697 (line in Coconut source)
    ) -> Parsec[Unit]:  #698 (line in Coconut source)
    """
    registerFailure :: MonadParsec e s m => Maybe (ErrorItem (Token s)) -> Set (ErrorItem (Token s)) -> m ()
    """  #701 (line in Coconut source)
    return _coconut_tail_call_of(getOffset.__bind__)(  #702 (line in Coconut source)
        lambda offset: registerParseError(  #703 (line in Coconut source)
            TrivialError(offset, unexpected, frozenset(expected))))  #704 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(registerFailure)  #695 (line in Coconut source)


@_coconut_tco  #709 (line in Coconut source)
def registerFancyFailure(errors: _coconut.typing.Iterable[ErrorFancy]) -> Parsec[Unit]:  #709 (line in Coconut source)
    """
    registerFancyFailure :: MonadParsec e s m => Set (ErrorFancy e) -> m ()
    """  #712 (line in Coconut source)
    return _coconut_tail_call_of(getOffset.__bind__)(  #713 (line in Coconut source)
        lambda offset: registerParseError(FancyError(offset, frozenset(errors))))  #714 (line in Coconut source)


# Changing how a parser behaves:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(registerFancyFailure)  #709 (line in Coconut source)


if TYPE_CHECKING:  #721 (line in Coconut source)
    _coconut_typevar_A_7 = _coconut.typing.TypeVar("_coconut_typevar_A_7", infer_variance=True)  #721 (line in Coconut source)
    _coconut_typevar_M_2 = _coconut.typing.TypeVar("_coconut_typevar_M_2", infer_variance=True)  #721 (line in Coconut source)
    @_coconut.typing.overload  #721 (line in Coconut source)
    @_coconut_tco  #721 (line in Coconut source)
    def label(name: str, p: Parsec[_coconut_typevar_A_7]) -> Parsec[_coconut_typevar_A_7]:  #721 (line in Coconut source)
        """
    label :: MonadParsec e s m => String -> m a -> m a
    -- if p fails without consuming input, it says that it expected name
    """  #721 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #721 (line in Coconut source)
    @_coconut.typing.overload  #721 (line in Coconut source)
    @_coconut_tco  #721 (line in Coconut source)
    def label(name: str, p: _coconut_typevar_M_2) -> _coconut_typevar_M_2:  #721 (line in Coconut source)
        """
    label :: MonadParsec e s m => String -> m a -> m a
    -- if p fails without consuming input, it says that it expected name
    """  #721 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #721 (line in Coconut source)
    @_coconut_tco  #721 (line in Coconut source)
    def label(*_coconut_args: _coconut.typing.Any, **_coconut_kwargs: _coconut.typing.Any):  #721 (line in Coconut source)
        """
    label :: MonadParsec e s m => String -> m a -> m a
    -- if p fails without consuming input, it says that it expected name
    """  #721 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #721 (line in Coconut source)
else:  #721 (line in Coconut source)
    @_coconut_tco  #721 (line in Coconut source)
    @_coconut_match_params('0 name, p')  #721 (line in Coconut source)
    def label(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #721 (line in Coconut source)
        """
    label :: MonadParsec e s m => String -> m a -> m a
    -- if p fails without consuming input, it says that it expected name
    """  #721 (line in Coconut source)

        _coconut_match_check_4 = False  # type: _coconut.bool  #721 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #721 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #721 (line in Coconut source)
        if not _coconut_match_check_4:  #728 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("name" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("p" in _coconut_match_kwargs)):  #728 (line in Coconut source)
                _coconut_match_temp_105 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("name")  #728 (line in Coconut source)
                _coconut_match_temp_106 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("p")  #728 (line in Coconut source)
                _coconut_match_set_name_name = _coconut_match_temp_105  #728 (line in Coconut source)
                _coconut_match_set_name_p = _coconut_match_temp_106  #728 (line in Coconut source)
                if not _coconut_match_kwargs:  #728 (line in Coconut source)
                    _coconut_match_check_4 = True  #728 (line in Coconut source)
            if _coconut_match_check_4:  #728 (line in Coconut source)
                name = _coconut_match_set_name_name  #728 (line in Coconut source)
                p = _coconut_match_set_name_p  #728 (line in Coconut source)

                return _coconut_tail_call_of(over_stack)("label", lambda q: _Label(asParsec(q), name), _parser(p))  #728 (line in Coconut source)





        if _coconut_match_check_4 is False:  #721 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def label[A, M]', _coconut_match_args, _coconut_match_kwargs)  #721 (line in Coconut source)




@_coconut_tco  #734 (line in Coconut source)
def _coconut_op_U3c_U3f_U3e(p: T.Any, name: str) -> T.Any:  #734 (line in Coconut source)
    """
    (<?>) :: MonadParsec e s m => m a -> String -> m a
    """  #737 (line in Coconut source)
    return _coconut_tail_call_of(label)(name, p)  #738 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_op_U3c_U3f_U3e)  #734 (line in Coconut source)


if TYPE_CHECKING:  #741 (line in Coconut source)
    _coconut_typevar_A_8 = _coconut.typing.TypeVar("_coconut_typevar_A_8", infer_variance=True)  #741 (line in Coconut source)
    _coconut_typevar_M_3 = _coconut.typing.TypeVar("_coconut_typevar_M_3", infer_variance=True)  #741 (line in Coconut source)
    @_coconut.typing.overload  #741 (line in Coconut source)
    @_coconut_tco  #741 (line in Coconut source)
    def hidden(p: Parsec[_coconut_typevar_A_8]) -> Parsec[_coconut_typevar_A_8]:  #741 (line in Coconut source)
        """
    hidden :: MonadParsec e s m => m a -> m a
    -- leaves p out of what errors say was expected
    """  #741 (line in Coconut source)

        return label("", p)  #748 (line in Coconut source)


    @_coconut.typing.overload  #741 (line in Coconut source)
    @_coconut_tco  #741 (line in Coconut source)
    def hidden(p: _coconut_typevar_M_3) -> _coconut_typevar_M_3:  #741 (line in Coconut source)
        """
    hidden :: MonadParsec e s m => m a -> m a
    -- leaves p out of what errors say was expected
    """  #741 (line in Coconut source)

        return label("", p)  #748 (line in Coconut source)


    @_coconut_tco  #741 (line in Coconut source)
    def hidden(*_coconut_args: _coconut.typing.Any, **_coconut_kwargs: _coconut.typing.Any):  #741 (line in Coconut source)
        """
    hidden :: MonadParsec e s m => m a -> m a
    -- leaves p out of what errors say was expected
    """  #741 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #741 (line in Coconut source)
else:  #741 (line in Coconut source)
    @_coconut_tco  #741 (line in Coconut source)
    @_coconut_match_params('0 p')  #741 (line in Coconut source)
    def hidden(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #741 (line in Coconut source)
        """
    hidden :: MonadParsec e s m => m a -> m a
    -- leaves p out of what errors say was expected
    """  #741 (line in Coconut source)

        _coconut_match_check_5 = False  # type: _coconut.bool  #741 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #741 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #741 (line in Coconut source)
        if not _coconut_match_check_5:  #748 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("p" in _coconut_match_kwargs)):  #748 (line in Coconut source)
                _coconut_match_temp_107 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("p")  #748 (line in Coconut source)
                _coconut_match_set_name_p = _coconut_match_temp_107  #748 (line in Coconut source)
                if not _coconut_match_kwargs:  #748 (line in Coconut source)
                    _coconut_match_check_5 = True  #748 (line in Coconut source)
            if _coconut_match_check_5:  #748 (line in Coconut source)
                p = _coconut_match_set_name_p  #748 (line in Coconut source)

                return _coconut_tail_call_of(label)("", p)  #748 (line in Coconut source)



        if _coconut_match_check_5 is False:  #741 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def hidden[A, M]', _coconut_match_args, _coconut_match_kwargs)  #741 (line in Coconut source)




if TYPE_CHECKING:  #751 (line in Coconut source)
    _coconut_typevar_A_9 = _coconut.typing.TypeVar("_coconut_typevar_A_9", infer_variance=True)  #751 (line in Coconut source)
    _coconut_typevar_M_4 = _coconut.typing.TypeVar("_coconut_typevar_M_4", infer_variance=True)  #751 (line in Coconut source)
    @_coconut.typing.overload  #751 (line in Coconut source)
    @_coconut_tco  #751 (line in Coconut source)
    def try_(p: Parsec[_coconut_typevar_A_9]) -> Parsec[_coconut_typevar_A_9]:  #751 (line in Coconut source)
        """
    try :: MonadParsec e s m => m a -> m a
    -- p, but if p fails after consuming input, as if it hadn't consumed any
    """  #751 (line in Coconut source)

        return over_stack("try_", _coconut_base_compose(asParsec, (_Try, 0, False)), _parser(p))  #758 (line in Coconut source)


    @_coconut.typing.overload  #751 (line in Coconut source)
    @_coconut_tco  #751 (line in Coconut source)
    def try_(p: _coconut_typevar_M_4) -> _coconut_typevar_M_4:  #751 (line in Coconut source)
        """
    try :: MonadParsec e s m => m a -> m a
    -- p, but if p fails after consuming input, as if it hadn't consumed any
    """  #751 (line in Coconut source)

        return over_stack("try_", _coconut_base_compose(asParsec, (_Try, 0, False)), _parser(p))  #758 (line in Coconut source)


    @_coconut_tco  #751 (line in Coconut source)
    def try_(*_coconut_args: _coconut.typing.Any, **_coconut_kwargs: _coconut.typing.Any):  #751 (line in Coconut source)
        """
    try :: MonadParsec e s m => m a -> m a
    -- p, but if p fails after consuming input, as if it hadn't consumed any
    """  #751 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #751 (line in Coconut source)
else:  #751 (line in Coconut source)
    @_coconut_tco  #751 (line in Coconut source)
    @_coconut_match_params('0 p')  #751 (line in Coconut source)
    def try_(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #751 (line in Coconut source)
        """
    try :: MonadParsec e s m => m a -> m a
    -- p, but if p fails after consuming input, as if it hadn't consumed any
    """  #751 (line in Coconut source)

        _coconut_match_check_6 = False  # type: _coconut.bool  #751 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #751 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #751 (line in Coconut source)
        if not _coconut_match_check_6:  #758 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("p" in _coconut_match_kwargs)):  #758 (line in Coconut source)
                _coconut_match_temp_108 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("p")  #758 (line in Coconut source)
                _coconut_match_set_name_p = _coconut_match_temp_108  #758 (line in Coconut source)
                if not _coconut_match_kwargs:  #758 (line in Coconut source)
                    _coconut_match_check_6 = True  #758 (line in Coconut source)
            if _coconut_match_check_6:  #758 (line in Coconut source)
                p = _coconut_match_set_name_p  #758 (line in Coconut source)

                return _coconut_tail_call_of(over_stack)("try_", _coconut_base_compose(asParsec, (_Try, 0, False)), _parser(p))  #758 (line in Coconut source)



        if _coconut_match_check_6 is False:  #751 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def try_[A, M]', _coconut_match_args, _coconut_match_kwargs)  #751 (line in Coconut source)




if TYPE_CHECKING:  #761 (line in Coconut source)
    _coconut_typevar_A_10 = _coconut.typing.TypeVar("_coconut_typevar_A_10", infer_variance=True)  #761 (line in Coconut source)
    _coconut_typevar_M_5 = _coconut.typing.TypeVar("_coconut_typevar_M_5", infer_variance=True)  #761 (line in Coconut source)
    @_coconut.typing.overload  #761 (line in Coconut source)
    @_coconut_tco  #761 (line in Coconut source)
    def lookAhead(p: Parsec[_coconut_typevar_A_10]) -> Parsec[_coconut_typevar_A_10]:  #761 (line in Coconut source)
        """
    lookAhead :: MonadParsec e s m => m a -> m a
    -- p's result, without consuming input (if p fails after consuming
    --  input, lookAhead does too)
    """  #761 (line in Coconut source)

        return over_looking("lookAhead", _coconut_base_compose(asParsec, (_LookAhead, 0, False)), _parser(p))  #769 (line in Coconut source)


    @_coconut.typing.overload  #761 (line in Coconut source)
    @_coconut_tco  #761 (line in Coconut source)
    def lookAhead(p: _coconut_typevar_M_5) -> _coconut_typevar_M_5:  #761 (line in Coconut source)
        """
    lookAhead :: MonadParsec e s m => m a -> m a
    -- p's result, without consuming input (if p fails after consuming
    --  input, lookAhead does too)
    """  #761 (line in Coconut source)

        return over_looking("lookAhead", _coconut_base_compose(asParsec, (_LookAhead, 0, False)), _parser(p))  #769 (line in Coconut source)


    @_coconut_tco  #761 (line in Coconut source)
    def lookAhead(*_coconut_args: _coconut.typing.Any, **_coconut_kwargs: _coconut.typing.Any):  #761 (line in Coconut source)
        """
    lookAhead :: MonadParsec e s m => m a -> m a
    -- p's result, without consuming input (if p fails after consuming
    --  input, lookAhead does too)
    """  #761 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #761 (line in Coconut source)
else:  #761 (line in Coconut source)
    @_coconut_tco  #761 (line in Coconut source)
    @_coconut_match_params('0 p')  #761 (line in Coconut source)
    def lookAhead(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #761 (line in Coconut source)
        """
    lookAhead :: MonadParsec e s m => m a -> m a
    -- p's result, without consuming input (if p fails after consuming
    --  input, lookAhead does too)
    """  #761 (line in Coconut source)

        _coconut_match_check_7 = False  # type: _coconut.bool  #761 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #761 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #761 (line in Coconut source)
        if not _coconut_match_check_7:  #769 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("p" in _coconut_match_kwargs)):  #769 (line in Coconut source)
                _coconut_match_temp_109 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("p")  #769 (line in Coconut source)
                _coconut_match_set_name_p = _coconut_match_temp_109  #769 (line in Coconut source)
                if not _coconut_match_kwargs:  #769 (line in Coconut source)
                    _coconut_match_check_7 = True  #769 (line in Coconut source)
            if _coconut_match_check_7:  #769 (line in Coconut source)
                p = _coconut_match_set_name_p  #769 (line in Coconut source)

                return _coconut_tail_call_of(over_looking)("lookAhead", _coconut_base_compose(asParsec, (_LookAhead, 0, False)), _parser(p))  #769 (line in Coconut source)



        if _coconut_match_check_7 is False:  #761 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def lookAhead[A, M]', _coconut_match_args, _coconut_match_kwargs)  #761 (line in Coconut source)




if TYPE_CHECKING:  #772 (line in Coconut source)
    @_coconut.typing.overload  #772 (line in Coconut source)
    @_coconut_tco  #772 (line in Coconut source)
    def notFollowedBy(p: Parsec[T.Any]) -> Parsec[Unit]:  #772 (line in Coconut source)
        """
    notFollowedBy :: MonadParsec e s m => m a -> m ()
    -- succeeds only if p fails, and never consumes input
    """  #772 (line in Coconut source)

        return over_discarding("notFollowedBy", _coconut_base_compose(asParsec, (_NotFollowedBy, 0, False)), _parser(p))  #779 (line in Coconut source)


    @_coconut.typing.overload  #772 (line in Coconut source)
    @_coconut_tco  #772 (line in Coconut source)
    def notFollowedBy(p: T.Any) -> T.Any:  #772 (line in Coconut source)
        """
    notFollowedBy :: MonadParsec e s m => m a -> m ()
    -- succeeds only if p fails, and never consumes input
    """  #772 (line in Coconut source)

        return over_discarding("notFollowedBy", _coconut_base_compose(asParsec, (_NotFollowedBy, 0, False)), _parser(p))  #779 (line in Coconut source)


    @_coconut_tco  #772 (line in Coconut source)
    def notFollowedBy(*_coconut_args: _coconut.typing.Any, **_coconut_kwargs: _coconut.typing.Any):  #772 (line in Coconut source)
        """
    notFollowedBy :: MonadParsec e s m => m a -> m ()
    -- succeeds only if p fails, and never consumes input
    """  #772 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #772 (line in Coconut source)
else:  #772 (line in Coconut source)
    @_coconut_tco  #772 (line in Coconut source)
    @_coconut_match_params('0 p')  #772 (line in Coconut source)
    def notFollowedBy(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #772 (line in Coconut source)
        """
    notFollowedBy :: MonadParsec e s m => m a -> m ()
    -- succeeds only if p fails, and never consumes input
    """  #772 (line in Coconut source)

        _coconut_match_check_8 = False  # type: _coconut.bool  #772 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #772 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #772 (line in Coconut source)
        if not _coconut_match_check_8:  #779 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("p" in _coconut_match_kwargs)):  #779 (line in Coconut source)
                _coconut_match_temp_110 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("p")  #779 (line in Coconut source)
                _coconut_match_set_name_p = _coconut_match_temp_110  #779 (line in Coconut source)
                if not _coconut_match_kwargs:  #779 (line in Coconut source)
                    _coconut_match_check_8 = True  #779 (line in Coconut source)
            if _coconut_match_check_8:  #779 (line in Coconut source)
                p = _coconut_match_set_name_p  #779 (line in Coconut source)

                return _coconut_tail_call_of(over_discarding)("notFollowedBy", _coconut_base_compose(asParsec, (_NotFollowedBy, 0, False)), _parser(p))  #779 (line in Coconut source)



        if _coconut_match_check_8 is False:  #772 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def notFollowedBy', _coconut_match_args, _coconut_match_kwargs)  #772 (line in Coconut source)




if TYPE_CHECKING:  #782 (line in Coconut source)
    _coconut_typevar_A_11 = _coconut.typing.TypeVar("_coconut_typevar_A_11", infer_variance=True)  #782 (line in Coconut source)
    _coconut_typevar_B_3 = _coconut.typing.TypeVar("_coconut_typevar_B_3", infer_variance=True)  #782 (line in Coconut source)
    @_coconut.typing.overload  #782 (line in Coconut source)
    @_coconut_tco  #782 (line in Coconut source)
    def withRecovery(handler: _coconut.typing.Callable[[ParseError], Parsec[_coconut_typevar_B_3]], p: Parsec[_coconut_typevar_A_11]) -> Parsec[_coconut.typing.Union[_coconut_typevar_A_11, _coconut_typevar_B_3]]:  #782 (line in Coconut source)
        """
    withRecovery :: MonadParsec e s m => (ParseError s e -> m a) -> m a -> m a
    -- if p fails, goes on with handler from where it failed; to report
    --  several errors, handler can register the error and skip to a place
    --  where parsing makes sense again
    """  #782 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #782 (line in Coconut source)
    @_coconut.typing.overload  #782 (line in Coconut source)
    @_coconut_tco  #782 (line in Coconut source)
    def withRecovery(handler: _coconut.typing.Callable[[ParseError], T.Any], p: T.Any) -> T.Any:  #782 (line in Coconut source)
        """
    withRecovery :: MonadParsec e s m => (ParseError s e -> m a) -> m a -> m a
    -- if p fails, goes on with handler from where it failed; to report
    --  several errors, handler can register the error and skip to a place
    --  where parsing makes sense again
    """  #782 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #782 (line in Coconut source)
    @_coconut_tco  #782 (line in Coconut source)
    def withRecovery(*_coconut_args: _coconut.typing.Any, **_coconut_kwargs: _coconut.typing.Any):  #782 (line in Coconut source)
        """
    withRecovery :: MonadParsec e s m => (ParseError s e -> m a) -> m a -> m a
    -- if p fails, goes on with handler from where it failed; to report
    --  several errors, handler can register the error and skip to a place
    --  where parsing makes sense again
    """  #782 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #782 (line in Coconut source)
else:  #782 (line in Coconut source)
    @_coconut_tco  #782 (line in Coconut source)
    @_coconut_match_params('0 handler, p')  #782 (line in Coconut source)
    def withRecovery(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #782 (line in Coconut source)
        """
    withRecovery :: MonadParsec e s m => (ParseError s e -> m a) -> m a -> m a
    -- if p fails, goes on with handler from where it failed; to report
    --  several errors, handler can register the error and skip to a place
    --  where parsing makes sense again
    """  #782 (line in Coconut source)

        _coconut_match_check_9 = False  # type: _coconut.bool  #782 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #782 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #782 (line in Coconut source)
        if not _coconut_match_check_9:  #791 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("handler" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("p" in _coconut_match_kwargs)):  #791 (line in Coconut source)
                _coconut_match_temp_111 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("handler")  #791 (line in Coconut source)
                _coconut_match_temp_112 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("p")  #791 (line in Coconut source)
                _coconut_match_set_name_handler = _coconut_match_temp_111  #791 (line in Coconut source)
                _coconut_match_set_name_p = _coconut_match_temp_112  #791 (line in Coconut source)
                if not _coconut_match_kwargs:  #791 (line in Coconut source)
                    _coconut_match_check_9 = True  #791 (line in Coconut source)
            if _coconut_match_check_9:  #791 (line in Coconut source)
                handler = _coconut_match_set_name_handler  #791 (line in Coconut source)
                p = _coconut_match_set_name_p  #791 (line in Coconut source)

                return _coconut_tail_call_of(over_recovery)(  #791 (line in Coconut source)
                    "withRecovery", lambda h, q: _Recover(asParsec(q), h), handler, _parser(p))  #792 (line in Coconut source)



        if _coconut_match_check_9 is False:  #782 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def withRecovery[A, B]', _coconut_match_args, _coconut_match_kwargs)  #782 (line in Coconut source)




if TYPE_CHECKING:  #796 (line in Coconut source)
    _coconut_typevar_A_12 = _coconut.typing.TypeVar("_coconut_typevar_A_12", infer_variance=True)  #796 (line in Coconut source)
    @_coconut.typing.overload  #796 (line in Coconut source)
    @_coconut_tco  #796 (line in Coconut source)
    def observing(p: Parsec[_coconut_typevar_A_12]) -> Parsec[Either[ParseError, _coconut_typevar_A_12]]:  #796 (line in Coconut source)
        """
    observing :: MonadParsec e s m => m a -> m (Either (ParseError s e) a)
    -- gives p's error as a Left, instead of failing (wherever p stopped)
    """  #796 (line in Coconut source)

        return over_observing("observing", _coconut_base_compose(asParsec, (_Observe, 0, False)), _parser(p))  #803 (line in Coconut source)


    # Primitive parsers:


    @_coconut.typing.overload  #796 (line in Coconut source)
    @_coconut_tco  #796 (line in Coconut source)
    def observing(p: T.Any) -> T.Any:  #796 (line in Coconut source)
        """
    observing :: MonadParsec e s m => m a -> m (Either (ParseError s e) a)
    -- gives p's error as a Left, instead of failing (wherever p stopped)
    """  #796 (line in Coconut source)

        return over_observing("observing", _coconut_base_compose(asParsec, (_Observe, 0, False)), _parser(p))  #803 (line in Coconut source)





    @_coconut_tco  #796 (line in Coconut source)
    def observing(*_coconut_args: _coconut.typing.Any, **_coconut_kwargs: _coconut.typing.Any):  #796 (line in Coconut source)
        """
    observing :: MonadParsec e s m => m a -> m (Either (ParseError s e) a)
    -- gives p's error as a Left, instead of failing (wherever p stopped)
    """  #796 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #796 (line in Coconut source)
else:  #796 (line in Coconut source)
    @_coconut_tco  #796 (line in Coconut source)
    @_coconut_match_params('0 p')  #796 (line in Coconut source)
    def observing(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #796 (line in Coconut source)
        """
    observing :: MonadParsec e s m => m a -> m (Either (ParseError s e) a)
    -- gives p's error as a Left, instead of failing (wherever p stopped)
    """  #796 (line in Coconut source)

        _coconut_match_check_10 = False  # type: _coconut.bool  #796 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #796 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #796 (line in Coconut source)
        if not _coconut_match_check_10:  #803 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("p" in _coconut_match_kwargs)):  #803 (line in Coconut source)
                _coconut_match_temp_113 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("p")  #803 (line in Coconut source)
                _coconut_match_set_name_p = _coconut_match_temp_113  #803 (line in Coconut source)
                if not _coconut_match_kwargs:  #803 (line in Coconut source)
                    _coconut_match_check_10 = True  #803 (line in Coconut source)
            if _coconut_match_check_10:  #803 (line in Coconut source)
                p = _coconut_match_set_name_p  #803 (line in Coconut source)

                return _coconut_tail_call_of(over_observing)("observing", _coconut_base_compose(asParsec, (_Observe, 0, False)), _parser(p))  #803 (line in Coconut source)






        if _coconut_match_check_10 is False:  #796 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def observing[A]', _coconut_match_args, _coconut_match_kwargs)  #796 (line in Coconut source)




@_coconut_tco  #809 (line in Coconut source)
def _chunk(inp: T.Any, start: int, end: int) -> T.Any:  #809 (line in Coconut source)
    """Some tokens, as they are in a Tokens (hashable)."""  #810 (line in Coconut source)
    _coconut_where_chunk_0 = inp[start:end]  #812 (line in Coconut source)


    if (isinstance)(_coconut_where_chunk_0, (str, bytes)):  #811 (line in Coconut source)
        return _coconut_where_chunk_0  #811 (line in Coconut source)
    return _coconut_tail_call_of(tuple)(_coconut_where_chunk_0)  #811 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_chunk)  #809 (line in Coconut source)


@_coconut_tco  #815 (line in Coconut source)
def _item_at(st: _St, idx: int) -> ErrorItem:  #815 (line in Coconut source)
    if idx < len(st.inp):  #816 (line in Coconut source)
        return _coconut_tail_call_of(Tokens)(_chunk(st.inp, idx, idx + 1))  #816 (line in Coconut source)
    return _coconut_tail_call_of(EndOfInput)()  #816 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_item_at)  #815 (line in Coconut source)


if TYPE_CHECKING:  #819 (line in Coconut source)
    @_coconut_tco  #819 (line in Coconut source)
    def _token_like(inp: T.Any, tok: T.Any) -> T.Any:  #819 (line in Coconut source)
        """A token as a chunk of the same type as the input."""  #819 (line in Coconut source)

        if _coconut.isinstance(inp, str):  #822 (line in Coconut source)
            return tok  #822 (line in Coconut source)
        if _coconut.isinstance(inp, bytes):  #823 (line in Coconut source)
            return tok if (isinstance)(tok, bytes) else bytes([tok,])  #823 (line in Coconut source)
        return (tok,)  #824 (line in Coconut source)


#: eof :: MonadParsec e s m => m ()
#: -- succeeds only at the end of the input
else:  #819 (line in Coconut source)
    @_coconut_tco  #819 (line in Coconut source)
    @_coconut_match_params('1 inp, tok', {"inp": 'T.Any', "tok": 'T.Any', "return": 'T.Any'})  #819 (line in Coconut source)
    def _token_like(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #819 (line in Coconut source)
        """A token as a chunk of the same type as the input."""  #819 (line in Coconut source)

        _coconut_match_check_11 = False  # type: _coconut.bool  #819 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #819 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #819 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #819 (line in Coconut source)
        if not _coconut_match_check_11:  #822 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #822 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("tok" in _coconut_match_kwargs)):  #822 (line in Coconut source)
                if (isinstance)(_coconut_match_args[0], str):  #822 (line in Coconut source)
                    _coconut_match_temp_114 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("tok")  #822 (line in Coconut source)
                    _coconut_match_set_name_tok = _coconut_match_temp_114  #822 (line in Coconut source)
                    if not _coconut_match_kwargs:  #822 (line in Coconut source)
                        _coconut_match_check_11 = True  #822 (line in Coconut source)
            if _coconut_match_check_11:  #822 (line in Coconut source)
                tok = _coconut_match_set_name_tok  #822 (line in Coconut source)

                return tok  #822 (line in Coconut source)

        if not _coconut_match_check_11:  #823 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #823 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("tok" in _coconut_match_kwargs)):  #823 (line in Coconut source)
                if (isinstance)(_coconut_match_args[0], bytes):  #823 (line in Coconut source)
                    _coconut_match_temp_115 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("tok")  #823 (line in Coconut source)
                    _coconut_match_set_name_tok = _coconut_match_temp_115  #823 (line in Coconut source)
                    if not _coconut_match_kwargs:  #823 (line in Coconut source)
                        _coconut_match_check_11 = True  #823 (line in Coconut source)
            if _coconut_match_check_11:  #823 (line in Coconut source)
                tok = _coconut_match_set_name_tok  #823 (line in Coconut source)

                if (isinstance)(tok, bytes):  #823 (line in Coconut source)
                    return tok  #823 (line in Coconut source)
                return _coconut_tail_call_of(bytes)([tok,])  #823 (line in Coconut source)

        if not _coconut_match_check_11:  #824 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #824 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("tok" in _coconut_match_kwargs)):  #824 (line in Coconut source)
                _coconut_match_temp_116 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("tok")  #824 (line in Coconut source)
                _coconut_match_set_name_tok = _coconut_match_temp_116  #824 (line in Coconut source)
                if not _coconut_match_kwargs:  #824 (line in Coconut source)
                    _coconut_match_check_11 = True  #824 (line in Coconut source)
            if _coconut_match_check_11:  #824 (line in Coconut source)
                tok = _coconut_match_set_name_tok  #824 (line in Coconut source)

                return (tok,)  #824 (line in Coconut source)





        if _coconut_match_check_11 is False:  #819 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _token_like', _coconut_match_args, _coconut_match_kwargs)  #819 (line in Coconut source)




eof: Parsec[Unit] = _Prim(lambda st, idx: (  #829 (line in Coconut source)
    _Ok((), idx, st, _no_hints, False) if idx >= len(st.inp)  #830 (line in Coconut source)
    else _failed(st, idx, Just(_item_at(st, idx)), _coconut.frozenset([EndOfInput()]))))  #831 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #829 (line in Coconut source)


_coconut_typevar_A_13 = _coconut.typing.TypeVar("_coconut_typevar_A_13", infer_variance=True)  #835 (line in Coconut source)

def token(test: _coconut.typing.Callable[[T.Any], Maybe[_coconut_typevar_A_13]], expected: _coconut.typing.Iterable[ErrorItem]) -> Parsec[_coconut_typevar_A_13]:  #835 (line in Coconut source)
    """
    token :: MonadParsec e s m => (Token s -> Maybe a) -> Set (ErrorItem (Token s)) -> m a
    -- accepts one token, if test returns a Just for it
    """  #839 (line in Coconut source)
    return _Prim(_coconut_partial(_token, test, frozenset(expected)))  #840 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(token)  #835 (line in Coconut source)


@_coconut_tco  #843 (line in Coconut source)
def _token(test: _coconut.typing.Callable[[T.Any], Maybe[T.Any]], expected: _Hints, st: _St, idx: int) -> _Reply:  #843 (line in Coconut source)
    _coconut_case_match_to_8 = test(st.inp[idx]) if idx < len(st.inp) else nothing  #844 (line in Coconut source)
    _coconut_case_match_check_8 = False  # type: _coconut.bool  #845 (line in Coconut source)
    if TYPE_CHECKING:  #845 (line in Coconut source)
        _coconut_case_match_to_8_orig = _coconut_case_match_to_8  #845 (line in Coconut source)
        _coconut_match_set_name_x = _coconut_sentinel  #845 (line in Coconut source)
        x = _coconut_sentinel  #845 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_8, Just):  #845 (line in Coconut source)
        _coconut_match_temp_117 = _coconut_match_fields(_coconut_case_match_to_8, Just, 'Just', 1)  # type: _coconut_matched_fields  #845 (line in Coconut source)
        if _coconut_match_temp_117 is not None:  #845 (line in Coconut source)
            _coconut_match_set_name_x = _coconut_match_temp_117[0]  #845 (line in Coconut source)
            _coconut_case_match_check_8 = True  #845 (line in Coconut source)
    if _coconut_case_match_check_8:  #845 (line in Coconut source)
        x = _coconut_match_set_name_x  #845 (line in Coconut source)
    if _coconut_case_match_check_8 is True:  #845 (line in Coconut source)
        return _Ok(x, idx + 1, st, _no_hints, True)  #845 (line in Coconut source)
    if _coconut_case_match_check_8 is False:  #846 (line in Coconut source)
        if TYPE_CHECKING:  #846 (line in Coconut source)
            _coconut_case_match_to_8 = _coconut_case_match_to_8_orig  #846 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_8, Nothing):  #846 (line in Coconut source)
            _coconut_match_temp_118 = _coconut_match_fields(_coconut_case_match_to_8, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #846 (line in Coconut source)
            if _coconut_match_temp_118 is not None:  #846 (line in Coconut source)
                _coconut_case_match_check_8 = True  #846 (line in Coconut source)
        if _coconut_case_match_check_8 is True:  #846 (line in Coconut source)
            return _coconut_tail_call_of(_failed)(st, idx, Just(_item_at(st, idx)), expected)  #846 (line in Coconut source)


    if _coconut_case_match_check_8 is False:  #844 (line in Coconut source)
        if TYPE_CHECKING:  #844 (line in Coconut source)
            _coconut_case_match_to_8 = _coconut_case_match_to_8_orig  #844 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_8, _coconut.unhandled_data_type(Just, 1)[0] or Just) or _coconut.isinstance(_coconut_case_match_to_8, _coconut.unhandled_data_type(Nothing, 0)[0] or Nothing):  #844 (line in Coconut source)
                _coconut.match_already_handled()  #844 (line in Coconut source)
            else:  #844 (line in Coconut source)
                _coconut.match_must_be_total(_coconut_case_match_to_8)  #844 (line in Coconut source)
                _coconut.match_unhandled(_coconut_case_match_to_8)  #844 (line in Coconut source)

    raise _coconut_MatchError('return match test(st.inp[idx]) if idx < len(st.inp) else nothing:', _coconut_case_match_to_8)  #844 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_token)  #843 (line in Coconut source)


def satisfy(pred: _coconut.typing.Callable[[T.Any], bool]) -> Parsec[T.Any]:  #849 (line in Coconut source)
    """
    satisfy :: MonadParsec e s m => (Token s -> Bool) -> m (Token s)
    """  #852 (line in Coconut source)
    return _Prim(lambda st, idx: (  #853 (line in Coconut source)
        _Ok(st.inp[idx], idx + 1, st, _no_hints, True)  #854 (line in Coconut source)
        if idx < len(st.inp) and pred(st.inp[idx])  #855 (line in Coconut source)
        else _failed(st, idx, Just(_item_at(st, idx)), _no_hints)))  #856 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(satisfy)  #849 (line in Coconut source)


def single(tok: T.Any) -> Parsec[T.Any]:  #860 (line in Coconut source)
    """
    single :: MonadParsec e s m => Token s -> m (Token s)
    -- exactly the token tok
    """  #864 (line in Coconut source)
    return _Prim(lambda st, idx: (  #865 (line in Coconut source)
        _Ok(tok, idx + 1, st, _no_hints, True)  #866 (line in Coconut source)
        if idx < len(st.inp) and st.inp[idx] == tok  #867 (line in Coconut source)
        else _failed(  #868 (line in Coconut source)
            st, idx, Just(_item_at(st, idx)), _coconut.frozenset([Tokens(_token_like(st.inp, tok))]))))  #869 (line in Coconut source)


#: anySingle :: MonadParsec e s m => m (Token s)
if not TYPE_CHECKING: _coconut_lazy_annotate_def(single)  #860 (line in Coconut source)


anySingle: Parsec[T.Any] = satisfy(const(True))  #875 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #875 (line in Coconut source)


@_coconut_tco  #878 (line in Coconut source)
def anySingleBut(tok: T.Any) -> Parsec[T.Any]:  #878 (line in Coconut source)
    """
    anySingleBut :: MonadParsec e s m => Token s -> m (Token s)
    """  #881 (line in Coconut source)
    return _coconut_tail_call_of(satisfy)(((lambda _: _ != tok) if TYPE_CHECKING else _coconut_implicit_lambda(lambda _=None: _ != tok)))  #882 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(anySingleBut)  #878 (line in Coconut source)


@_coconut_tco  #885 (line in Coconut source)
def oneOf(toks: T.Any) -> Parsec[T.Any]:  #885 (line in Coconut source)
    """
    oneOf :: (Foldable f, MonadParsec e s m) => f (Token s) -> m (Token s)
    """  #888 (line in Coconut source)
    return _coconut_tail_call_of(satisfy)(((lambda _: _ in toks) if TYPE_CHECKING else _coconut_implicit_lambda(lambda _=None: _ in toks)))  #889 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(oneOf)  #885 (line in Coconut source)


@_coconut_tco  #892 (line in Coconut source)
def noneOf(toks: T.Any) -> Parsec[T.Any]:  #892 (line in Coconut source)
    """
    noneOf :: (Foldable f, MonadParsec e s m) => f (Token s) -> m (Token s)
    """  #895 (line in Coconut source)
    return _coconut_tail_call_of(satisfy)(((lambda _: _ not in toks) if TYPE_CHECKING else _coconut_implicit_lambda(lambda _=None: _ not in toks)))  #896 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(noneOf)  #892 (line in Coconut source)


def tokens(same: _coconut.typing.Callable[[T.Any, T.Any], bool], toks: T.Any) -> Parsec[T.Any]:  #899 (line in Coconut source)
    """
    tokens :: MonadParsec e s m => (Tokens s -> Tokens s -> Bool) -> Tokens s -> m (Tokens s)
    -- as many tokens as toks has, if same(toks, those tokens); it gives the
    --  ones in the input, and never consumes input if it fails
    """  #904 (line in Coconut source)
    return _Prim(_coconut_partial(_tokens, same, toks))  #905 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(tokens)  #899 (line in Coconut source)


@_coconut_tco  #908 (line in Coconut source)
def _tokens(same: _coconut.typing.Callable[[T.Any, T.Any], bool], toks: T.Any, st: _St, idx: int) -> _Reply:  #908 (line in Coconut source)
    _coconut_where_end_0 = idx + len(toks)  #919 (line in Coconut source)
    _coconut_where_found_0 = st.inp[idx:_coconut_where_end_0]  #920 (line in Coconut source)


    if len(_coconut_where_found_0) == len(toks) and same(toks, _coconut_where_found_0):  #911 (line in Coconut source)
        return _Ok(_coconut_where_found_0, _coconut_where_end_0, st, _no_hints, _coconut_where_end_0 > idx)  #910 (line in Coconut source)
    return _coconut_tail_call_of(_failed)(  #912 (line in Coconut source)
            st,  #913 (line in Coconut source)
            idx,  #914 (line in Coconut source)
            Just(Tokens(_chunk(st.inp, idx, _coconut_where_end_0)) if len(_coconut_where_found_0) else EndOfInput()),  #915 (line in Coconut source)
            _coconut.frozenset([Tokens(_chunk(toks, 0, len(toks)))]))  #916 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_tokens)  #908 (line in Coconut source)


@_coconut_tco  #923 (line in Coconut source)
def chunk(toks: T.Any) -> Parsec[T.Any]:  #923 (line in Coconut source)
    """
    chunk :: MonadParsec e s m => Tokens s -> m (Tokens s)
    -- exactly the tokens toks
    """  #927 (line in Coconut source)
    return _coconut_tail_call_of(tokens)((_coconut.operator.eq), toks)  #928 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(chunk)  #923 (line in Coconut source)


def takeWhileP(name: Maybe[str], pred: _coconut.typing.Callable[[T.Any], bool]) -> Parsec[T.Any]:  #931 (line in Coconut source)
    """
    takeWhileP :: MonadParsec e s m => Maybe String -> (Token s -> Bool) -> m (Tokens s)
    -- as many tokens as satisfy pred, in one chunk (which is much faster
    --  than many(satisfy(pred))); name is what errors call one of them
    """  #936 (line in Coconut source)
    _coconut_where_hints_0 = _named(name)  #940 (line in Coconut source)


    return _Prim(lambda st, idx: ((lambda end: (  #937 (line in Coconut source)
        _Ok(st.inp[idx:end], end, st, _coconut_where_hints_0, end >  #938 (line in Coconut source)
        idx))))(_span(pred, st.inp, idx)))  #937 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(takeWhileP)  #931 (line in Coconut source)


def takeWhile1P(name: Maybe[str], pred: _coconut.typing.Callable[[T.Any], bool]) -> Parsec[T.Any]:  #943 (line in Coconut source)
    """
    takeWhile1P :: MonadParsec e s m => Maybe String -> (Token s -> Bool) -> m (Tokens s)
    -- like takeWhileP, but fails if there aren't any
    """  #947 (line in Coconut source)
    _coconut_where_hints_1 = _named(name)  #952 (line in Coconut source)


    return _Prim(lambda st, idx: ((lambda end: (  #948 (line in Coconut source)
        _Ok(st.inp[idx:end], end, st, _coconut_where_hints_1, True) if end > idx  #949 (line in Coconut source)
        else _failed(st, idx, Just(_item_at(st, idx)), _coconut_where_hints_1))))(  #950 (line in Coconut source)
        _span(pred, st.inp, idx)))  #948 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(takeWhile1P)  #943 (line in Coconut source)


_coconut_typevar_A_14 = _coconut.typing.TypeVar("_coconut_typevar_A_14", infer_variance=True)  #955 (line in Coconut source)

def scanned(name: Maybe[str], func: _coconut.typing.Callable[[T.Any, int], _coconut.typing.Optional[(_coconut.typing.Tuple[_coconut_typevar_A_14, int])]]) -> Parsec[_coconut_typevar_A_14]:  #955 (line in Coconut source)
    """
    scanned :: Maybe String -> (s -> Int -> Maybe (a, Int)) -> Parsec e s a
    -- (not from megaparsec) what a function finds at an index of the input,
    --  with the index after it, or None if there isn't anything. It's a quick
    --  way to parse a token, such as with a Python regular expression.
    """  #961 (line in Coconut source)
    _coconut_where_hints_2 = _named(name)  #973 (line in Coconut source)


    return _Prim(lambda st, idx: ((lambda found: (  #962 (line in Coconut source)
        _Ok(  #963 (line in Coconut source)
            found[0],  #964 (line in Coconut source)
            found[1],  #965 (line in Coconut source)
            st,  #966 (line in Coconut source)
            _coconut_where_hints_2 if found[1] == idx else _no_hints,  #967 (line in Coconut source)
            found[1] > idx)  #968 (line in Coconut source)
        if found is not None  #970 (line in Coconut source)
        else _failed(st, idx, Just(_item_at(st, idx)), _coconut_where_hints_2))))(  #971 (line in Coconut source)
        func(st.inp, idx)))  #962 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(scanned)  #955 (line in Coconut source)


def takeP(name: Maybe[str], n: int) -> Parsec[T.Any]:  #976 (line in Coconut source)
    """
    takeP :: MonadParsec e s m => Maybe String -> Int -> m (Tokens s)
    -- exactly n tokens, whatever they are
    """  #980 (line in Coconut source)
    _coconut_where_size_0 = max(n, 0)  #991 (line in Coconut source)


    return _Prim(lambda st, idx: (  #981 (line in Coconut source)
        _Ok(st.inp[idx:idx + _coconut_where_size_0], idx + _coconut_where_size_0, st, _no_hints, _coconut_where_size_0 > 0)  #982 (line in Coconut source)
        if idx + _coconut_where_size_0 <= len(st.inp)  #983 (line in Coconut source)
        else _Failed(  #984 (line in Coconut source)
            TrivialError(len(st.inp) + st.shift, Just(EndOfInput()), _named(name)),  #985 (line in Coconut source)
            idx,  #986 (line in Coconut source)
            st,  #987 (line in Coconut source)
            False)))  #988 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(takeP)  #976 (line in Coconut source)


if TYPE_CHECKING:  #994 (line in Coconut source)
    def _named(name: Maybe[str]) -> _Hints:  #994 (line in Coconut source)

        _coconut_case_fields_2 = _coconut_match_fields(None, Just, 'Just', 1)  # type: _coconut_matched_fields  #996 (line in Coconut source)
        if _coconut.isinstance(name, Just):  #996 (line in Coconut source)
            _coconut_case_name_0 = _coconut.fields_of(Just)(name)[0]  #996 (line in Coconut source)
            if _coconut_case_name_0:  #996 (line in Coconut source)
                return _coconut.frozenset([Label(_coconut_case_name_0)])  #996 (line in Coconut source)
        return _no_hints  #997 (line in Coconut source)


#: takeRest :: MonadParsec e s m => m (Tokens s)
#: -- the rest of the input
else:  #994 (line in Coconut source)
    @_coconut_match_params('1 name', {"name": 'Maybe[str]', "return": '_Hints'})  #994 (line in Coconut source)
    def _named(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #994 (line in Coconut source)

        _coconut_match_check_12 = False  # type: _coconut.bool  #994 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #994 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #994 (line in Coconut source)
        if not _coconut_match_check_12:  #996 (line in Coconut source)
            if _coconut_match_args_len == 1:  #996 (line in Coconut source)
                _coconut_match_temp_119 = _coconut_match_args[0]  #996 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_119, Just):  #996 (line in Coconut source)
                    _coconut_match_temp_120 = _coconut_match_fields(_coconut_match_temp_119, Just, 'Just', 1)  # type: _coconut_matched_fields  #996 (line in Coconut source)
                    if _coconut_match_temp_120 is not None:  #996 (line in Coconut source)
                        _coconut_match_set_name_name = _coconut_match_temp_120[0]  #996 (line in Coconut source)
                        if not _coconut_match_kwargs:  #996 (line in Coconut source)
                            _coconut_match_check_12 = True  #996 (line in Coconut source)
            if _coconut_match_check_12:  #996 (line in Coconut source)
                name = _coconut_match_set_name_name  #996 (line in Coconut source)
                if name:  #996 (line in Coconut source)

                    return _coconut.frozenset([Label(name)])  #996 (line in Coconut source)
                else:  #996 (line in Coconut source)
                    _coconut_match_check_12 = False  #996 (line in Coconut source)

        if not _coconut_match_check_12:  #997 (line in Coconut source)
            if _coconut_match_args_len == 1:  #997 (line in Coconut source)
                if not _coconut_match_kwargs:  #997 (line in Coconut source)
                    _coconut_match_check_12 = True  #997 (line in Coconut source)
            if _coconut_match_check_12:  #997 (line in Coconut source)

                return _no_hints  #997 (line in Coconut source)





        if _coconut_match_check_12 is False:  #994 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _named', _coconut_match_args, _coconut_match_kwargs)  #994 (line in Coconut source)




takeRest: Parsec[T.Any] = takeWhileP(nothing, const(True))  #1002 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #1002 (line in Coconut source)

#: atEnd :: MonadParsec e s m => m Bool
atEnd: Parsec[bool] = _Prim(  #1005 (line in Coconut source)
    lambda st, idx: _Ok(idx >= len(st.inp), idx, st, _no_hints, False))  #1006 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #1005 (line in Coconut source)


# The parser's state:


@_coconut_tco  #1013 (line in Coconut source)
def _state(st: _St, idx: int) -> State:  #1013 (line in Coconut source)
    return _coconut_tail_call_of(State)(st.inp[idx:], idx + st.shift, _pos_state(st.source), st.errors)  #1014 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_state)  #1013 (line in Coconut source)


def _from_state(state: State) -> _St:  #1017 (line in Coconut source)
    return _St(  #1018 (line in Coconut source)
        state.stateInput,  #1019 (line in Coconut source)
        state.stateOffset,  #1020 (line in Coconut source)
        _source(state.statePosState),  #1021 (line in Coconut source)
        list(state.stateParseErrors))  #1022 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_from_state)  #1017 (line in Coconut source)


_coconut_typevar_A_15 = _coconut.typing.TypeVar("_coconut_typevar_A_15", infer_variance=True)  #1026 (line in Coconut source)

def _query(func: _coconut.typing.Callable[[_St, int], _coconut_typevar_A_15]) -> Parsec[_coconut_typevar_A_15]:  #1026 (line in Coconut source)
    return _Prim(lambda st, idx: _Ok(func(st, idx), idx, st, _no_hints, False))  #1027 (line in Coconut source)


#: getParserState :: MonadParsec e s m => m (State s e)
if not TYPE_CHECKING: _coconut_lazy_annotate_def(_query)  #1026 (line in Coconut source)


getParserState: Parsec[State] = _query(_state)  #1031 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #1031 (line in Coconut source)

#: getInput :: MonadParsec e s m => m s
#: -- the rest of the input
getInput: Parsec[T.Any] = _query(lambda st, idx: st.inp[idx:])  #1035 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #1035 (line in Coconut source)

#: getOffset :: MonadParsec e s m => m Int
#: -- how many tokens have been parsed (much faster than getSourcePos)
getOffset: Parsec[int] = _query(lambda st, idx: idx + st.shift)  #1039 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #1039 (line in Coconut source)

_errors: Parsec[T.List[ParseError]] = _query(lambda st, _: st.errors)  #1041 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #1041 (line in Coconut source)


def _set_errors(errors: T.List[ParseError]) -> Parsec[Unit]:  #1044 (line in Coconut source)
    return _Prim(lambda st, idx: _Ok((), idx, st._replace(errors=errors), _no_hints, False))  #1045 (line in Coconut source)


#: getSourcePos :: MonadParsec e s m => m SourcePos
#: -- the current line and column (which takes time to find)
if not TYPE_CHECKING: _coconut_lazy_annotate_def(_set_errors)  #1044 (line in Coconut source)


getSourcePos: Parsec[SourcePos] = _Prim(lambda st, idx:  #1050 (line in Coconut source)
    ((lambda source: _Ok(source.pos, idx, st._replace(source=source), _no_hints, False)))(  #1051 (line in Coconut source)
    _move_to(idx + st.shift, st.source)))  #1050 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #1050 (line in Coconut source)


def updateParserState(func: _coconut.typing.Callable[[State], State]) -> Parsec[Unit]:  #1055 (line in Coconut source)
    """
    updateParserState :: MonadParsec e s m => (State s e -> State s e) -> m ()
    """  #1058 (line in Coconut source)
    return _Prim(lambda st, idx: _Ok((), 0, _from_state(func(_state(st, idx))), _no_hints, False))  #1059 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(updateParserState)  #1055 (line in Coconut source)


@_coconut_tco  #1062 (line in Coconut source)
def setParserState(state: State) -> Parsec[Unit]:  #1062 (line in Coconut source)
    """
    setParserState :: MonadParsec e s m => State s e -> m ()
    """  #1065 (line in Coconut source)
    return _coconut_tail_call_of(updateParserState)(const(state))  #1066 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(setParserState)  #1062 (line in Coconut source)


def setInput(inp: T.Any) -> Parsec[Unit]:  #1069 (line in Coconut source)
    """
    setInput :: MonadParsec e s m => s -> m ()
    -- goes on with inp in place of the rest of the input
    """  #1073 (line in Coconut source)
    return _Prim(  #1074 (line in Coconut source)
        lambda st, idx: _Ok(  #1075 (line in Coconut source)
            (), 0, st._replace(inp=inp, shift=idx + st.shift), _no_hints, False))  #1076 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(setInput)  #1069 (line in Coconut source)


def setOffset(offset: int) -> Parsec[Unit]:  #1081 (line in Coconut source)
    """
    setOffset :: MonadParsec e s m => Int -> m ()
    """  #1084 (line in Coconut source)
    return _Prim(lambda st, idx: _Ok((), idx, st._replace(shift=offset - idx), _no_hints, False))  #1085 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(setOffset)  #1081 (line in Coconut source)


if TYPE_CHECKING:  #1088 (line in Coconut source)
    _coconut_typevar_A_16 = _coconut.typing.TypeVar("_coconut_typevar_A_16", infer_variance=True)  #1088 (line in Coconut source)
    @_coconut.typing.overload  #1088 (line in Coconut source)
    @_coconut_tco  #1088 (line in Coconut source)
    def match_(p: Parsec[_coconut_typevar_A_16]) -> Parsec[(_coconut.typing.Tuple[T.Any, _coconut_typevar_A_16])]:  #1088 (line in Coconut source)
        """
    match :: MonadParsec e s m => m a -> m (Tokens s, a)
    -- p's result, along with the part of the input that it parsed
    """  #1088 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #1088 (line in Coconut source)
    @_coconut.typing.overload  #1088 (line in Coconut source)
    @_coconut_tco  #1088 (line in Coconut source)
    def match_(p: T.Any) -> T.Any:  #1088 (line in Coconut source)
        """
    match :: MonadParsec e s m => m a -> m (Tokens s, a)
    -- p's result, along with the part of the input that it parsed
    """  #1088 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #1088 (line in Coconut source)
    @_coconut_tco  #1088 (line in Coconut source)
    def match_(*_coconut_args: _coconut.typing.Any, **_coconut_kwargs: _coconut.typing.Any):  #1088 (line in Coconut source)
        """
    match :: MonadParsec e s m => m a -> m (Tokens s, a)
    -- p's result, along with the part of the input that it parsed
    """  #1088 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #1088 (line in Coconut source)
else:  #1088 (line in Coconut source)
    @_coconut_tco  #1088 (line in Coconut source)
    @_coconut_match_params('0 p')  #1088 (line in Coconut source)
    def match_(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #1088 (line in Coconut source)
        """
    match :: MonadParsec e s m => m a -> m (Tokens s, a)
    -- p's result, along with the part of the input that it parsed
    """  #1088 (line in Coconut source)

        _coconut_match_check_13 = False  # type: _coconut.bool  #1088 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #1088 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #1088 (line in Coconut source)
        if not _coconut_match_check_13:  #1095 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("p" in _coconut_match_kwargs)):  #1095 (line in Coconut source)
                _coconut_match_temp_121 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("p")  #1095 (line in Coconut source)
                _coconut_match_set_name_p = _coconut_match_temp_121  #1095 (line in Coconut source)
                if not _coconut_match_kwargs:  #1095 (line in Coconut source)
                    _coconut_match_check_13 = True  #1095 (line in Coconut source)
            if _coconut_match_check_13:  #1095 (line in Coconut source)
                p = _coconut_match_set_name_p  #1095 (line in Coconut source)

                if TYPE_CHECKING:  #1095 (line in Coconut source)
                    _coconut_lambda_0 = (lambda _coconut_lambda_arg_0: ([(((bind)(p, (lambda x: getOffset.__fmap__(lambda end: (inp[start:start + end - offset], x)))))) for  #1100 (line in Coconut source)
                        [inp, start, offset] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #1099 (line in Coconut source)
                else:  #1095 (line in Coconut source)
                    @_coconut_tco  #1095 (line in Coconut source)
                    @_coconut_match_params('1 _coconut_match_arg_0')  #1095 (line in Coconut source)
                    def _coconut_lambda_0(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #1095 (line in Coconut source)
                        if TYPE_CHECKING:  #1095 (line in Coconut source)
                            _coconut_match_set_name_inp = _coconut_sentinel  #1095 (line in Coconut source)
                            _coconut_match_set_name_start = _coconut_sentinel  #1095 (line in Coconut source)
                            _coconut_match_set_name_offset = _coconut_sentinel  #1095 (line in Coconut source)
                            inp = _coconut_sentinel  #1095 (line in Coconut source)
                            start = _coconut_sentinel  #1095 (line in Coconut source)
                            offset = _coconut_sentinel  #1095 (line in Coconut source)
                        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #1095 (line in Coconut source)

                        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #1095 (line in Coconut source)
                        if not (_coconut_match_args_len == 1):  #1095 (line in Coconut source)
                            raise _coconut_FunctionMatchError('def ((inp, start, offset))', _coconut_match_args, _coconut_match_kwargs)  #1095 (line in Coconut source)
                        _coconut_match_temp_122 = _coconut_match_args[0]  #1095 (line in Coconut source)
                        if not (((_coconut.isinstance(_coconut_match_temp_122, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_122, _coconut.list) or _coconut.isinstance(_coconut_match_temp_122, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_122) == 3)):  #1095 (line in Coconut source)
                            raise _coconut_FunctionMatchError('def ((inp, start, offset))', _coconut_match_args, _coconut_match_kwargs)  #1095 (line in Coconut source)
                        _coconut_match_set_name_inp = _coconut_match_temp_122[0]  #1095 (line in Coconut source)
                        _coconut_match_set_name_start = _coconut_match_temp_122[1]  #1095 (line in Coconut source)
                        _coconut_match_set_name_offset = _coconut_match_temp_122[2]  #1095 (line in Coconut source)
                        if _coconut_match_kwargs:  #1095 (line in Coconut source)
                            raise _coconut_FunctionMatchError('def ((inp, start, offset))', _coconut_match_args, _coconut_match_kwargs)  #1095 (line in Coconut source)
                        inp = _coconut_match_set_name_inp  #1095 (line in Coconut source)
                        start = _coconut_match_set_name_start  #1095 (line in Coconut source)
                        offset = _coconut_match_set_name_offset  #1095 (line in Coconut source)
                        if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_122, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_122, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_122, _coconut.str_like_types)):  #1095 (line in Coconut source)
                            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def ((inp, start, offset))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #1095 (line in Coconut source)
                        return _coconut_tail_call_of((bind))(p, (lambda x: getOffset.__fmap__(lambda end: (inp[start:start + end - offset], x))))  #1100 (line in Coconut source)

                return _coconut_tail_call_of(_query(  #1097 (line in Coconut source)
                    lambda st, idx: (st.inp, idx, idx + st.shift)  #1098 (line in Coconut source)
                    ).__bind__)(  #1099 (line in Coconut source)
                    ((lambda _coconut_lambda_arg_0: ([(((bind)(p, (lambda x: getOffset.__fmap__(lambda end: (inp[start:start + end - offset], x)))))) for  #1100 (line in Coconut source)
                    [inp, start, offset] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_0))  #1099 (line in Coconut source)


        # Control.Monad.Combinators, with the types that they have for Parsec (and any for a transformer over it):



        if _coconut_match_check_13 is False:  #1088 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def match_[A]', _coconut_match_args, _coconut_match_kwargs)  #1088 (line in Coconut source)




if TYPE_CHECKING:  #1107 (line in Coconut source)
    _coconut_typevar_A_17 = _coconut.typing.TypeVar("_coconut_typevar_A_17", infer_variance=True)  #1107 (line in Coconut source)
    @_coconut.typing.overload  #1107 (line in Coconut source)
    @_coconut_tco  #1107 (line in Coconut source)
    def many(p: Parsec[_coconut_typevar_A_17]) -> Parsec[T.List[_coconut_typevar_A_17]]:  #1107 (line in Coconut source)
        """
    many :: Parsec e s a -> Parsec e s [a]
    -- p zero or more times (p must consume input when it succeeds)
    """  #1107 (line in Coconut source)

        _coconut_where_q_0 = _parser(p)  #1115 (line in Coconut source)


        return _Many(_coconut_where_q_0) if (isinstance)(_coconut_where_q_0, Liftable) else _A.many(_coconut_where_q_0)  # type: ignore  #1114 (line in Coconut source)

    @_coconut.typing.overload  #1107 (line in Coconut source)
    @_coconut_tco  #1107 (line in Coconut source)
    def many(p: T.Any) -> T.Any:  #1107 (line in Coconut source)
        """
    many :: Parsec e s a -> Parsec e s [a]
    -- p zero or more times (p must consume input when it succeeds)
    """  #1107 (line in Coconut source)

        _coconut_where_q_0 = _parser(p)  #1115 (line in Coconut source)


        return _Many(_coconut_where_q_0) if (isinstance)(_coconut_where_q_0, Liftable) else _A.many(_coconut_where_q_0)  # type: ignore  #1114 (line in Coconut source)

    @_coconut_tco  #1107 (line in Coconut source)
    def many(*_coconut_args: _coconut.typing.Any, **_coconut_kwargs: _coconut.typing.Any):  #1107 (line in Coconut source)
        """
    many :: Parsec e s a -> Parsec e s [a]
    -- p zero or more times (p must consume input when it succeeds)
    """  #1107 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #1107 (line in Coconut source)
else:  #1107 (line in Coconut source)
    @_coconut_tco  #1107 (line in Coconut source)
    @_coconut_match_params('0 p')  #1107 (line in Coconut source)
    def many(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #1107 (line in Coconut source)
        """
    many :: Parsec e s a -> Parsec e s [a]
    -- p zero or more times (p must consume input when it succeeds)
    """  #1107 (line in Coconut source)

        _coconut_match_check_14 = False  # type: _coconut.bool  #1107 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #1107 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #1107 (line in Coconut source)
        if not _coconut_match_check_14:  # type: ignore  #1114 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("p" in _coconut_match_kwargs)):  # type: ignore  #1114 (line in Coconut source)
                _coconut_match_temp_123 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("p")  # type: ignore  #1114 (line in Coconut source)
                _coconut_match_set_name_p = _coconut_match_temp_123  # type: ignore  #1114 (line in Coconut source)
                if not _coconut_match_kwargs:  # type: ignore  #1114 (line in Coconut source)
                    _coconut_match_check_14 = True  # type: ignore  #1114 (line in Coconut source)
            if _coconut_match_check_14:  # type: ignore  #1114 (line in Coconut source)
                p = _coconut_match_set_name_p  # type: ignore  #1114 (line in Coconut source)

                _coconut_where_q_0 = _parser(p)  #1115 (line in Coconut source)


                if (isinstance)(_coconut_where_q_0, Liftable):  # type: ignore  #1114 (line in Coconut source)
                    return _Many(_coconut_where_q_0)  # type: ignore  #1114 (line in Coconut source)
                return _coconut_tail_call_of(_A.many)(_coconut_where_q_0)  # type: ignore  #1114 (line in Coconut source)


        if _coconut_match_check_14 is False:  #1107 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def many[A]', _coconut_match_args, _coconut_match_kwargs)  #1107 (line in Coconut source)




if TYPE_CHECKING:  #1118 (line in Coconut source)
    _coconut_typevar_A_18 = _coconut.typing.TypeVar("_coconut_typevar_A_18", infer_variance=True)  #1118 (line in Coconut source)
    @_coconut.typing.overload  #1118 (line in Coconut source)
    @_coconut_tco  #1118 (line in Coconut source)
    def some(p: Parsec[_coconut_typevar_A_18]) -> Parsec[T.List[_coconut_typevar_A_18]]:  #1118 (line in Coconut source)
        """
    some :: Parsec e s a -> Parsec e s [a]
    -- p one or more times
    """  #1118 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #1118 (line in Coconut source)
    @_coconut.typing.overload  #1118 (line in Coconut source)
    @_coconut_tco  #1118 (line in Coconut source)
    def some(p: T.Any) -> T.Any:  #1118 (line in Coconut source)
        """
    some :: Parsec e s a -> Parsec e s [a]
    -- p one or more times
    """  #1118 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #1118 (line in Coconut source)
    @_coconut_tco  #1118 (line in Coconut source)
    def some(*_coconut_args: _coconut.typing.Any, **_coconut_kwargs: _coconut.typing.Any):  #1118 (line in Coconut source)
        """
    some :: Parsec e s a -> Parsec e s [a]
    -- p one or more times
    """  #1118 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #1118 (line in Coconut source)
else:  #1118 (line in Coconut source)
    @_coconut_tco  #1118 (line in Coconut source)
    @_coconut_match_params('0 p')  #1118 (line in Coconut source)
    def some(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #1118 (line in Coconut source)
        """
    some :: Parsec e s a -> Parsec e s [a]
    -- p one or more times
    """  #1118 (line in Coconut source)

        _coconut_match_check_15 = False  # type: _coconut.bool  #1118 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #1118 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #1118 (line in Coconut source)
        if not _coconut_match_check_15:  #1125 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("p" in _coconut_match_kwargs)):  #1125 (line in Coconut source)
                _coconut_match_temp_124 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("p")  #1125 (line in Coconut source)
                _coconut_match_set_name_p = _coconut_match_temp_124  #1125 (line in Coconut source)
                if not _coconut_match_kwargs:  #1125 (line in Coconut source)
                    _coconut_match_check_15 = True  #1125 (line in Coconut source)
            if _coconut_match_check_15:  #1125 (line in Coconut source)
                p = _coconut_match_set_name_p  #1125 (line in Coconut source)

                _coconut_where_q_1 = _parser(p)  #1130 (line in Coconut source)


                if (isinstance)(_coconut_where_q_1, Liftable):  #1127 (line in Coconut source)
                    return _Bind(_coconut_where_q_1, lambda x: many(_coconut_where_q_1).__fmap__(lambda xs: [x,] + xs), (_coconut_where_q_1,))  #1126 (line in Coconut source)
                return _coconut_tail_call_of(_A.some)(_coconut_where_q_1)  #1128 (line in Coconut source)


        if _coconut_match_check_15 is False:  #1118 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def some[A]', _coconut_match_args, _coconut_match_kwargs)  #1118 (line in Coconut source)




if TYPE_CHECKING:  #1133 (line in Coconut source)
    _coconut_typevar_A_19 = _coconut.typing.TypeVar("_coconut_typevar_A_19", infer_variance=True)  #1133 (line in Coconut source)
    @_coconut.typing.overload  #1133 (line in Coconut source)
    @_coconut_tco  #1133 (line in Coconut source)
    def optional(p: Parsec[_coconut_typevar_A_19]) -> Parsec[Maybe[_coconut_typevar_A_19]]:  #1133 (line in Coconut source)
        """
    optional :: Parsec e s a -> Parsec e s (Maybe a)
    """  #1133 (line in Coconut source)

        return _made_of((p,), _C.optional(_parser(p)))  #1139 (line in Coconut source)


    @_coconut.typing.overload  #1133 (line in Coconut source)
    @_coconut_tco  #1133 (line in Coconut source)
    def optional(p: T.Any) -> T.Any:  #1133 (line in Coconut source)
        """
    optional :: Parsec e s a -> Parsec e s (Maybe a)
    """  #1133 (line in Coconut source)

        return _made_of((p,), _C.optional(_parser(p)))  #1139 (line in Coconut source)


    @_coconut_tco  #1133 (line in Coconut source)
    def optional(*_coconut_args: _coconut.typing.Any, **_coconut_kwargs: _coconut.typing.Any):  #1133 (line in Coconut source)
        """
    optional :: Parsec e s a -> Parsec e s (Maybe a)
    """  #1133 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #1133 (line in Coconut source)
else:  #1133 (line in Coconut source)
    @_coconut_tco  #1133 (line in Coconut source)
    @_coconut_match_params('0 p')  #1133 (line in Coconut source)
    def optional(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #1133 (line in Coconut source)
        """
    optional :: Parsec e s a -> Parsec e s (Maybe a)
    """  #1133 (line in Coconut source)

        _coconut_match_check_16 = False  # type: _coconut.bool  #1133 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #1133 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #1133 (line in Coconut source)
        if not _coconut_match_check_16:  #1139 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("p" in _coconut_match_kwargs)):  #1139 (line in Coconut source)
                _coconut_match_temp_125 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("p")  #1139 (line in Coconut source)
                _coconut_match_set_name_p = _coconut_match_temp_125  #1139 (line in Coconut source)
                if not _coconut_match_kwargs:  #1139 (line in Coconut source)
                    _coconut_match_check_16 = True  #1139 (line in Coconut source)
            if _coconut_match_check_16:  #1139 (line in Coconut source)
                p = _coconut_match_set_name_p  #1139 (line in Coconut source)

                return _coconut_tail_call_of(_made_of)((p,), _C.optional(_parser(p)))  #1139 (line in Coconut source)



        if _coconut_match_check_16 is False:  #1133 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def \\optional[A]', _coconut_match_args, _coconut_match_kwargs)  #1133 (line in Coconut source)




if TYPE_CHECKING:  #1142 (line in Coconut source)
    _coconut_typevar_A_20 = _coconut.typing.TypeVar("_coconut_typevar_A_20", infer_variance=True)  #1142 (line in Coconut source)
    _coconut_typevar_B_4 = _coconut.typing.TypeVar("_coconut_typevar_B_4", infer_variance=True)  #1142 (line in Coconut source)
    @_coconut.typing.overload  #1142 (line in Coconut source)
    @_coconut_tco  #1142 (line in Coconut source)
    def option(x: _coconut_typevar_A_20, p: Parsec[_coconut_typevar_B_4]) -> Parsec[_coconut.typing.Union[_coconut_typevar_A_20, _coconut_typevar_B_4]]:  #1142 (line in Coconut source)
        """
    option :: a -> Parsec e s a -> Parsec e s a
    -- p, or x if it fails without consuming input
    """  #1142 (line in Coconut source)

        return _C.option(x, _parser(p))  #1149 (line in Coconut source)


    @_coconut.typing.overload  #1142 (line in Coconut source)
    @_coconut_tco  #1142 (line in Coconut source)
    def option(x: _coconut_typevar_A_20, p: T.Any) -> T.Any:  #1142 (line in Coconut source)
        """
    option :: a -> Parsec e s a -> Parsec e s a
    -- p, or x if it fails without consuming input
    """  #1142 (line in Coconut source)

        return _C.option(x, _parser(p))  #1149 (line in Coconut source)


    @_coconut_tco  #1142 (line in Coconut source)
    def option(*_coconut_args: _coconut.typing.Any, **_coconut_kwargs: _coconut.typing.Any):  #1142 (line in Coconut source)
        """
    option :: a -> Parsec e s a -> Parsec e s a
    -- p, or x if it fails without consuming input
    """  #1142 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #1142 (line in Coconut source)
else:  #1142 (line in Coconut source)
    @_coconut_tco  #1142 (line in Coconut source)
    @_coconut_match_params('0 x, p')  #1142 (line in Coconut source)
    def option(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #1142 (line in Coconut source)
        """
    option :: a -> Parsec e s a -> Parsec e s a
    -- p, or x if it fails without consuming input
    """  #1142 (line in Coconut source)

        _coconut_match_check_17 = False  # type: _coconut.bool  #1142 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #1142 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #1142 (line in Coconut source)
        if not _coconut_match_check_17:  #1149 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("p" in _coconut_match_kwargs)):  #1149 (line in Coconut source)
                _coconut_match_temp_126 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #1149 (line in Coconut source)
                _coconut_match_temp_127 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("p")  #1149 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_126  #1149 (line in Coconut source)
                _coconut_match_set_name_p = _coconut_match_temp_127  #1149 (line in Coconut source)
                if not _coconut_match_kwargs:  #1149 (line in Coconut source)
                    _coconut_match_check_17 = True  #1149 (line in Coconut source)
            if _coconut_match_check_17:  #1149 (line in Coconut source)
                x = _coconut_match_set_name_x  #1149 (line in Coconut source)
                p = _coconut_match_set_name_p  #1149 (line in Coconut source)

                return _coconut_tail_call_of(_C.option)(x, _parser(p))  #1149 (line in Coconut source)



        if _coconut_match_check_17 is False:  #1142 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def option[A, B]', _coconut_match_args, _coconut_match_kwargs)  #1142 (line in Coconut source)




if TYPE_CHECKING:  #1152 (line in Coconut source)
    _coconut_typevar_A_21 = _coconut.typing.TypeVar("_coconut_typevar_A_21", infer_variance=True)  #1152 (line in Coconut source)
    @_coconut.typing.overload  #1152 (line in Coconut source)
    @_coconut_tco  #1152 (line in Coconut source)
    def choice(ps: _coconut.typing.Iterable[Parsec[_coconut_typevar_A_21]]) -> Parsec[_coconut_typevar_A_21]:  #1152 (line in Coconut source)
        """
    choice :: Foldable f => f (Parsec e s a) -> Parsec e s a
    """  #1152 (line in Coconut source)

        return _parser(_C.choice(ps))  #1158 (line in Coconut source)


    @_coconut.typing.overload  #1152 (line in Coconut source)
    @_coconut_tco  #1152 (line in Coconut source)
    def choice(ps: T.Any) -> T.Any:  #1152 (line in Coconut source)
        """
    choice :: Foldable f => f (Parsec e s a) -> Parsec e s a
    """  #1152 (line in Coconut source)

        return _parser(_C.choice(ps))  #1158 (line in Coconut source)


    @_coconut_tco  #1152 (line in Coconut source)
    def choice(*_coconut_args: _coconut.typing.Any, **_coconut_kwargs: _coconut.typing.Any):  #1152 (line in Coconut source)
        """
    choice :: Foldable f => f (Parsec e s a) -> Parsec e s a
    """  #1152 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #1152 (line in Coconut source)
else:  #1152 (line in Coconut source)
    @_coconut_tco  #1152 (line in Coconut source)
    @_coconut_match_params('0 ps')  #1152 (line in Coconut source)
    def choice(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #1152 (line in Coconut source)
        """
    choice :: Foldable f => f (Parsec e s a) -> Parsec e s a
    """  #1152 (line in Coconut source)

        _coconut_match_check_18 = False  # type: _coconut.bool  #1152 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #1152 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #1152 (line in Coconut source)
        if not _coconut_match_check_18:  #1158 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("ps" in _coconut_match_kwargs)):  #1158 (line in Coconut source)
                _coconut_match_temp_128 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("ps")  #1158 (line in Coconut source)
                _coconut_match_set_name_ps = _coconut_match_temp_128  #1158 (line in Coconut source)
                if not _coconut_match_kwargs:  #1158 (line in Coconut source)
                    _coconut_match_check_18 = True  #1158 (line in Coconut source)
            if _coconut_match_check_18:  #1158 (line in Coconut source)
                ps = _coconut_match_set_name_ps  #1158 (line in Coconut source)

                return _coconut_tail_call_of(_parser)(_C.choice(ps))  #1158 (line in Coconut source)



        if _coconut_match_check_18 is False:  #1152 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def choice[A]', _coconut_match_args, _coconut_match_kwargs)  #1152 (line in Coconut source)




if TYPE_CHECKING:  #1161 (line in Coconut source)
    _coconut_typevar_A_22 = _coconut.typing.TypeVar("_coconut_typevar_A_22", infer_variance=True)  #1161 (line in Coconut source)
    @_coconut.typing.overload  #1161 (line in Coconut source)
    @_coconut_tco  #1161 (line in Coconut source)
    def between(open: Parsec[T.Any], close: Parsec[T.Any], p: Parsec[_coconut_typevar_A_22]) -> Parsec[_coconut_typevar_A_22]:  #1161 (line in Coconut source)
        """
    between :: Parsec e s open -> Parsec e s close -> Parsec e s a -> Parsec e s a
    """  #1161 (line in Coconut source)

        return _C.between(_parser(open), _parser(close), _parser(p))  #1167 (line in Coconut source)


    @_coconut.typing.overload  #1161 (line in Coconut source)
    @_coconut_tco  #1161 (line in Coconut source)
    def between(open: T.Any, close: T.Any, p: T.Any) -> T.Any:  #1161 (line in Coconut source)
        """
    between :: Parsec e s open -> Parsec e s close -> Parsec e s a -> Parsec e s a
    """  #1161 (line in Coconut source)

        return _C.between(_parser(open), _parser(close), _parser(p))  #1167 (line in Coconut source)


    @_coconut_tco  #1161 (line in Coconut source)
    def between(*_coconut_args: _coconut.typing.Any, **_coconut_kwargs: _coconut.typing.Any):  #1161 (line in Coconut source)
        """
    between :: Parsec e s open -> Parsec e s close -> Parsec e s a -> Parsec e s a
    """  #1161 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #1161 (line in Coconut source)
else:  #1161 (line in Coconut source)
    @_coconut_tco  #1161 (line in Coconut source)
    @_coconut_match_params('0 open, close, p')  #1161 (line in Coconut source)
    def between(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #1161 (line in Coconut source)
        """
    between :: Parsec e s open -> Parsec e s close -> Parsec e s a -> Parsec e s a
    """  #1161 (line in Coconut source)

        _coconut_match_check_19 = False  # type: _coconut.bool  #1161 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #1161 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #1161 (line in Coconut source)
        if not _coconut_match_check_19:  #1167 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("open" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("close" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("p" in _coconut_match_kwargs)):  #1167 (line in Coconut source)
                _coconut_match_temp_129 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("open")  #1167 (line in Coconut source)
                _coconut_match_temp_130 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("close")  #1167 (line in Coconut source)
                _coconut_match_temp_131 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("p")  #1167 (line in Coconut source)
                _coconut_match_set_name_open = _coconut_match_temp_129  #1167 (line in Coconut source)
                _coconut_match_set_name_close = _coconut_match_temp_130  #1167 (line in Coconut source)
                _coconut_match_set_name_p = _coconut_match_temp_131  #1167 (line in Coconut source)
                if not _coconut_match_kwargs:  #1167 (line in Coconut source)
                    _coconut_match_check_19 = True  #1167 (line in Coconut source)
            if _coconut_match_check_19:  #1167 (line in Coconut source)
                open = _coconut_match_set_name_open  #1167 (line in Coconut source)
                close = _coconut_match_set_name_close  #1167 (line in Coconut source)
                p = _coconut_match_set_name_p  #1167 (line in Coconut source)

                return _coconut_tail_call_of(_C.between)(_parser(open), _parser(close), _parser(p))  #1167 (line in Coconut source)



        if _coconut_match_check_19 is False:  #1161 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def between[A]', _coconut_match_args, _coconut_match_kwargs)  #1161 (line in Coconut source)




if TYPE_CHECKING:  #1170 (line in Coconut source)
    _coconut_typevar_A_23 = _coconut.typing.TypeVar("_coconut_typevar_A_23", infer_variance=True)  #1170 (line in Coconut source)
    _coconut_typevar_B_5 = _coconut.typing.TypeVar("_coconut_typevar_B_5", infer_variance=True)  #1170 (line in Coconut source)
    @_coconut.typing.overload  #1170 (line in Coconut source)
    @_coconut_tco  #1170 (line in Coconut source)
    def eitherP(p: Parsec[_coconut_typevar_A_23], q: Parsec[_coconut_typevar_B_5]) -> Parsec[Either[_coconut_typevar_A_23, _coconut_typevar_B_5]]:  #1170 (line in Coconut source)
        """
    eitherP :: Parsec e s a -> Parsec e s b -> Parsec e s (Either a b)
    """  #1170 (line in Coconut source)

        return _made_of((p, q), _C.eitherP(_parser(p), _parser(q)))  #1176 (line in Coconut source)


    @_coconut.typing.overload  #1170 (line in Coconut source)
    @_coconut_tco  #1170 (line in Coconut source)
    def eitherP(p: T.Any, q: T.Any) -> T.Any:  #1170 (line in Coconut source)
        """
    eitherP :: Parsec e s a -> Parsec e s b -> Parsec e s (Either a b)
    """  #1170 (line in Coconut source)

        return _made_of((p, q), _C.eitherP(_parser(p), _parser(q)))  #1176 (line in Coconut source)


    @_coconut_tco  #1170 (line in Coconut source)
    def eitherP(*_coconut_args: _coconut.typing.Any, **_coconut_kwargs: _coconut.typing.Any):  #1170 (line in Coconut source)
        """
    eitherP :: Parsec e s a -> Parsec e s b -> Parsec e s (Either a b)
    """  #1170 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #1170 (line in Coconut source)
else:  #1170 (line in Coconut source)
    @_coconut_tco  #1170 (line in Coconut source)
    @_coconut_match_params('0 p, q')  #1170 (line in Coconut source)
    def eitherP(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #1170 (line in Coconut source)
        """
    eitherP :: Parsec e s a -> Parsec e s b -> Parsec e s (Either a b)
    """  #1170 (line in Coconut source)

        _coconut_match_check_20 = False  # type: _coconut.bool  #1170 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #1170 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #1170 (line in Coconut source)
        if not _coconut_match_check_20:  #1176 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("p" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("q" in _coconut_match_kwargs)):  #1176 (line in Coconut source)
                _coconut_match_temp_132 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("p")  #1176 (line in Coconut source)
                _coconut_match_temp_133 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("q")  #1176 (line in Coconut source)
                _coconut_match_set_name_p = _coconut_match_temp_132  #1176 (line in Coconut source)
                _coconut_match_set_name_q = _coconut_match_temp_133  #1176 (line in Coconut source)
                if not _coconut_match_kwargs:  #1176 (line in Coconut source)
                    _coconut_match_check_20 = True  #1176 (line in Coconut source)
            if _coconut_match_check_20:  #1176 (line in Coconut source)
                p = _coconut_match_set_name_p  #1176 (line in Coconut source)
                q = _coconut_match_set_name_q  #1176 (line in Coconut source)

                return _coconut_tail_call_of(_made_of)((p, q), _C.eitherP(_parser(p), _parser(q)))  #1176 (line in Coconut source)



        if _coconut_match_check_20 is False:  #1170 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def eitherP[A, B]', _coconut_match_args, _coconut_match_kwargs)  #1170 (line in Coconut source)




if TYPE_CHECKING:  #1179 (line in Coconut source)
    _coconut_typevar_A_24 = _coconut.typing.TypeVar("_coconut_typevar_A_24", infer_variance=True)  #1179 (line in Coconut source)
    @_coconut.typing.overload  #1179 (line in Coconut source)
    @_coconut_tco  #1179 (line in Coconut source)
    def count(n: int, p: Parsec[_coconut_typevar_A_24]) -> Parsec[T.List[_coconut_typevar_A_24]]:  #1179 (line in Coconut source)
        """
    count :: Int -> Parsec e s a -> Parsec e s [a]
    -- p exactly n times
    """  #1179 (line in Coconut source)

        return _made_of((p,), _C.count(n, _parser(p)))  #1186 (line in Coconut source)


    @_coconut.typing.overload  #1179 (line in Coconut source)
    @_coconut_tco  #1179 (line in Coconut source)
    def count(n: int, p: T.Any) -> T.Any:  #1179 (line in Coconut source)
        """
    count :: Int -> Parsec e s a -> Parsec e s [a]
    -- p exactly n times
    """  #1179 (line in Coconut source)

        return _made_of((p,), _C.count(n, _parser(p)))  #1186 (line in Coconut source)


    @_coconut_tco  #1179 (line in Coconut source)
    def count(*_coconut_args: _coconut.typing.Any, **_coconut_kwargs: _coconut.typing.Any):  #1179 (line in Coconut source)
        """
    count :: Int -> Parsec e s a -> Parsec e s [a]
    -- p exactly n times
    """  #1179 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #1179 (line in Coconut source)
else:  #1179 (line in Coconut source)
    @_coconut_tco  #1179 (line in Coconut source)
    @_coconut_match_params('0 n, p')  #1179 (line in Coconut source)
    def count(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #1179 (line in Coconut source)
        """
    count :: Int -> Parsec e s a -> Parsec e s [a]
    -- p exactly n times
    """  #1179 (line in Coconut source)

        _coconut_match_check_21 = False  # type: _coconut.bool  #1179 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #1179 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #1179 (line in Coconut source)
        if not _coconut_match_check_21:  #1186 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("n" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("p" in _coconut_match_kwargs)):  #1186 (line in Coconut source)
                _coconut_match_temp_134 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("n")  #1186 (line in Coconut source)
                _coconut_match_temp_135 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("p")  #1186 (line in Coconut source)
                _coconut_match_set_name_n = _coconut_match_temp_134  #1186 (line in Coconut source)
                _coconut_match_set_name_p = _coconut_match_temp_135  #1186 (line in Coconut source)
                if not _coconut_match_kwargs:  #1186 (line in Coconut source)
                    _coconut_match_check_21 = True  #1186 (line in Coconut source)
            if _coconut_match_check_21:  #1186 (line in Coconut source)
                n = _coconut_match_set_name_n  #1186 (line in Coconut source)
                p = _coconut_match_set_name_p  #1186 (line in Coconut source)

                return _coconut_tail_call_of(_made_of)((p,), _C.count(n, _parser(p)))  #1186 (line in Coconut source)



        if _coconut_match_check_21 is False:  #1179 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def \\count[A]', _coconut_match_args, _coconut_match_kwargs)  #1179 (line in Coconut source)




if TYPE_CHECKING:  #1189 (line in Coconut source)
    _coconut_typevar_A_25 = _coconut.typing.TypeVar("_coconut_typevar_A_25", infer_variance=True)  #1189 (line in Coconut source)
    @_coconut.typing.overload  #1189 (line in Coconut source)
    @_coconut_tco  #1189 (line in Coconut source)
    def count_(least: int, most: int, p: Parsec[_coconut_typevar_A_25]) -> Parsec[T.List[_coconut_typevar_A_25]]:  #1189 (line in Coconut source)
        """
    count' :: Int -> Int -> Parsec e s a -> Parsec e s [a]
    -- p from least to most times
    """  #1189 (line in Coconut source)

        return _made_of((p,), _C.count_(least, most, _parser(p)))  #1196 (line in Coconut source)


    @_coconut.typing.overload  #1189 (line in Coconut source)
    @_coconut_tco  #1189 (line in Coconut source)
    def count_(least: int, most: int, p: T.Any) -> T.Any:  #1189 (line in Coconut source)
        """
    count' :: Int -> Int -> Parsec e s a -> Parsec e s [a]
    -- p from least to most times
    """  #1189 (line in Coconut source)

        return _made_of((p,), _C.count_(least, most, _parser(p)))  #1196 (line in Coconut source)


    @_coconut_tco  #1189 (line in Coconut source)
    def count_(*_coconut_args: _coconut.typing.Any, **_coconut_kwargs: _coconut.typing.Any):  #1189 (line in Coconut source)
        """
    count' :: Int -> Int -> Parsec e s a -> Parsec e s [a]
    -- p from least to most times
    """  #1189 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #1189 (line in Coconut source)
else:  #1189 (line in Coconut source)
    @_coconut_tco  #1189 (line in Coconut source)
    @_coconut_match_params('0 least, most, p')  #1189 (line in Coconut source)
    def count_(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #1189 (line in Coconut source)
        """
    count' :: Int -> Int -> Parsec e s a -> Parsec e s [a]
    -- p from least to most times
    """  #1189 (line in Coconut source)

        _coconut_match_check_22 = False  # type: _coconut.bool  #1189 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #1189 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #1189 (line in Coconut source)
        if not _coconut_match_check_22:  #1196 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("least" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("most" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("p" in _coconut_match_kwargs)):  #1196 (line in Coconut source)
                _coconut_match_temp_136 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("least")  #1196 (line in Coconut source)
                _coconut_match_temp_137 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("most")  #1196 (line in Coconut source)
                _coconut_match_temp_138 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("p")  #1196 (line in Coconut source)
                _coconut_match_set_name_least = _coconut_match_temp_136  #1196 (line in Coconut source)
                _coconut_match_set_name_most = _coconut_match_temp_137  #1196 (line in Coconut source)
                _coconut_match_set_name_p = _coconut_match_temp_138  #1196 (line in Coconut source)
                if not _coconut_match_kwargs:  #1196 (line in Coconut source)
                    _coconut_match_check_22 = True  #1196 (line in Coconut source)
            if _coconut_match_check_22:  #1196 (line in Coconut source)
                least = _coconut_match_set_name_least  #1196 (line in Coconut source)
                most = _coconut_match_set_name_most  #1196 (line in Coconut source)
                p = _coconut_match_set_name_p  #1196 (line in Coconut source)

                return _coconut_tail_call_of(_made_of)((p,), _C.count_(least, most, _parser(p)))  #1196 (line in Coconut source)



        if _coconut_match_check_22 is False:  #1189 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def count_[A]', _coconut_match_args, _coconut_match_kwargs)  #1189 (line in Coconut source)




if TYPE_CHECKING:  #1199 (line in Coconut source)
    _coconut_typevar_A_26 = _coconut.typing.TypeVar("_coconut_typevar_A_26", infer_variance=True)  #1199 (line in Coconut source)
    @_coconut.typing.overload  #1199 (line in Coconut source)
    @_coconut_tco  #1199 (line in Coconut source)
    def sepBy(p: Parsec[_coconut_typevar_A_26], sep: Parsec[T.Any]) -> Parsec[T.List[_coconut_typevar_A_26]]:  #1199 (line in Coconut source)
        """
    sepBy :: Parsec e s a -> Parsec e s sep -> Parsec e s [a]
    """  #1199 (line in Coconut source)

        return _made_of((p, sep), _C.sepBy(_parser(p), _parser(sep)))  #1205 (line in Coconut source)


    @_coconut.typing.overload  #1199 (line in Coconut source)
    @_coconut_tco  #1199 (line in Coconut source)
    def sepBy(p: T.Any, sep: T.Any) -> T.Any:  #1199 (line in Coconut source)
        """
    sepBy :: Parsec e s a -> Parsec e s sep -> Parsec e s [a]
    """  #1199 (line in Coconut source)

        return _made_of((p, sep), _C.sepBy(_parser(p), _parser(sep)))  #1205 (line in Coconut source)


    @_coconut_tco  #1199 (line in Coconut source)
    def sepBy(*_coconut_args: _coconut.typing.Any, **_coconut_kwargs: _coconut.typing.Any):  #1199 (line in Coconut source)
        """
    sepBy :: Parsec e s a -> Parsec e s sep -> Parsec e s [a]
    """  #1199 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #1199 (line in Coconut source)
else:  #1199 (line in Coconut source)
    @_coconut_tco  #1199 (line in Coconut source)
    @_coconut_match_params('0 p, sep')  #1199 (line in Coconut source)
    def sepBy(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #1199 (line in Coconut source)
        """
    sepBy :: Parsec e s a -> Parsec e s sep -> Parsec e s [a]
    """  #1199 (line in Coconut source)

        _coconut_match_check_23 = False  # type: _coconut.bool  #1199 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #1199 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #1199 (line in Coconut source)
        if not _coconut_match_check_23:  #1205 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("p" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("sep" in _coconut_match_kwargs)):  #1205 (line in Coconut source)
                _coconut_match_temp_139 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("p")  #1205 (line in Coconut source)
                _coconut_match_temp_140 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("sep")  #1205 (line in Coconut source)
                _coconut_match_set_name_p = _coconut_match_temp_139  #1205 (line in Coconut source)
                _coconut_match_set_name_sep = _coconut_match_temp_140  #1205 (line in Coconut source)
                if not _coconut_match_kwargs:  #1205 (line in Coconut source)
                    _coconut_match_check_23 = True  #1205 (line in Coconut source)
            if _coconut_match_check_23:  #1205 (line in Coconut source)
                p = _coconut_match_set_name_p  #1205 (line in Coconut source)
                sep = _coconut_match_set_name_sep  #1205 (line in Coconut source)

                return _coconut_tail_call_of(_made_of)((p, sep), _C.sepBy(_parser(p), _parser(sep)))  #1205 (line in Coconut source)



        if _coconut_match_check_23 is False:  #1199 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def sepBy[A]', _coconut_match_args, _coconut_match_kwargs)  #1199 (line in Coconut source)




if TYPE_CHECKING:  #1208 (line in Coconut source)
    _coconut_typevar_A_27 = _coconut.typing.TypeVar("_coconut_typevar_A_27", infer_variance=True)  #1208 (line in Coconut source)
    @_coconut.typing.overload  #1208 (line in Coconut source)
    @_coconut_tco  #1208 (line in Coconut source)
    def sepBy1(p: Parsec[_coconut_typevar_A_27], sep: Parsec[T.Any]) -> Parsec[T.List[_coconut_typevar_A_27]]:  #1208 (line in Coconut source)
        """
    sepBy1 :: Parsec e s a -> Parsec e s sep -> Parsec e s [a]
    """  #1208 (line in Coconut source)

        return _made_of((p, sep), _C.sepBy1(_parser(p), _parser(sep)))  #1214 (line in Coconut source)


    @_coconut.typing.overload  #1208 (line in Coconut source)
    @_coconut_tco  #1208 (line in Coconut source)
    def sepBy1(p: T.Any, sep: T.Any) -> T.Any:  #1208 (line in Coconut source)
        """
    sepBy1 :: Parsec e s a -> Parsec e s sep -> Parsec e s [a]
    """  #1208 (line in Coconut source)

        return _made_of((p, sep), _C.sepBy1(_parser(p), _parser(sep)))  #1214 (line in Coconut source)


    @_coconut_tco  #1208 (line in Coconut source)
    def sepBy1(*_coconut_args: _coconut.typing.Any, **_coconut_kwargs: _coconut.typing.Any):  #1208 (line in Coconut source)
        """
    sepBy1 :: Parsec e s a -> Parsec e s sep -> Parsec e s [a]
    """  #1208 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #1208 (line in Coconut source)
else:  #1208 (line in Coconut source)
    @_coconut_tco  #1208 (line in Coconut source)
    @_coconut_match_params('0 p, sep')  #1208 (line in Coconut source)
    def sepBy1(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #1208 (line in Coconut source)
        """
    sepBy1 :: Parsec e s a -> Parsec e s sep -> Parsec e s [a]
    """  #1208 (line in Coconut source)

        _coconut_match_check_24 = False  # type: _coconut.bool  #1208 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #1208 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #1208 (line in Coconut source)
        if not _coconut_match_check_24:  #1214 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("p" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("sep" in _coconut_match_kwargs)):  #1214 (line in Coconut source)
                _coconut_match_temp_141 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("p")  #1214 (line in Coconut source)
                _coconut_match_temp_142 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("sep")  #1214 (line in Coconut source)
                _coconut_match_set_name_p = _coconut_match_temp_141  #1214 (line in Coconut source)
                _coconut_match_set_name_sep = _coconut_match_temp_142  #1214 (line in Coconut source)
                if not _coconut_match_kwargs:  #1214 (line in Coconut source)
                    _coconut_match_check_24 = True  #1214 (line in Coconut source)
            if _coconut_match_check_24:  #1214 (line in Coconut source)
                p = _coconut_match_set_name_p  #1214 (line in Coconut source)
                sep = _coconut_match_set_name_sep  #1214 (line in Coconut source)

                return _coconut_tail_call_of(_made_of)((p, sep), _C.sepBy1(_parser(p), _parser(sep)))  #1214 (line in Coconut source)



        if _coconut_match_check_24 is False:  #1208 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def sepBy1[A]', _coconut_match_args, _coconut_match_kwargs)  #1208 (line in Coconut source)




if TYPE_CHECKING:  #1217 (line in Coconut source)
    _coconut_typevar_A_28 = _coconut.typing.TypeVar("_coconut_typevar_A_28", infer_variance=True)  #1217 (line in Coconut source)
    @_coconut.typing.overload  #1217 (line in Coconut source)
    @_coconut_tco  #1217 (line in Coconut source)
    def endBy(p: Parsec[_coconut_typevar_A_28], sep: Parsec[T.Any]) -> Parsec[T.List[_coconut_typevar_A_28]]:  #1217 (line in Coconut source)
        """
    endBy :: Parsec e s a -> Parsec e s sep -> Parsec e s [a]
    """  #1217 (line in Coconut source)

        return _made_of((p, sep), _C.endBy(_parser(p), _parser(sep)))  #1223 (line in Coconut source)


    @_coconut.typing.overload  #1217 (line in Coconut source)
    @_coconut_tco  #1217 (line in Coconut source)
    def endBy(p: T.Any, sep: T.Any) -> T.Any:  #1217 (line in Coconut source)
        """
    endBy :: Parsec e s a -> Parsec e s sep -> Parsec e s [a]
    """  #1217 (line in Coconut source)

        return _made_of((p, sep), _C.endBy(_parser(p), _parser(sep)))  #1223 (line in Coconut source)


    @_coconut_tco  #1217 (line in Coconut source)
    def endBy(*_coconut_args: _coconut.typing.Any, **_coconut_kwargs: _coconut.typing.Any):  #1217 (line in Coconut source)
        """
    endBy :: Parsec e s a -> Parsec e s sep -> Parsec e s [a]
    """  #1217 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #1217 (line in Coconut source)
else:  #1217 (line in Coconut source)
    @_coconut_tco  #1217 (line in Coconut source)
    @_coconut_match_params('0 p, sep')  #1217 (line in Coconut source)
    def endBy(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #1217 (line in Coconut source)
        """
    endBy :: Parsec e s a -> Parsec e s sep -> Parsec e s [a]
    """  #1217 (line in Coconut source)

        _coconut_match_check_25 = False  # type: _coconut.bool  #1217 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #1217 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #1217 (line in Coconut source)
        if not _coconut_match_check_25:  #1223 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("p" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("sep" in _coconut_match_kwargs)):  #1223 (line in Coconut source)
                _coconut_match_temp_143 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("p")  #1223 (line in Coconut source)
                _coconut_match_temp_144 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("sep")  #1223 (line in Coconut source)
                _coconut_match_set_name_p = _coconut_match_temp_143  #1223 (line in Coconut source)
                _coconut_match_set_name_sep = _coconut_match_temp_144  #1223 (line in Coconut source)
                if not _coconut_match_kwargs:  #1223 (line in Coconut source)
                    _coconut_match_check_25 = True  #1223 (line in Coconut source)
            if _coconut_match_check_25:  #1223 (line in Coconut source)
                p = _coconut_match_set_name_p  #1223 (line in Coconut source)
                sep = _coconut_match_set_name_sep  #1223 (line in Coconut source)

                return _coconut_tail_call_of(_made_of)((p, sep), _C.endBy(_parser(p), _parser(sep)))  #1223 (line in Coconut source)



        if _coconut_match_check_25 is False:  #1217 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def endBy[A]', _coconut_match_args, _coconut_match_kwargs)  #1217 (line in Coconut source)




if TYPE_CHECKING:  #1226 (line in Coconut source)
    _coconut_typevar_A_29 = _coconut.typing.TypeVar("_coconut_typevar_A_29", infer_variance=True)  #1226 (line in Coconut source)
    @_coconut.typing.overload  #1226 (line in Coconut source)
    @_coconut_tco  #1226 (line in Coconut source)
    def endBy1(p: Parsec[_coconut_typevar_A_29], sep: Parsec[T.Any]) -> Parsec[T.List[_coconut_typevar_A_29]]:  #1226 (line in Coconut source)
        """
    endBy1 :: Parsec e s a -> Parsec e s sep -> Parsec e s [a]
    """  #1226 (line in Coconut source)

        return _made_of((p, sep), _C.endBy1(_parser(p), _parser(sep)))  #1232 (line in Coconut source)


    @_coconut.typing.overload  #1226 (line in Coconut source)
    @_coconut_tco  #1226 (line in Coconut source)
    def endBy1(p: T.Any, sep: T.Any) -> T.Any:  #1226 (line in Coconut source)
        """
    endBy1 :: Parsec e s a -> Parsec e s sep -> Parsec e s [a]
    """  #1226 (line in Coconut source)

        return _made_of((p, sep), _C.endBy1(_parser(p), _parser(sep)))  #1232 (line in Coconut source)


    @_coconut_tco  #1226 (line in Coconut source)
    def endBy1(*_coconut_args: _coconut.typing.Any, **_coconut_kwargs: _coconut.typing.Any):  #1226 (line in Coconut source)
        """
    endBy1 :: Parsec e s a -> Parsec e s sep -> Parsec e s [a]
    """  #1226 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #1226 (line in Coconut source)
else:  #1226 (line in Coconut source)
    @_coconut_tco  #1226 (line in Coconut source)
    @_coconut_match_params('0 p, sep')  #1226 (line in Coconut source)
    def endBy1(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #1226 (line in Coconut source)
        """
    endBy1 :: Parsec e s a -> Parsec e s sep -> Parsec e s [a]
    """  #1226 (line in Coconut source)

        _coconut_match_check_26 = False  # type: _coconut.bool  #1226 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #1226 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #1226 (line in Coconut source)
        if not _coconut_match_check_26:  #1232 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("p" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("sep" in _coconut_match_kwargs)):  #1232 (line in Coconut source)
                _coconut_match_temp_145 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("p")  #1232 (line in Coconut source)
                _coconut_match_temp_146 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("sep")  #1232 (line in Coconut source)
                _coconut_match_set_name_p = _coconut_match_temp_145  #1232 (line in Coconut source)
                _coconut_match_set_name_sep = _coconut_match_temp_146  #1232 (line in Coconut source)
                if not _coconut_match_kwargs:  #1232 (line in Coconut source)
                    _coconut_match_check_26 = True  #1232 (line in Coconut source)
            if _coconut_match_check_26:  #1232 (line in Coconut source)
                p = _coconut_match_set_name_p  #1232 (line in Coconut source)
                sep = _coconut_match_set_name_sep  #1232 (line in Coconut source)

                return _coconut_tail_call_of(_made_of)((p, sep), _C.endBy1(_parser(p), _parser(sep)))  #1232 (line in Coconut source)



        if _coconut_match_check_26 is False:  #1226 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def endBy1[A]', _coconut_match_args, _coconut_match_kwargs)  #1226 (line in Coconut source)




if TYPE_CHECKING:  #1235 (line in Coconut source)
    _coconut_typevar_A_30 = _coconut.typing.TypeVar("_coconut_typevar_A_30", infer_variance=True)  #1235 (line in Coconut source)
    @_coconut.typing.overload  #1235 (line in Coconut source)
    @_coconut_tco  #1235 (line in Coconut source)
    def sepEndBy(p: Parsec[_coconut_typevar_A_30], sep: Parsec[T.Any]) -> Parsec[T.List[_coconut_typevar_A_30]]:  #1235 (line in Coconut source)
        """
    sepEndBy :: Parsec e s a -> Parsec e s sep -> Parsec e s [a]
    -- separated by sep, optionally ending with it
    """  #1235 (line in Coconut source)

        return _made_of((p, sep), _C.sepEndBy(_parser(p), _parser(sep)))  #1242 (line in Coconut source)


    @_coconut.typing.overload  #1235 (line in Coconut source)
    @_coconut_tco  #1235 (line in Coconut source)
    def sepEndBy(p: T.Any, sep: T.Any) -> T.Any:  #1235 (line in Coconut source)
        """
    sepEndBy :: Parsec e s a -> Parsec e s sep -> Parsec e s [a]
    -- separated by sep, optionally ending with it
    """  #1235 (line in Coconut source)

        return _made_of((p, sep), _C.sepEndBy(_parser(p), _parser(sep)))  #1242 (line in Coconut source)


    @_coconut_tco  #1235 (line in Coconut source)
    def sepEndBy(*_coconut_args: _coconut.typing.Any, **_coconut_kwargs: _coconut.typing.Any):  #1235 (line in Coconut source)
        """
    sepEndBy :: Parsec e s a -> Parsec e s sep -> Parsec e s [a]
    -- separated by sep, optionally ending with it
    """  #1235 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #1235 (line in Coconut source)
else:  #1235 (line in Coconut source)
    @_coconut_tco  #1235 (line in Coconut source)
    @_coconut_match_params('0 p, sep')  #1235 (line in Coconut source)
    def sepEndBy(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #1235 (line in Coconut source)
        """
    sepEndBy :: Parsec e s a -> Parsec e s sep -> Parsec e s [a]
    -- separated by sep, optionally ending with it
    """  #1235 (line in Coconut source)

        _coconut_match_check_27 = False  # type: _coconut.bool  #1235 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #1235 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #1235 (line in Coconut source)
        if not _coconut_match_check_27:  #1242 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("p" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("sep" in _coconut_match_kwargs)):  #1242 (line in Coconut source)
                _coconut_match_temp_147 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("p")  #1242 (line in Coconut source)
                _coconut_match_temp_148 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("sep")  #1242 (line in Coconut source)
                _coconut_match_set_name_p = _coconut_match_temp_147  #1242 (line in Coconut source)
                _coconut_match_set_name_sep = _coconut_match_temp_148  #1242 (line in Coconut source)
                if not _coconut_match_kwargs:  #1242 (line in Coconut source)
                    _coconut_match_check_27 = True  #1242 (line in Coconut source)
            if _coconut_match_check_27:  #1242 (line in Coconut source)
                p = _coconut_match_set_name_p  #1242 (line in Coconut source)
                sep = _coconut_match_set_name_sep  #1242 (line in Coconut source)

                return _coconut_tail_call_of(_made_of)((p, sep), _C.sepEndBy(_parser(p), _parser(sep)))  #1242 (line in Coconut source)



        if _coconut_match_check_27 is False:  #1235 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def sepEndBy[A]', _coconut_match_args, _coconut_match_kwargs)  #1235 (line in Coconut source)




if TYPE_CHECKING:  #1245 (line in Coconut source)
    _coconut_typevar_A_31 = _coconut.typing.TypeVar("_coconut_typevar_A_31", infer_variance=True)  #1245 (line in Coconut source)
    @_coconut.typing.overload  #1245 (line in Coconut source)
    @_coconut_tco  #1245 (line in Coconut source)
    def sepEndBy1(p: Parsec[_coconut_typevar_A_31], sep: Parsec[T.Any]) -> Parsec[T.List[_coconut_typevar_A_31]]:  #1245 (line in Coconut source)
        """
    sepEndBy1 :: Parsec e s a -> Parsec e s sep -> Parsec e s [a]
    """  #1245 (line in Coconut source)

        return _made_of((p, sep), _C.sepEndBy1(_parser(p), _parser(sep)))  #1251 (line in Coconut source)


    @_coconut.typing.overload  #1245 (line in Coconut source)
    @_coconut_tco  #1245 (line in Coconut source)
    def sepEndBy1(p: T.Any, sep: T.Any) -> T.Any:  #1245 (line in Coconut source)
        """
    sepEndBy1 :: Parsec e s a -> Parsec e s sep -> Parsec e s [a]
    """  #1245 (line in Coconut source)

        return _made_of((p, sep), _C.sepEndBy1(_parser(p), _parser(sep)))  #1251 (line in Coconut source)


    @_coconut_tco  #1245 (line in Coconut source)
    def sepEndBy1(*_coconut_args: _coconut.typing.Any, **_coconut_kwargs: _coconut.typing.Any):  #1245 (line in Coconut source)
        """
    sepEndBy1 :: Parsec e s a -> Parsec e s sep -> Parsec e s [a]
    """  #1245 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #1245 (line in Coconut source)
else:  #1245 (line in Coconut source)
    @_coconut_tco  #1245 (line in Coconut source)
    @_coconut_match_params('0 p, sep')  #1245 (line in Coconut source)
    def sepEndBy1(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #1245 (line in Coconut source)
        """
    sepEndBy1 :: Parsec e s a -> Parsec e s sep -> Parsec e s [a]
    """  #1245 (line in Coconut source)

        _coconut_match_check_28 = False  # type: _coconut.bool  #1245 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #1245 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #1245 (line in Coconut source)
        if not _coconut_match_check_28:  #1251 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("p" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("sep" in _coconut_match_kwargs)):  #1251 (line in Coconut source)
                _coconut_match_temp_149 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("p")  #1251 (line in Coconut source)
                _coconut_match_temp_150 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("sep")  #1251 (line in Coconut source)
                _coconut_match_set_name_p = _coconut_match_temp_149  #1251 (line in Coconut source)
                _coconut_match_set_name_sep = _coconut_match_temp_150  #1251 (line in Coconut source)
                if not _coconut_match_kwargs:  #1251 (line in Coconut source)
                    _coconut_match_check_28 = True  #1251 (line in Coconut source)
            if _coconut_match_check_28:  #1251 (line in Coconut source)
                p = _coconut_match_set_name_p  #1251 (line in Coconut source)
                sep = _coconut_match_set_name_sep  #1251 (line in Coconut source)

                return _coconut_tail_call_of(_made_of)((p, sep), _C.sepEndBy1(_parser(p), _parser(sep)))  #1251 (line in Coconut source)



        if _coconut_match_check_28 is False:  #1245 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def sepEndBy1[A]', _coconut_match_args, _coconut_match_kwargs)  #1245 (line in Coconut source)




if TYPE_CHECKING:  #1254 (line in Coconut source)
    _coconut_typevar_A_32 = _coconut.typing.TypeVar("_coconut_typevar_A_32", infer_variance=True)  #1254 (line in Coconut source)
    @_coconut.typing.overload  #1254 (line in Coconut source)
    @_coconut_tco  #1254 (line in Coconut source)
    def manyTill(p: Parsec[_coconut_typevar_A_32], end: Parsec[T.Any]) -> Parsec[T.List[_coconut_typevar_A_32]]:  #1254 (line in Coconut source)
        """
    manyTill :: Parsec e s a -> Parsec e s end -> Parsec e s [a]
    -- p until end succeeds
    """  #1254 (line in Coconut source)

        return _made_of((p, end), _C.manyTill(_parser(p), _parser(end)))  #1261 (line in Coconut source)


    @_coconut.typing.overload  #1254 (line in Coconut source)
    @_coconut_tco  #1254 (line in Coconut source)
    def manyTill(p: T.Any, end: T.Any) -> T.Any:  #1254 (line in Coconut source)
        """
    manyTill :: Parsec e s a -> Parsec e s end -> Parsec e s [a]
    -- p until end succeeds
    """  #1254 (line in Coconut source)

        return _made_of((p, end), _C.manyTill(_parser(p), _parser(end)))  #1261 (line in Coconut source)


    @_coconut_tco  #1254 (line in Coconut source)
    def manyTill(*_coconut_args: _coconut.typing.Any, **_coconut_kwargs: _coconut.typing.Any):  #1254 (line in Coconut source)
        """
    manyTill :: Parsec e s a -> Parsec e s end -> Parsec e s [a]
    -- p until end succeeds
    """  #1254 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #1254 (line in Coconut source)
else:  #1254 (line in Coconut source)
    @_coconut_tco  #1254 (line in Coconut source)
    @_coconut_match_params('0 p, end')  #1254 (line in Coconut source)
    def manyTill(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #1254 (line in Coconut source)
        """
    manyTill :: Parsec e s a -> Parsec e s end -> Parsec e s [a]
    -- p until end succeeds
    """  #1254 (line in Coconut source)

        _coconut_match_check_29 = False  # type: _coconut.bool  #1254 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #1254 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #1254 (line in Coconut source)
        if not _coconut_match_check_29:  #1261 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("p" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("end" in _coconut_match_kwargs)):  #1261 (line in Coconut source)
                _coconut_match_temp_151 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("p")  #1261 (line in Coconut source)
                _coconut_match_temp_152 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("end")  #1261 (line in Coconut source)
                _coconut_match_set_name_p = _coconut_match_temp_151  #1261 (line in Coconut source)
                _coconut_match_set_name_end = _coconut_match_temp_152  #1261 (line in Coconut source)
                if not _coconut_match_kwargs:  #1261 (line in Coconut source)
                    _coconut_match_check_29 = True  #1261 (line in Coconut source)
            if _coconut_match_check_29:  #1261 (line in Coconut source)
                p = _coconut_match_set_name_p  #1261 (line in Coconut source)
                end = _coconut_match_set_name_end  #1261 (line in Coconut source)

                return _coconut_tail_call_of(_made_of)((p, end), _C.manyTill(_parser(p), _parser(end)))  #1261 (line in Coconut source)



        if _coconut_match_check_29 is False:  #1254 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def manyTill[A]', _coconut_match_args, _coconut_match_kwargs)  #1254 (line in Coconut source)




if TYPE_CHECKING:  #1264 (line in Coconut source)
    _coconut_typevar_A_33 = _coconut.typing.TypeVar("_coconut_typevar_A_33", infer_variance=True)  #1264 (line in Coconut source)
    _coconut_typevar_B_6 = _coconut.typing.TypeVar("_coconut_typevar_B_6", infer_variance=True)  #1264 (line in Coconut source)
    @_coconut.typing.overload  #1264 (line in Coconut source)
    @_coconut_tco  #1264 (line in Coconut source)
    def manyTill_(p: Parsec[_coconut_typevar_A_33], end: Parsec[_coconut_typevar_B_6]) -> Parsec[(_coconut.typing.Tuple[T.List[_coconut_typevar_A_33], _coconut_typevar_B_6])]:  #1264 (line in Coconut source)
        """
    manyTill_ :: Parsec e s a -> Parsec e s end -> Parsec e s ([a], end)
    """  #1264 (line in Coconut source)

        return _made_of((p, end), _C.manyTill_(_parser(p), _parser(end)))  #1270 (line in Coconut source)


    @_coconut.typing.overload  #1264 (line in Coconut source)
    @_coconut_tco  #1264 (line in Coconut source)
    def manyTill_(p: T.Any, end: T.Any) -> T.Any:  #1264 (line in Coconut source)
        """
    manyTill_ :: Parsec e s a -> Parsec e s end -> Parsec e s ([a], end)
    """  #1264 (line in Coconut source)

        return _made_of((p, end), _C.manyTill_(_parser(p), _parser(end)))  #1270 (line in Coconut source)


    @_coconut_tco  #1264 (line in Coconut source)
    def manyTill_(*_coconut_args: _coconut.typing.Any, **_coconut_kwargs: _coconut.typing.Any):  #1264 (line in Coconut source)
        """
    manyTill_ :: Parsec e s a -> Parsec e s end -> Parsec e s ([a], end)
    """  #1264 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #1264 (line in Coconut source)
else:  #1264 (line in Coconut source)
    @_coconut_tco  #1264 (line in Coconut source)
    @_coconut_match_params('0 p, end')  #1264 (line in Coconut source)
    def manyTill_(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #1264 (line in Coconut source)
        """
    manyTill_ :: Parsec e s a -> Parsec e s end -> Parsec e s ([a], end)
    """  #1264 (line in Coconut source)

        _coconut_match_check_30 = False  # type: _coconut.bool  #1264 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #1264 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #1264 (line in Coconut source)
        if not _coconut_match_check_30:  #1270 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("p" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("end" in _coconut_match_kwargs)):  #1270 (line in Coconut source)
                _coconut_match_temp_153 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("p")  #1270 (line in Coconut source)
                _coconut_match_temp_154 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("end")  #1270 (line in Coconut source)
                _coconut_match_set_name_p = _coconut_match_temp_153  #1270 (line in Coconut source)
                _coconut_match_set_name_end = _coconut_match_temp_154  #1270 (line in Coconut source)
                if not _coconut_match_kwargs:  #1270 (line in Coconut source)
                    _coconut_match_check_30 = True  #1270 (line in Coconut source)
            if _coconut_match_check_30:  #1270 (line in Coconut source)
                p = _coconut_match_set_name_p  #1270 (line in Coconut source)
                end = _coconut_match_set_name_end  #1270 (line in Coconut source)

                return _coconut_tail_call_of(_made_of)((p, end), _C.manyTill_(_parser(p), _parser(end)))  #1270 (line in Coconut source)



        if _coconut_match_check_30 is False:  #1264 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def manyTill_[A, B]', _coconut_match_args, _coconut_match_kwargs)  #1264 (line in Coconut source)




if TYPE_CHECKING:  #1273 (line in Coconut source)
    _coconut_typevar_A_34 = _coconut.typing.TypeVar("_coconut_typevar_A_34", infer_variance=True)  #1273 (line in Coconut source)
    @_coconut.typing.overload  #1273 (line in Coconut source)
    @_coconut_tco  #1273 (line in Coconut source)
    def someTill(p: Parsec[_coconut_typevar_A_34], end: Parsec[T.Any]) -> Parsec[T.List[_coconut_typevar_A_34]]:  #1273 (line in Coconut source)
        """
    someTill :: Parsec e s a -> Parsec e s end -> Parsec e s [a]
    """  #1273 (line in Coconut source)

        return _made_of((p, end), _C.someTill(_parser(p), _parser(end)))  #1279 (line in Coconut source)


    @_coconut.typing.overload  #1273 (line in Coconut source)
    @_coconut_tco  #1273 (line in Coconut source)
    def someTill(p: T.Any, end: T.Any) -> T.Any:  #1273 (line in Coconut source)
        """
    someTill :: Parsec e s a -> Parsec e s end -> Parsec e s [a]
    """  #1273 (line in Coconut source)

        return _made_of((p, end), _C.someTill(_parser(p), _parser(end)))  #1279 (line in Coconut source)


    @_coconut_tco  #1273 (line in Coconut source)
    def someTill(*_coconut_args: _coconut.typing.Any, **_coconut_kwargs: _coconut.typing.Any):  #1273 (line in Coconut source)
        """
    someTill :: Parsec e s a -> Parsec e s end -> Parsec e s [a]
    """  #1273 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #1273 (line in Coconut source)
else:  #1273 (line in Coconut source)
    @_coconut_tco  #1273 (line in Coconut source)
    @_coconut_match_params('0 p, end')  #1273 (line in Coconut source)
    def someTill(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #1273 (line in Coconut source)
        """
    someTill :: Parsec e s a -> Parsec e s end -> Parsec e s [a]
    """  #1273 (line in Coconut source)

        _coconut_match_check_31 = False  # type: _coconut.bool  #1273 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #1273 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #1273 (line in Coconut source)
        if not _coconut_match_check_31:  #1279 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("p" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("end" in _coconut_match_kwargs)):  #1279 (line in Coconut source)
                _coconut_match_temp_155 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("p")  #1279 (line in Coconut source)
                _coconut_match_temp_156 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("end")  #1279 (line in Coconut source)
                _coconut_match_set_name_p = _coconut_match_temp_155  #1279 (line in Coconut source)
                _coconut_match_set_name_end = _coconut_match_temp_156  #1279 (line in Coconut source)
                if not _coconut_match_kwargs:  #1279 (line in Coconut source)
                    _coconut_match_check_31 = True  #1279 (line in Coconut source)
            if _coconut_match_check_31:  #1279 (line in Coconut source)
                p = _coconut_match_set_name_p  #1279 (line in Coconut source)
                end = _coconut_match_set_name_end  #1279 (line in Coconut source)

                return _coconut_tail_call_of(_made_of)((p, end), _C.someTill(_parser(p), _parser(end)))  #1279 (line in Coconut source)



        if _coconut_match_check_31 is False:  #1273 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def someTill[A]', _coconut_match_args, _coconut_match_kwargs)  #1273 (line in Coconut source)




if TYPE_CHECKING:  #1282 (line in Coconut source)
    _coconut_typevar_A_35 = _coconut.typing.TypeVar("_coconut_typevar_A_35", infer_variance=True)  #1282 (line in Coconut source)
    _coconut_typevar_B_7 = _coconut.typing.TypeVar("_coconut_typevar_B_7", infer_variance=True)  #1282 (line in Coconut source)
    @_coconut.typing.overload  #1282 (line in Coconut source)
    @_coconut_tco  #1282 (line in Coconut source)
    def someTill_(p: Parsec[_coconut_typevar_A_35], end: Parsec[_coconut_typevar_B_7]) -> Parsec[(_coconut.typing.Tuple[T.List[_coconut_typevar_A_35], _coconut_typevar_B_7])]:  #1282 (line in Coconut source)
        """
    someTill_ :: Parsec e s a -> Parsec e s end -> Parsec e s ([a], end)
    """  #1282 (line in Coconut source)

        return _made_of((p, end), _C.someTill_(_parser(p), _parser(end)))  #1288 (line in Coconut source)


    @_coconut.typing.overload  #1282 (line in Coconut source)
    @_coconut_tco  #1282 (line in Coconut source)
    def someTill_(p: T.Any, end: T.Any) -> T.Any:  #1282 (line in Coconut source)
        """
    someTill_ :: Parsec e s a -> Parsec e s end -> Parsec e s ([a], end)
    """  #1282 (line in Coconut source)

        return _made_of((p, end), _C.someTill_(_parser(p), _parser(end)))  #1288 (line in Coconut source)


    @_coconut_tco  #1282 (line in Coconut source)
    def someTill_(*_coconut_args: _coconut.typing.Any, **_coconut_kwargs: _coconut.typing.Any):  #1282 (line in Coconut source)
        """
    someTill_ :: Parsec e s a -> Parsec e s end -> Parsec e s ([a], end)
    """  #1282 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #1282 (line in Coconut source)
else:  #1282 (line in Coconut source)
    @_coconut_tco  #1282 (line in Coconut source)
    @_coconut_match_params('0 p, end')  #1282 (line in Coconut source)
    def someTill_(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #1282 (line in Coconut source)
        """
    someTill_ :: Parsec e s a -> Parsec e s end -> Parsec e s ([a], end)
    """  #1282 (line in Coconut source)

        _coconut_match_check_32 = False  # type: _coconut.bool  #1282 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #1282 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #1282 (line in Coconut source)
        if not _coconut_match_check_32:  #1288 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("p" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("end" in _coconut_match_kwargs)):  #1288 (line in Coconut source)
                _coconut_match_temp_157 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("p")  #1288 (line in Coconut source)
                _coconut_match_temp_158 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("end")  #1288 (line in Coconut source)
                _coconut_match_set_name_p = _coconut_match_temp_157  #1288 (line in Coconut source)
                _coconut_match_set_name_end = _coconut_match_temp_158  #1288 (line in Coconut source)
                if not _coconut_match_kwargs:  #1288 (line in Coconut source)
                    _coconut_match_check_32 = True  #1288 (line in Coconut source)
            if _coconut_match_check_32:  #1288 (line in Coconut source)
                p = _coconut_match_set_name_p  #1288 (line in Coconut source)
                end = _coconut_match_set_name_end  #1288 (line in Coconut source)

                return _coconut_tail_call_of(_made_of)((p, end), _C.someTill_(_parser(p), _parser(end)))  #1288 (line in Coconut source)



        if _coconut_match_check_32 is False:  #1282 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def someTill_[A, B]', _coconut_match_args, _coconut_match_kwargs)  #1282 (line in Coconut source)




if TYPE_CHECKING:  #1291 (line in Coconut source)
    @_coconut.typing.overload  #1291 (line in Coconut source)
    @_coconut_tco  #1291 (line in Coconut source)
    def skipMany(p: Parsec[T.Any]) -> Parsec[Unit]:  #1291 (line in Coconut source)
        """
    skipMany :: Parsec e s a -> Parsec e s ()
    """  #1291 (line in Coconut source)

        return _made_of((p,), _C.skipMany(_parser(p)))  #1297 (line in Coconut source)


    @_coconut.typing.overload  #1291 (line in Coconut source)
    @_coconut_tco  #1291 (line in Coconut source)
    def skipMany(p: T.Any) -> T.Any:  #1291 (line in Coconut source)
        """
    skipMany :: Parsec e s a -> Parsec e s ()
    """  #1291 (line in Coconut source)

        return _made_of((p,), _C.skipMany(_parser(p)))  #1297 (line in Coconut source)


    @_coconut_tco  #1291 (line in Coconut source)
    def skipMany(*_coconut_args: _coconut.typing.Any, **_coconut_kwargs: _coconut.typing.Any):  #1291 (line in Coconut source)
        """
    skipMany :: Parsec e s a -> Parsec e s ()
    """  #1291 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #1291 (line in Coconut source)
else:  #1291 (line in Coconut source)
    @_coconut_tco  #1291 (line in Coconut source)
    @_coconut_match_params('0 p')  #1291 (line in Coconut source)
    def skipMany(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #1291 (line in Coconut source)
        """
    skipMany :: Parsec e s a -> Parsec e s ()
    """  #1291 (line in Coconut source)

        _coconut_match_check_33 = False  # type: _coconut.bool  #1291 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #1291 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #1291 (line in Coconut source)
        if not _coconut_match_check_33:  #1297 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("p" in _coconut_match_kwargs)):  #1297 (line in Coconut source)
                _coconut_match_temp_159 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("p")  #1297 (line in Coconut source)
                _coconut_match_set_name_p = _coconut_match_temp_159  #1297 (line in Coconut source)
                if not _coconut_match_kwargs:  #1297 (line in Coconut source)
                    _coconut_match_check_33 = True  #1297 (line in Coconut source)
            if _coconut_match_check_33:  #1297 (line in Coconut source)
                p = _coconut_match_set_name_p  #1297 (line in Coconut source)

                return _coconut_tail_call_of(_made_of)((p,), _C.skipMany(_parser(p)))  #1297 (line in Coconut source)



        if _coconut_match_check_33 is False:  #1291 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def skipMany', _coconut_match_args, _coconut_match_kwargs)  #1291 (line in Coconut source)




if TYPE_CHECKING:  #1300 (line in Coconut source)
    @_coconut.typing.overload  #1300 (line in Coconut source)
    @_coconut_tco  #1300 (line in Coconut source)
    def skipSome(p: Parsec[T.Any]) -> Parsec[Unit]:  #1300 (line in Coconut source)
        """
    skipSome :: Parsec e s a -> Parsec e s ()
    """  #1300 (line in Coconut source)

        return _made_of((p,), _C.skipSome(_parser(p)))  #1306 (line in Coconut source)


    @_coconut.typing.overload  #1300 (line in Coconut source)
    @_coconut_tco  #1300 (line in Coconut source)
    def skipSome(p: T.Any) -> T.Any:  #1300 (line in Coconut source)
        """
    skipSome :: Parsec e s a -> Parsec e s ()
    """  #1300 (line in Coconut source)

        return _made_of((p,), _C.skipSome(_parser(p)))  #1306 (line in Coconut source)


    @_coconut_tco  #1300 (line in Coconut source)
    def skipSome(*_coconut_args: _coconut.typing.Any, **_coconut_kwargs: _coconut.typing.Any):  #1300 (line in Coconut source)
        """
    skipSome :: Parsec e s a -> Parsec e s ()
    """  #1300 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #1300 (line in Coconut source)
else:  #1300 (line in Coconut source)
    @_coconut_tco  #1300 (line in Coconut source)
    @_coconut_match_params('0 p')  #1300 (line in Coconut source)
    def skipSome(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #1300 (line in Coconut source)
        """
    skipSome :: Parsec e s a -> Parsec e s ()
    """  #1300 (line in Coconut source)

        _coconut_match_check_34 = False  # type: _coconut.bool  #1300 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #1300 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #1300 (line in Coconut source)
        if not _coconut_match_check_34:  #1306 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("p" in _coconut_match_kwargs)):  #1306 (line in Coconut source)
                _coconut_match_temp_160 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("p")  #1306 (line in Coconut source)
                _coconut_match_set_name_p = _coconut_match_temp_160  #1306 (line in Coconut source)
                if not _coconut_match_kwargs:  #1306 (line in Coconut source)
                    _coconut_match_check_34 = True  #1306 (line in Coconut source)
            if _coconut_match_check_34:  #1306 (line in Coconut source)
                p = _coconut_match_set_name_p  #1306 (line in Coconut source)

                return _coconut_tail_call_of(_made_of)((p,), _C.skipSome(_parser(p)))  #1306 (line in Coconut source)



        if _coconut_match_check_34 is False:  #1300 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def skipSome', _coconut_match_args, _coconut_match_kwargs)  #1300 (line in Coconut source)




if TYPE_CHECKING:  #1309 (line in Coconut source)
    @_coconut.typing.overload  #1309 (line in Coconut source)
    @_coconut_tco  #1309 (line in Coconut source)
    def skipCount(n: int, p: Parsec[T.Any]) -> Parsec[Unit]:  #1309 (line in Coconut source)
        """
    skipCount :: Int -> Parsec e s a -> Parsec e s ()
    """  #1309 (line in Coconut source)

        return _made_of((p,), _C.skipCount(n, _parser(p)))  #1315 (line in Coconut source)


    @_coconut.typing.overload  #1309 (line in Coconut source)
    @_coconut_tco  #1309 (line in Coconut source)
    def skipCount(n: int, p: T.Any) -> T.Any:  #1309 (line in Coconut source)
        """
    skipCount :: Int -> Parsec e s a -> Parsec e s ()
    """  #1309 (line in Coconut source)

        return _made_of((p,), _C.skipCount(n, _parser(p)))  #1315 (line in Coconut source)


    @_coconut_tco  #1309 (line in Coconut source)
    def skipCount(*_coconut_args: _coconut.typing.Any, **_coconut_kwargs: _coconut.typing.Any):  #1309 (line in Coconut source)
        """
    skipCount :: Int -> Parsec e s a -> Parsec e s ()
    """  #1309 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #1309 (line in Coconut source)
else:  #1309 (line in Coconut source)
    @_coconut_tco  #1309 (line in Coconut source)
    @_coconut_match_params('0 n, p')  #1309 (line in Coconut source)
    def skipCount(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #1309 (line in Coconut source)
        """
    skipCount :: Int -> Parsec e s a -> Parsec e s ()
    """  #1309 (line in Coconut source)

        _coconut_match_check_35 = False  # type: _coconut.bool  #1309 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #1309 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #1309 (line in Coconut source)
        if not _coconut_match_check_35:  #1315 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("n" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("p" in _coconut_match_kwargs)):  #1315 (line in Coconut source)
                _coconut_match_temp_161 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("n")  #1315 (line in Coconut source)
                _coconut_match_temp_162 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("p")  #1315 (line in Coconut source)
                _coconut_match_set_name_n = _coconut_match_temp_161  #1315 (line in Coconut source)
                _coconut_match_set_name_p = _coconut_match_temp_162  #1315 (line in Coconut source)
                if not _coconut_match_kwargs:  #1315 (line in Coconut source)
                    _coconut_match_check_35 = True  #1315 (line in Coconut source)
            if _coconut_match_check_35:  #1315 (line in Coconut source)
                n = _coconut_match_set_name_n  #1315 (line in Coconut source)
                p = _coconut_match_set_name_p  #1315 (line in Coconut source)

                return _coconut_tail_call_of(_made_of)((p,), _C.skipCount(n, _parser(p)))  #1315 (line in Coconut source)



        if _coconut_match_check_35 is False:  #1309 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def skipCount', _coconut_match_args, _coconut_match_kwargs)  #1309 (line in Coconut source)




if TYPE_CHECKING:  #1318 (line in Coconut source)
    _coconut_typevar_B_8 = _coconut.typing.TypeVar("_coconut_typevar_B_8", infer_variance=True)  #1318 (line in Coconut source)
    @_coconut.typing.overload  #1318 (line in Coconut source)
    @_coconut_tco  #1318 (line in Coconut source)
    def skipManyTill(p: Parsec[T.Any], end: Parsec[_coconut_typevar_B_8]) -> Parsec[_coconut_typevar_B_8]:  #1318 (line in Coconut source)
        """
    skipManyTill :: Parsec e s a -> Parsec e s end -> Parsec e s end
    -- p until end succeeds, giving end's result
    """  #1318 (line in Coconut source)

        return _made_of((p, end), _C.skipManyTill(_parser(p), _parser(end)))  #1325 (line in Coconut source)


    @_coconut.typing.overload  #1318 (line in Coconut source)
    @_coconut_tco  #1318 (line in Coconut source)
    def skipManyTill(p: T.Any, end: T.Any) -> T.Any:  #1318 (line in Coconut source)
        """
    skipManyTill :: Parsec e s a -> Parsec e s end -> Parsec e s end
    -- p until end succeeds, giving end's result
    """  #1318 (line in Coconut source)

        return _made_of((p, end), _C.skipManyTill(_parser(p), _parser(end)))  #1325 (line in Coconut source)


    @_coconut_tco  #1318 (line in Coconut source)
    def skipManyTill(*_coconut_args: _coconut.typing.Any, **_coconut_kwargs: _coconut.typing.Any):  #1318 (line in Coconut source)
        """
    skipManyTill :: Parsec e s a -> Parsec e s end -> Parsec e s end
    -- p until end succeeds, giving end's result
    """  #1318 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #1318 (line in Coconut source)
else:  #1318 (line in Coconut source)
    @_coconut_tco  #1318 (line in Coconut source)
    @_coconut_match_params('0 p, end')  #1318 (line in Coconut source)
    def skipManyTill(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #1318 (line in Coconut source)
        """
    skipManyTill :: Parsec e s a -> Parsec e s end -> Parsec e s end
    -- p until end succeeds, giving end's result
    """  #1318 (line in Coconut source)

        _coconut_match_check_36 = False  # type: _coconut.bool  #1318 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #1318 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #1318 (line in Coconut source)
        if not _coconut_match_check_36:  #1325 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("p" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("end" in _coconut_match_kwargs)):  #1325 (line in Coconut source)
                _coconut_match_temp_163 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("p")  #1325 (line in Coconut source)
                _coconut_match_temp_164 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("end")  #1325 (line in Coconut source)
                _coconut_match_set_name_p = _coconut_match_temp_163  #1325 (line in Coconut source)
                _coconut_match_set_name_end = _coconut_match_temp_164  #1325 (line in Coconut source)
                if not _coconut_match_kwargs:  #1325 (line in Coconut source)
                    _coconut_match_check_36 = True  #1325 (line in Coconut source)
            if _coconut_match_check_36:  #1325 (line in Coconut source)
                p = _coconut_match_set_name_p  #1325 (line in Coconut source)
                end = _coconut_match_set_name_end  #1325 (line in Coconut source)

                return _coconut_tail_call_of(_made_of)((p, end), _C.skipManyTill(_parser(p), _parser(end)))  #1325 (line in Coconut source)



        if _coconut_match_check_36 is False:  #1318 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def skipManyTill[B]', _coconut_match_args, _coconut_match_kwargs)  #1318 (line in Coconut source)




if TYPE_CHECKING:  #1328 (line in Coconut source)
    _coconut_typevar_B_9 = _coconut.typing.TypeVar("_coconut_typevar_B_9", infer_variance=True)  #1328 (line in Coconut source)
    @_coconut.typing.overload  #1328 (line in Coconut source)
    @_coconut_tco  #1328 (line in Coconut source)
    def skipSomeTill(p: Parsec[T.Any], end: Parsec[_coconut_typevar_B_9]) -> Parsec[_coconut_typevar_B_9]:  #1328 (line in Coconut source)
        """
    skipSomeTill :: Parsec e s a -> Parsec e s end -> Parsec e s end
    """  #1328 (line in Coconut source)

        return _made_of((p, end), _C.skipSomeTill(_parser(p), _parser(end)))  #1334 (line in Coconut source)


    @_coconut.typing.overload  #1328 (line in Coconut source)
    @_coconut_tco  #1328 (line in Coconut source)
    def skipSomeTill(p: T.Any, end: T.Any) -> T.Any:  #1328 (line in Coconut source)
        """
    skipSomeTill :: Parsec e s a -> Parsec e s end -> Parsec e s end
    """  #1328 (line in Coconut source)

        return _made_of((p, end), _C.skipSomeTill(_parser(p), _parser(end)))  #1334 (line in Coconut source)


    @_coconut_tco  #1328 (line in Coconut source)
    def skipSomeTill(*_coconut_args: _coconut.typing.Any, **_coconut_kwargs: _coconut.typing.Any):  #1328 (line in Coconut source)
        """
    skipSomeTill :: Parsec e s a -> Parsec e s end -> Parsec e s end
    """  #1328 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #1328 (line in Coconut source)
else:  #1328 (line in Coconut source)
    @_coconut_tco  #1328 (line in Coconut source)
    @_coconut_match_params('0 p, end')  #1328 (line in Coconut source)
    def skipSomeTill(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #1328 (line in Coconut source)
        """
    skipSomeTill :: Parsec e s a -> Parsec e s end -> Parsec e s end
    """  #1328 (line in Coconut source)

        _coconut_match_check_37 = False  # type: _coconut.bool  #1328 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #1328 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #1328 (line in Coconut source)
        if not _coconut_match_check_37:  #1334 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("p" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("end" in _coconut_match_kwargs)):  #1334 (line in Coconut source)
                _coconut_match_temp_165 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("p")  #1334 (line in Coconut source)
                _coconut_match_temp_166 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("end")  #1334 (line in Coconut source)
                _coconut_match_set_name_p = _coconut_match_temp_165  #1334 (line in Coconut source)
                _coconut_match_set_name_end = _coconut_match_temp_166  #1334 (line in Coconut source)
                if not _coconut_match_kwargs:  #1334 (line in Coconut source)
                    _coconut_match_check_37 = True  #1334 (line in Coconut source)
            if _coconut_match_check_37:  #1334 (line in Coconut source)
                p = _coconut_match_set_name_p  #1334 (line in Coconut source)
                end = _coconut_match_set_name_end  #1334 (line in Coconut source)

                return _coconut_tail_call_of(_made_of)((p, end), _C.skipSomeTill(_parser(p), _parser(end)))  #1334 (line in Coconut source)



        if _coconut_match_check_37 is False:  #1328 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def skipSomeTill[B]', _coconut_match_args, _coconut_match_kwargs)  #1328 (line in Coconut source)




__all__ = [  #1337 (line in Coconut source)
    "tokens",  #1338 (line in Coconut source)
    "Parsec",  #1339 (line in Coconut source)
    "asParsec",  #1340 (line in Coconut source)
    "lazy",  #1341 (line in Coconut source)
    "runParser",  #1342 (line in Coconut source)
    "parse",  #1343 (line in Coconut source)
    "runParser_",  #1344 (line in Coconut source)
    "parseMaybe",  #1345 (line in Coconut source)
    "parseTest",  #1346 (line in Coconut source)
    "parseError",  #1347 (line in Coconut source)
    "failure",  #1348 (line in Coconut source)
    "fancyFailure",  #1349 (line in Coconut source)
    "unexpected",  #1350 (line in Coconut source)
    "customFailure",  #1351 (line in Coconut source)
    "region",  #1352 (line in Coconut source)
    "registerParseError",  #1353 (line in Coconut source)
    "registerFailure",  #1354 (line in Coconut source)
    "registerFancyFailure",  #1355 (line in Coconut source)
    "label",  #1356 (line in Coconut source)
    "hidden",  #1357 (line in Coconut source)
    "try_",  #1358 (line in Coconut source)
    "lookAhead",  #1359 (line in Coconut source)
    "notFollowedBy",  #1360 (line in Coconut source)
    "withRecovery",  #1361 (line in Coconut source)
    "observing",  #1362 (line in Coconut source)
    "eof",  #1363 (line in Coconut source)
    "token",  #1364 (line in Coconut source)
    "satisfy",  #1365 (line in Coconut source)
    "single",  #1366 (line in Coconut source)
    "anySingle",  #1367 (line in Coconut source)
    "anySingleBut",  #1368 (line in Coconut source)
    "oneOf",  #1369 (line in Coconut source)
    "noneOf",  #1370 (line in Coconut source)
    "chunk",  #1371 (line in Coconut source)
    "takeWhileP",  #1372 (line in Coconut source)
    "takeWhile1P",  #1373 (line in Coconut source)
    "scanned",  #1374 (line in Coconut source)
    "takeP",  #1375 (line in Coconut source)
    "takeRest",  #1376 (line in Coconut source)
    "atEnd",  #1377 (line in Coconut source)
    "getParserState",  #1378 (line in Coconut source)
    "getInput",  #1379 (line in Coconut source)
    "getOffset",  #1380 (line in Coconut source)
    "getSourcePos",  #1381 (line in Coconut source)
    "updateParserState",  #1382 (line in Coconut source)
    "setParserState",  #1383 (line in Coconut source)
    "setInput",  #1384 (line in Coconut source)
    "setOffset",  #1385 (line in Coconut source)
    "match_",  #1386 (line in Coconut source)
    "many",  #1387 (line in Coconut source)
    "some",  #1388 (line in Coconut source)
    "optional",  #1389 (line in Coconut source)
    "option",  #1390 (line in Coconut source)
    "choice",  #1391 (line in Coconut source)
    "between",  #1392 (line in Coconut source)
    "eitherP",  #1393 (line in Coconut source)
    "count",  #1394 (line in Coconut source)
    "count_",  #1395 (line in Coconut source)
    "sepBy",  #1396 (line in Coconut source)
    "sepBy1",  #1397 (line in Coconut source)
    "endBy",  #1398 (line in Coconut source)
    "endBy1",  #1399 (line in Coconut source)
    "sepEndBy",  #1400 (line in Coconut source)
    "sepEndBy1",  #1401 (line in Coconut source)
    "manyTill",  #1402 (line in Coconut source)
    "manyTill_",  #1403 (line in Coconut source)
    "someTill",  #1404 (line in Coconut source)
    "someTill_",  #1405 (line in Coconut source)
    "skipMany",  #1406 (line in Coconut source)
    "skipSome",  #1407 (line in Coconut source)
    "skipCount",  #1408 (line in Coconut source)
    "skipManyTill",  #1409 (line in Coconut source)
    "skipSomeTill", "_coconut_op_U3c_U3f_U3e"]  #1410 (line in Coconut source)

__all__.extend(_Pos.__all__)  # NOQA (re-exported; pyright reads this form)  #1414 (line in Coconut source)
__all__.extend(_State_.__all__)  # NOQA  #1415 (line in Coconut source)
__all__.extend(_Stream.__all__)  # NOQA  #1416 (line in Coconut source)
__all__.extend(_Error_.__all__)  # NOQA  #1417 (line in Coconut source)
