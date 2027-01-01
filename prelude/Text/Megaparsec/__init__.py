#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x47f93541

# Compiled with Coconut version 3.4.0-post_dev142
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
    _coconut_header_info = ('3.4.0-post_dev142', '39', True)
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
    from __coconut__ import TYPE_CHECKING, Expected, reduce, takewhile, dropwhile, tee, makedata, derive_data_methods, consume, process_map, thread_map, addpattern, recursive_generator, starmap, reiterable, scan, groupsof, memoize, zip_longest, override, flatten, ident, call, safe_call, flip, const, lift, lift_apart, all_equal, collectby, mapreduce, multi_enumerate, cartesian_product, multiset, frozendict, sentinel, cycle, iterate, unfold, windowsof, and_then, and_then_await, async_map, py_bytes, py_chr, py_dict, py_hex, py_input, py_int, py_map, py_object, py_oct, py_open, py_print, py_range, py_str, py_super, py_zip, py_filter, py_reversed, py_enumerate, py_repr, py_breakpoint, py_min, py_max, py_sum, py_pow, py_round, py_isinstance, py_issubclass, MatchError, CoconutWarning, MYPY, enumerate, filter, isinstance, issubclass, map, max, min, reversed, zip, concurrent_map, datamaker, of, parallel_map, prepattern, recursive_iterator  # pyright: ignore[reportAssignmentType, reportWildcardImportFromLibrary]
else:
    from __coconut__ import *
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
    _Reply: _coconut.typing.TypeAlias = _Ok | _Failed  #106 (line in Coconut source)
else:  #106 (line in Coconut source)
    _coconut_union__Reply.__union_variants__ = (_Ok, _Failed)  #106 (line in Coconut source)
    _coconut_union__Reply.__union__ = _coconut_union__Reply  #106 (line in Coconut source)
    _Reply = _coconut_union__Reply  #106 (line in Coconut source)

_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #111 (line in Coconut source)
_coconut_typevar_B_0 = _coconut.typing.TypeVar("_coconut_typevar_B_0", infer_variance=True)  #142 (line in Coconut source)
_coconut_typevar_B_1 = _coconut.typing.TypeVar("_coconut_typevar_B_1", infer_variance=True)  #149 (line in Coconut source)
_coconut_typevar_B_2 = _coconut.typing.TypeVar("_coconut_typevar_B_2", infer_variance=True)  #152 (line in Coconut source)
if TYPE_CHECKING:  #111 (line in Coconut source)
    class _coconut_type_first_Parsec(_coconut.type_first['Parsec']): pass  # pyright: ignore[reportMissingTypeArgument]  #111 (line in Coconut source)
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


    def __alt__(self: _coconut.typing.Union[_Prim[_coconut_typevar_A_0], _Pure[_coconut_typevar_A_0], _Lazy[_coconut_typevar_A_0], _Map[_coconut_typevar_A_0], _Bind[_coconut_typevar_A_0], _Alt[_coconut_typevar_A_0], _Many[_coconut_typevar_A_0], _Try[_coconut_typevar_A_0], _Label[_coconut_typevar_A_0], _LookAhead[_coconut_typevar_A_0], _NotFollowedBy[_coconut_typevar_A_0], _Recover[_coconut_typevar_A_0], _Observe[_coconut_typevar_A_0], _Watch[_coconut_typevar_A_0]], other: Parsec[_coconut_typevar_B_2]) -> Parsec[_coconut.Union[_coconut_typevar_A_0, _coconut_typevar_B_2]]:  # pyright: ignore[reportGeneralTypeIssues]  #152 (line in Coconut source)
        _coconut_where_p_1 = _parser(other)  #157 (line in Coconut source)

        return (_Alt(self, T.cast(T.Any, _coconut_where_p_1)) if  #153 (line in Coconut source)
            (isinstance)(_coconut_where_p_1, Liftable)  #154 (line in Coconut source)
            else T.cast(T.Any, _A.alt(self.generalize(), _coconut_where_p_1)))  #155 (line in Coconut source)


    def __many__(self: _coconut.typing.Union[_Prim[_coconut_typevar_A_0], _Pure[_coconut_typevar_A_0], _Lazy[_coconut_typevar_A_0], _Map[_coconut_typevar_A_0], _Bind[_coconut_typevar_A_0], _Alt[_coconut_typevar_A_0], _Many[_coconut_typevar_A_0], _Try[_coconut_typevar_A_0], _Label[_coconut_typevar_A_0], _LookAhead[_coconut_typevar_A_0], _NotFollowedBy[_coconut_typevar_A_0], _Recover[_coconut_typevar_A_0], _Observe[_coconut_typevar_A_0], _Watch[_coconut_typevar_A_0]]) -> Parsec:  # pyright: ignore[reportGeneralTypeIssues]  #159 (line in Coconut source)
        return _Many(self)  #159 (line in Coconut source)


    @_coconut_tco  #161 (line in Coconut source)
    def __some__(self: _coconut.typing.Union[_Prim[_coconut_typevar_A_0], _Pure[_coconut_typevar_A_0], _Lazy[_coconut_typevar_A_0], _Map[_coconut_typevar_A_0], _Bind[_coconut_typevar_A_0], _Alt[_coconut_typevar_A_0], _Many[_coconut_typevar_A_0], _Try[_coconut_typevar_A_0], _Label[_coconut_typevar_A_0], _LookAhead[_coconut_typevar_A_0], _NotFollowedBy[_coconut_typevar_A_0], _Recover[_coconut_typevar_A_0], _Observe[_coconut_typevar_A_0], _Watch[_coconut_typevar_A_0]]) -> Parsec:  # pyright: ignore[reportGeneralTypeIssues]  #161 (line in Coconut source)
        return _coconut_tail_call_of(some)(self)  #161 (line in Coconut source)


    @_coconut_tco  #163 (line in Coconut source)
    def __within__(self: _coconut.typing.Union[_Prim[_coconut_typevar_A_0], _Pure[_coconut_typevar_A_0], _Lazy[_coconut_typevar_A_0], _Map[_coconut_typevar_A_0], _Bind[_coconut_typevar_A_0], _Alt[_coconut_typevar_A_0], _Many[_coconut_typevar_A_0], _Try[_coconut_typevar_A_0], _Label[_coconut_typevar_A_0], _LookAhead[_coconut_typevar_A_0], _NotFollowedBy[_coconut_typevar_A_0], _Recover[_coconut_typevar_A_0], _Observe[_coconut_typevar_A_0], _Watch[_coconut_typevar_A_0]], example: T.Any) -> T.Any:  # pyright: ignore[reportGeneralTypeIssues]  #163 (line in Coconut source)
        if _is_open((self, ())):  #164 (line in Coconut source)
            return _coconut_tail_call_of(_within)(self, example)  #164 (line in Coconut source)
        return _coconut_tail_call_of(lift_whole)(self, example)  #164 (line in Coconut source)


    def __repr__(self: _coconut.typing.Union[_Prim[_coconut_typevar_A_0], _Pure[_coconut_typevar_A_0], _Lazy[_coconut_typevar_A_0], _Map[_coconut_typevar_A_0], _Bind[_coconut_typevar_A_0], _Alt[_coconut_typevar_A_0], _Many[_coconut_typevar_A_0], _Try[_coconut_typevar_A_0], _Label[_coconut_typevar_A_0], _LookAhead[_coconut_typevar_A_0], _NotFollowedBy[_coconut_typevar_A_0], _Recover[_coconut_typevar_A_0], _Observe[_coconut_typevar_A_0], _Watch[_coconut_typevar_A_0]]) -> str:  # pyright: ignore[reportGeneralTypeIssues]  #166 (line in Coconut source)
        return "<Parsec>"  #166 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #111 (line in Coconut source)
if not TYPE_CHECKING: _coconut_union_Parsec = _coconut.class_named(_coconut_py_str('Parsec'))(_coconut_union_Parsec)  #111 (line in Coconut source)
if TYPE_CHECKING:  #116 (line in Coconut source)
    class _coconut_data_tuple__Prim(_coconut.typing.Tuple['_coconut.typing.Callable[[_St, int], _Reply]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_0]):  #116 (line in Coconut source)
        pass  #116 (line in Coconut source)
    class _coconut_data_fields__Prim(_coconut_type_first_Parsec, _coconut_data_tuple__Prim[_coconut_typevar_A_0], _coconut.typing.Generic[_coconut_typevar_A_0]):  #116 (line in Coconut source)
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
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #116 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (run,) = _coconut.data_field_getters(1)  #116 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #116 (line in Coconut source)
        __reduce_ex__ = _coconut.object.__reduce_ex__  #116 (line in Coconut source)
        __reversed__ = _coconut.data_reversed  #116 (line in Coconut source)
        __iter_getitem__ = None  #116 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('run',))  #116 (line in Coconut source)
if TYPE_CHECKING:  #117 (line in Coconut source)
    class _coconut_data_tuple__Pure(_coconut.typing.Tuple['T.Any'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_0]):  #117 (line in Coconut source)
        pass  #117 (line in Coconut source)
    class _coconut_data_fields__Pure(_coconut_type_first_Parsec, _coconut_data_tuple__Pure[_coconut_typevar_A_0], _coconut.typing.Generic[_coconut_typevar_A_0]):  #117 (line in Coconut source)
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
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #117 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (x,) = _coconut.data_field_getters(1)  #117 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #117 (line in Coconut source)
        __reduce_ex__ = _coconut.object.__reduce_ex__  #117 (line in Coconut source)
        __reversed__ = _coconut.data_reversed  #117 (line in Coconut source)
        __iter_getitem__ = None  #117 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('x',))  #117 (line in Coconut source)
if TYPE_CHECKING:  #118 (line in Coconut source)
    class _coconut_data_tuple__Lazy(_coconut.typing.Tuple['_coconut.typing.Callable[[], T.Any]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_0]):  #118 (line in Coconut source)
        pass  #118 (line in Coconut source)
    class _coconut_data_fields__Lazy(_coconut_type_first_Parsec, _coconut_data_tuple__Lazy[_coconut_typevar_A_0], _coconut.typing.Generic[_coconut_typevar_A_0]):  #118 (line in Coconut source)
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
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #118 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (thunk,) = _coconut.data_field_getters(1)  #118 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #118 (line in Coconut source)
        __reduce_ex__ = _coconut.object.__reduce_ex__  #118 (line in Coconut source)
        __reversed__ = _coconut.data_reversed  #118 (line in Coconut source)
        __iter_getitem__ = None  #118 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('thunk',))  #118 (line in Coconut source)
if TYPE_CHECKING:  #119 (line in Coconut source)
    class _coconut_data_tuple__Map(_coconut.typing.Tuple['Parsec', '_coconut.typing.Callable[[T.Any], T.Any]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_0]):  #119 (line in Coconut source)
        pass  #119 (line in Coconut source)
    class _coconut_data_fields__Map(_coconut_type_first_Parsec, _coconut_data_tuple__Map[_coconut_typevar_A_0], _coconut.typing.Generic[_coconut_typevar_A_0]):  #119 (line in Coconut source)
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
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #119 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (mapped, func,) = _coconut.data_field_getters(2)  #119 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #119 (line in Coconut source)
        __reduce_ex__ = _coconut.object.__reduce_ex__  #119 (line in Coconut source)
        __reversed__ = _coconut.data_reversed  #119 (line in Coconut source)
        __iter_getitem__ = None  #119 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('mapped', 'func'))  #119 (line in Coconut source)
# (made_of is the parsers that func's results are made from, if that's known)
if TYPE_CHECKING:  #121 (line in Coconut source)
    class _coconut_data_tuple__Bind(_coconut.typing.Tuple['Parsec', '_coconut.typing.Callable[[T.Any], T.Any]', '_coconut.typing.Optional[T.Tuple[T.Any, ...]]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_0]):  #121 (line in Coconut source)
        pass  #121 (line in Coconut source)
    class _coconut_data_fields__Bind(_coconut_type_first_Parsec, _coconut_data_tuple__Bind[_coconut_typevar_A_0], _coconut.typing.Generic[_coconut_typevar_A_0]):  #121 (line in Coconut source)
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
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #121 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (p, func, made_of,) = _coconut.data_field_getters(3)  #121 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #121 (line in Coconut source)
        __reduce_ex__ = _coconut.object.__reduce_ex__  #121 (line in Coconut source)
        __reversed__ = _coconut.data_reversed  #121 (line in Coconut source)
        __iter_getitem__ = None  #121 (line in Coconut source)
    def __new__(cls, p: Parsec, func: _coconut.typing.Callable[[T.Any], T.Any], made_of: _coconut.typing.Optional[T.Tuple[T.Any, ...]]=None) -> '_Bind[_coconut.typing.Any]':  #121 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (p, func, made_of))  #121 (line in Coconut source)
    if not TYPE_CHECKING:  #121 (line in Coconut source)
        _coconut_data_defaults = {2: __new__.__defaults__[0]}  #121 (line in Coconut source)
        _field_defaults = {"made_of": __new__.__defaults__[0]}  #121 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('p', 'func', 'made_of'))  #121 (line in Coconut source)
if TYPE_CHECKING:  #122 (line in Coconut source)
    class _coconut_data_tuple__Alt(_coconut.typing.Tuple[_coconut.typing.Union['Parsec', '_coconut_never_type_Parsec'], 'Parsec'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_0]):  #122 (line in Coconut source)
        pass  #122 (line in Coconut source)
    class _coconut_data_fields__Alt(_coconut_type_first_Parsec, _coconut_data_tuple__Alt[_coconut_typevar_A_0], _coconut.typing.Generic[_coconut_typevar_A_0]):  #122 (line in Coconut source)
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
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #122 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (left, right,) = _coconut.data_field_getters(2)  #122 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #122 (line in Coconut source)
        __reduce_ex__ = _coconut.object.__reduce_ex__  #122 (line in Coconut source)
        __reversed__ = _coconut.data_reversed  #122 (line in Coconut source)
        __iter_getitem__ = None  #122 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('left', 'right'))  #122 (line in Coconut source)
if TYPE_CHECKING:  #123 (line in Coconut source)
    class _coconut_data_tuple__Many(_coconut.typing.Tuple[_coconut.typing.Union['Parsec', '_coconut_never_type_Parsec']], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_0]):  #123 (line in Coconut source)
        pass  #123 (line in Coconut source)
    class _coconut_data_fields__Many(_coconut_type_first_Parsec, _coconut_data_tuple__Many[_coconut_typevar_A_0], _coconut.typing.Generic[_coconut_typevar_A_0]):  #123 (line in Coconut source)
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
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #123 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (repeated,) = _coconut.data_field_getters(1)  #123 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #123 (line in Coconut source)
        __reduce_ex__ = _coconut.object.__reduce_ex__  #123 (line in Coconut source)
        __reversed__ = _coconut.data_reversed  #123 (line in Coconut source)
        __iter_getitem__ = None  #123 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('repeated',))  #123 (line in Coconut source)
if TYPE_CHECKING:  #124 (line in Coconut source)
    class _coconut_data_tuple__Try(_coconut.typing.Tuple[_coconut.typing.Union['Parsec', '_coconut_never_type_Parsec']], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_0]):  #124 (line in Coconut source)
        pass  #124 (line in Coconut source)
    class _coconut_data_fields__Try(_coconut_type_first_Parsec, _coconut_data_tuple__Try[_coconut_typevar_A_0], _coconut.typing.Generic[_coconut_typevar_A_0]):  #124 (line in Coconut source)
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
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #124 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (inner,) = _coconut.data_field_getters(1)  #124 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #124 (line in Coconut source)
        __reduce_ex__ = _coconut.object.__reduce_ex__  #124 (line in Coconut source)
        __reversed__ = _coconut.data_reversed  #124 (line in Coconut source)
        __iter_getitem__ = None  #124 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('inner',))  #124 (line in Coconut source)
if TYPE_CHECKING:  #125 (line in Coconut source)
    class _coconut_data_tuple__Label(_coconut.typing.Tuple['Parsec', 'str'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_0]):  #125 (line in Coconut source)
        pass  #125 (line in Coconut source)
    class _coconut_data_fields__Label(_coconut_type_first_Parsec, _coconut_data_tuple__Label[_coconut_typevar_A_0], _coconut.typing.Generic[_coconut_typevar_A_0]):  #125 (line in Coconut source)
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
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #125 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (labelled, name,) = _coconut.data_field_getters(2)  #125 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #125 (line in Coconut source)
        __reduce_ex__ = _coconut.object.__reduce_ex__  #125 (line in Coconut source)
        __reversed__ = _coconut.data_reversed  #125 (line in Coconut source)
        __iter_getitem__ = None  #125 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('labelled', 'name'))  #125 (line in Coconut source)
if TYPE_CHECKING:  #126 (line in Coconut source)
    class _coconut_data_tuple__LookAhead(_coconut.typing.Tuple[_coconut.typing.Union['Parsec', '_coconut_never_type_Parsec']], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_0]):  #126 (line in Coconut source)
        pass  #126 (line in Coconut source)
    class _coconut_data_fields__LookAhead(_coconut_type_first_Parsec, _coconut_data_tuple__LookAhead[_coconut_typevar_A_0], _coconut.typing.Generic[_coconut_typevar_A_0]):  #126 (line in Coconut source)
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
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #126 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (ahead,) = _coconut.data_field_getters(1)  #126 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #126 (line in Coconut source)
        __reduce_ex__ = _coconut.object.__reduce_ex__  #126 (line in Coconut source)
        __reversed__ = _coconut.data_reversed  #126 (line in Coconut source)
        __iter_getitem__ = None  #126 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('ahead',))  #126 (line in Coconut source)
if TYPE_CHECKING:  #127 (line in Coconut source)
    class _coconut_data_tuple__NotFollowedBy(_coconut.typing.Tuple[_coconut.typing.Union['Parsec', '_coconut_never_type_Parsec']], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_0]):  #127 (line in Coconut source)
        pass  #127 (line in Coconut source)
    class _coconut_data_fields__NotFollowedBy(_coconut_type_first_Parsec, _coconut_data_tuple__NotFollowedBy[_coconut_typevar_A_0], _coconut.typing.Generic[_coconut_typevar_A_0]):  #127 (line in Coconut source)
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
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #127 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (unwanted,) = _coconut.data_field_getters(1)  #127 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #127 (line in Coconut source)
        __reduce_ex__ = _coconut.object.__reduce_ex__  #127 (line in Coconut source)
        __reversed__ = _coconut.data_reversed  #127 (line in Coconut source)
        __iter_getitem__ = None  #127 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('unwanted',))  #127 (line in Coconut source)
if TYPE_CHECKING:  #128 (line in Coconut source)
    class _coconut_data_tuple__Recover(_coconut.typing.Tuple['Parsec', '_coconut.typing.Callable[[ParseError], T.Any]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_0]):  #128 (line in Coconut source)
        pass  #128 (line in Coconut source)
    class _coconut_data_fields__Recover(_coconut_type_first_Parsec, _coconut_data_tuple__Recover[_coconut_typevar_A_0], _coconut.typing.Generic[_coconut_typevar_A_0]):  #128 (line in Coconut source)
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
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #128 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (risky, handler,) = _coconut.data_field_getters(2)  #128 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #128 (line in Coconut source)
        __reduce_ex__ = _coconut.object.__reduce_ex__  #128 (line in Coconut source)
        __reversed__ = _coconut.data_reversed  #128 (line in Coconut source)
        __iter_getitem__ = None  #128 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('risky', 'handler'))  #128 (line in Coconut source)
if TYPE_CHECKING:  #129 (line in Coconut source)
    class _coconut_data_tuple__Observe(_coconut.typing.Tuple[_coconut.typing.Union['Parsec', '_coconut_never_type_Parsec']], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_0]):  #129 (line in Coconut source)
        pass  #129 (line in Coconut source)
    class _coconut_data_fields__Observe(_coconut_type_first_Parsec, _coconut_data_tuple__Observe[_coconut_typevar_A_0], _coconut.typing.Generic[_coconut_typevar_A_0]):  #129 (line in Coconut source)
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
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #129 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (observed,) = _coconut.data_field_getters(1)  #129 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #129 (line in Coconut source)
        __reduce_ex__ = _coconut.object.__reduce_ex__  #129 (line in Coconut source)
        __reversed__ = _coconut.data_reversed  #129 (line in Coconut source)
        __iter_getitem__ = None  #129 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('observed',))  #129 (line in Coconut source)
if TYPE_CHECKING:  #130 (line in Coconut source)
    class _coconut_data_tuple__Watch(_coconut.typing.Tuple['Parsec', '_coconut.typing.Callable[[_St, int, _Reply], T.Any]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_0]):  #130 (line in Coconut source)
        pass  #130 (line in Coconut source)
    class _coconut_data_fields__Watch(_coconut_type_first_Parsec, _coconut_data_tuple__Watch[_coconut_typevar_A_0], _coconut.typing.Generic[_coconut_typevar_A_0]):  #130 (line in Coconut source)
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
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #130 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (watched, report,) = _coconut.data_field_getters(2)  #130 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #130 (line in Coconut source)
        __reduce_ex__ = _coconut.object.__reduce_ex__  #130 (line in Coconut source)
        __reversed__ = _coconut.data_reversed  #130 (line in Coconut source)
        __iter_getitem__ = None  #130 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('watched', 'report'))  #130 (line in Coconut source)

if TYPE_CHECKING:  #111 (line in Coconut source)
    _coconut_never_type_Parsec: _coconut.typing.TypeAlias = _coconut.Annotated[_coconut.typing.NoReturn, _coconut.type_first['_coconut.typing.Tuple[_coconut_data_tuple__Prim[_coconut.typing.Any], _coconut_data_tuple__Pure[_coconut.typing.Any], _coconut_data_tuple__Lazy[_coconut.typing.Any], _coconut_data_tuple__Map[_coconut.typing.Any], _coconut_data_tuple__Bind[_coconut.typing.Any], _coconut_data_tuple__Alt[_coconut.typing.Any], _coconut_data_tuple__Many[_coconut.typing.Any], _coconut_data_tuple__Try[_coconut.typing.Any], _coconut_data_tuple__Label[_coconut.typing.Any], _coconut_data_tuple__LookAhead[_coconut.typing.Any], _coconut_data_tuple__NotFollowedBy[_coconut.typing.Any], _coconut_data_tuple__Recover[_coconut.typing.Any], _coconut_data_tuple__Observe[_coconut.typing.Any], _coconut_data_tuple__Watch[_coconut.typing.Any]]']]  # pyright: ignore[reportMissingTypeArgument]  #111 (line in Coconut source)
    Parsec: _coconut.typing.TypeAlias = _coconut.typing.Union[_coconut_never_type_Parsec, _Prim[_coconut_typevar_A_0], _Pure[_coconut_typevar_A_0], _Lazy[_coconut_typevar_A_0], _Map[_coconut_typevar_A_0], _Bind[_coconut_typevar_A_0], _Alt[_coconut_typevar_A_0], _Many[_coconut_typevar_A_0], _Try[_coconut_typevar_A_0], _Label[_coconut_typevar_A_0], _LookAhead[_coconut_typevar_A_0], _NotFollowedBy[_coconut_typevar_A_0], _Recover[_coconut_typevar_A_0], _Observe[_coconut_typevar_A_0], _Watch[_coconut_typevar_A_0]]  #111 (line in Coconut source)
else:  #111 (line in Coconut source)
    _coconut_union_Parsec.__union_variants__ = (_Prim, _Pure, _Lazy, _Map, _Bind, _Alt, _Many, _Try, _Label, _LookAhead, _NotFollowedBy, _Recover, _Observe, _Watch)  #111 (line in Coconut source)
    _coconut_union_Parsec.__union__ = _coconut_union_Parsec  #111 (line in Coconut source)
    Parsec = _coconut_union_Parsec  #111 (line in Coconut source)

def _failed(  #169 (line in Coconut source)
    st: _St,  #170 (line in Coconut source)
    idx: int,  #171 (line in Coconut source)
    unexpected: Maybe[ErrorItem],  #172 (line in Coconut source)
    expected: _Hints  #173 (line in Coconut source)
    ) -> _Failed:  #174 (line in Coconut source)
    return _Failed(TrivialError(idx + st.shift, unexpected, expected), idx, st, False)  #175 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_failed)  #169 (line in Coconut source)


_zero: Parsec[T.Any] = _Prim(lambda st, idx: _failed(st, idx, nothing, _no_hints))  #178 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #178 (line in Coconut source)


_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #181 (line in Coconut source)

def asParsec(p: Parsec[_coconut_typevar_A_1]) -> Parsec[_coconut_typevar_A_1]:  #181 (line in Coconut source)
    """
    asParsec :: Parsec e s a -> Parsec e s a
    -- resolves placeholders like pure(x) and empty to Parsec
    """  #185 (line in Coconut source)
    resolved = p if (isinstance)(p, Liftable) else (asTypeOf)(p, _zero)  #186 (line in Coconut source)
    if not (isinstance)(resolved, Liftable):  #187 (line in Coconut source)
        raise TypeError(  #188 (line in Coconut source)
            f"expected a Parsec, but got {resolved!r} (to parse with an action of a monad transformer over "  #189 (line in Coconut source)
            + "Parsec, first run it, such as with runStateT)")  #190 (line in Coconut source)
    return resolved  #192 (line in Coconut source)


# Using parsers in a transformer over them (see base/parsers.coco):


if not TYPE_CHECKING: _coconut_lazy_annotate_def(asParsec)  #181 (line in Coconut source)


@_coconut_tco  #198 (line in Coconut source)
def _parser(p: T.Any) -> T.Any:  #198 (line in Coconut source)
    """p, which might be an action of a transformer over Parsec, or a placeholder for one."""  #199 (line in Coconut source)
    if is_simple(p):  #200 (line in Coconut source)
        return _coconut_tail_call_of(asParsec)(p)  #200 (line in Coconut source)
    return p  #200 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_parser)  #198 (line in Coconut source)


@_coconut_tco  #203 (line in Coconut source)
def _is_open(nodes: T.Any) -> bool:  #203 (line in Coconut source)
    """Whether any of some parsers (in a linked list) might give an action of a transformer when it runs."""  #204 (line in Coconut source)
    while True:  #203 (line in Coconut source)
        _coconut_case_match_to_0 = nodes  #204 (line in Coconut source)
        _coconut_case_match_check_0 = False  # type: _coconut.bool  #206 (line in Coconut source)
        if not TYPE_CHECKING:  #206 (line in Coconut source)
            _coconut_case_fact_0 = _coconut.len(_coconut_case_match_to_0) if (_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_case_match_to_0, "ndim", 1) != 0)) else -1  #206 (line in Coconut source)
        if TYPE_CHECKING or _coconut_case_fact_0 == 0:  #206 (line in Coconut source)
            if TYPE_CHECKING:  #206 (line in Coconut source)
                _coconut_case_match_to_0_orig = _coconut_case_match_to_0  #206 (line in Coconut source)
                _coconut.must_not_be_text(_coconut.matched_text((_coconut_case_match_to_0,)))  #206 (line in Coconut source)
            if ((_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_case_match_to_0, "ndim", 1) != 0))) and (_coconut.len(_coconut_case_match_to_0) == 0):  #206 (line in Coconut source)
                _coconut_case_match_check_0 = True  #206 (line in Coconut source)
            if _coconut_case_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list)) and _coconut.isinstance(_coconut_case_match_to_0, _coconut.str_like_types)):  #206 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case ()\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #206 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #206 (line in Coconut source)
            return False  #207 (line in Coconut source)
        if _coconut_case_match_check_0 is False:  #208 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_0 == 2:  #208 (line in Coconut source)
                if TYPE_CHECKING:  #208 (line in Coconut source)
                    _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #208 (line in Coconut source)
                    _coconut.must_not_be_text(_coconut.matched_text((_coconut_case_match_to_0,)))  #208 (line in Coconut source)
                    _coconut_match_set_name_rest = _coconut.unmatched  #208 (line in Coconut source)
                    _coconut_match_temp_0 = _coconut.unmatched  #208 (line in Coconut source)
                    rest = _coconut.unmatched  #208 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_case_match_to_0, "ndim", 1) != 0))) and (_coconut.len(_coconut_case_match_to_0) == 2):  #208 (line in Coconut source)
                    _coconut_match_temp_0 = _coconut_case_match_to_0[0]  #208 (line in Coconut source)
                    _coconut_match_set_name_rest = _coconut_case_match_to_0[1]  #208 (line in Coconut source)
                    _coconut_case_match_check_0 = True  #208 (line in Coconut source)
                if _coconut_case_match_check_0:  #208 (line in Coconut source)
                    _coconut_case_match_check_0 = False  #208 (line in Coconut source)
                    if not _coconut_case_match_check_0:  #208 (line in Coconut source)
                        if _coconut.isinstance(_coconut_match_temp_0, _Prim if TYPE_CHECKING or _coconut_type(_Prim) is _coconut_type else _coconut_checkable(_Prim)):  #208 (line in Coconut source)
                            _coconut_match_temp_1 = _coconut_match_data_fields(_coconut_match_temp_0, _Prim, '_Prim', 1)  #208 (line in Coconut source)
                            if _coconut_match_temp_1 is not None:  #208 (line in Coconut source)
                                _coconut_case_match_check_0 = True  #208 (line in Coconut source)

                    if not _coconut_case_match_check_0:  #208 (line in Coconut source)
                        _coconut_match_temp_2 = _coconut_match_temp_0  #208 (line in Coconut source)
                        if _coconut.isinstance(_coconut_match_temp_2, _Pure if TYPE_CHECKING or _coconut_type(_Pure) is _coconut_type else _coconut_checkable(_Pure)):  #208 (line in Coconut source)
                            _coconut_match_temp_3 = _coconut_match_data_fields(_coconut_match_temp_2, _Pure, '_Pure', 1)  #208 (line in Coconut source)
                            if _coconut_match_temp_3 is not None:  #208 (line in Coconut source)
                                _coconut_case_match_check_0 = True  #208 (line in Coconut source)

                if _coconut_case_match_check_0:  #208 (line in Coconut source)
                    rest = _coconut_match_set_name_rest  #208 (line in Coconut source)
                if _coconut_case_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list)) and _coconut.isinstance(_coconut_case_match_to_0, _coconut.str_like_types)):  #208 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case (_Prim(_) | _Pure(_), rest)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #208 (line in Coconut source)
            if _coconut_case_match_check_0 is True:  #208 (line in Coconut source)
                try:  #209 (line in Coconut source)
                    _coconut_tre_check_0 = _is_open is _coconut_recursive_func_0  #209 (line in Coconut source)
                except _coconut.NameError:  #209 (line in Coconut source)
                    _coconut_tre_check_0 = False  #209 (line in Coconut source)
                if not TYPE_CHECKING and _coconut_tre_check_0:  #209 (line in Coconut source)
                    (nodes,) = (rest,)  #209 (line in Coconut source)
                    continue  #209 (line in Coconut source)
                else:  #209 (line in Coconut source)
                    return _coconut_tail_call_of(_is_open)(rest)  #209 (line in Coconut source)

        if _coconut_case_match_check_0 is False:  #210 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_0 == 2:  #210 (line in Coconut source)
                if TYPE_CHECKING:  #210 (line in Coconut source)
                    _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #210 (line in Coconut source)
                    _coconut.must_not_be_text(_coconut.matched_text((_coconut_case_match_to_0,)))  #210 (line in Coconut source)
                    _coconut_match_set_name_p = _coconut.unmatched  #210 (line in Coconut source)
                    _coconut_match_set_name_made_of = _coconut.unmatched  #210 (line in Coconut source)
                    _coconut_match_set_name_rest = _coconut.unmatched  #210 (line in Coconut source)
                    p = _coconut.unmatched  #210 (line in Coconut source)
                    made_of = _coconut.unmatched  #210 (line in Coconut source)
                    rest = _coconut.unmatched  #210 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_case_match_to_0, "ndim", 1) != 0))) and (_coconut.len(_coconut_case_match_to_0) == 2):  #210 (line in Coconut source)
                    _coconut_match_temp_4 = _coconut_case_match_to_0[0]  #210 (line in Coconut source)
                    _coconut_match_set_name_rest = _coconut_case_match_to_0[1]  #210 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_4, _Bind if TYPE_CHECKING or _coconut_type(_Bind) is _coconut_type else _coconut_checkable(_Bind)):  #210 (line in Coconut source)
                        _coconut_match_temp_5 = _coconut_match_data_fields(_coconut_match_temp_4, _Bind, '_Bind', 3)  #210 (line in Coconut source)
                        if _coconut_match_temp_5 is not None:  #210 (line in Coconut source)
                            _coconut_match_set_name_p = _coconut_match_temp_5[0]  #210 (line in Coconut source)
                            _coconut_match_set_name_made_of = _coconut_match_temp_5[2]  #210 (line in Coconut source)
                            _coconut_case_match_check_0 = True  #210 (line in Coconut source)
                if _coconut_case_match_check_0:  #210 (line in Coconut source)
                    p = _coconut_match_set_name_p  #210 (line in Coconut source)
                    made_of = _coconut_match_set_name_made_of  #210 (line in Coconut source)
                    rest = _coconut_match_set_name_rest  #210 (line in Coconut source)
                if _coconut_case_match_check_0 and not (made_of is not None):  #210 (line in Coconut source)
                    _coconut_case_match_check_0 = False  #210 (line in Coconut source)
                    if not TYPE_CHECKING:  #210 (line in Coconut source)
                        _coconut_case_fact_0 = _coconut.len(_coconut_case_match_to_0) if (_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_case_match_to_0, "ndim", 1) != 0)) else -1  #210 (line in Coconut source)

                if _coconut_case_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list)) and _coconut.isinstance(_coconut_case_match_to_0, _coconut.str_like_types)):  #210 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case (_Bind(p, _, made_of), rest)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #210 (line in Coconut source)
            if _coconut_case_match_check_0 is True:  #210 (line in Coconut source)
                if TYPE_CHECKING:  #210 (line in Coconut source)
                    assert made_of is not None  #210 (line in Coconut source)
                return _coconut_tail_call_of(_is_open)((p, reduce(lambda acc, q: (q, acc), made_of, rest)))  #211 (line in Coconut source)
        if _coconut_case_match_check_0 is False:  #212 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_0 == 2:  #212 (line in Coconut source)
                if TYPE_CHECKING:  #212 (line in Coconut source)
                    _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #212 (line in Coconut source)
                    _coconut.must_not_be_text(_coconut.matched_text((_coconut_case_match_to_0,)))  #212 (line in Coconut source)
                    _coconut_match_set_name_left = _coconut.unmatched  #212 (line in Coconut source)
                    _coconut_match_set_name_right = _coconut.unmatched  #212 (line in Coconut source)
                    _coconut_match_set_name_rest = _coconut.unmatched  #212 (line in Coconut source)
                    left = _coconut.unmatched  #212 (line in Coconut source)
                    right = _coconut.unmatched  #212 (line in Coconut source)
                    rest = _coconut.unmatched  #212 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_case_match_to_0, "ndim", 1) != 0))) and (_coconut.len(_coconut_case_match_to_0) == 2):  #212 (line in Coconut source)
                    _coconut_match_temp_6 = _coconut_case_match_to_0[0]  #212 (line in Coconut source)
                    _coconut_match_set_name_rest = _coconut_case_match_to_0[1]  #212 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_6, _Alt if TYPE_CHECKING or _coconut_type(_Alt) is _coconut_type else _coconut_checkable(_Alt)):  #212 (line in Coconut source)
                        _coconut_match_temp_7 = _coconut_match_data_fields(_coconut_match_temp_6, _Alt, '_Alt', 2)  #212 (line in Coconut source)
                        if _coconut_match_temp_7 is not None:  #212 (line in Coconut source)
                            _coconut_match_set_name_left = _coconut_match_temp_7[0]  #212 (line in Coconut source)
                            _coconut_match_set_name_right = _coconut_match_temp_7[1]  #212 (line in Coconut source)
                            _coconut_case_match_check_0 = True  #212 (line in Coconut source)
                if _coconut_case_match_check_0:  #212 (line in Coconut source)
                    left = _coconut_match_set_name_left  #212 (line in Coconut source)
                    right = _coconut_match_set_name_right  #212 (line in Coconut source)
                    rest = _coconut_match_set_name_rest  #212 (line in Coconut source)
                if _coconut_case_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list)) and _coconut.isinstance(_coconut_case_match_to_0, _coconut.str_like_types)):  #212 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case (_Alt(left, right), rest)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #212 (line in Coconut source)
            if _coconut_case_match_check_0 is True:  #212 (line in Coconut source)
                return _coconut_tail_call_of(_is_open)((left, (right, rest)))  #213 (line in Coconut source)
        if _coconut_case_match_check_0 is False:  #214 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_0 == 2:  #214 (line in Coconut source)
                if TYPE_CHECKING:  #214 (line in Coconut source)
                    rest = _coconut_sentinel  #214 (line in Coconut source)
                    _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #214 (line in Coconut source)
                    _coconut.must_not_be_text(_coconut.matched_text((_coconut_case_match_to_0,)))  #214 (line in Coconut source)
                    _coconut_match_set_name_p = _coconut.unmatched  #214 (line in Coconut source)
                    _coconut_match_set_name_rest = _coconut.unmatched  #214 (line in Coconut source)
                    p = _coconut.unmatched  #214 (line in Coconut source)
                    rest = _coconut.unmatched  #214 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_case_match_to_0, "ndim", 1) != 0))) and (_coconut.len(_coconut_case_match_to_0) == 2):  #214 (line in Coconut source)
                    _coconut_match_temp_8 = _coconut_case_match_to_0[0]  #214 (line in Coconut source)
                    _coconut_match_set_name_rest = _coconut_case_match_to_0[1]  #214 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_8, _Map if TYPE_CHECKING or _coconut_type(_Map) is _coconut_type else _coconut_checkable(_Map)):  #214 (line in Coconut source)
                        _coconut_match_temp_9 = _coconut_match_data_fields(_coconut_match_temp_8, _Map, '_Map', 2)  #214 (line in Coconut source)
                        if _coconut_match_temp_9 is not None:  #214 (line in Coconut source)
                            _coconut_match_set_name_p = _coconut_match_temp_9[0]  #214 (line in Coconut source)
                            _coconut_case_match_check_0 = True  #214 (line in Coconut source)
                if _coconut_case_match_check_0:  #214 (line in Coconut source)
                    p = _coconut_match_set_name_p  #214 (line in Coconut source)
                    rest = _coconut_match_set_name_rest  #214 (line in Coconut source)
                if _coconut_case_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list)) and _coconut.isinstance(_coconut_case_match_to_0, _coconut.str_like_types)):  #214 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case (_Map(p, _), rest)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #214 (line in Coconut source)
            if _coconut_case_match_check_0 is True:  #214 (line in Coconut source)
                return _coconut_tail_call_of(_is_open)((p, rest))  #215 (line in Coconut source)
        if _coconut_case_match_check_0 is False:  #216 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_0 == 2:  #216 (line in Coconut source)
                if TYPE_CHECKING:  #216 (line in Coconut source)
                    p = rest = _coconut_sentinel  #216 (line in Coconut source)
                    _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #226 (line in Coconut source)
                    _coconut.must_not_be_text(_coconut.matched_text((_coconut_case_match_to_0,)))  #216 (line in Coconut source)
                    _coconut_match_set_name_rest = _coconut.unmatched  #216 (line in Coconut source)
                    _coconut_match_temp_10 = _coconut.unmatched  #216 (line in Coconut source)
                    _coconut_match_set_name_p = _coconut.unmatched  #216 (line in Coconut source)
                    rest = _coconut.unmatched  #226 (line in Coconut source)
                    p = _coconut.unmatched  #226 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_case_match_to_0, "ndim", 1) != 0))) and (_coconut.len(_coconut_case_match_to_0) == 2):  #216 (line in Coconut source)
                    _coconut_match_temp_10 = _coconut_case_match_to_0[0]  #216 (line in Coconut source)
                    _coconut_match_set_name_rest = _coconut_case_match_to_0[1]  #216 (line in Coconut source)
                    _coconut_case_match_check_0 = True  #216 (line in Coconut source)
                if _coconut_case_match_check_0:  #216 (line in Coconut source)
                    _coconut_case_match_check_0 = False  #216 (line in Coconut source)
                    if not _coconut_case_match_check_0:  #216 (line in Coconut source)
                        if _coconut.isinstance(_coconut_match_temp_10, _Many if TYPE_CHECKING or _coconut_type(_Many) is _coconut_type else _coconut_checkable(_Many)):  #216 (line in Coconut source)
                            _coconut_match_temp_11 = _coconut_match_data_fields(_coconut_match_temp_10, _Many, '_Many', 1)  #216 (line in Coconut source)
                            if _coconut_match_temp_11 is not None:  #216 (line in Coconut source)
                                _coconut_match_set_name_p = _coconut_match_temp_11[0]  #216 (line in Coconut source)
                                _coconut_case_match_check_0 = True  #216 (line in Coconut source)
                        if _coconut_case_match_check_0:  #216 (line in Coconut source)
                            p = _coconut_match_set_name_p  #216 (line in Coconut source)

                    if not _coconut_case_match_check_0:  #216 (line in Coconut source)
                        _coconut_match_temp_12 = _coconut_match_temp_10  #216 (line in Coconut source)
                        if _coconut.isinstance(_coconut_match_temp_12, _Try if TYPE_CHECKING or _coconut_type(_Try) is _coconut_type else _coconut_checkable(_Try)):  #216 (line in Coconut source)
                            _coconut_match_temp_13 = _coconut_match_data_fields(_coconut_match_temp_12, _Try, '_Try', 1)  #216 (line in Coconut source)
                            if _coconut_match_temp_13 is not None:  #216 (line in Coconut source)
                                _coconut_match_set_name_p = _coconut_match_temp_13[0]  #216 (line in Coconut source)
                                _coconut_case_match_check_0 = True  #216 (line in Coconut source)
                        if _coconut_case_match_check_0:  #216 (line in Coconut source)
                            p = _coconut_match_set_name_p  #216 (line in Coconut source)

                    if not _coconut_case_match_check_0:  #216 (line in Coconut source)
                        _coconut_match_temp_14 = _coconut_match_temp_10  #216 (line in Coconut source)
                        if _coconut.isinstance(_coconut_match_temp_14, _Label if TYPE_CHECKING or _coconut_type(_Label) is _coconut_type else _coconut_checkable(_Label)):  #216 (line in Coconut source)
                            _coconut_match_temp_15 = _coconut_match_data_fields(_coconut_match_temp_14, _Label, '_Label', 2)  #216 (line in Coconut source)
                            if _coconut_match_temp_15 is not None:  #216 (line in Coconut source)
                                _coconut_match_set_name_p = _coconut_match_temp_15[0]  #216 (line in Coconut source)
                                _coconut_case_match_check_0 = True  #216 (line in Coconut source)
                        if _coconut_case_match_check_0:  #216 (line in Coconut source)
                            p = _coconut_match_set_name_p  #216 (line in Coconut source)

                    if not _coconut_case_match_check_0:  #216 (line in Coconut source)
                        _coconut_match_temp_16 = _coconut_match_temp_10  #216 (line in Coconut source)
                        if _coconut.isinstance(_coconut_match_temp_16, _LookAhead if TYPE_CHECKING or _coconut_type(_LookAhead) is _coconut_type else _coconut_checkable(_LookAhead)):  #216 (line in Coconut source)
                            _coconut_match_temp_17 = _coconut_match_data_fields(_coconut_match_temp_16, _LookAhead, '_LookAhead', 1)  #216 (line in Coconut source)
                            if _coconut_match_temp_17 is not None:  #216 (line in Coconut source)
                                _coconut_match_set_name_p = _coconut_match_temp_17[0]  #216 (line in Coconut source)
                                _coconut_case_match_check_0 = True  #216 (line in Coconut source)
                        if _coconut_case_match_check_0:  #216 (line in Coconut source)
                            p = _coconut_match_set_name_p  #216 (line in Coconut source)

                    if not _coconut_case_match_check_0:  #216 (line in Coconut source)
                        _coconut_match_temp_18 = _coconut_match_temp_10  #216 (line in Coconut source)
                        if _coconut.isinstance(_coconut_match_temp_18, _NotFollowedBy if TYPE_CHECKING or _coconut_type(_NotFollowedBy) is _coconut_type else _coconut_checkable(_NotFollowedBy)):  #216 (line in Coconut source)
                            _coconut_match_temp_19 = _coconut_match_data_fields(_coconut_match_temp_18, _NotFollowedBy, '_NotFollowedBy', 1)  #216 (line in Coconut source)
                            if _coconut_match_temp_19 is not None:  #216 (line in Coconut source)
                                _coconut_match_set_name_p = _coconut_match_temp_19[0]  #216 (line in Coconut source)
                                _coconut_case_match_check_0 = True  #216 (line in Coconut source)
                        if _coconut_case_match_check_0:  #216 (line in Coconut source)
                            p = _coconut_match_set_name_p  #216 (line in Coconut source)

                    if not _coconut_case_match_check_0:  #216 (line in Coconut source)
                        _coconut_match_temp_20 = _coconut_match_temp_10  #216 (line in Coconut source)
                        if _coconut.isinstance(_coconut_match_temp_20, _Observe if TYPE_CHECKING or _coconut_type(_Observe) is _coconut_type else _coconut_checkable(_Observe)):  #216 (line in Coconut source)
                            _coconut_match_temp_21 = _coconut_match_data_fields(_coconut_match_temp_20, _Observe, '_Observe', 1)  #216 (line in Coconut source)
                            if _coconut_match_temp_21 is not None:  #216 (line in Coconut source)
                                _coconut_match_set_name_p = _coconut_match_temp_21[0]  #216 (line in Coconut source)
                                _coconut_case_match_check_0 = True  #216 (line in Coconut source)
                        if _coconut_case_match_check_0:  #216 (line in Coconut source)
                            p = _coconut_match_set_name_p  #216 (line in Coconut source)

                    if not _coconut_case_match_check_0:  #216 (line in Coconut source)
                        _coconut_match_temp_22 = _coconut_match_temp_10  #216 (line in Coconut source)
                        if _coconut.isinstance(_coconut_match_temp_22, _Watch if TYPE_CHECKING or _coconut_type(_Watch) is _coconut_type else _coconut_checkable(_Watch)):  #216 (line in Coconut source)
                            _coconut_match_temp_23 = _coconut_match_data_fields(_coconut_match_temp_22, _Watch, '_Watch', 2)  #216 (line in Coconut source)
                            if _coconut_match_temp_23 is not None:  #216 (line in Coconut source)
                                _coconut_match_set_name_p = _coconut_match_temp_23[0]  #216 (line in Coconut source)
                                _coconut_case_match_check_0 = True  #216 (line in Coconut source)
                        if _coconut_case_match_check_0:  #216 (line in Coconut source)
                            p = _coconut_match_set_name_p  #216 (line in Coconut source)

                if _coconut_case_match_check_0:  #216 (line in Coconut source)
                    rest = _coconut_match_set_name_rest  #216 (line in Coconut source)
                if _coconut_case_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list)) and _coconut.isinstance(_coconut_case_match_to_0, _coconut.str_like_types)):  #216 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case ((_Many(p) | _Try(p) | _Label(p, _) | _LookAhead(p) | _NotFollowedBy(p) | _Observe(p) | _Watch(p, _)), rest)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #216 (line in Coconut source)
            if _coconut_case_match_check_0 is True:  #216 (line in Coconut source)
                return _coconut_tail_call_of(_is_open)((p, rest))  #228 (line in Coconut source)
        if _coconut_case_match_check_0 is False:  #229 (line in Coconut source)
            if TYPE_CHECKING:  #229 (line in Coconut source)
                rest = p = _coconut_sentinel  #229 (line in Coconut source)
            return True  #230 (line in Coconut source)
        return None  #203 (line in Coconut source)

_coconut_recursive_func_0 = _is_open  #203 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_is_open)  #203 (line in Coconut source)


@_coconut_tco  #233 (line in Coconut source)
def _within(node: Parsec, example: T.Any) -> T.Any:  #233 (line in Coconut source)
    """An open parser as an action of a transformer (that example is an action of)."""  #234 (line in Coconut source)
    inside = lambda p: (asTypeOf)(p, example)  #235 (line in Coconut source)
    _coconut_case_match_to_1 = node  #236 (line in Coconut source)
    _coconut_case_match_check_1 = False  # type: _coconut.bool  #237 (line in Coconut source)
    if TYPE_CHECKING:  #237 (line in Coconut source)
        _coconut_case_match_to_1_orig = _coconut_case_match_to_1  #237 (line in Coconut source)
        _coconut_match_set_name_p = _coconut.unmatched  #237 (line in Coconut source)
        _coconut_match_set_name_func = _coconut.unmatched  #237 (line in Coconut source)
        p = _coconut.unmatched  #237 (line in Coconut source)
        func = _coconut.unmatched  #237 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_1, _Bind if TYPE_CHECKING or _coconut_type(_Bind) is _coconut_type else _coconut_checkable(_Bind)):  #237 (line in Coconut source)
        _coconut_match_temp_24 = _coconut_match_data_fields(_coconut_case_match_to_1, _Bind, '_Bind', 3)  #237 (line in Coconut source)
        if _coconut_match_temp_24 is not None:  #237 (line in Coconut source)
            _coconut_match_set_name_p = _coconut_match_temp_24[0]  #237 (line in Coconut source)
            _coconut_match_set_name_func = _coconut_match_temp_24[1]  #237 (line in Coconut source)
            _coconut_case_match_check_1 = True  #237 (line in Coconut source)
    if _coconut_case_match_check_1:  #237 (line in Coconut source)
        p = _coconut_match_set_name_p  #237 (line in Coconut source)
        func = _coconut_match_set_name_func  #237 (line in Coconut source)
    if _coconut_case_match_check_1 is True:  #237 (line in Coconut source)
        return _coconut_tail_call_of((bind))(inside(p), func)  #237 (line in Coconut source)
    if _coconut_case_match_check_1 is False:  #238 (line in Coconut source)
        if TYPE_CHECKING:  #238 (line in Coconut source)
            _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #238 (line in Coconut source)
            _coconut_match_set_name_p = _coconut.unmatched  #238 (line in Coconut source)
            _coconut_match_set_name_func = _coconut.unmatched  #238 (line in Coconut source)
            p = _coconut.unmatched  #238 (line in Coconut source)
            func = _coconut.unmatched  #238 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_1, _Map if TYPE_CHECKING or _coconut_type(_Map) is _coconut_type else _coconut_checkable(_Map)):  #238 (line in Coconut source)
            _coconut_match_temp_25 = _coconut_match_data_fields(_coconut_case_match_to_1, _Map, '_Map', 2)  #238 (line in Coconut source)
            if _coconut_match_temp_25 is not None:  #238 (line in Coconut source)
                _coconut_match_set_name_p = _coconut_match_temp_25[0]  #238 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_match_temp_25[1]  #238 (line in Coconut source)
                _coconut_case_match_check_1 = True  #238 (line in Coconut source)
        if _coconut_case_match_check_1:  #238 (line in Coconut source)
            p = _coconut_match_set_name_p  #238 (line in Coconut source)
            func = _coconut_match_set_name_func  #238 (line in Coconut source)
        if _coconut_case_match_check_1 is True:  #238 (line in Coconut source)
            return _coconut_tail_call_of((fmap))(func, inside(p))  #238 (line in Coconut source)
    if _coconut_case_match_check_1 is False:  #239 (line in Coconut source)
        if TYPE_CHECKING:  #239 (line in Coconut source)
            _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #239 (line in Coconut source)
            _coconut_match_set_name_left = _coconut.unmatched  #239 (line in Coconut source)
            _coconut_match_set_name_right = _coconut.unmatched  #239 (line in Coconut source)
            left = _coconut.unmatched  #239 (line in Coconut source)
            right = _coconut.unmatched  #239 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_1, _Alt if TYPE_CHECKING or _coconut_type(_Alt) is _coconut_type else _coconut_checkable(_Alt)):  #239 (line in Coconut source)
            _coconut_match_temp_26 = _coconut_match_data_fields(_coconut_case_match_to_1, _Alt, '_Alt', 2)  #239 (line in Coconut source)
            if _coconut_match_temp_26 is not None:  #239 (line in Coconut source)
                _coconut_match_set_name_left = _coconut_match_temp_26[0]  #239 (line in Coconut source)
                _coconut_match_set_name_right = _coconut_match_temp_26[1]  #239 (line in Coconut source)
                _coconut_case_match_check_1 = True  #239 (line in Coconut source)
        if _coconut_case_match_check_1:  #239 (line in Coconut source)
            left = _coconut_match_set_name_left  #239 (line in Coconut source)
            right = _coconut_match_set_name_right  #239 (line in Coconut source)
        if _coconut_case_match_check_1 is True:  #239 (line in Coconut source)
            return _coconut_tail_call_of((_A.alt))(inside(left), inside(right))  #239 (line in Coconut source)
    if _coconut_case_match_check_1 is False:  #240 (line in Coconut source)
        if TYPE_CHECKING:  #240 (line in Coconut source)
            _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #240 (line in Coconut source)
            _coconut_match_set_name_thunk = _coconut.unmatched  #240 (line in Coconut source)
            thunk = _coconut.unmatched  #240 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_1, _Lazy if TYPE_CHECKING or _coconut_type(_Lazy) is _coconut_type else _coconut_checkable(_Lazy)):  #240 (line in Coconut source)
            _coconut_match_temp_27 = _coconut_match_data_fields(_coconut_case_match_to_1, _Lazy, '_Lazy', 1)  #240 (line in Coconut source)
            if _coconut_match_temp_27 is not None:  #240 (line in Coconut source)
                _coconut_match_set_name_thunk = _coconut_match_temp_27[0]  #240 (line in Coconut source)
                _coconut_case_match_check_1 = True  #240 (line in Coconut source)
        if _coconut_case_match_check_1:  #240 (line in Coconut source)
            thunk = _coconut_match_set_name_thunk  #240 (line in Coconut source)
        if _coconut_case_match_check_1 is True:  #240 (line in Coconut source)
            return _coconut_tail_call_of(inside)(control(lambda run: _Lazy(lambda: run(thunk()))))  #240 (line in Coconut source)
    if _coconut_case_match_check_1 is False:  #241 (line in Coconut source)
        if TYPE_CHECKING:  #241 (line in Coconut source)
            _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #241 (line in Coconut source)
            _coconut_match_set_name_p = _coconut.unmatched  #241 (line in Coconut source)
            p = _coconut.unmatched  #241 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_1, _Many if TYPE_CHECKING or _coconut_type(_Many) is _coconut_type else _coconut_checkable(_Many)):  #241 (line in Coconut source)
            _coconut_match_temp_28 = _coconut_match_data_fields(_coconut_case_match_to_1, _Many, '_Many', 1)  #241 (line in Coconut source)
            if _coconut_match_temp_28 is not None:  #241 (line in Coconut source)
                _coconut_match_set_name_p = _coconut_match_temp_28[0]  #241 (line in Coconut source)
                _coconut_case_match_check_1 = True  #241 (line in Coconut source)
        if _coconut_case_match_check_1:  #241 (line in Coconut source)
            p = _coconut_match_set_name_p  #241 (line in Coconut source)
        if _coconut_case_match_check_1 is True:  #241 (line in Coconut source)
            return _coconut_tail_call_of(_A.many)(inside(p))  #241 (line in Coconut source)
    if _coconut_case_match_check_1 is False:  #242 (line in Coconut source)
        if TYPE_CHECKING:  #242 (line in Coconut source)
            _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #242 (line in Coconut source)
            _coconut_match_set_name_p = _coconut.unmatched  #242 (line in Coconut source)
            p = _coconut.unmatched  #242 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_1, _Try if TYPE_CHECKING or _coconut_type(_Try) is _coconut_type else _coconut_checkable(_Try)):  #242 (line in Coconut source)
            _coconut_match_temp_29 = _coconut_match_data_fields(_coconut_case_match_to_1, _Try, '_Try', 1)  #242 (line in Coconut source)
            if _coconut_match_temp_29 is not None:  #242 (line in Coconut source)
                _coconut_match_set_name_p = _coconut_match_temp_29[0]  #242 (line in Coconut source)
                _coconut_case_match_check_1 = True  #242 (line in Coconut source)
        if _coconut_case_match_check_1:  #242 (line in Coconut source)
            p = _coconut_match_set_name_p  #242 (line in Coconut source)
        if _coconut_case_match_check_1 is True:  #242 (line in Coconut source)
            return _coconut_tail_call_of(try_)(inside(p))  #242 (line in Coconut source)
    if _coconut_case_match_check_1 is False:  #243 (line in Coconut source)
        if TYPE_CHECKING:  #243 (line in Coconut source)
            _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #243 (line in Coconut source)
            _coconut_match_set_name_p = _coconut.unmatched  #243 (line in Coconut source)
            _coconut_match_set_name_name = _coconut.unmatched  #243 (line in Coconut source)
            p = _coconut.unmatched  #243 (line in Coconut source)
            name = _coconut.unmatched  #243 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_1, _Label if TYPE_CHECKING or _coconut_type(_Label) is _coconut_type else _coconut_checkable(_Label)):  #243 (line in Coconut source)
            _coconut_match_temp_30 = _coconut_match_data_fields(_coconut_case_match_to_1, _Label, '_Label', 2)  #243 (line in Coconut source)
            if _coconut_match_temp_30 is not None:  #243 (line in Coconut source)
                _coconut_match_set_name_p = _coconut_match_temp_30[0]  #243 (line in Coconut source)
                _coconut_match_set_name_name = _coconut_match_temp_30[1]  #243 (line in Coconut source)
                _coconut_case_match_check_1 = True  #243 (line in Coconut source)
        if _coconut_case_match_check_1:  #243 (line in Coconut source)
            p = _coconut_match_set_name_p  #243 (line in Coconut source)
            name = _coconut_match_set_name_name  #243 (line in Coconut source)
        if _coconut_case_match_check_1 is True:  #243 (line in Coconut source)
            return _coconut_tail_call_of(label)(name, inside(p))  #243 (line in Coconut source)
    if _coconut_case_match_check_1 is False:  #244 (line in Coconut source)
        if TYPE_CHECKING:  #244 (line in Coconut source)
            _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #244 (line in Coconut source)
            _coconut_match_set_name_p = _coconut.unmatched  #244 (line in Coconut source)
            p = _coconut.unmatched  #244 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_1, _LookAhead if TYPE_CHECKING or _coconut_type(_LookAhead) is _coconut_type else _coconut_checkable(_LookAhead)):  #244 (line in Coconut source)
            _coconut_match_temp_31 = _coconut_match_data_fields(_coconut_case_match_to_1, _LookAhead, '_LookAhead', 1)  #244 (line in Coconut source)
            if _coconut_match_temp_31 is not None:  #244 (line in Coconut source)
                _coconut_match_set_name_p = _coconut_match_temp_31[0]  #244 (line in Coconut source)
                _coconut_case_match_check_1 = True  #244 (line in Coconut source)
        if _coconut_case_match_check_1:  #244 (line in Coconut source)
            p = _coconut_match_set_name_p  #244 (line in Coconut source)
        if _coconut_case_match_check_1 is True:  #244 (line in Coconut source)
            return _coconut_tail_call_of(lookAhead)(inside(p))  #244 (line in Coconut source)
    if _coconut_case_match_check_1 is False:  #245 (line in Coconut source)
        if TYPE_CHECKING:  #245 (line in Coconut source)
            _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #245 (line in Coconut source)
            _coconut_match_set_name_p = _coconut.unmatched  #245 (line in Coconut source)
            p = _coconut.unmatched  #245 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_1, _NotFollowedBy if TYPE_CHECKING or _coconut_type(_NotFollowedBy) is _coconut_type else _coconut_checkable(_NotFollowedBy)):  #245 (line in Coconut source)
            _coconut_match_temp_32 = _coconut_match_data_fields(_coconut_case_match_to_1, _NotFollowedBy, '_NotFollowedBy', 1)  #245 (line in Coconut source)
            if _coconut_match_temp_32 is not None:  #245 (line in Coconut source)
                _coconut_match_set_name_p = _coconut_match_temp_32[0]  #245 (line in Coconut source)
                _coconut_case_match_check_1 = True  #245 (line in Coconut source)
        if _coconut_case_match_check_1:  #245 (line in Coconut source)
            p = _coconut_match_set_name_p  #245 (line in Coconut source)
        if _coconut_case_match_check_1 is True:  #245 (line in Coconut source)
            return _coconut_tail_call_of(notFollowedBy)(inside(p))  #245 (line in Coconut source)
    if _coconut_case_match_check_1 is False:  #246 (line in Coconut source)
        if TYPE_CHECKING:  #246 (line in Coconut source)
            _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #246 (line in Coconut source)
            _coconut_match_set_name_p = _coconut.unmatched  #246 (line in Coconut source)
            _coconut_match_set_name_handler = _coconut.unmatched  #246 (line in Coconut source)
            p = _coconut.unmatched  #246 (line in Coconut source)
            handler = _coconut.unmatched  #246 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_1, _Recover if TYPE_CHECKING or _coconut_type(_Recover) is _coconut_type else _coconut_checkable(_Recover)):  #246 (line in Coconut source)
            _coconut_match_temp_33 = _coconut_match_data_fields(_coconut_case_match_to_1, _Recover, '_Recover', 2)  #246 (line in Coconut source)
            if _coconut_match_temp_33 is not None:  #246 (line in Coconut source)
                _coconut_match_set_name_p = _coconut_match_temp_33[0]  #246 (line in Coconut source)
                _coconut_match_set_name_handler = _coconut_match_temp_33[1]  #246 (line in Coconut source)
                _coconut_case_match_check_1 = True  #246 (line in Coconut source)
        if _coconut_case_match_check_1:  #246 (line in Coconut source)
            p = _coconut_match_set_name_p  #246 (line in Coconut source)
            handler = _coconut_match_set_name_handler  #246 (line in Coconut source)
        if _coconut_case_match_check_1 is True:  #246 (line in Coconut source)
            return _coconut_tail_call_of(withRecovery)(handler, inside(p))  #246 (line in Coconut source)
    if _coconut_case_match_check_1 is False:  #247 (line in Coconut source)
        if TYPE_CHECKING:  #247 (line in Coconut source)
            _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #247 (line in Coconut source)
            _coconut_match_set_name_p = _coconut.unmatched  #247 (line in Coconut source)
            p = _coconut.unmatched  #247 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_1, _Observe if TYPE_CHECKING or _coconut_type(_Observe) is _coconut_type else _coconut_checkable(_Observe)):  #247 (line in Coconut source)
            _coconut_match_temp_34 = _coconut_match_data_fields(_coconut_case_match_to_1, _Observe, '_Observe', 1)  #247 (line in Coconut source)
            if _coconut_match_temp_34 is not None:  #247 (line in Coconut source)
                _coconut_match_set_name_p = _coconut_match_temp_34[0]  #247 (line in Coconut source)
                _coconut_case_match_check_1 = True  #247 (line in Coconut source)
        if _coconut_case_match_check_1:  #247 (line in Coconut source)
            p = _coconut_match_set_name_p  #247 (line in Coconut source)
        if _coconut_case_match_check_1 is True:  #247 (line in Coconut source)
            return _coconut_tail_call_of(observing)(inside(p))  #247 (line in Coconut source)
    if _coconut_case_match_check_1 is False:  #248 (line in Coconut source)
        if TYPE_CHECKING:  #248 (line in Coconut source)
            _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #248 (line in Coconut source)
            _coconut_match_set_name_p = _coconut.unmatched  #248 (line in Coconut source)
            _coconut_match_set_name_report = _coconut.unmatched  #248 (line in Coconut source)
            p = _coconut.unmatched  #248 (line in Coconut source)
            report = _coconut.unmatched  #248 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_1, _Watch if TYPE_CHECKING or _coconut_type(_Watch) is _coconut_type else _coconut_checkable(_Watch)):  #248 (line in Coconut source)
            _coconut_match_temp_35 = _coconut_match_data_fields(_coconut_case_match_to_1, _Watch, '_Watch', 2)  #248 (line in Coconut source)
            if _coconut_match_temp_35 is not None:  #248 (line in Coconut source)
                _coconut_match_set_name_p = _coconut_match_temp_35[0]  #248 (line in Coconut source)
                _coconut_match_set_name_report = _coconut_match_temp_35[1]  #248 (line in Coconut source)
                _coconut_case_match_check_1 = True  #248 (line in Coconut source)
        if _coconut_case_match_check_1:  #248 (line in Coconut source)
            p = _coconut_match_set_name_p  #248 (line in Coconut source)
            report = _coconut_match_set_name_report  #248 (line in Coconut source)
        if _coconut_case_match_check_1 is True:  #248 (line in Coconut source)
            return _coconut_tail_call_of(_watch)(report, inside(p))  #248 (line in Coconut source)
    if TYPE_CHECKING:  #249 (line in Coconut source)
        assert not _coconut.isinstance(node, (_Bind, _Map, _Alt, _Lazy, _Many, _Try, _Label, _LookAhead, _NotFollowedBy, _Recover, _Observe, _Watch))  #249 (line in Coconut source)
    return _coconut_tail_call_of(lift_whole)(node, example)  #249 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_within)  #233 (line in Coconut source)


@_coconut_tco  #252 (line in Coconut source)
def _watch(report: T.Any, p: T.Any) -> T.Any:  #252 (line in Coconut source)
    return _coconut_tail_call_of(over_stack)(  #252 (line in Coconut source)
        "dbg", lambda q: _Watch(asParsec(q), report), p)  #253 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_watch)  #252 (line in Coconut source)


@_coconut_tco  #257 (line in Coconut source)
def _made_of(parsers: _coconut.typing.Iterable[T.Any], p: T.Any) -> T.Any:  #257 (line in Coconut source)
    """p, whose binds only have these parsers in them, which makes it quicker to use in a transformer."""  #258 (line in Coconut source)
    if (isinstance)(p, _Bind):  #259 (line in Coconut source)
        return _coconut_tail_call_of(p._replace)(made_of=tuple(map(_parser, parsers)))  #259 (line in Coconut source)
    return p  #259 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_made_of)  #257 (line in Coconut source)


if TYPE_CHECKING:  #262 (line in Coconut source)
    _coconut_typevar_A_2 = _coconut.typing.TypeVar("_coconut_typevar_A_2", infer_variance=True)  #262 (line in Coconut source)
    _coconut_typevar_M_0 = _coconut.typing.TypeVar("_coconut_typevar_M_0", infer_variance=True)  #262 (line in Coconut source)
    @_coconut.typing.overload  #262 (line in Coconut source)
    def lazy(thunk: _coconut.typing.Callable[[], Parsec[_coconut_typevar_A_2]]) -> Parsec[_coconut_typevar_A_2]:  #262 (line in Coconut source)
        """
    lazy :: (() -> Parsec e s a) -> Parsec e s a
    -- the parser thunk() returns, built only when it runs (for recursive
    --  grammars, since Python evaluates p <|> q eagerly); that's each time
    --  it runs, so it's faster to define the parts that aren't recursive
    --  outside of it
    """  #262 (line in Coconut source)

        return _Lazy(thunk)  # type: ignore  #272 (line in Coconut source)


    # The interpreter, which works as Text.Parsec's does: _parse runs a node,
    # pushing a frame for each combinator that it goes into, and _succeed and
    # _fail pop them, each frame turning its parser's reply into its own. They
    # call each other in tail position, so Coconut's TCO makes them a loop. The
    # most common nodes and frames come first, since a match tries them in order.


    @_coconut.typing.overload  #262 (line in Coconut source)
    def lazy(thunk: _coconut.typing.Callable[[], _coconut_typevar_M_0]) -> _coconut_typevar_M_0:  #262 (line in Coconut source)
        """
    lazy :: (() -> Parsec e s a) -> Parsec e s a
    -- the parser thunk() returns, built only when it runs (for recursive
    --  grammars, since Python evaluates p <|> q eagerly); that's each time
    --  it runs, so it's faster to define the parts that aren't recursive
    --  outside of it
    """  #262 (line in Coconut source)

        return _Lazy(thunk)  # type: ignore  #272 (line in Coconut source)









    def lazy(*_coconut_args: _coconut.typing.Any, **_coconut_kwargs: _coconut.typing.Any):  #262 (line in Coconut source)
        """
    lazy :: (() -> Parsec e s a) -> Parsec e s a
    -- the parser thunk() returns, built only when it runs (for recursive
    --  grammars, since Python evaluates p <|> q eagerly); that's each time
    --  it runs, so it's faster to define the parts that aren't recursive
    --  outside of it
    """  #262 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #262 (line in Coconut source)
else:  #262 (line in Coconut source)
    @_coconut_match_params('0 thunk')  #262 (line in Coconut source)
    def lazy(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #262 (line in Coconut source)
        """
    lazy :: (() -> Parsec e s a) -> Parsec e s a
    -- the parser thunk() returns, built only when it runs (for recursive
    --  grammars, since Python evaluates p <|> q eagerly); that's each time
    --  it runs, so it's faster to define the parts that aren't recursive
    --  outside of it
    """  #262 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #262 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #262 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #262 (line in Coconut source)
        if not _coconut_match_check_0:  # type: ignore  #272 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("thunk" in _coconut_match_kwargs)):  # type: ignore  #272 (line in Coconut source)
                _coconut_match_temp_36 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("thunk")  # type: ignore  #272 (line in Coconut source)
                _coconut_match_set_name_thunk = _coconut_match_temp_36  # type: ignore  #272 (line in Coconut source)
                if not _coconut_match_kwargs:  # type: ignore  #272 (line in Coconut source)
                    _coconut_match_check_0 = True  # type: ignore  #272 (line in Coconut source)
            if _coconut_match_check_0:  # type: ignore  #272 (line in Coconut source)
                thunk = _coconut_match_set_name_thunk  # type: ignore  #272 (line in Coconut source)

                return _Lazy(thunk)  # type: ignore  #272 (line in Coconut source)










        if _coconut_match_check_0 is False:  #262 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def lazy[A, M]', _coconut_match_args, _coconut_match_kwargs)  #262 (line in Coconut source)




class _coconut_union__Frame(_coconut.union_base):  #282 (line in Coconut source)
    __slots__ = ()  #282 (line in Coconut source)
    if TYPE_CHECKING:  #282 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[_BindK], _coconut.typing.Type[_MapK], _coconut.typing.Type[_ThenK], _coconut.typing.Type[_AltK], _coconut.typing.Type[_OrElseK], _coconut.typing.Type[_ManyK], _coconut.typing.Type[_TryK], _coconut.typing.Type[_LabelK], _coconut.typing.Type[_LookAheadK], _coconut.typing.Type[_NotFollowedByK], _coconut.typing.Type[_RecoverK], _coconut.typing.Type[_RecoveringK], _coconut.typing.Type[_ObserveK], _coconut.typing.Type[_WatchK]], ...]]'  #282 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union__Frame]]'  #282 (line in Coconut source)
    else:  #282 (line in Coconut source)
        _coconut_union_variants = ('_BindK', '_MapK', '_ThenK', '_AltK', '_OrElseK', '_ManyK', '_TryK', '_LabelK', '_LookAheadK', '_NotFollowedByK', '_RecoverK', '_RecoveringK', '_ObserveK', '_WatchK')  #282 (line in Coconut source)
if not TYPE_CHECKING: _coconut_union__Frame = _coconut.class_named(_coconut_py_str('_Frame'))(_coconut_union__Frame)  #282 (line in Coconut source)
class _BindK(_coconut_union__Frame, _coconut.NamedTuple("_BindK", [("func", '_coconut.typing.Callable[[T.Any], T.Any]')]), _coconut.union_variant):  #283 (line in Coconut source)
    __slots__ = ()  #283 (line in Coconut source)
    _coconut_is_data = True  #283 (line in Coconut source)
    __match_args__ = ('func',)  #283 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #283 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #283 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #283 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #283 (line in Coconut source)
    def __eq__(self, other):  #283 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #283 (line in Coconut source)
    def __hash__(self):  #283 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #283 (line in Coconut source)
    if not TYPE_CHECKING:  #283 (line in Coconut source)
        func: _coconut.typing.Callable[[T.Any], T.Any]  #283 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #283 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #283 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #283 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #283 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #283 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (func,) = _coconut.data_field_getters(1)  #283 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #283 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('func',))  #283 (line in Coconut source)
class _MapK(_coconut_union__Frame, _coconut.NamedTuple("_MapK", [("func", '_coconut.typing.Callable[[T.Any], T.Any]')]), _coconut.union_variant):  #284 (line in Coconut source)
    __slots__ = ()  #284 (line in Coconut source)
    _coconut_is_data = True  #284 (line in Coconut source)
    __match_args__ = ('func',)  #284 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #284 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #284 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #284 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #284 (line in Coconut source)
    def __eq__(self, other):  #284 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #284 (line in Coconut source)
    def __hash__(self):  #284 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #284 (line in Coconut source)
    if not TYPE_CHECKING:  #284 (line in Coconut source)
        func: _coconut.typing.Callable[[T.Any], T.Any]  #284 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #284 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #284 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #284 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #284 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #284 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (func,) = _coconut.data_field_getters(1)  #284 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #284 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('func',))  #284 (line in Coconut source)
class _ThenK(_coconut_union__Frame, _coconut.NamedTuple("_ThenK", [("hints", '_Hints'), ("consumed", 'bool')]), _coconut.union_variant):  #285 (line in Coconut source)
    __slots__ = ()  #285 (line in Coconut source)
    _coconut_is_data = True  #285 (line in Coconut source)
    __match_args__ = ('hints', 'consumed')  #285 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #285 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #285 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #285 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #285 (line in Coconut source)
    def __eq__(self, other):  #285 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #285 (line in Coconut source)
    def __hash__(self):  #285 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #285 (line in Coconut source)
    if not TYPE_CHECKING:  #285 (line in Coconut source)
        hints: _Hints  #285 (line in Coconut source)
        consumed: bool  #285 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #285 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #285 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #285 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #285 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #285 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (hints, consumed,) = _coconut.data_field_getters(2)  #285 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #285 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('hints', 'consumed'))  #285 (line in Coconut source)
class _AltK(_coconut_union__Frame, _coconut.NamedTuple("_AltK", [("right", 'Parsec'), ("start", 'int'), ("state", '_St')]), _coconut.union_variant):  #286 (line in Coconut source)
    __slots__ = ()  #286 (line in Coconut source)
    _coconut_is_data = True  #286 (line in Coconut source)
    __match_args__ = ('right', 'start', 'state')  #286 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #286 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #286 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #286 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #286 (line in Coconut source)
    def __eq__(self, other):  #286 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #286 (line in Coconut source)
    def __hash__(self):  #286 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #286 (line in Coconut source)
    if not TYPE_CHECKING:  #286 (line in Coconut source)
        right: Parsec  #286 (line in Coconut source)
        start: int  #286 (line in Coconut source)
        state: _St  #286 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #286 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #286 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #286 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #286 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #286 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (right, start, state,) = _coconut.data_field_getters(3)  #286 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #286 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('right', 'start', 'state'))  #286 (line in Coconut source)
class _OrElseK(_coconut_union__Frame, _coconut.NamedTuple("_OrElseK", [("err", 'ParseError'), ("index", 'int'), ("state", '_St'), ("start", 'int')]), _coconut.union_variant):  #287 (line in Coconut source)
    __slots__ = ()  #287 (line in Coconut source)
    _coconut_is_data = True  #287 (line in Coconut source)
    __match_args__ = ('err', 'index', 'state', 'start')  #287 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #287 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #287 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #287 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #287 (line in Coconut source)
    def __eq__(self, other):  #287 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #287 (line in Coconut source)
    def __hash__(self):  #287 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #287 (line in Coconut source)
    if not TYPE_CHECKING:  #287 (line in Coconut source)
        err: ParseError  #287 (line in Coconut source)
        index: int  #287 (line in Coconut source)
        state: _St  #287 (line in Coconut source)
        start: int  #287 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #287 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #287 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #287 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #287 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #287 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (err, index, state, start,) = _coconut.data_field_getters(4)  #287 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #287 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('err', 'index', 'state', 'start'))  #287 (line in Coconut source)
class _ManyK(_coconut_union__Frame, _coconut.NamedTuple("_ManyK", [("repeated", 'Parsec'), ("items", 'T.Any'), ("start", 'int'), ("state", '_St'), ("hints", '_Hints')]), _coconut.union_variant):  #288 (line in Coconut source)
    __slots__ = ()  #288 (line in Coconut source)
    _coconut_is_data = True  #288 (line in Coconut source)
    __match_args__ = ('repeated', 'items', 'start', 'state', 'hints')  #288 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #288 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #288 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #288 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #288 (line in Coconut source)
    def __eq__(self, other):  #288 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #288 (line in Coconut source)
    def __hash__(self):  #288 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #288 (line in Coconut source)
    if not TYPE_CHECKING:  #288 (line in Coconut source)
        repeated: Parsec  #288 (line in Coconut source)
        items: T.Any  #288 (line in Coconut source)
        start: int  #288 (line in Coconut source)
        state: _St  #288 (line in Coconut source)
        hints: _Hints  #288 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #288 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #288 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #288 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #288 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #288 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (repeated, items, start, state, hints,) = _coconut.data_field_getters(5)  #288 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #288 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('repeated', 'items', 'start', 'state', 'hints'))  #288 (line in Coconut source)
class _TryK(_coconut_union__Frame, _coconut.NamedTuple("_TryK", [("start", 'int'), ("state", '_St')]), _coconut.union_variant):  #289 (line in Coconut source)
    __slots__ = ()  #289 (line in Coconut source)
    _coconut_is_data = True  #289 (line in Coconut source)
    __match_args__ = ('start', 'state')  #289 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #289 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #289 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #289 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #289 (line in Coconut source)
    def __eq__(self, other):  #289 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #289 (line in Coconut source)
    def __hash__(self):  #289 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #289 (line in Coconut source)
    if not TYPE_CHECKING:  #289 (line in Coconut source)
        start: int  #289 (line in Coconut source)
        state: _St  #289 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #289 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #289 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #289 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #289 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #289 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (start, state,) = _coconut.data_field_getters(2)  #289 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #289 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('start', 'state'))  #289 (line in Coconut source)
class _LabelK(_coconut_union__Frame, _coconut.NamedTuple("_LabelK", [("name", 'str')]), _coconut.union_variant):  #290 (line in Coconut source)
    __slots__ = ()  #290 (line in Coconut source)
    _coconut_is_data = True  #290 (line in Coconut source)
    __match_args__ = ('name',)  #290 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #290 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #290 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #290 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #290 (line in Coconut source)
    def __eq__(self, other):  #290 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #290 (line in Coconut source)
    def __hash__(self):  #290 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #290 (line in Coconut source)
    if not TYPE_CHECKING:  #290 (line in Coconut source)
        name: str  #290 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #290 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #290 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #290 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #290 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #290 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (name,) = _coconut.data_field_getters(1)  #290 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #290 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('name',))  #290 (line in Coconut source)
class _LookAheadK(_coconut_union__Frame, _coconut.NamedTuple("_LookAheadK", [("start", 'int'), ("state", '_St')]), _coconut.union_variant):  #291 (line in Coconut source)
    __slots__ = ()  #291 (line in Coconut source)
    _coconut_is_data = True  #291 (line in Coconut source)
    __match_args__ = ('start', 'state')  #291 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #291 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #291 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #291 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #291 (line in Coconut source)
    def __eq__(self, other):  #291 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #291 (line in Coconut source)
    def __hash__(self):  #291 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #291 (line in Coconut source)
    if not TYPE_CHECKING:  #291 (line in Coconut source)
        start: int  #291 (line in Coconut source)
        state: _St  #291 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #291 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #291 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #291 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #291 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #291 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (start, state,) = _coconut.data_field_getters(2)  #291 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #291 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('start', 'state'))  #291 (line in Coconut source)
class _NotFollowedByK(_coconut_union__Frame, _coconut.NamedTuple("_NotFollowedByK", [("start", 'int'), ("state", '_St')]), _coconut.union_variant):  #292 (line in Coconut source)
    __slots__ = ()  #292 (line in Coconut source)
    _coconut_is_data = True  #292 (line in Coconut source)
    __match_args__ = ('start', 'state')  #292 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #292 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #292 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #292 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #292 (line in Coconut source)
    def __eq__(self, other):  #292 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #292 (line in Coconut source)
    def __hash__(self):  #292 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #292 (line in Coconut source)
    if not TYPE_CHECKING:  #292 (line in Coconut source)
        start: int  #292 (line in Coconut source)
        state: _St  #292 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #292 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #292 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #292 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #292 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #292 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (start, state,) = _coconut.data_field_getters(2)  #292 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #292 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('start', 'state'))  #292 (line in Coconut source)
class _RecoverK(_coconut_union__Frame, _coconut.NamedTuple("_RecoverK", [("handler", '_coconut.typing.Callable[[ParseError], T.Any]')]), _coconut.union_variant):  #293 (line in Coconut source)
    __slots__ = ()  #293 (line in Coconut source)
    _coconut_is_data = True  #293 (line in Coconut source)
    __match_args__ = ('handler',)  #293 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #293 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #293 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #293 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #293 (line in Coconut source)
    def __eq__(self, other):  #293 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #293 (line in Coconut source)
    def __hash__(self):  #293 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #293 (line in Coconut source)
    if not TYPE_CHECKING:  #293 (line in Coconut source)
        handler: _coconut.typing.Callable[[ParseError], T.Any]  #293 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #293 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #293 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #293 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #293 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #293 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (handler,) = _coconut.data_field_getters(1)  #293 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #293 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('handler',))  #293 (line in Coconut source)
class _RecoveringK(_coconut_union__Frame, _coconut.NamedTuple("_RecoveringK", [("failed", '_Failed')]), _coconut.union_variant):  #294 (line in Coconut source)
    __slots__ = ()  #294 (line in Coconut source)
    _coconut_is_data = True  #294 (line in Coconut source)
    __match_args__ = ('failed',)  #294 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #294 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #294 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #294 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #294 (line in Coconut source)
    def __eq__(self, other):  #294 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #294 (line in Coconut source)
    def __hash__(self):  #294 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #294 (line in Coconut source)
    if not TYPE_CHECKING:  #294 (line in Coconut source)
        failed: _Failed  #294 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #294 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #294 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #294 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #294 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #294 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (failed,) = _coconut.data_field_getters(1)  #294 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #294 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('failed',))  #294 (line in Coconut source)
class _ObserveK(_coconut_union__Frame, _coconut.collections.namedtuple("_ObserveK", ()), _coconut.union_variant):  #295 (line in Coconut source)
    __slots__ = ()  #295 (line in Coconut source)
    _coconut_is_data = True  #295 (line in Coconut source)
    __match_args__ = ()  #295 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #295 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #295 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #295 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #295 (line in Coconut source)
    def __eq__(self, other):  #295 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #295 (line in Coconut source)
    def __hash__(self):  #295 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #295 (line in Coconut source)
    if not TYPE_CHECKING:  #295 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #295 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #295 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #295 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #295 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #295 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #295 (line in Coconut source)

class _WatchK(_coconut_union__Frame, _coconut.NamedTuple("_WatchK", [("report", 'T.Any'), ("start", 'int'), ("state", '_St')]), _coconut.union_variant):  #296 (line in Coconut source)
    __slots__ = ()  #296 (line in Coconut source)
    _coconut_is_data = True  #296 (line in Coconut source)
    __match_args__ = ('report', 'start', 'state')  #296 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #296 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #296 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #296 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #296 (line in Coconut source)
    def __eq__(self, other):  #296 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #296 (line in Coconut source)
    def __hash__(self):  #296 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #296 (line in Coconut source)
    if not TYPE_CHECKING:  #296 (line in Coconut source)
        report: T.Any  #296 (line in Coconut source)
        start: int  #296 (line in Coconut source)
        state: _St  #296 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #296 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #296 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #296 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #296 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #296 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (report, start, state,) = _coconut.data_field_getters(3)  #296 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #296 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('report', 'start', 'state'))  #296 (line in Coconut source)


if TYPE_CHECKING:  #282 (line in Coconut source)
    _Frame: _coconut.typing.TypeAlias = _BindK | _MapK | _ThenK | _AltK | _OrElseK | _ManyK | _TryK | _LabelK | _LookAheadK | _NotFollowedByK | _RecoverK | _RecoveringK | _ObserveK | _WatchK  #282 (line in Coconut source)
else:  #282 (line in Coconut source)
    _coconut_union__Frame.__union_variants__ = (_BindK, _MapK, _ThenK, _AltK, _OrElseK, _ManyK, _TryK, _LabelK, _LookAheadK, _NotFollowedByK, _RecoverK, _RecoveringK, _ObserveK, _WatchK)  #282 (line in Coconut source)
    _coconut_union__Frame.__union__ = _coconut_union__Frame  #282 (line in Coconut source)
    _Frame = _coconut_union__Frame  #282 (line in Coconut source)

if TYPE_CHECKING:  #299 (line in Coconut source)
    _Stack = _coconut.TypeAliasType("_Stack", 'T.Tuple[T.Any, ...]')  # type: _coconut.typing.TypeAlias  #299 (line in Coconut source)
else:  #299 (line in Coconut source)
    _Stack = _coconut_type_alias('_Stack', 'T.Tuple[T.Any, ...]', _coconut.globals())  #299 (line in Coconut source)



@_coconut_tco  #302 (line in Coconut source)
def _parse(node: Parsec, idx: int, st: _St, stack: _Stack) -> _Reply:  #302 (line in Coconut source)
    while True:  #302 (line in Coconut source)
        _coconut_case_match_to_2 = node  #303 (line in Coconut source)
        _coconut_case_match_check_2 = False  # type: _coconut.bool  #304 (line in Coconut source)
        if TYPE_CHECKING:  #304 (line in Coconut source)
            _coconut_case_match_to_2_orig = _coconut_case_match_to_2  #304 (line in Coconut source)
            _coconut_match_set_name_run = _coconut.unmatched  #304 (line in Coconut source)
            run = _coconut.unmatched  #304 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_2, _Prim if TYPE_CHECKING or _coconut_type(_Prim) is _coconut_type else _coconut_checkable(_Prim)):  #304 (line in Coconut source)
            _coconut_match_temp_37 = _coconut_match_data_fields(_coconut_case_match_to_2, _Prim, '_Prim', 1)  #304 (line in Coconut source)
            if _coconut_match_temp_37 is not None:  #304 (line in Coconut source)
                _coconut_match_set_name_run = _coconut_match_temp_37[0]  #304 (line in Coconut source)
                _coconut_case_match_check_2 = True  #304 (line in Coconut source)
        if _coconut_case_match_check_2:  #304 (line in Coconut source)
            run = _coconut_match_set_name_run  #304 (line in Coconut source)
        if _coconut_case_match_check_2 is True:  #304 (line in Coconut source)
            reply = run(st, idx)  #305 (line in Coconut source)
            if (isinstance)(reply, _Ok):  #308 (line in Coconut source)
                return _coconut_tail_call_of(_succeed)(reply, stack)  #307 (line in Coconut source)
            return _coconut_tail_call_of(_fail)(T.cast(_Failed, reply), stack)  #309 (line in Coconut source)
        if _coconut_case_match_check_2 is False:  #311 (line in Coconut source)
            if TYPE_CHECKING:  #311 (line in Coconut source)
                _coconut_case_match_to_2 = _coconut_case_match_to_2_orig  #311 (line in Coconut source)
                _coconut_match_set_name_p = _coconut.unmatched  #311 (line in Coconut source)
                _coconut_match_set_name_func = _coconut.unmatched  #311 (line in Coconut source)
                p = _coconut.unmatched  #311 (line in Coconut source)
                func = _coconut.unmatched  #311 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_2, _Bind if TYPE_CHECKING or _coconut_type(_Bind) is _coconut_type else _coconut_checkable(_Bind)):  #311 (line in Coconut source)
                _coconut_match_temp_38 = _coconut_match_data_fields(_coconut_case_match_to_2, _Bind, '_Bind', 3)  #311 (line in Coconut source)
                if _coconut_match_temp_38 is not None:  #311 (line in Coconut source)
                    _coconut_match_set_name_p = _coconut_match_temp_38[0]  #311 (line in Coconut source)
                    _coconut_match_set_name_func = _coconut_match_temp_38[1]  #311 (line in Coconut source)
                    _coconut_case_match_check_2 = True  #311 (line in Coconut source)
            if _coconut_case_match_check_2:  #311 (line in Coconut source)
                p = _coconut_match_set_name_p  #311 (line in Coconut source)
                func = _coconut_match_set_name_func  #311 (line in Coconut source)
            if _coconut_case_match_check_2 is True:  #311 (line in Coconut source)
                try:  #312 (line in Coconut source)
                    _coconut_tre_check_0 = _parse is _coconut_recursive_func_1  #312 (line in Coconut source)
                except _coconut.NameError:  #312 (line in Coconut source)
                    _coconut_tre_check_0 = False  #312 (line in Coconut source)
                if not TYPE_CHECKING and _coconut_tre_check_0:  #312 (line in Coconut source)
                    (node, idx, st, stack,) = (p, idx, st, (_BindK(func), stack),)  #312 (line in Coconut source)
                    continue  #312 (line in Coconut source)
                else:  #312 (line in Coconut source)
                    return _coconut_tail_call_of(_parse)(p, idx, st, (_BindK(func), stack))  #312 (line in Coconut source)

        if _coconut_case_match_check_2 is False:  #313 (line in Coconut source)
            if TYPE_CHECKING:  #313 (line in Coconut source)
                _coconut_case_match_to_2 = _coconut_case_match_to_2_orig  #313 (line in Coconut source)
                _coconut_match_set_name_mapped = _coconut.unmatched  #313 (line in Coconut source)
                _coconut_match_set_name_func = _coconut.unmatched  #313 (line in Coconut source)
                mapped = _coconut.unmatched  #313 (line in Coconut source)
                func = _coconut.unmatched  #313 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_2, _Map if TYPE_CHECKING or _coconut_type(_Map) is _coconut_type else _coconut_checkable(_Map)):  #313 (line in Coconut source)
                _coconut_match_temp_39 = _coconut_match_data_fields(_coconut_case_match_to_2, _Map, '_Map', 2)  #313 (line in Coconut source)
                if _coconut_match_temp_39 is not None:  #313 (line in Coconut source)
                    _coconut_match_set_name_mapped = _coconut_match_temp_39[0]  #313 (line in Coconut source)
                    _coconut_match_set_name_func = _coconut_match_temp_39[1]  #313 (line in Coconut source)
                    _coconut_case_match_check_2 = True  #313 (line in Coconut source)
            if _coconut_case_match_check_2:  #313 (line in Coconut source)
                mapped = _coconut_match_set_name_mapped  #313 (line in Coconut source)
                func = _coconut_match_set_name_func  #313 (line in Coconut source)
            if _coconut_case_match_check_2 is True:  #313 (line in Coconut source)
                try:  #314 (line in Coconut source)
                    _coconut_tre_check_0 = _parse is _coconut_recursive_func_1  #314 (line in Coconut source)
                except _coconut.NameError:  #314 (line in Coconut source)
                    _coconut_tre_check_0 = False  #314 (line in Coconut source)
                if not TYPE_CHECKING and _coconut_tre_check_0:  #314 (line in Coconut source)
                    (node, idx, st, stack,) = (mapped, idx, st, (_MapK(func), stack),)  #314 (line in Coconut source)
                    continue  #314 (line in Coconut source)
                else:  #314 (line in Coconut source)
                    return _coconut_tail_call_of(_parse)(mapped, idx, st, (_MapK(func), stack))  #314 (line in Coconut source)

        if _coconut_case_match_check_2 is False:  #315 (line in Coconut source)
            if TYPE_CHECKING:  #315 (line in Coconut source)
                _coconut_case_match_to_2 = _coconut_case_match_to_2_orig  #315 (line in Coconut source)
                _coconut_match_set_name_x = _coconut.unmatched  #315 (line in Coconut source)
                x = _coconut.unmatched  #315 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_2, _Pure if TYPE_CHECKING or _coconut_type(_Pure) is _coconut_type else _coconut_checkable(_Pure)):  #315 (line in Coconut source)
                _coconut_match_temp_40 = _coconut_match_data_fields(_coconut_case_match_to_2, _Pure, '_Pure', 1)  #315 (line in Coconut source)
                if _coconut_match_temp_40 is not None:  #315 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_40[0]  #315 (line in Coconut source)
                    _coconut_case_match_check_2 = True  #315 (line in Coconut source)
            if _coconut_case_match_check_2:  #315 (line in Coconut source)
                x = _coconut_match_set_name_x  #315 (line in Coconut source)
            if _coconut_case_match_check_2 is True:  #315 (line in Coconut source)
                return _coconut_tail_call_of(_succeed)(_Ok(x, idx, st, _no_hints, False), stack)  #316 (line in Coconut source)
        if _coconut_case_match_check_2 is False:  #317 (line in Coconut source)
            if TYPE_CHECKING:  #317 (line in Coconut source)
                _coconut_case_match_to_2 = _coconut_case_match_to_2_orig  #317 (line in Coconut source)
                _coconut_match_set_name_left = _coconut.unmatched  #317 (line in Coconut source)
                _coconut_match_set_name_right = _coconut.unmatched  #317 (line in Coconut source)
                left = _coconut.unmatched  #317 (line in Coconut source)
                right = _coconut.unmatched  #317 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_2, _Alt if TYPE_CHECKING or _coconut_type(_Alt) is _coconut_type else _coconut_checkable(_Alt)):  #317 (line in Coconut source)
                _coconut_match_temp_41 = _coconut_match_data_fields(_coconut_case_match_to_2, _Alt, '_Alt', 2)  #317 (line in Coconut source)
                if _coconut_match_temp_41 is not None:  #317 (line in Coconut source)
                    _coconut_match_set_name_left = _coconut_match_temp_41[0]  #317 (line in Coconut source)
                    _coconut_match_set_name_right = _coconut_match_temp_41[1]  #317 (line in Coconut source)
                    _coconut_case_match_check_2 = True  #317 (line in Coconut source)
            if _coconut_case_match_check_2:  #317 (line in Coconut source)
                left = _coconut_match_set_name_left  #317 (line in Coconut source)
                right = _coconut_match_set_name_right  #317 (line in Coconut source)
            if _coconut_case_match_check_2 is True:  #317 (line in Coconut source)
                try:  #318 (line in Coconut source)
                    _coconut_tre_check_0 = _parse is _coconut_recursive_func_1  #318 (line in Coconut source)
                except _coconut.NameError:  #318 (line in Coconut source)
                    _coconut_tre_check_0 = False  #318 (line in Coconut source)
                if not TYPE_CHECKING and _coconut_tre_check_0:  #318 (line in Coconut source)
                    (node, idx, st, stack,) = (left, idx, st, (_AltK(right, idx, st), stack),)  #318 (line in Coconut source)
                    continue  #318 (line in Coconut source)
                else:  #318 (line in Coconut source)
                    return _coconut_tail_call_of(_parse)(left, idx, st, (_AltK(right, idx, st), stack))  #318 (line in Coconut source)

        if _coconut_case_match_check_2 is False:  #319 (line in Coconut source)
            if TYPE_CHECKING:  #319 (line in Coconut source)
                _coconut_case_match_to_2 = _coconut_case_match_to_2_orig  #319 (line in Coconut source)
                _coconut_match_set_name_labelled = _coconut.unmatched  #319 (line in Coconut source)
                _coconut_match_set_name_name = _coconut.unmatched  #319 (line in Coconut source)
                labelled = _coconut.unmatched  #319 (line in Coconut source)
                name = _coconut.unmatched  #319 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_2, _Label if TYPE_CHECKING or _coconut_type(_Label) is _coconut_type else _coconut_checkable(_Label)):  #319 (line in Coconut source)
                _coconut_match_temp_42 = _coconut_match_data_fields(_coconut_case_match_to_2, _Label, '_Label', 2)  #319 (line in Coconut source)
                if _coconut_match_temp_42 is not None:  #319 (line in Coconut source)
                    _coconut_match_set_name_labelled = _coconut_match_temp_42[0]  #319 (line in Coconut source)
                    _coconut_match_set_name_name = _coconut_match_temp_42[1]  #319 (line in Coconut source)
                    _coconut_case_match_check_2 = True  #319 (line in Coconut source)
            if _coconut_case_match_check_2:  #319 (line in Coconut source)
                labelled = _coconut_match_set_name_labelled  #319 (line in Coconut source)
                name = _coconut_match_set_name_name  #319 (line in Coconut source)
            if _coconut_case_match_check_2 is True:  #319 (line in Coconut source)
                try:  #320 (line in Coconut source)
                    _coconut_tre_check_0 = _parse is _coconut_recursive_func_1  #320 (line in Coconut source)
                except _coconut.NameError:  #320 (line in Coconut source)
                    _coconut_tre_check_0 = False  #320 (line in Coconut source)
                if not TYPE_CHECKING and _coconut_tre_check_0:  #320 (line in Coconut source)
                    (node, idx, st, stack,) = (labelled, idx, st, (_LabelK(name), stack),)  #320 (line in Coconut source)
                    continue  #320 (line in Coconut source)
                else:  #320 (line in Coconut source)
                    return _coconut_tail_call_of(_parse)(labelled, idx, st, (_LabelK(name), stack))  #320 (line in Coconut source)

        if _coconut_case_match_check_2 is False:  #321 (line in Coconut source)
            if TYPE_CHECKING:  #321 (line in Coconut source)
                _coconut_case_match_to_2 = _coconut_case_match_to_2_orig  #321 (line in Coconut source)
                _coconut_match_set_name_repeated = _coconut.unmatched  #321 (line in Coconut source)
                repeated = _coconut.unmatched  #321 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_2, _Many if TYPE_CHECKING or _coconut_type(_Many) is _coconut_type else _coconut_checkable(_Many)):  #321 (line in Coconut source)
                _coconut_match_temp_43 = _coconut_match_data_fields(_coconut_case_match_to_2, _Many, '_Many', 1)  #321 (line in Coconut source)
                if _coconut_match_temp_43 is not None:  #321 (line in Coconut source)
                    _coconut_match_set_name_repeated = _coconut_match_temp_43[0]  #321 (line in Coconut source)
                    _coconut_case_match_check_2 = True  #321 (line in Coconut source)
            if _coconut_case_match_check_2:  #321 (line in Coconut source)
                repeated = _coconut_match_set_name_repeated  #321 (line in Coconut source)
            if _coconut_case_match_check_2 is True:  #321 (line in Coconut source)
                try:  #322 (line in Coconut source)
                    _coconut_tre_check_0 = _parse is _coconut_recursive_func_1  #322 (line in Coconut source)
                except _coconut.NameError:  #322 (line in Coconut source)
                    _coconut_tre_check_0 = False  #322 (line in Coconut source)
                if not TYPE_CHECKING and _coconut_tre_check_0:  #322 (line in Coconut source)
                    (node, idx, st, stack,) = (  #322 (line in Coconut source)
                        repeated, idx, st, (_ManyK(repeated, (), idx, st, _no_hints), stack),)  #323 (line in Coconut source)
                    continue  #322 (line in Coconut source)
                else:  #322 (line in Coconut source)
                    return _coconut_tail_call_of(_parse)(  #322 (line in Coconut source)
                        repeated, idx, st, (_ManyK(repeated, (), idx, st, _no_hints), stack))  #323 (line in Coconut source)

        if _coconut_case_match_check_2 is False:  #325 (line in Coconut source)
            if TYPE_CHECKING:  #325 (line in Coconut source)
                _coconut_case_match_to_2 = _coconut_case_match_to_2_orig  #325 (line in Coconut source)
                _coconut_match_set_name_thunk = _coconut.unmatched  #325 (line in Coconut source)
                thunk = _coconut.unmatched  #325 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_2, _Lazy if TYPE_CHECKING or _coconut_type(_Lazy) is _coconut_type else _coconut_checkable(_Lazy)):  #325 (line in Coconut source)
                _coconut_match_temp_44 = _coconut_match_data_fields(_coconut_case_match_to_2, _Lazy, '_Lazy', 1)  #325 (line in Coconut source)
                if _coconut_match_temp_44 is not None:  #325 (line in Coconut source)
                    _coconut_match_set_name_thunk = _coconut_match_temp_44[0]  #325 (line in Coconut source)
                    _coconut_case_match_check_2 = True  #325 (line in Coconut source)
            if _coconut_case_match_check_2:  #325 (line in Coconut source)
                thunk = _coconut_match_set_name_thunk  #325 (line in Coconut source)
            if _coconut_case_match_check_2 is True:  #325 (line in Coconut source)
                try:  #326 (line in Coconut source)
                    _coconut_tre_check_0 = _parse is _coconut_recursive_func_1  #326 (line in Coconut source)
                except _coconut.NameError:  #326 (line in Coconut source)
                    _coconut_tre_check_0 = False  #326 (line in Coconut source)
                if not TYPE_CHECKING and _coconut_tre_check_0:  #326 (line in Coconut source)
                    (node, idx, st, stack,) = (asParsec(thunk()), idx, st, stack,)  #326 (line in Coconut source)
                    continue  #326 (line in Coconut source)
                else:  #326 (line in Coconut source)
                    return _coconut_tail_call_of(_parse)(asParsec(thunk()), idx, st, stack)  #326 (line in Coconut source)

        if _coconut_case_match_check_2 is False:  #327 (line in Coconut source)
            if TYPE_CHECKING:  #327 (line in Coconut source)
                _coconut_case_match_to_2 = _coconut_case_match_to_2_orig  #327 (line in Coconut source)
                _coconut_match_set_name_inner = _coconut.unmatched  #327 (line in Coconut source)
                inner = _coconut.unmatched  #327 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_2, _Try if TYPE_CHECKING or _coconut_type(_Try) is _coconut_type else _coconut_checkable(_Try)):  #327 (line in Coconut source)
                _coconut_match_temp_45 = _coconut_match_data_fields(_coconut_case_match_to_2, _Try, '_Try', 1)  #327 (line in Coconut source)
                if _coconut_match_temp_45 is not None:  #327 (line in Coconut source)
                    _coconut_match_set_name_inner = _coconut_match_temp_45[0]  #327 (line in Coconut source)
                    _coconut_case_match_check_2 = True  #327 (line in Coconut source)
            if _coconut_case_match_check_2:  #327 (line in Coconut source)
                inner = _coconut_match_set_name_inner  #327 (line in Coconut source)
            if _coconut_case_match_check_2 is True:  #327 (line in Coconut source)
                try:  #328 (line in Coconut source)
                    _coconut_tre_check_0 = _parse is _coconut_recursive_func_1  #328 (line in Coconut source)
                except _coconut.NameError:  #328 (line in Coconut source)
                    _coconut_tre_check_0 = False  #328 (line in Coconut source)
                if not TYPE_CHECKING and _coconut_tre_check_0:  #328 (line in Coconut source)
                    (node, idx, st, stack,) = (inner, idx, st, (_TryK(idx, st), stack),)  #328 (line in Coconut source)
                    continue  #328 (line in Coconut source)
                else:  #328 (line in Coconut source)
                    return _coconut_tail_call_of(_parse)(inner, idx, st, (_TryK(idx, st), stack))  #328 (line in Coconut source)

        if _coconut_case_match_check_2 is False:  #329 (line in Coconut source)
            if TYPE_CHECKING:  #329 (line in Coconut source)
                _coconut_case_match_to_2 = _coconut_case_match_to_2_orig  #329 (line in Coconut source)
                _coconut_match_set_name_ahead = _coconut.unmatched  #329 (line in Coconut source)
                ahead = _coconut.unmatched  #329 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_2, _LookAhead if TYPE_CHECKING or _coconut_type(_LookAhead) is _coconut_type else _coconut_checkable(_LookAhead)):  #329 (line in Coconut source)
                _coconut_match_temp_46 = _coconut_match_data_fields(_coconut_case_match_to_2, _LookAhead, '_LookAhead', 1)  #329 (line in Coconut source)
                if _coconut_match_temp_46 is not None:  #329 (line in Coconut source)
                    _coconut_match_set_name_ahead = _coconut_match_temp_46[0]  #329 (line in Coconut source)
                    _coconut_case_match_check_2 = True  #329 (line in Coconut source)
            if _coconut_case_match_check_2:  #329 (line in Coconut source)
                ahead = _coconut_match_set_name_ahead  #329 (line in Coconut source)
            if _coconut_case_match_check_2 is True:  #329 (line in Coconut source)
                try:  #330 (line in Coconut source)
                    _coconut_tre_check_0 = _parse is _coconut_recursive_func_1  #330 (line in Coconut source)
                except _coconut.NameError:  #330 (line in Coconut source)
                    _coconut_tre_check_0 = False  #330 (line in Coconut source)
                if not TYPE_CHECKING and _coconut_tre_check_0:  #330 (line in Coconut source)
                    (node, idx, st, stack,) = (ahead, idx, st, (_LookAheadK(idx, st), stack),)  #330 (line in Coconut source)
                    continue  #330 (line in Coconut source)
                else:  #330 (line in Coconut source)
                    return _coconut_tail_call_of(_parse)(ahead, idx, st, (_LookAheadK(idx, st), stack))  #330 (line in Coconut source)

        if _coconut_case_match_check_2 is False:  #331 (line in Coconut source)
            if TYPE_CHECKING:  #331 (line in Coconut source)
                _coconut_case_match_to_2 = _coconut_case_match_to_2_orig  #331 (line in Coconut source)
                _coconut_match_set_name_unwanted = _coconut.unmatched  #331 (line in Coconut source)
                unwanted = _coconut.unmatched  #331 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_2, _NotFollowedBy if TYPE_CHECKING or _coconut_type(_NotFollowedBy) is _coconut_type else _coconut_checkable(_NotFollowedBy)):  #331 (line in Coconut source)
                _coconut_match_temp_47 = _coconut_match_data_fields(_coconut_case_match_to_2, _NotFollowedBy, '_NotFollowedBy', 1)  #331 (line in Coconut source)
                if _coconut_match_temp_47 is not None:  #331 (line in Coconut source)
                    _coconut_match_set_name_unwanted = _coconut_match_temp_47[0]  #331 (line in Coconut source)
                    _coconut_case_match_check_2 = True  #331 (line in Coconut source)
            if _coconut_case_match_check_2:  #331 (line in Coconut source)
                unwanted = _coconut_match_set_name_unwanted  #331 (line in Coconut source)
            if _coconut_case_match_check_2 is True:  #331 (line in Coconut source)
                try:  #332 (line in Coconut source)
                    _coconut_tre_check_0 = _parse is _coconut_recursive_func_1  #332 (line in Coconut source)
                except _coconut.NameError:  #332 (line in Coconut source)
                    _coconut_tre_check_0 = False  #332 (line in Coconut source)
                if not TYPE_CHECKING and _coconut_tre_check_0:  #332 (line in Coconut source)
                    (node, idx, st, stack,) = (unwanted, idx, st, (_NotFollowedByK(idx, st), stack),)  #332 (line in Coconut source)
                    continue  #332 (line in Coconut source)
                else:  #332 (line in Coconut source)
                    return _coconut_tail_call_of(_parse)(unwanted, idx, st, (_NotFollowedByK(idx, st), stack))  #332 (line in Coconut source)

        if _coconut_case_match_check_2 is False:  #333 (line in Coconut source)
            if TYPE_CHECKING:  #333 (line in Coconut source)
                _coconut_case_match_to_2 = _coconut_case_match_to_2_orig  #333 (line in Coconut source)
                _coconut_match_set_name_risky = _coconut.unmatched  #333 (line in Coconut source)
                _coconut_match_set_name_handler = _coconut.unmatched  #333 (line in Coconut source)
                risky = _coconut.unmatched  #333 (line in Coconut source)
                handler = _coconut.unmatched  #333 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_2, _Recover if TYPE_CHECKING or _coconut_type(_Recover) is _coconut_type else _coconut_checkable(_Recover)):  #333 (line in Coconut source)
                _coconut_match_temp_48 = _coconut_match_data_fields(_coconut_case_match_to_2, _Recover, '_Recover', 2)  #333 (line in Coconut source)
                if _coconut_match_temp_48 is not None:  #333 (line in Coconut source)
                    _coconut_match_set_name_risky = _coconut_match_temp_48[0]  #333 (line in Coconut source)
                    _coconut_match_set_name_handler = _coconut_match_temp_48[1]  #333 (line in Coconut source)
                    _coconut_case_match_check_2 = True  #333 (line in Coconut source)
            if _coconut_case_match_check_2:  #333 (line in Coconut source)
                risky = _coconut_match_set_name_risky  #333 (line in Coconut source)
                handler = _coconut_match_set_name_handler  #333 (line in Coconut source)
            if _coconut_case_match_check_2 is True:  #333 (line in Coconut source)
                try:  #334 (line in Coconut source)
                    _coconut_tre_check_0 = _parse is _coconut_recursive_func_1  #334 (line in Coconut source)
                except _coconut.NameError:  #334 (line in Coconut source)
                    _coconut_tre_check_0 = False  #334 (line in Coconut source)
                if not TYPE_CHECKING and _coconut_tre_check_0:  #334 (line in Coconut source)
                    (node, idx, st, stack,) = (risky, idx, st, (_RecoverK(handler), stack),)  #334 (line in Coconut source)
                    continue  #334 (line in Coconut source)
                else:  #334 (line in Coconut source)
                    return _coconut_tail_call_of(_parse)(risky, idx, st, (_RecoverK(handler), stack))  #334 (line in Coconut source)

        if _coconut_case_match_check_2 is False:  #335 (line in Coconut source)
            if TYPE_CHECKING:  #335 (line in Coconut source)
                _coconut_case_match_to_2 = _coconut_case_match_to_2_orig  #335 (line in Coconut source)
                _coconut_match_set_name_observed = _coconut.unmatched  #335 (line in Coconut source)
                observed = _coconut.unmatched  #335 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_2, _Observe if TYPE_CHECKING or _coconut_type(_Observe) is _coconut_type else _coconut_checkable(_Observe)):  #335 (line in Coconut source)
                _coconut_match_temp_49 = _coconut_match_data_fields(_coconut_case_match_to_2, _Observe, '_Observe', 1)  #335 (line in Coconut source)
                if _coconut_match_temp_49 is not None:  #335 (line in Coconut source)
                    _coconut_match_set_name_observed = _coconut_match_temp_49[0]  #335 (line in Coconut source)
                    _coconut_case_match_check_2 = True  #335 (line in Coconut source)
            if _coconut_case_match_check_2:  #335 (line in Coconut source)
                observed = _coconut_match_set_name_observed  #335 (line in Coconut source)
            if _coconut_case_match_check_2 is True:  #335 (line in Coconut source)
                try:  #336 (line in Coconut source)
                    _coconut_tre_check_0 = _parse is _coconut_recursive_func_1  #336 (line in Coconut source)
                except _coconut.NameError:  #336 (line in Coconut source)
                    _coconut_tre_check_0 = False  #336 (line in Coconut source)
                if not TYPE_CHECKING and _coconut_tre_check_0:  #336 (line in Coconut source)
                    (node, idx, st, stack,) = (observed, idx, st, (_ObserveK(), stack),)  #336 (line in Coconut source)
                    continue  #336 (line in Coconut source)
                else:  #336 (line in Coconut source)
                    return _coconut_tail_call_of(_parse)(observed, idx, st, (_ObserveK(), stack))  #336 (line in Coconut source)

        if _coconut_case_match_check_2 is False:  #337 (line in Coconut source)
            if TYPE_CHECKING:  #337 (line in Coconut source)
                _coconut_case_match_to_2 = _coconut_case_match_to_2_orig  #337 (line in Coconut source)
                _coconut_match_set_name_watched = _coconut.unmatched  #337 (line in Coconut source)
                _coconut_match_set_name_report = _coconut.unmatched  #337 (line in Coconut source)
                watched = _coconut.unmatched  #337 (line in Coconut source)
                report = _coconut.unmatched  #337 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_2, _Watch if TYPE_CHECKING or _coconut_type(_Watch) is _coconut_type else _coconut_checkable(_Watch)):  #337 (line in Coconut source)
                _coconut_match_temp_50 = _coconut_match_data_fields(_coconut_case_match_to_2, _Watch, '_Watch', 2)  #337 (line in Coconut source)
                if _coconut_match_temp_50 is not None:  #337 (line in Coconut source)
                    _coconut_match_set_name_watched = _coconut_match_temp_50[0]  #337 (line in Coconut source)
                    _coconut_match_set_name_report = _coconut_match_temp_50[1]  #337 (line in Coconut source)
                    _coconut_case_match_check_2 = True  #337 (line in Coconut source)
            if _coconut_case_match_check_2:  #337 (line in Coconut source)
                watched = _coconut_match_set_name_watched  #337 (line in Coconut source)
                report = _coconut_match_set_name_report  #337 (line in Coconut source)
            if _coconut_case_match_check_2 is True:  #337 (line in Coconut source)
                try:  #338 (line in Coconut source)
                    _coconut_tre_check_0 = _parse is _coconut_recursive_func_1  #338 (line in Coconut source)
                except _coconut.NameError:  #338 (line in Coconut source)
                    _coconut_tre_check_0 = False  #338 (line in Coconut source)
                if not TYPE_CHECKING and _coconut_tre_check_0:  #338 (line in Coconut source)
                    (node, idx, st, stack,) = (watched, idx, st, (_WatchK(report, idx, st), stack),)  #338 (line in Coconut source)
                    continue  #338 (line in Coconut source)
                else:  #338 (line in Coconut source)
                    return _coconut_tail_call_of(_parse)(watched, idx, st, (_WatchK(report, idx, st), stack))  #338 (line in Coconut source)



        if _coconut_case_match_check_2 is False:  #303 (line in Coconut source)
            if TYPE_CHECKING:  #303 (line in Coconut source)
                _coconut_case_match_to_2 = _coconut_case_match_to_2_orig  #303 (line in Coconut source)
                if _coconut.isinstance(_coconut_case_match_to_2, _Prim) or _coconut.isinstance(_coconut_case_match_to_2, _Bind) or _coconut.isinstance(_coconut_case_match_to_2, _Map) or _coconut.isinstance(_coconut_case_match_to_2, _Pure) or _coconut.isinstance(_coconut_case_match_to_2, _Alt) or _coconut.isinstance(_coconut_case_match_to_2, _Label) or _coconut.isinstance(_coconut_case_match_to_2, _Many) or _coconut.isinstance(_coconut_case_match_to_2, _Lazy) or _coconut.isinstance(_coconut_case_match_to_2, _Try) or _coconut.isinstance(_coconut_case_match_to_2, _LookAhead) or _coconut.isinstance(_coconut_case_match_to_2, _NotFollowedBy) or _coconut.isinstance(_coconut_case_match_to_2, _Recover) or _coconut.isinstance(_coconut_case_match_to_2, _Observe) or _coconut.isinstance(_coconut_case_match_to_2, _Watch):  #303 (line in Coconut source)
                    _coconut.match_already_handled()  #303 (line in Coconut source)
                else:  #303 (line in Coconut source)
                    _coconut.match_must_be_total(_coconut_case_match_to_2)  #303 (line in Coconut source)
                    _coconut.match_unhandled(_coconut_case_match_to_2)  #303 (line in Coconut source)
                assert not _coconut.isinstance(node, (_Prim, _Bind, _Map, _Pure, _Alt, _Label, _Many, _Lazy, _Try, _LookAhead, _NotFollowedBy, _Recover, _Observe, _Watch))  #303 (line in Coconut source)
        return None  #302 (line in Coconut source)
_coconut_recursive_func_1 = _parse  #302 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_parse)  #302 (line in Coconut source)


@_coconut_tco  #341 (line in Coconut source)
def _succeed(ok: _Ok, stack: _Stack) -> _Reply:  #341 (line in Coconut source)
    while True:  #341 (line in Coconut source)
        if not stack:  #342 (line in Coconut source)
            return ok  #343 (line in Coconut source)
        frame: _Frame = stack[0]  #344 (line in Coconut source)
        above = stack[1]  #345 (line in Coconut source)
        _coconut_case_match_to_3 = frame  #346 (line in Coconut source)
        _coconut_case_match_check_3 = False  # type: _coconut.bool  #347 (line in Coconut source)
        if TYPE_CHECKING:  #347 (line in Coconut source)
            _coconut_case_match_to_3_orig = _coconut_case_match_to_3  #347 (line in Coconut source)
            _coconut_match_set_name_func = _coconut.unmatched  #347 (line in Coconut source)
            func = _coconut.unmatched  #347 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_3, _BindK if TYPE_CHECKING or _coconut_type(_BindK) is _coconut_type else _coconut_checkable(_BindK)):  #347 (line in Coconut source)
            _coconut_match_temp_51 = _coconut_case_match_to_3 if _coconut_type(_coconut_case_match_to_3) is _BindK and _coconut.len(_coconut_case_match_to_3) == 1 else _coconut_match_data_fields(_coconut_case_match_to_3, _BindK, '_BindK', 1)  #347 (line in Coconut source)
            if _coconut_match_temp_51 is not None:  #347 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_match_temp_51[0]  #347 (line in Coconut source)
                _coconut_case_match_check_3 = True  #347 (line in Coconut source)
        if _coconut_case_match_check_3:  #347 (line in Coconut source)
            func = _coconut_match_set_name_func  #347 (line in Coconut source)
        if _coconut_case_match_check_3 is True:  #347 (line in Coconut source)
            return _coconut_tail_call_of(_parse)(  #348 (line in Coconut source)
                asParsec(func(ok.value)),  #349 (line in Coconut source)
                ok.index,  #350 (line in Coconut source)
                ok.state,  #351 (line in Coconut source)
                _then(ok.hints, ok.consumed, above))  #352 (line in Coconut source)
        if _coconut_case_match_check_3 is False:  #354 (line in Coconut source)
            if TYPE_CHECKING:  #354 (line in Coconut source)
                _coconut_case_match_to_3 = _coconut_case_match_to_3_orig  #354 (line in Coconut source)
                _coconut_match_set_name_func = _coconut.unmatched  #354 (line in Coconut source)
                func = _coconut.unmatched  #354 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_3, _MapK if TYPE_CHECKING or _coconut_type(_MapK) is _coconut_type else _coconut_checkable(_MapK)):  #354 (line in Coconut source)
                _coconut_match_temp_52 = _coconut_case_match_to_3 if _coconut_type(_coconut_case_match_to_3) is _MapK and _coconut.len(_coconut_case_match_to_3) == 1 else _coconut_match_data_fields(_coconut_case_match_to_3, _MapK, '_MapK', 1)  #354 (line in Coconut source)
                if _coconut_match_temp_52 is not None:  #354 (line in Coconut source)
                    _coconut_match_set_name_func = _coconut_match_temp_52[0]  #354 (line in Coconut source)
                    _coconut_case_match_check_3 = True  #354 (line in Coconut source)
            if _coconut_case_match_check_3:  #354 (line in Coconut source)
                func = _coconut_match_set_name_func  #354 (line in Coconut source)
            if _coconut_case_match_check_3 is True:  #354 (line in Coconut source)
                try:  #355 (line in Coconut source)
                    _coconut_tre_check_0 = _succeed is _coconut_recursive_func_2  #355 (line in Coconut source)
                except _coconut.NameError:  #355 (line in Coconut source)
                    _coconut_tre_check_0 = False  #355 (line in Coconut source)
                if not TYPE_CHECKING and _coconut_tre_check_0:  #355 (line in Coconut source)
                    (ok, stack,) = (  #355 (line in Coconut source)
                        _Ok(func(ok.value), ok.index, ok.state, ok.hints, ok.consumed), above,)  #356 (line in Coconut source)
                    continue  #355 (line in Coconut source)
                else:  #355 (line in Coconut source)
                    return _coconut_tail_call_of(_succeed)(  #355 (line in Coconut source)
                        _Ok(func(ok.value), ok.index, ok.state, ok.hints, ok.consumed), above)  #356 (line in Coconut source)

        if _coconut_case_match_check_3 is False:  #358 (line in Coconut source)
            if TYPE_CHECKING:  #358 (line in Coconut source)
                _coconut_case_match_to_3 = _coconut_case_match_to_3_orig  #358 (line in Coconut source)
                _coconut_match_set_name_hints = _coconut.unmatched  #358 (line in Coconut source)
                _coconut_match_set_name_consumed = _coconut.unmatched  #358 (line in Coconut source)
                hints = _coconut.unmatched  #358 (line in Coconut source)
                consumed = _coconut.unmatched  #358 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_3, _ThenK if TYPE_CHECKING or _coconut_type(_ThenK) is _coconut_type else _coconut_checkable(_ThenK)):  #358 (line in Coconut source)
                _coconut_match_temp_53 = _coconut_case_match_to_3 if _coconut_type(_coconut_case_match_to_3) is _ThenK and _coconut.len(_coconut_case_match_to_3) == 2 else _coconut_match_data_fields(_coconut_case_match_to_3, _ThenK, '_ThenK', 2)  #358 (line in Coconut source)
                if _coconut_match_temp_53 is not None:  #358 (line in Coconut source)
                    _coconut_match_set_name_hints = _coconut_match_temp_53[0]  #358 (line in Coconut source)
                    _coconut_match_set_name_consumed = _coconut_match_temp_53[1]  #358 (line in Coconut source)
                    _coconut_case_match_check_3 = True  #358 (line in Coconut source)
            if _coconut_case_match_check_3:  #358 (line in Coconut source)
                hints = _coconut_match_set_name_hints  #358 (line in Coconut source)
                consumed = _coconut_match_set_name_consumed  #358 (line in Coconut source)
            if _coconut_case_match_check_3 is True:  #358 (line in Coconut source)
                try:  #359 (line in Coconut source)
                    _coconut_tre_check_0 = _succeed is _coconut_recursive_func_2  #359 (line in Coconut source)
                except _coconut.NameError:  #359 (line in Coconut source)
                    _coconut_tre_check_0 = False  #359 (line in Coconut source)
                if not TYPE_CHECKING and _coconut_tre_check_0:  #359 (line in Coconut source)
                    (ok, stack,) = (  #359 (line in Coconut source)
                        ok if ok.consumed else _Ok(  #360 (line in Coconut source)
                            ok.value, ok.index, ok.state, hints | ok.hints, consumed),  #361 (line in Coconut source)
                        above,)  #363 (line in Coconut source)
                    continue  #359 (line in Coconut source)
                else:  #359 (line in Coconut source)
                    return _coconut_tail_call_of(_succeed)(  #359 (line in Coconut source)
                        ok if ok.consumed else _Ok(  #360 (line in Coconut source)
                            ok.value, ok.index, ok.state, hints | ok.hints, consumed),  #361 (line in Coconut source)
                        above)  #363 (line in Coconut source)

        if _coconut_case_match_check_3 is False:  #365 (line in Coconut source)
            if TYPE_CHECKING:  #365 (line in Coconut source)
                _coconut_case_match_to_3 = _coconut_case_match_to_3_orig  #365 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_3, _AltK if TYPE_CHECKING or _coconut_type(_AltK) is _coconut_type else _coconut_checkable(_AltK)):  #365 (line in Coconut source)
                _coconut_match_temp_54 = _coconut_case_match_to_3 if _coconut_type(_coconut_case_match_to_3) is _AltK and _coconut.len(_coconut_case_match_to_3) == 3 else _coconut_match_data_fields(_coconut_case_match_to_3, _AltK, '_AltK', 3)  #365 (line in Coconut source)
                if _coconut_match_temp_54 is not None:  #365 (line in Coconut source)
                    _coconut_case_match_check_3 = True  #365 (line in Coconut source)
            if _coconut_case_match_check_3 is True:  #365 (line in Coconut source)
                try:  #366 (line in Coconut source)
                    _coconut_tre_check_0 = _succeed is _coconut_recursive_func_2  #366 (line in Coconut source)
                except _coconut.NameError:  #366 (line in Coconut source)
                    _coconut_tre_check_0 = False  #366 (line in Coconut source)
                if not TYPE_CHECKING and _coconut_tre_check_0:  #366 (line in Coconut source)
                    (ok, stack,) = (ok, above,)  #366 (line in Coconut source)
                    continue  #366 (line in Coconut source)
                else:  #366 (line in Coconut source)
                    return _coconut_tail_call_of(_succeed)(ok, above)  #366 (line in Coconut source)

        if _coconut_case_match_check_3 is False:  #367 (line in Coconut source)
            if TYPE_CHECKING:  #367 (line in Coconut source)
                _coconut_case_match_to_3 = _coconut_case_match_to_3_orig  #367 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_3, _TryK if TYPE_CHECKING or _coconut_type(_TryK) is _coconut_type else _coconut_checkable(_TryK)):  #367 (line in Coconut source)
                _coconut_match_temp_55 = _coconut_case_match_to_3 if _coconut_type(_coconut_case_match_to_3) is _TryK and _coconut.len(_coconut_case_match_to_3) == 2 else _coconut_match_data_fields(_coconut_case_match_to_3, _TryK, '_TryK', 2)  #367 (line in Coconut source)
                if _coconut_match_temp_55 is not None:  #367 (line in Coconut source)
                    _coconut_case_match_check_3 = True  #367 (line in Coconut source)
            if _coconut_case_match_check_3 is True:  #367 (line in Coconut source)
                try:  #368 (line in Coconut source)
                    _coconut_tre_check_0 = _succeed is _coconut_recursive_func_2  #368 (line in Coconut source)
                except _coconut.NameError:  #368 (line in Coconut source)
                    _coconut_tre_check_0 = False  #368 (line in Coconut source)
                if not TYPE_CHECKING and _coconut_tre_check_0:  #368 (line in Coconut source)
                    (ok, stack,) = (ok, above,)  #368 (line in Coconut source)
                    continue  #368 (line in Coconut source)
                else:  #368 (line in Coconut source)
                    return _coconut_tail_call_of(_succeed)(ok, above)  #368 (line in Coconut source)

        if _coconut_case_match_check_3 is False:  #369 (line in Coconut source)
            if TYPE_CHECKING:  #369 (line in Coconut source)
                _coconut_case_match_to_3 = _coconut_case_match_to_3_orig  #369 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_3, _RecoverK if TYPE_CHECKING or _coconut_type(_RecoverK) is _coconut_type else _coconut_checkable(_RecoverK)):  #369 (line in Coconut source)
                _coconut_match_temp_56 = _coconut_case_match_to_3 if _coconut_type(_coconut_case_match_to_3) is _RecoverK and _coconut.len(_coconut_case_match_to_3) == 1 else _coconut_match_data_fields(_coconut_case_match_to_3, _RecoverK, '_RecoverK', 1)  #369 (line in Coconut source)
                if _coconut_match_temp_56 is not None:  #369 (line in Coconut source)
                    _coconut_case_match_check_3 = True  #369 (line in Coconut source)
            if _coconut_case_match_check_3 is True:  #369 (line in Coconut source)
                try:  #370 (line in Coconut source)
                    _coconut_tre_check_0 = _succeed is _coconut_recursive_func_2  #370 (line in Coconut source)
                except _coconut.NameError:  #370 (line in Coconut source)
                    _coconut_tre_check_0 = False  #370 (line in Coconut source)
                if not TYPE_CHECKING and _coconut_tre_check_0:  #370 (line in Coconut source)
                    (ok, stack,) = (ok, above,)  #370 (line in Coconut source)
                    continue  #370 (line in Coconut source)
                else:  #370 (line in Coconut source)
                    return _coconut_tail_call_of(_succeed)(ok, above)  #370 (line in Coconut source)

        if _coconut_case_match_check_3 is False:  #371 (line in Coconut source)
            if TYPE_CHECKING:  #371 (line in Coconut source)
                _coconut_case_match_to_3 = _coconut_case_match_to_3_orig  #371 (line in Coconut source)
                _coconut_match_set_name_name = _coconut.unmatched  #371 (line in Coconut source)
                name = _coconut.unmatched  #371 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_3, _LabelK if TYPE_CHECKING or _coconut_type(_LabelK) is _coconut_type else _coconut_checkable(_LabelK)):  #371 (line in Coconut source)
                _coconut_match_temp_57 = _coconut_case_match_to_3 if _coconut_type(_coconut_case_match_to_3) is _LabelK and _coconut.len(_coconut_case_match_to_3) == 1 else _coconut_match_data_fields(_coconut_case_match_to_3, _LabelK, '_LabelK', 1)  #371 (line in Coconut source)
                if _coconut_match_temp_57 is not None:  #371 (line in Coconut source)
                    _coconut_match_set_name_name = _coconut_match_temp_57[0]  #371 (line in Coconut source)
                    _coconut_case_match_check_3 = True  #371 (line in Coconut source)
            if _coconut_case_match_check_3:  #371 (line in Coconut source)
                name = _coconut_match_set_name_name  #371 (line in Coconut source)
            if _coconut_case_match_check_3 is True:  #371 (line in Coconut source)
                relabel = ok.hints and (not name or not ok.consumed)  #372 (line in Coconut source)
                try:  #373 (line in Coconut source)
                    _coconut_tre_check_0 = _succeed is _coconut_recursive_func_2  #373 (line in Coconut source)
                except _coconut.NameError:  #373 (line in Coconut source)
                    _coconut_tre_check_0 = False  #373 (line in Coconut source)
                if not TYPE_CHECKING and _coconut_tre_check_0:  #373 (line in Coconut source)
                    (ok, stack,) = (  #373 (line in Coconut source)
                        ok._replace(  #374 (line in Coconut source)
                            hints=_coconut.frozenset([Label(name)]) if name else _no_hints  #375 (line in Coconut source)
                        ) if relabel else ok,  #376 (line in Coconut source)
                        above,)  #377 (line in Coconut source)
                    continue  #373 (line in Coconut source)
                else:  #373 (line in Coconut source)
                    return _coconut_tail_call_of(_succeed)(  #373 (line in Coconut source)
                        ok._replace(  #374 (line in Coconut source)
                            hints=_coconut.frozenset([Label(name)]) if name else _no_hints  #375 (line in Coconut source)
                        ) if relabel else ok,  #376 (line in Coconut source)
                        above)  #377 (line in Coconut source)

        if _coconut_case_match_check_3 is False:  #379 (line in Coconut source)
            if TYPE_CHECKING:  #379 (line in Coconut source)
                _coconut_case_match_to_3 = _coconut_case_match_to_3_orig  #379 (line in Coconut source)
                _coconut_match_set_name_repeated = _coconut.unmatched  #379 (line in Coconut source)
                _coconut_match_set_name_items = _coconut.unmatched  #379 (line in Coconut source)
                repeated = _coconut.unmatched  #379 (line in Coconut source)
                items = _coconut.unmatched  #379 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_3, _ManyK if TYPE_CHECKING or _coconut_type(_ManyK) is _coconut_type else _coconut_checkable(_ManyK)):  #379 (line in Coconut source)
                _coconut_match_temp_58 = _coconut_case_match_to_3 if _coconut_type(_coconut_case_match_to_3) is _ManyK and _coconut.len(_coconut_case_match_to_3) == 5 else _coconut_match_data_fields(_coconut_case_match_to_3, _ManyK, '_ManyK', 5)  #379 (line in Coconut source)
                if _coconut_match_temp_58 is not None:  #379 (line in Coconut source)
                    _coconut_match_set_name_repeated = _coconut_match_temp_58[0]  #379 (line in Coconut source)
                    _coconut_match_set_name_items = _coconut_match_temp_58[1]  #379 (line in Coconut source)
                    _coconut_case_match_check_3 = True  #379 (line in Coconut source)
            if _coconut_case_match_check_3:  #379 (line in Coconut source)
                repeated = _coconut_match_set_name_repeated  #379 (line in Coconut source)
                items = _coconut_match_set_name_items  #379 (line in Coconut source)
            if _coconut_case_match_check_3 is True:  #379 (line in Coconut source)
                if not ok.consumed:  #380 (line in Coconut source)
                    raise ValueError(  #381 (line in Coconut source)
                        "Text.Megaparsec: many is applied to a parser that succeeds without consuming input")  #382 (line in Coconut source)
                return _coconut_tail_call_of(_parse)(  #384 (line in Coconut source)
                    repeated,  #385 (line in Coconut source)
                    ok.index,  #386 (line in Coconut source)
                    ok.state, (  #387 (line in Coconut source)
                        _ManyK(repeated, (ok.value, items), ok.index, ok.state, ok.hints),  #389 (line in Coconut source)
                        above))  #390 (line in Coconut source)
        if _coconut_case_match_check_3 is False:  #393 (line in Coconut source)
            if TYPE_CHECKING:  #393 (line in Coconut source)
                _coconut_case_match_to_3 = _coconut_case_match_to_3_orig  #393 (line in Coconut source)
                _coconut_match_set_name_err = _coconut.unmatched  #393 (line in Coconut source)
                err = _coconut.unmatched  #393 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_3, _OrElseK if TYPE_CHECKING or _coconut_type(_OrElseK) is _coconut_type else _coconut_checkable(_OrElseK)):  #393 (line in Coconut source)
                _coconut_match_temp_59 = _coconut_case_match_to_3 if _coconut_type(_coconut_case_match_to_3) is _OrElseK and _coconut.len(_coconut_case_match_to_3) == 4 else _coconut_match_data_fields(_coconut_case_match_to_3, _OrElseK, '_OrElseK', 4)  #393 (line in Coconut source)
                if _coconut_match_temp_59 is not None:  #393 (line in Coconut source)
                    _coconut_match_set_name_err = _coconut_match_temp_59[0]  #393 (line in Coconut source)
                    _coconut_case_match_check_3 = True  #393 (line in Coconut source)
            if _coconut_case_match_check_3:  #393 (line in Coconut source)
                err = _coconut_match_set_name_err  #393 (line in Coconut source)
            if _coconut_case_match_check_3 is True:  #393 (line in Coconut source)
                try:  #394 (line in Coconut source)
                    _coconut_tre_check_0 = _succeed is _coconut_recursive_func_2  #394 (line in Coconut source)
                except _coconut.NameError:  #394 (line in Coconut source)
                    _coconut_tre_check_0 = False  #394 (line in Coconut source)
                if not TYPE_CHECKING and _coconut_tre_check_0:  #394 (line in Coconut source)
                    (ok, stack,) = (  #394 (line in Coconut source)
                        ok if ok.consumed  #395 (line in Coconut source)
                        else ok._replace(  #396 (line in Coconut source)
                            hints=_to_hints(err, ok.index + ok.state.shift) | ok.hints),  #397 (line in Coconut source)
                        above,)  #399 (line in Coconut source)
                    continue  #394 (line in Coconut source)
                else:  #394 (line in Coconut source)
                    return _coconut_tail_call_of(_succeed)(  #394 (line in Coconut source)
                        ok if ok.consumed  #395 (line in Coconut source)
                        else ok._replace(  #396 (line in Coconut source)
                            hints=_to_hints(err, ok.index + ok.state.shift) | ok.hints),  #397 (line in Coconut source)
                        above)  #399 (line in Coconut source)

        if _coconut_case_match_check_3 is False:  #401 (line in Coconut source)
            if TYPE_CHECKING:  #401 (line in Coconut source)
                _coconut_case_match_to_3 = _coconut_case_match_to_3_orig  #401 (line in Coconut source)
                _coconut_match_set_name_start = _coconut.unmatched  #401 (line in Coconut source)
                _coconut_match_set_name_st = _coconut.unmatched  #401 (line in Coconut source)
                start = _coconut.unmatched  #401 (line in Coconut source)
                st = _coconut.unmatched  #401 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_3, _LookAheadK if TYPE_CHECKING or _coconut_type(_LookAheadK) is _coconut_type else _coconut_checkable(_LookAheadK)):  #401 (line in Coconut source)
                _coconut_match_temp_60 = _coconut_case_match_to_3 if _coconut_type(_coconut_case_match_to_3) is _LookAheadK and _coconut.len(_coconut_case_match_to_3) == 2 else _coconut_match_data_fields(_coconut_case_match_to_3, _LookAheadK, '_LookAheadK', 2)  #401 (line in Coconut source)
                if _coconut_match_temp_60 is not None:  #401 (line in Coconut source)
                    _coconut_match_set_name_start = _coconut_match_temp_60[0]  #401 (line in Coconut source)
                    _coconut_match_set_name_st = _coconut_match_temp_60[1]  #401 (line in Coconut source)
                    _coconut_case_match_check_3 = True  #401 (line in Coconut source)
            if _coconut_case_match_check_3:  #401 (line in Coconut source)
                start = _coconut_match_set_name_start  #401 (line in Coconut source)
                st = _coconut_match_set_name_st  #401 (line in Coconut source)
            if _coconut_case_match_check_3 is True:  #401 (line in Coconut source)
                try:  #402 (line in Coconut source)
                    _coconut_tre_check_0 = _succeed is _coconut_recursive_func_2  #402 (line in Coconut source)
                except _coconut.NameError:  #402 (line in Coconut source)
                    _coconut_tre_check_0 = False  #402 (line in Coconut source)
                if not TYPE_CHECKING and _coconut_tre_check_0:  #402 (line in Coconut source)
                    (ok, stack,) = (_Ok(ok.value, start, st, _no_hints, False), above,)  #402 (line in Coconut source)
                    continue  #402 (line in Coconut source)
                else:  #402 (line in Coconut source)
                    return _coconut_tail_call_of(_succeed)(_Ok(ok.value, start, st, _no_hints, False), above)  #402 (line in Coconut source)

        if _coconut_case_match_check_3 is False:  #403 (line in Coconut source)
            if TYPE_CHECKING:  #403 (line in Coconut source)
                _coconut_case_match_to_3 = _coconut_case_match_to_3_orig  #403 (line in Coconut source)
                _coconut_match_set_name_start = _coconut.unmatched  #403 (line in Coconut source)
                _coconut_match_set_name_st = _coconut.unmatched  #403 (line in Coconut source)
                start = _coconut.unmatched  #403 (line in Coconut source)
                st = _coconut.unmatched  #403 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_3, _NotFollowedByK if TYPE_CHECKING or _coconut_type(_NotFollowedByK) is _coconut_type else _coconut_checkable(_NotFollowedByK)):  #403 (line in Coconut source)
                _coconut_match_temp_61 = _coconut_case_match_to_3 if _coconut_type(_coconut_case_match_to_3) is _NotFollowedByK and _coconut.len(_coconut_case_match_to_3) == 2 else _coconut_match_data_fields(_coconut_case_match_to_3, _NotFollowedByK, '_NotFollowedByK', 2)  #403 (line in Coconut source)
                if _coconut_match_temp_61 is not None:  #403 (line in Coconut source)
                    _coconut_match_set_name_start = _coconut_match_temp_61[0]  #403 (line in Coconut source)
                    _coconut_match_set_name_st = _coconut_match_temp_61[1]  #403 (line in Coconut source)
                    _coconut_case_match_check_3 = True  #403 (line in Coconut source)
            if _coconut_case_match_check_3:  #403 (line in Coconut source)
                start = _coconut_match_set_name_start  #403 (line in Coconut source)
                st = _coconut_match_set_name_st  #403 (line in Coconut source)
            if _coconut_case_match_check_3 is True:  #403 (line in Coconut source)
                return _coconut_tail_call_of(_fail)(_failed(st, start, Just(_item_at(st, start)), _no_hints), above)  #404 (line in Coconut source)
        if _coconut_case_match_check_3 is False:  #405 (line in Coconut source)
            if TYPE_CHECKING:  #405 (line in Coconut source)
                _coconut_case_match_to_3 = _coconut_case_match_to_3_orig  #405 (line in Coconut source)
                _coconut_match_set_name_failed = _coconut.unmatched  #405 (line in Coconut source)
                failed = _coconut.unmatched  #405 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_3, _RecoveringK if TYPE_CHECKING or _coconut_type(_RecoveringK) is _coconut_type else _coconut_checkable(_RecoveringK)):  #405 (line in Coconut source)
                _coconut_match_temp_62 = _coconut_case_match_to_3 if _coconut_type(_coconut_case_match_to_3) is _RecoveringK and _coconut.len(_coconut_case_match_to_3) == 1 else _coconut_match_data_fields(_coconut_case_match_to_3, _RecoveringK, '_RecoveringK', 1)  #405 (line in Coconut source)
                if _coconut_match_temp_62 is not None:  #405 (line in Coconut source)
                    _coconut_match_set_name_failed = _coconut_match_temp_62[0]  #405 (line in Coconut source)
                    _coconut_case_match_check_3 = True  #405 (line in Coconut source)
            if _coconut_case_match_check_3:  #405 (line in Coconut source)
                failed = _coconut_match_set_name_failed  #405 (line in Coconut source)
            if _coconut_case_match_check_3 is True:  #405 (line in Coconut source)
                try:  #406 (line in Coconut source)
                    _coconut_tre_check_0 = _succeed is _coconut_recursive_func_2  #406 (line in Coconut source)
                except _coconut.NameError:  #406 (line in Coconut source)
                    _coconut_tre_check_0 = False  #406 (line in Coconut source)
                if not TYPE_CHECKING and _coconut_tre_check_0:  #406 (line in Coconut source)
                    (ok, stack,) = (  #406 (line in Coconut source)
                        ok._replace(  #407 (line in Coconut source)
                            hints=(  #408 (line in Coconut source)
                                _no_hints if ok.consumed and failed.consumed  #409 (line in Coconut source)
                                else _to_hints(failed.err, ok.index + ok.state.shift))),  #410 (line in Coconut source)
                        above,)  #413 (line in Coconut source)
                    continue  #406 (line in Coconut source)
                else:  #406 (line in Coconut source)
                    return _coconut_tail_call_of(_succeed)(  #406 (line in Coconut source)
                        ok._replace(  #407 (line in Coconut source)
                            hints=(  #408 (line in Coconut source)
                                _no_hints if ok.consumed and failed.consumed  #409 (line in Coconut source)
                                else _to_hints(failed.err, ok.index + ok.state.shift))),  #410 (line in Coconut source)
                        above)  #413 (line in Coconut source)

        if _coconut_case_match_check_3 is False:  #415 (line in Coconut source)
            if TYPE_CHECKING:  #415 (line in Coconut source)
                _coconut_case_match_to_3 = _coconut_case_match_to_3_orig  #415 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_3, _ObserveK if TYPE_CHECKING or _coconut_type(_ObserveK) is _coconut_type else _coconut_checkable(_ObserveK)):  #415 (line in Coconut source)
                _coconut_match_temp_63 = _coconut_case_match_to_3 if _coconut_type(_coconut_case_match_to_3) is _ObserveK and _coconut.len(_coconut_case_match_to_3) == 0 else _coconut_match_data_fields(_coconut_case_match_to_3, _ObserveK, '_ObserveK', 0)  #415 (line in Coconut source)
                if _coconut_match_temp_63 is not None:  #415 (line in Coconut source)
                    _coconut_case_match_check_3 = True  #415 (line in Coconut source)
            if _coconut_case_match_check_3 is True:  #415 (line in Coconut source)
                try:  #416 (line in Coconut source)
                    _coconut_tre_check_0 = _succeed is _coconut_recursive_func_2  #416 (line in Coconut source)
                except _coconut.NameError:  #416 (line in Coconut source)
                    _coconut_tre_check_0 = False  #416 (line in Coconut source)
                if not TYPE_CHECKING and _coconut_tre_check_0:  #416 (line in Coconut source)
                    (ok, stack,) = (ok._replace(value=Right(ok.value)), above,)  #416 (line in Coconut source)
                    continue  #416 (line in Coconut source)
                else:  #416 (line in Coconut source)
                    return _coconut_tail_call_of(_succeed)(ok._replace(value=Right(ok.value)), above)  #416 (line in Coconut source)

        if _coconut_case_match_check_3 is False:  #417 (line in Coconut source)
            if TYPE_CHECKING:  #417 (line in Coconut source)
                _coconut_case_match_to_3 = _coconut_case_match_to_3_orig  #417 (line in Coconut source)
                _coconut_match_set_name_report = _coconut.unmatched  #417 (line in Coconut source)
                _coconut_match_set_name_start = _coconut.unmatched  #417 (line in Coconut source)
                _coconut_match_set_name_st = _coconut.unmatched  #417 (line in Coconut source)
                report = _coconut.unmatched  #417 (line in Coconut source)
                start = _coconut.unmatched  #417 (line in Coconut source)
                st = _coconut.unmatched  #417 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_3, _WatchK if TYPE_CHECKING or _coconut_type(_WatchK) is _coconut_type else _coconut_checkable(_WatchK)):  #417 (line in Coconut source)
                _coconut_match_temp_64 = _coconut_case_match_to_3 if _coconut_type(_coconut_case_match_to_3) is _WatchK and _coconut.len(_coconut_case_match_to_3) == 3 else _coconut_match_data_fields(_coconut_case_match_to_3, _WatchK, '_WatchK', 3)  #417 (line in Coconut source)
                if _coconut_match_temp_64 is not None:  #417 (line in Coconut source)
                    _coconut_match_set_name_report = _coconut_match_temp_64[0]  #417 (line in Coconut source)
                    _coconut_match_set_name_start = _coconut_match_temp_64[1]  #417 (line in Coconut source)
                    _coconut_match_set_name_st = _coconut_match_temp_64[2]  #417 (line in Coconut source)
                    _coconut_case_match_check_3 = True  #417 (line in Coconut source)
            if _coconut_case_match_check_3:  #417 (line in Coconut source)
                report = _coconut_match_set_name_report  #417 (line in Coconut source)
                start = _coconut_match_set_name_start  #417 (line in Coconut source)
                st = _coconut_match_set_name_st  #417 (line in Coconut source)
            if _coconut_case_match_check_3 is True:  #417 (line in Coconut source)
                report(st, start, ok)  #418 (line in Coconut source)
                try:  #419 (line in Coconut source)
                    _coconut_tre_check_0 = _succeed is _coconut_recursive_func_2  #419 (line in Coconut source)
                except _coconut.NameError:  #419 (line in Coconut source)
                    _coconut_tre_check_0 = False  #419 (line in Coconut source)
                if not TYPE_CHECKING and _coconut_tre_check_0:  #419 (line in Coconut source)
                    (ok, stack,) = (ok, above,)  #419 (line in Coconut source)
                    continue  #419 (line in Coconut source)
                else:  #419 (line in Coconut source)
                    return _coconut_tail_call_of(_succeed)(ok, above)  #419 (line in Coconut source)



        if _coconut_case_match_check_3 is False:  #346 (line in Coconut source)
            if TYPE_CHECKING:  #346 (line in Coconut source)
                _coconut_case_match_to_3 = _coconut_case_match_to_3_orig  #346 (line in Coconut source)
                if _coconut.isinstance(_coconut_case_match_to_3, _BindK) or _coconut.isinstance(_coconut_case_match_to_3, _MapK) or _coconut.isinstance(_coconut_case_match_to_3, _ThenK) or _coconut.isinstance(_coconut_case_match_to_3, _AltK) or _coconut.isinstance(_coconut_case_match_to_3, _TryK) or _coconut.isinstance(_coconut_case_match_to_3, _RecoverK) or _coconut.isinstance(_coconut_case_match_to_3, _LabelK) or _coconut.isinstance(_coconut_case_match_to_3, _ManyK) or _coconut.isinstance(_coconut_case_match_to_3, _OrElseK) or _coconut.isinstance(_coconut_case_match_to_3, _LookAheadK) or _coconut.isinstance(_coconut_case_match_to_3, _NotFollowedByK) or _coconut.isinstance(_coconut_case_match_to_3, _RecoveringK) or _coconut.isinstance(_coconut_case_match_to_3, _ObserveK) or _coconut.isinstance(_coconut_case_match_to_3, _WatchK):  #346 (line in Coconut source)
                    _coconut.match_already_handled()  #346 (line in Coconut source)
                else:  #346 (line in Coconut source)
                    _coconut.match_must_be_total(_coconut_case_match_to_3)  #346 (line in Coconut source)
                    _coconut.match_unhandled(_coconut_case_match_to_3)  #346 (line in Coconut source)
                assert not _coconut.isinstance(frame, (_BindK, _MapK, _ThenK, _AltK, _TryK, _RecoverK, _LabelK, _ManyK, _OrElseK, _LookAheadK, _NotFollowedByK, _RecoveringK, _ObserveK, _WatchK))  #346 (line in Coconut source)
        return None  #341 (line in Coconut source)
_coconut_recursive_func_2 = _succeed  #341 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_succeed)  #341 (line in Coconut source)


def _then(hints: _Hints, consumed: bool, stack: _Stack) -> _Stack:  #422 (line in Coconut source)
    """
    The stack for what comes after a parser with these hints. Consecutive
    frames are combined into one, so a long chain of binds takes constant space.
    """  #426 (line in Coconut source)
    if stack and (isinstance)(stack[0], _ThenK):  #427 (line in Coconut source)
        above, rest = stack  #428 (line in Coconut source)
        return (  #429 (line in Coconut source)
            _ThenK(  #430 (line in Coconut source)
                hints if consumed else above.hints | hints, consumed or above.consumed),  #431 (line in Coconut source)
            rest)  #433 (line in Coconut source)
    return (_ThenK(hints, consumed), stack) if hints or consumed else stack  #435 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_then)  #422 (line in Coconut source)


@_coconut_tco  #438 (line in Coconut source)
def _fail(failed: _Failed, stack: _Stack) -> _Reply:  #438 (line in Coconut source)
    while True:  #438 (line in Coconut source)
        if not stack:  #439 (line in Coconut source)
            return failed  #440 (line in Coconut source)
        frame: _Frame = stack[0]  #441 (line in Coconut source)
        above = stack[1]  #442 (line in Coconut source)
        _coconut_case_match_to_4 = frame  #443 (line in Coconut source)
        _coconut_case_match_check_4 = False  # type: _coconut.bool  #444 (line in Coconut source)
        if TYPE_CHECKING:  #444 (line in Coconut source)
            _coconut_case_match_to_4_orig = _coconut_case_match_to_4  #444 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_4, _BindK if TYPE_CHECKING or _coconut_type(_BindK) is _coconut_type else _coconut_checkable(_BindK)):  #444 (line in Coconut source)
            _coconut_match_temp_65 = _coconut_case_match_to_4 if _coconut_type(_coconut_case_match_to_4) is _BindK and _coconut.len(_coconut_case_match_to_4) == 1 else _coconut_match_data_fields(_coconut_case_match_to_4, _BindK, '_BindK', 1)  #444 (line in Coconut source)
            if _coconut_match_temp_65 is not None:  #444 (line in Coconut source)
                _coconut_case_match_check_4 = True  #444 (line in Coconut source)
        if _coconut_case_match_check_4 is True:  #444 (line in Coconut source)
            try:  #445 (line in Coconut source)
                _coconut_tre_check_0 = _fail is _coconut_recursive_func_3  #445 (line in Coconut source)
            except _coconut.NameError:  #445 (line in Coconut source)
                _coconut_tre_check_0 = False  #445 (line in Coconut source)
            if not TYPE_CHECKING and _coconut_tre_check_0:  #445 (line in Coconut source)
                (failed, stack,) = (failed, above,)  #445 (line in Coconut source)
                continue  #445 (line in Coconut source)
            else:  #445 (line in Coconut source)
                return _coconut_tail_call_of(_fail)(failed, above)  #445 (line in Coconut source)

        if _coconut_case_match_check_4 is False:  #446 (line in Coconut source)
            if TYPE_CHECKING:  #446 (line in Coconut source)
                _coconut_case_match_to_4 = _coconut_case_match_to_4_orig  #446 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_4, _MapK if TYPE_CHECKING or _coconut_type(_MapK) is _coconut_type else _coconut_checkable(_MapK)):  #446 (line in Coconut source)
                _coconut_match_temp_66 = _coconut_case_match_to_4 if _coconut_type(_coconut_case_match_to_4) is _MapK and _coconut.len(_coconut_case_match_to_4) == 1 else _coconut_match_data_fields(_coconut_case_match_to_4, _MapK, '_MapK', 1)  #446 (line in Coconut source)
                if _coconut_match_temp_66 is not None:  #446 (line in Coconut source)
                    _coconut_case_match_check_4 = True  #446 (line in Coconut source)
            if _coconut_case_match_check_4 is True:  #446 (line in Coconut source)
                try:  #447 (line in Coconut source)
                    _coconut_tre_check_0 = _fail is _coconut_recursive_func_3  #447 (line in Coconut source)
                except _coconut.NameError:  #447 (line in Coconut source)
                    _coconut_tre_check_0 = False  #447 (line in Coconut source)
                if not TYPE_CHECKING and _coconut_tre_check_0:  #447 (line in Coconut source)
                    (failed, stack,) = (failed, above,)  #447 (line in Coconut source)
                    continue  #447 (line in Coconut source)
                else:  #447 (line in Coconut source)
                    return _coconut_tail_call_of(_fail)(failed, above)  #447 (line in Coconut source)

        if _coconut_case_match_check_4 is False:  #448 (line in Coconut source)
            if TYPE_CHECKING:  #448 (line in Coconut source)
                _coconut_case_match_to_4 = _coconut_case_match_to_4_orig  #448 (line in Coconut source)
                _coconut_match_set_name_hints = _coconut.unmatched  #448 (line in Coconut source)
                _coconut_match_set_name_consumed = _coconut.unmatched  #448 (line in Coconut source)
                hints = _coconut.unmatched  #448 (line in Coconut source)
                consumed = _coconut.unmatched  #448 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_4, _ThenK if TYPE_CHECKING or _coconut_type(_ThenK) is _coconut_type else _coconut_checkable(_ThenK)):  #448 (line in Coconut source)
                _coconut_match_temp_67 = _coconut_case_match_to_4 if _coconut_type(_coconut_case_match_to_4) is _ThenK and _coconut.len(_coconut_case_match_to_4) == 2 else _coconut_match_data_fields(_coconut_case_match_to_4, _ThenK, '_ThenK', 2)  #448 (line in Coconut source)
                if _coconut_match_temp_67 is not None:  #448 (line in Coconut source)
                    _coconut_match_set_name_hints = _coconut_match_temp_67[0]  #448 (line in Coconut source)
                    _coconut_match_set_name_consumed = _coconut_match_temp_67[1]  #448 (line in Coconut source)
                    _coconut_case_match_check_4 = True  #448 (line in Coconut source)
            if _coconut_case_match_check_4:  #448 (line in Coconut source)
                hints = _coconut_match_set_name_hints  #448 (line in Coconut source)
                consumed = _coconut_match_set_name_consumed  #448 (line in Coconut source)
            if _coconut_case_match_check_4 is True:  #448 (line in Coconut source)
                try:  #449 (line in Coconut source)
                    _coconut_tre_check_0 = _fail is _coconut_recursive_func_3  #449 (line in Coconut source)
                except _coconut.NameError:  #449 (line in Coconut source)
                    _coconut_tre_check_0 = False  #449 (line in Coconut source)
                if not TYPE_CHECKING and _coconut_tre_check_0:  #449 (line in Coconut source)
                    (failed, stack,) = (  #449 (line in Coconut source)
                        failed if failed.consumed  #450 (line in Coconut source)
                        else _Failed(  #451 (line in Coconut source)
                            _with_hints(hints, failed.err), failed.index, failed.state, consumed),  #452 (line in Coconut source)
                        above,)  #454 (line in Coconut source)
                    continue  #449 (line in Coconut source)
                else:  #449 (line in Coconut source)
                    return _coconut_tail_call_of(_fail)(  #449 (line in Coconut source)
                        failed if failed.consumed  #450 (line in Coconut source)
                        else _Failed(  #451 (line in Coconut source)
                            _with_hints(hints, failed.err), failed.index, failed.state, consumed),  #452 (line in Coconut source)
                        above)  #454 (line in Coconut source)

        if _coconut_case_match_check_4 is False:  #456 (line in Coconut source)
            if TYPE_CHECKING:  #456 (line in Coconut source)
                _coconut_case_match_to_4 = _coconut_case_match_to_4_orig  #456 (line in Coconut source)
                _coconut_match_set_name_right = _coconut.unmatched  #456 (line in Coconut source)
                _coconut_match_set_name_start = _coconut.unmatched  #456 (line in Coconut source)
                _coconut_match_set_name_st = _coconut.unmatched  #456 (line in Coconut source)
                right = _coconut.unmatched  #456 (line in Coconut source)
                start = _coconut.unmatched  #456 (line in Coconut source)
                st = _coconut.unmatched  #456 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_4, _AltK if TYPE_CHECKING or _coconut_type(_AltK) is _coconut_type else _coconut_checkable(_AltK)):  #456 (line in Coconut source)
                _coconut_match_temp_68 = _coconut_case_match_to_4 if _coconut_type(_coconut_case_match_to_4) is _AltK and _coconut.len(_coconut_case_match_to_4) == 3 else _coconut_match_data_fields(_coconut_case_match_to_4, _AltK, '_AltK', 3)  #456 (line in Coconut source)
                if _coconut_match_temp_68 is not None:  #456 (line in Coconut source)
                    _coconut_match_set_name_right = _coconut_match_temp_68[0]  #456 (line in Coconut source)
                    _coconut_match_set_name_start = _coconut_match_temp_68[1]  #456 (line in Coconut source)
                    _coconut_match_set_name_st = _coconut_match_temp_68[2]  #456 (line in Coconut source)
                    _coconut_case_match_check_4 = True  #456 (line in Coconut source)
            if _coconut_case_match_check_4:  #456 (line in Coconut source)
                right = _coconut_match_set_name_right  #456 (line in Coconut source)
                start = _coconut_match_set_name_start  #456 (line in Coconut source)
                st = _coconut_match_set_name_st  #456 (line in Coconut source)
            if _coconut_case_match_check_4 is True:  #456 (line in Coconut source)
                if failed.consumed:  #457 (line in Coconut source)
                    try:  #458 (line in Coconut source)
                        _coconut_tre_check_0 = _fail is _coconut_recursive_func_3  #458 (line in Coconut source)
                    except _coconut.NameError:  #458 (line in Coconut source)
                        _coconut_tre_check_0 = False  #458 (line in Coconut source)
                    if not TYPE_CHECKING and _coconut_tre_check_0:  #458 (line in Coconut source)
                        (failed, stack,) = (failed, above,)  #458 (line in Coconut source)
                        continue  #458 (line in Coconut source)
                    else:  #458 (line in Coconut source)
                        return _coconut_tail_call_of(_fail)(failed, above)  #458 (line in Coconut source)

                return _coconut_tail_call_of(_parse)(  #459 (line in Coconut source)
                    right,  #460 (line in Coconut source)
                    start,  #461 (line in Coconut source)
                    st, (  #462 (line in Coconut source)
                        _OrElseK(failed.err, failed.index, failed.state, start + st.shift),  #464 (line in Coconut source)
                        above))  #465 (line in Coconut source)
        if _coconut_case_match_check_4 is False:  #468 (line in Coconut source)
            if TYPE_CHECKING:  #468 (line in Coconut source)
                _coconut_case_match_to_4 = _coconut_case_match_to_4_orig  #468 (line in Coconut source)
                _coconut_match_set_name_name = _coconut.unmatched  #468 (line in Coconut source)
                name = _coconut.unmatched  #468 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_4, _LabelK if TYPE_CHECKING or _coconut_type(_LabelK) is _coconut_type else _coconut_checkable(_LabelK)):  #468 (line in Coconut source)
                _coconut_match_temp_69 = _coconut_case_match_to_4 if _coconut_type(_coconut_case_match_to_4) is _LabelK and _coconut.len(_coconut_case_match_to_4) == 1 else _coconut_match_data_fields(_coconut_case_match_to_4, _LabelK, '_LabelK', 1)  #468 (line in Coconut source)
                if _coconut_match_temp_69 is not None:  #468 (line in Coconut source)
                    _coconut_match_set_name_name = _coconut_match_temp_69[0]  #468 (line in Coconut source)
                    _coconut_case_match_check_4 = True  #468 (line in Coconut source)
            if _coconut_case_match_check_4:  #468 (line in Coconut source)
                name = _coconut_match_set_name_name  #468 (line in Coconut source)
            if _coconut_case_match_check_4 is True:  #468 (line in Coconut source)
                try:  #469 (line in Coconut source)
                    _coconut_tre_check_0 = _fail is _coconut_recursive_func_3  #469 (line in Coconut source)
                except _coconut.NameError:  #469 (line in Coconut source)
                    _coconut_tre_check_0 = False  #469 (line in Coconut source)
                if not TYPE_CHECKING and _coconut_tre_check_0:  #469 (line in Coconut source)
                    (failed, stack,) = (  #469 (line in Coconut source)
                        failed if failed.consumed else failed._replace(  #470 (line in Coconut source)
                            err=_relabel(name, failed.err)),  #471 (line in Coconut source)
                        above,)  #473 (line in Coconut source)
                    continue  #469 (line in Coconut source)
                else:  #469 (line in Coconut source)
                    return _coconut_tail_call_of(_fail)(  #469 (line in Coconut source)
                        failed if failed.consumed else failed._replace(  #470 (line in Coconut source)
                            err=_relabel(name, failed.err)),  #471 (line in Coconut source)
                        above)  #473 (line in Coconut source)

        if _coconut_case_match_check_4 is False:  #475 (line in Coconut source)
            if TYPE_CHECKING:  #475 (line in Coconut source)
                _coconut_case_match_to_4 = _coconut_case_match_to_4_orig  #475 (line in Coconut source)
                _coconut_match_set_name_err = _coconut.unmatched  #475 (line in Coconut source)
                _coconut_match_set_name_index = _coconut.unmatched  #475 (line in Coconut source)
                _coconut_match_set_name_st = _coconut.unmatched  #475 (line in Coconut source)
                _coconut_match_set_name_start = _coconut.unmatched  #475 (line in Coconut source)
                err = _coconut.unmatched  #475 (line in Coconut source)
                index = _coconut.unmatched  #475 (line in Coconut source)
                st = _coconut.unmatched  #475 (line in Coconut source)
                start = _coconut.unmatched  #475 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_4, _OrElseK if TYPE_CHECKING or _coconut_type(_OrElseK) is _coconut_type else _coconut_checkable(_OrElseK)):  #475 (line in Coconut source)
                _coconut_match_temp_70 = _coconut_case_match_to_4 if _coconut_type(_coconut_case_match_to_4) is _OrElseK and _coconut.len(_coconut_case_match_to_4) == 4 else _coconut_match_data_fields(_coconut_case_match_to_4, _OrElseK, '_OrElseK', 4)  #475 (line in Coconut source)
                if _coconut_match_temp_70 is not None:  #475 (line in Coconut source)
                    _coconut_match_set_name_err = _coconut_match_temp_70[0]  #475 (line in Coconut source)
                    _coconut_match_set_name_index = _coconut_match_temp_70[1]  #475 (line in Coconut source)
                    _coconut_match_set_name_st = _coconut_match_temp_70[2]  #475 (line in Coconut source)
                    _coconut_match_set_name_start = _coconut_match_temp_70[3]  #475 (line in Coconut source)
                    _coconut_case_match_check_4 = True  #475 (line in Coconut source)
            if _coconut_case_match_check_4:  #475 (line in Coconut source)
                err = _coconut_match_set_name_err  #475 (line in Coconut source)
                index = _coconut_match_set_name_index  #475 (line in Coconut source)
                st = _coconut_match_set_name_st  #475 (line in Coconut source)
                start = _coconut_match_set_name_start  #475 (line in Coconut source)
            if _coconut_case_match_check_4 is True:  #475 (line in Coconut source)
                further = index + st.shift > failed.index + failed.state.shift  #476 (line in Coconut source)
                try:  #477 (line in Coconut source)
                    _coconut_tre_check_0 = _fail is _coconut_recursive_func_3  #477 (line in Coconut source)
                except _coconut.NameError:  #477 (line in Coconut source)
                    _coconut_tre_check_0 = False  #477 (line in Coconut source)
                if not TYPE_CHECKING and _coconut_tre_check_0:  #477 (line in Coconut source)
                    (failed, stack,) = (  #477 (line in Coconut source)
                        _Failed(  #478 (line in Coconut source)
                            mergeError(failed.err, err) if failed.consumed else _combine(  #479 (line in Coconut source)
                                start, err, failed.err),  #480 (line in Coconut source)
                            index if further else failed.index,  #482 (line in Coconut source)
                            st if further else failed.state,  #483 (line in Coconut source)
                            failed.consumed),  #484 (line in Coconut source)
                        above,)  #486 (line in Coconut source)
                    continue  #477 (line in Coconut source)
                else:  #477 (line in Coconut source)
                    return _coconut_tail_call_of(_fail)(  #477 (line in Coconut source)
                        _Failed(  #478 (line in Coconut source)
                            mergeError(failed.err, err) if failed.consumed else _combine(  #479 (line in Coconut source)
                                start, err, failed.err),  #480 (line in Coconut source)
                            index if further else failed.index,  #482 (line in Coconut source)
                            st if further else failed.state,  #483 (line in Coconut source)
                            failed.consumed),  #484 (line in Coconut source)
                        above)  #486 (line in Coconut source)

        if _coconut_case_match_check_4 is False:  #488 (line in Coconut source)
            if TYPE_CHECKING:  #488 (line in Coconut source)
                _coconut_case_match_to_4 = _coconut_case_match_to_4_orig  #488 (line in Coconut source)
                _coconut_match_set_name_items = _coconut.unmatched  #488 (line in Coconut source)
                _coconut_match_set_name_start = _coconut.unmatched  #488 (line in Coconut source)
                _coconut_match_set_name_st = _coconut.unmatched  #488 (line in Coconut source)
                _coconut_match_set_name_hints = _coconut.unmatched  #488 (line in Coconut source)
                items = _coconut.unmatched  #488 (line in Coconut source)
                start = _coconut.unmatched  #488 (line in Coconut source)
                st = _coconut.unmatched  #488 (line in Coconut source)
                hints = _coconut.unmatched  #488 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_4, _ManyK if TYPE_CHECKING or _coconut_type(_ManyK) is _coconut_type else _coconut_checkable(_ManyK)):  #488 (line in Coconut source)
                _coconut_match_temp_71 = _coconut_case_match_to_4 if _coconut_type(_coconut_case_match_to_4) is _ManyK and _coconut.len(_coconut_case_match_to_4) == 5 else _coconut_match_data_fields(_coconut_case_match_to_4, _ManyK, '_ManyK', 5)  #488 (line in Coconut source)
                if _coconut_match_temp_71 is not None:  #488 (line in Coconut source)
                    _coconut_match_set_name_items = _coconut_match_temp_71[1]  #488 (line in Coconut source)
                    _coconut_match_set_name_start = _coconut_match_temp_71[2]  #488 (line in Coconut source)
                    _coconut_match_set_name_st = _coconut_match_temp_71[3]  #488 (line in Coconut source)
                    _coconut_match_set_name_hints = _coconut_match_temp_71[4]  #488 (line in Coconut source)
                    _coconut_case_match_check_4 = True  #488 (line in Coconut source)
            if _coconut_case_match_check_4:  #488 (line in Coconut source)
                items = _coconut_match_set_name_items  #488 (line in Coconut source)
                start = _coconut_match_set_name_start  #488 (line in Coconut source)
                st = _coconut_match_set_name_st  #488 (line in Coconut source)
                hints = _coconut_match_set_name_hints  #488 (line in Coconut source)
            if _coconut_case_match_check_4 is True:  #488 (line in Coconut source)
                if failed.consumed:  #489 (line in Coconut source)
                    try:  #490 (line in Coconut source)
                        _coconut_tre_check_0 = _fail is _coconut_recursive_func_3  #490 (line in Coconut source)
                    except _coconut.NameError:  #490 (line in Coconut source)
                        _coconut_tre_check_0 = False  #490 (line in Coconut source)
                    if not TYPE_CHECKING and _coconut_tre_check_0:  #490 (line in Coconut source)
                        (failed, stack,) = (failed, above,)  #490 (line in Coconut source)
                        continue  #490 (line in Coconut source)
                    else:  #490 (line in Coconut source)
                        return _coconut_tail_call_of(_fail)(failed, above)  #490 (line in Coconut source)

                return _coconut_tail_call_of(_succeed)(  #491 (line in Coconut source)
                    _Ok(  #492 (line in Coconut source)
                        _pushed(items),  #493 (line in Coconut source)
                        start,  #494 (line in Coconut source)
                        st,  #495 (line in Coconut source)
                        hints | _to_hints(failed.err, start + st.shift),  #496 (line in Coconut source)
                        items != ()),  #497 (line in Coconut source)
                    above)  #499 (line in Coconut source)
        if _coconut_case_match_check_4 is False:  #501 (line in Coconut source)
            if TYPE_CHECKING:  #501 (line in Coconut source)
                _coconut_case_match_to_4 = _coconut_case_match_to_4_orig  #501 (line in Coconut source)
                _coconut_match_set_name_start = _coconut.unmatched  #501 (line in Coconut source)
                _coconut_match_set_name_st = _coconut.unmatched  #501 (line in Coconut source)
                start = _coconut.unmatched  #501 (line in Coconut source)
                st = _coconut.unmatched  #501 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_4, _TryK if TYPE_CHECKING or _coconut_type(_TryK) is _coconut_type else _coconut_checkable(_TryK)):  #501 (line in Coconut source)
                _coconut_match_temp_72 = _coconut_case_match_to_4 if _coconut_type(_coconut_case_match_to_4) is _TryK and _coconut.len(_coconut_case_match_to_4) == 2 else _coconut_match_data_fields(_coconut_case_match_to_4, _TryK, '_TryK', 2)  #501 (line in Coconut source)
                if _coconut_match_temp_72 is not None:  #501 (line in Coconut source)
                    _coconut_match_set_name_start = _coconut_match_temp_72[0]  #501 (line in Coconut source)
                    _coconut_match_set_name_st = _coconut_match_temp_72[1]  #501 (line in Coconut source)
                    _coconut_case_match_check_4 = True  #501 (line in Coconut source)
            if _coconut_case_match_check_4:  #501 (line in Coconut source)
                start = _coconut_match_set_name_start  #501 (line in Coconut source)
                st = _coconut_match_set_name_st  #501 (line in Coconut source)
            if _coconut_case_match_check_4 is True:  #501 (line in Coconut source)
                try:  #502 (line in Coconut source)
                    _coconut_tre_check_0 = _fail is _coconut_recursive_func_3  #502 (line in Coconut source)
                except _coconut.NameError:  #502 (line in Coconut source)
                    _coconut_tre_check_0 = False  #502 (line in Coconut source)
                if not TYPE_CHECKING and _coconut_tre_check_0:  #502 (line in Coconut source)
                    (failed, stack,) = (_Failed(failed.err, start, st, False), above,)  #502 (line in Coconut source)
                    continue  #502 (line in Coconut source)
                else:  #502 (line in Coconut source)
                    return _coconut_tail_call_of(_fail)(_Failed(failed.err, start, st, False), above)  #502 (line in Coconut source)

        if _coconut_case_match_check_4 is False:  #503 (line in Coconut source)
            if TYPE_CHECKING:  #503 (line in Coconut source)
                _coconut_case_match_to_4 = _coconut_case_match_to_4_orig  #503 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_4, _LookAheadK if TYPE_CHECKING or _coconut_type(_LookAheadK) is _coconut_type else _coconut_checkable(_LookAheadK)):  #503 (line in Coconut source)
                _coconut_match_temp_73 = _coconut_case_match_to_4 if _coconut_type(_coconut_case_match_to_4) is _LookAheadK and _coconut.len(_coconut_case_match_to_4) == 2 else _coconut_match_data_fields(_coconut_case_match_to_4, _LookAheadK, '_LookAheadK', 2)  #503 (line in Coconut source)
                if _coconut_match_temp_73 is not None:  #503 (line in Coconut source)
                    _coconut_case_match_check_4 = True  #503 (line in Coconut source)
            if _coconut_case_match_check_4 is True:  #503 (line in Coconut source)
                try:  #504 (line in Coconut source)
                    _coconut_tre_check_0 = _fail is _coconut_recursive_func_3  #504 (line in Coconut source)
                except _coconut.NameError:  #504 (line in Coconut source)
                    _coconut_tre_check_0 = False  #504 (line in Coconut source)
                if not TYPE_CHECKING and _coconut_tre_check_0:  #504 (line in Coconut source)
                    (failed, stack,) = (failed, above,)  #504 (line in Coconut source)
                    continue  #504 (line in Coconut source)
                else:  #504 (line in Coconut source)
                    return _coconut_tail_call_of(_fail)(failed, above)  #504 (line in Coconut source)

        if _coconut_case_match_check_4 is False:  #505 (line in Coconut source)
            if TYPE_CHECKING:  #505 (line in Coconut source)
                _coconut_case_match_to_4 = _coconut_case_match_to_4_orig  #505 (line in Coconut source)
                _coconut_match_set_name_start = _coconut.unmatched  #505 (line in Coconut source)
                _coconut_match_set_name_st = _coconut.unmatched  #505 (line in Coconut source)
                start = _coconut.unmatched  #505 (line in Coconut source)
                st = _coconut.unmatched  #505 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_4, _NotFollowedByK if TYPE_CHECKING or _coconut_type(_NotFollowedByK) is _coconut_type else _coconut_checkable(_NotFollowedByK)):  #505 (line in Coconut source)
                _coconut_match_temp_74 = _coconut_case_match_to_4 if _coconut_type(_coconut_case_match_to_4) is _NotFollowedByK and _coconut.len(_coconut_case_match_to_4) == 2 else _coconut_match_data_fields(_coconut_case_match_to_4, _NotFollowedByK, '_NotFollowedByK', 2)  #505 (line in Coconut source)
                if _coconut_match_temp_74 is not None:  #505 (line in Coconut source)
                    _coconut_match_set_name_start = _coconut_match_temp_74[0]  #505 (line in Coconut source)
                    _coconut_match_set_name_st = _coconut_match_temp_74[1]  #505 (line in Coconut source)
                    _coconut_case_match_check_4 = True  #505 (line in Coconut source)
            if _coconut_case_match_check_4:  #505 (line in Coconut source)
                start = _coconut_match_set_name_start  #505 (line in Coconut source)
                st = _coconut_match_set_name_st  #505 (line in Coconut source)
            if _coconut_case_match_check_4 is True:  #505 (line in Coconut source)
                return _coconut_tail_call_of(_succeed)(_Ok((), start, st, _no_hints, False), above)  #506 (line in Coconut source)
        if _coconut_case_match_check_4 is False:  #507 (line in Coconut source)
            if TYPE_CHECKING:  #507 (line in Coconut source)
                _coconut_case_match_to_4 = _coconut_case_match_to_4_orig  #507 (line in Coconut source)
                _coconut_match_set_name_handler = _coconut.unmatched  #507 (line in Coconut source)
                handler = _coconut.unmatched  #507 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_4, _RecoverK if TYPE_CHECKING or _coconut_type(_RecoverK) is _coconut_type else _coconut_checkable(_RecoverK)):  #507 (line in Coconut source)
                _coconut_match_temp_75 = _coconut_case_match_to_4 if _coconut_type(_coconut_case_match_to_4) is _RecoverK and _coconut.len(_coconut_case_match_to_4) == 1 else _coconut_match_data_fields(_coconut_case_match_to_4, _RecoverK, '_RecoverK', 1)  #507 (line in Coconut source)
                if _coconut_match_temp_75 is not None:  #507 (line in Coconut source)
                    _coconut_match_set_name_handler = _coconut_match_temp_75[0]  #507 (line in Coconut source)
                    _coconut_case_match_check_4 = True  #507 (line in Coconut source)
            if _coconut_case_match_check_4:  #507 (line in Coconut source)
                handler = _coconut_match_set_name_handler  #507 (line in Coconut source)
            if _coconut_case_match_check_4 is True:  #507 (line in Coconut source)
                return _coconut_tail_call_of(_parse)(  #508 (line in Coconut source)
                    asParsec(handler(failed.err)),  #509 (line in Coconut source)
                    failed.index,  #510 (line in Coconut source)
                    failed.state,  #511 (line in Coconut source)
                    (_RecoveringK(failed), above))  #512 (line in Coconut source)
        if _coconut_case_match_check_4 is False:  #514 (line in Coconut source)
            if TYPE_CHECKING:  #514 (line in Coconut source)
                _coconut_case_match_to_4 = _coconut_case_match_to_4_orig  #514 (line in Coconut source)
                _coconut_match_set_name_first = _coconut.unmatched  #514 (line in Coconut source)
                first = _coconut.unmatched  #514 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_4, _RecoveringK if TYPE_CHECKING or _coconut_type(_RecoveringK) is _coconut_type else _coconut_checkable(_RecoveringK)):  #514 (line in Coconut source)
                _coconut_match_temp_76 = _coconut_case_match_to_4 if _coconut_type(_coconut_case_match_to_4) is _RecoveringK and _coconut.len(_coconut_case_match_to_4) == 1 else _coconut_match_data_fields(_coconut_case_match_to_4, _RecoveringK, '_RecoveringK', 1)  #514 (line in Coconut source)
                if _coconut_match_temp_76 is not None:  #514 (line in Coconut source)
                    _coconut_match_set_name_first = _coconut_match_temp_76[0]  #514 (line in Coconut source)
                    _coconut_case_match_check_4 = True  #514 (line in Coconut source)
            if _coconut_case_match_check_4:  #514 (line in Coconut source)
                first = _coconut_match_set_name_first  #514 (line in Coconut source)
            if _coconut_case_match_check_4 is True:  #514 (line in Coconut source)
                try:  #515 (line in Coconut source)
                    _coconut_tre_check_0 = _fail is _coconut_recursive_func_3  #515 (line in Coconut source)
                except _coconut.NameError:  #515 (line in Coconut source)
                    _coconut_tre_check_0 = False  #515 (line in Coconut source)
                if not TYPE_CHECKING and _coconut_tre_check_0:  #515 (line in Coconut source)
                    (failed, stack,) = (first, above,)  #515 (line in Coconut source)
                    continue  #515 (line in Coconut source)
                else:  #515 (line in Coconut source)
                    return _coconut_tail_call_of(_fail)(first, above)  #515 (line in Coconut source)

        if _coconut_case_match_check_4 is False:  #516 (line in Coconut source)
            if TYPE_CHECKING:  #516 (line in Coconut source)
                _coconut_case_match_to_4 = _coconut_case_match_to_4_orig  #516 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_4, _ObserveK if TYPE_CHECKING or _coconut_type(_ObserveK) is _coconut_type else _coconut_checkable(_ObserveK)):  #516 (line in Coconut source)
                _coconut_match_temp_77 = _coconut_case_match_to_4 if _coconut_type(_coconut_case_match_to_4) is _ObserveK and _coconut.len(_coconut_case_match_to_4) == 0 else _coconut_match_data_fields(_coconut_case_match_to_4, _ObserveK, '_ObserveK', 0)  #516 (line in Coconut source)
                if _coconut_match_temp_77 is not None:  #516 (line in Coconut source)
                    _coconut_case_match_check_4 = True  #516 (line in Coconut source)
            if _coconut_case_match_check_4 is True:  #516 (line in Coconut source)
                return _coconut_tail_call_of(_succeed)(  #517 (line in Coconut source)
                    _Ok(  #518 (line in Coconut source)
                        Left(failed.err),  #519 (line in Coconut source)
                        failed.index,  #520 (line in Coconut source)
                        failed.state,  #521 (line in Coconut source)
                        _no_hints if failed.consumed else _to_hints(  #522 (line in Coconut source)
                            failed.err, failed.index + failed.state.shift),  #523 (line in Coconut source)
                        failed.consumed),  #525 (line in Coconut source)
                    above)  #527 (line in Coconut source)
        if _coconut_case_match_check_4 is False:  #529 (line in Coconut source)
            if TYPE_CHECKING:  #529 (line in Coconut source)
                _coconut_case_match_to_4 = _coconut_case_match_to_4_orig  #529 (line in Coconut source)
                _coconut_match_set_name_report = _coconut.unmatched  #529 (line in Coconut source)
                _coconut_match_set_name_start = _coconut.unmatched  #529 (line in Coconut source)
                _coconut_match_set_name_st = _coconut.unmatched  #529 (line in Coconut source)
                report = _coconut.unmatched  #529 (line in Coconut source)
                start = _coconut.unmatched  #529 (line in Coconut source)
                st = _coconut.unmatched  #529 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_4, _WatchK if TYPE_CHECKING or _coconut_type(_WatchK) is _coconut_type else _coconut_checkable(_WatchK)):  #529 (line in Coconut source)
                _coconut_match_temp_78 = _coconut_case_match_to_4 if _coconut_type(_coconut_case_match_to_4) is _WatchK and _coconut.len(_coconut_case_match_to_4) == 3 else _coconut_match_data_fields(_coconut_case_match_to_4, _WatchK, '_WatchK', 3)  #529 (line in Coconut source)
                if _coconut_match_temp_78 is not None:  #529 (line in Coconut source)
                    _coconut_match_set_name_report = _coconut_match_temp_78[0]  #529 (line in Coconut source)
                    _coconut_match_set_name_start = _coconut_match_temp_78[1]  #529 (line in Coconut source)
                    _coconut_match_set_name_st = _coconut_match_temp_78[2]  #529 (line in Coconut source)
                    _coconut_case_match_check_4 = True  #529 (line in Coconut source)
            if _coconut_case_match_check_4:  #529 (line in Coconut source)
                report = _coconut_match_set_name_report  #529 (line in Coconut source)
                start = _coconut_match_set_name_start  #529 (line in Coconut source)
                st = _coconut_match_set_name_st  #529 (line in Coconut source)
            if _coconut_case_match_check_4 is True:  #529 (line in Coconut source)
                report(st, start, failed)  #530 (line in Coconut source)
                try:  #531 (line in Coconut source)
                    _coconut_tre_check_0 = _fail is _coconut_recursive_func_3  #531 (line in Coconut source)
                except _coconut.NameError:  #531 (line in Coconut source)
                    _coconut_tre_check_0 = False  #531 (line in Coconut source)
                if not TYPE_CHECKING and _coconut_tre_check_0:  #531 (line in Coconut source)
                    (failed, stack,) = (failed, above,)  #531 (line in Coconut source)
                    continue  #531 (line in Coconut source)
                else:  #531 (line in Coconut source)
                    return _coconut_tail_call_of(_fail)(failed, above)  #531 (line in Coconut source)



        if _coconut_case_match_check_4 is False:  #443 (line in Coconut source)
            if TYPE_CHECKING:  #443 (line in Coconut source)
                _coconut_case_match_to_4 = _coconut_case_match_to_4_orig  #443 (line in Coconut source)
                if _coconut.isinstance(_coconut_case_match_to_4, _BindK) or _coconut.isinstance(_coconut_case_match_to_4, _MapK) or _coconut.isinstance(_coconut_case_match_to_4, _ThenK) or _coconut.isinstance(_coconut_case_match_to_4, _AltK) or _coconut.isinstance(_coconut_case_match_to_4, _LabelK) or _coconut.isinstance(_coconut_case_match_to_4, _OrElseK) or _coconut.isinstance(_coconut_case_match_to_4, _ManyK) or _coconut.isinstance(_coconut_case_match_to_4, _TryK) or _coconut.isinstance(_coconut_case_match_to_4, _LookAheadK) or _coconut.isinstance(_coconut_case_match_to_4, _NotFollowedByK) or _coconut.isinstance(_coconut_case_match_to_4, _RecoverK) or _coconut.isinstance(_coconut_case_match_to_4, _RecoveringK) or _coconut.isinstance(_coconut_case_match_to_4, _ObserveK) or _coconut.isinstance(_coconut_case_match_to_4, _WatchK):  #443 (line in Coconut source)
                    _coconut.match_already_handled()  #443 (line in Coconut source)
                else:  #443 (line in Coconut source)
                    _coconut.match_must_be_total(_coconut_case_match_to_4)  #443 (line in Coconut source)
                    _coconut.match_unhandled(_coconut_case_match_to_4)  #443 (line in Coconut source)
                assert not _coconut.isinstance(frame, (_BindK, _MapK, _ThenK, _AltK, _LabelK, _OrElseK, _ManyK, _TryK, _LookAheadK, _NotFollowedByK, _RecoverK, _RecoveringK, _ObserveK, _WatchK))  #443 (line in Coconut source)
        return None  #438 (line in Coconut source)
_coconut_recursive_func_3 = _fail  #438 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_fail)  #438 (line in Coconut source)


def _to_hints(err: ParseError, offset: int) -> _Hints:  #534 (line in Coconut source)
    return err.expected if (isinstance)(err, TrivialError) and err.offset == offset else _no_hints  #535 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_to_hints)  #534 (line in Coconut source)


@_coconut_tco  #538 (line in Coconut source)
def _with_hints(hints: _Hints, err: ParseError) -> ParseError:  #538 (line in Coconut source)
    if hints and (isinstance)(err, TrivialError):  #540 (line in Coconut source)
        return _coconut_tail_call_of(err._replace)(expected=err.expected | hints)  #539 (line in Coconut source)
    return err  #540 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_with_hints)  #538 (line in Coconut source)


@_coconut_tco  #545 (line in Coconut source)
def _relabel(name: str, err: ParseError) -> ParseError:  #545 (line in Coconut source)
    if (isinstance)(err, TrivialError):  #547 (line in Coconut source)
        return _coconut_tail_call_of(err._replace)(expected=_coconut.frozenset([Label(name)]) if name else _no_hints)  #546 (line in Coconut source)
    return err  #547 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_relabel)  #545 (line in Coconut source)


@_coconut_tco  #552 (line in Coconut source)
def _combine(start: int, e1: ParseError, e2: ParseError) -> ParseError:  #552 (line in Coconut source)
    """
    Combines the errors of two alternatives that failed without consuming
    input. One that failed where they started wins over one that failed
    later (which only happens if it was wrapped in try_).
    """  #557 (line in Coconut source)
    _coconut_case_match_to_5 = (e1, e2)  #558 (line in Coconut source)
    if not TYPE_CHECKING:  #559 (line in Coconut source)
        _coconut_match_temp_79 = _coconut_match_temp_80 = _coconut_sentinel  #559 (line in Coconut source)
    _coconut_case_match_check_5 = False  # type: _coconut.bool  #559 (line in Coconut source)
    if TYPE_CHECKING:  #559 (line in Coconut source)
        _coconut_case_match_to_5_orig = _coconut_case_match_to_5  #559 (line in Coconut source)
        _coconut.must_not_be_text(_coconut.matched_text((_coconut_case_match_to_5,)))  #559 (line in Coconut source)
        _coconut_match_set_name_o1 = _coconut.unmatched  #559 (line in Coconut source)
        _coconut_match_set_name_o2 = _coconut.unmatched  #559 (line in Coconut source)
        o1 = _coconut.unmatched  #559 (line in Coconut source)
        o2 = _coconut.unmatched  #559 (line in Coconut source)
    if ((_coconut.isinstance(_coconut_case_match_to_5, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_5, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_5, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_case_match_to_5, "ndim", 1) != 0))) and (_coconut.len(_coconut_case_match_to_5) == 2):  #559 (line in Coconut source)
        _coconut_match_temp_81 = _coconut_case_match_to_5[0]  #559 (line in Coconut source)
        _coconut_match_temp_82 = _coconut_case_match_to_5[1]  #559 (line in Coconut source)
        if (_coconut.isinstance(_coconut_match_temp_81, TrivialError if TYPE_CHECKING or _coconut_type(TrivialError) is _coconut_type else _coconut_checkable(TrivialError))) and (_coconut.isinstance(_coconut_match_temp_82, TrivialError if TYPE_CHECKING or _coconut_type(TrivialError) is _coconut_type else _coconut_checkable(TrivialError))):  #559 (line in Coconut source)
            _coconut_match_temp_79 = _coconut_match_fields(_coconut_match_temp_81, TrivialError, 'TrivialError', 3)  # type: _coconut_matched_fields  #559 (line in Coconut source)
            _coconut_match_temp_80 = _coconut_match_fields(_coconut_match_temp_82, TrivialError, 'TrivialError', 3)  # type: _coconut_matched_fields  #559 (line in Coconut source)
            if (_coconut_match_temp_79 is not None) and (_coconut_match_temp_80 is not None):  #559 (line in Coconut source)
                _coconut_match_set_name_o1 = _coconut_match_temp_79[0]  #559 (line in Coconut source)
                _coconut_match_set_name_o2 = _coconut_match_temp_80[0]  #559 (line in Coconut source)
                _coconut_case_match_check_5 = True  #559 (line in Coconut source)
    if _coconut_case_match_check_5:  #559 (line in Coconut source)
        o1 = _coconut_match_set_name_o1  #559 (line in Coconut source)
        o2 = _coconut_match_set_name_o2  #559 (line in Coconut source)
    if _coconut_case_match_check_5 and not (o1 == start < o2):  #559 (line in Coconut source)
        _coconut_case_match_check_5 = False  #559 (line in Coconut source)

    if _coconut_case_match_check_5 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_case_match_to_5, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_5, _coconut.list)) and _coconut.isinstance(_coconut_case_match_to_5, _coconut.str_like_types)):  #559 (line in Coconut source)
        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case (TrivialError(o1, _, _), TrivialError(o2, _, _))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #559 (line in Coconut source)
    if _coconut_case_match_check_5 is True:  #559 (line in Coconut source)
        if TYPE_CHECKING:  #559 (line in Coconut source)
            assert _coconut.isinstance(e1, TrivialError)  #559 (line in Coconut source)
            assert o1 == start < o2  #559 (line in Coconut source)
        return e1  #560 (line in Coconut source)
    if _coconut_case_match_check_5 is False:  #561 (line in Coconut source)
        if TYPE_CHECKING:  #561 (line in Coconut source)
            _coconut_case_match_to_5 = _coconut_case_match_to_5_orig  #561 (line in Coconut source)
            _coconut.must_not_be_text(_coconut.matched_text((_coconut_case_match_to_5,)))  #561 (line in Coconut source)
            _coconut_match_set_name_o1 = _coconut.unmatched  #561 (line in Coconut source)
            _coconut_match_set_name_o2 = _coconut.unmatched  #561 (line in Coconut source)
            o1 = _coconut.unmatched  #561 (line in Coconut source)
            o2 = _coconut.unmatched  #561 (line in Coconut source)
        if ((_coconut.isinstance(_coconut_case_match_to_5, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_5, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_5, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_case_match_to_5, "ndim", 1) != 0))) and (_coconut.len(_coconut_case_match_to_5) == 2):  #561 (line in Coconut source)
            _coconut_match_temp_83 = _coconut_case_match_to_5[0]  #561 (line in Coconut source)
            _coconut_match_temp_84 = _coconut_case_match_to_5[1]  #561 (line in Coconut source)
            if ((not TYPE_CHECKING and _coconut_match_temp_79 is _coconut_match_temp_83 or _coconut.isinstance(_coconut_match_temp_83, TrivialError if TYPE_CHECKING or _coconut_type(TrivialError) is _coconut_type else _coconut_checkable(TrivialError)))) and ((not TYPE_CHECKING and _coconut_match_temp_80 is _coconut_match_temp_84 or _coconut.isinstance(_coconut_match_temp_84, TrivialError if TYPE_CHECKING or _coconut_type(TrivialError) is _coconut_type else _coconut_checkable(TrivialError)))):  #561 (line in Coconut source)
                _coconut_match_temp_85 = _coconut_match_fields(_coconut_match_temp_83, TrivialError, 'TrivialError', 3) if TYPE_CHECKING or _coconut_match_temp_79 is not _coconut_match_temp_83 else _coconut_match_temp_83  # type: _coconut_matched_fields  #561 (line in Coconut source)
                _coconut_match_temp_86 = _coconut_match_fields(_coconut_match_temp_84, TrivialError, 'TrivialError', 3) if TYPE_CHECKING or _coconut_match_temp_80 is not _coconut_match_temp_84 else _coconut_match_temp_84  # type: _coconut_matched_fields  #561 (line in Coconut source)
                if (_coconut_match_temp_85 is not None) and (_coconut_match_temp_86 is not None):  #561 (line in Coconut source)
                    _coconut_match_set_name_o1 = _coconut_match_temp_85[0]  #561 (line in Coconut source)
                    _coconut_match_set_name_o2 = _coconut_match_temp_86[0]  #561 (line in Coconut source)
                    _coconut_case_match_check_5 = True  #561 (line in Coconut source)
        if _coconut_case_match_check_5:  #561 (line in Coconut source)
            o1 = _coconut_match_set_name_o1  #561 (line in Coconut source)
            o2 = _coconut_match_set_name_o2  #561 (line in Coconut source)
        if _coconut_case_match_check_5 and not (o2 == start < o1):  #561 (line in Coconut source)
            _coconut_case_match_check_5 = False  #561 (line in Coconut source)

        if _coconut_case_match_check_5 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_case_match_to_5, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_5, _coconut.list)) and _coconut.isinstance(_coconut_case_match_to_5, _coconut.str_like_types)):  #561 (line in Coconut source)
            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case (TrivialError(o1, _, _), TrivialError(o2, _, _))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #561 (line in Coconut source)
        if _coconut_case_match_check_5 is True:  #561 (line in Coconut source)
            if TYPE_CHECKING:  #561 (line in Coconut source)
                assert _coconut.isinstance(e2, TrivialError)  #561 (line in Coconut source)
                assert o2 == start < o1  #561 (line in Coconut source)
            return e2  #562 (line in Coconut source)
    if _coconut_case_match_check_5 is False:  #563 (line in Coconut source)
        if TYPE_CHECKING:  #563 (line in Coconut source)
            o1 = o2 = _coconut_sentinel  #563 (line in Coconut source)
        return _coconut_tail_call_of(mergeError)(e2, e1)  #564 (line in Coconut source)


# Running parsers:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_combine)  #552 (line in Coconut source)


_coconut_typevar_A_3 = _coconut.typing.TypeVar("_coconut_typevar_A_3", infer_variance=True)  #570 (line in Coconut source)

def runParser(p: Parsec[_coconut_typevar_A_3], name: str, inp: T.Any) -> Either[ParseErrorBundle, _coconut_typevar_A_3]:  #570 (line in Coconut source)
    """
    runParser :: Parsec e s a -> String -> s -> Either (ParseErrorBundle s e) a
    -- runs a parser on the input from the file (or whatever else) name
    """  #574 (line in Coconut source)
    return runParser_(p, initialState(name, inp))[1]  #575 (line in Coconut source)


#: parse :: Parsec e s a -> String -> s -> Either (ParseErrorBundle s e) a
if not TYPE_CHECKING: _coconut_lazy_annotate_def(runParser)  #570 (line in Coconut source)


parse = runParser  #579 (line in Coconut source)


_coconut_typevar_A_4 = _coconut.typing.TypeVar("_coconut_typevar_A_4", infer_variance=True)  #582 (line in Coconut source)

def runParser_(p: Parsec[_coconut_typevar_A_4], state: State) -> (_coconut.typing.Tuple[State, Either[ParseErrorBundle, _coconut_typevar_A_4]]):  #582 (line in Coconut source)
    """
    runParser' :: Parsec e s a -> State s e -> (State s e, Either (ParseErrorBundle s e) a)
    -- starts from any state, and also returns the final one
    """  #586 (line in Coconut source)
    _coconut_where_start_0 = _from_state(state)  #588 (line in Coconut source)
    _coconut_where_reply_0 = _parse(asParsec(p), 0, _coconut_where_start_0, ())  #589 (line in Coconut source)


    return (_state(_coconut_where_reply_0.state, _coconut_where_reply_0.index), _result(_coconut_where_reply_0, state.statePosState))  #587 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(runParser_)  #582 (line in Coconut source)


if TYPE_CHECKING:  #592 (line in Coconut source)
    @_coconut_tco  #592 (line in Coconut source)
    def _result(reply: _Reply, pst: PosState) -> Either[ParseErrorBundle, T.Any]:  #592 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_0() -> None:  #592 (line in Coconut source)
            if _coconut.isinstance(reply, _Failed) or _coconut.isinstance(reply, _Ok):  #592 (line in Coconut source)
                pass  #592 (line in Coconut source)
            else:  #592 (line in Coconut source)
                _coconut.match_must_be_total(reply)  #592 (line in Coconut source)
        if _coconut.isinstance(reply, _Failed):  #594 (line in Coconut source)
            err = reply.err  #594 (line in Coconut source)
            _coconut_case_st_0 = reply.state  #594 (line in Coconut source)
            return Left(_bundle([err,] + _coconut_case_st_0.errors, pst))  #594 (line in Coconut source)
        if _coconut.isinstance(reply, _Ok):  #595 (line in Coconut source)
            _coconut_case_st_1 = reply.state  #595 (line in Coconut source)
            if _coconut_case_st_1.errors:  #595 (line in Coconut source)
                return Left(_bundle(_coconut_case_st_1.errors, pst))  #595 (line in Coconut source)
        if _coconut.isinstance(reply, _Ok):  #596 (line in Coconut source)
            x = reply.value  #596 (line in Coconut source)
            return Right(x)  #596 (line in Coconut source)


        raise _coconut.NotImplementedError  #592 (line in Coconut source)
else:  #592 (line in Coconut source)
    @_coconut_tco  #592 (line in Coconut source)
    @_coconut_match_params('1 reply, pst', {"reply": '_Reply', "pst": 'PosState', "return": 'Either[ParseErrorBundle, T.Any]'})  #592 (line in Coconut source)
    def _result(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #592 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #592 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #592 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #592 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #592 (line in Coconut source)
        if not _coconut_match_check_1:  #594 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #594 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("pst" in _coconut_match_kwargs)):  #594 (line in Coconut source)
                _coconut_match_temp_87 = _coconut_match_args[0]  #594 (line in Coconut source)
                _coconut_match_temp_88 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("pst")  #594 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_87, _Failed if TYPE_CHECKING or _coconut_type(_Failed) is _coconut_type else _coconut_checkable(_Failed)):  #594 (line in Coconut source)
                    _coconut_match_temp_89 = _coconut_match_temp_87 if _coconut_type(_coconut_match_temp_87) is _Failed and _coconut.len(_coconut_match_temp_87) == 4 else _coconut_match_data_fields(_coconut_match_temp_87, _Failed, '_Failed', 4)  #594 (line in Coconut source)
                    _coconut_match_set_name_pst = _coconut_match_temp_88  #594 (line in Coconut source)
                    if _coconut_match_temp_89 is not None:  #594 (line in Coconut source)
                        _coconut_match_set_name_err = _coconut_match_temp_89[0]  #594 (line in Coconut source)
                        _coconut_match_set_name_st = _coconut_match_temp_89[2]  #594 (line in Coconut source)
                        if not _coconut_match_kwargs:  #594 (line in Coconut source)
                            _coconut_match_check_1 = True  #594 (line in Coconut source)
            if _coconut_match_check_1:  #594 (line in Coconut source)
                err = _coconut_match_set_name_err  #594 (line in Coconut source)
                st = _coconut_match_set_name_st  #594 (line in Coconut source)
                pst = _coconut_match_set_name_pst  #594 (line in Coconut source)

                return _coconut_tail_call_of(Left)(_bundle([err,] + st.errors, pst))  #594 (line in Coconut source)

        if not _coconut_match_check_1:  #595 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #595 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("pst" in _coconut_match_kwargs)):  #595 (line in Coconut source)
                _coconut_match_temp_90 = _coconut_match_args[0]  #595 (line in Coconut source)
                _coconut_match_temp_91 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("pst")  #595 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_90, _Ok if TYPE_CHECKING or _coconut_type(_Ok) is _coconut_type else _coconut_checkable(_Ok)):  #595 (line in Coconut source)
                    _coconut_match_temp_92 = _coconut_match_temp_90 if _coconut_type(_coconut_match_temp_90) is _Ok and _coconut.len(_coconut_match_temp_90) == 5 else _coconut_match_data_fields(_coconut_match_temp_90, _Ok, '_Ok', 5)  #595 (line in Coconut source)
                    _coconut_match_set_name_pst = _coconut_match_temp_91  #595 (line in Coconut source)
                    if _coconut_match_temp_92 is not None:  #595 (line in Coconut source)
                        _coconut_match_set_name_st = _coconut_match_temp_92[2]  #595 (line in Coconut source)
                        if not _coconut_match_kwargs:  #595 (line in Coconut source)
                            _coconut_match_check_1 = True  #595 (line in Coconut source)
            if _coconut_match_check_1:  #595 (line in Coconut source)
                st = _coconut_match_set_name_st  #595 (line in Coconut source)
                pst = _coconut_match_set_name_pst  #595 (line in Coconut source)
                if st.errors:  #595 (line in Coconut source)

                    return _coconut_tail_call_of(Left)(_bundle(st.errors, pst))  #595 (line in Coconut source)
                else:  #595 (line in Coconut source)
                    _coconut_match_check_1 = False  #595 (line in Coconut source)

        if not _coconut_match_check_1:  #596 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #596 (line in Coconut source)
            if _coconut_match_args_len == 2:  #596 (line in Coconut source)
                _coconut_match_temp_93 = _coconut_match_args[0]  #596 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_93, _Ok if TYPE_CHECKING or _coconut_type(_Ok) is _coconut_type else _coconut_checkable(_Ok)):  #596 (line in Coconut source)
                    _coconut_match_temp_94 = _coconut_match_temp_93 if _coconut_type(_coconut_match_temp_93) is _Ok and _coconut.len(_coconut_match_temp_93) == 5 else _coconut_match_data_fields(_coconut_match_temp_93, _Ok, '_Ok', 5)  #596 (line in Coconut source)
                    if _coconut_match_temp_94 is not None:  #596 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_94[0]  #596 (line in Coconut source)
                        if not _coconut_match_kwargs:  #596 (line in Coconut source)
                            _coconut_match_check_1 = True  #596 (line in Coconut source)
            if _coconut_match_check_1:  #596 (line in Coconut source)
                x = _coconut_match_set_name_x  #596 (line in Coconut source)

                return _coconut_tail_call_of(Right)(x)  #596 (line in Coconut source)



        if _coconut_match_check_1 is False:  #592 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _result', _coconut_match_args, _coconut_match_kwargs)  #592 (line in Coconut source)




@_coconut_tco  #599 (line in Coconut source)
def _bundle(errors: T.List[ParseError], pst: PosState) -> ParseErrorBundle:  #599 (line in Coconut source)
    return _coconut_tail_call_of(ParseErrorBundle)(fromList(sorted(errors, key=errorOffset)), pst)  #600 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_bundle)  #599 (line in Coconut source)


_coconut_typevar_A_5 = _coconut.typing.TypeVar("_coconut_typevar_A_5", infer_variance=True)  #603 (line in Coconut source)

@_coconut_tco  #607 (line in Coconut source)
def parseMaybe(p: Parsec[_coconut_typevar_A_5], inp: T.Any) -> Maybe[_coconut_typevar_A_5]:  #603 (line in Coconut source)
    """
    parseMaybe :: Parsec e s a -> s -> Maybe a
    -- p has to parse all of the input
    """  #607 (line in Coconut source)
    _coconut_case_match_to_6 = parse(asParsec(p).__bind__(lambda x: eof.__fmap__(const(x))), "", inp)  #608 (line in Coconut source)
    _coconut_case_match_check_6 = False  # type: _coconut.bool  #609 (line in Coconut source)
    if TYPE_CHECKING:  #609 (line in Coconut source)
        _coconut_case_match_to_6_orig = _coconut_case_match_to_6  #609 (line in Coconut source)
        _coconut_match_set_name_x = _coconut.unmatched  #609 (line in Coconut source)
        x = _coconut.unmatched  #609 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_6, Right if TYPE_CHECKING or _coconut_type(Right) is _coconut_type else _coconut_checkable(Right)):  #609 (line in Coconut source)
        _coconut_match_temp_95 = _coconut_match_fields(_coconut_case_match_to_6, Right, 'Right', 1)  # type: _coconut_matched_fields  #609 (line in Coconut source)
        if _coconut_match_temp_95 is not None:  #609 (line in Coconut source)
            _coconut_match_set_name_x = _coconut_match_temp_95[0]  #609 (line in Coconut source)
            _coconut_case_match_check_6 = True  #609 (line in Coconut source)
    if _coconut_case_match_check_6:  #609 (line in Coconut source)
        x = _coconut_match_set_name_x  #609 (line in Coconut source)
    if _coconut_case_match_check_6 is True:  #609 (line in Coconut source)
        return _coconut_tail_call_of(Just)(x)  #609 (line in Coconut source)
    if _coconut_case_match_check_6 is False:  #610 (line in Coconut source)
        if TYPE_CHECKING:  #610 (line in Coconut source)
            _coconut_case_match_to_6 = _coconut_case_match_to_6_orig  #610 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_6, Left if TYPE_CHECKING or _coconut_type(Left) is _coconut_type else _coconut_checkable(Left)):  #610 (line in Coconut source)
            _coconut_match_temp_96 = _coconut_match_fields(_coconut_case_match_to_6, Left, 'Left', 1)  # type: _coconut_matched_fields  #610 (line in Coconut source)
            if _coconut_match_temp_96 is not None:  #610 (line in Coconut source)
                _coconut_case_match_check_6 = True  #610 (line in Coconut source)
        if _coconut_case_match_check_6 is True:  #610 (line in Coconut source)
            return nothing  #610 (line in Coconut source)


    if _coconut_case_match_check_6 is False:  #608 (line in Coconut source)
        if TYPE_CHECKING:  #608 (line in Coconut source)
            _coconut_case_match_to_6 = _coconut_case_match_to_6_orig  #608 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_6, _coconut.unhandled_data_type(Right, 1)[0] or Right) or _coconut.isinstance(_coconut_case_match_to_6, _coconut.unhandled_data_type(Left, 1)[0] or Left):  #608 (line in Coconut source)
                _coconut.match_already_handled()  #608 (line in Coconut source)
            else:  #608 (line in Coconut source)
                _coconut.match_must_be_total(_coconut_case_match_to_6)  #608 (line in Coconut source)
                _coconut.match_unhandled(_coconut_case_match_to_6)  #608 (line in Coconut source)

    raise _coconut_MatchError('return match parse(asParsec(p).__bind__(x => eof.__fmap__(const(x))), "", inp):', _coconut_case_match_to_6)  #608 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(parseMaybe)  #603 (line in Coconut source)


@_coconut_tco  #613 (line in Coconut source)
def parseTest(p: Parsec[T.Any], inp: T.Any) -> IO[Unit]:  #613 (line in Coconut source)
    """
    parseTest :: (ShowErrorComponent e, Show a, ...) => Parsec e s a -> s -> IO ()
    -- prints the result, or the error
    """  #617 (line in Coconut source)
    _coconut_case_match_to_7 = parse(p, "", inp)  #618 (line in Coconut source)
    _coconut_case_match_check_7 = False  # type: _coconut.bool  #619 (line in Coconut source)
    if TYPE_CHECKING:  #619 (line in Coconut source)
        _coconut_case_match_to_7_orig = _coconut_case_match_to_7  #619 (line in Coconut source)
        _coconut_match_set_name_x = _coconut.unmatched  #619 (line in Coconut source)
        x = _coconut.unmatched  #619 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_7, Right if TYPE_CHECKING or _coconut_type(Right) is _coconut_type else _coconut_checkable(Right)):  #619 (line in Coconut source)
        _coconut_match_temp_97 = _coconut_match_fields(_coconut_case_match_to_7, Right, 'Right', 1)  # type: _coconut_matched_fields  #619 (line in Coconut source)
        if _coconut_match_temp_97 is not None:  #619 (line in Coconut source)
            _coconut_match_set_name_x = _coconut_match_temp_97[0]  #619 (line in Coconut source)
            _coconut_case_match_check_7 = True  #619 (line in Coconut source)
    if _coconut_case_match_check_7:  #619 (line in Coconut source)
        x = _coconut_match_set_name_x  #619 (line in Coconut source)
    if _coconut_case_match_check_7 is True:  #619 (line in Coconut source)
        return _coconut_tail_call_of(putStrLn)(show(x))  #619 (line in Coconut source)
    if _coconut_case_match_check_7 is False:  #620 (line in Coconut source)
        if TYPE_CHECKING:  #620 (line in Coconut source)
            _coconut_case_match_to_7 = _coconut_case_match_to_7_orig  #620 (line in Coconut source)
            _coconut_match_set_name_bundle = _coconut.unmatched  #620 (line in Coconut source)
            bundle = _coconut.unmatched  #620 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_7, Left if TYPE_CHECKING or _coconut_type(Left) is _coconut_type else _coconut_checkable(Left)):  #620 (line in Coconut source)
            _coconut_match_temp_98 = _coconut_match_fields(_coconut_case_match_to_7, Left, 'Left', 1)  # type: _coconut_matched_fields  #620 (line in Coconut source)
            if _coconut_match_temp_98 is not None:  #620 (line in Coconut source)
                _coconut_match_set_name_bundle = _coconut_match_temp_98[0]  #620 (line in Coconut source)
                _coconut_case_match_check_7 = True  #620 (line in Coconut source)
        if _coconut_case_match_check_7:  #620 (line in Coconut source)
            bundle = _coconut_match_set_name_bundle  #620 (line in Coconut source)
        if _coconut_case_match_check_7 is True:  #620 (line in Coconut source)
            return _coconut_tail_call_of(putStr)(errorBundlePretty(bundle))  #620 (line in Coconut source)


    # Failing:


    if _coconut_case_match_check_7 is False:  #618 (line in Coconut source)
        if TYPE_CHECKING:  #618 (line in Coconut source)
            _coconut_case_match_to_7 = _coconut_case_match_to_7_orig  #618 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_7, _coconut.unhandled_data_type(Right, 1)[0] or Right) or _coconut.isinstance(_coconut_case_match_to_7, _coconut.unhandled_data_type(Left, 1)[0] or Left):  #618 (line in Coconut source)
                _coconut.match_already_handled()  #618 (line in Coconut source)
            else:  #618 (line in Coconut source)
                _coconut.match_must_be_total(_coconut_case_match_to_7)  #618 (line in Coconut source)
                _coconut.match_unhandled(_coconut_case_match_to_7)  #618 (line in Coconut source)

    raise _coconut_MatchError('return match parse(p, "", inp):', _coconut_case_match_to_7)  #618 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(parseTest)  #613 (line in Coconut source)


def parseError(err: ParseError) -> Parsec[T.Any]:  #626 (line in Coconut source)
    """
    parseError :: MonadParsec e s m => ParseError s e -> m a
    -- fails with err
    """  #630 (line in Coconut source)
    return _Prim(lambda st, idx: _Failed(err, idx, st, False))  #631 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(parseError)  #626 (line in Coconut source)


def failure(unexpected: Maybe[ErrorItem], expected: _coconut.typing.Iterable[ErrorItem]) -> Parsec[T.Any]:  #634 (line in Coconut source)
    """
    failure :: MonadParsec e s m => Maybe (ErrorItem (Token s)) -> Set (ErrorItem (Token s)) -> m a
    """  #637 (line in Coconut source)
    return _Prim(lambda st, idx: _failed(st, idx, unexpected, frozenset(expected)))  #638 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(failure)  #634 (line in Coconut source)


def fancyFailure(errors: _coconut.typing.Iterable[ErrorFancy]) -> Parsec[T.Any]:  #641 (line in Coconut source)
    """
    fancyFailure :: MonadParsec e s m => Set (ErrorFancy e) -> m a
    """  #644 (line in Coconut source)
    return _Prim(  #645 (line in Coconut source)
        lambda st, idx: _Failed(  #646 (line in Coconut source)
            FancyError(idx + st.shift, frozenset(errors)), idx, st, False))  #647 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fancyFailure)  #641 (line in Coconut source)


@_coconut_tco  #652 (line in Coconut source)
def unexpected(item: ErrorItem) -> Parsec[T.Any]:  #652 (line in Coconut source)
    """
    unexpected :: MonadParsec e s m => ErrorItem (Token s) -> m a
    """  #655 (line in Coconut source)
    return _coconut_tail_call_of(failure)(Just(item), ())  #656 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(unexpected)  #652 (line in Coconut source)


@_coconut_tco  #659 (line in Coconut source)
def customFailure(error: T.Any) -> Parsec[T.Any]:  #659 (line in Coconut source)
    """
    customFailure :: MonadParsec e s m => e -> m a
    -- fails with any (hashable) data, which is shown with str, or with its
    --  __showErrorComponent__
    """  #664 (line in Coconut source)
    return _coconut_tail_call_of(fancyFailure)({ErrorCustom(error)})  #665 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(customFailure)  #659 (line in Coconut source)


if TYPE_CHECKING:  #668 (line in Coconut source)
    _coconut_typevar_A_6 = _coconut.typing.TypeVar("_coconut_typevar_A_6", infer_variance=True)  #668 (line in Coconut source)
    _coconut_typevar_M_1 = _coconut.typing.TypeVar("_coconut_typevar_M_1", infer_variance=True)  #668 (line in Coconut source)
    @_coconut.typing.overload  #668 (line in Coconut source)
    @_coconut_tco  #668 (line in Coconut source)
    def region(func: _coconut.typing.Callable[[ParseError], ParseError], p: Parsec[_coconut_typevar_A_6]) -> Parsec[_coconut_typevar_A_6]:  #668 (line in Coconut source)
        """
    region :: MonadParsec e s m => (ParseError s e -> ParseError s e) -> m a -> m a
    -- changes all of the errors of p, the registered ones too
    """  #668 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #668 (line in Coconut source)
    @_coconut.typing.overload  #668 (line in Coconut source)
    @_coconut_tco  #668 (line in Coconut source)
    def region(func: _coconut.typing.Callable[[ParseError], ParseError], p: _coconut_typevar_M_1) -> _coconut_typevar_M_1:  #668 (line in Coconut source)
        """
    region :: MonadParsec e s m => (ParseError s e -> ParseError s e) -> m a -> m a
    -- changes all of the errors of p, the registered ones too
    """  #668 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #668 (line in Coconut source)
    @_coconut_tco  #668 (line in Coconut source)
    def region(*_coconut_args: _coconut.typing.Any, **_coconut_kwargs: _coconut.typing.Any):  #668 (line in Coconut source)
        """
    region :: MonadParsec e s m => (ParseError s e -> ParseError s e) -> m a -> m a
    -- changes all of the errors of p, the registered ones too
    """  #668 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #668 (line in Coconut source)
else:  #668 (line in Coconut source)
    @_coconut_tco  #668 (line in Coconut source)
    @_coconut_match_params('0 func, p')  #668 (line in Coconut source)
    def region(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #668 (line in Coconut source)
        """
    region :: MonadParsec e s m => (ParseError s e -> ParseError s e) -> m a -> m a
    -- changes all of the errors of p, the registered ones too
    """  #668 (line in Coconut source)

        _coconut_match_check_2 = False  # type: _coconut.bool  #668 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #668 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #668 (line in Coconut source)
        if not _coconut_match_check_2:  #675 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("func" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("p" in _coconut_match_kwargs)):  #675 (line in Coconut source)
                _coconut_match_temp_99 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("func")  #675 (line in Coconut source)
                _coconut_match_temp_100 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("p")  #675 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_match_temp_99  #675 (line in Coconut source)
                _coconut_match_set_name_p = _coconut_match_temp_100  #675 (line in Coconut source)
                if not _coconut_match_kwargs:  #675 (line in Coconut source)
                    _coconut_match_check_2 = True  #675 (line in Coconut source)
            if _coconut_match_check_2:  #675 (line in Coconut source)
                func = _coconut_match_set_name_func  #675 (line in Coconut source)
                p = _coconut_match_set_name_p  #675 (line in Coconut source)

                return _coconut_tail_call_of(_errors.__bind__)(lambda before: _set_errors([]).__bind__(lambda _: (bind)(observing(p),  #676 (line in Coconut source)
                    (lambda result: _errors.__bind__(  #677 (line in Coconut source)
                        lambda during: _set_errors(list(map(func, during)) + before).__bind__(  #678 (line in Coconut source)
                            lambda _: _region_result(func, result)))))))  #679 (line in Coconut source)



        if _coconut_match_check_2 is False:  #668 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def region[A, M]', _coconut_match_args, _coconut_match_kwargs)  #668 (line in Coconut source)




if TYPE_CHECKING:  #685 (line in Coconut source)
    @_coconut_tco  #685 (line in Coconut source)
    def _region_result(func: _coconut.typing.Callable[[ParseError], ParseError], result: Either[ParseError, T.Any]) -> Parsec[T.Any]:  #685 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_1() -> None:  #685 (line in Coconut source)
            if _coconut.isinstance(result, _coconut.unhandled_data_type(Left, 1)[0] or Left) or _coconut.isinstance(result, _coconut.unhandled_data_type(Right, 1)[0] or Right):  #685 (line in Coconut source)
                pass  #685 (line in Coconut source)
            else:  #685 (line in Coconut source)
                _coconut.match_must_be_total(result)  #685 (line in Coconut source)
        _coconut_case_fields_0 = _coconut_match_fields(None, Left, 'Left', 1)  # type: _coconut_matched_fields  #690 (line in Coconut source)
        _coconut_case_fields_1 = _coconut_match_fields(None, Right, 'Right', 1)  # type: _coconut_matched_fields  #691 (line in Coconut source)
        if _coconut.isinstance(result, Left):  #690 (line in Coconut source)
            err = _coconut.data_fields_tuple(_coconut.fields_of(Left)(result))[0]  #690 (line in Coconut source)
            return parseError(func(err))  #690 (line in Coconut source)
        if _coconut.isinstance(result, Right):  #691 (line in Coconut source)
            x = _coconut.data_fields_tuple(_coconut.fields_of(Right)(result))[0]  #691 (line in Coconut source)
            return _Pure(x)  #691 (line in Coconut source)


        raise _coconut.NotImplementedError  #685 (line in Coconut source)
else:  #685 (line in Coconut source)
    @_coconut_tco  #685 (line in Coconut source)
    @_coconut_match_params('2 func, result', {"func": '_coconut.typing.Callable[[ParseError], ParseError]', "result": 'Either[ParseError, T.Any]', "return": 'Parsec[T.Any]'})  #685 (line in Coconut source)
    def _region_result(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #685 (line in Coconut source)

        _coconut_match_check_3 = False  # type: _coconut.bool  #685 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #685 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #685 (line in Coconut source)
        if not _coconut_match_check_3:  #690 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("func" not in _coconut_match_kwargs):  #690 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_match_args[0]  #690 (line in Coconut source)
                _coconut_match_temp_101 = _coconut_match_args[1]  #690 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_101, Left if TYPE_CHECKING or _coconut_type(Left) is _coconut_type else _coconut_checkable(Left)):  #690 (line in Coconut source)
                    _coconut_match_temp_102 = _coconut_match_fields(_coconut_match_temp_101, Left, 'Left', 1)  # type: _coconut_matched_fields  #690 (line in Coconut source)
                    if _coconut_match_temp_102 is not None:  #690 (line in Coconut source)
                        _coconut_match_set_name_err = _coconut_match_temp_102[0]  #690 (line in Coconut source)
                        if not _coconut_match_kwargs:  #690 (line in Coconut source)
                            _coconut_match_check_3 = True  #690 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_102 is None:  #690 (line in Coconut source)
                        _coconut_match_check_3 = None  #690 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_101, Left, 'Left', 1, ())  #690 (line in Coconut source)
            if _coconut_match_check_3:  #690 (line in Coconut source)
                func = _coconut_match_set_name_func  #690 (line in Coconut source)
                err = _coconut_match_set_name_err  #690 (line in Coconut source)

                return _coconut_tail_call_of(parseError)(func(err))  #690 (line in Coconut source)

        if not _coconut_match_check_3:  #691 (line in Coconut source)
            if _coconut_match_args_len == 2:  #691 (line in Coconut source)
                _coconut_match_temp_103 = _coconut_match_args[1]  #691 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_103, Right if TYPE_CHECKING or _coconut_type(Right) is _coconut_type else _coconut_checkable(Right)):  #691 (line in Coconut source)
                    _coconut_match_temp_104 = _coconut_match_fields(_coconut_match_temp_103, Right, 'Right', 1)  # type: _coconut_matched_fields  #691 (line in Coconut source)
                    if _coconut_match_temp_104 is not None:  #691 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_104[0]  #691 (line in Coconut source)
                        if not _coconut_match_kwargs:  #691 (line in Coconut source)
                            _coconut_match_check_3 = True  #691 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_104 is None:  #691 (line in Coconut source)
                        _coconut_match_check_3 = None  #691 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_103, Right, 'Right', 1, ())  #691 (line in Coconut source)
            if _coconut_match_check_3:  #691 (line in Coconut source)
                x = _coconut_match_set_name_x  #691 (line in Coconut source)

                return _Pure(x)  #691 (line in Coconut source)



        if not _coconut_match_check_3:  #685 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _region_result', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_3 is None and _coconut_match_left_out_0)  #685 (line in Coconut source)




@_coconut_tco  #694 (line in Coconut source)
def registerParseError(err: ParseError) -> Parsec[Unit]:  #694 (line in Coconut source)
    """
    registerParseError :: MonadParsec e s m => ParseError s e -> m ()
    -- records an error and goes on parsing: the parse fails at its end, with
    --  all of the recorded errors
    """  #699 (line in Coconut source)
    return _coconut_tail_call_of(_errors.__bind__)(lambda errors: _set_errors([err,] + errors))  #700 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(registerParseError)  #694 (line in Coconut source)


@_coconut_tco  #703 (line in Coconut source)
def registerFailure(  #703 (line in Coconut source)
    unexpected: Maybe[ErrorItem],  #704 (line in Coconut source)
    expected: _coconut.typing.Iterable[ErrorItem]  #705 (line in Coconut source)
    ) -> Parsec[Unit]:  #706 (line in Coconut source)
    """
    registerFailure :: MonadParsec e s m => Maybe (ErrorItem (Token s)) -> Set (ErrorItem (Token s)) -> m ()
    """  #709 (line in Coconut source)
    return _coconut_tail_call_of(getOffset.__bind__)(  #710 (line in Coconut source)
        lambda offset: registerParseError(  #711 (line in Coconut source)
            TrivialError(offset, unexpected, frozenset(expected))))  #712 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(registerFailure)  #703 (line in Coconut source)


@_coconut_tco  #717 (line in Coconut source)
def registerFancyFailure(errors: _coconut.typing.Iterable[ErrorFancy]) -> Parsec[Unit]:  #717 (line in Coconut source)
    """
    registerFancyFailure :: MonadParsec e s m => Set (ErrorFancy e) -> m ()
    """  #720 (line in Coconut source)
    return _coconut_tail_call_of(getOffset.__bind__)(  #721 (line in Coconut source)
        lambda offset: registerParseError(FancyError(offset, frozenset(errors))))  #722 (line in Coconut source)


# Changing how a parser behaves:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(registerFancyFailure)  #717 (line in Coconut source)


if TYPE_CHECKING:  #729 (line in Coconut source)
    _coconut_typevar_A_7 = _coconut.typing.TypeVar("_coconut_typevar_A_7", infer_variance=True)  #729 (line in Coconut source)
    _coconut_typevar_M_2 = _coconut.typing.TypeVar("_coconut_typevar_M_2", infer_variance=True)  #729 (line in Coconut source)
    @_coconut.typing.overload  #729 (line in Coconut source)
    @_coconut_tco  #729 (line in Coconut source)
    def label(name: str, p: Parsec[_coconut_typevar_A_7]) -> Parsec[_coconut_typevar_A_7]:  #729 (line in Coconut source)
        """
    label :: MonadParsec e s m => String -> m a -> m a
    -- if p fails without consuming input, it says that it expected name
    """  #729 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #729 (line in Coconut source)
    @_coconut.typing.overload  #729 (line in Coconut source)
    @_coconut_tco  #729 (line in Coconut source)
    def label(name: str, p: _coconut_typevar_M_2) -> _coconut_typevar_M_2:  #729 (line in Coconut source)
        """
    label :: MonadParsec e s m => String -> m a -> m a
    -- if p fails without consuming input, it says that it expected name
    """  #729 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #729 (line in Coconut source)
    @_coconut_tco  #729 (line in Coconut source)
    def label(*_coconut_args: _coconut.typing.Any, **_coconut_kwargs: _coconut.typing.Any):  #729 (line in Coconut source)
        """
    label :: MonadParsec e s m => String -> m a -> m a
    -- if p fails without consuming input, it says that it expected name
    """  #729 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #729 (line in Coconut source)
else:  #729 (line in Coconut source)
    @_coconut_tco  #729 (line in Coconut source)
    @_coconut_match_params('0 name, p')  #729 (line in Coconut source)
    def label(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #729 (line in Coconut source)
        """
    label :: MonadParsec e s m => String -> m a -> m a
    -- if p fails without consuming input, it says that it expected name
    """  #729 (line in Coconut source)

        _coconut_match_check_4 = False  # type: _coconut.bool  #729 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #729 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #729 (line in Coconut source)
        if not _coconut_match_check_4:  #736 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("name" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("p" in _coconut_match_kwargs)):  #736 (line in Coconut source)
                _coconut_match_temp_105 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("name")  #736 (line in Coconut source)
                _coconut_match_temp_106 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("p")  #736 (line in Coconut source)
                _coconut_match_set_name_name = _coconut_match_temp_105  #736 (line in Coconut source)
                _coconut_match_set_name_p = _coconut_match_temp_106  #736 (line in Coconut source)
                if not _coconut_match_kwargs:  #736 (line in Coconut source)
                    _coconut_match_check_4 = True  #736 (line in Coconut source)
            if _coconut_match_check_4:  #736 (line in Coconut source)
                name = _coconut_match_set_name_name  #736 (line in Coconut source)
                p = _coconut_match_set_name_p  #736 (line in Coconut source)

                return _coconut_tail_call_of(over_stack)("label", lambda q: _Label(asParsec(q), name), _parser(p))  #736 (line in Coconut source)





        if _coconut_match_check_4 is False:  #729 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def label[A, M]', _coconut_match_args, _coconut_match_kwargs)  #729 (line in Coconut source)




@_coconut_tco  #742 (line in Coconut source)
def _coconut_op_U3c_U3f_U3e(p: T.Any, name: str) -> T.Any:  #742 (line in Coconut source)
    """
    (<?>) :: MonadParsec e s m => m a -> String -> m a
    """  #745 (line in Coconut source)
    return _coconut_tail_call_of(label)(name, p)  #746 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_op_U3c_U3f_U3e)  #742 (line in Coconut source)


if TYPE_CHECKING:  #749 (line in Coconut source)
    _coconut_typevar_A_8 = _coconut.typing.TypeVar("_coconut_typevar_A_8", infer_variance=True)  #749 (line in Coconut source)
    _coconut_typevar_M_3 = _coconut.typing.TypeVar("_coconut_typevar_M_3", infer_variance=True)  #749 (line in Coconut source)
    @_coconut.typing.overload  #749 (line in Coconut source)
    @_coconut_tco  #749 (line in Coconut source)
    def hidden(p: Parsec[_coconut_typevar_A_8]) -> Parsec[_coconut_typevar_A_8]:  #749 (line in Coconut source)
        """
    hidden :: MonadParsec e s m => m a -> m a
    -- leaves p out of what errors say was expected
    """  #749 (line in Coconut source)

        return label("", p)  #756 (line in Coconut source)


    @_coconut.typing.overload  #749 (line in Coconut source)
    @_coconut_tco  #749 (line in Coconut source)
    def hidden(p: _coconut_typevar_M_3) -> _coconut_typevar_M_3:  #749 (line in Coconut source)
        """
    hidden :: MonadParsec e s m => m a -> m a
    -- leaves p out of what errors say was expected
    """  #749 (line in Coconut source)

        return label("", p)  #756 (line in Coconut source)


    @_coconut_tco  #749 (line in Coconut source)
    def hidden(*_coconut_args: _coconut.typing.Any, **_coconut_kwargs: _coconut.typing.Any):  #749 (line in Coconut source)
        """
    hidden :: MonadParsec e s m => m a -> m a
    -- leaves p out of what errors say was expected
    """  #749 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #749 (line in Coconut source)
else:  #749 (line in Coconut source)
    @_coconut_tco  #749 (line in Coconut source)
    @_coconut_match_params('0 p')  #749 (line in Coconut source)
    def hidden(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #749 (line in Coconut source)
        """
    hidden :: MonadParsec e s m => m a -> m a
    -- leaves p out of what errors say was expected
    """  #749 (line in Coconut source)

        _coconut_match_check_5 = False  # type: _coconut.bool  #749 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #749 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #749 (line in Coconut source)
        if not _coconut_match_check_5:  #756 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("p" in _coconut_match_kwargs)):  #756 (line in Coconut source)
                _coconut_match_temp_107 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("p")  #756 (line in Coconut source)
                _coconut_match_set_name_p = _coconut_match_temp_107  #756 (line in Coconut source)
                if not _coconut_match_kwargs:  #756 (line in Coconut source)
                    _coconut_match_check_5 = True  #756 (line in Coconut source)
            if _coconut_match_check_5:  #756 (line in Coconut source)
                p = _coconut_match_set_name_p  #756 (line in Coconut source)

                return _coconut_tail_call_of(label)("", p)  #756 (line in Coconut source)



        if _coconut_match_check_5 is False:  #749 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def hidden[A, M]', _coconut_match_args, _coconut_match_kwargs)  #749 (line in Coconut source)




if TYPE_CHECKING:  #759 (line in Coconut source)
    _coconut_typevar_A_9 = _coconut.typing.TypeVar("_coconut_typevar_A_9", infer_variance=True)  #759 (line in Coconut source)
    _coconut_typevar_M_4 = _coconut.typing.TypeVar("_coconut_typevar_M_4", infer_variance=True)  #759 (line in Coconut source)
    @_coconut.typing.overload  #759 (line in Coconut source)
    @_coconut_tco  #759 (line in Coconut source)
    def try_(p: Parsec[_coconut_typevar_A_9]) -> Parsec[_coconut_typevar_A_9]:  #759 (line in Coconut source)
        """
    try :: MonadParsec e s m => m a -> m a
    -- p, but if p fails after consuming input, as if it hadn't consumed any
    """  #759 (line in Coconut source)

        return over_stack("try_", _coconut_base_compose(asParsec, (_Try, 0, False)), _parser(p))  #766 (line in Coconut source)


    @_coconut.typing.overload  #759 (line in Coconut source)
    @_coconut_tco  #759 (line in Coconut source)
    def try_(p: _coconut_typevar_M_4) -> _coconut_typevar_M_4:  #759 (line in Coconut source)
        """
    try :: MonadParsec e s m => m a -> m a
    -- p, but if p fails after consuming input, as if it hadn't consumed any
    """  #759 (line in Coconut source)

        return over_stack("try_", _coconut_base_compose(asParsec, (_Try, 0, False)), _parser(p))  #766 (line in Coconut source)


    @_coconut_tco  #759 (line in Coconut source)
    def try_(*_coconut_args: _coconut.typing.Any, **_coconut_kwargs: _coconut.typing.Any):  #759 (line in Coconut source)
        """
    try :: MonadParsec e s m => m a -> m a
    -- p, but if p fails after consuming input, as if it hadn't consumed any
    """  #759 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #759 (line in Coconut source)
else:  #759 (line in Coconut source)
    @_coconut_tco  #759 (line in Coconut source)
    @_coconut_match_params('0 p')  #759 (line in Coconut source)
    def try_(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #759 (line in Coconut source)
        """
    try :: MonadParsec e s m => m a -> m a
    -- p, but if p fails after consuming input, as if it hadn't consumed any
    """  #759 (line in Coconut source)

        _coconut_match_check_6 = False  # type: _coconut.bool  #759 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #759 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #759 (line in Coconut source)
        if not _coconut_match_check_6:  #766 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("p" in _coconut_match_kwargs)):  #766 (line in Coconut source)
                _coconut_match_temp_108 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("p")  #766 (line in Coconut source)
                _coconut_match_set_name_p = _coconut_match_temp_108  #766 (line in Coconut source)
                if not _coconut_match_kwargs:  #766 (line in Coconut source)
                    _coconut_match_check_6 = True  #766 (line in Coconut source)
            if _coconut_match_check_6:  #766 (line in Coconut source)
                p = _coconut_match_set_name_p  #766 (line in Coconut source)

                return _coconut_tail_call_of(over_stack)("try_", _coconut_base_compose(asParsec, (_Try, 0, False)), _parser(p))  #766 (line in Coconut source)



        if _coconut_match_check_6 is False:  #759 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def try_[A, M]', _coconut_match_args, _coconut_match_kwargs)  #759 (line in Coconut source)




if TYPE_CHECKING:  #769 (line in Coconut source)
    _coconut_typevar_A_10 = _coconut.typing.TypeVar("_coconut_typevar_A_10", infer_variance=True)  #769 (line in Coconut source)
    _coconut_typevar_M_5 = _coconut.typing.TypeVar("_coconut_typevar_M_5", infer_variance=True)  #769 (line in Coconut source)
    @_coconut.typing.overload  #769 (line in Coconut source)
    @_coconut_tco  #769 (line in Coconut source)
    def lookAhead(p: Parsec[_coconut_typevar_A_10]) -> Parsec[_coconut_typevar_A_10]:  #769 (line in Coconut source)
        """
    lookAhead :: MonadParsec e s m => m a -> m a
    -- p's result, without consuming input (if p fails after consuming
    --  input, lookAhead does too)
    """  #769 (line in Coconut source)

        return over_looking("lookAhead", _coconut_base_compose(asParsec, (_LookAhead, 0, False)), _parser(p))  #777 (line in Coconut source)


    @_coconut.typing.overload  #769 (line in Coconut source)
    @_coconut_tco  #769 (line in Coconut source)
    def lookAhead(p: _coconut_typevar_M_5) -> _coconut_typevar_M_5:  #769 (line in Coconut source)
        """
    lookAhead :: MonadParsec e s m => m a -> m a
    -- p's result, without consuming input (if p fails after consuming
    --  input, lookAhead does too)
    """  #769 (line in Coconut source)

        return over_looking("lookAhead", _coconut_base_compose(asParsec, (_LookAhead, 0, False)), _parser(p))  #777 (line in Coconut source)


    @_coconut_tco  #769 (line in Coconut source)
    def lookAhead(*_coconut_args: _coconut.typing.Any, **_coconut_kwargs: _coconut.typing.Any):  #769 (line in Coconut source)
        """
    lookAhead :: MonadParsec e s m => m a -> m a
    -- p's result, without consuming input (if p fails after consuming
    --  input, lookAhead does too)
    """  #769 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #769 (line in Coconut source)
else:  #769 (line in Coconut source)
    @_coconut_tco  #769 (line in Coconut source)
    @_coconut_match_params('0 p')  #769 (line in Coconut source)
    def lookAhead(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #769 (line in Coconut source)
        """
    lookAhead :: MonadParsec e s m => m a -> m a
    -- p's result, without consuming input (if p fails after consuming
    --  input, lookAhead does too)
    """  #769 (line in Coconut source)

        _coconut_match_check_7 = False  # type: _coconut.bool  #769 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #769 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #769 (line in Coconut source)
        if not _coconut_match_check_7:  #777 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("p" in _coconut_match_kwargs)):  #777 (line in Coconut source)
                _coconut_match_temp_109 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("p")  #777 (line in Coconut source)
                _coconut_match_set_name_p = _coconut_match_temp_109  #777 (line in Coconut source)
                if not _coconut_match_kwargs:  #777 (line in Coconut source)
                    _coconut_match_check_7 = True  #777 (line in Coconut source)
            if _coconut_match_check_7:  #777 (line in Coconut source)
                p = _coconut_match_set_name_p  #777 (line in Coconut source)

                return _coconut_tail_call_of(over_looking)("lookAhead", _coconut_base_compose(asParsec, (_LookAhead, 0, False)), _parser(p))  #777 (line in Coconut source)



        if _coconut_match_check_7 is False:  #769 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def lookAhead[A, M]', _coconut_match_args, _coconut_match_kwargs)  #769 (line in Coconut source)




if TYPE_CHECKING:  #780 (line in Coconut source)
    @_coconut.typing.overload  #780 (line in Coconut source)
    @_coconut_tco  #780 (line in Coconut source)
    def notFollowedBy(p: Parsec[T.Any]) -> Parsec[Unit]:  #780 (line in Coconut source)
        """
    notFollowedBy :: MonadParsec e s m => m a -> m ()
    -- succeeds only if p fails, and never consumes input
    """  #780 (line in Coconut source)

        return over_discarding("notFollowedBy", _coconut_base_compose(asParsec, (_NotFollowedBy, 0, False)), _parser(p))  #787 (line in Coconut source)


    @_coconut.typing.overload  #780 (line in Coconut source)
    @_coconut_tco  #780 (line in Coconut source)
    def notFollowedBy(p: T.Any) -> T.Any:  #780 (line in Coconut source)
        """
    notFollowedBy :: MonadParsec e s m => m a -> m ()
    -- succeeds only if p fails, and never consumes input
    """  #780 (line in Coconut source)

        return over_discarding("notFollowedBy", _coconut_base_compose(asParsec, (_NotFollowedBy, 0, False)), _parser(p))  #787 (line in Coconut source)


    @_coconut_tco  #780 (line in Coconut source)
    def notFollowedBy(*_coconut_args: _coconut.typing.Any, **_coconut_kwargs: _coconut.typing.Any):  #780 (line in Coconut source)
        """
    notFollowedBy :: MonadParsec e s m => m a -> m ()
    -- succeeds only if p fails, and never consumes input
    """  #780 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #780 (line in Coconut source)
else:  #780 (line in Coconut source)
    @_coconut_tco  #780 (line in Coconut source)
    @_coconut_match_params('0 p')  #780 (line in Coconut source)
    def notFollowedBy(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #780 (line in Coconut source)
        """
    notFollowedBy :: MonadParsec e s m => m a -> m ()
    -- succeeds only if p fails, and never consumes input
    """  #780 (line in Coconut source)

        _coconut_match_check_8 = False  # type: _coconut.bool  #780 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #780 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #780 (line in Coconut source)
        if not _coconut_match_check_8:  #787 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("p" in _coconut_match_kwargs)):  #787 (line in Coconut source)
                _coconut_match_temp_110 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("p")  #787 (line in Coconut source)
                _coconut_match_set_name_p = _coconut_match_temp_110  #787 (line in Coconut source)
                if not _coconut_match_kwargs:  #787 (line in Coconut source)
                    _coconut_match_check_8 = True  #787 (line in Coconut source)
            if _coconut_match_check_8:  #787 (line in Coconut source)
                p = _coconut_match_set_name_p  #787 (line in Coconut source)

                return _coconut_tail_call_of(over_discarding)("notFollowedBy", _coconut_base_compose(asParsec, (_NotFollowedBy, 0, False)), _parser(p))  #787 (line in Coconut source)



        if _coconut_match_check_8 is False:  #780 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def notFollowedBy', _coconut_match_args, _coconut_match_kwargs)  #780 (line in Coconut source)




if TYPE_CHECKING:  #790 (line in Coconut source)
    _coconut_typevar_A_11 = _coconut.typing.TypeVar("_coconut_typevar_A_11", infer_variance=True)  #790 (line in Coconut source)
    _coconut_typevar_B_3 = _coconut.typing.TypeVar("_coconut_typevar_B_3", infer_variance=True)  #790 (line in Coconut source)
    @_coconut.typing.overload  #790 (line in Coconut source)
    @_coconut_tco  #790 (line in Coconut source)
    def withRecovery(handler: _coconut.typing.Callable[[ParseError], Parsec[_coconut_typevar_B_3]], p: Parsec[_coconut_typevar_A_11]) -> Parsec[_coconut.Union[_coconut_typevar_A_11, _coconut_typevar_B_3]]:  #790 (line in Coconut source)
        """
    withRecovery :: MonadParsec e s m => (ParseError s e -> m a) -> m a -> m a
    -- if p fails, goes on with handler from where it failed; to report
    --  several errors, handler can register the error and skip to a place
    --  where parsing makes sense again
    """  #790 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #790 (line in Coconut source)
    @_coconut.typing.overload  #790 (line in Coconut source)
    @_coconut_tco  #790 (line in Coconut source)
    def withRecovery(handler: _coconut.typing.Callable[[ParseError], T.Any], p: T.Any) -> T.Any:  #790 (line in Coconut source)
        """
    withRecovery :: MonadParsec e s m => (ParseError s e -> m a) -> m a -> m a
    -- if p fails, goes on with handler from where it failed; to report
    --  several errors, handler can register the error and skip to a place
    --  where parsing makes sense again
    """  #790 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #790 (line in Coconut source)
    @_coconut_tco  #790 (line in Coconut source)
    def withRecovery(*_coconut_args: _coconut.typing.Any, **_coconut_kwargs: _coconut.typing.Any):  #790 (line in Coconut source)
        """
    withRecovery :: MonadParsec e s m => (ParseError s e -> m a) -> m a -> m a
    -- if p fails, goes on with handler from where it failed; to report
    --  several errors, handler can register the error and skip to a place
    --  where parsing makes sense again
    """  #790 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #790 (line in Coconut source)
else:  #790 (line in Coconut source)
    @_coconut_tco  #790 (line in Coconut source)
    @_coconut_match_params('0 handler, p')  #790 (line in Coconut source)
    def withRecovery(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #790 (line in Coconut source)
        """
    withRecovery :: MonadParsec e s m => (ParseError s e -> m a) -> m a -> m a
    -- if p fails, goes on with handler from where it failed; to report
    --  several errors, handler can register the error and skip to a place
    --  where parsing makes sense again
    """  #790 (line in Coconut source)

        _coconut_match_check_9 = False  # type: _coconut.bool  #790 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #790 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #790 (line in Coconut source)
        if not _coconut_match_check_9:  #799 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("handler" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("p" in _coconut_match_kwargs)):  #799 (line in Coconut source)
                _coconut_match_temp_111 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("handler")  #799 (line in Coconut source)
                _coconut_match_temp_112 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("p")  #799 (line in Coconut source)
                _coconut_match_set_name_handler = _coconut_match_temp_111  #799 (line in Coconut source)
                _coconut_match_set_name_p = _coconut_match_temp_112  #799 (line in Coconut source)
                if not _coconut_match_kwargs:  #799 (line in Coconut source)
                    _coconut_match_check_9 = True  #799 (line in Coconut source)
            if _coconut_match_check_9:  #799 (line in Coconut source)
                handler = _coconut_match_set_name_handler  #799 (line in Coconut source)
                p = _coconut_match_set_name_p  #799 (line in Coconut source)

                return _coconut_tail_call_of(over_recovery)(  #799 (line in Coconut source)
                    "withRecovery", lambda h, q: _Recover(asParsec(q), h), handler, _parser(p))  #800 (line in Coconut source)



        if _coconut_match_check_9 is False:  #790 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def withRecovery[A, B]', _coconut_match_args, _coconut_match_kwargs)  #790 (line in Coconut source)




if TYPE_CHECKING:  #804 (line in Coconut source)
    _coconut_typevar_A_12 = _coconut.typing.TypeVar("_coconut_typevar_A_12", infer_variance=True)  #804 (line in Coconut source)
    @_coconut.typing.overload  #804 (line in Coconut source)
    @_coconut_tco  #804 (line in Coconut source)
    def observing(p: Parsec[_coconut_typevar_A_12]) -> Parsec[Either[ParseError, _coconut_typevar_A_12]]:  #804 (line in Coconut source)
        """
    observing :: MonadParsec e s m => m a -> m (Either (ParseError s e) a)
    -- gives p's error as a Left, instead of failing (wherever p stopped)
    """  #804 (line in Coconut source)

        return over_observing("observing", _coconut_base_compose(asParsec, (_Observe, 0, False)), _parser(p))  #811 (line in Coconut source)


    # Primitive parsers:


    @_coconut.typing.overload  #804 (line in Coconut source)
    @_coconut_tco  #804 (line in Coconut source)
    def observing(p: T.Any) -> T.Any:  #804 (line in Coconut source)
        """
    observing :: MonadParsec e s m => m a -> m (Either (ParseError s e) a)
    -- gives p's error as a Left, instead of failing (wherever p stopped)
    """  #804 (line in Coconut source)

        return over_observing("observing", _coconut_base_compose(asParsec, (_Observe, 0, False)), _parser(p))  #811 (line in Coconut source)





    @_coconut_tco  #804 (line in Coconut source)
    def observing(*_coconut_args: _coconut.typing.Any, **_coconut_kwargs: _coconut.typing.Any):  #804 (line in Coconut source)
        """
    observing :: MonadParsec e s m => m a -> m (Either (ParseError s e) a)
    -- gives p's error as a Left, instead of failing (wherever p stopped)
    """  #804 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #804 (line in Coconut source)
else:  #804 (line in Coconut source)
    @_coconut_tco  #804 (line in Coconut source)
    @_coconut_match_params('0 p')  #804 (line in Coconut source)
    def observing(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #804 (line in Coconut source)
        """
    observing :: MonadParsec e s m => m a -> m (Either (ParseError s e) a)
    -- gives p's error as a Left, instead of failing (wherever p stopped)
    """  #804 (line in Coconut source)

        _coconut_match_check_10 = False  # type: _coconut.bool  #804 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #804 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #804 (line in Coconut source)
        if not _coconut_match_check_10:  #811 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("p" in _coconut_match_kwargs)):  #811 (line in Coconut source)
                _coconut_match_temp_113 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("p")  #811 (line in Coconut source)
                _coconut_match_set_name_p = _coconut_match_temp_113  #811 (line in Coconut source)
                if not _coconut_match_kwargs:  #811 (line in Coconut source)
                    _coconut_match_check_10 = True  #811 (line in Coconut source)
            if _coconut_match_check_10:  #811 (line in Coconut source)
                p = _coconut_match_set_name_p  #811 (line in Coconut source)

                return _coconut_tail_call_of(over_observing)("observing", _coconut_base_compose(asParsec, (_Observe, 0, False)), _parser(p))  #811 (line in Coconut source)






        if _coconut_match_check_10 is False:  #804 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def observing[A]', _coconut_match_args, _coconut_match_kwargs)  #804 (line in Coconut source)




@_coconut_tco  #817 (line in Coconut source)
def _chunk(inp: T.Any, start: int, end: int) -> T.Any:  #817 (line in Coconut source)
    """Some tokens, as they are in a Tokens (hashable)."""  #818 (line in Coconut source)
    _coconut_where_chunk_0 = inp[start:end]  #820 (line in Coconut source)


    if (isinstance)(_coconut_where_chunk_0, (str, bytes)):  #819 (line in Coconut source)
        return _coconut_where_chunk_0  #819 (line in Coconut source)
    return _coconut_tail_call_of(tuple)(_coconut_where_chunk_0)  #819 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_chunk)  #817 (line in Coconut source)


@_coconut_tco  #823 (line in Coconut source)
def _item_at(st: _St, idx: int) -> ErrorItem:  #823 (line in Coconut source)
    if idx < len(st.inp):  #824 (line in Coconut source)
        return _coconut_tail_call_of(Tokens)(_chunk(st.inp, idx, idx + 1))  #824 (line in Coconut source)
    return _coconut_tail_call_of(EndOfInput)()  #824 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_item_at)  #823 (line in Coconut source)


if TYPE_CHECKING:  #827 (line in Coconut source)
    @_coconut_tco  #827 (line in Coconut source)
    def _token_like(inp: T.Any, tok: T.Any) -> T.Any:  #827 (line in Coconut source)
        """A token as a chunk of the same type as the input."""  #827 (line in Coconut source)

        if _coconut.isinstance(inp, str):  #830 (line in Coconut source)
            return tok  #830 (line in Coconut source)
        if _coconut.isinstance(inp, bytes):  #831 (line in Coconut source)
            return tok if (isinstance)(tok, bytes) else bytes([tok,])  #831 (line in Coconut source)
        return (tok,)  #832 (line in Coconut source)


#: eof :: MonadParsec e s m => m ()
#: -- succeeds only at the end of the input
else:  #827 (line in Coconut source)
    @_coconut_tco  #827 (line in Coconut source)
    @_coconut_match_params('1 inp, tok', {"inp": 'T.Any', "tok": 'T.Any', "return": 'T.Any'})  #827 (line in Coconut source)
    def _token_like(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #827 (line in Coconut source)
        """A token as a chunk of the same type as the input."""  #827 (line in Coconut source)

        _coconut_match_check_11 = False  # type: _coconut.bool  #827 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #827 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #827 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #827 (line in Coconut source)
        if not _coconut_match_check_11:  #830 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #830 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("tok" in _coconut_match_kwargs)):  #830 (line in Coconut source)
                if (isinstance)(_coconut_match_args[0], str):  #830 (line in Coconut source)
                    _coconut_match_temp_114 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("tok")  #830 (line in Coconut source)
                    _coconut_match_set_name_tok = _coconut_match_temp_114  #830 (line in Coconut source)
                    if not _coconut_match_kwargs:  #830 (line in Coconut source)
                        _coconut_match_check_11 = True  #830 (line in Coconut source)
            if _coconut_match_check_11:  #830 (line in Coconut source)
                tok = _coconut_match_set_name_tok  #830 (line in Coconut source)

                return tok  #830 (line in Coconut source)

        if not _coconut_match_check_11:  #831 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #831 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("tok" in _coconut_match_kwargs)):  #831 (line in Coconut source)
                if (isinstance)(_coconut_match_args[0], bytes):  #831 (line in Coconut source)
                    _coconut_match_temp_115 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("tok")  #831 (line in Coconut source)
                    _coconut_match_set_name_tok = _coconut_match_temp_115  #831 (line in Coconut source)
                    if not _coconut_match_kwargs:  #831 (line in Coconut source)
                        _coconut_match_check_11 = True  #831 (line in Coconut source)
            if _coconut_match_check_11:  #831 (line in Coconut source)
                tok = _coconut_match_set_name_tok  #831 (line in Coconut source)

                if (isinstance)(tok, bytes):  #831 (line in Coconut source)
                    return tok  #831 (line in Coconut source)
                return _coconut_tail_call_of(bytes)([tok,])  #831 (line in Coconut source)

        if not _coconut_match_check_11:  #832 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #832 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("tok" in _coconut_match_kwargs)):  #832 (line in Coconut source)
                _coconut_match_temp_116 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("tok")  #832 (line in Coconut source)
                _coconut_match_set_name_tok = _coconut_match_temp_116  #832 (line in Coconut source)
                if not _coconut_match_kwargs:  #832 (line in Coconut source)
                    _coconut_match_check_11 = True  #832 (line in Coconut source)
            if _coconut_match_check_11:  #832 (line in Coconut source)
                tok = _coconut_match_set_name_tok  #832 (line in Coconut source)

                return (tok,)  #832 (line in Coconut source)





        if _coconut_match_check_11 is False:  #827 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _token_like', _coconut_match_args, _coconut_match_kwargs)  #827 (line in Coconut source)




eof: Parsec[Unit] = _Prim(lambda st, idx: (  #837 (line in Coconut source)
    _Ok((), idx, st, _no_hints, False) if idx >= len(st.inp)  #838 (line in Coconut source)
    else _failed(st, idx, Just(_item_at(st, idx)), _coconut.frozenset([EndOfInput()]))))  #839 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #837 (line in Coconut source)


_coconut_typevar_A_13 = _coconut.typing.TypeVar("_coconut_typevar_A_13", infer_variance=True)  #843 (line in Coconut source)

def token(test: _coconut.typing.Callable[[T.Any], Maybe[_coconut_typevar_A_13]], expected: _coconut.typing.Iterable[ErrorItem]) -> Parsec[_coconut_typevar_A_13]:  #843 (line in Coconut source)
    """
    token :: MonadParsec e s m => (Token s -> Maybe a) -> Set (ErrorItem (Token s)) -> m a
    -- accepts one token, if test returns a Just for it
    """  #847 (line in Coconut source)
    return _Prim(_coconut_partial(_token, test, frozenset(expected)))  #848 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(token)  #843 (line in Coconut source)


@_coconut_tco  #851 (line in Coconut source)
def _token(test: _coconut.typing.Callable[[T.Any], Maybe[T.Any]], expected: _Hints, st: _St, idx: int) -> _Reply:  #851 (line in Coconut source)
    _coconut_case_match_to_8 = test(st.inp[idx]) if idx < len(st.inp) else nothing  #852 (line in Coconut source)
    _coconut_case_match_check_8 = False  # type: _coconut.bool  #853 (line in Coconut source)
    if TYPE_CHECKING:  #853 (line in Coconut source)
        _coconut_case_match_to_8_orig = _coconut_case_match_to_8  #853 (line in Coconut source)
        _coconut_match_set_name_x = _coconut.unmatched  #853 (line in Coconut source)
        x = _coconut.unmatched  #853 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_8, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just)):  #853 (line in Coconut source)
        _coconut_match_temp_117 = _coconut_match_fields(_coconut_case_match_to_8, Just, 'Just', 1)  # type: _coconut_matched_fields  #853 (line in Coconut source)
        if _coconut_match_temp_117 is not None:  #853 (line in Coconut source)
            _coconut_match_set_name_x = _coconut_match_temp_117[0]  #853 (line in Coconut source)
            _coconut_case_match_check_8 = True  #853 (line in Coconut source)
    if _coconut_case_match_check_8:  #853 (line in Coconut source)
        x = _coconut_match_set_name_x  #853 (line in Coconut source)
    if _coconut_case_match_check_8 is True:  #853 (line in Coconut source)
        return _Ok(x, idx + 1, st, _no_hints, True)  #853 (line in Coconut source)
    if _coconut_case_match_check_8 is False:  #854 (line in Coconut source)
        if TYPE_CHECKING:  #854 (line in Coconut source)
            _coconut_case_match_to_8 = _coconut_case_match_to_8_orig  #854 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_8, Nothing if TYPE_CHECKING or _coconut_type(Nothing) is _coconut_type else _coconut_checkable(Nothing)):  #854 (line in Coconut source)
            _coconut_match_temp_118 = _coconut_match_fields(_coconut_case_match_to_8, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #854 (line in Coconut source)
            if _coconut_match_temp_118 is not None:  #854 (line in Coconut source)
                _coconut_case_match_check_8 = True  #854 (line in Coconut source)
        if _coconut_case_match_check_8 is True:  #854 (line in Coconut source)
            return _coconut_tail_call_of(_failed)(st, idx, Just(_item_at(st, idx)), expected)  #854 (line in Coconut source)


    if _coconut_case_match_check_8 is False:  #852 (line in Coconut source)
        if TYPE_CHECKING:  #852 (line in Coconut source)
            _coconut_case_match_to_8 = _coconut_case_match_to_8_orig  #852 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_8, _coconut.unhandled_data_type(Just, 1)[0] or Just) or _coconut.isinstance(_coconut_case_match_to_8, _coconut.unhandled_data_type(Nothing, 0)[0] or Nothing):  #852 (line in Coconut source)
                _coconut.match_already_handled()  #852 (line in Coconut source)
            else:  #852 (line in Coconut source)
                _coconut.match_must_be_total(_coconut_case_match_to_8)  #852 (line in Coconut source)
                _coconut.match_unhandled(_coconut_case_match_to_8)  #852 (line in Coconut source)

    raise _coconut_MatchError('return match test(st.inp[idx]) if idx < len(st.inp) else nothing:', _coconut_case_match_to_8)  #852 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_token)  #851 (line in Coconut source)


def satisfy(pred: _coconut.typing.Callable[[T.Any], bool]) -> Parsec[T.Any]:  #857 (line in Coconut source)
    """
    satisfy :: MonadParsec e s m => (Token s -> Bool) -> m (Token s)
    """  #860 (line in Coconut source)
    return _Prim(lambda st, idx: (  #861 (line in Coconut source)
        _Ok(st.inp[idx], idx + 1, st, _no_hints, True)  #862 (line in Coconut source)
        if idx < len(st.inp) and pred(st.inp[idx])  #863 (line in Coconut source)
        else _failed(st, idx, Just(_item_at(st, idx)), _no_hints)))  #864 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(satisfy)  #857 (line in Coconut source)


def single(tok: T.Any) -> Parsec[T.Any]:  #868 (line in Coconut source)
    """
    single :: MonadParsec e s m => Token s -> m (Token s)
    -- exactly the token tok
    """  #872 (line in Coconut source)
    return _Prim(lambda st, idx: (  #873 (line in Coconut source)
        _Ok(tok, idx + 1, st, _no_hints, True)  #874 (line in Coconut source)
        if idx < len(st.inp) and st.inp[idx] == tok  #875 (line in Coconut source)
        else _failed(  #876 (line in Coconut source)
            st, idx, Just(_item_at(st, idx)), _coconut.frozenset([Tokens(_token_like(st.inp, tok))]))))  #877 (line in Coconut source)


#: anySingle :: MonadParsec e s m => m (Token s)
if not TYPE_CHECKING: _coconut_lazy_annotate_def(single)  #868 (line in Coconut source)


anySingle: Parsec[T.Any] = satisfy(const(True))  #883 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #883 (line in Coconut source)


@_coconut_tco  #886 (line in Coconut source)
def anySingleBut(tok: T.Any) -> Parsec[T.Any]:  #886 (line in Coconut source)
    """
    anySingleBut :: MonadParsec e s m => Token s -> m (Token s)
    """  #889 (line in Coconut source)
    return _coconut_tail_call_of(satisfy)(((lambda _: _ != tok) if TYPE_CHECKING else _coconut_implicit_lambda(lambda _=None: _ != tok)))  #890 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(anySingleBut)  #886 (line in Coconut source)


@_coconut_tco  #893 (line in Coconut source)
def oneOf(toks: T.Any) -> Parsec[T.Any]:  #893 (line in Coconut source)
    """
    oneOf :: (Foldable f, MonadParsec e s m) => f (Token s) -> m (Token s)
    """  #896 (line in Coconut source)
    return _coconut_tail_call_of(satisfy)(((lambda _: _ in toks) if TYPE_CHECKING else _coconut_implicit_lambda(lambda _=None: _ in toks)))  #897 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(oneOf)  #893 (line in Coconut source)


@_coconut_tco  #900 (line in Coconut source)
def noneOf(toks: T.Any) -> Parsec[T.Any]:  #900 (line in Coconut source)
    """
    noneOf :: (Foldable f, MonadParsec e s m) => f (Token s) -> m (Token s)
    """  #903 (line in Coconut source)
    return _coconut_tail_call_of(satisfy)(((lambda _: _ not in toks) if TYPE_CHECKING else _coconut_implicit_lambda(lambda _=None: _ not in toks)))  #904 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(noneOf)  #900 (line in Coconut source)


def tokens(same: _coconut.typing.Callable[[T.Any, T.Any], bool], toks: T.Any) -> Parsec[T.Any]:  #907 (line in Coconut source)
    """
    tokens :: MonadParsec e s m => (Tokens s -> Tokens s -> Bool) -> Tokens s -> m (Tokens s)
    -- as many tokens as toks has, if same(toks, those tokens); it gives the
    --  ones in the input, and never consumes input if it fails
    """  #912 (line in Coconut source)
    return _Prim(_coconut_partial(_tokens, same, toks))  #913 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(tokens)  #907 (line in Coconut source)


@_coconut_tco  #916 (line in Coconut source)
def _tokens(same: _coconut.typing.Callable[[T.Any, T.Any], bool], toks: T.Any, st: _St, idx: int) -> _Reply:  #916 (line in Coconut source)
    _coconut_where_end_0 = idx + len(toks)  #926 (line in Coconut source)
    _coconut_where_found_0 = st.inp[idx:_coconut_where_end_0]  #927 (line in Coconut source)


    if len(_coconut_where_found_0) == len(toks) and same(toks, _coconut_where_found_0):  #918 (line in Coconut source)
        return _Ok(_coconut_where_found_0, _coconut_where_end_0, st, _no_hints, _coconut_where_end_0 > idx)  #917 (line in Coconut source)
    return _coconut_tail_call_of(_failed)(  #919 (line in Coconut source)
            st,  #920 (line in Coconut source)
            idx,  #921 (line in Coconut source)
            Just(Tokens(_chunk(st.inp, idx, _coconut_where_end_0)) if len(_coconut_where_found_0) else EndOfInput()),  #922 (line in Coconut source)
            _coconut.frozenset([Tokens(_chunk(toks, 0, len(toks)))]))  #923 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_tokens)  #916 (line in Coconut source)


@_coconut_tco  #930 (line in Coconut source)
def chunk(toks: T.Any) -> Parsec[T.Any]:  #930 (line in Coconut source)
    """
    chunk :: MonadParsec e s m => Tokens s -> m (Tokens s)
    -- exactly the tokens toks
    """  #934 (line in Coconut source)
    return _coconut_tail_call_of(tokens)((_coconut.operator.eq), toks)  #935 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(chunk)  #930 (line in Coconut source)


def takeWhileP(name: Maybe[str], pred: _coconut.typing.Callable[[T.Any], bool]) -> Parsec[T.Any]:  #938 (line in Coconut source)
    """
    takeWhileP :: MonadParsec e s m => Maybe String -> (Token s -> Bool) -> m (Tokens s)
    -- as many tokens as satisfy pred, in one chunk (which is much faster
    --  than many(satisfy(pred))); name is what errors call one of them
    """  #943 (line in Coconut source)
    _coconut_where_hints_0 = _named(name)  #947 (line in Coconut source)


    return _Prim(lambda st, idx: ((lambda end: (  #944 (line in Coconut source)
        _Ok(st.inp[idx:end], end, st, _coconut_where_hints_0, end >  #945 (line in Coconut source)
        idx))))(_span(pred, st.inp, idx)))  #944 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(takeWhileP)  #938 (line in Coconut source)


def takeWhile1P(name: Maybe[str], pred: _coconut.typing.Callable[[T.Any], bool]) -> Parsec[T.Any]:  #950 (line in Coconut source)
    """
    takeWhile1P :: MonadParsec e s m => Maybe String -> (Token s -> Bool) -> m (Tokens s)
    -- like takeWhileP, but fails if there aren't any
    """  #954 (line in Coconut source)
    _coconut_where_hints_1 = _named(name)  #959 (line in Coconut source)


    return _Prim(lambda st, idx: ((lambda end: (  #955 (line in Coconut source)
        _Ok(st.inp[idx:end], end, st, _coconut_where_hints_1, True) if end > idx  #956 (line in Coconut source)
        else _failed(st, idx, Just(_item_at(st, idx)), _coconut_where_hints_1))))(  #957 (line in Coconut source)
        _span(pred, st.inp, idx)))  #955 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(takeWhile1P)  #950 (line in Coconut source)


_coconut_typevar_A_14 = _coconut.typing.TypeVar("_coconut_typevar_A_14", infer_variance=True)  #962 (line in Coconut source)

def scanned(name: Maybe[str], func: _coconut.typing.Callable[[T.Any, int], _coconut.typing.Optional[(_coconut.typing.Tuple[_coconut_typevar_A_14, int])]]) -> Parsec[_coconut_typevar_A_14]:  #962 (line in Coconut source)
    """
    scanned :: Maybe String -> (s -> Int -> Maybe (a, Int)) -> Parsec e s a
    -- (not from megaparsec) what a function finds at an index of the input,
    --  with the index after it, or None if there isn't anything. It's a quick
    --  way to parse a token, such as with a Python regular expression.
    """  #968 (line in Coconut source)
    _coconut_where_hints_2 = _named(name)  #980 (line in Coconut source)


    return _Prim(lambda st, idx: ((lambda found: (  #969 (line in Coconut source)
        _Ok(  #970 (line in Coconut source)
            found[0],  #971 (line in Coconut source)
            found[1],  #972 (line in Coconut source)
            st,  #973 (line in Coconut source)
            _coconut_where_hints_2 if found[1] == idx else _no_hints,  #974 (line in Coconut source)
            found[1] > idx)  #975 (line in Coconut source)
        if found is not None  #977 (line in Coconut source)
        else _failed(st, idx, Just(_item_at(st, idx)), _coconut_where_hints_2))))(  #978 (line in Coconut source)
        func(st.inp, idx)))  #969 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(scanned)  #962 (line in Coconut source)


def takeP(name: Maybe[str], n: int) -> Parsec[T.Any]:  #983 (line in Coconut source)
    """
    takeP :: MonadParsec e s m => Maybe String -> Int -> m (Tokens s)
    -- exactly n tokens, whatever they are
    """  #987 (line in Coconut source)
    _coconut_where_size_0 = max(n, 0)  #998 (line in Coconut source)


    return _Prim(lambda st, idx: (  #988 (line in Coconut source)
        _Ok(st.inp[idx:idx + _coconut_where_size_0], idx + _coconut_where_size_0, st, _no_hints, _coconut_where_size_0 > 0)  #989 (line in Coconut source)
        if idx + _coconut_where_size_0 <= len(st.inp)  #990 (line in Coconut source)
        else _Failed(  #991 (line in Coconut source)
            TrivialError(len(st.inp) + st.shift, Just(EndOfInput()), _named(name)),  #992 (line in Coconut source)
            idx,  #993 (line in Coconut source)
            st,  #994 (line in Coconut source)
            False)))  #995 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(takeP)  #983 (line in Coconut source)


if TYPE_CHECKING:  #1001 (line in Coconut source)
    def _named(name: Maybe[str]) -> _Hints:  #1001 (line in Coconut source)

        _coconut_case_fields_2 = _coconut_match_fields(None, Just, 'Just', 1)  # type: _coconut_matched_fields  #1003 (line in Coconut source)
        if _coconut.isinstance(name, Just):  #1003 (line in Coconut source)
            _coconut_case_name_0 = _coconut.data_fields_tuple(_coconut.fields_of(Just)(name))[0]  #1003 (line in Coconut source)
            if _coconut_case_name_0:  #1003 (line in Coconut source)
                return _coconut.frozenset([Label(_coconut_case_name_0)])  #1003 (line in Coconut source)
        return _no_hints  #1004 (line in Coconut source)


#: takeRest :: MonadParsec e s m => m (Tokens s)
#: -- the rest of the input
else:  #1001 (line in Coconut source)
    @_coconut_match_params('1 name', {"name": 'Maybe[str]', "return": '_Hints'})  #1001 (line in Coconut source)
    def _named(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #1001 (line in Coconut source)

        _coconut_match_check_12 = False  # type: _coconut.bool  #1001 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #1001 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #1001 (line in Coconut source)
        if not _coconut_match_check_12:  #1003 (line in Coconut source)
            if _coconut_match_args_len == 1:  #1003 (line in Coconut source)
                _coconut_match_temp_119 = _coconut_match_args[0]  #1003 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_119, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just)):  #1003 (line in Coconut source)
                    _coconut_match_temp_120 = _coconut_match_fields(_coconut_match_temp_119, Just, 'Just', 1)  # type: _coconut_matched_fields  #1003 (line in Coconut source)
                    if _coconut_match_temp_120 is not None:  #1003 (line in Coconut source)
                        _coconut_match_set_name_name = _coconut_match_temp_120[0]  #1003 (line in Coconut source)
                        if not _coconut_match_kwargs:  #1003 (line in Coconut source)
                            _coconut_match_check_12 = True  #1003 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_120 is None:  #1003 (line in Coconut source)
                        _coconut_match_check_12 = None  #1003 (line in Coconut source)
                        _coconut_match_left_out_1 = (_coconut_match_temp_119, Just, 'Just', 1, ())  #1003 (line in Coconut source)
            if _coconut_match_check_12:  #1003 (line in Coconut source)
                name = _coconut_match_set_name_name  #1003 (line in Coconut source)
                if name:  #1003 (line in Coconut source)

                    return _coconut.frozenset([Label(name)])  #1003 (line in Coconut source)
                else:  #1003 (line in Coconut source)
                    _coconut_match_check_12 = False  #1003 (line in Coconut source)

        if not _coconut_match_check_12:  #1004 (line in Coconut source)
            if _coconut_match_args_len == 1:  #1004 (line in Coconut source)
                if not _coconut_match_kwargs:  #1004 (line in Coconut source)
                    _coconut_match_check_12 = True  #1004 (line in Coconut source)
            if _coconut_match_check_12:  #1004 (line in Coconut source)

                return _no_hints  #1004 (line in Coconut source)





        if not _coconut_match_check_12:  #1001 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _named', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_12 is None and _coconut_match_left_out_1)  #1001 (line in Coconut source)




takeRest: Parsec[T.Any] = takeWhileP(nothing, const(True))  #1009 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #1009 (line in Coconut source)

#: atEnd :: MonadParsec e s m => m Bool
atEnd: Parsec[bool] = _Prim(  #1012 (line in Coconut source)
    lambda st, idx: _Ok(idx >= len(st.inp), idx, st, _no_hints, False))  #1013 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #1012 (line in Coconut source)


# The parser's state:


@_coconut_tco  #1020 (line in Coconut source)
def _state(st: _St, idx: int) -> State:  #1020 (line in Coconut source)
    return _coconut_tail_call_of(State)(st.inp[idx:], idx + st.shift, _pos_state(st.source), st.errors)  #1021 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_state)  #1020 (line in Coconut source)


def _from_state(state: State) -> _St:  #1024 (line in Coconut source)
    return _St(  #1025 (line in Coconut source)
        state.stateInput,  #1026 (line in Coconut source)
        state.stateOffset,  #1027 (line in Coconut source)
        _source(state.statePosState),  #1028 (line in Coconut source)
        list(state.stateParseErrors))  #1029 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_from_state)  #1024 (line in Coconut source)


_coconut_typevar_A_15 = _coconut.typing.TypeVar("_coconut_typevar_A_15", infer_variance=True)  #1033 (line in Coconut source)

def _query(func: _coconut.typing.Callable[[_St, int], _coconut_typevar_A_15]) -> Parsec[_coconut_typevar_A_15]:  #1033 (line in Coconut source)
    return _Prim(lambda st, idx: _Ok(func(st, idx), idx, st, _no_hints, False))  #1034 (line in Coconut source)


#: getParserState :: MonadParsec e s m => m (State s e)
if not TYPE_CHECKING: _coconut_lazy_annotate_def(_query)  #1033 (line in Coconut source)


getParserState: Parsec[State] = _query(_state)  #1038 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #1038 (line in Coconut source)

#: getInput :: MonadParsec e s m => m s
#: -- the rest of the input
getInput: Parsec[T.Any] = _query(lambda st, idx: st.inp[idx:])  #1042 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #1042 (line in Coconut source)

#: getOffset :: MonadParsec e s m => m Int
#: -- how many tokens have been parsed (much faster than getSourcePos)
getOffset: Parsec[int] = _query(lambda st, idx: idx + st.shift)  #1046 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #1046 (line in Coconut source)

_errors: Parsec[T.List[ParseError]] = _query(lambda st, _: st.errors)  #1048 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #1048 (line in Coconut source)


def _set_errors(errors: T.List[ParseError]) -> Parsec[Unit]:  #1051 (line in Coconut source)
    return _Prim(lambda st, idx: _Ok((), idx, st._replace(errors=errors), _no_hints, False))  #1052 (line in Coconut source)


#: getSourcePos :: MonadParsec e s m => m SourcePos
#: -- the current line and column (which takes time to find)
if not TYPE_CHECKING: _coconut_lazy_annotate_def(_set_errors)  #1051 (line in Coconut source)


getSourcePos: Parsec[SourcePos] = _Prim(lambda st, idx:  #1057 (line in Coconut source)
    ((lambda source: _Ok(source.pos, idx, st._replace(source=source), _no_hints, False)))(  #1058 (line in Coconut source)
    _move_to(idx + st.shift, st.source)))  #1057 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #1057 (line in Coconut source)


def updateParserState(func: _coconut.typing.Callable[[State], State]) -> Parsec[Unit]:  #1062 (line in Coconut source)
    """
    updateParserState :: MonadParsec e s m => (State s e -> State s e) -> m ()
    """  #1065 (line in Coconut source)
    return _Prim(lambda st, idx: _Ok((), 0, _from_state(func(_state(st, idx))), _no_hints, False))  #1066 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(updateParserState)  #1062 (line in Coconut source)


@_coconut_tco  #1069 (line in Coconut source)
def setParserState(state: State) -> Parsec[Unit]:  #1069 (line in Coconut source)
    """
    setParserState :: MonadParsec e s m => State s e -> m ()
    """  #1072 (line in Coconut source)
    return _coconut_tail_call_of(updateParserState)(const(state))  #1073 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(setParserState)  #1069 (line in Coconut source)


def setInput(inp: T.Any) -> Parsec[Unit]:  #1076 (line in Coconut source)
    """
    setInput :: MonadParsec e s m => s -> m ()
    -- goes on with inp in place of the rest of the input
    """  #1080 (line in Coconut source)
    return _Prim(  #1081 (line in Coconut source)
        lambda st, idx: _Ok(  #1082 (line in Coconut source)
            (), 0, st._replace(inp=inp, shift=idx + st.shift), _no_hints, False))  #1083 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(setInput)  #1076 (line in Coconut source)


def setOffset(offset: int) -> Parsec[Unit]:  #1088 (line in Coconut source)
    """
    setOffset :: MonadParsec e s m => Int -> m ()
    """  #1091 (line in Coconut source)
    return _Prim(lambda st, idx: _Ok((), idx, st._replace(shift=offset - idx), _no_hints, False))  #1092 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(setOffset)  #1088 (line in Coconut source)


if TYPE_CHECKING:  #1095 (line in Coconut source)
    _coconut_typevar_A_16 = _coconut.typing.TypeVar("_coconut_typevar_A_16", infer_variance=True)  #1095 (line in Coconut source)
    @_coconut.typing.overload  #1095 (line in Coconut source)
    @_coconut_tco  #1095 (line in Coconut source)
    def match_(p: Parsec[_coconut_typevar_A_16]) -> Parsec[(_coconut.typing.Tuple[T.Any, _coconut_typevar_A_16])]:  #1095 (line in Coconut source)
        """
    match :: MonadParsec e s m => m a -> m (Tokens s, a)
    -- p's result, along with the part of the input that it parsed
    """  #1095 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #1095 (line in Coconut source)
    @_coconut.typing.overload  #1095 (line in Coconut source)
    @_coconut_tco  #1095 (line in Coconut source)
    def match_(p: T.Any) -> T.Any:  #1095 (line in Coconut source)
        """
    match :: MonadParsec e s m => m a -> m (Tokens s, a)
    -- p's result, along with the part of the input that it parsed
    """  #1095 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #1095 (line in Coconut source)
    @_coconut_tco  #1095 (line in Coconut source)
    def match_(*_coconut_args: _coconut.typing.Any, **_coconut_kwargs: _coconut.typing.Any):  #1095 (line in Coconut source)
        """
    match :: MonadParsec e s m => m a -> m (Tokens s, a)
    -- p's result, along with the part of the input that it parsed
    """  #1095 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #1095 (line in Coconut source)
else:  #1095 (line in Coconut source)
    @_coconut_tco  #1095 (line in Coconut source)
    @_coconut_match_params('0 p')  #1095 (line in Coconut source)
    def match_(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #1095 (line in Coconut source)
        """
    match :: MonadParsec e s m => m a -> m (Tokens s, a)
    -- p's result, along with the part of the input that it parsed
    """  #1095 (line in Coconut source)

        _coconut_match_check_13 = False  # type: _coconut.bool  #1095 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #1095 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #1095 (line in Coconut source)
        if not _coconut_match_check_13:  #1102 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("p" in _coconut_match_kwargs)):  #1102 (line in Coconut source)
                _coconut_match_temp_121 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("p")  #1102 (line in Coconut source)
                _coconut_match_set_name_p = _coconut_match_temp_121  #1102 (line in Coconut source)
                if not _coconut_match_kwargs:  #1102 (line in Coconut source)
                    _coconut_match_check_13 = True  #1102 (line in Coconut source)
            if _coconut_match_check_13:  #1102 (line in Coconut source)
                p = _coconut_match_set_name_p  #1102 (line in Coconut source)

                if TYPE_CHECKING:  #1102 (line in Coconut source)
                    _coconut_lambda_0 = (lambda _coconut_lambda_arg_0: ([(((bind)(p, (lambda x: getOffset.__fmap__(lambda end: (inp[start:start + end - offset], x)))))) for  #1107 (line in Coconut source)
                        [inp, start, offset] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #1106 (line in Coconut source)
                else:  #1102 (line in Coconut source)
                    @_coconut_tco  #1102 (line in Coconut source)
                    @_coconut_match_params('1 _coconut_match_arg_0')  #1102 (line in Coconut source)
                    def _coconut_lambda_0(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #1102 (line in Coconut source)
                        if TYPE_CHECKING:  #1102 (line in Coconut source)
                            _coconut_match_set_name_inp = _coconut.unmatched  #1102 (line in Coconut source)
                            _coconut_match_set_name_start = _coconut.unmatched  #1102 (line in Coconut source)
                            _coconut_match_set_name_offset = _coconut.unmatched  #1102 (line in Coconut source)
                            inp = _coconut.unmatched  #1102 (line in Coconut source)
                            start = _coconut.unmatched  #1102 (line in Coconut source)
                            offset = _coconut.unmatched  #1102 (line in Coconut source)
                        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #1102 (line in Coconut source)

                        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #1102 (line in Coconut source)
                        if not (_coconut_match_args_len == 1):  #1102 (line in Coconut source)
                            raise _coconut_FunctionMatchError('def ((inp, start, offset))', _coconut_match_args, _coconut_match_kwargs)  #1102 (line in Coconut source)
                        _coconut_match_temp_122 = _coconut_match_args[0]  #1102 (line in Coconut source)
                        if not (((_coconut.isinstance(_coconut_match_temp_122, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_122, _coconut.list) or _coconut.isinstance(_coconut_match_temp_122, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_122, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_122) == 3)):  #1102 (line in Coconut source)
                            raise _coconut_FunctionMatchError('def ((inp, start, offset))', _coconut_match_args, _coconut_match_kwargs)  #1102 (line in Coconut source)
                        _coconut_match_set_name_inp = _coconut_match_temp_122[0]  #1102 (line in Coconut source)
                        _coconut_match_set_name_start = _coconut_match_temp_122[1]  #1102 (line in Coconut source)
                        _coconut_match_set_name_offset = _coconut_match_temp_122[2]  #1102 (line in Coconut source)
                        if _coconut_match_kwargs:  #1102 (line in Coconut source)
                            raise _coconut_FunctionMatchError('def ((inp, start, offset))', _coconut_match_args, _coconut_match_kwargs)  #1102 (line in Coconut source)
                        inp = _coconut_match_set_name_inp  #1102 (line in Coconut source)
                        start = _coconut_match_set_name_start  #1102 (line in Coconut source)
                        offset = _coconut_match_set_name_offset  #1102 (line in Coconut source)
                        if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_122, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_122, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_122, _coconut.str_like_types)):  #1102 (line in Coconut source)
                            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def ((inp, start, offset))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #1102 (line in Coconut source)
                        return _coconut_tail_call_of((bind))(p, (lambda x: getOffset.__fmap__(lambda end: (inp[start:start + end - offset], x))))  #1107 (line in Coconut source)

                return _coconut_tail_call_of(_query(  #1104 (line in Coconut source)
                    lambda st, idx: (st.inp, idx, idx + st.shift)  #1105 (line in Coconut source)
                    ).__bind__)(  #1106 (line in Coconut source)
                    ((lambda _coconut_lambda_arg_0: ([(((bind)(p, (lambda x: getOffset.__fmap__(lambda end: (inp[start:start + end - offset], x)))))) for  #1107 (line in Coconut source)
                    [inp, start, offset] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_0))  #1106 (line in Coconut source)


        # Control.Monad.Combinators, with the types that they have for Parsec (and any for a transformer over it):



        if _coconut_match_check_13 is False:  #1095 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def match_[A]', _coconut_match_args, _coconut_match_kwargs)  #1095 (line in Coconut source)




if TYPE_CHECKING:  #1114 (line in Coconut source)
    _coconut_typevar_A_17 = _coconut.typing.TypeVar("_coconut_typevar_A_17", infer_variance=True)  #1114 (line in Coconut source)
    @_coconut.typing.overload  #1114 (line in Coconut source)
    @_coconut_tco  #1114 (line in Coconut source)
    def many(p: Parsec[_coconut_typevar_A_17]) -> Parsec[T.List[_coconut_typevar_A_17]]:  #1114 (line in Coconut source)
        """
    many :: Parsec e s a -> Parsec e s [a]
    -- p zero or more times (p must consume input when it succeeds)
    """  #1114 (line in Coconut source)

        _coconut_where_q_0 = _parser(p)  #1122 (line in Coconut source)


        return _Many(_coconut_where_q_0) if (isinstance)(_coconut_where_q_0, Liftable) else _A.many(_coconut_where_q_0)  # type: ignore  #1121 (line in Coconut source)

    @_coconut.typing.overload  #1114 (line in Coconut source)
    @_coconut_tco  #1114 (line in Coconut source)
    def many(p: T.Any) -> T.Any:  #1114 (line in Coconut source)
        """
    many :: Parsec e s a -> Parsec e s [a]
    -- p zero or more times (p must consume input when it succeeds)
    """  #1114 (line in Coconut source)

        _coconut_where_q_0 = _parser(p)  #1122 (line in Coconut source)


        return _Many(_coconut_where_q_0) if (isinstance)(_coconut_where_q_0, Liftable) else _A.many(_coconut_where_q_0)  # type: ignore  #1121 (line in Coconut source)

    @_coconut_tco  #1114 (line in Coconut source)
    def many(*_coconut_args: _coconut.typing.Any, **_coconut_kwargs: _coconut.typing.Any):  #1114 (line in Coconut source)
        """
    many :: Parsec e s a -> Parsec e s [a]
    -- p zero or more times (p must consume input when it succeeds)
    """  #1114 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #1114 (line in Coconut source)
else:  #1114 (line in Coconut source)
    @_coconut_tco  #1114 (line in Coconut source)
    @_coconut_match_params('0 p')  #1114 (line in Coconut source)
    def many(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #1114 (line in Coconut source)
        """
    many :: Parsec e s a -> Parsec e s [a]
    -- p zero or more times (p must consume input when it succeeds)
    """  #1114 (line in Coconut source)

        _coconut_match_check_14 = False  # type: _coconut.bool  #1114 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #1114 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #1114 (line in Coconut source)
        if not _coconut_match_check_14:  # type: ignore  #1121 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("p" in _coconut_match_kwargs)):  # type: ignore  #1121 (line in Coconut source)
                _coconut_match_temp_123 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("p")  # type: ignore  #1121 (line in Coconut source)
                _coconut_match_set_name_p = _coconut_match_temp_123  # type: ignore  #1121 (line in Coconut source)
                if not _coconut_match_kwargs:  # type: ignore  #1121 (line in Coconut source)
                    _coconut_match_check_14 = True  # type: ignore  #1121 (line in Coconut source)
            if _coconut_match_check_14:  # type: ignore  #1121 (line in Coconut source)
                p = _coconut_match_set_name_p  # type: ignore  #1121 (line in Coconut source)

                _coconut_where_q_0 = _parser(p)  #1122 (line in Coconut source)


                if (isinstance)(_coconut_where_q_0, Liftable):  # type: ignore  #1121 (line in Coconut source)
                    return _Many(_coconut_where_q_0)  # type: ignore  #1121 (line in Coconut source)
                return _coconut_tail_call_of(_A.many)(_coconut_where_q_0)  # type: ignore  #1121 (line in Coconut source)


        if _coconut_match_check_14 is False:  #1114 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def many[A]', _coconut_match_args, _coconut_match_kwargs)  #1114 (line in Coconut source)




if TYPE_CHECKING:  #1125 (line in Coconut source)
    _coconut_typevar_A_18 = _coconut.typing.TypeVar("_coconut_typevar_A_18", infer_variance=True)  #1125 (line in Coconut source)
    @_coconut.typing.overload  #1125 (line in Coconut source)
    @_coconut_tco  #1125 (line in Coconut source)
    def some(p: Parsec[_coconut_typevar_A_18]) -> Parsec[T.List[_coconut_typevar_A_18]]:  #1125 (line in Coconut source)
        """
    some :: Parsec e s a -> Parsec e s [a]
    -- p one or more times
    """  #1125 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #1125 (line in Coconut source)
    @_coconut.typing.overload  #1125 (line in Coconut source)
    @_coconut_tco  #1125 (line in Coconut source)
    def some(p: T.Any) -> T.Any:  #1125 (line in Coconut source)
        """
    some :: Parsec e s a -> Parsec e s [a]
    -- p one or more times
    """  #1125 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #1125 (line in Coconut source)
    @_coconut_tco  #1125 (line in Coconut source)
    def some(*_coconut_args: _coconut.typing.Any, **_coconut_kwargs: _coconut.typing.Any):  #1125 (line in Coconut source)
        """
    some :: Parsec e s a -> Parsec e s [a]
    -- p one or more times
    """  #1125 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #1125 (line in Coconut source)
else:  #1125 (line in Coconut source)
    @_coconut_tco  #1125 (line in Coconut source)
    @_coconut_match_params('0 p')  #1125 (line in Coconut source)
    def some(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #1125 (line in Coconut source)
        """
    some :: Parsec e s a -> Parsec e s [a]
    -- p one or more times
    """  #1125 (line in Coconut source)

        _coconut_match_check_15 = False  # type: _coconut.bool  #1125 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #1125 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #1125 (line in Coconut source)
        if not _coconut_match_check_15:  #1132 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("p" in _coconut_match_kwargs)):  #1132 (line in Coconut source)
                _coconut_match_temp_124 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("p")  #1132 (line in Coconut source)
                _coconut_match_set_name_p = _coconut_match_temp_124  #1132 (line in Coconut source)
                if not _coconut_match_kwargs:  #1132 (line in Coconut source)
                    _coconut_match_check_15 = True  #1132 (line in Coconut source)
            if _coconut_match_check_15:  #1132 (line in Coconut source)
                p = _coconut_match_set_name_p  #1132 (line in Coconut source)

                _coconut_where_q_1 = _parser(p)  #1137 (line in Coconut source)


                if (isinstance)(_coconut_where_q_1, Liftable):  #1134 (line in Coconut source)
                    return _Bind(_coconut_where_q_1, lambda x: many(_coconut_where_q_1).__fmap__(lambda xs: [x,] + xs), (_coconut_where_q_1,))  #1133 (line in Coconut source)
                return _coconut_tail_call_of(_A.some)(_coconut_where_q_1)  #1135 (line in Coconut source)


        if _coconut_match_check_15 is False:  #1125 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def some[A]', _coconut_match_args, _coconut_match_kwargs)  #1125 (line in Coconut source)




if TYPE_CHECKING:  #1140 (line in Coconut source)
    _coconut_typevar_A_19 = _coconut.typing.TypeVar("_coconut_typevar_A_19", infer_variance=True)  #1140 (line in Coconut source)
    @_coconut.typing.overload  #1140 (line in Coconut source)
    @_coconut_tco  #1140 (line in Coconut source)
    def optional(p: Parsec[_coconut_typevar_A_19]) -> Parsec[Maybe[_coconut_typevar_A_19]]:  #1140 (line in Coconut source)
        """
    optional :: Parsec e s a -> Parsec e s (Maybe a)
    """  #1140 (line in Coconut source)

        return _made_of((p,), _C.optional(_parser(p)))  #1146 (line in Coconut source)


    @_coconut.typing.overload  #1140 (line in Coconut source)
    @_coconut_tco  #1140 (line in Coconut source)
    def optional(p: T.Any) -> T.Any:  #1140 (line in Coconut source)
        """
    optional :: Parsec e s a -> Parsec e s (Maybe a)
    """  #1140 (line in Coconut source)

        return _made_of((p,), _C.optional(_parser(p)))  #1146 (line in Coconut source)


    @_coconut_tco  #1140 (line in Coconut source)
    def optional(*_coconut_args: _coconut.typing.Any, **_coconut_kwargs: _coconut.typing.Any):  #1140 (line in Coconut source)
        """
    optional :: Parsec e s a -> Parsec e s (Maybe a)
    """  #1140 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #1140 (line in Coconut source)
else:  #1140 (line in Coconut source)
    @_coconut_tco  #1140 (line in Coconut source)
    @_coconut_match_params('0 p')  #1140 (line in Coconut source)
    def optional(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #1140 (line in Coconut source)
        """
    optional :: Parsec e s a -> Parsec e s (Maybe a)
    """  #1140 (line in Coconut source)

        _coconut_match_check_16 = False  # type: _coconut.bool  #1140 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #1140 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #1140 (line in Coconut source)
        if not _coconut_match_check_16:  #1146 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("p" in _coconut_match_kwargs)):  #1146 (line in Coconut source)
                _coconut_match_temp_125 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("p")  #1146 (line in Coconut source)
                _coconut_match_set_name_p = _coconut_match_temp_125  #1146 (line in Coconut source)
                if not _coconut_match_kwargs:  #1146 (line in Coconut source)
                    _coconut_match_check_16 = True  #1146 (line in Coconut source)
            if _coconut_match_check_16:  #1146 (line in Coconut source)
                p = _coconut_match_set_name_p  #1146 (line in Coconut source)

                return _coconut_tail_call_of(_made_of)((p,), _C.optional(_parser(p)))  #1146 (line in Coconut source)



        if _coconut_match_check_16 is False:  #1140 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def \\optional[A]', _coconut_match_args, _coconut_match_kwargs)  #1140 (line in Coconut source)




if TYPE_CHECKING:  #1149 (line in Coconut source)
    _coconut_typevar_A_20 = _coconut.typing.TypeVar("_coconut_typevar_A_20", infer_variance=True)  #1149 (line in Coconut source)
    _coconut_typevar_B_4 = _coconut.typing.TypeVar("_coconut_typevar_B_4", infer_variance=True)  #1149 (line in Coconut source)
    @_coconut.typing.overload  #1149 (line in Coconut source)
    @_coconut_tco  #1149 (line in Coconut source)
    def option(x: _coconut_typevar_A_20, p: Parsec[_coconut_typevar_B_4]) -> Parsec[_coconut.Union[_coconut_typevar_A_20, _coconut_typevar_B_4]]:  #1149 (line in Coconut source)
        """
    option :: a -> Parsec e s a -> Parsec e s a
    -- p, or x if it fails without consuming input
    """  #1149 (line in Coconut source)

        return _C.option(x, _parser(p))  #1156 (line in Coconut source)


    @_coconut.typing.overload  #1149 (line in Coconut source)
    @_coconut_tco  #1149 (line in Coconut source)
    def option(x: _coconut_typevar_A_20, p: T.Any) -> T.Any:  #1149 (line in Coconut source)
        """
    option :: a -> Parsec e s a -> Parsec e s a
    -- p, or x if it fails without consuming input
    """  #1149 (line in Coconut source)

        return _C.option(x, _parser(p))  #1156 (line in Coconut source)


    @_coconut_tco  #1149 (line in Coconut source)
    def option(*_coconut_args: _coconut.typing.Any, **_coconut_kwargs: _coconut.typing.Any):  #1149 (line in Coconut source)
        """
    option :: a -> Parsec e s a -> Parsec e s a
    -- p, or x if it fails without consuming input
    """  #1149 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #1149 (line in Coconut source)
else:  #1149 (line in Coconut source)
    @_coconut_tco  #1149 (line in Coconut source)
    @_coconut_match_params('0 x, p')  #1149 (line in Coconut source)
    def option(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #1149 (line in Coconut source)
        """
    option :: a -> Parsec e s a -> Parsec e s a
    -- p, or x if it fails without consuming input
    """  #1149 (line in Coconut source)

        _coconut_match_check_17 = False  # type: _coconut.bool  #1149 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #1149 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #1149 (line in Coconut source)
        if not _coconut_match_check_17:  #1156 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("p" in _coconut_match_kwargs)):  #1156 (line in Coconut source)
                _coconut_match_temp_126 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #1156 (line in Coconut source)
                _coconut_match_temp_127 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("p")  #1156 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_126  #1156 (line in Coconut source)
                _coconut_match_set_name_p = _coconut_match_temp_127  #1156 (line in Coconut source)
                if not _coconut_match_kwargs:  #1156 (line in Coconut source)
                    _coconut_match_check_17 = True  #1156 (line in Coconut source)
            if _coconut_match_check_17:  #1156 (line in Coconut source)
                x = _coconut_match_set_name_x  #1156 (line in Coconut source)
                p = _coconut_match_set_name_p  #1156 (line in Coconut source)

                return _coconut_tail_call_of(_C.option)(x, _parser(p))  #1156 (line in Coconut source)



        if _coconut_match_check_17 is False:  #1149 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def option[A, B]', _coconut_match_args, _coconut_match_kwargs)  #1149 (line in Coconut source)




if TYPE_CHECKING:  #1159 (line in Coconut source)
    _coconut_typevar_A_21 = _coconut.typing.TypeVar("_coconut_typevar_A_21", infer_variance=True)  #1159 (line in Coconut source)
    @_coconut.typing.overload  #1159 (line in Coconut source)
    @_coconut_tco  #1159 (line in Coconut source)
    def choice(ps: _coconut.typing.Iterable[Parsec[_coconut_typevar_A_21]]) -> Parsec[_coconut_typevar_A_21]:  #1159 (line in Coconut source)
        """
    choice :: Foldable f => f (Parsec e s a) -> Parsec e s a
    """  #1159 (line in Coconut source)

        return _parser(_C.choice(ps))  #1165 (line in Coconut source)


    @_coconut.typing.overload  #1159 (line in Coconut source)
    @_coconut_tco  #1159 (line in Coconut source)
    def choice(ps: T.Any) -> T.Any:  #1159 (line in Coconut source)
        """
    choice :: Foldable f => f (Parsec e s a) -> Parsec e s a
    """  #1159 (line in Coconut source)

        return _parser(_C.choice(ps))  #1165 (line in Coconut source)


    @_coconut_tco  #1159 (line in Coconut source)
    def choice(*_coconut_args: _coconut.typing.Any, **_coconut_kwargs: _coconut.typing.Any):  #1159 (line in Coconut source)
        """
    choice :: Foldable f => f (Parsec e s a) -> Parsec e s a
    """  #1159 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #1159 (line in Coconut source)
else:  #1159 (line in Coconut source)
    @_coconut_tco  #1159 (line in Coconut source)
    @_coconut_match_params('0 ps')  #1159 (line in Coconut source)
    def choice(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #1159 (line in Coconut source)
        """
    choice :: Foldable f => f (Parsec e s a) -> Parsec e s a
    """  #1159 (line in Coconut source)

        _coconut_match_check_18 = False  # type: _coconut.bool  #1159 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #1159 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #1159 (line in Coconut source)
        if not _coconut_match_check_18:  #1165 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("ps" in _coconut_match_kwargs)):  #1165 (line in Coconut source)
                _coconut_match_temp_128 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("ps")  #1165 (line in Coconut source)
                _coconut_match_set_name_ps = _coconut_match_temp_128  #1165 (line in Coconut source)
                if not _coconut_match_kwargs:  #1165 (line in Coconut source)
                    _coconut_match_check_18 = True  #1165 (line in Coconut source)
            if _coconut_match_check_18:  #1165 (line in Coconut source)
                ps = _coconut_match_set_name_ps  #1165 (line in Coconut source)

                return _coconut_tail_call_of(_parser)(_C.choice(ps))  #1165 (line in Coconut source)



        if _coconut_match_check_18 is False:  #1159 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def choice[A]', _coconut_match_args, _coconut_match_kwargs)  #1159 (line in Coconut source)




if TYPE_CHECKING:  #1168 (line in Coconut source)
    _coconut_typevar_A_22 = _coconut.typing.TypeVar("_coconut_typevar_A_22", infer_variance=True)  #1168 (line in Coconut source)
    @_coconut.typing.overload  #1168 (line in Coconut source)
    @_coconut_tco  #1168 (line in Coconut source)
    def between(open: Parsec[T.Any], close: Parsec[T.Any], p: Parsec[_coconut_typevar_A_22]) -> Parsec[_coconut_typevar_A_22]:  #1168 (line in Coconut source)
        """
    between :: Parsec e s open -> Parsec e s close -> Parsec e s a -> Parsec e s a
    """  #1168 (line in Coconut source)

        return _C.between(_parser(open), _parser(close), _parser(p))  #1174 (line in Coconut source)


    @_coconut.typing.overload  #1168 (line in Coconut source)
    @_coconut_tco  #1168 (line in Coconut source)
    def between(open: T.Any, close: T.Any, p: T.Any) -> T.Any:  #1168 (line in Coconut source)
        """
    between :: Parsec e s open -> Parsec e s close -> Parsec e s a -> Parsec e s a
    """  #1168 (line in Coconut source)

        return _C.between(_parser(open), _parser(close), _parser(p))  #1174 (line in Coconut source)


    @_coconut_tco  #1168 (line in Coconut source)
    def between(*_coconut_args: _coconut.typing.Any, **_coconut_kwargs: _coconut.typing.Any):  #1168 (line in Coconut source)
        """
    between :: Parsec e s open -> Parsec e s close -> Parsec e s a -> Parsec e s a
    """  #1168 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #1168 (line in Coconut source)
else:  #1168 (line in Coconut source)
    @_coconut_tco  #1168 (line in Coconut source)
    @_coconut_match_params('0 open, close, p')  #1168 (line in Coconut source)
    def between(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #1168 (line in Coconut source)
        """
    between :: Parsec e s open -> Parsec e s close -> Parsec e s a -> Parsec e s a
    """  #1168 (line in Coconut source)

        _coconut_match_check_19 = False  # type: _coconut.bool  #1168 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #1168 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #1168 (line in Coconut source)
        if not _coconut_match_check_19:  #1174 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("open" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("close" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("p" in _coconut_match_kwargs)):  #1174 (line in Coconut source)
                _coconut_match_temp_129 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("open")  #1174 (line in Coconut source)
                _coconut_match_temp_130 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("close")  #1174 (line in Coconut source)
                _coconut_match_temp_131 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("p")  #1174 (line in Coconut source)
                _coconut_match_set_name_open = _coconut_match_temp_129  #1174 (line in Coconut source)
                _coconut_match_set_name_close = _coconut_match_temp_130  #1174 (line in Coconut source)
                _coconut_match_set_name_p = _coconut_match_temp_131  #1174 (line in Coconut source)
                if not _coconut_match_kwargs:  #1174 (line in Coconut source)
                    _coconut_match_check_19 = True  #1174 (line in Coconut source)
            if _coconut_match_check_19:  #1174 (line in Coconut source)
                open = _coconut_match_set_name_open  #1174 (line in Coconut source)
                close = _coconut_match_set_name_close  #1174 (line in Coconut source)
                p = _coconut_match_set_name_p  #1174 (line in Coconut source)

                return _coconut_tail_call_of(_C.between)(_parser(open), _parser(close), _parser(p))  #1174 (line in Coconut source)



        if _coconut_match_check_19 is False:  #1168 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def between[A]', _coconut_match_args, _coconut_match_kwargs)  #1168 (line in Coconut source)




if TYPE_CHECKING:  #1177 (line in Coconut source)
    _coconut_typevar_A_23 = _coconut.typing.TypeVar("_coconut_typevar_A_23", infer_variance=True)  #1177 (line in Coconut source)
    _coconut_typevar_B_5 = _coconut.typing.TypeVar("_coconut_typevar_B_5", infer_variance=True)  #1177 (line in Coconut source)
    @_coconut.typing.overload  #1177 (line in Coconut source)
    @_coconut_tco  #1177 (line in Coconut source)
    def eitherP(p: Parsec[_coconut_typevar_A_23], q: Parsec[_coconut_typevar_B_5]) -> Parsec[Either[_coconut_typevar_A_23, _coconut_typevar_B_5]]:  #1177 (line in Coconut source)
        """
    eitherP :: Parsec e s a -> Parsec e s b -> Parsec e s (Either a b)
    """  #1177 (line in Coconut source)

        return _made_of((p, q), _C.eitherP(_parser(p), _parser(q)))  #1183 (line in Coconut source)


    @_coconut.typing.overload  #1177 (line in Coconut source)
    @_coconut_tco  #1177 (line in Coconut source)
    def eitherP(p: T.Any, q: T.Any) -> T.Any:  #1177 (line in Coconut source)
        """
    eitherP :: Parsec e s a -> Parsec e s b -> Parsec e s (Either a b)
    """  #1177 (line in Coconut source)

        return _made_of((p, q), _C.eitherP(_parser(p), _parser(q)))  #1183 (line in Coconut source)


    @_coconut_tco  #1177 (line in Coconut source)
    def eitherP(*_coconut_args: _coconut.typing.Any, **_coconut_kwargs: _coconut.typing.Any):  #1177 (line in Coconut source)
        """
    eitherP :: Parsec e s a -> Parsec e s b -> Parsec e s (Either a b)
    """  #1177 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #1177 (line in Coconut source)
else:  #1177 (line in Coconut source)
    @_coconut_tco  #1177 (line in Coconut source)
    @_coconut_match_params('0 p, q')  #1177 (line in Coconut source)
    def eitherP(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #1177 (line in Coconut source)
        """
    eitherP :: Parsec e s a -> Parsec e s b -> Parsec e s (Either a b)
    """  #1177 (line in Coconut source)

        _coconut_match_check_20 = False  # type: _coconut.bool  #1177 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #1177 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #1177 (line in Coconut source)
        if not _coconut_match_check_20:  #1183 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("p" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("q" in _coconut_match_kwargs)):  #1183 (line in Coconut source)
                _coconut_match_temp_132 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("p")  #1183 (line in Coconut source)
                _coconut_match_temp_133 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("q")  #1183 (line in Coconut source)
                _coconut_match_set_name_p = _coconut_match_temp_132  #1183 (line in Coconut source)
                _coconut_match_set_name_q = _coconut_match_temp_133  #1183 (line in Coconut source)
                if not _coconut_match_kwargs:  #1183 (line in Coconut source)
                    _coconut_match_check_20 = True  #1183 (line in Coconut source)
            if _coconut_match_check_20:  #1183 (line in Coconut source)
                p = _coconut_match_set_name_p  #1183 (line in Coconut source)
                q = _coconut_match_set_name_q  #1183 (line in Coconut source)

                return _coconut_tail_call_of(_made_of)((p, q), _C.eitherP(_parser(p), _parser(q)))  #1183 (line in Coconut source)



        if _coconut_match_check_20 is False:  #1177 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def eitherP[A, B]', _coconut_match_args, _coconut_match_kwargs)  #1177 (line in Coconut source)




if TYPE_CHECKING:  #1186 (line in Coconut source)
    _coconut_typevar_A_24 = _coconut.typing.TypeVar("_coconut_typevar_A_24", infer_variance=True)  #1186 (line in Coconut source)
    @_coconut.typing.overload  #1186 (line in Coconut source)
    @_coconut_tco  #1186 (line in Coconut source)
    def count(n: int, p: Parsec[_coconut_typevar_A_24]) -> Parsec[T.List[_coconut_typevar_A_24]]:  #1186 (line in Coconut source)
        """
    count :: Int -> Parsec e s a -> Parsec e s [a]
    -- p exactly n times
    """  #1186 (line in Coconut source)

        return _made_of((p,), _C.count(n, _parser(p)))  #1193 (line in Coconut source)


    @_coconut.typing.overload  #1186 (line in Coconut source)
    @_coconut_tco  #1186 (line in Coconut source)
    def count(n: int, p: T.Any) -> T.Any:  #1186 (line in Coconut source)
        """
    count :: Int -> Parsec e s a -> Parsec e s [a]
    -- p exactly n times
    """  #1186 (line in Coconut source)

        return _made_of((p,), _C.count(n, _parser(p)))  #1193 (line in Coconut source)


    @_coconut_tco  #1186 (line in Coconut source)
    def count(*_coconut_args: _coconut.typing.Any, **_coconut_kwargs: _coconut.typing.Any):  #1186 (line in Coconut source)
        """
    count :: Int -> Parsec e s a -> Parsec e s [a]
    -- p exactly n times
    """  #1186 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #1186 (line in Coconut source)
else:  #1186 (line in Coconut source)
    @_coconut_tco  #1186 (line in Coconut source)
    @_coconut_match_params('0 n, p')  #1186 (line in Coconut source)
    def count(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #1186 (line in Coconut source)
        """
    count :: Int -> Parsec e s a -> Parsec e s [a]
    -- p exactly n times
    """  #1186 (line in Coconut source)

        _coconut_match_check_21 = False  # type: _coconut.bool  #1186 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #1186 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #1186 (line in Coconut source)
        if not _coconut_match_check_21:  #1193 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("n" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("p" in _coconut_match_kwargs)):  #1193 (line in Coconut source)
                _coconut_match_temp_134 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("n")  #1193 (line in Coconut source)
                _coconut_match_temp_135 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("p")  #1193 (line in Coconut source)
                _coconut_match_set_name_n = _coconut_match_temp_134  #1193 (line in Coconut source)
                _coconut_match_set_name_p = _coconut_match_temp_135  #1193 (line in Coconut source)
                if not _coconut_match_kwargs:  #1193 (line in Coconut source)
                    _coconut_match_check_21 = True  #1193 (line in Coconut source)
            if _coconut_match_check_21:  #1193 (line in Coconut source)
                n = _coconut_match_set_name_n  #1193 (line in Coconut source)
                p = _coconut_match_set_name_p  #1193 (line in Coconut source)

                return _coconut_tail_call_of(_made_of)((p,), _C.count(n, _parser(p)))  #1193 (line in Coconut source)



        if _coconut_match_check_21 is False:  #1186 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def \\count[A]', _coconut_match_args, _coconut_match_kwargs)  #1186 (line in Coconut source)




if TYPE_CHECKING:  #1196 (line in Coconut source)
    _coconut_typevar_A_25 = _coconut.typing.TypeVar("_coconut_typevar_A_25", infer_variance=True)  #1196 (line in Coconut source)
    @_coconut.typing.overload  #1196 (line in Coconut source)
    @_coconut_tco  #1196 (line in Coconut source)
    def count_(least: int, most: int, p: Parsec[_coconut_typevar_A_25]) -> Parsec[T.List[_coconut_typevar_A_25]]:  #1196 (line in Coconut source)
        """
    count' :: Int -> Int -> Parsec e s a -> Parsec e s [a]
    -- p from least to most times
    """  #1196 (line in Coconut source)

        return _made_of((p,), _C.count_(least, most, _parser(p)))  #1203 (line in Coconut source)


    @_coconut.typing.overload  #1196 (line in Coconut source)
    @_coconut_tco  #1196 (line in Coconut source)
    def count_(least: int, most: int, p: T.Any) -> T.Any:  #1196 (line in Coconut source)
        """
    count' :: Int -> Int -> Parsec e s a -> Parsec e s [a]
    -- p from least to most times
    """  #1196 (line in Coconut source)

        return _made_of((p,), _C.count_(least, most, _parser(p)))  #1203 (line in Coconut source)


    @_coconut_tco  #1196 (line in Coconut source)
    def count_(*_coconut_args: _coconut.typing.Any, **_coconut_kwargs: _coconut.typing.Any):  #1196 (line in Coconut source)
        """
    count' :: Int -> Int -> Parsec e s a -> Parsec e s [a]
    -- p from least to most times
    """  #1196 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #1196 (line in Coconut source)
else:  #1196 (line in Coconut source)
    @_coconut_tco  #1196 (line in Coconut source)
    @_coconut_match_params('0 least, most, p')  #1196 (line in Coconut source)
    def count_(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #1196 (line in Coconut source)
        """
    count' :: Int -> Int -> Parsec e s a -> Parsec e s [a]
    -- p from least to most times
    """  #1196 (line in Coconut source)

        _coconut_match_check_22 = False  # type: _coconut.bool  #1196 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #1196 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #1196 (line in Coconut source)
        if not _coconut_match_check_22:  #1203 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("least" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("most" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("p" in _coconut_match_kwargs)):  #1203 (line in Coconut source)
                _coconut_match_temp_136 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("least")  #1203 (line in Coconut source)
                _coconut_match_temp_137 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("most")  #1203 (line in Coconut source)
                _coconut_match_temp_138 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("p")  #1203 (line in Coconut source)
                _coconut_match_set_name_least = _coconut_match_temp_136  #1203 (line in Coconut source)
                _coconut_match_set_name_most = _coconut_match_temp_137  #1203 (line in Coconut source)
                _coconut_match_set_name_p = _coconut_match_temp_138  #1203 (line in Coconut source)
                if not _coconut_match_kwargs:  #1203 (line in Coconut source)
                    _coconut_match_check_22 = True  #1203 (line in Coconut source)
            if _coconut_match_check_22:  #1203 (line in Coconut source)
                least = _coconut_match_set_name_least  #1203 (line in Coconut source)
                most = _coconut_match_set_name_most  #1203 (line in Coconut source)
                p = _coconut_match_set_name_p  #1203 (line in Coconut source)

                return _coconut_tail_call_of(_made_of)((p,), _C.count_(least, most, _parser(p)))  #1203 (line in Coconut source)



        if _coconut_match_check_22 is False:  #1196 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def count_[A]', _coconut_match_args, _coconut_match_kwargs)  #1196 (line in Coconut source)




if TYPE_CHECKING:  #1206 (line in Coconut source)
    _coconut_typevar_A_26 = _coconut.typing.TypeVar("_coconut_typevar_A_26", infer_variance=True)  #1206 (line in Coconut source)
    @_coconut.typing.overload  #1206 (line in Coconut source)
    @_coconut_tco  #1206 (line in Coconut source)
    def sepBy(p: Parsec[_coconut_typevar_A_26], sep: Parsec[T.Any]) -> Parsec[T.List[_coconut_typevar_A_26]]:  #1206 (line in Coconut source)
        """
    sepBy :: Parsec e s a -> Parsec e s sep -> Parsec e s [a]
    """  #1206 (line in Coconut source)

        return _made_of((p, sep), _C.sepBy(_parser(p), _parser(sep)))  #1212 (line in Coconut source)


    @_coconut.typing.overload  #1206 (line in Coconut source)
    @_coconut_tco  #1206 (line in Coconut source)
    def sepBy(p: T.Any, sep: T.Any) -> T.Any:  #1206 (line in Coconut source)
        """
    sepBy :: Parsec e s a -> Parsec e s sep -> Parsec e s [a]
    """  #1206 (line in Coconut source)

        return _made_of((p, sep), _C.sepBy(_parser(p), _parser(sep)))  #1212 (line in Coconut source)


    @_coconut_tco  #1206 (line in Coconut source)
    def sepBy(*_coconut_args: _coconut.typing.Any, **_coconut_kwargs: _coconut.typing.Any):  #1206 (line in Coconut source)
        """
    sepBy :: Parsec e s a -> Parsec e s sep -> Parsec e s [a]
    """  #1206 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #1206 (line in Coconut source)
else:  #1206 (line in Coconut source)
    @_coconut_tco  #1206 (line in Coconut source)
    @_coconut_match_params('0 p, sep')  #1206 (line in Coconut source)
    def sepBy(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #1206 (line in Coconut source)
        """
    sepBy :: Parsec e s a -> Parsec e s sep -> Parsec e s [a]
    """  #1206 (line in Coconut source)

        _coconut_match_check_23 = False  # type: _coconut.bool  #1206 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #1206 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #1206 (line in Coconut source)
        if not _coconut_match_check_23:  #1212 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("p" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("sep" in _coconut_match_kwargs)):  #1212 (line in Coconut source)
                _coconut_match_temp_139 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("p")  #1212 (line in Coconut source)
                _coconut_match_temp_140 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("sep")  #1212 (line in Coconut source)
                _coconut_match_set_name_p = _coconut_match_temp_139  #1212 (line in Coconut source)
                _coconut_match_set_name_sep = _coconut_match_temp_140  #1212 (line in Coconut source)
                if not _coconut_match_kwargs:  #1212 (line in Coconut source)
                    _coconut_match_check_23 = True  #1212 (line in Coconut source)
            if _coconut_match_check_23:  #1212 (line in Coconut source)
                p = _coconut_match_set_name_p  #1212 (line in Coconut source)
                sep = _coconut_match_set_name_sep  #1212 (line in Coconut source)

                return _coconut_tail_call_of(_made_of)((p, sep), _C.sepBy(_parser(p), _parser(sep)))  #1212 (line in Coconut source)



        if _coconut_match_check_23 is False:  #1206 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def sepBy[A]', _coconut_match_args, _coconut_match_kwargs)  #1206 (line in Coconut source)




if TYPE_CHECKING:  #1215 (line in Coconut source)
    _coconut_typevar_A_27 = _coconut.typing.TypeVar("_coconut_typevar_A_27", infer_variance=True)  #1215 (line in Coconut source)
    @_coconut.typing.overload  #1215 (line in Coconut source)
    @_coconut_tco  #1215 (line in Coconut source)
    def sepBy1(p: Parsec[_coconut_typevar_A_27], sep: Parsec[T.Any]) -> Parsec[T.List[_coconut_typevar_A_27]]:  #1215 (line in Coconut source)
        """
    sepBy1 :: Parsec e s a -> Parsec e s sep -> Parsec e s [a]
    """  #1215 (line in Coconut source)

        return _made_of((p, sep), _C.sepBy1(_parser(p), _parser(sep)))  #1221 (line in Coconut source)


    @_coconut.typing.overload  #1215 (line in Coconut source)
    @_coconut_tco  #1215 (line in Coconut source)
    def sepBy1(p: T.Any, sep: T.Any) -> T.Any:  #1215 (line in Coconut source)
        """
    sepBy1 :: Parsec e s a -> Parsec e s sep -> Parsec e s [a]
    """  #1215 (line in Coconut source)

        return _made_of((p, sep), _C.sepBy1(_parser(p), _parser(sep)))  #1221 (line in Coconut source)


    @_coconut_tco  #1215 (line in Coconut source)
    def sepBy1(*_coconut_args: _coconut.typing.Any, **_coconut_kwargs: _coconut.typing.Any):  #1215 (line in Coconut source)
        """
    sepBy1 :: Parsec e s a -> Parsec e s sep -> Parsec e s [a]
    """  #1215 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #1215 (line in Coconut source)
else:  #1215 (line in Coconut source)
    @_coconut_tco  #1215 (line in Coconut source)
    @_coconut_match_params('0 p, sep')  #1215 (line in Coconut source)
    def sepBy1(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #1215 (line in Coconut source)
        """
    sepBy1 :: Parsec e s a -> Parsec e s sep -> Parsec e s [a]
    """  #1215 (line in Coconut source)

        _coconut_match_check_24 = False  # type: _coconut.bool  #1215 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #1215 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #1215 (line in Coconut source)
        if not _coconut_match_check_24:  #1221 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("p" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("sep" in _coconut_match_kwargs)):  #1221 (line in Coconut source)
                _coconut_match_temp_141 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("p")  #1221 (line in Coconut source)
                _coconut_match_temp_142 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("sep")  #1221 (line in Coconut source)
                _coconut_match_set_name_p = _coconut_match_temp_141  #1221 (line in Coconut source)
                _coconut_match_set_name_sep = _coconut_match_temp_142  #1221 (line in Coconut source)
                if not _coconut_match_kwargs:  #1221 (line in Coconut source)
                    _coconut_match_check_24 = True  #1221 (line in Coconut source)
            if _coconut_match_check_24:  #1221 (line in Coconut source)
                p = _coconut_match_set_name_p  #1221 (line in Coconut source)
                sep = _coconut_match_set_name_sep  #1221 (line in Coconut source)

                return _coconut_tail_call_of(_made_of)((p, sep), _C.sepBy1(_parser(p), _parser(sep)))  #1221 (line in Coconut source)



        if _coconut_match_check_24 is False:  #1215 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def sepBy1[A]', _coconut_match_args, _coconut_match_kwargs)  #1215 (line in Coconut source)




if TYPE_CHECKING:  #1224 (line in Coconut source)
    _coconut_typevar_A_28 = _coconut.typing.TypeVar("_coconut_typevar_A_28", infer_variance=True)  #1224 (line in Coconut source)
    @_coconut.typing.overload  #1224 (line in Coconut source)
    @_coconut_tco  #1224 (line in Coconut source)
    def endBy(p: Parsec[_coconut_typevar_A_28], sep: Parsec[T.Any]) -> Parsec[T.List[_coconut_typevar_A_28]]:  #1224 (line in Coconut source)
        """
    endBy :: Parsec e s a -> Parsec e s sep -> Parsec e s [a]
    """  #1224 (line in Coconut source)

        return _made_of((p, sep), _C.endBy(_parser(p), _parser(sep)))  #1230 (line in Coconut source)


    @_coconut.typing.overload  #1224 (line in Coconut source)
    @_coconut_tco  #1224 (line in Coconut source)
    def endBy(p: T.Any, sep: T.Any) -> T.Any:  #1224 (line in Coconut source)
        """
    endBy :: Parsec e s a -> Parsec e s sep -> Parsec e s [a]
    """  #1224 (line in Coconut source)

        return _made_of((p, sep), _C.endBy(_parser(p), _parser(sep)))  #1230 (line in Coconut source)


    @_coconut_tco  #1224 (line in Coconut source)
    def endBy(*_coconut_args: _coconut.typing.Any, **_coconut_kwargs: _coconut.typing.Any):  #1224 (line in Coconut source)
        """
    endBy :: Parsec e s a -> Parsec e s sep -> Parsec e s [a]
    """  #1224 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #1224 (line in Coconut source)
else:  #1224 (line in Coconut source)
    @_coconut_tco  #1224 (line in Coconut source)
    @_coconut_match_params('0 p, sep')  #1224 (line in Coconut source)
    def endBy(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #1224 (line in Coconut source)
        """
    endBy :: Parsec e s a -> Parsec e s sep -> Parsec e s [a]
    """  #1224 (line in Coconut source)

        _coconut_match_check_25 = False  # type: _coconut.bool  #1224 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #1224 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #1224 (line in Coconut source)
        if not _coconut_match_check_25:  #1230 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("p" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("sep" in _coconut_match_kwargs)):  #1230 (line in Coconut source)
                _coconut_match_temp_143 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("p")  #1230 (line in Coconut source)
                _coconut_match_temp_144 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("sep")  #1230 (line in Coconut source)
                _coconut_match_set_name_p = _coconut_match_temp_143  #1230 (line in Coconut source)
                _coconut_match_set_name_sep = _coconut_match_temp_144  #1230 (line in Coconut source)
                if not _coconut_match_kwargs:  #1230 (line in Coconut source)
                    _coconut_match_check_25 = True  #1230 (line in Coconut source)
            if _coconut_match_check_25:  #1230 (line in Coconut source)
                p = _coconut_match_set_name_p  #1230 (line in Coconut source)
                sep = _coconut_match_set_name_sep  #1230 (line in Coconut source)

                return _coconut_tail_call_of(_made_of)((p, sep), _C.endBy(_parser(p), _parser(sep)))  #1230 (line in Coconut source)



        if _coconut_match_check_25 is False:  #1224 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def endBy[A]', _coconut_match_args, _coconut_match_kwargs)  #1224 (line in Coconut source)




if TYPE_CHECKING:  #1233 (line in Coconut source)
    _coconut_typevar_A_29 = _coconut.typing.TypeVar("_coconut_typevar_A_29", infer_variance=True)  #1233 (line in Coconut source)
    @_coconut.typing.overload  #1233 (line in Coconut source)
    @_coconut_tco  #1233 (line in Coconut source)
    def endBy1(p: Parsec[_coconut_typevar_A_29], sep: Parsec[T.Any]) -> Parsec[T.List[_coconut_typevar_A_29]]:  #1233 (line in Coconut source)
        """
    endBy1 :: Parsec e s a -> Parsec e s sep -> Parsec e s [a]
    """  #1233 (line in Coconut source)

        return _made_of((p, sep), _C.endBy1(_parser(p), _parser(sep)))  #1239 (line in Coconut source)


    @_coconut.typing.overload  #1233 (line in Coconut source)
    @_coconut_tco  #1233 (line in Coconut source)
    def endBy1(p: T.Any, sep: T.Any) -> T.Any:  #1233 (line in Coconut source)
        """
    endBy1 :: Parsec e s a -> Parsec e s sep -> Parsec e s [a]
    """  #1233 (line in Coconut source)

        return _made_of((p, sep), _C.endBy1(_parser(p), _parser(sep)))  #1239 (line in Coconut source)


    @_coconut_tco  #1233 (line in Coconut source)
    def endBy1(*_coconut_args: _coconut.typing.Any, **_coconut_kwargs: _coconut.typing.Any):  #1233 (line in Coconut source)
        """
    endBy1 :: Parsec e s a -> Parsec e s sep -> Parsec e s [a]
    """  #1233 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #1233 (line in Coconut source)
else:  #1233 (line in Coconut source)
    @_coconut_tco  #1233 (line in Coconut source)
    @_coconut_match_params('0 p, sep')  #1233 (line in Coconut source)
    def endBy1(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #1233 (line in Coconut source)
        """
    endBy1 :: Parsec e s a -> Parsec e s sep -> Parsec e s [a]
    """  #1233 (line in Coconut source)

        _coconut_match_check_26 = False  # type: _coconut.bool  #1233 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #1233 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #1233 (line in Coconut source)
        if not _coconut_match_check_26:  #1239 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("p" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("sep" in _coconut_match_kwargs)):  #1239 (line in Coconut source)
                _coconut_match_temp_145 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("p")  #1239 (line in Coconut source)
                _coconut_match_temp_146 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("sep")  #1239 (line in Coconut source)
                _coconut_match_set_name_p = _coconut_match_temp_145  #1239 (line in Coconut source)
                _coconut_match_set_name_sep = _coconut_match_temp_146  #1239 (line in Coconut source)
                if not _coconut_match_kwargs:  #1239 (line in Coconut source)
                    _coconut_match_check_26 = True  #1239 (line in Coconut source)
            if _coconut_match_check_26:  #1239 (line in Coconut source)
                p = _coconut_match_set_name_p  #1239 (line in Coconut source)
                sep = _coconut_match_set_name_sep  #1239 (line in Coconut source)

                return _coconut_tail_call_of(_made_of)((p, sep), _C.endBy1(_parser(p), _parser(sep)))  #1239 (line in Coconut source)



        if _coconut_match_check_26 is False:  #1233 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def endBy1[A]', _coconut_match_args, _coconut_match_kwargs)  #1233 (line in Coconut source)




if TYPE_CHECKING:  #1242 (line in Coconut source)
    _coconut_typevar_A_30 = _coconut.typing.TypeVar("_coconut_typevar_A_30", infer_variance=True)  #1242 (line in Coconut source)
    @_coconut.typing.overload  #1242 (line in Coconut source)
    @_coconut_tco  #1242 (line in Coconut source)
    def sepEndBy(p: Parsec[_coconut_typevar_A_30], sep: Parsec[T.Any]) -> Parsec[T.List[_coconut_typevar_A_30]]:  #1242 (line in Coconut source)
        """
    sepEndBy :: Parsec e s a -> Parsec e s sep -> Parsec e s [a]
    -- separated by sep, optionally ending with it
    """  #1242 (line in Coconut source)

        return _made_of((p, sep), _C.sepEndBy(_parser(p), _parser(sep)))  #1249 (line in Coconut source)


    @_coconut.typing.overload  #1242 (line in Coconut source)
    @_coconut_tco  #1242 (line in Coconut source)
    def sepEndBy(p: T.Any, sep: T.Any) -> T.Any:  #1242 (line in Coconut source)
        """
    sepEndBy :: Parsec e s a -> Parsec e s sep -> Parsec e s [a]
    -- separated by sep, optionally ending with it
    """  #1242 (line in Coconut source)

        return _made_of((p, sep), _C.sepEndBy(_parser(p), _parser(sep)))  #1249 (line in Coconut source)


    @_coconut_tco  #1242 (line in Coconut source)
    def sepEndBy(*_coconut_args: _coconut.typing.Any, **_coconut_kwargs: _coconut.typing.Any):  #1242 (line in Coconut source)
        """
    sepEndBy :: Parsec e s a -> Parsec e s sep -> Parsec e s [a]
    -- separated by sep, optionally ending with it
    """  #1242 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #1242 (line in Coconut source)
else:  #1242 (line in Coconut source)
    @_coconut_tco  #1242 (line in Coconut source)
    @_coconut_match_params('0 p, sep')  #1242 (line in Coconut source)
    def sepEndBy(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #1242 (line in Coconut source)
        """
    sepEndBy :: Parsec e s a -> Parsec e s sep -> Parsec e s [a]
    -- separated by sep, optionally ending with it
    """  #1242 (line in Coconut source)

        _coconut_match_check_27 = False  # type: _coconut.bool  #1242 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #1242 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #1242 (line in Coconut source)
        if not _coconut_match_check_27:  #1249 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("p" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("sep" in _coconut_match_kwargs)):  #1249 (line in Coconut source)
                _coconut_match_temp_147 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("p")  #1249 (line in Coconut source)
                _coconut_match_temp_148 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("sep")  #1249 (line in Coconut source)
                _coconut_match_set_name_p = _coconut_match_temp_147  #1249 (line in Coconut source)
                _coconut_match_set_name_sep = _coconut_match_temp_148  #1249 (line in Coconut source)
                if not _coconut_match_kwargs:  #1249 (line in Coconut source)
                    _coconut_match_check_27 = True  #1249 (line in Coconut source)
            if _coconut_match_check_27:  #1249 (line in Coconut source)
                p = _coconut_match_set_name_p  #1249 (line in Coconut source)
                sep = _coconut_match_set_name_sep  #1249 (line in Coconut source)

                return _coconut_tail_call_of(_made_of)((p, sep), _C.sepEndBy(_parser(p), _parser(sep)))  #1249 (line in Coconut source)



        if _coconut_match_check_27 is False:  #1242 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def sepEndBy[A]', _coconut_match_args, _coconut_match_kwargs)  #1242 (line in Coconut source)




if TYPE_CHECKING:  #1252 (line in Coconut source)
    _coconut_typevar_A_31 = _coconut.typing.TypeVar("_coconut_typevar_A_31", infer_variance=True)  #1252 (line in Coconut source)
    @_coconut.typing.overload  #1252 (line in Coconut source)
    @_coconut_tco  #1252 (line in Coconut source)
    def sepEndBy1(p: Parsec[_coconut_typevar_A_31], sep: Parsec[T.Any]) -> Parsec[T.List[_coconut_typevar_A_31]]:  #1252 (line in Coconut source)
        """
    sepEndBy1 :: Parsec e s a -> Parsec e s sep -> Parsec e s [a]
    """  #1252 (line in Coconut source)

        return _made_of((p, sep), _C.sepEndBy1(_parser(p), _parser(sep)))  #1258 (line in Coconut source)


    @_coconut.typing.overload  #1252 (line in Coconut source)
    @_coconut_tco  #1252 (line in Coconut source)
    def sepEndBy1(p: T.Any, sep: T.Any) -> T.Any:  #1252 (line in Coconut source)
        """
    sepEndBy1 :: Parsec e s a -> Parsec e s sep -> Parsec e s [a]
    """  #1252 (line in Coconut source)

        return _made_of((p, sep), _C.sepEndBy1(_parser(p), _parser(sep)))  #1258 (line in Coconut source)


    @_coconut_tco  #1252 (line in Coconut source)
    def sepEndBy1(*_coconut_args: _coconut.typing.Any, **_coconut_kwargs: _coconut.typing.Any):  #1252 (line in Coconut source)
        """
    sepEndBy1 :: Parsec e s a -> Parsec e s sep -> Parsec e s [a]
    """  #1252 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #1252 (line in Coconut source)
else:  #1252 (line in Coconut source)
    @_coconut_tco  #1252 (line in Coconut source)
    @_coconut_match_params('0 p, sep')  #1252 (line in Coconut source)
    def sepEndBy1(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #1252 (line in Coconut source)
        """
    sepEndBy1 :: Parsec e s a -> Parsec e s sep -> Parsec e s [a]
    """  #1252 (line in Coconut source)

        _coconut_match_check_28 = False  # type: _coconut.bool  #1252 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #1252 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #1252 (line in Coconut source)
        if not _coconut_match_check_28:  #1258 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("p" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("sep" in _coconut_match_kwargs)):  #1258 (line in Coconut source)
                _coconut_match_temp_149 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("p")  #1258 (line in Coconut source)
                _coconut_match_temp_150 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("sep")  #1258 (line in Coconut source)
                _coconut_match_set_name_p = _coconut_match_temp_149  #1258 (line in Coconut source)
                _coconut_match_set_name_sep = _coconut_match_temp_150  #1258 (line in Coconut source)
                if not _coconut_match_kwargs:  #1258 (line in Coconut source)
                    _coconut_match_check_28 = True  #1258 (line in Coconut source)
            if _coconut_match_check_28:  #1258 (line in Coconut source)
                p = _coconut_match_set_name_p  #1258 (line in Coconut source)
                sep = _coconut_match_set_name_sep  #1258 (line in Coconut source)

                return _coconut_tail_call_of(_made_of)((p, sep), _C.sepEndBy1(_parser(p), _parser(sep)))  #1258 (line in Coconut source)



        if _coconut_match_check_28 is False:  #1252 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def sepEndBy1[A]', _coconut_match_args, _coconut_match_kwargs)  #1252 (line in Coconut source)




if TYPE_CHECKING:  #1261 (line in Coconut source)
    _coconut_typevar_A_32 = _coconut.typing.TypeVar("_coconut_typevar_A_32", infer_variance=True)  #1261 (line in Coconut source)
    @_coconut.typing.overload  #1261 (line in Coconut source)
    @_coconut_tco  #1261 (line in Coconut source)
    def manyTill(p: Parsec[_coconut_typevar_A_32], end: Parsec[T.Any]) -> Parsec[T.List[_coconut_typevar_A_32]]:  #1261 (line in Coconut source)
        """
    manyTill :: Parsec e s a -> Parsec e s end -> Parsec e s [a]
    -- p until end succeeds
    """  #1261 (line in Coconut source)

        return _made_of((p, end), _C.manyTill(_parser(p), _parser(end)))  #1268 (line in Coconut source)


    @_coconut.typing.overload  #1261 (line in Coconut source)
    @_coconut_tco  #1261 (line in Coconut source)
    def manyTill(p: T.Any, end: T.Any) -> T.Any:  #1261 (line in Coconut source)
        """
    manyTill :: Parsec e s a -> Parsec e s end -> Parsec e s [a]
    -- p until end succeeds
    """  #1261 (line in Coconut source)

        return _made_of((p, end), _C.manyTill(_parser(p), _parser(end)))  #1268 (line in Coconut source)


    @_coconut_tco  #1261 (line in Coconut source)
    def manyTill(*_coconut_args: _coconut.typing.Any, **_coconut_kwargs: _coconut.typing.Any):  #1261 (line in Coconut source)
        """
    manyTill :: Parsec e s a -> Parsec e s end -> Parsec e s [a]
    -- p until end succeeds
    """  #1261 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #1261 (line in Coconut source)
else:  #1261 (line in Coconut source)
    @_coconut_tco  #1261 (line in Coconut source)
    @_coconut_match_params('0 p, end')  #1261 (line in Coconut source)
    def manyTill(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #1261 (line in Coconut source)
        """
    manyTill :: Parsec e s a -> Parsec e s end -> Parsec e s [a]
    -- p until end succeeds
    """  #1261 (line in Coconut source)

        _coconut_match_check_29 = False  # type: _coconut.bool  #1261 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #1261 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #1261 (line in Coconut source)
        if not _coconut_match_check_29:  #1268 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("p" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("end" in _coconut_match_kwargs)):  #1268 (line in Coconut source)
                _coconut_match_temp_151 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("p")  #1268 (line in Coconut source)
                _coconut_match_temp_152 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("end")  #1268 (line in Coconut source)
                _coconut_match_set_name_p = _coconut_match_temp_151  #1268 (line in Coconut source)
                _coconut_match_set_name_end = _coconut_match_temp_152  #1268 (line in Coconut source)
                if not _coconut_match_kwargs:  #1268 (line in Coconut source)
                    _coconut_match_check_29 = True  #1268 (line in Coconut source)
            if _coconut_match_check_29:  #1268 (line in Coconut source)
                p = _coconut_match_set_name_p  #1268 (line in Coconut source)
                end = _coconut_match_set_name_end  #1268 (line in Coconut source)

                return _coconut_tail_call_of(_made_of)((p, end), _C.manyTill(_parser(p), _parser(end)))  #1268 (line in Coconut source)



        if _coconut_match_check_29 is False:  #1261 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def manyTill[A]', _coconut_match_args, _coconut_match_kwargs)  #1261 (line in Coconut source)




if TYPE_CHECKING:  #1271 (line in Coconut source)
    _coconut_typevar_A_33 = _coconut.typing.TypeVar("_coconut_typevar_A_33", infer_variance=True)  #1271 (line in Coconut source)
    _coconut_typevar_B_6 = _coconut.typing.TypeVar("_coconut_typevar_B_6", infer_variance=True)  #1271 (line in Coconut source)
    @_coconut.typing.overload  #1271 (line in Coconut source)
    @_coconut_tco  #1271 (line in Coconut source)
    def manyTill_(p: Parsec[_coconut_typevar_A_33], end: Parsec[_coconut_typevar_B_6]) -> Parsec[(_coconut.typing.Tuple[T.List[_coconut_typevar_A_33], _coconut_typevar_B_6])]:  #1271 (line in Coconut source)
        """
    manyTill_ :: Parsec e s a -> Parsec e s end -> Parsec e s ([a], end)
    """  #1271 (line in Coconut source)

        return _made_of((p, end), _C.manyTill_(_parser(p), _parser(end)))  #1277 (line in Coconut source)


    @_coconut.typing.overload  #1271 (line in Coconut source)
    @_coconut_tco  #1271 (line in Coconut source)
    def manyTill_(p: T.Any, end: T.Any) -> T.Any:  #1271 (line in Coconut source)
        """
    manyTill_ :: Parsec e s a -> Parsec e s end -> Parsec e s ([a], end)
    """  #1271 (line in Coconut source)

        return _made_of((p, end), _C.manyTill_(_parser(p), _parser(end)))  #1277 (line in Coconut source)


    @_coconut_tco  #1271 (line in Coconut source)
    def manyTill_(*_coconut_args: _coconut.typing.Any, **_coconut_kwargs: _coconut.typing.Any):  #1271 (line in Coconut source)
        """
    manyTill_ :: Parsec e s a -> Parsec e s end -> Parsec e s ([a], end)
    """  #1271 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #1271 (line in Coconut source)
else:  #1271 (line in Coconut source)
    @_coconut_tco  #1271 (line in Coconut source)
    @_coconut_match_params('0 p, end')  #1271 (line in Coconut source)
    def manyTill_(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #1271 (line in Coconut source)
        """
    manyTill_ :: Parsec e s a -> Parsec e s end -> Parsec e s ([a], end)
    """  #1271 (line in Coconut source)

        _coconut_match_check_30 = False  # type: _coconut.bool  #1271 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #1271 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #1271 (line in Coconut source)
        if not _coconut_match_check_30:  #1277 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("p" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("end" in _coconut_match_kwargs)):  #1277 (line in Coconut source)
                _coconut_match_temp_153 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("p")  #1277 (line in Coconut source)
                _coconut_match_temp_154 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("end")  #1277 (line in Coconut source)
                _coconut_match_set_name_p = _coconut_match_temp_153  #1277 (line in Coconut source)
                _coconut_match_set_name_end = _coconut_match_temp_154  #1277 (line in Coconut source)
                if not _coconut_match_kwargs:  #1277 (line in Coconut source)
                    _coconut_match_check_30 = True  #1277 (line in Coconut source)
            if _coconut_match_check_30:  #1277 (line in Coconut source)
                p = _coconut_match_set_name_p  #1277 (line in Coconut source)
                end = _coconut_match_set_name_end  #1277 (line in Coconut source)

                return _coconut_tail_call_of(_made_of)((p, end), _C.manyTill_(_parser(p), _parser(end)))  #1277 (line in Coconut source)



        if _coconut_match_check_30 is False:  #1271 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def manyTill_[A, B]', _coconut_match_args, _coconut_match_kwargs)  #1271 (line in Coconut source)




if TYPE_CHECKING:  #1280 (line in Coconut source)
    _coconut_typevar_A_34 = _coconut.typing.TypeVar("_coconut_typevar_A_34", infer_variance=True)  #1280 (line in Coconut source)
    @_coconut.typing.overload  #1280 (line in Coconut source)
    @_coconut_tco  #1280 (line in Coconut source)
    def someTill(p: Parsec[_coconut_typevar_A_34], end: Parsec[T.Any]) -> Parsec[T.List[_coconut_typevar_A_34]]:  #1280 (line in Coconut source)
        """
    someTill :: Parsec e s a -> Parsec e s end -> Parsec e s [a]
    """  #1280 (line in Coconut source)

        return _made_of((p, end), _C.someTill(_parser(p), _parser(end)))  #1286 (line in Coconut source)


    @_coconut.typing.overload  #1280 (line in Coconut source)
    @_coconut_tco  #1280 (line in Coconut source)
    def someTill(p: T.Any, end: T.Any) -> T.Any:  #1280 (line in Coconut source)
        """
    someTill :: Parsec e s a -> Parsec e s end -> Parsec e s [a]
    """  #1280 (line in Coconut source)

        return _made_of((p, end), _C.someTill(_parser(p), _parser(end)))  #1286 (line in Coconut source)


    @_coconut_tco  #1280 (line in Coconut source)
    def someTill(*_coconut_args: _coconut.typing.Any, **_coconut_kwargs: _coconut.typing.Any):  #1280 (line in Coconut source)
        """
    someTill :: Parsec e s a -> Parsec e s end -> Parsec e s [a]
    """  #1280 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #1280 (line in Coconut source)
else:  #1280 (line in Coconut source)
    @_coconut_tco  #1280 (line in Coconut source)
    @_coconut_match_params('0 p, end')  #1280 (line in Coconut source)
    def someTill(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #1280 (line in Coconut source)
        """
    someTill :: Parsec e s a -> Parsec e s end -> Parsec e s [a]
    """  #1280 (line in Coconut source)

        _coconut_match_check_31 = False  # type: _coconut.bool  #1280 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #1280 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #1280 (line in Coconut source)
        if not _coconut_match_check_31:  #1286 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("p" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("end" in _coconut_match_kwargs)):  #1286 (line in Coconut source)
                _coconut_match_temp_155 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("p")  #1286 (line in Coconut source)
                _coconut_match_temp_156 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("end")  #1286 (line in Coconut source)
                _coconut_match_set_name_p = _coconut_match_temp_155  #1286 (line in Coconut source)
                _coconut_match_set_name_end = _coconut_match_temp_156  #1286 (line in Coconut source)
                if not _coconut_match_kwargs:  #1286 (line in Coconut source)
                    _coconut_match_check_31 = True  #1286 (line in Coconut source)
            if _coconut_match_check_31:  #1286 (line in Coconut source)
                p = _coconut_match_set_name_p  #1286 (line in Coconut source)
                end = _coconut_match_set_name_end  #1286 (line in Coconut source)

                return _coconut_tail_call_of(_made_of)((p, end), _C.someTill(_parser(p), _parser(end)))  #1286 (line in Coconut source)



        if _coconut_match_check_31 is False:  #1280 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def someTill[A]', _coconut_match_args, _coconut_match_kwargs)  #1280 (line in Coconut source)




if TYPE_CHECKING:  #1289 (line in Coconut source)
    _coconut_typevar_A_35 = _coconut.typing.TypeVar("_coconut_typevar_A_35", infer_variance=True)  #1289 (line in Coconut source)
    _coconut_typevar_B_7 = _coconut.typing.TypeVar("_coconut_typevar_B_7", infer_variance=True)  #1289 (line in Coconut source)
    @_coconut.typing.overload  #1289 (line in Coconut source)
    @_coconut_tco  #1289 (line in Coconut source)
    def someTill_(p: Parsec[_coconut_typevar_A_35], end: Parsec[_coconut_typevar_B_7]) -> Parsec[(_coconut.typing.Tuple[T.List[_coconut_typevar_A_35], _coconut_typevar_B_7])]:  #1289 (line in Coconut source)
        """
    someTill_ :: Parsec e s a -> Parsec e s end -> Parsec e s ([a], end)
    """  #1289 (line in Coconut source)

        return _made_of((p, end), _C.someTill_(_parser(p), _parser(end)))  #1295 (line in Coconut source)


    @_coconut.typing.overload  #1289 (line in Coconut source)
    @_coconut_tco  #1289 (line in Coconut source)
    def someTill_(p: T.Any, end: T.Any) -> T.Any:  #1289 (line in Coconut source)
        """
    someTill_ :: Parsec e s a -> Parsec e s end -> Parsec e s ([a], end)
    """  #1289 (line in Coconut source)

        return _made_of((p, end), _C.someTill_(_parser(p), _parser(end)))  #1295 (line in Coconut source)


    @_coconut_tco  #1289 (line in Coconut source)
    def someTill_(*_coconut_args: _coconut.typing.Any, **_coconut_kwargs: _coconut.typing.Any):  #1289 (line in Coconut source)
        """
    someTill_ :: Parsec e s a -> Parsec e s end -> Parsec e s ([a], end)
    """  #1289 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #1289 (line in Coconut source)
else:  #1289 (line in Coconut source)
    @_coconut_tco  #1289 (line in Coconut source)
    @_coconut_match_params('0 p, end')  #1289 (line in Coconut source)
    def someTill_(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #1289 (line in Coconut source)
        """
    someTill_ :: Parsec e s a -> Parsec e s end -> Parsec e s ([a], end)
    """  #1289 (line in Coconut source)

        _coconut_match_check_32 = False  # type: _coconut.bool  #1289 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #1289 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #1289 (line in Coconut source)
        if not _coconut_match_check_32:  #1295 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("p" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("end" in _coconut_match_kwargs)):  #1295 (line in Coconut source)
                _coconut_match_temp_157 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("p")  #1295 (line in Coconut source)
                _coconut_match_temp_158 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("end")  #1295 (line in Coconut source)
                _coconut_match_set_name_p = _coconut_match_temp_157  #1295 (line in Coconut source)
                _coconut_match_set_name_end = _coconut_match_temp_158  #1295 (line in Coconut source)
                if not _coconut_match_kwargs:  #1295 (line in Coconut source)
                    _coconut_match_check_32 = True  #1295 (line in Coconut source)
            if _coconut_match_check_32:  #1295 (line in Coconut source)
                p = _coconut_match_set_name_p  #1295 (line in Coconut source)
                end = _coconut_match_set_name_end  #1295 (line in Coconut source)

                return _coconut_tail_call_of(_made_of)((p, end), _C.someTill_(_parser(p), _parser(end)))  #1295 (line in Coconut source)



        if _coconut_match_check_32 is False:  #1289 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def someTill_[A, B]', _coconut_match_args, _coconut_match_kwargs)  #1289 (line in Coconut source)




if TYPE_CHECKING:  #1298 (line in Coconut source)
    @_coconut.typing.overload  #1298 (line in Coconut source)
    @_coconut_tco  #1298 (line in Coconut source)
    def skipMany(p: Parsec[T.Any]) -> Parsec[Unit]:  #1298 (line in Coconut source)
        """
    skipMany :: Parsec e s a -> Parsec e s ()
    """  #1298 (line in Coconut source)

        return _made_of((p,), _C.skipMany(_parser(p)))  #1304 (line in Coconut source)


    @_coconut.typing.overload  #1298 (line in Coconut source)
    @_coconut_tco  #1298 (line in Coconut source)
    def skipMany(p: T.Any) -> T.Any:  #1298 (line in Coconut source)
        """
    skipMany :: Parsec e s a -> Parsec e s ()
    """  #1298 (line in Coconut source)

        return _made_of((p,), _C.skipMany(_parser(p)))  #1304 (line in Coconut source)


    @_coconut_tco  #1298 (line in Coconut source)
    def skipMany(*_coconut_args: _coconut.typing.Any, **_coconut_kwargs: _coconut.typing.Any):  #1298 (line in Coconut source)
        """
    skipMany :: Parsec e s a -> Parsec e s ()
    """  #1298 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #1298 (line in Coconut source)
else:  #1298 (line in Coconut source)
    @_coconut_tco  #1298 (line in Coconut source)
    @_coconut_match_params('0 p')  #1298 (line in Coconut source)
    def skipMany(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #1298 (line in Coconut source)
        """
    skipMany :: Parsec e s a -> Parsec e s ()
    """  #1298 (line in Coconut source)

        _coconut_match_check_33 = False  # type: _coconut.bool  #1298 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #1298 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #1298 (line in Coconut source)
        if not _coconut_match_check_33:  #1304 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("p" in _coconut_match_kwargs)):  #1304 (line in Coconut source)
                _coconut_match_temp_159 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("p")  #1304 (line in Coconut source)
                _coconut_match_set_name_p = _coconut_match_temp_159  #1304 (line in Coconut source)
                if not _coconut_match_kwargs:  #1304 (line in Coconut source)
                    _coconut_match_check_33 = True  #1304 (line in Coconut source)
            if _coconut_match_check_33:  #1304 (line in Coconut source)
                p = _coconut_match_set_name_p  #1304 (line in Coconut source)

                return _coconut_tail_call_of(_made_of)((p,), _C.skipMany(_parser(p)))  #1304 (line in Coconut source)



        if _coconut_match_check_33 is False:  #1298 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def skipMany', _coconut_match_args, _coconut_match_kwargs)  #1298 (line in Coconut source)




if TYPE_CHECKING:  #1307 (line in Coconut source)
    @_coconut.typing.overload  #1307 (line in Coconut source)
    @_coconut_tco  #1307 (line in Coconut source)
    def skipSome(p: Parsec[T.Any]) -> Parsec[Unit]:  #1307 (line in Coconut source)
        """
    skipSome :: Parsec e s a -> Parsec e s ()
    """  #1307 (line in Coconut source)

        return _made_of((p,), _C.skipSome(_parser(p)))  #1313 (line in Coconut source)


    @_coconut.typing.overload  #1307 (line in Coconut source)
    @_coconut_tco  #1307 (line in Coconut source)
    def skipSome(p: T.Any) -> T.Any:  #1307 (line in Coconut source)
        """
    skipSome :: Parsec e s a -> Parsec e s ()
    """  #1307 (line in Coconut source)

        return _made_of((p,), _C.skipSome(_parser(p)))  #1313 (line in Coconut source)


    @_coconut_tco  #1307 (line in Coconut source)
    def skipSome(*_coconut_args: _coconut.typing.Any, **_coconut_kwargs: _coconut.typing.Any):  #1307 (line in Coconut source)
        """
    skipSome :: Parsec e s a -> Parsec e s ()
    """  #1307 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #1307 (line in Coconut source)
else:  #1307 (line in Coconut source)
    @_coconut_tco  #1307 (line in Coconut source)
    @_coconut_match_params('0 p')  #1307 (line in Coconut source)
    def skipSome(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #1307 (line in Coconut source)
        """
    skipSome :: Parsec e s a -> Parsec e s ()
    """  #1307 (line in Coconut source)

        _coconut_match_check_34 = False  # type: _coconut.bool  #1307 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #1307 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #1307 (line in Coconut source)
        if not _coconut_match_check_34:  #1313 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("p" in _coconut_match_kwargs)):  #1313 (line in Coconut source)
                _coconut_match_temp_160 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("p")  #1313 (line in Coconut source)
                _coconut_match_set_name_p = _coconut_match_temp_160  #1313 (line in Coconut source)
                if not _coconut_match_kwargs:  #1313 (line in Coconut source)
                    _coconut_match_check_34 = True  #1313 (line in Coconut source)
            if _coconut_match_check_34:  #1313 (line in Coconut source)
                p = _coconut_match_set_name_p  #1313 (line in Coconut source)

                return _coconut_tail_call_of(_made_of)((p,), _C.skipSome(_parser(p)))  #1313 (line in Coconut source)



        if _coconut_match_check_34 is False:  #1307 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def skipSome', _coconut_match_args, _coconut_match_kwargs)  #1307 (line in Coconut source)




if TYPE_CHECKING:  #1316 (line in Coconut source)
    @_coconut.typing.overload  #1316 (line in Coconut source)
    @_coconut_tco  #1316 (line in Coconut source)
    def skipCount(n: int, p: Parsec[T.Any]) -> Parsec[Unit]:  #1316 (line in Coconut source)
        """
    skipCount :: Int -> Parsec e s a -> Parsec e s ()
    """  #1316 (line in Coconut source)

        return _made_of((p,), _C.skipCount(n, _parser(p)))  #1322 (line in Coconut source)


    @_coconut.typing.overload  #1316 (line in Coconut source)
    @_coconut_tco  #1316 (line in Coconut source)
    def skipCount(n: int, p: T.Any) -> T.Any:  #1316 (line in Coconut source)
        """
    skipCount :: Int -> Parsec e s a -> Parsec e s ()
    """  #1316 (line in Coconut source)

        return _made_of((p,), _C.skipCount(n, _parser(p)))  #1322 (line in Coconut source)


    @_coconut_tco  #1316 (line in Coconut source)
    def skipCount(*_coconut_args: _coconut.typing.Any, **_coconut_kwargs: _coconut.typing.Any):  #1316 (line in Coconut source)
        """
    skipCount :: Int -> Parsec e s a -> Parsec e s ()
    """  #1316 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #1316 (line in Coconut source)
else:  #1316 (line in Coconut source)
    @_coconut_tco  #1316 (line in Coconut source)
    @_coconut_match_params('0 n, p')  #1316 (line in Coconut source)
    def skipCount(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #1316 (line in Coconut source)
        """
    skipCount :: Int -> Parsec e s a -> Parsec e s ()
    """  #1316 (line in Coconut source)

        _coconut_match_check_35 = False  # type: _coconut.bool  #1316 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #1316 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #1316 (line in Coconut source)
        if not _coconut_match_check_35:  #1322 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("n" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("p" in _coconut_match_kwargs)):  #1322 (line in Coconut source)
                _coconut_match_temp_161 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("n")  #1322 (line in Coconut source)
                _coconut_match_temp_162 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("p")  #1322 (line in Coconut source)
                _coconut_match_set_name_n = _coconut_match_temp_161  #1322 (line in Coconut source)
                _coconut_match_set_name_p = _coconut_match_temp_162  #1322 (line in Coconut source)
                if not _coconut_match_kwargs:  #1322 (line in Coconut source)
                    _coconut_match_check_35 = True  #1322 (line in Coconut source)
            if _coconut_match_check_35:  #1322 (line in Coconut source)
                n = _coconut_match_set_name_n  #1322 (line in Coconut source)
                p = _coconut_match_set_name_p  #1322 (line in Coconut source)

                return _coconut_tail_call_of(_made_of)((p,), _C.skipCount(n, _parser(p)))  #1322 (line in Coconut source)



        if _coconut_match_check_35 is False:  #1316 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def skipCount', _coconut_match_args, _coconut_match_kwargs)  #1316 (line in Coconut source)




if TYPE_CHECKING:  #1325 (line in Coconut source)
    _coconut_typevar_B_8 = _coconut.typing.TypeVar("_coconut_typevar_B_8", infer_variance=True)  #1325 (line in Coconut source)
    @_coconut.typing.overload  #1325 (line in Coconut source)
    @_coconut_tco  #1325 (line in Coconut source)
    def skipManyTill(p: Parsec[T.Any], end: Parsec[_coconut_typevar_B_8]) -> Parsec[_coconut_typevar_B_8]:  #1325 (line in Coconut source)
        """
    skipManyTill :: Parsec e s a -> Parsec e s end -> Parsec e s end
    -- p until end succeeds, giving end's result
    """  #1325 (line in Coconut source)

        return _made_of((p, end), _C.skipManyTill(_parser(p), _parser(end)))  #1332 (line in Coconut source)


    @_coconut.typing.overload  #1325 (line in Coconut source)
    @_coconut_tco  #1325 (line in Coconut source)
    def skipManyTill(p: T.Any, end: T.Any) -> T.Any:  #1325 (line in Coconut source)
        """
    skipManyTill :: Parsec e s a -> Parsec e s end -> Parsec e s end
    -- p until end succeeds, giving end's result
    """  #1325 (line in Coconut source)

        return _made_of((p, end), _C.skipManyTill(_parser(p), _parser(end)))  #1332 (line in Coconut source)


    @_coconut_tco  #1325 (line in Coconut source)
    def skipManyTill(*_coconut_args: _coconut.typing.Any, **_coconut_kwargs: _coconut.typing.Any):  #1325 (line in Coconut source)
        """
    skipManyTill :: Parsec e s a -> Parsec e s end -> Parsec e s end
    -- p until end succeeds, giving end's result
    """  #1325 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #1325 (line in Coconut source)
else:  #1325 (line in Coconut source)
    @_coconut_tco  #1325 (line in Coconut source)
    @_coconut_match_params('0 p, end')  #1325 (line in Coconut source)
    def skipManyTill(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #1325 (line in Coconut source)
        """
    skipManyTill :: Parsec e s a -> Parsec e s end -> Parsec e s end
    -- p until end succeeds, giving end's result
    """  #1325 (line in Coconut source)

        _coconut_match_check_36 = False  # type: _coconut.bool  #1325 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #1325 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #1325 (line in Coconut source)
        if not _coconut_match_check_36:  #1332 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("p" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("end" in _coconut_match_kwargs)):  #1332 (line in Coconut source)
                _coconut_match_temp_163 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("p")  #1332 (line in Coconut source)
                _coconut_match_temp_164 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("end")  #1332 (line in Coconut source)
                _coconut_match_set_name_p = _coconut_match_temp_163  #1332 (line in Coconut source)
                _coconut_match_set_name_end = _coconut_match_temp_164  #1332 (line in Coconut source)
                if not _coconut_match_kwargs:  #1332 (line in Coconut source)
                    _coconut_match_check_36 = True  #1332 (line in Coconut source)
            if _coconut_match_check_36:  #1332 (line in Coconut source)
                p = _coconut_match_set_name_p  #1332 (line in Coconut source)
                end = _coconut_match_set_name_end  #1332 (line in Coconut source)

                return _coconut_tail_call_of(_made_of)((p, end), _C.skipManyTill(_parser(p), _parser(end)))  #1332 (line in Coconut source)



        if _coconut_match_check_36 is False:  #1325 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def skipManyTill[B]', _coconut_match_args, _coconut_match_kwargs)  #1325 (line in Coconut source)




if TYPE_CHECKING:  #1335 (line in Coconut source)
    _coconut_typevar_B_9 = _coconut.typing.TypeVar("_coconut_typevar_B_9", infer_variance=True)  #1335 (line in Coconut source)
    @_coconut.typing.overload  #1335 (line in Coconut source)
    @_coconut_tco  #1335 (line in Coconut source)
    def skipSomeTill(p: Parsec[T.Any], end: Parsec[_coconut_typevar_B_9]) -> Parsec[_coconut_typevar_B_9]:  #1335 (line in Coconut source)
        """
    skipSomeTill :: Parsec e s a -> Parsec e s end -> Parsec e s end
    """  #1335 (line in Coconut source)

        return _made_of((p, end), _C.skipSomeTill(_parser(p), _parser(end)))  #1341 (line in Coconut source)


    @_coconut.typing.overload  #1335 (line in Coconut source)
    @_coconut_tco  #1335 (line in Coconut source)
    def skipSomeTill(p: T.Any, end: T.Any) -> T.Any:  #1335 (line in Coconut source)
        """
    skipSomeTill :: Parsec e s a -> Parsec e s end -> Parsec e s end
    """  #1335 (line in Coconut source)

        return _made_of((p, end), _C.skipSomeTill(_parser(p), _parser(end)))  #1341 (line in Coconut source)


    @_coconut_tco  #1335 (line in Coconut source)
    def skipSomeTill(*_coconut_args: _coconut.typing.Any, **_coconut_kwargs: _coconut.typing.Any):  #1335 (line in Coconut source)
        """
    skipSomeTill :: Parsec e s a -> Parsec e s end -> Parsec e s end
    """  #1335 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #1335 (line in Coconut source)
else:  #1335 (line in Coconut source)
    @_coconut_tco  #1335 (line in Coconut source)
    @_coconut_match_params('0 p, end')  #1335 (line in Coconut source)
    def skipSomeTill(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #1335 (line in Coconut source)
        """
    skipSomeTill :: Parsec e s a -> Parsec e s end -> Parsec e s end
    """  #1335 (line in Coconut source)

        _coconut_match_check_37 = False  # type: _coconut.bool  #1335 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #1335 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #1335 (line in Coconut source)
        if not _coconut_match_check_37:  #1341 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("p" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("end" in _coconut_match_kwargs)):  #1341 (line in Coconut source)
                _coconut_match_temp_165 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("p")  #1341 (line in Coconut source)
                _coconut_match_temp_166 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("end")  #1341 (line in Coconut source)
                _coconut_match_set_name_p = _coconut_match_temp_165  #1341 (line in Coconut source)
                _coconut_match_set_name_end = _coconut_match_temp_166  #1341 (line in Coconut source)
                if not _coconut_match_kwargs:  #1341 (line in Coconut source)
                    _coconut_match_check_37 = True  #1341 (line in Coconut source)
            if _coconut_match_check_37:  #1341 (line in Coconut source)
                p = _coconut_match_set_name_p  #1341 (line in Coconut source)
                end = _coconut_match_set_name_end  #1341 (line in Coconut source)

                return _coconut_tail_call_of(_made_of)((p, end), _C.skipSomeTill(_parser(p), _parser(end)))  #1341 (line in Coconut source)



        if _coconut_match_check_37 is False:  #1335 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def skipSomeTill[B]', _coconut_match_args, _coconut_match_kwargs)  #1335 (line in Coconut source)




__all__ = [  #1344 (line in Coconut source)
    "tokens",  #1345 (line in Coconut source)
    "Parsec",  #1346 (line in Coconut source)
    "asParsec",  #1347 (line in Coconut source)
    "lazy",  #1348 (line in Coconut source)
    "runParser",  #1349 (line in Coconut source)
    "parse",  #1350 (line in Coconut source)
    "runParser_",  #1351 (line in Coconut source)
    "parseMaybe",  #1352 (line in Coconut source)
    "parseTest",  #1353 (line in Coconut source)
    "parseError",  #1354 (line in Coconut source)
    "failure",  #1355 (line in Coconut source)
    "fancyFailure",  #1356 (line in Coconut source)
    "unexpected",  #1357 (line in Coconut source)
    "customFailure",  #1358 (line in Coconut source)
    "region",  #1359 (line in Coconut source)
    "registerParseError",  #1360 (line in Coconut source)
    "registerFailure",  #1361 (line in Coconut source)
    "registerFancyFailure",  #1362 (line in Coconut source)
    "label",  #1363 (line in Coconut source)
    "hidden",  #1364 (line in Coconut source)
    "try_",  #1365 (line in Coconut source)
    "lookAhead",  #1366 (line in Coconut source)
    "notFollowedBy",  #1367 (line in Coconut source)
    "withRecovery",  #1368 (line in Coconut source)
    "observing",  #1369 (line in Coconut source)
    "eof",  #1370 (line in Coconut source)
    "token",  #1371 (line in Coconut source)
    "satisfy",  #1372 (line in Coconut source)
    "single",  #1373 (line in Coconut source)
    "anySingle",  #1374 (line in Coconut source)
    "anySingleBut",  #1375 (line in Coconut source)
    "oneOf",  #1376 (line in Coconut source)
    "noneOf",  #1377 (line in Coconut source)
    "chunk",  #1378 (line in Coconut source)
    "takeWhileP",  #1379 (line in Coconut source)
    "takeWhile1P",  #1380 (line in Coconut source)
    "scanned",  #1381 (line in Coconut source)
    "takeP",  #1382 (line in Coconut source)
    "takeRest",  #1383 (line in Coconut source)
    "atEnd",  #1384 (line in Coconut source)
    "getParserState",  #1385 (line in Coconut source)
    "getInput",  #1386 (line in Coconut source)
    "getOffset",  #1387 (line in Coconut source)
    "getSourcePos",  #1388 (line in Coconut source)
    "updateParserState",  #1389 (line in Coconut source)
    "setParserState",  #1390 (line in Coconut source)
    "setInput",  #1391 (line in Coconut source)
    "setOffset",  #1392 (line in Coconut source)
    "match_",  #1393 (line in Coconut source)
    "many",  #1394 (line in Coconut source)
    "some",  #1395 (line in Coconut source)
    "optional",  #1396 (line in Coconut source)
    "option",  #1397 (line in Coconut source)
    "choice",  #1398 (line in Coconut source)
    "between",  #1399 (line in Coconut source)
    "eitherP",  #1400 (line in Coconut source)
    "count",  #1401 (line in Coconut source)
    "count_",  #1402 (line in Coconut source)
    "sepBy",  #1403 (line in Coconut source)
    "sepBy1",  #1404 (line in Coconut source)
    "endBy",  #1405 (line in Coconut source)
    "endBy1",  #1406 (line in Coconut source)
    "sepEndBy",  #1407 (line in Coconut source)
    "sepEndBy1",  #1408 (line in Coconut source)
    "manyTill",  #1409 (line in Coconut source)
    "manyTill_",  #1410 (line in Coconut source)
    "someTill",  #1411 (line in Coconut source)
    "someTill_",  #1412 (line in Coconut source)
    "skipMany",  #1413 (line in Coconut source)
    "skipSome",  #1414 (line in Coconut source)
    "skipCount",  #1415 (line in Coconut source)
    "skipManyTill",  #1416 (line in Coconut source)
    "skipSomeTill", "_coconut_op_U3c_U3f_U3e"]  #1417 (line in Coconut source)

__all__.extend(_Pos.__all__)  # NOQA (re-exported; pyright reads this form)  #1421 (line in Coconut source)
__all__.extend(_State_.__all__)  # NOQA  #1422 (line in Coconut source)
__all__.extend(_Stream.__all__)  # NOQA  #1423 (line in Coconut source)
__all__.extend(_Error_.__all__)  # NOQA  #1424 (line in Coconut source)
