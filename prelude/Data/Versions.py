#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x7a80a86b

# Compiled with Coconut version 3.4.0-post_dev141
# This file was compiled from ../../prelude-source/Data/Versions.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Data.Versions (the versions package): reading, comparing, and changing the
version numbers of software, of any of the kinds that are in use.

    versioning("1.2.3")                          # Right (Ideal …): semantic versioning
    versioning("1:0.10.16-3")                    # Right (General …)
    versioning("20.26.1_0-2")                    # Right (Complex …)
    versioningQ("1.2.3") < versioningQ("1.10.0")
    over(patch, (. + 1), "1.2.3-rc1") == "1.2.4-rc1"

An Ideal version follows semver.org, a General one is made of numbers and
letters with points between them, as most are, and a Complex one is anything
else that can still be compared. Versions of different kinds can be compared
too. What's between the points, and a Release, are tuples of Chunks.

The functions with an underscore after their names are Megaparsec parsers, for
versions inside of other text, and allow spaces at the end.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev141', '39', True)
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
if TYPE_CHECKING:
    from __coconut__ import TYPE_CHECKING, Expected, reduce, takewhile, dropwhile, tee, count, makedata, derive_data_methods, consume, process_map, thread_map, addpattern, recursive_generator, starmap, reiterable, scan, groupsof, memoize, zip_longest, override, flatten, ident, call, safe_call, flip, const, lift, lift_apart, all_equal, collectby, mapreduce, multi_enumerate, cartesian_product, multiset, frozendict, sentinel, cycle, iterate, unfold, windowsof, and_then, and_then_await, async_map, py_bytes, py_chr, py_dict, py_hex, py_input, py_int, py_map, py_object, py_oct, py_open, py_print, py_range, py_str, py_super, py_zip, py_filter, py_reversed, py_enumerate, py_repr, py_breakpoint, py_min, py_max, py_sum, py_pow, py_round, py_isinstance, py_issubclass, MatchError, CoconutWarning, MYPY, enumerate, filter, isinstance, issubclass, map, max, min, reversed, zip, concurrent_map, datamaker, of, parallel_map, prepattern, recursive_iterator  # pyright: ignore[reportAssignmentType, reportWildcardImportFromLibrary]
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



import builtins as _builtins  #20 (line in Coconut source)
if TYPE_CHECKING:  #21 (line in Coconut source)
    import typing as T  #21 (line in Coconut source)
else:  #21 (line in Coconut source)
    try:  #21 (line in Coconut source)
        T = _coconut.typing  #21 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #21 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #21 (line in Coconut source)

from prelude.base.deriving import Read  #23 (line in Coconut source)
from prelude.base.deriving import deriving  #23 (line in Coconut source)
from prelude.base.types import Either  #24 (line in Coconut source)
from prelude.base.types import Just  #24 (line in Coconut source)
from prelude.base.types import Maybe  #24 (line in Coconut source)
from prelude.base.types import Ordering  #24 (line in Coconut source)
from prelude.base.types import Right  #24 (line in Coconut source)
from prelude.base.types import compare  #24 (line in Coconut source)
from prelude.base.types import eq  #24 (line in Coconut source)
from prelude.base.types import error  #24 (line in Coconut source)
from prelude.base.types import gt  #24 (line in Coconut source)
from prelude.base.types import lt  #24 (line in Coconut source)
from prelude.base.types import maybe  #24 (line in Coconut source)
from prelude.base.types import nothing  #24 (line in Coconut source)
from prelude.Control.Lens.Lens import Lens  #27 (line in Coconut source)
from prelude.Control.Lens.Lens import lens  #27 (line in Coconut source)
from prelude.Control.Lens.Prism import Prism  #28 (line in Coconut source)
from prelude.Control.Lens.Prism import prism_  #28 (line in Coconut source)
from prelude.Control.Lens.Traversal import Traversal  #29 (line in Coconut source)
from prelude.Control.Lens.Traversal import traversal  #29 (line in Coconut source)
from prelude.base.classes import fmap  #30 (line in Coconut source)
from prelude.base.classes import pure  #30 (line in Coconut source)
from prelude.Data.Char import isAlpha  #31 (line in Coconut source)
from prelude.Data.Char import isAlphaNum  #31 (line in Coconut source)
from prelude.Data.Maybe import fromMaybe  #32 (line in Coconut source)
from prelude.Data.Maybe import listToMaybe  #32 (line in Coconut source)
from prelude.Text.Megaparsec import ParseErrorBundle  #33 (line in Coconut source)
from prelude.Text.Megaparsec import Parsec  #33 (line in Coconut source)
from prelude.Text.Megaparsec import choice  #33 (line in Coconut source)
from prelude.Text.Megaparsec import eof  #33 (line in Coconut source)
from prelude.Text.Megaparsec import errorBundlePretty  #33 (line in Coconut source)
from prelude.Text.Megaparsec import lookAhead  #33 (line in Coconut source)
from prelude.Text.Megaparsec import match_  #33 (line in Coconut source)
from prelude.Text.Megaparsec import lazy  #33 (line in Coconut source)
from prelude.Text.Megaparsec import optional  #33 (line in Coconut source)
from prelude.Text.Megaparsec import parse  #33 (line in Coconut source)
from prelude.Text.Megaparsec import sepBy1  #33 (line in Coconut source)
from prelude.Text.Megaparsec import single  #33 (line in Coconut source)
from prelude.Text.Megaparsec import some  #33 (line in Coconut source)
from prelude.Text.Megaparsec import takeWhile1P  #33 (line in Coconut source)
from prelude.Text.Megaparsec import try_  #33 (line in Coconut source)
from prelude.Text.Megaparsec.Char import digitChar  #50 (line in Coconut source)
from prelude.Text.Megaparsec.Char import letterChar  #50 (line in Coconut source)
from prelude.Text.Megaparsec.Char import space  #50 (line in Coconut source)
from prelude.Text.Megaparsec.Char import string  #50 (line in Coconut source)
import prelude.Text.Megaparsec.Char.Lexer as _Lexer  #51 (line in Coconut source)
from prelude.base.do_notation import do  #52 (line in Coconut source)


#: type ParsingError = ParseErrorBundle Text Void
if TYPE_CHECKING:  #56 (line in Coconut source)
    ParsingError = _coconut.TypeAliasType("ParsingError", 'ParseErrorBundle')  # type: _coconut.typing.TypeAlias  #56 (line in Coconut source)
else:  #56 (line in Coconut source)
    ParsingError = _coconut_type_alias('ParsingError', 'ParseErrorBundle', _coconut.globals())  #56 (line in Coconut source)



# Comparing:


_coconut_typevar_C_0 = _coconut.typing.TypeVar("_coconut_typevar_C_0", infer_variance=True)  #62 (line in Coconut source)

def _ordered_by(order: _coconut.typing.Callable[[T.Any, T.Any], Ordering]) -> (_coconut.typing.Callable[[_coconut_typevar_C_0], _coconut_typevar_C_0]):  #62 (line in Coconut source)
    """A decorator that gives a type Python's operators, from Haskell's compare."""  #63 (line in Coconut source)
    def _coconut_lambda_0(tp):  #64 (line in Coconut source)
        @_coconut_tco  #64 (line in Coconut source)
        def _coconut_lambda_1(tp) -> None:  #64 (line in Coconut source)
            return _coconut_tail_call_of(_set_operators)(tp, order)  #64 (line in Coconut source)
        if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_lambda_1)  #64 (line in Coconut source)




        return ident(tp, side_effect=(_coconut_lambda_1))  #64 (line in Coconut source)

    return _coconut_lambda_0  #64 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_ordered_by)  #62 (line in Coconut source)


def _set_operators(tp: T.Any, order: _coconut.typing.Callable[[T.Any, T.Any], Ordering]) -> None:  #67 (line in Coconut source)
    consume(  #68 (line in Coconut source)
        (setattr(tp, name, _operator(tp, order, wanted))  #69 (line in Coconut source)
        for name, wanted in (  #70 (line in Coconut source)
            ("__lt__", (lt,)),  #71 (line in Coconut source)
            ("__le__", (lt, eq)),  #72 (line in Coconut source)
            ("__gt__", (gt,)),  #73 (line in Coconut source)
            ("__ge__", (gt, eq)))))  #74 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_set_operators)  #67 (line in Coconut source)


def _operator(  #79 (line in Coconut source)
    tp: T.Any,  #80 (line in Coconut source)
    order: _coconut.typing.Callable[[T.Any, T.Any], Ordering],  #81 (line in Coconut source)
    wanted: _coconut.typing.Sequence[Ordering]  #82 (line in Coconut source)
    ) -> T.Any:  #83 (line in Coconut source)
    def _coconut_lambda_2(self, other):  #85 (line in Coconut source)
        return (order(self, other) in wanted if (isinstance)(other, tp) else NotImplemented)  #85 (line in Coconut source)

    return _coconut_lambda_2  #84 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_operator)  #79 (line in Coconut source)


@_coconut_tco  #89 (line in Coconut source)
def _in_turn(order: _coconut.typing.Callable[[T.Any, T.Any], Ordering], xs: _coconut.typing.Sequence[T.Any], ys: _coconut.typing.Sequence[T.Any]) -> Ordering:  #89 (line in Coconut source)
    """By the first two that differ, and if one is the start of the other, the longer one is greater."""  #90 (line in Coconut source)
    if TYPE_CHECKING:  #91 (line in Coconut source)
        return next(filter(bool, map(order, xs, ys)), eq) or compare(len(xs), len(ys))  #91 (line in Coconut source)
    else:  #91 (line in Coconut source)
        _coconut_tail_operand_0 = next(filter(bool, map(order, xs, ys)), eq)  #91 (line in Coconut source)
        if _coconut_tail_operand_0:  #91 (line in Coconut source)
            return _coconut_tail_operand_0  #91 (line in Coconut source)
        return _coconut_tail_call_of(compare)(len(xs), len(ys))  #91 (line in Coconut source)



# The types:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_in_turn)  #89 (line in Coconut source)


@deriving(Read)  #97 (line in Coconut source)
@_coconut.class_named(_coconut_py_str('Chunk'))  #98 (line in Coconut source)
class _coconut_union_Chunk(_coconut.union_base):  #98 (line in Coconut source)
    """
    data Chunk = Numeric Word | Alphanum Text
    -- what's between two points
    """  #102 (line in Coconut source)
    __slots__ = ()  #98 (line in Coconut source)
    if TYPE_CHECKING:  #98 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[Numeric], _coconut.typing.Type[Alphanum]], ...]]'  #98 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_Chunk]]'  #98 (line in Coconut source)
    else:  #98 (line in Coconut source)
        _coconut_union_variants = ('Numeric', 'Alphanum')  #98 (line in Coconut source)
class Numeric(_coconut_union_Chunk, _coconut.NamedTuple("Numeric", [("number", 'int')]), _coconut.union_variant):  #103 (line in Coconut source)
    __slots__ = ()  #103 (line in Coconut source)
    _coconut_is_data = True  #103 (line in Coconut source)
    __match_args__ = ('number',)  #103 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #103 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #103 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #103 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #103 (line in Coconut source)
    def __eq__(self, other):  #103 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #103 (line in Coconut source)
    def __hash__(self):  #103 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #103 (line in Coconut source)
    if not TYPE_CHECKING:  #103 (line in Coconut source)
        number: int  #103 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #103 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #103 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #103 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #103 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #103 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (number,) = _coconut.data_field_getters(1)  #103 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #103 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('number',))  #103 (line in Coconut source)
class Alphanum(_coconut_union_Chunk, _coconut.NamedTuple("Alphanum", [("text", 'str')]), _coconut.union_variant):  #104 (line in Coconut source)
    __slots__ = ()  #104 (line in Coconut source)
    _coconut_is_data = True  #104 (line in Coconut source)
    __match_args__ = ('text',)  #104 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #104 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #104 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #104 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #104 (line in Coconut source)
    def __eq__(self, other):  #104 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #104 (line in Coconut source)
    def __hash__(self):  #104 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #104 (line in Coconut source)
    if not TYPE_CHECKING:  #104 (line in Coconut source)
        text: str  #104 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #104 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #104 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #104 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #104 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #104 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (text,) = _coconut.data_field_getters(1)  #104 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #104 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('text',))  #104 (line in Coconut source)


if TYPE_CHECKING:  #98 (line in Coconut source)
    Chunk: _coconut.typing.TypeAlias = Numeric | Alphanum  #98 (line in Coconut source)
else:  #98 (line in Coconut source)
    _coconut_union_Chunk.__union_variants__ = (Numeric, Alphanum)  #98 (line in Coconut source)
    _coconut_union_Chunk.__union__ = _coconut_union_Chunk  #98 (line in Coconut source)
    Chunk = _coconut_union_Chunk  #98 (line in Coconut source)

if TYPE_CHECKING:  #107 (line in Coconut source)
    @_coconut_tco  #107 (line in Coconut source)
    def singleDigitLenient(chunk: Chunk) -> Maybe[int]:  #107 (line in Coconut source)
        """
    singleDigitLenient :: Chunk -> Maybe Word
    -- the number that a chunk starts with
    """  #107 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_0() -> None:  #107 (line in Coconut source)
            if _coconut.isinstance(chunk, Numeric) or _coconut.isinstance(chunk, Alphanum):  #107 (line in Coconut source)
                pass  #107 (line in Coconut source)
            else:  #107 (line in Coconut source)
                _coconut.match_must_be_total(chunk)  #107 (line in Coconut source)
        if _coconut.isinstance(chunk, Numeric):  #113 (line in Coconut source)
            n = chunk.number  #113 (line in Coconut source)
            return Just(n)  #113 (line in Coconut source)
        if _coconut.isinstance(chunk, Alphanum):  #114 (line in Coconut source)
            s = chunk.text  #114 (line in Coconut source)
            return _result(_unsigned, s)  #114 (line in Coconut source)


        raise _coconut.NotImplementedError  #107 (line in Coconut source)
else:  #107 (line in Coconut source)
    @_coconut_tco  #107 (line in Coconut source)
    @_coconut_match_params('1 chunk', {"chunk": 'Chunk', "return": 'Maybe[int]'})  #107 (line in Coconut source)
    def singleDigitLenient(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #107 (line in Coconut source)
        """
    singleDigitLenient :: Chunk -> Maybe Word
    -- the number that a chunk starts with
    """  #107 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #107 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #107 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #107 (line in Coconut source)
        if not _coconut_match_check_0:  #113 (line in Coconut source)
            if _coconut_match_args_len == 1:  #113 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[0]  #113 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_0, Numeric):  #113 (line in Coconut source)
                    _coconut_match_temp_1 = _coconut_match_data_fields(_coconut_match_temp_0, Numeric, 'Numeric', 1)  #113 (line in Coconut source)
                    if _coconut_match_temp_1 is not None:  #113 (line in Coconut source)
                        _coconut_match_set_name_n = _coconut_match_temp_1[0]  #113 (line in Coconut source)
                        if not _coconut_match_kwargs:  #113 (line in Coconut source)
                            _coconut_match_check_0 = True  #113 (line in Coconut source)
            if _coconut_match_check_0:  #113 (line in Coconut source)
                n = _coconut_match_set_name_n  #113 (line in Coconut source)

                return _coconut_tail_call_of(Just)(n)  #113 (line in Coconut source)

        if not _coconut_match_check_0:  #114 (line in Coconut source)
            if _coconut_match_args_len == 1:  #114 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_args[0]  #114 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_2, Alphanum):  #114 (line in Coconut source)
                    _coconut_match_temp_3 = _coconut_match_data_fields(_coconut_match_temp_2, Alphanum, 'Alphanum', 1)  #114 (line in Coconut source)
                    if _coconut_match_temp_3 is not None:  #114 (line in Coconut source)
                        _coconut_match_set_name_s = _coconut_match_temp_3[0]  #114 (line in Coconut source)
                        if not _coconut_match_kwargs:  #114 (line in Coconut source)
                            _coconut_match_check_0 = True  #114 (line in Coconut source)
            if _coconut_match_check_0:  #114 (line in Coconut source)
                s = _coconut_match_set_name_s  #114 (line in Coconut source)

                return _coconut_tail_call_of(_result)(_unsigned, s)  #114 (line in Coconut source)



        if _coconut_match_check_0 is False:  #107 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def singleDigitLenient', _coconut_match_args, _coconut_match_kwargs)  #107 (line in Coconut source)




_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #117 (line in Coconut source)

@_coconut_tco  #118 (line in Coconut source)
def _result(parser: Parsec[_coconut_typevar_A_0], s: str) -> Maybe[_coconut_typevar_A_0]:  #117 (line in Coconut source)
    return _coconut_tail_call_of(_right)(parse(parser, "", s))  #118 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_result)  #117 (line in Coconut source)


_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #121 (line in Coconut source)

@_coconut_tco  #122 (line in Coconut source)
def _right(found: Either[T.Any, _coconut_typevar_A_1]) -> Maybe[_coconut_typevar_A_1]:  #121 (line in Coconut source)
    if (isinstance)(found, Right):  #122 (line in Coconut source)
        return _coconut_tail_call_of(Just)(found.x)  #122 (line in Coconut source)
    return nothing  #122 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_right)  #121 (line in Coconut source)


if TYPE_CHECKING:  #125 (line in Coconut source)
    @_coconut_tco  #125 (line in Coconut source)
    def _semantic_order(one: Chunk, other: Chunk) -> Ordering:  #125 (line in Coconut source)
        """As in a SemVer's release, where numbers come before text."""  #125 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_1() -> None:  #125 (line in Coconut source)
            if _coconut.isinstance(one, Numeric):  #125 (line in Coconut source)
                if _coconut.isinstance(other, Numeric) or _coconut.isinstance(other, Alphanum):  #125 (line in Coconut source)
                    pass  #125 (line in Coconut source)
                else:  #125 (line in Coconut source)
                    _coconut.match_must_be_total(other)  #125 (line in Coconut source)
            elif _coconut.isinstance(one, Alphanum):  #125 (line in Coconut source)
                _coconut.match_unhandled(one)  #125 (line in Coconut source)
                if _coconut.isinstance(other, Alphanum) or _coconut.isinstance(other, Numeric):  #125 (line in Coconut source)
                    pass  #125 (line in Coconut source)
                else:  #125 (line in Coconut source)
                    _coconut.match_must_be_total(other)  #125 (line in Coconut source)
            else:  #125 (line in Coconut source)
                _coconut.match_must_be_total(one)  #125 (line in Coconut source)
        if _coconut.isinstance(one, Numeric) and _coconut.isinstance(other, Numeric):  #128 (line in Coconut source)
            _coconut_case_a_0 = one.number  #128 (line in Coconut source)
            _coconut_case_b_0 = other.number  #128 (line in Coconut source)
            return compare(_coconut_case_a_0, _coconut_case_b_0)  #128 (line in Coconut source)
        if _coconut.isinstance(one, Alphanum) and _coconut.isinstance(other, Alphanum):  #129 (line in Coconut source)
            _coconut_case_a_1 = one.text  #129 (line in Coconut source)
            _coconut_case_b_1 = other.text  #129 (line in Coconut source)
            return compare(_coconut_case_a_1, _coconut_case_b_1)  #129 (line in Coconut source)
        if _coconut.isinstance(one, Numeric) and _coconut.isinstance(other, Alphanum):  #130 (line in Coconut source)
            return lt  #130 (line in Coconut source)
        if _coconut.isinstance(one, Alphanum) and _coconut.isinstance(other, Numeric):  #131 (line in Coconut source)
            return gt  #131 (line in Coconut source)


        raise _coconut.NotImplementedError  #125 (line in Coconut source)
else:  #125 (line in Coconut source)
    @_coconut_tco  #125 (line in Coconut source)
    @_coconut_match_params('2 one, other', {"one": 'Chunk', "other": 'Chunk', "return": 'Ordering'})  #125 (line in Coconut source)
    def _semantic_order(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #125 (line in Coconut source)
        """As in a SemVer's release, where numbers come before text."""  #125 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #125 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #125 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #125 (line in Coconut source)
        if not _coconut_match_check_1:  #128 (line in Coconut source)
            if not TYPE_CHECKING:  #128 (line in Coconut source)
                _coconut_case_fact_0 = (_coconut.isinstance(_coconut_match_args[0], Numeric)) if _coconut_match_args_len == 2 else False  #128 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_0:  #128 (line in Coconut source)
                if _coconut_match_args_len == 2:  #128 (line in Coconut source)
                    _coconut_match_temp_4 = _coconut_match_args[0]  #128 (line in Coconut source)
                    _coconut_match_temp_5 = _coconut_match_args[1]  #128 (line in Coconut source)
                    if ((not TYPE_CHECKING or _coconut.isinstance(_coconut_match_temp_4, Numeric))) and (_coconut.isinstance(_coconut_match_temp_5, Numeric)):  #128 (line in Coconut source)
                        _coconut_match_temp_6 = _coconut_match_data_fields(_coconut_match_temp_4, Numeric, 'Numeric', 1)  #128 (line in Coconut source)
                        _coconut_match_temp_7 = _coconut_match_data_fields(_coconut_match_temp_5, Numeric, 'Numeric', 1)  #128 (line in Coconut source)
                        if (_coconut_match_temp_6 is not None) and (_coconut_match_temp_7 is not None):  #128 (line in Coconut source)
                            _coconut_match_set_name_a = _coconut_match_temp_6[0]  #128 (line in Coconut source)
                            _coconut_match_set_name_b = _coconut_match_temp_7[0]  #128 (line in Coconut source)
                            if not _coconut_match_kwargs:  #128 (line in Coconut source)
                                _coconut_match_check_1 = True  #128 (line in Coconut source)
                if _coconut_match_check_1:  #128 (line in Coconut source)
                    a = _coconut_match_set_name_a  #128 (line in Coconut source)
                    b = _coconut_match_set_name_b  #128 (line in Coconut source)

                    return _coconut_tail_call_of(compare)(a, b)  #128 (line in Coconut source)

        if not _coconut_match_check_1:  #129 (line in Coconut source)
            if not TYPE_CHECKING:  #129 (line in Coconut source)
                _coconut_case_fact_1 = (_coconut.isinstance(_coconut_match_args[0], Alphanum)) if _coconut_match_args_len == 2 else False  #129 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_1:  #129 (line in Coconut source)
                if _coconut_match_args_len == 2:  #129 (line in Coconut source)
                    _coconut_match_temp_8 = _coconut_match_args[0]  #129 (line in Coconut source)
                    _coconut_match_temp_9 = _coconut_match_args[1]  #129 (line in Coconut source)
                    if ((not TYPE_CHECKING or _coconut.isinstance(_coconut_match_temp_8, Alphanum))) and (_coconut.isinstance(_coconut_match_temp_9, Alphanum)):  #129 (line in Coconut source)
                        _coconut_match_temp_10 = _coconut_match_data_fields(_coconut_match_temp_8, Alphanum, 'Alphanum', 1)  #129 (line in Coconut source)
                        _coconut_match_temp_11 = _coconut_match_data_fields(_coconut_match_temp_9, Alphanum, 'Alphanum', 1)  #129 (line in Coconut source)
                        if (_coconut_match_temp_10 is not None) and (_coconut_match_temp_11 is not None):  #129 (line in Coconut source)
                            _coconut_match_set_name_a = _coconut_match_temp_10[0]  #129 (line in Coconut source)
                            _coconut_match_set_name_b = _coconut_match_temp_11[0]  #129 (line in Coconut source)
                            if not _coconut_match_kwargs:  #129 (line in Coconut source)
                                _coconut_match_check_1 = True  #129 (line in Coconut source)
                if _coconut_match_check_1:  #129 (line in Coconut source)
                    a = _coconut_match_set_name_a  #129 (line in Coconut source)
                    b = _coconut_match_set_name_b  #129 (line in Coconut source)

                    return _coconut_tail_call_of(compare)(a, b)  #129 (line in Coconut source)

        if not _coconut_match_check_1:  #130 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_0:  #130 (line in Coconut source)
                if _coconut_match_args_len == 2:  #130 (line in Coconut source)
                    _coconut_match_temp_12 = _coconut_match_args[0]  #130 (line in Coconut source)
                    _coconut_match_temp_13 = _coconut_match_args[1]  #130 (line in Coconut source)
                    if ((not TYPE_CHECKING or _coconut.isinstance(_coconut_match_temp_12, Numeric))) and (_coconut.isinstance(_coconut_match_temp_13, Alphanum)):  #130 (line in Coconut source)
                        _coconut_match_temp_14 = _coconut_match_data_fields(_coconut_match_temp_12, Numeric, 'Numeric', 1)  #130 (line in Coconut source)
                        _coconut_match_temp_15 = _coconut_match_data_fields(_coconut_match_temp_13, Alphanum, 'Alphanum', 1)  #130 (line in Coconut source)
                        if (_coconut_match_temp_14 is not None) and (_coconut_match_temp_15 is not None):  #130 (line in Coconut source)
                            if not _coconut_match_kwargs:  #130 (line in Coconut source)
                                _coconut_match_check_1 = True  #130 (line in Coconut source)
                if _coconut_match_check_1:  #130 (line in Coconut source)

                    return lt  #130 (line in Coconut source)

        if not _coconut_match_check_1:  #131 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_1:  #131 (line in Coconut source)
                if _coconut_match_args_len == 2:  #131 (line in Coconut source)
                    _coconut_match_temp_16 = _coconut_match_args[0]  #131 (line in Coconut source)
                    _coconut_match_temp_17 = _coconut_match_args[1]  #131 (line in Coconut source)
                    if ((not TYPE_CHECKING or _coconut.isinstance(_coconut_match_temp_16, Alphanum))) and (_coconut.isinstance(_coconut_match_temp_17, Numeric)):  #131 (line in Coconut source)
                        _coconut_match_temp_18 = _coconut_match_data_fields(_coconut_match_temp_16, Alphanum, 'Alphanum', 1)  #131 (line in Coconut source)
                        _coconut_match_temp_19 = _coconut_match_data_fields(_coconut_match_temp_17, Numeric, 'Numeric', 1)  #131 (line in Coconut source)
                        if (_coconut_match_temp_18 is not None) and (_coconut_match_temp_19 is not None):  #131 (line in Coconut source)
                            if not _coconut_match_kwargs:  #131 (line in Coconut source)
                                _coconut_match_check_1 = True  #131 (line in Coconut source)
                if _coconut_match_check_1:  #131 (line in Coconut source)

                    return gt  #131 (line in Coconut source)



        if _coconut_match_check_1 is False:  #125 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _semantic_order', _coconut_match_args, _coconut_match_kwargs)  #125 (line in Coconut source)




if TYPE_CHECKING:  #134 (line in Coconut source)
    @_coconut_tco  #134 (line in Coconut source)
    def _lenient_order(one: Chunk, other: Chunk) -> Ordering:  #134 (line in Coconut source)
        """By the numbers that they start with, where a chunk with nothing but a number is greater."""  #134 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_2() -> None:  #134 (line in Coconut source)
            if _coconut.isinstance(one, Numeric):  #134 (line in Coconut source)
                if _coconut.isinstance(other, Numeric) or _coconut.isinstance(other, Alphanum):  #134 (line in Coconut source)
                    pass  #134 (line in Coconut source)
                else:  #134 (line in Coconut source)
                    _coconut.match_must_be_total(other)  #134 (line in Coconut source)
            elif _coconut.isinstance(one, Alphanum):  #134 (line in Coconut source)
                _coconut.match_unhandled(one)  #134 (line in Coconut source)
                if _coconut.isinstance(other, Alphanum) or _coconut.isinstance(other, Numeric):  #134 (line in Coconut source)
                    pass  #134 (line in Coconut source)
                else:  #134 (line in Coconut source)
                    _coconut.match_must_be_total(other)  #134 (line in Coconut source)
            else:  #134 (line in Coconut source)
                _coconut.match_must_be_total(one)  #134 (line in Coconut source)
        if _coconut.isinstance(one, Numeric) and _coconut.isinstance(other, Numeric):  #137 (line in Coconut source)
            _coconut_case_a_2 = one.number  #137 (line in Coconut source)
            _coconut_case_b_2 = other.number  #137 (line in Coconut source)
            return compare(_coconut_case_a_2, _coconut_case_b_2)  #137 (line in Coconut source)
        if _coconut.isinstance(one, Alphanum) and _coconut.isinstance(other, Alphanum):  #138 (line in Coconut source)
            _coconut_case_a_3 = one.text  #138 (line in Coconut source)
            _coconut_case_one_0 = one  #138 (line in Coconut source)
            _coconut_case_b_3 = other.text  #138 (line in Coconut source)
            _coconut_case_other_0 = other  #138 (line in Coconut source)
            _coconut_where_m_0 = singleDigitLenient(_coconut_case_one_0)  #143 (line in Coconut source)
            _coconut_where_n_0 = singleDigitLenient(_coconut_case_other_0)  #144 (line in Coconut source)
            return (compare(_coconut_where_m_0.x, _coconut_where_n_0.x) if  #139 (line in Coconut source)
                (isinstance)(_coconut_where_m_0, Just) and (isinstance)(_coconut_where_n_0, Just)  #140 (line in Coconut source)
                else compare(_coconut_case_a_3, _coconut_case_b_3))  #141 (line in Coconut source)

        if _coconut.isinstance(one, Numeric) and _coconut.isinstance(other, Alphanum):  #145 (line in Coconut source)
            _coconut_case_a_4 = one.number  #146 (line in Coconut source)
            _coconut_case_other_1 = other  #146 (line in Coconut source)
            return (maybe(gt, (lambda b: compare(_coconut_case_a_4, b) or gt), singleDigitLenient(_coconut_case_other_1)))  #146 (line in Coconut source)
        if _coconut.isinstance(one, Alphanum) and _coconut.isinstance(other, Numeric):  #148 (line in Coconut source)
            _coconut_case_one_1 = one  #149 (line in Coconut source)
            _coconut_case_b_4 = other.number  #149 (line in Coconut source)
            return (maybe(lt, (lambda a: compare(a, _coconut_case_b_4) or lt), singleDigitLenient(_coconut_case_one_1)))  #149 (line in Coconut source)


        raise _coconut.NotImplementedError  #134 (line in Coconut source)
else:  #134 (line in Coconut source)
    @_coconut_tco  #134 (line in Coconut source)
    @_coconut_match_params('0 one, other', {"one": 'Chunk', "other": 'Chunk', "return": 'Ordering'})  #134 (line in Coconut source)
    def _lenient_order(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #134 (line in Coconut source)
        """By the numbers that they start with, where a chunk with nothing but a number is greater."""  #134 (line in Coconut source)

        _coconut_match_check_2 = False  # type: _coconut.bool  #134 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #134 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #134 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #134 (line in Coconut source)
        if not _coconut_match_check_2:  #137 (line in Coconut source)
            if _coconut_match_args_len == 2:  #137 (line in Coconut source)
                _coconut_match_temp_20 = _coconut_match_args[0]  #137 (line in Coconut source)
                _coconut_match_temp_21 = _coconut_match_args[1]  #137 (line in Coconut source)
                if (_coconut.isinstance(_coconut_match_temp_20, Numeric)) and (_coconut.isinstance(_coconut_match_temp_21, Numeric)):  #137 (line in Coconut source)
                    _coconut_match_temp_22 = _coconut_match_data_fields(_coconut_match_temp_20, Numeric, 'Numeric', 1)  #137 (line in Coconut source)
                    _coconut_match_temp_23 = _coconut_match_data_fields(_coconut_match_temp_21, Numeric, 'Numeric', 1)  #137 (line in Coconut source)
                    if (_coconut_match_temp_22 is not None) and (_coconut_match_temp_23 is not None):  #137 (line in Coconut source)
                        _coconut_match_set_name_a = _coconut_match_temp_22[0]  #137 (line in Coconut source)
                        _coconut_match_set_name_b = _coconut_match_temp_23[0]  #137 (line in Coconut source)
                        if not _coconut_match_kwargs:  #137 (line in Coconut source)
                            _coconut_match_check_2 = True  #137 (line in Coconut source)
            if _coconut_match_check_2:  #137 (line in Coconut source)
                a = _coconut_match_set_name_a  #137 (line in Coconut source)
                b = _coconut_match_set_name_b  #137 (line in Coconut source)

                return _coconut_tail_call_of(compare)(a, b)  #137 (line in Coconut source)

        if not _coconut_match_check_2:  #138 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #138 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("one" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("other" in _coconut_match_kwargs)):  #138 (line in Coconut source)
                _coconut_match_temp_24 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("one")  #138 (line in Coconut source)
                _coconut_match_temp_25 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("other")  #138 (line in Coconut source)
                if (_coconut.isinstance(_coconut_match_temp_24, Alphanum)) and (_coconut.isinstance(_coconut_match_temp_25, Alphanum)):  #138 (line in Coconut source)
                    _coconut_match_set_name_one = _coconut_match_temp_24  #138 (line in Coconut source)
                    _coconut_match_temp_26 = _coconut_match_data_fields(_coconut_match_temp_24, Alphanum, 'Alphanum', 1)  #138 (line in Coconut source)
                    _coconut_match_set_name_other = _coconut_match_temp_25  #138 (line in Coconut source)
                    _coconut_match_temp_27 = _coconut_match_data_fields(_coconut_match_temp_25, Alphanum, 'Alphanum', 1)  #138 (line in Coconut source)
                    if (_coconut_match_temp_26 is not None) and (_coconut_match_temp_27 is not None):  #138 (line in Coconut source)
                        _coconut_match_set_name_a = _coconut_match_temp_26[0]  #138 (line in Coconut source)
                        _coconut_match_set_name_b = _coconut_match_temp_27[0]  #138 (line in Coconut source)
                        if not _coconut_match_kwargs:  #138 (line in Coconut source)
                            _coconut_match_check_2 = True  #138 (line in Coconut source)
            if _coconut_match_check_2:  #138 (line in Coconut source)
                one = _coconut_match_set_name_one  #138 (line in Coconut source)
                a = _coconut_match_set_name_a  #138 (line in Coconut source)
                other = _coconut_match_set_name_other  #138 (line in Coconut source)
                b = _coconut_match_set_name_b  #138 (line in Coconut source)

                _coconut_where_m_0 = singleDigitLenient(one)  #143 (line in Coconut source)
                _coconut_where_n_0 = singleDigitLenient(other)  #144 (line in Coconut source)
                if (isinstance)(_coconut_where_m_0, Just) and (isinstance)(_coconut_where_n_0, Just):  #140 (line in Coconut source)
                    return _coconut_tail_call_of(compare)(_coconut_where_m_0.x, _coconut_where_n_0.x)  #139 (line in Coconut source)
                return _coconut_tail_call_of(compare)(a, b)  #141 (line in Coconut source)


        if not _coconut_match_check_2:  #145 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #145 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("other" in _coconut_match_kwargs)):  #145 (line in Coconut source)
                _coconut_match_temp_28 = _coconut_match_args[0]  #145 (line in Coconut source)
                _coconut_match_temp_29 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("other")  #145 (line in Coconut source)
                if (_coconut.isinstance(_coconut_match_temp_28, Numeric)) and (_coconut.isinstance(_coconut_match_temp_29, Alphanum)):  #145 (line in Coconut source)
                    _coconut_match_temp_30 = _coconut_match_data_fields(_coconut_match_temp_28, Numeric, 'Numeric', 1)  #145 (line in Coconut source)
                    _coconut_match_set_name_other = _coconut_match_temp_29  #145 (line in Coconut source)
                    _coconut_match_temp_31 = _coconut_match_data_fields(_coconut_match_temp_29, Alphanum, 'Alphanum', 1)  #145 (line in Coconut source)
                    if (_coconut_match_temp_30 is not None) and (_coconut_match_temp_31 is not None):  #145 (line in Coconut source)
                        _coconut_match_set_name_a = _coconut_match_temp_30[0]  #145 (line in Coconut source)
                        if not _coconut_match_kwargs:  #145 (line in Coconut source)
                            _coconut_match_check_2 = True  #145 (line in Coconut source)
            if _coconut_match_check_2:  #145 (line in Coconut source)
                a = _coconut_match_set_name_a  #145 (line in Coconut source)
                other = _coconut_match_set_name_other  #145 (line in Coconut source)

                return _coconut_tail_call_of(maybe)(gt, (lambda b: compare(a, b) or gt), singleDigitLenient(other))  #146 (line in Coconut source)

        if not _coconut_match_check_2:  #148 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #148 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("one" not in _coconut_match_kwargs):  #148 (line in Coconut source)
                _coconut_match_set_name_one = _coconut_match_args[0]  #148 (line in Coconut source)
                _coconut_match_temp_32 = _coconut_match_args[0]  #148 (line in Coconut source)
                _coconut_match_temp_33 = _coconut_match_args[1]  #148 (line in Coconut source)
                if (_coconut.isinstance(_coconut_match_temp_32, Alphanum)) and (_coconut.isinstance(_coconut_match_temp_33, Numeric)):  #148 (line in Coconut source)
                    _coconut_match_temp_34 = _coconut_match_data_fields(_coconut_match_temp_32, Alphanum, 'Alphanum', 1)  #148 (line in Coconut source)
                    _coconut_match_temp_35 = _coconut_match_data_fields(_coconut_match_temp_33, Numeric, 'Numeric', 1)  #148 (line in Coconut source)
                    if (_coconut_match_temp_34 is not None) and (_coconut_match_temp_35 is not None):  #148 (line in Coconut source)
                        _coconut_match_set_name_b = _coconut_match_temp_35[0]  #148 (line in Coconut source)
                        if not _coconut_match_kwargs:  #148 (line in Coconut source)
                            _coconut_match_check_2 = True  #148 (line in Coconut source)
            if _coconut_match_check_2:  #148 (line in Coconut source)
                one = _coconut_match_set_name_one  #148 (line in Coconut source)
                b = _coconut_match_set_name_b  #148 (line in Coconut source)

                return _coconut_tail_call_of(maybe)(lt, (lambda a: compare(a, b) or lt), singleDigitLenient(one))  #149 (line in Coconut source)



        if _coconut_match_check_2 is False:  #134 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _lenient_order', _coconut_match_args, _coconut_match_kwargs)  #134 (line in Coconut source)




@_ordered_by(lambda a, b: _in_turn(_semantic_order, a.chunks, b.chunks))  #153 (line in Coconut source)
@deriving(Read)  #154 (line in Coconut source)
class Release(_coconut.NamedTuple("Release", [("chunks", 'T.Tuple[Chunk, ...]')])):  #155 (line in Coconut source)
    """
    newtype Release = Release (NonEmpty Chunk)
    -- what's after the hyphen in 1.2.3-alpha.1
    """  #159 (line in Coconut source)


    __slots__ = ()  #155 (line in Coconut source)
    _coconut_is_data = True  #155 (line in Coconut source)
    __match_args__ = ('chunks',)  #155 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #155 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #155 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #155 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #155 (line in Coconut source)
    def __eq__(self, other):  #155 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #155 (line in Coconut source)
    def __hash__(self):  #155 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #155 (line in Coconut source)
    if not TYPE_CHECKING:  #155 (line in Coconut source)
        chunks: T.Tuple[Chunk, ...]  #155 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #155 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #155 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #155 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #155 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #155 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (chunks,) = _coconut.data_field_getters(1)  #155 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #155 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('chunks',))  #155 (line in Coconut source)

@_ordered_by(lambda a, b: _in_turn(_lenient_order, a.chunks, b.chunks))  #162 (line in Coconut source)
@deriving(Read)  #163 (line in Coconut source)
class Chunks(_coconut.NamedTuple("Chunks", [("chunks", 'T.Tuple[Chunk, ...]')])):  #164 (line in Coconut source)
    """
    newtype Chunks = Chunks (NonEmpty Chunk)
    """  #167 (line in Coconut source)


    __slots__ = ()  #164 (line in Coconut source)
    _coconut_is_data = True  #164 (line in Coconut source)
    __match_args__ = ('chunks',)  #164 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #164 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #164 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #164 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #164 (line in Coconut source)
    def __eq__(self, other):  #164 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #164 (line in Coconut source)
    def __hash__(self):  #164 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #164 (line in Coconut source)
    if not TYPE_CHECKING:  #164 (line in Coconut source)
        chunks: T.Tuple[Chunk, ...]  #164 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #164 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #164 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #164 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #164 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #164 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (chunks,) = _coconut.data_field_getters(1)  #164 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #164 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('chunks',))  #164 (line in Coconut source)

def _semver_key(v: SemVer) -> T.Any:  #170 (line in Coconut source)
    return (v.major, v.minor, v.patch)  #170 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_semver_key)  #170 (line in Coconut source)


if TYPE_CHECKING:  #173 (line in Coconut source)
    @_coconut_tco  #173 (line in Coconut source)
    def _release_order(one: Maybe[Release], other: Maybe[Release]) -> Ordering:  #173 (line in Coconut source)
        """1.0.0-alpha comes before 1.0.0."""  #173 (line in Coconut source)

        _coconut_case_fields_0 = _coconut_match_fields(None, Just, 'Just', 1)  # type: _coconut_matched_fields  #176 (line in Coconut source)
        if _coconut.isinstance(one, Just) and _coconut.isinstance(other, Just):  #176 (line in Coconut source)
            a = _coconut.data_fields_tuple(_coconut.fields_of(Just)(one))[0]  #176 (line in Coconut source)
            b = _coconut.data_fields_tuple(_coconut.fields_of(Just)(other))[0]  #176 (line in Coconut source)
            return compare(a, b)  #176 (line in Coconut source)
        return compare(one == nothing, other == nothing)  #177 (line in Coconut source)


else:  #173 (line in Coconut source)
    @_coconut_tco  #173 (line in Coconut source)
    @_coconut_match_params('0 one, other', {"one": 'Maybe[Release]', "other": 'Maybe[Release]', "return": 'Ordering'})  #173 (line in Coconut source)
    def _release_order(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #173 (line in Coconut source)
        """1.0.0-alpha comes before 1.0.0."""  #173 (line in Coconut source)

        _coconut_match_check_3 = False  # type: _coconut.bool  #173 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #173 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #173 (line in Coconut source)
        if not _coconut_match_check_3:  #176 (line in Coconut source)
            if _coconut_match_args_len == 2:  #176 (line in Coconut source)
                _coconut_match_temp_36 = _coconut_match_args[0]  #176 (line in Coconut source)
                _coconut_match_temp_37 = _coconut_match_args[1]  #176 (line in Coconut source)
                if (_coconut.isinstance(_coconut_match_temp_36, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just))) and (_coconut.isinstance(_coconut_match_temp_37, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just))):  #176 (line in Coconut source)
                    _coconut_match_temp_38 = _coconut_match_fields(_coconut_match_temp_36, Just, 'Just', 1)  # type: _coconut_matched_fields  #176 (line in Coconut source)
                    _coconut_match_temp_39 = _coconut_match_fields(_coconut_match_temp_37, Just, 'Just', 1)  # type: _coconut_matched_fields  #176 (line in Coconut source)
                    if (_coconut_match_temp_38 is not None) and (_coconut_match_temp_39 is not None):  #176 (line in Coconut source)
                        _coconut_match_set_name_a = _coconut_match_temp_38[0]  #176 (line in Coconut source)
                        _coconut_match_set_name_b = _coconut_match_temp_39[0]  #176 (line in Coconut source)
                        if not _coconut_match_kwargs:  #176 (line in Coconut source)
                            _coconut_match_check_3 = True  #176 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_38 is None:  #176 (line in Coconut source)
                        _coconut_match_check_3 = None  #176 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_36, Just, 'Just', 1, ())  #176 (line in Coconut source)
            if _coconut_match_check_3:  #176 (line in Coconut source)
                a = _coconut_match_set_name_a  #176 (line in Coconut source)
                b = _coconut_match_set_name_b  #176 (line in Coconut source)

                return _coconut_tail_call_of(compare)(a, b)  #176 (line in Coconut source)

        if not _coconut_match_check_3:  #177 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("one" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("other" in _coconut_match_kwargs)):  #177 (line in Coconut source)
                _coconut_match_temp_40 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("one")  #177 (line in Coconut source)
                _coconut_match_temp_41 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("other")  #177 (line in Coconut source)
                _coconut_match_set_name_one = _coconut_match_temp_40  #177 (line in Coconut source)
                _coconut_match_set_name_other = _coconut_match_temp_41  #177 (line in Coconut source)
                if not _coconut_match_kwargs:  #177 (line in Coconut source)
                    _coconut_match_check_3 = True  #177 (line in Coconut source)
            if _coconut_match_check_3:  #177 (line in Coconut source)
                one = _coconut_match_set_name_one  #177 (line in Coconut source)
                other = _coconut_match_set_name_other  #177 (line in Coconut source)

                return _coconut_tail_call_of(compare)(one == nothing, other == nothing)  #177 (line in Coconut source)



        if not _coconut_match_check_3:  #173 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _release_order', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_3 is None and _coconut_match_left_out_0)  #173 (line in Coconut source)




@_ordered_by(lambda a, b: (  #180 (line in Coconut source)
    compare(_semver_key(a), _semver_key(b)) or _release_order(a.release, b.release)))  #181 (line in Coconut source)
@deriving(Read)  #183 (line in Coconut source)
class SemVer(_coconut.NamedTuple("SemVer", [("major", 'int'), ("minor", 'int'), ("patch", 'int'), ("release", 'Maybe[Release]'), ("meta", 'Maybe[str]')])):  #184 (line in Coconut source)
    """
    data SemVer = SemVer {_svMajor, _svMinor, _svPatch :: Word, _svPreRel :: Maybe Release, _svMeta :: Maybe Text}
    -- an ideal version, as semver.org describes them. What's after a plus sign
    --  (meta) doesn't count when they're compared
    """  #195 (line in Coconut source)

    __slots__ = ()  #184 (line in Coconut source)
    _coconut_is_data = True  #184 (line in Coconut source)
    __match_args__ = ('major', 'minor', 'patch', 'release', 'meta')  #184 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #184 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #184 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #184 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #184 (line in Coconut source)
    if not TYPE_CHECKING:  #184 (line in Coconut source)
        major: int  #184 (line in Coconut source)
        minor: int  #184 (line in Coconut source)
        patch: int  #184 (line in Coconut source)
        release: Maybe[Release]  #184 (line in Coconut source)
        meta: Maybe[str]  #184 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #184 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #184 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #184 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #184 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #184 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (major, minor, patch, release, meta,) = _coconut.data_field_getters(5)  #184 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #184 (line in Coconut source)
    def __new__(cls,  #184 (line in Coconut source)
        major: int,  #185 (line in Coconut source)
        minor: int,  #186 (line in Coconut source)
        patch: int,  #187 (line in Coconut source)
        release: Maybe[Release]=nothing,  #188 (line in Coconut source)
        meta: Maybe[str]=nothing):  #189 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (major, minor, patch, release, meta))  #184 (line in Coconut source)
    if not TYPE_CHECKING:  #184 (line in Coconut source)
        _coconut_data_defaults = {3: __new__.__defaults__[0], 4: __new__.__defaults__[1]}  #184 (line in Coconut source)
        _field_defaults = {"release": __new__.__defaults__[0], "meta": __new__.__defaults__[1]}  #184 (line in Coconut source)

    def __eq__(self, other: T.Any) -> bool:  #197 (line in Coconut source)
        return (isinstance)(other, SemVer) and self[:4] == other[:4]  #198 (line in Coconut source)


    def __hash__(self) -> int:  #200 (line in Coconut source)
        return hash(self[:4])  #200 (line in Coconut source)


    @_coconut_tco  #202 (line in Coconut source)
    def __semanticPart__(self, part: str) -> T.Any:  #202 (line in Coconut source)
        if part == "semantic":  #203 (line in Coconut source)
            return _coconut_tail_call_of(Just)((self, ident))  #203 (line in Coconut source)
        return _coconut_tail_call_of(Just)((getattr(self, part), lambda new: self._replace(**{part: new})))  #204 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('major', 'minor', 'patch', 'release', 'meta'))  #203 (line in Coconut source)

if TYPE_CHECKING:  #209 (line in Coconut source)
    class _coconut_data_fields_PVP(_coconut.data_own.lt, _coconut.data_own.le, _coconut.data_own.gt, _coconut.data_own.ge, _coconut.NamedTuple("PVP", [("components", 'T.Tuple[int, ...]')])):  #209 (line in Coconut source)
        pass  #209 (line in Coconut source)
else:  #209 (line in Coconut source)
    _coconut_data_fields_PVP = _coconut.NamedTuple("PVP", [("components", 'T.Tuple[int, ...]')])  #209 (line in Coconut source)
@deriving(Read)  #208 (line in Coconut source)
class PVP(_coconut_data_fields_PVP):  #209 (line in Coconut source)
    """
    newtype PVP = PVP {_pComponents :: NonEmpty Word}
    -- a version of a Haskell package, which can have any number of parts
    """  #213 (line in Coconut source)
    __slots__ = ()  #209 (line in Coconut source)
    _coconut_is_data = True  #209 (line in Coconut source)
    __match_args__ = ('components',)  #209 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #209 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #209 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #209 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #209 (line in Coconut source)
    def __eq__(self, other):  #209 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #209 (line in Coconut source)
    def __hash__(self):  #209 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #209 (line in Coconut source)
    if not TYPE_CHECKING:  #209 (line in Coconut source)
        components: T.Tuple[int, ...]  #209 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #209 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #209 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #209 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #209 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #209 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (components,) = _coconut.data_field_getters(1)  #209 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #209 (line in Coconut source)

    def __lt__(self, other: T.Any) -> bool:  #214 (line in Coconut source)
        return self.components < other.components  #214 (line in Coconut source)

    def __le__(self, other: T.Any) -> bool:  #215 (line in Coconut source)
        return self.components <= other.components  #215 (line in Coconut source)

    def __gt__(self, other: T.Any) -> bool:  #216 (line in Coconut source)
        return self.components > other.components  #216 (line in Coconut source)

    def __ge__(self, other: T.Any) -> bool:  #217 (line in Coconut source)
        return self.components >= other.components  #217 (line in Coconut source)


    if TYPE_CHECKING:  #219 (line in Coconut source)
        @_coconut_tco  #219 (line in Coconut source)
        def __semanticPart__(self, part: str) -> T.Any:  #219 (line in Coconut source)

            if part == "semantic":  #221 (line in Coconut source)
                return Just((  #221 (line in Coconut source)
                    SemVer(*self._first_three()),  #222 (line in Coconut source)
                    (lambda v: PVP((v.major, v.minor, v.patch)))))  #223 (line in Coconut source)
            if (part == "release" or part == "meta"):  #225 (line in Coconut source)
                return Just((nothing, const(self)))  #225 (line in Coconut source)
            _coconut_where_i_0 = _PARTS.index(part)  #234 (line in Coconut source)

            return (  #226 (line in Coconut source)
                Just((  #227 (line in Coconut source)
                    self._first_three()[_coconut_where_i_0],  #228 (line in Coconut source)
                    (lambda new: PVP((  #229 (line in Coconut source)
                        *self._first_three()[:_coconut_where_i_0], new, *self.components[_coconut_where_i_0 + 1:]))))))  #230 (line in Coconut source)

    else:  #219 (line in Coconut source)
        @_coconut_tco  #219 (line in Coconut source)
        @_coconut_match_params('0 self, part', {"part": 'str', "return": 'T.Any'}, classdict=_coconut.locals())  #219 (line in Coconut source)
        def __semanticPart__(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #219 (line in Coconut source)

            _coconut_match_check_4 = False  # type: _coconut.bool  #219 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #219 (line in Coconut source)
            if _coconut_match_first_arg is not _coconut_sentinel:  #219 (line in Coconut source)
                _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #219 (line in Coconut source)
            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #219 (line in Coconut source)
            if not _coconut_match_check_4:  #221 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("self" not in _coconut_match_kwargs):  #221 (line in Coconut source)
                    if _coconut_match_args[1] == "semantic":  #221 (line in Coconut source)
                        _coconut_match_set_name_self = _coconut_match_args[0]  #221 (line in Coconut source)
                        if not _coconut_match_kwargs:  #221 (line in Coconut source)
                            _coconut_match_check_4 = True  #221 (line in Coconut source)
                if _coconut_match_check_4:  #221 (line in Coconut source)
                    self = _coconut_match_set_name_self  #221 (line in Coconut source)

                    return _coconut_tail_call_of(Just)((  #221 (line in Coconut source)
                        SemVer(*self._first_three()),  #222 (line in Coconut source)
                        (lambda v: PVP((v.major, v.minor, v.patch)))))  #223 (line in Coconut source)

            if not _coconut_match_check_4:  #225 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("self" not in _coconut_match_kwargs):  #225 (line in Coconut source)
                    _coconut_match_set_name_self = _coconut_match_args[0]  #225 (line in Coconut source)
                    _coconut_match_temp_42 = _coconut_match_args[1]  #225 (line in Coconut source)
                    if not _coconut_match_kwargs:  #225 (line in Coconut source)
                        _coconut_match_check_4 = True  #225 (line in Coconut source)
                if _coconut_match_check_4:  #225 (line in Coconut source)
                    _coconut_match_check_4 = False  #225 (line in Coconut source)
                    if not _coconut_match_check_4:  #225 (line in Coconut source)
                        if _coconut_match_temp_42 == "release":  #225 (line in Coconut source)
                            _coconut_match_check_4 = True  #225 (line in Coconut source)

                    if not _coconut_match_check_4:  #225 (line in Coconut source)
                        if _coconut_match_temp_42 == "meta":  #225 (line in Coconut source)
                            _coconut_match_check_4 = True  #225 (line in Coconut source)

                if _coconut_match_check_4:  #225 (line in Coconut source)
                    self = _coconut_match_set_name_self  #225 (line in Coconut source)

                    return _coconut_tail_call_of(Just)((nothing, const(self)))  #225 (line in Coconut source)

            if not _coconut_match_check_4:  #226 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("self" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("part" in _coconut_match_kwargs)):  #226 (line in Coconut source)
                    _coconut_match_temp_43 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("self")  #226 (line in Coconut source)
                    _coconut_match_temp_44 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("part")  #226 (line in Coconut source)
                    _coconut_match_set_name_self = _coconut_match_temp_43  #226 (line in Coconut source)
                    _coconut_match_set_name_part = _coconut_match_temp_44  #226 (line in Coconut source)
                    if not _coconut_match_kwargs:  #226 (line in Coconut source)
                        _coconut_match_check_4 = True  #226 (line in Coconut source)
                if _coconut_match_check_4:  #226 (line in Coconut source)
                    self = _coconut_match_set_name_self  #226 (line in Coconut source)
                    part = _coconut_match_set_name_part  #226 (line in Coconut source)

                    _coconut_where_i_0 = _PARTS.index(part)  #234 (line in Coconut source)

                    return _coconut_tail_call_of(Just)((  #227 (line in Coconut source)
                            self._first_three()[_coconut_where_i_0],  #228 (line in Coconut source)
                            (lambda new: PVP((  #229 (line in Coconut source)
                                *self._first_three()[:_coconut_where_i_0], new, *self.components[_coconut_where_i_0 + 1:])))))  #230 (line in Coconut source)


            if _coconut_match_check_4 is False:  #219 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def __semanticPart__', _coconut_match_args, _coconut_match_kwargs)  #219 (line in Coconut source)




    def _first_three(self) -> T.Any:  #236 (line in Coconut source)
        return (*self.components, 0, 0)[:3]  #236 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('components',))  #236 (line in Coconut source)

_PARTS = ("major", "minor", "patch")  #239 (line in Coconut source)


@_ordered_by(lambda a, b: (  #242 (line in Coconut source)
    compare(fromMaybe(0, a.epoch), fromMaybe(0, b.epoch))  #243 (line in Coconut source)
    or compare(a.chunks, b.chunks)  #244 (line in Coconut source)
    or compare(a.release, b.release)))  #245 (line in Coconut source)
@deriving(Read)  #247 (line in Coconut source)
class Version(_coconut.NamedTuple("Version", [("epoch", 'Maybe[int]'), ("chunks", 'Chunks'), ("release", 'Maybe[Release]'), ("meta", 'Maybe[str]')])):  #248 (line in Coconut source)
    """
    data Version = Version {_vEpoch :: Maybe Word, _vChunks :: Chunks, _vRel :: Maybe Release, _vMeta :: Maybe Text}
    -- a version with any number of parts, which can have letters, and perhaps
    --  a number before a colon, which counts for more than any of them
    """  #258 (line in Coconut source)

    __slots__ = ()  #248 (line in Coconut source)
    _coconut_is_data = True  #248 (line in Coconut source)
    __match_args__ = ('epoch', 'chunks', 'release', 'meta')  #248 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #248 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #248 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #248 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #248 (line in Coconut source)
    def __eq__(self, other):  #248 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #248 (line in Coconut source)
    def __hash__(self):  #248 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #248 (line in Coconut source)
    if not TYPE_CHECKING:  #248 (line in Coconut source)
        epoch: Maybe[int]  #248 (line in Coconut source)
        chunks: Chunks  #248 (line in Coconut source)
        release: Maybe[Release]  #248 (line in Coconut source)
        meta: Maybe[str]  #248 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #248 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #248 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #248 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #248 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #248 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (epoch, chunks, release, meta,) = _coconut.data_field_getters(4)  #248 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #248 (line in Coconut source)
    def __new__(cls,  #248 (line in Coconut source)
        epoch: Maybe[int],  #249 (line in Coconut source)
        chunks: Chunks,  #250 (line in Coconut source)
        release: Maybe[Release]=nothing,  #251 (line in Coconut source)
        meta: Maybe[str]=nothing):  #252 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (epoch, chunks, release, meta))  #248 (line in Coconut source)
    if not TYPE_CHECKING:  #248 (line in Coconut source)
        _coconut_data_defaults = {2: __new__.__defaults__[0], 3: __new__.__defaults__[1]}  #248 (line in Coconut source)
        _field_defaults = {"release": __new__.__defaults__[0], "meta": __new__.__defaults__[1]}  #248 (line in Coconut source)

    if TYPE_CHECKING:  #260 (line in Coconut source)
        @_coconut_tco  #260 (line in Coconut source)
        def __semanticPart__(self, part: str) -> T.Any:  #260 (line in Coconut source)

            if part == "release":  #262 (line in Coconut source)
                return (Just((self.release, (lambda new: self._replace(release=new)))))  #263 (line in Coconut source)
            if part == "meta":  #265 (line in Coconut source)
                return nothing  #265 (line in Coconut source)
            if part == "semantic":  #266 (line in Coconut source)
                _coconut_where_numbers_0 = [  #275 (line in Coconut source)
                    c.number for c in self.chunks.chunks[:3] if (_coconut.isinstance)(c, Numeric)]  #276 (line in Coconut source)
                return (Just((  #267 (line in Coconut source)
                            T.cast(T.Any, SemVer)(*_coconut_where_numbers_0, self.release, self.meta),  #269 (line in Coconut source)
                            semverToVersion))  #270 (line in Coconut source)
                    if len(_coconut_where_numbers_0) == 3 else nothing)  #273 (line in Coconut source)

            return _number_at(  #278 (line in Coconut source)
                self.chunks.chunks,  #279 (line in Coconut source)
                _PARTS.index(part),  #280 (line in Coconut source)
                Numeric,  #281 (line in Coconut source)
                (lambda chunks: self._replace(chunks=Chunks(chunks))))  #282 (line in Coconut source)


    else:  #260 (line in Coconut source)
        @_coconut_tco  #260 (line in Coconut source)
        @_coconut_match_params('0 self, part', {"part": 'str', "return": 'T.Any'}, classdict=_coconut.locals())  #260 (line in Coconut source)
        def __semanticPart__(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #260 (line in Coconut source)

            _coconut_match_check_5 = False  # type: _coconut.bool  #260 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #260 (line in Coconut source)
            if _coconut_match_first_arg is not _coconut_sentinel:  #260 (line in Coconut source)
                _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #260 (line in Coconut source)
            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #260 (line in Coconut source)
            if not _coconut_match_check_5:  #262 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("self" not in _coconut_match_kwargs):  #262 (line in Coconut source)
                    if _coconut_match_args[1] == "release":  #262 (line in Coconut source)
                        _coconut_match_set_name_self = _coconut_match_args[0]  #262 (line in Coconut source)
                        if not _coconut_match_kwargs:  #262 (line in Coconut source)
                            _coconut_match_check_5 = True  #262 (line in Coconut source)
                if _coconut_match_check_5:  #262 (line in Coconut source)
                    self = _coconut_match_set_name_self  #262 (line in Coconut source)

                    return _coconut_tail_call_of(Just)((self.release, (lambda new: self._replace(release=new))))  #263 (line in Coconut source)

            if not _coconut_match_check_5:  #265 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("self" not in _coconut_match_kwargs):  #265 (line in Coconut source)
                    if _coconut_match_args[1] == "meta":  #265 (line in Coconut source)
                        _coconut_match_set_name_self = _coconut_match_args[0]  #265 (line in Coconut source)
                        if not _coconut_match_kwargs:  #265 (line in Coconut source)
                            _coconut_match_check_5 = True  #265 (line in Coconut source)
                if _coconut_match_check_5:  #265 (line in Coconut source)
                    self = _coconut_match_set_name_self  #265 (line in Coconut source)

                    return nothing  #265 (line in Coconut source)

            if not _coconut_match_check_5:  #266 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("self" not in _coconut_match_kwargs):  #266 (line in Coconut source)
                    if _coconut_match_args[1] == "semantic":  #266 (line in Coconut source)
                        _coconut_match_set_name_self = _coconut_match_args[0]  #266 (line in Coconut source)
                        if not _coconut_match_kwargs:  #266 (line in Coconut source)
                            _coconut_match_check_5 = True  #266 (line in Coconut source)
                if _coconut_match_check_5:  #266 (line in Coconut source)
                    self = _coconut_match_set_name_self  #266 (line in Coconut source)

                    _coconut_where_numbers_0 = [c.number for c in self.chunks.chunks[:3] if (_coconut.isinstance)(c, Numeric)]  #276 (line in Coconut source)
                    if len(_coconut_where_numbers_0) == 3:  #273 (line in Coconut source)
                        return _coconut_tail_call_of(Just)((  #267 (line in Coconut source)
                                    T.cast(T.Any, SemVer)(*_coconut_where_numbers_0, self.release, self.meta),  #269 (line in Coconut source)
                                    semverToVersion))  #270 (line in Coconut source)
                    return nothing  #273 (line in Coconut source)


            if not _coconut_match_check_5:  #278 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("self" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("part" in _coconut_match_kwargs)):  #278 (line in Coconut source)
                    _coconut_match_temp_45 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("self")  #278 (line in Coconut source)
                    _coconut_match_temp_46 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("part")  #278 (line in Coconut source)
                    _coconut_match_set_name_self = _coconut_match_temp_45  #278 (line in Coconut source)
                    _coconut_match_set_name_part = _coconut_match_temp_46  #278 (line in Coconut source)
                    if not _coconut_match_kwargs:  #278 (line in Coconut source)
                        _coconut_match_check_5 = True  #278 (line in Coconut source)
                if _coconut_match_check_5:  #278 (line in Coconut source)
                    self = _coconut_match_set_name_self  #278 (line in Coconut source)
                    part = _coconut_match_set_name_part  #278 (line in Coconut source)

                    return _coconut_tail_call_of(_number_at)(  #278 (line in Coconut source)
                        self.chunks.chunks,  #279 (line in Coconut source)
                        _PARTS.index(part),  #280 (line in Coconut source)
                        Numeric,  #281 (line in Coconut source)
                        (lambda chunks: self._replace(chunks=Chunks(chunks))))  #282 (line in Coconut source)



            if _coconut_match_check_5 is False:  #260 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def __semanticPart__', _coconut_match_args, _coconut_match_kwargs)  #260 (line in Coconut source)




    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('epoch', 'chunks', 'release', 'meta'))  #278 (line in Coconut source)

@_coconut_tco  #286 (line in Coconut source)
def _number_at(  #286 (line in Coconut source)
    chunks: _coconut.typing.Sequence[T.Any],  #287 (line in Coconut source)
    i: int,  #288 (line in Coconut source)
    kind: T.Any,  #289 (line in Coconut source)
    rebuilt: _coconut.typing.Callable[[T.Any], T.Any]  #290 (line in Coconut source)
    ) -> T.Any:  #291 (line in Coconut source)
    """The number at a place, and what puts another there, if it has one there."""  #292 (line in Coconut source)
    if len(chunks) > i and (isinstance)(chunks[i], kind):  #296 (line in Coconut source)
        return _coconut_tail_call_of(Just)((  #293 (line in Coconut source)
            chunks[i][0],  #294 (line in Coconut source)
            (lambda new: rebuilt((*chunks[:i], _numbered(kind, new), *chunks[i + 1:])))))  #295 (line in Coconut source)
    return nothing  #296 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_number_at)  #286 (line in Coconut source)


def _numbered(kind: T.Any, n: int) -> T.Any:  #299 (line in Coconut source)
    return Numeric(n) if kind is Numeric else MDigit(n, str(n))  #300 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_numbered)  #299 (line in Coconut source)


@_ordered_by(lambda a, b: _mchunk_order(a, b))  #303 (line in Coconut source)
@deriving(Read)  #304 (line in Coconut source)
@_coconut.class_named(_coconut_py_str('MChunk'))  #305 (line in Coconut source)
class _coconut_union_MChunk(_coconut.union_base):  #305 (line in Coconut source)
    """
    data MChunk = MDigit Word Text | MRev Word Text | MPlain Text
    -- what's between two points in a Mess: a number, with how it was written,
    --  a revision (r12), or something else
    """  #310 (line in Coconut source)
    __slots__ = ()  #305 (line in Coconut source)
    if TYPE_CHECKING:  #305 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[MDigit], _coconut.typing.Type[MRev], _coconut.typing.Type[MPlain]], ...]]'  #305 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_MChunk]]'  #305 (line in Coconut source)
    else:  #305 (line in Coconut source)
        _coconut_union_variants = ('MDigit', 'MRev', 'MPlain')  #305 (line in Coconut source)
class MDigit(_coconut_union_MChunk, _coconut.NamedTuple("MDigit", [("number", 'int'), ("text", 'str')]), _coconut.union_variant):  #311 (line in Coconut source)
    __slots__ = ()  #311 (line in Coconut source)
    _coconut_is_data = True  #311 (line in Coconut source)
    __match_args__ = ('number', 'text')  #311 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #311 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #311 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #311 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #311 (line in Coconut source)
    def __eq__(self, other):  #311 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #311 (line in Coconut source)
    def __hash__(self):  #311 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #311 (line in Coconut source)
    if not TYPE_CHECKING:  #311 (line in Coconut source)
        number: int  #311 (line in Coconut source)
        text: str  #311 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #311 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #311 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #311 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #311 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #311 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (number, text,) = _coconut.data_field_getters(2)  #311 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #311 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('number', 'text'))  #311 (line in Coconut source)
class MRev(_coconut_union_MChunk, _coconut.NamedTuple("MRev", [("number", 'int'), ("text", 'str')]), _coconut.union_variant):  #312 (line in Coconut source)
    __slots__ = ()  #312 (line in Coconut source)
    _coconut_is_data = True  #312 (line in Coconut source)
    __match_args__ = ('number', 'text')  #312 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #312 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #312 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #312 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #312 (line in Coconut source)
    def __eq__(self, other):  #312 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #312 (line in Coconut source)
    def __hash__(self):  #312 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #312 (line in Coconut source)
    if not TYPE_CHECKING:  #312 (line in Coconut source)
        number: int  #312 (line in Coconut source)
        text: str  #312 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #312 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #312 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #312 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #312 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #312 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (number, text,) = _coconut.data_field_getters(2)  #312 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #312 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('number', 'text'))  #312 (line in Coconut source)
class MPlain(_coconut_union_MChunk, _coconut.NamedTuple("MPlain", [("text", 'str')]), _coconut.union_variant):  #313 (line in Coconut source)
    __slots__ = ()  #313 (line in Coconut source)
    _coconut_is_data = True  #313 (line in Coconut source)
    __match_args__ = ('text',)  #313 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #313 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #313 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #313 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #313 (line in Coconut source)
    def __eq__(self, other):  #313 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #313 (line in Coconut source)
    def __hash__(self):  #313 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #313 (line in Coconut source)
    if not TYPE_CHECKING:  #313 (line in Coconut source)
        text: str  #313 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #313 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #313 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #313 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #313 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #313 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (text,) = _coconut.data_field_getters(1)  #313 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #313 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('text',))  #313 (line in Coconut source)


if TYPE_CHECKING:  #305 (line in Coconut source)
    MChunk: _coconut.typing.TypeAlias = MDigit | MRev | MPlain  #305 (line in Coconut source)
else:  #305 (line in Coconut source)
    _coconut_union_MChunk.__union_variants__ = (MDigit, MRev, MPlain)  #305 (line in Coconut source)
    _coconut_union_MChunk.__union__ = _coconut_union_MChunk  #305 (line in Coconut source)
    MChunk = _coconut_union_MChunk  #305 (line in Coconut source)

if TYPE_CHECKING:  #316 (line in Coconut source)
    @_coconut_tco  #316 (line in Coconut source)
    def _mchunk_order(one: MChunk, other: MChunk) -> Ordering:  #316 (line in Coconut source)

        if _coconut.isinstance(one, MDigit) and _coconut.isinstance(other, MDigit):  #318 (line in Coconut source)
            _coconut_case_a_5 = one.number  #318 (line in Coconut source)
            _coconut_case_b_5 = other.number  #318 (line in Coconut source)
            return compare(_coconut_case_a_5, _coconut_case_b_5)  #318 (line in Coconut source)
        if _coconut.isinstance(one, MRev) and _coconut.isinstance(other, MRev):  #319 (line in Coconut source)
            _coconut_case_a_6 = one.number  #319 (line in Coconut source)
            _coconut_case_b_6 = other.number  #319 (line in Coconut source)
            return compare(_coconut_case_a_6, _coconut_case_b_6)  #319 (line in Coconut source)
        return compare(one.text, other.text)  #320 (line in Coconut source)


else:  #316 (line in Coconut source)
    @_coconut_tco  #316 (line in Coconut source)
    @_coconut_match_params('0 one, other', {"one": 'MChunk', "other": 'MChunk', "return": 'Ordering'})  #316 (line in Coconut source)
    def _mchunk_order(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #316 (line in Coconut source)

        _coconut_match_check_6 = False  # type: _coconut.bool  #316 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #316 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #316 (line in Coconut source)
        if not _coconut_match_check_6:  #318 (line in Coconut source)
            if _coconut_match_args_len == 2:  #318 (line in Coconut source)
                _coconut_match_temp_47 = _coconut_match_args[0]  #318 (line in Coconut source)
                _coconut_match_temp_48 = _coconut_match_args[1]  #318 (line in Coconut source)
                if (_coconut.isinstance(_coconut_match_temp_47, MDigit)) and (_coconut.isinstance(_coconut_match_temp_48, MDigit)):  #318 (line in Coconut source)
                    _coconut_match_temp_49 = _coconut_match_data_fields(_coconut_match_temp_47, MDigit, 'MDigit', 2)  #318 (line in Coconut source)
                    _coconut_match_temp_50 = _coconut_match_data_fields(_coconut_match_temp_48, MDigit, 'MDigit', 2)  #318 (line in Coconut source)
                    if (_coconut_match_temp_49 is not None) and (_coconut_match_temp_50 is not None):  #318 (line in Coconut source)
                        _coconut_match_set_name_a = _coconut_match_temp_49[0]  #318 (line in Coconut source)
                        _coconut_match_set_name_b = _coconut_match_temp_50[0]  #318 (line in Coconut source)
                        if not _coconut_match_kwargs:  #318 (line in Coconut source)
                            _coconut_match_check_6 = True  #318 (line in Coconut source)
            if _coconut_match_check_6:  #318 (line in Coconut source)
                a = _coconut_match_set_name_a  #318 (line in Coconut source)
                b = _coconut_match_set_name_b  #318 (line in Coconut source)

                return _coconut_tail_call_of(compare)(a, b)  #318 (line in Coconut source)

        if not _coconut_match_check_6:  #319 (line in Coconut source)
            if _coconut_match_args_len == 2:  #319 (line in Coconut source)
                _coconut_match_temp_51 = _coconut_match_args[0]  #319 (line in Coconut source)
                _coconut_match_temp_52 = _coconut_match_args[1]  #319 (line in Coconut source)
                if (_coconut.isinstance(_coconut_match_temp_51, MRev)) and (_coconut.isinstance(_coconut_match_temp_52, MRev)):  #319 (line in Coconut source)
                    _coconut_match_temp_53 = _coconut_match_data_fields(_coconut_match_temp_51, MRev, 'MRev', 2)  #319 (line in Coconut source)
                    _coconut_match_temp_54 = _coconut_match_data_fields(_coconut_match_temp_52, MRev, 'MRev', 2)  #319 (line in Coconut source)
                    if (_coconut_match_temp_53 is not None) and (_coconut_match_temp_54 is not None):  #319 (line in Coconut source)
                        _coconut_match_set_name_a = _coconut_match_temp_53[0]  #319 (line in Coconut source)
                        _coconut_match_set_name_b = _coconut_match_temp_54[0]  #319 (line in Coconut source)
                        if not _coconut_match_kwargs:  #319 (line in Coconut source)
                            _coconut_match_check_6 = True  #319 (line in Coconut source)
            if _coconut_match_check_6:  #319 (line in Coconut source)
                a = _coconut_match_set_name_a  #319 (line in Coconut source)
                b = _coconut_match_set_name_b  #319 (line in Coconut source)

                return _coconut_tail_call_of(compare)(a, b)  #319 (line in Coconut source)

        if not _coconut_match_check_6:  #320 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("one" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("other" in _coconut_match_kwargs)):  #320 (line in Coconut source)
                _coconut_match_temp_55 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("one")  #320 (line in Coconut source)
                _coconut_match_temp_56 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("other")  #320 (line in Coconut source)
                _coconut_match_set_name_one = _coconut_match_temp_55  #320 (line in Coconut source)
                _coconut_match_set_name_other = _coconut_match_temp_56  #320 (line in Coconut source)
                if not _coconut_match_kwargs:  #320 (line in Coconut source)
                    _coconut_match_check_6 = True  #320 (line in Coconut source)
            if _coconut_match_check_6:  #320 (line in Coconut source)
                one = _coconut_match_set_name_one  #320 (line in Coconut source)
                other = _coconut_match_set_name_other  #320 (line in Coconut source)

                return _coconut_tail_call_of(compare)(one.text, other.text)  #320 (line in Coconut source)



        if _coconut_match_check_6 is False:  #316 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _mchunk_order', _coconut_match_args, _coconut_match_kwargs)  #316 (line in Coconut source)




@deriving(Read)  #323 (line in Coconut source)
@_coconut.class_named(_coconut_py_str('VSep'))  #324 (line in Coconut source)
class _coconut_union_VSep(_coconut.union_base):  #324 (line in Coconut source)
    """
    data VSep = VColon | VHyphen | VPlus | VUnder | VTilde
    -- what's between the parts of a Mess
    """  #328 (line in Coconut source)
    __slots__ = ()  #324 (line in Coconut source)
    if TYPE_CHECKING:  #324 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[VColon], _coconut.typing.Type[VHyphen], _coconut.typing.Type[VPlus], _coconut.typing.Type[VUnder], _coconut.typing.Type[VTilde]], ...]]'  #324 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_VSep]]'  #324 (line in Coconut source)
    else:  #324 (line in Coconut source)
        _coconut_union_variants = ('VColon', 'VHyphen', 'VPlus', 'VUnder', 'VTilde')  #324 (line in Coconut source)
class VColon(_coconut_union_VSep, _coconut.collections.namedtuple("VColon", ()), _coconut.union_variant):  #329 (line in Coconut source)
    __slots__ = ()  #329 (line in Coconut source)
    _coconut_is_data = True  #329 (line in Coconut source)
    __match_args__ = ()  #329 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #329 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #329 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #329 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #329 (line in Coconut source)
    def __eq__(self, other):  #329 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #329 (line in Coconut source)
    def __hash__(self):  #329 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #329 (line in Coconut source)
    if not TYPE_CHECKING:  #329 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #329 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #329 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #329 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #329 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #329 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #329 (line in Coconut source)

class VHyphen(_coconut_union_VSep, _coconut.collections.namedtuple("VHyphen", ()), _coconut.union_variant):  #330 (line in Coconut source)
    __slots__ = ()  #330 (line in Coconut source)
    _coconut_is_data = True  #330 (line in Coconut source)
    __match_args__ = ()  #330 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #330 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #330 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #330 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #330 (line in Coconut source)
    def __eq__(self, other):  #330 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #330 (line in Coconut source)
    def __hash__(self):  #330 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #330 (line in Coconut source)
    if not TYPE_CHECKING:  #330 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #330 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #330 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #330 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #330 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #330 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #330 (line in Coconut source)

class VPlus(_coconut_union_VSep, _coconut.collections.namedtuple("VPlus", ()), _coconut.union_variant):  #331 (line in Coconut source)
    __slots__ = ()  #331 (line in Coconut source)
    _coconut_is_data = True  #331 (line in Coconut source)
    __match_args__ = ()  #331 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #331 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #331 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #331 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #331 (line in Coconut source)
    def __eq__(self, other):  #331 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #331 (line in Coconut source)
    def __hash__(self):  #331 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #331 (line in Coconut source)
    if not TYPE_CHECKING:  #331 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #331 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #331 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #331 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #331 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #331 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #331 (line in Coconut source)

class VUnder(_coconut_union_VSep, _coconut.collections.namedtuple("VUnder", ()), _coconut.union_variant):  #332 (line in Coconut source)
    __slots__ = ()  #332 (line in Coconut source)
    _coconut_is_data = True  #332 (line in Coconut source)
    __match_args__ = ()  #332 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #332 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #332 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #332 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #332 (line in Coconut source)
    def __eq__(self, other):  #332 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #332 (line in Coconut source)
    def __hash__(self):  #332 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #332 (line in Coconut source)
    if not TYPE_CHECKING:  #332 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #332 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #332 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #332 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #332 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #332 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #332 (line in Coconut source)

class VTilde(_coconut_union_VSep, _coconut.collections.namedtuple("VTilde", ()), _coconut.union_variant):  #333 (line in Coconut source)
    __slots__ = ()  #333 (line in Coconut source)
    _coconut_is_data = True  #333 (line in Coconut source)
    __match_args__ = ()  #333 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #333 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #333 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #333 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #333 (line in Coconut source)
    def __eq__(self, other):  #333 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #333 (line in Coconut source)
    def __hash__(self):  #333 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #333 (line in Coconut source)
    if not TYPE_CHECKING:  #333 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #333 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #333 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #333 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #333 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #333 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #333 (line in Coconut source)



if TYPE_CHECKING:  #324 (line in Coconut source)
    VSep: _coconut.typing.TypeAlias = VColon | VHyphen | VPlus | VUnder | VTilde  #324 (line in Coconut source)
else:  #324 (line in Coconut source)
    _coconut_union_VSep.__union_variants__ = (VColon, VHyphen, VPlus, VUnder, VTilde)  #324 (line in Coconut source)
    _coconut_union_VSep.__union__ = _coconut_union_VSep  #324 (line in Coconut source)
    VSep = _coconut_union_VSep  #324 (line in Coconut source)

_SEPARATORS: T.Mapping[str, VSep] = {  #336 (line in Coconut source)
    ":": VColon(), "-": VHyphen(), "+": VPlus(), "_": VUnder(), "~": VTilde()}  #337 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #336 (line in Coconut source)


@_ordered_by(lambda a, b: _mess_order(a, b))  #341 (line in Coconut source)
@deriving(Read)  #342 (line in Coconut source)
class Mess(_coconut.NamedTuple("Mess", [("chunks", 'T.Tuple[MChunk, ...]'), ("rest", 'Maybe[(_coconut.typing.Tuple[VSep, Mess])]')])):  #343 (line in Coconut source)
    """
    data Mess = Mess (NonEmpty MChunk) (Maybe (VSep, Mess))
    -- anything else
    """  #347 (line in Coconut source)

    __slots__ = ()  #343 (line in Coconut source)
    _coconut_is_data = True  #343 (line in Coconut source)
    __match_args__ = ('chunks', 'rest')  #343 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #343 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #343 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #343 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #343 (line in Coconut source)
    def __eq__(self, other):  #343 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #343 (line in Coconut source)
    def __hash__(self):  #343 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #343 (line in Coconut source)
    if not TYPE_CHECKING:  #343 (line in Coconut source)
        chunks: T.Tuple[MChunk, ...]  #343 (line in Coconut source)
        rest: Maybe[(_coconut.typing.Tuple[VSep, Mess])]  #343 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #343 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #343 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #343 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #343 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #343 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (chunks, rest,) = _coconut.data_field_getters(2)  #343 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #343 (line in Coconut source)
    def __new__(cls, chunks: T.Tuple[MChunk, ...], rest: Maybe[(_coconut.typing.Tuple[VSep, Mess])]=nothing):  #343 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (chunks, rest))  #343 (line in Coconut source)
    if not TYPE_CHECKING:  #343 (line in Coconut source)
        _coconut_data_defaults = {1: __new__.__defaults__[0]}  #343 (line in Coconut source)
        _field_defaults = {"rest": __new__.__defaults__[0]}  #343 (line in Coconut source)

    if TYPE_CHECKING:  #349 (line in Coconut source)
        @_coconut_tco  #349 (line in Coconut source)
        def __semanticPart__(self, part: str) -> T.Any:  #349 (line in Coconut source)

            if (part == "release" or part == "meta"):  #351 (line in Coconut source)
                return nothing  #351 (line in Coconut source)
            if part == "semantic":  #352 (line in Coconut source)
                _coconut_where_numbers_1 = [c.number for c in self.chunks[:3] if (_coconut.isinstance)(c, MDigit)]  #356 (line in Coconut source)
                return (Just((T.cast(T.Any, SemVer)(*_coconut_where_numbers_1), _coconut_base_compose(semverToVersion, (versionToMess, 0, False))))  #353 (line in Coconut source)
                    if len(_coconut_where_numbers_1) == 3 else nothing)  #354 (line in Coconut source)

            return _number_at(  #357 (line in Coconut source)
                self.chunks,  #358 (line in Coconut source)
                _PARTS.index(part),  #359 (line in Coconut source)
                MDigit,  #360 (line in Coconut source)
                (lambda chunks: self._replace(chunks=chunks)))  #361 (line in Coconut source)


    else:  #349 (line in Coconut source)
        @_coconut_tco  #349 (line in Coconut source)
        @_coconut_match_params('0 self, part', {"part": 'str', "return": 'T.Any'}, classdict=_coconut.locals())  #349 (line in Coconut source)
        def __semanticPart__(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #349 (line in Coconut source)

            _coconut_match_check_7 = False  # type: _coconut.bool  #349 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #349 (line in Coconut source)
            if _coconut_match_first_arg is not _coconut_sentinel:  #349 (line in Coconut source)
                _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #349 (line in Coconut source)
            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #349 (line in Coconut source)
            if not _coconut_match_check_7:  #351 (line in Coconut source)
                if _coconut_match_args_len == 2:  #351 (line in Coconut source)
                    _coconut_match_temp_57 = _coconut_match_args[1]  #351 (line in Coconut source)
                    if not _coconut_match_kwargs:  #351 (line in Coconut source)
                        _coconut_match_check_7 = True  #351 (line in Coconut source)
                if _coconut_match_check_7:  #351 (line in Coconut source)
                    _coconut_match_check_7 = False  #351 (line in Coconut source)
                    if not _coconut_match_check_7:  #351 (line in Coconut source)
                        if _coconut_match_temp_57 == "release":  #351 (line in Coconut source)
                            _coconut_match_check_7 = True  #351 (line in Coconut source)

                    if not _coconut_match_check_7:  #351 (line in Coconut source)
                        if _coconut_match_temp_57 == "meta":  #351 (line in Coconut source)
                            _coconut_match_check_7 = True  #351 (line in Coconut source)

                if _coconut_match_check_7:  #351 (line in Coconut source)

                    return nothing  #351 (line in Coconut source)

            if not _coconut_match_check_7:  #352 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("self" not in _coconut_match_kwargs):  #352 (line in Coconut source)
                    if _coconut_match_args[1] == "semantic":  #352 (line in Coconut source)
                        _coconut_match_set_name_self = _coconut_match_args[0]  #352 (line in Coconut source)
                        if not _coconut_match_kwargs:  #352 (line in Coconut source)
                            _coconut_match_check_7 = True  #352 (line in Coconut source)
                if _coconut_match_check_7:  #352 (line in Coconut source)
                    self = _coconut_match_set_name_self  #352 (line in Coconut source)

                    _coconut_where_numbers_1 = [c.number for c in self.chunks[:3] if (_coconut.isinstance)(c, MDigit)]  #356 (line in Coconut source)
                    if len(_coconut_where_numbers_1) == 3:  #354 (line in Coconut source)
                        return _coconut_tail_call_of(Just)((T.cast(T.Any, SemVer)(*_coconut_where_numbers_1), _coconut_base_compose(semverToVersion, (versionToMess, 0, False))))  #353 (line in Coconut source)
                    return nothing  #354 (line in Coconut source)


            if not _coconut_match_check_7:  #357 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("self" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("part" in _coconut_match_kwargs)):  #357 (line in Coconut source)
                    _coconut_match_temp_58 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("self")  #357 (line in Coconut source)
                    _coconut_match_temp_59 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("part")  #357 (line in Coconut source)
                    _coconut_match_set_name_self = _coconut_match_temp_58  #357 (line in Coconut source)
                    _coconut_match_set_name_part = _coconut_match_temp_59  #357 (line in Coconut source)
                    if not _coconut_match_kwargs:  #357 (line in Coconut source)
                        _coconut_match_check_7 = True  #357 (line in Coconut source)
                if _coconut_match_check_7:  #357 (line in Coconut source)
                    self = _coconut_match_set_name_self  #357 (line in Coconut source)
                    part = _coconut_match_set_name_part  #357 (line in Coconut source)

                    return _coconut_tail_call_of(_number_at)(  #357 (line in Coconut source)
                        self.chunks,  #358 (line in Coconut source)
                        _PARTS.index(part),  #359 (line in Coconut source)
                        MDigit,  #360 (line in Coconut source)
                        (lambda chunks: self._replace(chunks=chunks)))  #361 (line in Coconut source)



            if _coconut_match_check_7 is False:  #349 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def __semanticPart__', _coconut_match_args, _coconut_match_kwargs)  #349 (line in Coconut source)




    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('chunks', 'rest'))  #357 (line in Coconut source)

@_coconut_tco  #365 (line in Coconut source)
def _mess_order(a: Mess, b: Mess) -> Ordering:  #365 (line in Coconut source)
    if TYPE_CHECKING:  #366 (line in Coconut source)
        return _in_turn(compare, a.chunks, b.chunks) or _rest_order(a.rest, b.rest)  #366 (line in Coconut source)
    else:  #366 (line in Coconut source)
        _coconut_tail_operand_1 = _in_turn(compare, a.chunks, b.chunks)  #366 (line in Coconut source)
        if _coconut_tail_operand_1:  #366 (line in Coconut source)
            return _coconut_tail_operand_1  #366 (line in Coconut source)
        return _coconut_tail_call_of(_rest_order)(a.rest, b.rest)  #366 (line in Coconut source)



if not TYPE_CHECKING: _coconut_lazy_annotate_def(_mess_order)  #365 (line in Coconut source)


if TYPE_CHECKING:  #369 (line in Coconut source)
    @_coconut_tco  #369 (line in Coconut source)
    def _rest_order(one: Maybe[T.Any], other: Maybe[T.Any]) -> Ordering:  #369 (line in Coconut source)

        _coconut_case_fields_1 = _coconut_match_fields(None, Just, 'Just', 1)  # type: _coconut_matched_fields  #371 (line in Coconut source)
        _coconut_case_item_0 = one  #371 (line in Coconut source)
        _coconut_case_item_1 = other  #371 (line in Coconut source)
        if _coconut.bool():  #371 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_0, Just)  #371 (line in Coconut source)
            _coconut_case_item_2 = _coconut.data_fields_tuple(_coconut.fields_of(Just)(_coconut_case_item_0))[0]  #371 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_2, _coconut.abc.Sequence) and not _coconut.isinstance(_coconut_case_item_2, (_coconut.str, _coconut.bytes))  #371 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_2) == 2  #371 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_1, Just)  #371 (line in Coconut source)
            _coconut_case_item_3 = _coconut.data_fields_tuple(_coconut.fields_of(Just)(_coconut_case_item_1))[0]  #371 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_3, _coconut.abc.Sequence) and not _coconut.isinstance(_coconut_case_item_3, (_coconut.str, _coconut.bytes))  #371 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_3) == 2  #371 (line in Coconut source)
            a = _coconut_case_item_2[1]  # pyright: ignore[reportGeneralTypeIssues]  #371 (line in Coconut source)
            b = _coconut_case_item_3[1]  # pyright: ignore[reportGeneralTypeIssues]  #371 (line in Coconut source)
            return compare(a, b)  #371 (line in Coconut source)
        return compare(one != nothing, other != nothing)  #372 (line in Coconut source)


else:  #369 (line in Coconut source)
    @_coconut_tco  #369 (line in Coconut source)
    @_coconut_match_params('0 one, other', {"one": 'Maybe[T.Any]', "other": 'Maybe[T.Any]', "return": 'Ordering'})  #369 (line in Coconut source)
    def _rest_order(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #369 (line in Coconut source)

        _coconut_match_check_8 = False  # type: _coconut.bool  #369 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #369 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #369 (line in Coconut source)
        if not _coconut_match_check_8:  #371 (line in Coconut source)
            if _coconut_match_args_len == 2:  #371 (line in Coconut source)
                _coconut_match_temp_60 = _coconut_match_args[0]  #371 (line in Coconut source)
                _coconut_match_temp_61 = _coconut_match_args[1]  #371 (line in Coconut source)
                if (_coconut.isinstance(_coconut_match_temp_60, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just))) and (_coconut.isinstance(_coconut_match_temp_61, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just))):  #371 (line in Coconut source)
                    _coconut_match_temp_62 = _coconut_match_fields(_coconut_match_temp_60, Just, 'Just', 1)  # type: _coconut_matched_fields  #371 (line in Coconut source)
                    _coconut_match_temp_63 = _coconut_match_fields(_coconut_match_temp_61, Just, 'Just', 1)  # type: _coconut_matched_fields  #371 (line in Coconut source)
                    if (_coconut_match_temp_62 is not None) and (_coconut_match_temp_63 is not None):  #371 (line in Coconut source)
                        _coconut_match_temp_64 = _coconut_match_temp_62[0]  #371 (line in Coconut source)
                        _coconut_match_temp_65 = _coconut_match_temp_63[0]  #371 (line in Coconut source)
                        if ((_coconut.isinstance(_coconut_match_temp_64, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_64, _coconut.list) or _coconut.isinstance(_coconut_match_temp_64, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_64, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_64) == 2) and ((_coconut.isinstance(_coconut_match_temp_65, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_65, _coconut.list) or _coconut.isinstance(_coconut_match_temp_65, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_65, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_65) == 2):  #371 (line in Coconut source)
                            _coconut_match_set_name_a = _coconut_match_temp_64[1]  #371 (line in Coconut source)
                            _coconut_match_set_name_b = _coconut_match_temp_65[1]  #371 (line in Coconut source)
                            if not _coconut_match_kwargs:  #371 (line in Coconut source)
                                _coconut_match_check_8 = True  #371 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_62 is None:  #371 (line in Coconut source)
                        _coconut_match_check_8 = None  #371 (line in Coconut source)
                        _coconut_match_left_out_1 = (_coconut_match_temp_60, Just, 'Just', 1, ())  #371 (line in Coconut source)
            if _coconut_match_check_8:  #371 (line in Coconut source)
                a = _coconut_match_set_name_a  #371 (line in Coconut source)
                b = _coconut_match_set_name_b  #371 (line in Coconut source)
                if _coconut_match_check_8 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_64, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_64, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_64, _coconut.str_like_types) or not (_coconut.isinstance(_coconut_match_temp_65, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_65, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_65, _coconut.str_like_types)):  #371 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case(Just((_, a)), Just((_, b)))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #371 (line in Coconut source)

                return _coconut_tail_call_of(compare)(a, b)  #371 (line in Coconut source)

        if not _coconut_match_check_8:  #372 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("one" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("other" in _coconut_match_kwargs)):  #372 (line in Coconut source)
                _coconut_match_temp_66 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("one")  #372 (line in Coconut source)
                _coconut_match_temp_67 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("other")  #372 (line in Coconut source)
                _coconut_match_set_name_one = _coconut_match_temp_66  #372 (line in Coconut source)
                _coconut_match_set_name_other = _coconut_match_temp_67  #372 (line in Coconut source)
                if not _coconut_match_kwargs:  #372 (line in Coconut source)
                    _coconut_match_check_8 = True  #372 (line in Coconut source)
            if _coconut_match_check_8:  #372 (line in Coconut source)
                one = _coconut_match_set_name_one  #372 (line in Coconut source)
                other = _coconut_match_set_name_other  #372 (line in Coconut source)

                return _coconut_tail_call_of(compare)(one != nothing, other != nothing)  #372 (line in Coconut source)



        if not _coconut_match_check_8:  #369 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _rest_order', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_8 is None and _coconut_match_left_out_1)  #369 (line in Coconut source)




@_ordered_by(lambda a, b: _versioning_order(a, b))  #375 (line in Coconut source)
@deriving(Read)  #376 (line in Coconut source)
@_coconut.class_named(_coconut_py_str('Versioning'))  #377 (line in Coconut source)
class _coconut_union_Versioning(_coconut.union_base):  #377 (line in Coconut source)
    """
    data Versioning = Ideal SemVer | General Version | Complex Mess
    -- a version of any kind, which can be compared with any other
    """  #381 (line in Coconut source)
    __slots__ = ()  #377 (line in Coconut source)
    if TYPE_CHECKING:  #377 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[Ideal], _coconut.typing.Type[General], _coconut.typing.Type[Complex]], ...]]'  #377 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_Versioning]]'  #377 (line in Coconut source)
    else:  #377 (line in Coconut source)
        _coconut_union_variants = ('Ideal', 'General', 'Complex')  #377 (line in Coconut source)

    @_coconut_tco  #387 (line in Coconut source)
    def __semanticPart__(self: Versioning, part: str) -> T.Any:  # pyright: ignore[reportGeneralTypeIssues]  #387 (line in Coconut source)
        if TYPE_CHECKING:  #388 (line in Coconut source)
            _coconut_lambda_3 = (lambda _coconut_lambda_arg_0: ([((x, _coconut_base_compose(put, (type(self), 0, False)))) for [x, put] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #389 (line in Coconut source)
        else:  #388 (line in Coconut source)
            @_coconut_match_params('1 _coconut_match_arg_0')  #388 (line in Coconut source)
            def _coconut_lambda_3(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #388 (line in Coconut source)
                if TYPE_CHECKING:  #388 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut.unmatched  #388 (line in Coconut source)
                    _coconut_match_set_name_put = _coconut.unmatched  #388 (line in Coconut source)
                    x = _coconut.unmatched  #389 (line in Coconut source)
                    put = _coconut.unmatched  #389 (line in Coconut source)
                _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #388 (line in Coconut source)
                if not TYPE_CHECKING and (_coconut_match_first_arg is not _coconut_sentinel):  #388 (line in Coconut source)
                    _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #388 (line in Coconut source)
                _coconut_match_args_len = _coconut.len(_coconut_match_args)  #388 (line in Coconut source)
                if not (_coconut_match_args_len == 1):  #388 (line in Coconut source)
                    raise _coconut_FunctionMatchError('def ((x, put))', _coconut_match_args, _coconut_match_kwargs)  #388 (line in Coconut source)
                _coconut_match_temp_68 = _coconut_match_args[0]  #388 (line in Coconut source)
                if not (((_coconut.isinstance(_coconut_match_temp_68, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_68, _coconut.list) or _coconut.isinstance(_coconut_match_temp_68, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_68, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_68) == 2)):  #388 (line in Coconut source)
                    raise _coconut_FunctionMatchError('def ((x, put))', _coconut_match_args, _coconut_match_kwargs)  #388 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_68[0]  #388 (line in Coconut source)
                _coconut_match_set_name_put = _coconut_match_temp_68[1]  #388 (line in Coconut source)
                if _coconut_match_kwargs:  #388 (line in Coconut source)
                    raise _coconut_FunctionMatchError('def ((x, put))', _coconut_match_args, _coconut_match_kwargs)  #388 (line in Coconut source)
                x = _coconut_match_set_name_x  #388 (line in Coconut source)
                put = _coconut_match_set_name_put  #388 (line in Coconut source)
                if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_68, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_68, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_68, _coconut.str_like_types)):  #388 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def ((x, put))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #388 (line in Coconut source)
                return (x, _coconut_base_compose(put, (type(self), 0, False)))  #389 (line in Coconut source)

        return _coconut_tail_call_of(fmap)(  #388 (line in Coconut source)
            (((lambda _coconut_lambda_arg_0: ([((x, _coconut_base_compose(put, (type(self), 0, False)))) for [x, put] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_3)),  #389 (line in Coconut source)
            T.cast(T.Any, self).version.__semanticPart__(part))  #390 (line in Coconut source)

    # (for Pyright: _ordered_by replaces them)

    def __lt__(self: Versioning, other: Versioning) -> bool:  # pyright: ignore[reportGeneralTypeIssues]  #394 (line in Coconut source)
        return compare(self, other) is lt  #394 (line in Coconut source)

    def __le__(self: Versioning, other: Versioning) -> bool:  # pyright: ignore[reportGeneralTypeIssues]  #395 (line in Coconut source)
        return compare(self, other) is not gt  #395 (line in Coconut source)

    def __gt__(self: Versioning, other: Versioning) -> bool:  # pyright: ignore[reportGeneralTypeIssues]  #396 (line in Coconut source)
        return compare(self, other) is gt  #396 (line in Coconut source)

    def __ge__(self: Versioning, other: Versioning) -> bool:  # pyright: ignore[reportGeneralTypeIssues]  #397 (line in Coconut source)
        return compare(self, other) is not lt  #397 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #377 (line in Coconut source)
if TYPE_CHECKING:  #382 (line in Coconut source)
    class _coconut_data_fields_Ideal(_coconut.data_own.lt, _coconut.data_own.le, _coconut.data_own.gt, _coconut.data_own.ge, _coconut.NamedTuple("Ideal", [("version", 'SemVer')])):  #382 (line in Coconut source)
        pass  #382 (line in Coconut source)
else:  #382 (line in Coconut source)
    _coconut_data_fields_Ideal = _coconut.NamedTuple("Ideal", [("version", 'SemVer')])  #382 (line in Coconut source)
class Ideal(_coconut_union_Versioning, _coconut_data_fields_Ideal, _coconut.union_variant):  #382 (line in Coconut source)
    __slots__ = ()  #382 (line in Coconut source)
    _coconut_is_data = True  #382 (line in Coconut source)
    __match_args__ = ('version',)  #382 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #382 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #382 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #382 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #382 (line in Coconut source)
    def __eq__(self, other):  #382 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #382 (line in Coconut source)
    def __hash__(self):  #382 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #382 (line in Coconut source)
    if not TYPE_CHECKING:  #382 (line in Coconut source)
        version: SemVer  #382 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #382 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #382 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #382 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #382 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #382 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (version,) = _coconut.data_field_getters(1)  #382 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #382 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('version',))  #382 (line in Coconut source)
if TYPE_CHECKING:  #383 (line in Coconut source)
    class _coconut_data_fields_General(_coconut.data_own.lt, _coconut.data_own.le, _coconut.data_own.gt, _coconut.data_own.ge, _coconut.NamedTuple("General", [("version", 'Version')])):  #383 (line in Coconut source)
        pass  #383 (line in Coconut source)
else:  #383 (line in Coconut source)
    _coconut_data_fields_General = _coconut.NamedTuple("General", [("version", 'Version')])  #383 (line in Coconut source)
class General(_coconut_union_Versioning, _coconut_data_fields_General, _coconut.union_variant):  #383 (line in Coconut source)
    __slots__ = ()  #383 (line in Coconut source)
    _coconut_is_data = True  #383 (line in Coconut source)
    __match_args__ = ('version',)  #383 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #383 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #383 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #383 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #383 (line in Coconut source)
    def __eq__(self, other):  #383 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #383 (line in Coconut source)
    def __hash__(self):  #383 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #383 (line in Coconut source)
    if not TYPE_CHECKING:  #383 (line in Coconut source)
        version: Version  #383 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #383 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #383 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #383 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #383 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #383 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (version,) = _coconut.data_field_getters(1)  #383 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #383 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('version',))  #383 (line in Coconut source)
if TYPE_CHECKING:  #384 (line in Coconut source)
    class _coconut_data_fields_Complex(_coconut.data_own.lt, _coconut.data_own.le, _coconut.data_own.gt, _coconut.data_own.ge, _coconut.NamedTuple("Complex", [("version", 'Mess')])):  #384 (line in Coconut source)
        pass  #384 (line in Coconut source)
else:  #384 (line in Coconut source)
    _coconut_data_fields_Complex = _coconut.NamedTuple("Complex", [("version", 'Mess')])  #384 (line in Coconut source)
class Complex(_coconut_union_Versioning, _coconut_data_fields_Complex, _coconut.union_variant):  #384 (line in Coconut source)
    __slots__ = ()  #384 (line in Coconut source)
    _coconut_is_data = True  #384 (line in Coconut source)
    __match_args__ = ('version',)  #384 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #384 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #384 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #384 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #384 (line in Coconut source)
    def __eq__(self, other):  #384 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #384 (line in Coconut source)
    def __hash__(self):  #384 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #384 (line in Coconut source)
    if not TYPE_CHECKING:  #384 (line in Coconut source)
        version: Mess  #384 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #384 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #384 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #384 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #384 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #384 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (version,) = _coconut.data_field_getters(1)  #384 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #384 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('version',))  #384 (line in Coconut source)

if TYPE_CHECKING:  #377 (line in Coconut source)
    Versioning: _coconut.typing.TypeAlias = Ideal | General | Complex  #377 (line in Coconut source)
else:  #377 (line in Coconut source)
    _coconut_union_Versioning.__union_variants__ = (Ideal, General, Complex)  #377 (line in Coconut source)
    _coconut_union_Versioning.__union__ = _coconut_union_Versioning  #377 (line in Coconut source)
    Versioning = _coconut_union_Versioning  #377 (line in Coconut source)

if TYPE_CHECKING:  #400 (line in Coconut source)
    @_coconut_tco  #400 (line in Coconut source)
    def _versioning_order(one: Versioning, other: Versioning) -> Ordering:  #400 (line in Coconut source)

        if _coconut.isinstance(one, Ideal) and _coconut.isinstance(other, Ideal):  #402 (line in Coconut source)
            _coconut_case_a_7 = one.version  #402 (line in Coconut source)
            _coconut_case_b_7 = other.version  #402 (line in Coconut source)
            return compare(_coconut_case_a_7, _coconut_case_b_7)  #402 (line in Coconut source)
        if _coconut.isinstance(one, General) and _coconut.isinstance(other, General):  #403 (line in Coconut source)
            _coconut_case_a_8 = one.version  #403 (line in Coconut source)
            _coconut_case_b_8 = other.version  #403 (line in Coconut source)
            return compare(_coconut_case_a_8, _coconut_case_b_8)  #403 (line in Coconut source)
        if _coconut.isinstance(one, Complex) and _coconut.isinstance(other, Complex):  #404 (line in Coconut source)
            _coconut_case_a_9 = one.version  #404 (line in Coconut source)
            _coconut_case_b_9 = other.version  #404 (line in Coconut source)
            return compare(_coconut_case_a_9, _coconut_case_b_9)  #404 (line in Coconut source)
        if _coconut.isinstance(one, Ideal) and _coconut.isinstance(other, General):  #405 (line in Coconut source)
            _coconut_case_a_10 = one.version  #405 (line in Coconut source)
            _coconut_case_b_10 = other.version  #405 (line in Coconut source)
            return _semver_and_version(_coconut_case_a_10, _coconut_case_b_10)  #405 (line in Coconut source)
        if _coconut.isinstance(one, Ideal) and _coconut.isinstance(other, Complex):  #406 (line in Coconut source)
            _coconut_case_a_11 = one.version  #406 (line in Coconut source)
            _coconut_case_b_11 = other.version  #406 (line in Coconut source)
            return _semver_and_mess(_coconut_case_a_11, _coconut_case_b_11)  #406 (line in Coconut source)
        if _coconut.isinstance(one, General) and _coconut.isinstance(other, Complex):  #407 (line in Coconut source)
            _coconut_case_a_12 = one.version  #407 (line in Coconut source)
            _coconut_case_b_12 = other.version  #407 (line in Coconut source)
            return compare(versionToMess(_coconut_case_a_12), _coconut_case_b_12)  #407 (line in Coconut source)
        _coconut_case_one_2 = _coconut_case_other_2 = _coconut_sentinel  #408 (line in Coconut source)
        return _opposite(_versioning_order(_coconut_case_other_2, _coconut_case_one_2))  #408 (line in Coconut source)


else:  #400 (line in Coconut source)
    @_coconut_tco  #400 (line in Coconut source)
    @_coconut_match_params('0 one, other', {"one": 'Versioning', "other": 'Versioning', "return": 'Ordering'})  #400 (line in Coconut source)
    def _versioning_order(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #400 (line in Coconut source)

        _coconut_match_check_9 = False  # type: _coconut.bool  #400 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #400 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #400 (line in Coconut source)
        if not _coconut_match_check_9:  #402 (line in Coconut source)
            if not TYPE_CHECKING:  #402 (line in Coconut source)
                _coconut_case_fact_2 = (_coconut.isinstance(_coconut_match_args[0], Ideal)) if _coconut_match_args_len == 2 else False  #402 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_2:  #402 (line in Coconut source)
                if _coconut_match_args_len == 2:  #402 (line in Coconut source)
                    _coconut_match_temp_69 = _coconut_match_args[0]  #402 (line in Coconut source)
                    _coconut_match_temp_70 = _coconut_match_args[1]  #402 (line in Coconut source)
                    if ((not TYPE_CHECKING or _coconut.isinstance(_coconut_match_temp_69, Ideal))) and (_coconut.isinstance(_coconut_match_temp_70, Ideal)):  #402 (line in Coconut source)
                        _coconut_match_temp_71 = _coconut_match_data_fields(_coconut_match_temp_69, Ideal, 'Ideal', 1)  #402 (line in Coconut source)
                        _coconut_match_temp_72 = _coconut_match_data_fields(_coconut_match_temp_70, Ideal, 'Ideal', 1)  #402 (line in Coconut source)
                        if (_coconut_match_temp_71 is not None) and (_coconut_match_temp_72 is not None):  #402 (line in Coconut source)
                            _coconut_match_set_name_a = _coconut_match_temp_71[0]  #402 (line in Coconut source)
                            _coconut_match_set_name_b = _coconut_match_temp_72[0]  #402 (line in Coconut source)
                            if not _coconut_match_kwargs:  #402 (line in Coconut source)
                                _coconut_match_check_9 = True  #402 (line in Coconut source)
                if _coconut_match_check_9:  #402 (line in Coconut source)
                    a = _coconut_match_set_name_a  #402 (line in Coconut source)
                    b = _coconut_match_set_name_b  #402 (line in Coconut source)

                    return _coconut_tail_call_of(compare)(a, b)  #402 (line in Coconut source)

        if not _coconut_match_check_9:  #403 (line in Coconut source)
            if not TYPE_CHECKING:  #403 (line in Coconut source)
                _coconut_case_fact_3 = (_coconut.isinstance(_coconut_match_args[0], General)) if _coconut_match_args_len == 2 else False  #403 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_3:  #403 (line in Coconut source)
                if _coconut_match_args_len == 2:  #403 (line in Coconut source)
                    _coconut_match_temp_73 = _coconut_match_args[0]  #403 (line in Coconut source)
                    _coconut_match_temp_74 = _coconut_match_args[1]  #403 (line in Coconut source)
                    if ((not TYPE_CHECKING or _coconut.isinstance(_coconut_match_temp_73, General))) and (_coconut.isinstance(_coconut_match_temp_74, General)):  #403 (line in Coconut source)
                        _coconut_match_temp_75 = _coconut_match_data_fields(_coconut_match_temp_73, General, 'General', 1)  #403 (line in Coconut source)
                        _coconut_match_temp_76 = _coconut_match_data_fields(_coconut_match_temp_74, General, 'General', 1)  #403 (line in Coconut source)
                        if (_coconut_match_temp_75 is not None) and (_coconut_match_temp_76 is not None):  #403 (line in Coconut source)
                            _coconut_match_set_name_a = _coconut_match_temp_75[0]  #403 (line in Coconut source)
                            _coconut_match_set_name_b = _coconut_match_temp_76[0]  #403 (line in Coconut source)
                            if not _coconut_match_kwargs:  #403 (line in Coconut source)
                                _coconut_match_check_9 = True  #403 (line in Coconut source)
                if _coconut_match_check_9:  #403 (line in Coconut source)
                    a = _coconut_match_set_name_a  #403 (line in Coconut source)
                    b = _coconut_match_set_name_b  #403 (line in Coconut source)

                    return _coconut_tail_call_of(compare)(a, b)  #403 (line in Coconut source)

        if not _coconut_match_check_9:  #404 (line in Coconut source)
            if _coconut_match_args_len == 2:  #404 (line in Coconut source)
                _coconut_match_temp_77 = _coconut_match_args[0]  #404 (line in Coconut source)
                _coconut_match_temp_78 = _coconut_match_args[1]  #404 (line in Coconut source)
                if (_coconut.isinstance(_coconut_match_temp_77, Complex)) and (_coconut.isinstance(_coconut_match_temp_78, Complex)):  #404 (line in Coconut source)
                    _coconut_match_temp_79 = _coconut_match_data_fields(_coconut_match_temp_77, Complex, 'Complex', 1)  #404 (line in Coconut source)
                    _coconut_match_temp_80 = _coconut_match_data_fields(_coconut_match_temp_78, Complex, 'Complex', 1)  #404 (line in Coconut source)
                    if (_coconut_match_temp_79 is not None) and (_coconut_match_temp_80 is not None):  #404 (line in Coconut source)
                        _coconut_match_set_name_a = _coconut_match_temp_79[0]  #404 (line in Coconut source)
                        _coconut_match_set_name_b = _coconut_match_temp_80[0]  #404 (line in Coconut source)
                        if not _coconut_match_kwargs:  #404 (line in Coconut source)
                            _coconut_match_check_9 = True  #404 (line in Coconut source)
            if _coconut_match_check_9:  #404 (line in Coconut source)
                a = _coconut_match_set_name_a  #404 (line in Coconut source)
                b = _coconut_match_set_name_b  #404 (line in Coconut source)

                return _coconut_tail_call_of(compare)(a, b)  #404 (line in Coconut source)

        if not _coconut_match_check_9:  #405 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_2:  #405 (line in Coconut source)
                if _coconut_match_args_len == 2:  #405 (line in Coconut source)
                    _coconut_match_temp_81 = _coconut_match_args[0]  #405 (line in Coconut source)
                    _coconut_match_temp_82 = _coconut_match_args[1]  #405 (line in Coconut source)
                    if ((not TYPE_CHECKING or _coconut.isinstance(_coconut_match_temp_81, Ideal))) and (_coconut.isinstance(_coconut_match_temp_82, General)):  #405 (line in Coconut source)
                        _coconut_match_temp_83 = _coconut_match_data_fields(_coconut_match_temp_81, Ideal, 'Ideal', 1)  #405 (line in Coconut source)
                        _coconut_match_temp_84 = _coconut_match_data_fields(_coconut_match_temp_82, General, 'General', 1)  #405 (line in Coconut source)
                        if (_coconut_match_temp_83 is not None) and (_coconut_match_temp_84 is not None):  #405 (line in Coconut source)
                            _coconut_match_set_name_a = _coconut_match_temp_83[0]  #405 (line in Coconut source)
                            _coconut_match_set_name_b = _coconut_match_temp_84[0]  #405 (line in Coconut source)
                            if not _coconut_match_kwargs:  #405 (line in Coconut source)
                                _coconut_match_check_9 = True  #405 (line in Coconut source)
                if _coconut_match_check_9:  #405 (line in Coconut source)
                    a = _coconut_match_set_name_a  #405 (line in Coconut source)
                    b = _coconut_match_set_name_b  #405 (line in Coconut source)

                    return _coconut_tail_call_of(_semver_and_version)(a, b)  #405 (line in Coconut source)

        if not _coconut_match_check_9:  #406 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_2:  #406 (line in Coconut source)
                if _coconut_match_args_len == 2:  #406 (line in Coconut source)
                    _coconut_match_temp_85 = _coconut_match_args[0]  #406 (line in Coconut source)
                    _coconut_match_temp_86 = _coconut_match_args[1]  #406 (line in Coconut source)
                    if ((not TYPE_CHECKING or _coconut.isinstance(_coconut_match_temp_85, Ideal))) and (_coconut.isinstance(_coconut_match_temp_86, Complex)):  #406 (line in Coconut source)
                        _coconut_match_temp_87 = _coconut_match_data_fields(_coconut_match_temp_85, Ideal, 'Ideal', 1)  #406 (line in Coconut source)
                        _coconut_match_temp_88 = _coconut_match_data_fields(_coconut_match_temp_86, Complex, 'Complex', 1)  #406 (line in Coconut source)
                        if (_coconut_match_temp_87 is not None) and (_coconut_match_temp_88 is not None):  #406 (line in Coconut source)
                            _coconut_match_set_name_a = _coconut_match_temp_87[0]  #406 (line in Coconut source)
                            _coconut_match_set_name_b = _coconut_match_temp_88[0]  #406 (line in Coconut source)
                            if not _coconut_match_kwargs:  #406 (line in Coconut source)
                                _coconut_match_check_9 = True  #406 (line in Coconut source)
                if _coconut_match_check_9:  #406 (line in Coconut source)
                    a = _coconut_match_set_name_a  #406 (line in Coconut source)
                    b = _coconut_match_set_name_b  #406 (line in Coconut source)

                    return _coconut_tail_call_of(_semver_and_mess)(a, b)  #406 (line in Coconut source)

        if not _coconut_match_check_9:  #407 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_3:  #407 (line in Coconut source)
                if _coconut_match_args_len == 2:  #407 (line in Coconut source)
                    _coconut_match_temp_89 = _coconut_match_args[0]  #407 (line in Coconut source)
                    _coconut_match_temp_90 = _coconut_match_args[1]  #407 (line in Coconut source)
                    if ((not TYPE_CHECKING or _coconut.isinstance(_coconut_match_temp_89, General))) and (_coconut.isinstance(_coconut_match_temp_90, Complex)):  #407 (line in Coconut source)
                        _coconut_match_temp_91 = _coconut_match_data_fields(_coconut_match_temp_89, General, 'General', 1)  #407 (line in Coconut source)
                        _coconut_match_temp_92 = _coconut_match_data_fields(_coconut_match_temp_90, Complex, 'Complex', 1)  #407 (line in Coconut source)
                        if (_coconut_match_temp_91 is not None) and (_coconut_match_temp_92 is not None):  #407 (line in Coconut source)
                            _coconut_match_set_name_a = _coconut_match_temp_91[0]  #407 (line in Coconut source)
                            _coconut_match_set_name_b = _coconut_match_temp_92[0]  #407 (line in Coconut source)
                            if not _coconut_match_kwargs:  #407 (line in Coconut source)
                                _coconut_match_check_9 = True  #407 (line in Coconut source)
                if _coconut_match_check_9:  #407 (line in Coconut source)
                    a = _coconut_match_set_name_a  #407 (line in Coconut source)
                    b = _coconut_match_set_name_b  #407 (line in Coconut source)

                    return _coconut_tail_call_of(compare)(versionToMess(a), b)  #407 (line in Coconut source)

        if not _coconut_match_check_9:  #408 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("one" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("other" in _coconut_match_kwargs)):  #408 (line in Coconut source)
                _coconut_match_temp_93 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("one")  #408 (line in Coconut source)
                _coconut_match_temp_94 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("other")  #408 (line in Coconut source)
                _coconut_match_set_name_one = _coconut_match_temp_93  #408 (line in Coconut source)
                _coconut_match_set_name_other = _coconut_match_temp_94  #408 (line in Coconut source)
                if not _coconut_match_kwargs:  #408 (line in Coconut source)
                    _coconut_match_check_9 = True  #408 (line in Coconut source)
            if _coconut_match_check_9:  #408 (line in Coconut source)
                one = _coconut_match_set_name_one  #408 (line in Coconut source)
                other = _coconut_match_set_name_other  #408 (line in Coconut source)

                return _coconut_tail_call_of(_opposite)(_versioning_order(other, one))  #408 (line in Coconut source)



        if _coconut_match_check_9 is False:  #400 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _versioning_order', _coconut_match_args, _coconut_match_kwargs)  #400 (line in Coconut source)




if TYPE_CHECKING:  #411 (line in Coconut source)
    def _opposite(ordering: Ordering) -> Ordering:  #411 (line in Coconut source)

        if _coconut.bool():  #413 (line in Coconut source)
            return gt  #413 (line in Coconut source)
        if _coconut.bool():  #414 (line in Coconut source)
            return lt  #414 (line in Coconut source)
        return eq  #415 (line in Coconut source)


else:  #411 (line in Coconut source)
    @_coconut_match_params('1 ordering', {"ordering": 'Ordering', "return": 'Ordering'})  #411 (line in Coconut source)
    def _opposite(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #411 (line in Coconut source)

        _coconut_match_check_10 = False  # type: _coconut.bool  #411 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #411 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #411 (line in Coconut source)
        if not _coconut_match_check_10:  #413 (line in Coconut source)
            if _coconut_match_args_len == 1:  #413 (line in Coconut source)
                if _coconut_match_args[0] == lt:  #413 (line in Coconut source)
                    if not _coconut_match_kwargs:  #413 (line in Coconut source)
                        _coconut_match_check_10 = True  #413 (line in Coconut source)
            if _coconut_match_check_10:  #413 (line in Coconut source)

                return gt  #413 (line in Coconut source)

        if not _coconut_match_check_10:  #414 (line in Coconut source)
            if _coconut_match_args_len == 1:  #414 (line in Coconut source)
                if _coconut_match_args[0] == gt:  #414 (line in Coconut source)
                    if not _coconut_match_kwargs:  #414 (line in Coconut source)
                        _coconut_match_check_10 = True  #414 (line in Coconut source)
            if _coconut_match_check_10:  #414 (line in Coconut source)

                return lt  #414 (line in Coconut source)

        if not _coconut_match_check_10:  #415 (line in Coconut source)
            if _coconut_match_args_len == 1:  #415 (line in Coconut source)
                if not _coconut_match_kwargs:  #415 (line in Coconut source)
                    _coconut_match_check_10 = True  #415 (line in Coconut source)
            if _coconut_match_check_10:  #415 (line in Coconut source)

                return eq  #415 (line in Coconut source)



        if _coconut_match_check_10 is False:  #411 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _opposite', _coconut_match_args, _coconut_match_kwargs)  #411 (line in Coconut source)




@_coconut_tco  #418 (line in Coconut source)
def _semver_and_version(v: SemVer, other: Version) -> Ordering:  #418 (line in Coconut source)
    _coconut_where_chunks_0: T.Any = other.chunks.chunks  #426 (line in Coconut source)
    _coconut_where_numbers_2 = (map)(singleDigitLenient, _coconut_where_chunks_0[:3])  #427 (line in Coconut source)


    if fromMaybe(0, other.epoch) > 0:  #419 (line in Coconut source)
        return lt  #419 (line in Coconut source)
    if TYPE_CHECKING:  #419 (line in Coconut source)
        return (next(filter(bool, map(_or_greater, _semver_key(v), _coconut_where_numbers_2)), eq)  #420 (line in Coconut source)
            or (gt if len(_coconut_where_chunks_0) < 3 else eq)  #421 (line in Coconut source)
            or (compare(v.release, other.release) if len(_coconut_where_chunks_0) == 3 else (  #422 (line in Coconut source)
                gt if (_coconut.isinstance)(_coconut_where_chunks_0[3], Alphanum) else lt)))  #423 (line in Coconut source)
    else:  #420 (line in Coconut source)
        _coconut_tail_operand_2 = next(filter(bool, map(_or_greater, _semver_key(v), _coconut_where_numbers_2)), eq)  #420 (line in Coconut source)
        if _coconut_tail_operand_2:  #422 (line in Coconut source)
            return _coconut_tail_operand_2  #422 (line in Coconut source)
        if len(_coconut_where_chunks_0) < 3:  #422 (line in Coconut source)
            if gt:  #422 (line in Coconut source)
                return gt  #422 (line in Coconut source)
        else:  #422 (line in Coconut source)
            if eq:  #422 (line in Coconut source)
                return eq  #422 (line in Coconut source)
        if len(_coconut_where_chunks_0) == 3:  #422 (line in Coconut source)
            return _coconut_tail_call_of(compare)(v.release, other.release)  #422 (line in Coconut source)
        return (gt if (_coconut.isinstance)(_coconut_where_chunks_0[3], Alphanum) else lt)  #423 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_semver_and_version)  #418 (line in Coconut source)


@_coconut_tco  #430 (line in Coconut source)
def _or_greater(n: int, other: Maybe[int]) -> Ordering:  #430 (line in Coconut source)
    return _coconut_tail_call_of(maybe)(gt, _coconut_partial(compare, n), other)  #430 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_or_greater)  #430 (line in Coconut source)


@_coconut_tco  #433 (line in Coconut source)
def _semver_and_mess(v: SemVer, other: Mess) -> Ordering:  #433 (line in Coconut source)
    _coconut_where_whole_0 = compare(versionToMess(semverToVersion(v)), other)  #437 (line in Coconut source)

    @_coconut_tco  #439 (line in Coconut source)
    def _coconut_where__by_numbers_0(pairs: T.Any) -> Ordering:  #439 (line in Coconut source)
        while True:  #439 (line in Coconut source)
            if not pairs:  #440 (line in Coconut source)
                return _coconut_where_whole_0  #440 (line in Coconut source)
            if pairs[0][1] == nothing and len(pairs) == 1:  #441 (line in Coconut source)
                return _coconut_tail_call_of(_coconut_where__last_number_0)()  #441 (line in Coconut source)
            if pairs[0][1] == nothing:  #439 (line in Coconut source)
                return _coconut_where_whole_0  #439 (line in Coconut source)
            if TYPE_CHECKING:  #439 (line in Coconut source)
                return compare(pairs[0][0], pairs[0][1].x) or _coconut_where__by_numbers_0(pairs[1:])  #443 (line in Coconut source)
            else:  #443 (line in Coconut source)
                _coconut_tail_operand_3 = compare(pairs[0][0], pairs[0][1].x)  #443 (line in Coconut source)
                if _coconut_tail_operand_3:  #443 (line in Coconut source)
                    return _coconut_tail_operand_3  #443 (line in Coconut source)
                try:  #443 (line in Coconut source)
                    _coconut_tre_check_0 = _coconut_where__by_numbers_0 is _coconut_recursive_func_0  #443 (line in Coconut source)
                except _coconut.NameError:  #443 (line in Coconut source)
                    _coconut_tre_check_0 = False  #443 (line in Coconut source)
                if not TYPE_CHECKING and _coconut_tre_check_0:  #443 (line in Coconut source)
                    (pairs,) = (pairs[1:],)  #443 (line in Coconut source)
                    continue  #443 (line in Coconut source)
                else:  #443 (line in Coconut source)
                    return _coconut_tail_call_of(_coconut_where__by_numbers_0)(pairs[1:])  #443 (line in Coconut source)
            return None  #439 (line in Coconut source)

    _coconut_recursive_func_0 = _coconut_where__by_numbers_0  #439 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_where__by_numbers_0, None, lambda: {"T": lambda: T, "Ordering": lambda: Ordering})  #439 (line in Coconut source)


    @_coconut_tco  #446 (line in Coconut source)
    def _coconut_where__last_number_0() -> Ordering:  #446 (line in Coconut source)
        return _coconut_tail_call_of(maybe)(  #446 (line in Coconut source)
            _coconut_where_whole_0, (lambda n: compare(v.patch, n) or gt),  #448 (line in Coconut source)
            (maybe)(nothing, singleDigitLenient, messPatchChunk(other)))  #449 (line in Coconut source)


    if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_where__last_number_0, None, lambda: {"Ordering": lambda: Ordering})  #446 (line in Coconut source)


    return _coconut_tail_call_of(_coconut_where__by_numbers_0)(  #434 (line in Coconut source)
        list(zip(_semver_key(v), (f(other) for f in (messMajor, messMinor, messPatch)))))  #435 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_semver_and_mess)  #433 (line in Coconut source)


def isIdeal(v: Versioning) -> bool:  #453 (line in Coconut source)
    """
    isIdeal :: Versioning -> Bool
    """  #456 (line in Coconut source)
    return (_coconut.isinstance)(v, Ideal)  #457 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(isIdeal)  #453 (line in Coconut source)


def isGeneral(v: Versioning) -> bool:  #460 (line in Coconut source)
    """
    isGeneral :: Versioning -> Bool
    """  #463 (line in Coconut source)
    return (_coconut.isinstance)(v, General)  #464 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(isGeneral)  #460 (line in Coconut source)


def isComplex(v: Versioning) -> bool:  #467 (line in Coconut source)
    """
    isComplex :: Versioning -> Bool
    """  #470 (line in Coconut source)
    return (_coconut.isinstance)(v, Complex)  #471 (line in Coconut source)


# A Mess's numbers:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(isComplex)  #467 (line in Coconut source)


@_coconut_tco  #477 (line in Coconut source)
def _digit_at(i: int, m: Mess) -> Maybe[int]:  #477 (line in Coconut source)
    return _coconut_tail_call_of(listToMaybe)([c.number for c in m.chunks[i:i + 1] if (_coconut.isinstance)(c, MDigit)])  #478 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_digit_at)  #477 (line in Coconut source)


@_coconut_tco  #481 (line in Coconut source)
def messMajor(m: Mess) -> Maybe[int]:  #481 (line in Coconut source)
    """
    messMajor :: Mess -> Maybe Word
    """  #484 (line in Coconut source)
    return _coconut_tail_call_of(_digit_at)(0, m)  #485 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(messMajor)  #481 (line in Coconut source)


@_coconut_tco  #488 (line in Coconut source)
def messMinor(m: Mess) -> Maybe[int]:  #488 (line in Coconut source)
    """
    messMinor :: Mess -> Maybe Word
    """  #491 (line in Coconut source)
    return _coconut_tail_call_of(_digit_at)(1, m)  #492 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(messMinor)  #488 (line in Coconut source)


@_coconut_tco  #495 (line in Coconut source)
def messPatch(m: Mess) -> Maybe[int]:  #495 (line in Coconut source)
    """
    messPatch :: Mess -> Maybe Word
    """  #498 (line in Coconut source)
    return _coconut_tail_call_of(_digit_at)(2, m)  #499 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(messPatch)  #495 (line in Coconut source)


@_coconut_tco  #502 (line in Coconut source)
def messPatchChunk(m: Mess) -> Maybe[Chunk]:  #502 (line in Coconut source)
    """
    messPatchChunk :: Mess -> Maybe Chunk
    -- where the patch number would be, if it isn't just a number, such as rc2
    """  #506 (line in Coconut source)
    _coconut_where_third_0 = m.chunks[2:3]  #512 (line in Coconut source)


    # From one kind to another:


    if _coconut_where_third_0 and (_coconut.isinstance)(_coconut_where_third_0[0], MPlain):  #509 (line in Coconut source)
        return _coconut_tail_call_of(_result)(_chunk, _coconut_where_third_0[0].text)  #508 (line in Coconut source)
    return nothing  #510 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(messPatchChunk)  #502 (line in Coconut source)


@_coconut_tco  #518 (line in Coconut source)
def semverToVersion(v: SemVer) -> Version:  #518 (line in Coconut source)
    """
    semverToVersion :: SemVer -> Version
    """  #521 (line in Coconut source)
    return _coconut_tail_call_of(Version)(nothing, Chunks(tuple(map(Numeric, _semver_key(v)))), v.release, v.meta)  #522 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(semverToVersion)  #518 (line in Coconut source)


@_coconut_tco  #525 (line in Coconut source)
def versionToMess(v: Version) -> Mess:  #525 (line in Coconut source)
    """
    versionToMess :: Version -> Mess
    """  #528 (line in Coconut source)
    _coconut_where_without_0 = Mess(  #534 (line in Coconut source)
        _to_mchunks(v.chunks.chunks),  #535 (line in Coconut source)
        fmap((lambda r: (VHyphen(), Mess(_to_mchunks(r.chunks)))), v.release))  #536 (line in Coconut source)


    return _coconut_tail_call_of(maybe)(  #529 (line in Coconut source)
        _coconut_where_without_0, (lambda n: Mess((MDigit(n, str(n)),), Just((VColon(), _coconut_where_without_0)))),  #531 (line in Coconut source)
        v.epoch)  #532 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(versionToMess)  #525 (line in Coconut source)


def _to_mchunks(chunks: _coconut.typing.Sequence[Chunk]) -> T.Tuple[MChunk, ...]:  #540 (line in Coconut source)
    return tuple(map(_to_mchunk, chunks))  #540 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_to_mchunks)  #540 (line in Coconut source)


if TYPE_CHECKING:  #543 (line in Coconut source)
    def _to_mchunk(chunk: Chunk) -> MChunk:  #543 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_3() -> None:  #543 (line in Coconut source)
            if _coconut.isinstance(chunk, Numeric) or _coconut.isinstance(chunk, Alphanum):  #543 (line in Coconut source)
                pass  #543 (line in Coconut source)
            else:  #543 (line in Coconut source)
                _coconut.match_must_be_total(chunk)  #543 (line in Coconut source)
        if _coconut.isinstance(chunk, Numeric):  #545 (line in Coconut source)
            n = chunk.number  #545 (line in Coconut source)
            return MDigit(n, str(n))  #545 (line in Coconut source)
        if _coconut.isinstance(chunk, Alphanum):  #546 (line in Coconut source)
            s = chunk.text  #546 (line in Coconut source)
            return MPlain(s)  #546 (line in Coconut source)


        raise _coconut.NotImplementedError  #543 (line in Coconut source)
else:  #543 (line in Coconut source)
    @_coconut_match_params('1 chunk', {"chunk": 'Chunk', "return": 'MChunk'})  #543 (line in Coconut source)
    def _to_mchunk(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #543 (line in Coconut source)

        _coconut_match_check_11 = False  # type: _coconut.bool  #543 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #543 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #543 (line in Coconut source)
        if not _coconut_match_check_11:  #545 (line in Coconut source)
            if _coconut_match_args_len == 1:  #545 (line in Coconut source)
                _coconut_match_temp_95 = _coconut_match_args[0]  #545 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_95, Numeric):  #545 (line in Coconut source)
                    _coconut_match_temp_96 = _coconut_match_data_fields(_coconut_match_temp_95, Numeric, 'Numeric', 1)  #545 (line in Coconut source)
                    if _coconut_match_temp_96 is not None:  #545 (line in Coconut source)
                        _coconut_match_set_name_n = _coconut_match_temp_96[0]  #545 (line in Coconut source)
                        if not _coconut_match_kwargs:  #545 (line in Coconut source)
                            _coconut_match_check_11 = True  #545 (line in Coconut source)
            if _coconut_match_check_11:  #545 (line in Coconut source)
                n = _coconut_match_set_name_n  #545 (line in Coconut source)

                return MDigit(n, str(n))  #545 (line in Coconut source)

        if not _coconut_match_check_11:  #546 (line in Coconut source)
            if _coconut_match_args_len == 1:  #546 (line in Coconut source)
                _coconut_match_temp_97 = _coconut_match_args[0]  #546 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_97, Alphanum):  #546 (line in Coconut source)
                    _coconut_match_temp_98 = _coconut_match_data_fields(_coconut_match_temp_97, Alphanum, 'Alphanum', 1)  #546 (line in Coconut source)
                    if _coconut_match_temp_98 is not None:  #546 (line in Coconut source)
                        _coconut_match_set_name_s = _coconut_match_temp_98[0]  #546 (line in Coconut source)
                        if not _coconut_match_kwargs:  #546 (line in Coconut source)
                            _coconut_match_check_11 = True  #546 (line in Coconut source)
            if _coconut_match_check_11:  #546 (line in Coconut source)
                s = _coconut_match_set_name_s  #546 (line in Coconut source)

                return MPlain(s)  #546 (line in Coconut source)



        if _coconut_match_check_11 is False:  #543 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _to_mchunk', _coconut_match_args, _coconut_match_kwargs)  #543 (line in Coconut source)




@_coconut_tco  #549 (line in Coconut source)
def versionToPvp(v: Version) -> Maybe[PVP]:  #549 (line in Coconut source)
    """
    versionToPvp :: Version -> Maybe PVP
    -- Nothing if it has letters, or an epoch
    """  #553 (line in Coconut source)
    _coconut_where_numbers_3 = [c.number for c in v.chunks.chunks if (_coconut.isinstance)(c, Numeric)]  #557 (line in Coconut source)


    # Parsing:


    #: A number, without zeros before it (which would be left for what comes next).
    if (v.epoch == nothing and len(_coconut_where_numbers_3) == len(v.chunks.chunks)):  #555 (line in Coconut source)
        return _coconut_tail_call_of(Just)(PVP(tuple(_coconut_where_numbers_3)))  #554 (line in Coconut source)
    return nothing  #555 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(versionToPvp)  #549 (line in Coconut source)


_unsigned: Parsec[int] = choice([string("0").__fmap__(const(0)), _Lexer.decimal])  #564 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #564 (line in Coconut source)


@_coconut_tco  #567 (line in Coconut source)
def _word(allowed: _coconut.typing.Callable[[str], bool], needed: _coconut.typing.Callable[[str], bool]) -> Parsec[Chunk]:  #567 (line in Coconut source)
    return _coconut_tail_call_of(try_)(  #567 (line in Coconut source)
        takeWhile1P(Just("letters and digits"), allowed).__bind__(lambda s: (  #568 (line in Coconut source)
            pure(Alphanum(s)) if _builtins.any(map(needed, s))  #569 (line in Coconut source)
            else T.cast(T.Any, Parsec).__fail__("Only numeric!"))))  #570 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_word)  #567 (line in Coconut source)


def _is_hyphenated(c: str) -> bool:  #575 (line in Coconut source)
    return isAlphaNum(c) or c == "-"  #575 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_is_hyphenated)  #575 (line in Coconut source)


_number: Parsec[Chunk] = _unsigned.__fmap__(Numeric)  #578 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #578 (line in Coconut source)

_chunk: Parsec[Chunk] = choice([  #580 (line in Coconut source)
    _word(_is_hyphenated, (lambda c: isAlpha(c) or c == "-")), _number])  #581 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #580 (line in Coconut source)

_chunk_without_hyphens: Parsec[Chunk] = choice([_word(isAlphaNum, isAlpha), _number])  #584 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #584 (line in Coconut source)

_dot: Parsec[T.Any] = single(".")  #586 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #586 (line in Coconut source)

_release: Parsec[Release] = single("-").__bind__(  #588 (line in Coconut source)
    lambda _: sepBy1(_chunk, _dot).__fmap__(_coconut_base_compose(tuple, (Release, 0, False))))  #589 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #588 (line in Coconut source)

_meta: Parsec[str] = single("+").__bind__(  #592 (line in Coconut source)
    lambda _: sepBy1(takeWhile1P(Just("Metadata char"), _is_hyphenated), _dot).__fmap__(  #593 (line in Coconut source)
        ".".join))  #594 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #592 (line in Coconut source)


@lazy  #599 (line in Coconut source)
@do  #600 (line in Coconut source)
@_coconut_lazy_annotated  #601 (line in Coconut source)
async def _semver() -> Parsec[SemVer]:  #601 (line in Coconut source)
    major_ = await _unsigned  #602 (line in Coconut source)
    await _dot  #603 (line in Coconut source)
    minor_ = await _unsigned  #604 (line in Coconut source)
    await _dot  #605 (line in Coconut source)
    patch_ = await _unsigned  #606 (line in Coconut source)
    release_ = await optional(_release)  #607 (line in Coconut source)
    meta_ = await optional(_meta)  #608 (line in Coconut source)
    return pure(SemVer(major_, minor_, patch_, release_, meta_))  #609 (line in Coconut source)



@lazy  #612 (line in Coconut source)
@do  #613 (line in Coconut source)
@_coconut_lazy_annotated  #614 (line in Coconut source)
async def _version() -> Parsec[Version]:  #614 (line in Coconut source)
    epoch_ = await optional(  #615 (line in Coconut source)
        try_(_unsigned.__bind__(lambda n: single(":").__fmap__(const(n)))))  #616 (line in Coconut source)
    chunks = await sepBy1(_chunk_without_hyphens, _dot)  #618 (line in Coconut source)
    release_ = await optional(_release)  #619 (line in Coconut source)
    meta_ = await optional(_meta)  #620 (line in Coconut source)
    return pure(Version(epoch_, Chunks(tuple(chunks)), release_, meta_))  #621 (line in Coconut source)



_separator: Parsec[VSep] = choice([  #624 (line in Coconut source)
    single(c).__fmap__(const(sep)) for c, sep in _SEPARATORS.items()])  #625 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #624 (line in Coconut source)

_chunk_end: Parsec[T.Any] = lookAhead(choice([_dot, _separator, eof]))  #628 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #628 (line in Coconut source)


@_coconut_tco  #631 (line in Coconut source)
def _with_text(p: Parsec[int], make: _coconut.typing.Callable[[int, str], MChunk]) -> Parsec[MChunk]:  #631 (line in Coconut source)
    if TYPE_CHECKING:  #631 (line in Coconut source)
        _coconut_lambda_4 = (lambda _coconut_lambda_arg_0: ([(make(n, text)) for [text, n] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #633 (line in Coconut source)
    else:  #631 (line in Coconut source)
        @_coconut_tco  #631 (line in Coconut source)
        @_coconut_match_params('1 _coconut_match_arg_0')  #631 (line in Coconut source)
        def _coconut_lambda_4(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #631 (line in Coconut source)
            if TYPE_CHECKING:  #631 (line in Coconut source)
                _coconut_match_set_name_text = _coconut.unmatched  #631 (line in Coconut source)
                _coconut_match_set_name_n = _coconut.unmatched  #631 (line in Coconut source)
                text = _coconut.unmatched  #633 (line in Coconut source)
                n = _coconut.unmatched  #633 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #633 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #631 (line in Coconut source)
            if not (_coconut_match_args_len == 1):  #631 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((text, n))', _coconut_match_args, _coconut_match_kwargs)  #631 (line in Coconut source)
            _coconut_match_temp_99 = _coconut_match_args[0]  #631 (line in Coconut source)
            if not (((_coconut.isinstance(_coconut_match_temp_99, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_99, _coconut.list) or _coconut.isinstance(_coconut_match_temp_99, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_99, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_99) == 2)):  #631 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((text, n))', _coconut_match_args, _coconut_match_kwargs)  #631 (line in Coconut source)
            _coconut_match_set_name_text = _coconut_match_temp_99[0]  #631 (line in Coconut source)
            _coconut_match_set_name_n = _coconut_match_temp_99[1]  #631 (line in Coconut source)
            if _coconut_match_kwargs:  #631 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((text, n))', _coconut_match_args, _coconut_match_kwargs)  #631 (line in Coconut source)
            text = _coconut_match_set_name_text  #631 (line in Coconut source)
            n = _coconut_match_set_name_n  #631 (line in Coconut source)
            if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_99, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_99, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_99, _coconut.str_like_types)):  #631 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def ((text, n))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #631 (line in Coconut source)
            return _coconut_tail_call_of(make)(n, text)  #633 (line in Coconut source)

    return _coconut_tail_call_of(try_)(  #631 (line in Coconut source)
        match_(p.__bind__(lambda n: _chunk_end.__fmap__(const(n)))).__fmap__(  #632 (line in Coconut source)
            ((lambda _coconut_lambda_arg_0: ([(make(n, text)) for [text, n] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_4)))  #633 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_with_text)  #631 (line in Coconut source)


_mchunk: Parsec[MChunk] = choice([  #638 (line in Coconut source)
    _with_text(_Lexer.decimal, MDigit),  #639 (line in Coconut source)
    _with_text(single("r").__bind__(lambda _: _Lexer.decimal), MRev),  #640 (line in Coconut source)
    some(choice([letterChar, digitChar])).__fmap__(_coconut_base_compose("".join, (MPlain, 0, False)))])  #641 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #638 (line in Coconut source)


@lazy  #645 (line in Coconut source)
@do  #646 (line in Coconut source)
@_coconut_lazy_annotated  #647 (line in Coconut source)
async def _mess() -> Parsec[Mess]:  #647 (line in Coconut source)
    chunks = await sepBy1(_mchunk, _dot)  #648 (line in Coconut source)
    sep = await optional(_separator)  #649 (line in Coconut source)
    rest = await (pure(nothing) if sep == nothing else mess_.__fmap__(Just))  #650 (line in Coconut source)
    return pure(Mess(tuple(chunks), fmap(lambda s: (s, rest.x), sep)))  #651 (line in Coconut source)


#: semver' :: Parsec Void Text SemVer

semver_: Parsec[SemVer] = _Lexer.lexeme(space, _semver)  #655 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #655 (line in Coconut source)

#: version' :: Parsec Void Text Version
version_: Parsec[Version] = _Lexer.lexeme(space, _version)  #658 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #658 (line in Coconut source)

#: pvp' :: Parsec Void Text PVP
pvp_: Parsec[PVP] = _Lexer.lexeme(space, sepBy1(_unsigned, _dot).__fmap__(_coconut_base_compose(tuple, (PVP, 0, False))))  #661 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #661 (line in Coconut source)

#: mess' :: Parsec Void Text Mess
mess_: Parsec[Mess] = _Lexer.lexeme(space, _mess)  #664 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #664 (line in Coconut source)


_coconut_typevar_A_2 = _coconut.typing.TypeVar("_coconut_typevar_A_2", infer_variance=True)  #667 (line in Coconut source)

@_coconut_tco  #667 (line in Coconut source)
def _whole(p: Parsec[_coconut_typevar_A_2]) -> Parsec[_coconut_typevar_A_2]:  #667 (line in Coconut source)
    return _coconut_tail_call_of(p.__bind__)(lambda x: eof.__fmap__(const(x)))  #667 (line in Coconut source)


#: versioning' :: Parsec Void Text Versioning
if not TYPE_CHECKING: _coconut_lazy_annotate_def(_whole)  #667 (line in Coconut source)


versioning_: Parsec[Versioning] = choice([  #671 (line in Coconut source)
    try_(_whole(_semver.__fmap__(Ideal))),  #672 (line in Coconut source)
    try_(_whole(_version.__fmap__(General))),  #673 (line in Coconut source)
    _whole(_mess.__fmap__(Complex))])  #674 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #671 (line in Coconut source)


@_coconut_tco  #678 (line in Coconut source)
def versioning(s: str) -> Either[ParsingError, Versioning]:  #678 (line in Coconut source)
    """
    versioning :: Text -> Either ParsingError Versioning
    -- as the first kind that fits
    """  #682 (line in Coconut source)
    return _coconut_tail_call_of(parse)(versioning_, "versioning", s)  #683 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(versioning)  #678 (line in Coconut source)


@_coconut_tco  #686 (line in Coconut source)
def semver(s: str) -> Either[ParsingError, SemVer]:  #686 (line in Coconut source)
    """
    semver :: Text -> Either ParsingError SemVer
    """  #689 (line in Coconut source)
    return _coconut_tail_call_of(parse)(_whole(_semver), "Semantic Version", s)  #690 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(semver)  #686 (line in Coconut source)


@_coconut_tco  #693 (line in Coconut source)
def pvp(s: str) -> Either[ParsingError, PVP]:  #693 (line in Coconut source)
    """
    pvp :: Text -> Either ParsingError PVP
    """  #696 (line in Coconut source)
    return _coconut_tail_call_of(parse)(_whole(pvp_), "PVP", s)  #697 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(pvp)  #693 (line in Coconut source)


@_coconut_tco  #700 (line in Coconut source)
def version(s: str) -> Either[ParsingError, Version]:  #700 (line in Coconut source)
    """
    version :: Text -> Either ParsingError Version
    """  #703 (line in Coconut source)
    return _coconut_tail_call_of(parse)(_whole(_version), "Version", s)  #704 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(version)  #700 (line in Coconut source)


@_coconut_tco  #707 (line in Coconut source)
def mess(s: str) -> Either[ParsingError, Mess]:  #707 (line in Coconut source)
    """
    mess :: Text -> Either ParsingError Mess
    """  #710 (line in Coconut source)
    return _coconut_tail_call_of(parse)(_whole(_mess), "Mess", s)  #711 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(mess)  #707 (line in Coconut source)


_coconut_typevar_A_3 = _coconut.typing.TypeVar("_coconut_typevar_A_3", infer_variance=True)  #714 (line in Coconut source)

@_coconut_tco  #715 (line in Coconut source)
def _or_error(found: Either[ParsingError, _coconut_typevar_A_3]) -> _coconut_typevar_A_3:  #714 (line in Coconut source)
    if (isinstance)(found, Right):  #715 (line in Coconut source)
        return found.x  #715 (line in Coconut source)
    return _coconut_tail_call_of(error)(errorBundlePretty(found.x))  #715 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_or_error)  #714 (line in Coconut source)


@_coconut_tco  #718 (line in Coconut source)
def versioningQ(s: str) -> Versioning:  #718 (line in Coconut source)
    """
    versioningQ :: Text -> Q Exp
    -- a version that's written in a program, which is an error if it isn't one
    """  #722 (line in Coconut source)
    return _coconut_tail_call_of(_or_error)(versioning(s))  #723 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(versioningQ)  #718 (line in Coconut source)


@_coconut_tco  #726 (line in Coconut source)
def semverQ(s: str) -> SemVer:  #726 (line in Coconut source)
    """
    semverQ :: Text -> Q Exp
    """  #729 (line in Coconut source)
    return _coconut_tail_call_of(_or_error)(semver(s))  #730 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(semverQ)  #726 (line in Coconut source)


@_coconut_tco  #733 (line in Coconut source)
def versionQ(s: str) -> Version:  #733 (line in Coconut source)
    """
    versionQ :: Text -> Q Exp
    """  #736 (line in Coconut source)
    return _coconut_tail_call_of(_or_error)(version(s))  #737 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(versionQ)  #733 (line in Coconut source)


@_coconut_tco  #740 (line in Coconut source)
def messQ(s: str) -> Mess:  #740 (line in Coconut source)
    """
    messQ :: Text -> Q Exp
    """  #743 (line in Coconut source)
    return _coconut_tail_call_of(_or_error)(mess(s))  #744 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(messQ)  #740 (line in Coconut source)


@_coconut_tco  #747 (line in Coconut source)
def pvpQ(s: str) -> PVP:  #747 (line in Coconut source)
    """
    pvpQ :: Text -> Q Exp
    """  #750 (line in Coconut source)
    return _coconut_tail_call_of(_or_error)(pvp(s))  #751 (line in Coconut source)


# Printing:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(pvpQ)  #747 (line in Coconut source)


if TYPE_CHECKING:  #757 (line in Coconut source)
    @_coconut_tco  #757 (line in Coconut source)
    def prettyV(v: Versioning) -> str:  #757 (line in Coconut source)
        """
    prettyV :: Versioning -> Text
    """  #757 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_4() -> None:  #757 (line in Coconut source)
            if _coconut.isinstance(v, Ideal) or _coconut.isinstance(v, General) or _coconut.isinstance(v, Complex):  #757 (line in Coconut source)
                pass  #757 (line in Coconut source)
            else:  #757 (line in Coconut source)
                _coconut.match_must_be_total(v)  #757 (line in Coconut source)
        if _coconut.isinstance(v, Ideal):  #762 (line in Coconut source)
            _coconut_case_v_0 = v.version  #762 (line in Coconut source)
            return prettySemVer(_coconut_case_v_0)  #762 (line in Coconut source)
        if _coconut.isinstance(v, General):  #763 (line in Coconut source)
            _coconut_case_v_1 = v.version  #763 (line in Coconut source)
            return prettyVer(_coconut_case_v_1)  #763 (line in Coconut source)
        if _coconut.isinstance(v, Complex):  #764 (line in Coconut source)
            _coconut_case_v_2 = v.version  #764 (line in Coconut source)
            return prettyMess(_coconut_case_v_2)  #764 (line in Coconut source)


        raise _coconut.NotImplementedError  #757 (line in Coconut source)
else:  #757 (line in Coconut source)
    @_coconut_tco  #757 (line in Coconut source)
    @_coconut_match_params('1 v', {"v": 'Versioning', "return": 'str'})  #757 (line in Coconut source)
    def prettyV(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #757 (line in Coconut source)
        """
    prettyV :: Versioning -> Text
    """  #757 (line in Coconut source)

        _coconut_match_check_12 = False  # type: _coconut.bool  #757 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #757 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #757 (line in Coconut source)
        if not _coconut_match_check_12:  #762 (line in Coconut source)
            if _coconut_match_args_len == 1:  #762 (line in Coconut source)
                _coconut_match_temp_100 = _coconut_match_args[0]  #762 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_100, Ideal):  #762 (line in Coconut source)
                    _coconut_match_temp_101 = _coconut_match_data_fields(_coconut_match_temp_100, Ideal, 'Ideal', 1)  #762 (line in Coconut source)
                    if _coconut_match_temp_101 is not None:  #762 (line in Coconut source)
                        _coconut_match_set_name_v = _coconut_match_temp_101[0]  #762 (line in Coconut source)
                        if not _coconut_match_kwargs:  #762 (line in Coconut source)
                            _coconut_match_check_12 = True  #762 (line in Coconut source)
            if _coconut_match_check_12:  #762 (line in Coconut source)
                v = _coconut_match_set_name_v  #762 (line in Coconut source)

                return _coconut_tail_call_of(prettySemVer)(v)  #762 (line in Coconut source)

        if not _coconut_match_check_12:  #763 (line in Coconut source)
            if _coconut_match_args_len == 1:  #763 (line in Coconut source)
                _coconut_match_temp_102 = _coconut_match_args[0]  #763 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_102, General):  #763 (line in Coconut source)
                    _coconut_match_temp_103 = _coconut_match_data_fields(_coconut_match_temp_102, General, 'General', 1)  #763 (line in Coconut source)
                    if _coconut_match_temp_103 is not None:  #763 (line in Coconut source)
                        _coconut_match_set_name_v = _coconut_match_temp_103[0]  #763 (line in Coconut source)
                        if not _coconut_match_kwargs:  #763 (line in Coconut source)
                            _coconut_match_check_12 = True  #763 (line in Coconut source)
            if _coconut_match_check_12:  #763 (line in Coconut source)
                v = _coconut_match_set_name_v  #763 (line in Coconut source)

                return _coconut_tail_call_of(prettyVer)(v)  #763 (line in Coconut source)

        if not _coconut_match_check_12:  #764 (line in Coconut source)
            if _coconut_match_args_len == 1:  #764 (line in Coconut source)
                _coconut_match_temp_104 = _coconut_match_args[0]  #764 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_104, Complex):  #764 (line in Coconut source)
                    _coconut_match_temp_105 = _coconut_match_data_fields(_coconut_match_temp_104, Complex, 'Complex', 1)  #764 (line in Coconut source)
                    if _coconut_match_temp_105 is not None:  #764 (line in Coconut source)
                        _coconut_match_set_name_v = _coconut_match_temp_105[0]  #764 (line in Coconut source)
                        if not _coconut_match_kwargs:  #764 (line in Coconut source)
                            _coconut_match_check_12 = True  #764 (line in Coconut source)
            if _coconut_match_check_12:  #764 (line in Coconut source)
                v = _coconut_match_set_name_v  #764 (line in Coconut source)

                return _coconut_tail_call_of(prettyMess)(v)  #764 (line in Coconut source)



        if _coconut_match_check_12 is False:  #757 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def prettyV', _coconut_match_args, _coconut_match_kwargs)  #757 (line in Coconut source)




def prettySemVer(v: SemVer) -> str:  #767 (line in Coconut source)
    """
    prettySemVer :: SemVer -> Text
    """  #770 (line in Coconut source)
    return ".".join(_coconut.map(str, _semver_key(v))) + _pretty_rest(v)  #771 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(prettySemVer)  #767 (line in Coconut source)


def prettyPVP(v: PVP) -> str:  #774 (line in Coconut source)
    """
    prettyPVP :: PVP -> Text
    """  #777 (line in Coconut source)
    return ".".join(_coconut.map(str, v.components))  #778 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(prettyPVP)  #774 (line in Coconut source)


def prettyVer(v: Version) -> str:  #781 (line in Coconut source)
    """
    prettyVer :: Version -> Text
    """  #784 (line in Coconut source)
    return maybe("", (lambda n: f"{n}:"), v.epoch) + _pretty_chunks(v.chunks) + _pretty_rest(v)  #785 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(prettyVer)  #781 (line in Coconut source)


def prettyMess(m: Mess) -> str:  #788 (line in Coconut source)
    """
    prettyMess :: Mess -> Text
    """  #791 (line in Coconut source)
    if TYPE_CHECKING:  #792 (line in Coconut source)
        _coconut_lambda_5 = (lambda _coconut_lambda_arg_0: ([(_SIGNS[sep] + prettyMess(rest)) for [sep, rest] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #793 (line in Coconut source)
    else:  #792 (line in Coconut source)
        @_coconut_match_params('1 _coconut_match_arg_0')  #792 (line in Coconut source)
        def _coconut_lambda_5(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #792 (line in Coconut source)
            if TYPE_CHECKING:  #792 (line in Coconut source)
                _coconut_match_set_name_sep = _coconut.unmatched  #792 (line in Coconut source)
                _coconut_match_set_name_rest = _coconut.unmatched  #792 (line in Coconut source)
                sep = _coconut.unmatched  #793 (line in Coconut source)
                rest = _coconut.unmatched  #793 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #793 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #792 (line in Coconut source)
            if not (_coconut_match_args_len == 1):  #792 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((sep, rest))', _coconut_match_args, _coconut_match_kwargs)  #792 (line in Coconut source)
            _coconut_match_temp_106 = _coconut_match_args[0]  #792 (line in Coconut source)
            if not (((_coconut.isinstance(_coconut_match_temp_106, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_106, _coconut.list) or _coconut.isinstance(_coconut_match_temp_106, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_106, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_106) == 2)):  #792 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((sep, rest))', _coconut_match_args, _coconut_match_kwargs)  #792 (line in Coconut source)
            _coconut_match_set_name_sep = _coconut_match_temp_106[0]  #792 (line in Coconut source)
            _coconut_match_set_name_rest = _coconut_match_temp_106[1]  #792 (line in Coconut source)
            if _coconut_match_kwargs:  #792 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((sep, rest))', _coconut_match_args, _coconut_match_kwargs)  #792 (line in Coconut source)
            sep = _coconut_match_set_name_sep  #792 (line in Coconut source)
            rest = _coconut_match_set_name_rest  #792 (line in Coconut source)
            if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_106, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_106, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_106, _coconut.str_like_types)):  #792 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def ((sep, rest))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #792 (line in Coconut source)
            return _SIGNS[sep] + prettyMess(rest)  #793 (line in Coconut source)

    return ".".join([c.text for c in m.chunks]) + maybe(  #792 (line in Coconut source)
        "", (((lambda _coconut_lambda_arg_0: ([(_SIGNS[sep] + prettyMess(rest)) for [sep, rest] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_5)), m.rest)  #793 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(prettyMess)  #788 (line in Coconut source)


_SIGNS: T.Mapping[VSep, str] = {sep: c for c, sep in _SEPARATORS.items()}  #797 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #797 (line in Coconut source)


def _pretty_rest(v: _coconut.typing.Union[SemVer, Version]) -> str:  #800 (line in Coconut source)
    return maybe("", (lambda r: "-" + _pretty_chunks(r)), v.release) + maybe("", (_coconut_left_section(_coconut.operator.add, "+")), v.meta)  #801 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_pretty_rest)  #800 (line in Coconut source)


def _pretty_chunks(chunks: _coconut.typing.Union[Chunks, Release]) -> str:  #804 (line in Coconut source)
    return ".".join(map(_coconut_base_compose((_coconut.operator.itemgetter((0))), (str, 0, False)), chunks.chunks))  #805 (line in Coconut source)


# Lenses:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_pretty_chunks)  #804 (line in Coconut source)


@_coconut_tco  #811 (line in Coconut source)
def _part(name: str) -> Traversal:  #811 (line in Coconut source)
    return _coconut_tail_call_of(traversal)(lambda f, v: _through(name, f, v))  #811 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_part)  #811 (line in Coconut source)


if TYPE_CHECKING:  #814 (line in Coconut source)
    @_coconut_tco  #814 (line in Coconut source)
    def _through(name: str, func: _coconut.typing.Callable[[T.Any], T.Any], v: T.Any) -> T.Any:  #814 (line in Coconut source)
        """A version's part, for anything that has a __semanticPart__ method, or for text."""  #814 (line in Coconut source)

        if _coconut.isinstance(v, str):  #818 (line in Coconut source)
            s = v  #818 (line in Coconut source)
            return maybe(  #817 (line in Coconut source)
                pure(s), (lambda v: fmap(prettyV, _through(name, func, v))), _right(versioning(s)))  #818 (line in Coconut source)
        if TYPE_CHECKING:  #820 (line in Coconut source)
            _coconut_lambda_6 = (lambda _coconut_lambda_arg_0: ([(fmap(put, func(x))) for [x, put] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #821 (line in Coconut source)
        else:  #820 (line in Coconut source)
            @_coconut_tco  #820 (line in Coconut source)
            @_coconut_match_params('1 _coconut_match_arg_0')  #820 (line in Coconut source)
            def _coconut_lambda_6(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #820 (line in Coconut source)
                if TYPE_CHECKING:  #820 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut.unmatched  #820 (line in Coconut source)
                    _coconut_match_set_name_put = _coconut.unmatched  #820 (line in Coconut source)
                    x = _coconut.unmatched  #821 (line in Coconut source)
                    put = _coconut.unmatched  #821 (line in Coconut source)
                _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #821 (line in Coconut source)

                _coconut_match_args_len = _coconut.len(_coconut_match_args)  #820 (line in Coconut source)
                if not (_coconut_match_args_len == 1):  #820 (line in Coconut source)
                    raise _coconut_FunctionMatchError('def ((x, put))', _coconut_match_args, _coconut_match_kwargs)  #820 (line in Coconut source)
                _coconut_match_temp_107 = _coconut_match_args[0]  #820 (line in Coconut source)
                if not (((_coconut.isinstance(_coconut_match_temp_107, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_107, _coconut.list) or _coconut.isinstance(_coconut_match_temp_107, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_107, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_107) == 2)):  #820 (line in Coconut source)
                    raise _coconut_FunctionMatchError('def ((x, put))', _coconut_match_args, _coconut_match_kwargs)  #820 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_107[0]  #820 (line in Coconut source)
                _coconut_match_set_name_put = _coconut_match_temp_107[1]  #820 (line in Coconut source)
                if _coconut_match_kwargs:  #820 (line in Coconut source)
                    raise _coconut_FunctionMatchError('def ((x, put))', _coconut_match_args, _coconut_match_kwargs)  #820 (line in Coconut source)
                x = _coconut_match_set_name_x  #820 (line in Coconut source)
                put = _coconut_match_set_name_put  #820 (line in Coconut source)
                if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_107, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_107, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_107, _coconut.str_like_types)):  #820 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def ((x, put))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #820 (line in Coconut source)
                return _coconut_tail_call_of(fmap)(put, func(x))  #821 (line in Coconut source)

        return maybe(  #820 (line in Coconut source)
            pure(v), (((lambda _coconut_lambda_arg_0: ([(fmap(put, func(x))) for [x, put] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_6)), v.__semanticPart__(name))  #821 (line in Coconut source)


#: major :: Semantic v => Traversal' v Word
#: -- nothing, if a version doesn't have a number there
else:  #814 (line in Coconut source)
    @_coconut_tco  #814 (line in Coconut source)
    @_coconut_match_params('0 name, func, v', {"name": 'str', "func": '_coconut.typing.Callable[[T.Any], T.Any]', "v": 'T.Any', "return": 'T.Any'})  #814 (line in Coconut source)
    def _through(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #814 (line in Coconut source)
        """A version's part, for anything that has a __semanticPart__ method, or for text."""  #814 (line in Coconut source)

        _coconut_match_check_13 = False  # type: _coconut.bool  #814 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #814 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #814 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #814 (line in Coconut source)
        if not _coconut_match_check_13:  #817 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #817 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("name" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("func" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("s" in _coconut_match_kwargs)):  #817 (line in Coconut source)
                _coconut_match_temp_108 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("name")  #817 (line in Coconut source)
                _coconut_match_temp_109 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("func")  #817 (line in Coconut source)
                _coconut_match_temp_110 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("s")  #817 (line in Coconut source)
                if (_coconut.isinstance(_coconut_match_temp_110, str)) and ((str is _coconut.str or _coconut_match_fields(_coconut_match_temp_110, str, 'str', 0) is not None)):  #817 (line in Coconut source)
                    _coconut_match_set_name_name = _coconut_match_temp_108  #817 (line in Coconut source)
                    _coconut_match_set_name_func = _coconut_match_temp_109  #817 (line in Coconut source)
                    _coconut_match_set_name_s = _coconut_match_temp_110  #817 (line in Coconut source)
                    if not _coconut_match_kwargs:  #817 (line in Coconut source)
                        _coconut_match_check_13 = True  #817 (line in Coconut source)
            if _coconut_match_check_13:  #817 (line in Coconut source)
                name = _coconut_match_set_name_name  #817 (line in Coconut source)
                func = _coconut_match_set_name_func  #817 (line in Coconut source)
                s = _coconut_match_set_name_s  #817 (line in Coconut source)

                return _coconut_tail_call_of(maybe)(  #817 (line in Coconut source)
                    pure(s), (lambda v: fmap(prettyV, _through(name, func, v))), _right(versioning(s)))  #818 (line in Coconut source)

        if not _coconut_match_check_13:  #820 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #820 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("name" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("func" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("v" in _coconut_match_kwargs)):  #820 (line in Coconut source)
                _coconut_match_temp_111 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("name")  #820 (line in Coconut source)
                _coconut_match_temp_112 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("func")  #820 (line in Coconut source)
                _coconut_match_temp_113 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("v")  #820 (line in Coconut source)
                _coconut_match_set_name_name = _coconut_match_temp_111  #820 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_match_temp_112  #820 (line in Coconut source)
                _coconut_match_set_name_v = _coconut_match_temp_113  #820 (line in Coconut source)
                if not _coconut_match_kwargs:  #820 (line in Coconut source)
                    _coconut_match_check_13 = True  #820 (line in Coconut source)
            if _coconut_match_check_13:  #820 (line in Coconut source)
                name = _coconut_match_set_name_name  #820 (line in Coconut source)
                func = _coconut_match_set_name_func  #820 (line in Coconut source)
                v = _coconut_match_set_name_v  #820 (line in Coconut source)

                if TYPE_CHECKING:  #820 (line in Coconut source)
                    _coconut_lambda_6 = (lambda _coconut_lambda_arg_0: ([(fmap(put, func(x))) for [x, put] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #821 (line in Coconut source)
                else:  #820 (line in Coconut source)
                    @_coconut_tco  #820 (line in Coconut source)
                    @_coconut_match_params('1 _coconut_match_arg_0')  #820 (line in Coconut source)
                    def _coconut_lambda_6(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #820 (line in Coconut source)
                        if TYPE_CHECKING:  #820 (line in Coconut source)
                            _coconut_match_set_name_x = _coconut.unmatched  #820 (line in Coconut source)
                            _coconut_match_set_name_put = _coconut.unmatched  #820 (line in Coconut source)
                            x = _coconut.unmatched  #821 (line in Coconut source)
                            put = _coconut.unmatched  #821 (line in Coconut source)
                        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #821 (line in Coconut source)

                        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #820 (line in Coconut source)
                        if not (_coconut_match_args_len == 1):  #820 (line in Coconut source)
                            raise _coconut_FunctionMatchError('def ((x, put))', _coconut_match_args, _coconut_match_kwargs)  #820 (line in Coconut source)
                        _coconut_match_temp_107 = _coconut_match_args[0]  #820 (line in Coconut source)
                        if not (((_coconut.isinstance(_coconut_match_temp_107, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_107, _coconut.list) or _coconut.isinstance(_coconut_match_temp_107, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_107, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_107) == 2)):  #820 (line in Coconut source)
                            raise _coconut_FunctionMatchError('def ((x, put))', _coconut_match_args, _coconut_match_kwargs)  #820 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_107[0]  #820 (line in Coconut source)
                        _coconut_match_set_name_put = _coconut_match_temp_107[1]  #820 (line in Coconut source)
                        if _coconut_match_kwargs:  #820 (line in Coconut source)
                            raise _coconut_FunctionMatchError('def ((x, put))', _coconut_match_args, _coconut_match_kwargs)  #820 (line in Coconut source)
                        x = _coconut_match_set_name_x  #820 (line in Coconut source)
                        put = _coconut_match_set_name_put  #820 (line in Coconut source)
                        if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_107, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_107, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_107, _coconut.str_like_types)):  #820 (line in Coconut source)
                            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def ((x, put))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #820 (line in Coconut source)
                        return _coconut_tail_call_of(fmap)(put, func(x))  #821 (line in Coconut source)

                return _coconut_tail_call_of(maybe)(  #820 (line in Coconut source)
                    pure(v), (((lambda _coconut_lambda_arg_0: ([(fmap(put, func(x))) for [x, put] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_6)), v.__semanticPart__(name))  #821 (line in Coconut source)





        if _coconut_match_check_13 is False:  #814 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _through', _coconut_match_args, _coconut_match_kwargs)  #814 (line in Coconut source)




major: Traversal = _part("major")  #827 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #827 (line in Coconut source)

#: minor :: Semantic v => Traversal' v Word
minor: Traversal = _part("minor")  #830 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #830 (line in Coconut source)

#: patch :: Semantic v => Traversal' v Word
patch: Traversal = _part("patch")  #833 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #833 (line in Coconut source)

#: release :: Semantic v => Traversal' v (Maybe Release)
release: Traversal = _part("release")  #836 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #836 (line in Coconut source)

#: meta :: Semantic v => Traversal' v (Maybe Text)
meta: Traversal = _part("meta")  #839 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #839 (line in Coconut source)

#: semantic :: Semantic v => Traversal' v SemVer
semantic: Traversal = _part("semantic")  #842 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #842 (line in Coconut source)

#: epoch :: Lens' Version (Maybe Word)
epoch: Lens = lens(((lambda _coconut_obj: _coconut_obj.epoch) if TYPE_CHECKING else _coconut.operator.attrgetter("epoch")), lambda v, new: v._replace(epoch=new))  #845 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #845 (line in Coconut source)

#: _Versioning :: Prism' Text Versioning
_Versioning: Prism = prism_(prettyV, _coconut_base_compose(versioning, (_right, 0, False)))  #848 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #848 (line in Coconut source)

#: _SemVer :: Prism' Text SemVer
_SemVer: Prism = prism_(prettySemVer, _coconut_base_compose(semver, (_right, 0, False)))  #851 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #851 (line in Coconut source)

#: _Version :: Prism' Text Version
_Version: Prism = prism_(prettyVer, _coconut_base_compose(version, (_right, 0, False)))  #854 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #854 (line in Coconut source)

#: _Mess :: Prism' Text Mess
_Mess: Prism = prism_(prettyMess, _coconut_base_compose(mess, (_right, 0, False)))  #857 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #857 (line in Coconut source)


@_coconut_tco  #860 (line in Coconut source)
def _kind(tp: T.Any) -> Prism:  #860 (line in Coconut source)
    return _coconut_tail_call_of(prism_)(tp, lambda v: Just(v.version) if (isinstance)(v, tp) else nothing)  #861 (line in Coconut source)


#: _Ideal :: Prism' Versioning SemVer
if not TYPE_CHECKING: _coconut_lazy_annotate_def(_kind)  #860 (line in Coconut source)


_Ideal: Prism = _kind(Ideal)  #865 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #865 (line in Coconut source)

#: _General :: Prism' Versioning Version
_General: Prism = _kind(General)  #868 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #868 (line in Coconut source)

#: _Complex :: Prism' Versioning Mess
_Complex: Prism = _kind(Complex)  #871 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #871 (line in Coconut source)


__all__ = [  #874 (line in Coconut source)
    "ParsingError",  #875 (line in Coconut source)
    "errorBundlePretty",  #876 (line in Coconut source)
    "Chunk",  #877 (line in Coconut source)
    "Numeric",  #878 (line in Coconut source)
    "Alphanum",  #879 (line in Coconut source)
    "Release",  #880 (line in Coconut source)
    "Chunks",  #881 (line in Coconut source)
    "SemVer",  #882 (line in Coconut source)
    "PVP",  #883 (line in Coconut source)
    "Version",  #884 (line in Coconut source)
    "MChunk",  #885 (line in Coconut source)
    "MDigit",  #886 (line in Coconut source)
    "MRev",  #887 (line in Coconut source)
    "MPlain",  #888 (line in Coconut source)
    "VSep",  #889 (line in Coconut source)
    "VColon",  #890 (line in Coconut source)
    "VHyphen",  #891 (line in Coconut source)
    "VPlus",  #892 (line in Coconut source)
    "VUnder",  #893 (line in Coconut source)
    "VTilde",  #894 (line in Coconut source)
    "Mess",  #895 (line in Coconut source)
    "messMajor",  #896 (line in Coconut source)
    "messMinor",  #897 (line in Coconut source)
    "messPatch",  #898 (line in Coconut source)
    "messPatchChunk",  #899 (line in Coconut source)
    "Versioning",  #900 (line in Coconut source)
    "Ideal",  #901 (line in Coconut source)
    "General",  #902 (line in Coconut source)
    "Complex",  #903 (line in Coconut source)
    "isIdeal",  #904 (line in Coconut source)
    "isGeneral",  #905 (line in Coconut source)
    "isComplex",  #906 (line in Coconut source)
    "semverToVersion",  #907 (line in Coconut source)
    "versionToMess",  #908 (line in Coconut source)
    "versionToPvp",  #909 (line in Coconut source)
    "versioning",  #910 (line in Coconut source)
    "semver",  #911 (line in Coconut source)
    "pvp",  #912 (line in Coconut source)
    "version",  #913 (line in Coconut source)
    "mess",  #914 (line in Coconut source)
    "versioning_",  #915 (line in Coconut source)
    "semver_",  #916 (line in Coconut source)
    "pvp_",  #917 (line in Coconut source)
    "version_",  #918 (line in Coconut source)
    "mess_",  #919 (line in Coconut source)
    "versioningQ",  #920 (line in Coconut source)
    "semverQ",  #921 (line in Coconut source)
    "pvpQ",  #922 (line in Coconut source)
    "versionQ",  #923 (line in Coconut source)
    "messQ",  #924 (line in Coconut source)
    "prettyV",  #925 (line in Coconut source)
    "prettySemVer",  #926 (line in Coconut source)
    "prettyPVP",  #927 (line in Coconut source)
    "prettyVer",  #928 (line in Coconut source)
    "prettyMess",  #929 (line in Coconut source)
    "major",  #930 (line in Coconut source)
    "minor",  #931 (line in Coconut source)
    "patch",  #932 (line in Coconut source)
    "release",  #933 (line in Coconut source)
    "meta",  #934 (line in Coconut source)
    "semantic",  #935 (line in Coconut source)
    "epoch",  #936 (line in Coconut source)
    "_Versioning",  #937 (line in Coconut source)
    "_SemVer",  #938 (line in Coconut source)
    "_Version",  #939 (line in Coconut source)
    "_Mess",  #940 (line in Coconut source)
    "_Ideal",  #941 (line in Coconut source)
    "_General",  #942 (line in Coconut source)
    "_Complex"]  #943 (line in Coconut source)
