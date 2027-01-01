#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x43aa3f87

# Compiled with Coconut version 3.4.0-post_dev142
# This file was compiled from ../../../../prelude-source/Text/LaTeX/Base/Internal.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Text.LaTeX.Base.Internal: LaTeX's syntax, and what makes pieces of it into
others, which is the same for LaTeX itself and for the monads that write it.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev142', '39', True)
    _coconut_cached__coconut__ = _coconut_sys.modules.get('__coconut__')
    _coconut_file_dir = _coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.abspath(__file__)))))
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
            _coconut_module_name = ".".join((__name__ if "__path__" in globals() else __name__.rpartition(".")[0]).split(".")[:-3])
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
    from __coconut__ import TYPE_CHECKING, Expected, reduce, takewhile, dropwhile, tee, count, makedata, derive_data_methods, consume, process_map, thread_map, addpattern, recursive_generator, fmap, starmap, reiterable, scan, groupsof, memoize, zip_longest, override, flatten, ident, call, safe_call, flip, const, lift_apart, all_equal, collectby, mapreduce, multi_enumerate, cartesian_product, multiset, frozendict, sentinel, cycle, iterate, unfold, windowsof, and_then, and_then_await, async_map, py_bytes, py_chr, py_dict, py_hex, py_input, py_int, py_map, py_object, py_oct, py_open, py_print, py_range, py_str, py_super, py_zip, py_filter, py_reversed, py_enumerate, py_repr, py_breakpoint, py_min, py_max, py_sum, py_pow, py_round, py_isinstance, py_issubclass, MatchError, CoconutWarning, MYPY, enumerate, filter, isinstance, issubclass, map, max, min, reversed, zip, concurrent_map, datamaker, of, parallel_map, prepattern, recursive_iterator  # pyright: ignore[reportAssignmentType, reportWildcardImportFromLibrary]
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



if TYPE_CHECKING:  #6 (line in Coconut source)
    import typing as T  #6 (line in Coconut source)
else:  #6 (line in Coconut source)
    try:  #6 (line in Coconut source)
        T = _coconut.typing  #6 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #6 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #6 (line in Coconut source)
from fractions import Fraction as _Fraction  #7 (line in Coconut source)

from prelude.base.classes import ByType  #9 (line in Coconut source)
from prelude.base.classes import Generalizable  #9 (line in Coconut source)
from prelude.base.classes import Mempty  #9 (line in Coconut source)
from prelude.base.classes import Monadic  #9 (line in Coconut source)
from prelude.base.classes import Polymorphic  #9 (line in Coconut source)
from prelude.base.classes import asTypeOf  #9 (line in Coconut source)
from prelude.base.classes import lift  #9 (line in Coconut source)
from prelude.base.classes import mappend  #9 (line in Coconut source)
from prelude.base.classes import noInstance  #9 (line in Coconut source)
from prelude.base.instances import defines  #20 (line in Coconut source)
from prelude.base.instances import method  #20 (line in Coconut source)
from prelude.base.num import FloatingNumber  #21 (line in Coconut source)
from prelude.base.types import Just  #22 (line in Coconut source)
from prelude.base.types import Maybe  #22 (line in Coconut source)
from prelude.base.types import Unit  #22 (line in Coconut source)
from prelude.Data.List import lines  #23 (line in Coconut source)
from prelude.Data.Maybe import maybe  #24 (line in Coconut source)
from prelude.Numeric import showFFloat  #25 (line in Coconut source)


# The class of what has LaTeX in it:


class LaTeXC(FloatingNumber):  #31 (line in Coconut source)
    r"""
    class (Monoid l, IsString l) => LaTeXC l where
        liftListL :: ([LaTeX] -> LaTeX) -> [l] -> l
    -- LaTeX, or an action that writes some: a type with a __liftListL__(func, ls)
    --  static method. They all have the arithmetic of Haskell's Num, Fractional,
    --  and Floating instances, where / is \frac, ** is a superscript, and * puts
    --  two things next to each other; and x & y are two cells of a table. Strs,
    --  which are escaped, and numbers can be on either side
    """  #40 (line in Coconut source)
    __slots__ = ()  #41 (line in Coconut source)

    @staticmethod  #43 (line in Coconut source)
    def __liftListL__(func: _coconut.typing.Callable[[_coconut.typing.Sequence[LaTeX]], LaTeX], ls: _coconut.typing.Sequence[T.Any]) -> T.Any:  #44 (line in Coconut source)
        raise NotImplementedError  #45 (line in Coconut source)


    @_coconut_tco  #47 (line in Coconut source)
    def __add__(self, other: T.Any) -> T.Any:  #47 (line in Coconut source)
        return _coconut_tail_call_of(_between)("+", self, other)  #47 (line in Coconut source)


    @_coconut_tco  #49 (line in Coconut source)
    def __radd__(self, other: T.Any) -> T.Any:  #49 (line in Coconut source)
        return _coconut_tail_call_of(_between)("+", other, self)  #49 (line in Coconut source)


    @_coconut_tco  #51 (line in Coconut source)
    def __sub__(self, other: T.Any) -> T.Any:  #51 (line in Coconut source)
        return _coconut_tail_call_of(_between)("-", self, other)  #51 (line in Coconut source)


    @_coconut_tco  #53 (line in Coconut source)
    def __rsub__(self, other: T.Any) -> T.Any:  #53 (line in Coconut source)
        return _coconut_tail_call_of(_between)("-", other, self)  #53 (line in Coconut source)


    @_coconut_tco  #55 (line in Coconut source)
    def __and__(self, other: T.Any) -> T.Any:  #55 (line in Coconut source)
        return _coconut_tail_call_of(_between)("&", self, other)  #55 (line in Coconut source)


    @_coconut_tco  #57 (line in Coconut source)
    def __rand__(self, other: T.Any) -> T.Any:  #57 (line in Coconut source)
        return _coconut_tail_call_of(_between)("&", other, self)  #57 (line in Coconut source)


    @_coconut_tco  #59 (line in Coconut source)
    def __mul__(self, other: T.Any) -> T.Any:  #59 (line in Coconut source)
        return _coconut_tail_call_of(_beside)(self, other)  #59 (line in Coconut source)


    @_coconut_tco  #61 (line in Coconut source)
    def __rmul__(self, other: T.Any) -> T.Any:  #61 (line in Coconut source)
        return _coconut_tail_call_of(_beside)(other, self)  #61 (line in Coconut source)


    @_coconut_tco  #63 (line in Coconut source)
    def __truediv__(self, other: T.Any) -> T.Any:  #63 (line in Coconut source)
        return _coconut_tail_call_of(_fraction)(self, other)  #63 (line in Coconut source)


    @_coconut_tco  #65 (line in Coconut source)
    def __rtruediv__(self, other: T.Any) -> T.Any:  #65 (line in Coconut source)
        return _coconut_tail_call_of(_fraction)(other, self)  #65 (line in Coconut source)


    @_coconut_tco  #67 (line in Coconut source)
    def __pow__(self, other: T.Any) -> T.Any:  #67 (line in Coconut source)
        return _coconut_tail_call_of(_superscript)(self, other)  #67 (line in Coconut source)


    @_coconut_tco  #69 (line in Coconut source)
    def __rpow__(self, other: T.Any) -> T.Any:  #69 (line in Coconut source)
        return _coconut_tail_call_of(_superscript)(other, self)  #69 (line in Coconut source)


    @_coconut_tco  #71 (line in Coconut source)
    def __neg__(self) -> T.Any:  #71 (line in Coconut source)
        return _coconut_tail_call_of(_between)("-", TeXEmpty(), self)  #71 (line in Coconut source)


    def __pos__(self) -> T.Any:  #73 (line in Coconut source)
        return self  #73 (line in Coconut source)


    @_coconut_tco  #75 (line in Coconut source)
    def __abs__(self) -> T.Any:  #75 (line in Coconut source)
        return _coconut_tail_call_of(liftL)(  #75 (line in Coconut source)
            lambda l: joined([TeXCommS("left"), TeXRaw("|"), l, TeXCommS("right"), TeXRaw("|")]),  #76 (line in Coconut source)
            self)  #77 (line in Coconut source)


    @_coconut_tco  #80 (line in Coconut source)
    def __sqrt__(self) -> T.Any:  #80 (line in Coconut source)
        return _coconut_tail_call_of(liftL)(lambda l: TeXComm("sqrt", (FixArg(l),)), self)  #80 (line in Coconut source)


    @_coconut_tco  #82 (line in Coconut source)
    def __signum__(self) -> T.Any:  #82 (line in Coconut source)
        return _coconut_tail_call_of(_beside)(_operator("sgn"), self)  #82 (line in Coconut source)


    @_coconut_tco  #84 (line in Coconut source)
    def __exp__(self) -> T.Any:  #84 (line in Coconut source)
        return _coconut_tail_call_of(_beside)(TeXComm("exp", ()), self)  #84 (line in Coconut source)


    @_coconut_tco  #86 (line in Coconut source)
    def __log__(self) -> T.Any:  #86 (line in Coconut source)
        return _coconut_tail_call_of(_beside)(TeXComm("log", ()), self)  #86 (line in Coconut source)


    @_coconut_tco  #88 (line in Coconut source)
    def __sin__(self) -> T.Any:  #88 (line in Coconut source)
        return _coconut_tail_call_of(_beside)(TeXComm("sin", ()), self)  #88 (line in Coconut source)


    @_coconut_tco  #90 (line in Coconut source)
    def __cos__(self) -> T.Any:  #90 (line in Coconut source)
        return _coconut_tail_call_of(_beside)(TeXComm("cos", ()), self)  #90 (line in Coconut source)


    @_coconut_tco  #92 (line in Coconut source)
    def __tan__(self) -> T.Any:  #92 (line in Coconut source)
        return _coconut_tail_call_of(_beside)(TeXComm("tan", ()), self)  #92 (line in Coconut source)


    @_coconut_tco  #94 (line in Coconut source)
    def __asin__(self) -> T.Any:  #94 (line in Coconut source)
        return _coconut_tail_call_of(_beside)(TeXComm("arcsin", ()), self)  #94 (line in Coconut source)


    @_coconut_tco  #96 (line in Coconut source)
    def __acos__(self) -> T.Any:  #96 (line in Coconut source)
        return _coconut_tail_call_of(_beside)(TeXComm("arccos", ()), self)  #96 (line in Coconut source)


    @_coconut_tco  #98 (line in Coconut source)
    def __atan__(self) -> T.Any:  #98 (line in Coconut source)
        return _coconut_tail_call_of(_beside)(TeXComm("arctan", ()), self)  #98 (line in Coconut source)


    @_coconut_tco  #100 (line in Coconut source)
    def __sinh__(self) -> T.Any:  #100 (line in Coconut source)
        return _coconut_tail_call_of(_beside)(TeXComm("sinh", ()), self)  #100 (line in Coconut source)


    @_coconut_tco  #102 (line in Coconut source)
    def __cosh__(self) -> T.Any:  #102 (line in Coconut source)
        return _coconut_tail_call_of(_beside)(TeXComm("cosh", ()), self)  #102 (line in Coconut source)


    @_coconut_tco  #104 (line in Coconut source)
    def __tanh__(self) -> T.Any:  #104 (line in Coconut source)
        return _coconut_tail_call_of(_beside)(TeXComm("tanh", ()), self)  #104 (line in Coconut source)


    @_coconut_tco  #106 (line in Coconut source)
    def __asinh__(self) -> T.Any:  #106 (line in Coconut source)
        return _coconut_tail_call_of(_beside)(_operator("arsinh"), self)  #106 (line in Coconut source)


    @_coconut_tco  #108 (line in Coconut source)
    def __acosh__(self) -> T.Any:  #108 (line in Coconut source)
        return _coconut_tail_call_of(_beside)(_operator("arcosh"), self)  #108 (line in Coconut source)


    @_coconut_tco  #110 (line in Coconut source)
    def __atanh__(self) -> T.Any:  #110 (line in Coconut source)
        return _coconut_tail_call_of(_beside)(_operator("artanh"), self)  #110 (line in Coconut source)


    # LaTeX's syntax:



    if not TYPE_CHECKING:  # type: ignore[misc, unused-ignore]  #110 (line in Coconut source)
        _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #110 (line in Coconut source)

class _coconut_union_MathType(_coconut.union_base):  #116 (line in Coconut source)
    """
    data MathType = Parentheses | Square | Dollar | DoubleDollar
    -- what math is between: \\( \\), \\[ \\], $ $, or $$ $$
    """  #120 (line in Coconut source)
    __slots__ = ()  #116 (line in Coconut source)
    if TYPE_CHECKING:  #116 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[Parentheses], _coconut.typing.Type[Square], _coconut.typing.Type[Dollar], _coconut.typing.Type[DoubleDollar]], ...]]'  #116 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_MathType]]'  #116 (line in Coconut source)
    else:  #116 (line in Coconut source)
        _coconut_union_variants = ('Parentheses', 'Square', 'Dollar', 'DoubleDollar')  #116 (line in Coconut source)
if not TYPE_CHECKING: _coconut_union_MathType = _coconut.class_named(_coconut_py_str('MathType'))(_coconut_union_MathType)  #116 (line in Coconut source)
class Parentheses(_coconut_union_MathType, _coconut.collections.namedtuple("Parentheses", ()), _coconut.union_variant):  #121 (line in Coconut source)
    __slots__ = ()  #121 (line in Coconut source)
    _coconut_is_data = True  #121 (line in Coconut source)
    __match_args__ = ()  #121 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #121 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #121 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #121 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #121 (line in Coconut source)
    def __eq__(self, other):  #121 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #121 (line in Coconut source)
    def __hash__(self):  #121 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #121 (line in Coconut source)
    if not TYPE_CHECKING:  #121 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #121 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #121 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #121 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #121 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #121 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #121 (line in Coconut source)

class Square(_coconut_union_MathType, _coconut.collections.namedtuple("Square", ()), _coconut.union_variant):  #122 (line in Coconut source)
    __slots__ = ()  #122 (line in Coconut source)
    _coconut_is_data = True  #122 (line in Coconut source)
    __match_args__ = ()  #122 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #122 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #122 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #122 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #122 (line in Coconut source)
    def __eq__(self, other):  #122 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #122 (line in Coconut source)
    def __hash__(self):  #122 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #122 (line in Coconut source)
    if not TYPE_CHECKING:  #122 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #122 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #122 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #122 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #122 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #122 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #122 (line in Coconut source)

class Dollar(_coconut_union_MathType, _coconut.collections.namedtuple("Dollar", ()), _coconut.union_variant):  #123 (line in Coconut source)
    __slots__ = ()  #123 (line in Coconut source)
    _coconut_is_data = True  #123 (line in Coconut source)
    __match_args__ = ()  #123 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #123 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #123 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #123 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #123 (line in Coconut source)
    def __eq__(self, other):  #123 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #123 (line in Coconut source)
    def __hash__(self):  #123 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #123 (line in Coconut source)
    if not TYPE_CHECKING:  #123 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #123 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #123 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #123 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #123 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #123 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #123 (line in Coconut source)

class DoubleDollar(_coconut_union_MathType, _coconut.collections.namedtuple("DoubleDollar", ()), _coconut.union_variant):  #124 (line in Coconut source)
    __slots__ = ()  #124 (line in Coconut source)
    _coconut_is_data = True  #124 (line in Coconut source)
    __match_args__ = ()  #124 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #124 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #124 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #124 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #124 (line in Coconut source)
    def __eq__(self, other):  #124 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #124 (line in Coconut source)
    def __hash__(self):  #124 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #124 (line in Coconut source)
    if not TYPE_CHECKING:  #124 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #124 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #124 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #124 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #124 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #124 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #124 (line in Coconut source)



if TYPE_CHECKING:  #116 (line in Coconut source)
    MathType: _coconut.typing.TypeAlias = Parentheses | Square | Dollar | DoubleDollar  #116 (line in Coconut source)
else:  #116 (line in Coconut source)
    _coconut_union_MathType.__union_variants__ = (Parentheses, Square, Dollar, DoubleDollar)  #116 (line in Coconut source)
    _coconut_union_MathType.__union__ = _coconut_union_MathType  #116 (line in Coconut source)
    MathType = _coconut_union_MathType  #116 (line in Coconut source)

class _coconut_union_Measure(_coconut.union_base):  #127 (line in Coconut source)
    """
    data Measure = Pt Double | Mm Double | Cm Double | In Double | Ex Double | Em Double | CustomMeasure LaTeX
    -- a length: in points, millimeters, centimeters, inches, the height of an
    --  x, the width of an M, or anything else, such as CustomMeasure(linewidth)
    """  #132 (line in Coconut source)
    __slots__ = ()  #127 (line in Coconut source)
    if TYPE_CHECKING:  #127 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[Pt], _coconut.typing.Type[Mm], _coconut.typing.Type[Cm], _coconut.typing.Type[In], _coconut.typing.Type[Ex], _coconut.typing.Type[Em], _coconut.typing.Type[CustomMeasure]], ...]]'  #127 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_Measure]]'  #127 (line in Coconut source)
    else:  #127 (line in Coconut source)
        _coconut_union_variants = ('Pt', 'Mm', 'Cm', 'In', 'Ex', 'Em', 'CustomMeasure')  #127 (line in Coconut source)

    def __render__(self: Measure) -> str:  # pyright: ignore[reportGeneralTypeIssues]  #142 (line in Coconut source)
        return "".join(_measure_pieces(self))  #142 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #127 (line in Coconut source)
if not TYPE_CHECKING: _coconut_union_Measure = _coconut.class_named(_coconut_py_str('Measure'))(_coconut_union_Measure)  #127 (line in Coconut source)
class Pt(_coconut_union_Measure, _coconut.NamedTuple("Pt", [("size", 'float')]), _coconut.union_variant):  #133 (line in Coconut source)
    __slots__ = ()  #133 (line in Coconut source)
    _coconut_is_data = True  #133 (line in Coconut source)
    __match_args__ = ('size',)  #133 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #133 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #133 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #133 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #133 (line in Coconut source)
    def __eq__(self, other):  #133 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #133 (line in Coconut source)
    def __hash__(self):  #133 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #133 (line in Coconut source)
    if not TYPE_CHECKING:  #133 (line in Coconut source)
        size: float  #133 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #133 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #133 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #133 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #133 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #133 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (size,) = _coconut.data_field_getters(1)  #133 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #133 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('size',))  #133 (line in Coconut source)
class Mm(_coconut_union_Measure, _coconut.NamedTuple("Mm", [("size", 'float')]), _coconut.union_variant):  #134 (line in Coconut source)
    __slots__ = ()  #134 (line in Coconut source)
    _coconut_is_data = True  #134 (line in Coconut source)
    __match_args__ = ('size',)  #134 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #134 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #134 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #134 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #134 (line in Coconut source)
    def __eq__(self, other):  #134 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #134 (line in Coconut source)
    def __hash__(self):  #134 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #134 (line in Coconut source)
    if not TYPE_CHECKING:  #134 (line in Coconut source)
        size: float  #134 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #134 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #134 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #134 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #134 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #134 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (size,) = _coconut.data_field_getters(1)  #134 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #134 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('size',))  #134 (line in Coconut source)
class Cm(_coconut_union_Measure, _coconut.NamedTuple("Cm", [("size", 'float')]), _coconut.union_variant):  #135 (line in Coconut source)
    __slots__ = ()  #135 (line in Coconut source)
    _coconut_is_data = True  #135 (line in Coconut source)
    __match_args__ = ('size',)  #135 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #135 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #135 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #135 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #135 (line in Coconut source)
    def __eq__(self, other):  #135 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #135 (line in Coconut source)
    def __hash__(self):  #135 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #135 (line in Coconut source)
    if not TYPE_CHECKING:  #135 (line in Coconut source)
        size: float  #135 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #135 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #135 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #135 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #135 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #135 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (size,) = _coconut.data_field_getters(1)  #135 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #135 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('size',))  #135 (line in Coconut source)
class In(_coconut_union_Measure, _coconut.NamedTuple("In", [("size", 'float')]), _coconut.union_variant):  #136 (line in Coconut source)
    __slots__ = ()  #136 (line in Coconut source)
    _coconut_is_data = True  #136 (line in Coconut source)
    __match_args__ = ('size',)  #136 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #136 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #136 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #136 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #136 (line in Coconut source)
    def __eq__(self, other):  #136 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #136 (line in Coconut source)
    def __hash__(self):  #136 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #136 (line in Coconut source)
    if not TYPE_CHECKING:  #136 (line in Coconut source)
        size: float  #136 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #136 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #136 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #136 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #136 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #136 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (size,) = _coconut.data_field_getters(1)  #136 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #136 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('size',))  #136 (line in Coconut source)
class Ex(_coconut_union_Measure, _coconut.NamedTuple("Ex", [("size", 'float')]), _coconut.union_variant):  #137 (line in Coconut source)
    __slots__ = ()  #137 (line in Coconut source)
    _coconut_is_data = True  #137 (line in Coconut source)
    __match_args__ = ('size',)  #137 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #137 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #137 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #137 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #137 (line in Coconut source)
    def __eq__(self, other):  #137 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #137 (line in Coconut source)
    def __hash__(self):  #137 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #137 (line in Coconut source)
    if not TYPE_CHECKING:  #137 (line in Coconut source)
        size: float  #137 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #137 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #137 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #137 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #137 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #137 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (size,) = _coconut.data_field_getters(1)  #137 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #137 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('size',))  #137 (line in Coconut source)
class Em(_coconut_union_Measure, _coconut.NamedTuple("Em", [("size", 'float')]), _coconut.union_variant):  #138 (line in Coconut source)
    __slots__ = ()  #138 (line in Coconut source)
    _coconut_is_data = True  #138 (line in Coconut source)
    __match_args__ = ('size',)  #138 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #138 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #138 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #138 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #138 (line in Coconut source)
    def __eq__(self, other):  #138 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #138 (line in Coconut source)
    def __hash__(self):  #138 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #138 (line in Coconut source)
    if not TYPE_CHECKING:  #138 (line in Coconut source)
        size: float  #138 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #138 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #138 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #138 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #138 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #138 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (size,) = _coconut.data_field_getters(1)  #138 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #138 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('size',))  #138 (line in Coconut source)
class CustomMeasure(_coconut_union_Measure, _coconut.NamedTuple("CustomMeasure", [("size", '_coconut.typing.Union[str, LaTeX]')]), _coconut.union_variant):  #139 (line in Coconut source)
    __slots__ = ()  #139 (line in Coconut source)
    _coconut_is_data = True  #139 (line in Coconut source)
    __match_args__ = ('size',)  #139 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #139 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #139 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #139 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #139 (line in Coconut source)
    def __eq__(self, other):  #139 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #139 (line in Coconut source)
    def __hash__(self):  #139 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #139 (line in Coconut source)
    if not TYPE_CHECKING:  #139 (line in Coconut source)
        size: _coconut.typing.Union[str, LaTeX]  #139 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #139 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #139 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #139 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #139 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #139 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (size,) = _coconut.data_field_getters(1)  #139 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #139 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('size',))  #139 (line in Coconut source)

if TYPE_CHECKING:  #127 (line in Coconut source)
    Measure: _coconut.typing.TypeAlias = Pt | Mm | Cm | In | Ex | Em | CustomMeasure  #127 (line in Coconut source)
else:  #127 (line in Coconut source)
    _coconut_union_Measure.__union_variants__ = (Pt, Mm, Cm, In, Ex, Em, CustomMeasure)  #127 (line in Coconut source)
    _coconut_union_Measure.__union__ = _coconut_union_Measure  #127 (line in Coconut source)
    Measure = _coconut_union_Measure  #127 (line in Coconut source)

class _coconut_union_LaTeX(_coconut.union_base, Monadic[Unit], Generalizable, LaTeXC):  #145 (line in Coconut source)
    """
    data LaTeX = TeXRaw Text | TeXComm String [TeXArg] | TeXCommS String | TeXEnv String [TeXArg] LaTeX
               | TeXMath MathType LaTeX | TeXLineBreak (Maybe Measure) Bool | TeXBraces LaTeX
               | TeXComment Text | TeXSeq LaTeX LaTeX | TeXEmpty
    -- a piece of LaTeX, which is a Monoid. Usually, the functions of
    --  prelude.Text.LaTeX make it, and render makes it into text. In an @do
    --  block of a LaTeXT, await writes it
    """  #153 (line in Coconut source)
    __slots__ = ()  #145 (line in Coconut source)
    if TYPE_CHECKING:  #145 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[TeXRaw], _coconut.typing.Type[TeXComm], _coconut.typing.Type[TeXCommS], _coconut.typing.Type[TeXEnv], _coconut.typing.Type[TeXMath], _coconut.typing.Type[TeXLineBreak], _coconut.typing.Type[TeXBraces], _coconut.typing.Type[TeXComment], _coconut.typing.Type[TeXSeq], _coconut.typing.Type[TeXEmpty]], ...]]'  #145 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_LaTeX]]'  #145 (line in Coconut source)
    else:  #145 (line in Coconut source)
        _coconut_union_variants = ('TeXRaw', 'TeXComm', 'TeXCommS', 'TeXEnv', 'TeXMath', 'TeXLineBreak', 'TeXBraces', 'TeXComment', 'TeXSeq', 'TeXEmpty')  #145 (line in Coconut source)
    _primitive = "__fromLaTeX__"  #166 (line in Coconut source)

    @_coconut_tco  #168 (line in Coconut source)
    def generalize(self: LaTeX) -> T.Any:  # pyright: ignore[reportGeneralTypeIssues]  #168 (line in Coconut source)
        return _coconut_tail_call_of(ByType)(  #168 (line in Coconut source)
            "LaTeX",  #169 (line in Coconut source)
            lambda example: (  #170 (line in Coconut source)
                method(example, "__fromLaTeX__")(self)  #171 (line in Coconut source)
                if (defines)(example, "__fromLaTeX__")  #172 (line in Coconut source)
                else lift(self.generalize())))  #173 (line in Coconut source)


    @_coconut_tco  #177 (line in Coconut source)
    def __bind__(self: LaTeX, func: T.Any) -> T.Any:  # pyright: ignore[reportGeneralTypeIssues]  #177 (line in Coconut source)
        return _coconut_tail_call_of(self.generalize().__bind__)(func)  #177 (line in Coconut source)


    @_coconut_tco  #179 (line in Coconut source)
    def __fmap__(self: LaTeX, func: T.Any) -> T.Any:  # pyright: ignore[reportGeneralTypeIssues]  #179 (line in Coconut source)
        return _coconut_tail_call_of(self.generalize().__fmap__)(func)  #179 (line in Coconut source)


    @_coconut_tco  #181 (line in Coconut source)
    def __mappend__(self: LaTeX, other: T.Any) -> T.Any:  # pyright: ignore[reportGeneralTypeIssues]  #181 (line in Coconut source)
        return _coconut_tail_call_of(_mappend)(self, toLaTeXC(other))  #181 (line in Coconut source)


    @staticmethod  #183 (line in Coconut source)
    def __mempty__() -> LaTeX:  #184 (line in Coconut source)
        return TeXEmpty()  #184 (line in Coconut source)


    @staticmethod  #186 (line in Coconut source)
    def __fromString__(s: str) -> LaTeX:  #187 (line in Coconut source)
        return TeXRaw(protectString(s))  #187 (line in Coconut source)


    @staticmethod  #189 (line in Coconut source)
    @_coconut_tco  #190 (line in Coconut source)
    def __liftListL__(func: _coconut.typing.Callable[[_coconut.typing.Sequence[LaTeX]], LaTeX], ls: _coconut.typing.Sequence[T.Any]) -> LaTeX:  #190 (line in Coconut source)
        return _coconut_tail_call_of(func)(ls)  #190 (line in Coconut source)


    def __render__(self: LaTeX) -> str:  # pyright: ignore[reportGeneralTypeIssues]  #192 (line in Coconut source)
        return "".join(pieces(self))  #192 (line in Coconut source)


    def __texy__(self: LaTeX) -> LaTeX:  # pyright: ignore[reportGeneralTypeIssues]  #194 (line in Coconut source)
        return self  #194 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #145 (line in Coconut source)
if not TYPE_CHECKING: _coconut_union_LaTeX = _coconut.class_named(_coconut_py_str('LaTeX'))(_coconut_union_LaTeX)  #145 (line in Coconut source)
class TeXRaw(_coconut_union_LaTeX, _coconut.NamedTuple("TeXRaw", [("text", 'str')]), _coconut.union_variant, Monadic[Unit], Generalizable, LaTeXC):  #154 (line in Coconut source)
    __slots__ = ()  #154 (line in Coconut source)
    _coconut_is_data = True  #154 (line in Coconut source)
    __match_args__ = ('text',)  #154 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #154 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #154 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #154 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #154 (line in Coconut source)
    def __eq__(self, other):  #154 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #154 (line in Coconut source)
    def __hash__(self):  #154 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #154 (line in Coconut source)
    if not TYPE_CHECKING:  #154 (line in Coconut source)
        text: str  #154 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #154 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #154 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #154 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #154 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #154 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (text,) = _coconut.data_field_getters(1)  #154 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #154 (line in Coconut source)
        __reduce_ex__ = _coconut.object.__reduce_ex__  #154 (line in Coconut source)
        __reversed__ = _coconut.data_reversed  #154 (line in Coconut source)
        __iter_getitem__ = None  #154 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('text',))  #154 (line in Coconut source)
class TeXComm(_coconut_union_LaTeX, _coconut.NamedTuple("TeXComm", [("name", 'str'), ("args", '_coconut.typing.Sequence[TeXArg]')]), _coconut.union_variant, Monadic[Unit], Generalizable, LaTeXC):  #155 (line in Coconut source)
    __slots__ = ()  #155 (line in Coconut source)
    _coconut_is_data = True  #155 (line in Coconut source)
    __match_args__ = ('name', 'args')  #155 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #155 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #155 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #155 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #155 (line in Coconut source)
    def __eq__(self, other):  #155 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #155 (line in Coconut source)
    def __hash__(self):  #155 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #155 (line in Coconut source)
    if not TYPE_CHECKING:  #155 (line in Coconut source)
        name: str  #155 (line in Coconut source)
        args: _coconut.typing.Sequence[TeXArg]  #155 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #155 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #155 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #155 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #155 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #155 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (name, args,) = _coconut.data_field_getters(2)  #155 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #155 (line in Coconut source)
        __reduce_ex__ = _coconut.object.__reduce_ex__  #155 (line in Coconut source)
        __reversed__ = _coconut.data_reversed  #155 (line in Coconut source)
        __iter_getitem__ = None  #155 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('name', 'args'))  #155 (line in Coconut source)
class TeXCommS(_coconut_union_LaTeX, _coconut.NamedTuple("TeXCommS", [("name", 'str')]), _coconut.union_variant, Monadic[Unit], Generalizable, LaTeXC):  #156 (line in Coconut source)
    __slots__ = ()  #156 (line in Coconut source)
    _coconut_is_data = True  #156 (line in Coconut source)
    __match_args__ = ('name',)  #156 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #156 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #156 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #156 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #156 (line in Coconut source)
    def __eq__(self, other):  #156 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #156 (line in Coconut source)
    def __hash__(self):  #156 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #156 (line in Coconut source)
    if not TYPE_CHECKING:  #156 (line in Coconut source)
        name: str  #156 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #156 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #156 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #156 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #156 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #156 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (name,) = _coconut.data_field_getters(1)  #156 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #156 (line in Coconut source)
        __reduce_ex__ = _coconut.object.__reduce_ex__  #156 (line in Coconut source)
        __reversed__ = _coconut.data_reversed  #156 (line in Coconut source)
        __iter_getitem__ = None  #156 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('name',))  #156 (line in Coconut source)
class TeXEnv(_coconut_union_LaTeX, _coconut.NamedTuple("TeXEnv", [("name", 'str'), ("args", '_coconut.typing.Sequence[TeXArg]'), ("body", 'LaTeX')]), _coconut.union_variant, Monadic[Unit], Generalizable, LaTeXC):  #157 (line in Coconut source)
    __slots__ = ()  #157 (line in Coconut source)
    _coconut_is_data = True  #157 (line in Coconut source)
    __match_args__ = ('name', 'args', 'body')  #157 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #157 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #157 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #157 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #157 (line in Coconut source)
    def __eq__(self, other):  #157 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #157 (line in Coconut source)
    def __hash__(self):  #157 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #157 (line in Coconut source)
    if not TYPE_CHECKING:  #157 (line in Coconut source)
        name: str  #157 (line in Coconut source)
        args: _coconut.typing.Sequence[TeXArg]  #157 (line in Coconut source)
        body: LaTeX  #157 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #157 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #157 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #157 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #157 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #157 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (name, args, body,) = _coconut.data_field_getters(3)  #157 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #157 (line in Coconut source)
        __reduce_ex__ = _coconut.object.__reduce_ex__  #157 (line in Coconut source)
        __reversed__ = _coconut.data_reversed  #157 (line in Coconut source)
        __iter_getitem__ = None  #157 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('name', 'args', 'body'))  #157 (line in Coconut source)
class TeXMath(_coconut_union_LaTeX, _coconut.NamedTuple("TeXMath", [("kind", 'MathType'), ("body", 'LaTeX')]), _coconut.union_variant, Monadic[Unit], Generalizable, LaTeXC):  #158 (line in Coconut source)
    __slots__ = ()  #158 (line in Coconut source)
    _coconut_is_data = True  #158 (line in Coconut source)
    __match_args__ = ('kind', 'body')  #158 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #158 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #158 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #158 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #158 (line in Coconut source)
    def __eq__(self, other):  #158 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #158 (line in Coconut source)
    def __hash__(self):  #158 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #158 (line in Coconut source)
    if not TYPE_CHECKING:  #158 (line in Coconut source)
        kind: MathType  #158 (line in Coconut source)
        body: LaTeX  #158 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #158 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #158 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #158 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #158 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #158 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (kind, body,) = _coconut.data_field_getters(2)  #158 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #158 (line in Coconut source)
        __reduce_ex__ = _coconut.object.__reduce_ex__  #158 (line in Coconut source)
        __reversed__ = _coconut.data_reversed  #158 (line in Coconut source)
        __iter_getitem__ = None  #158 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('kind', 'body'))  #158 (line in Coconut source)
class TeXLineBreak(_coconut_union_LaTeX, _coconut.NamedTuple("TeXLineBreak", [("space", 'Maybe[Measure]'), ("starred", 'bool')]), _coconut.union_variant, Monadic[Unit], Generalizable, LaTeXC):  #159 (line in Coconut source)
    __slots__ = ()  #159 (line in Coconut source)
    _coconut_is_data = True  #159 (line in Coconut source)
    __match_args__ = ('space', 'starred')  #159 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #159 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #159 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #159 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #159 (line in Coconut source)
    def __eq__(self, other):  #159 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #159 (line in Coconut source)
    def __hash__(self):  #159 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #159 (line in Coconut source)
    if not TYPE_CHECKING:  #159 (line in Coconut source)
        space: Maybe[Measure]  #159 (line in Coconut source)
        starred: bool  #159 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #159 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #159 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #159 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #159 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #159 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (space, starred,) = _coconut.data_field_getters(2)  #159 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #159 (line in Coconut source)
        __reduce_ex__ = _coconut.object.__reduce_ex__  #159 (line in Coconut source)
        __reversed__ = _coconut.data_reversed  #159 (line in Coconut source)
        __iter_getitem__ = None  #159 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('space', 'starred'))  #159 (line in Coconut source)
class TeXBraces(_coconut_union_LaTeX, _coconut.NamedTuple("TeXBraces", [("body", 'LaTeX')]), _coconut.union_variant, Monadic[Unit], Generalizable, LaTeXC):  #160 (line in Coconut source)
    __slots__ = ()  #160 (line in Coconut source)
    _coconut_is_data = True  #160 (line in Coconut source)
    __match_args__ = ('body',)  #160 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #160 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #160 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #160 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #160 (line in Coconut source)
    def __eq__(self, other):  #160 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #160 (line in Coconut source)
    def __hash__(self):  #160 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #160 (line in Coconut source)
    if not TYPE_CHECKING:  #160 (line in Coconut source)
        body: LaTeX  #160 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #160 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #160 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #160 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #160 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #160 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (body,) = _coconut.data_field_getters(1)  #160 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #160 (line in Coconut source)
        __reduce_ex__ = _coconut.object.__reduce_ex__  #160 (line in Coconut source)
        __reversed__ = _coconut.data_reversed  #160 (line in Coconut source)
        __iter_getitem__ = None  #160 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('body',))  #160 (line in Coconut source)
class TeXComment(_coconut_union_LaTeX, _coconut.NamedTuple("TeXComment", [("text", 'str')]), _coconut.union_variant, Monadic[Unit], Generalizable, LaTeXC):  #161 (line in Coconut source)
    __slots__ = ()  #161 (line in Coconut source)
    _coconut_is_data = True  #161 (line in Coconut source)
    __match_args__ = ('text',)  #161 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #161 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #161 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #161 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #161 (line in Coconut source)
    def __eq__(self, other):  #161 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #161 (line in Coconut source)
    def __hash__(self):  #161 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #161 (line in Coconut source)
    if not TYPE_CHECKING:  #161 (line in Coconut source)
        text: str  #161 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #161 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #161 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #161 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #161 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #161 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (text,) = _coconut.data_field_getters(1)  #161 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #161 (line in Coconut source)
        __reduce_ex__ = _coconut.object.__reduce_ex__  #161 (line in Coconut source)
        __reversed__ = _coconut.data_reversed  #161 (line in Coconut source)
        __iter_getitem__ = None  #161 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('text',))  #161 (line in Coconut source)
class TeXSeq(_coconut_union_LaTeX, _coconut.NamedTuple("TeXSeq", [("first", 'LaTeX'), ("rest", 'LaTeX')]), _coconut.union_variant, Monadic[Unit], Generalizable, LaTeXC):  #162 (line in Coconut source)
    __slots__ = ()  #162 (line in Coconut source)
    _coconut_is_data = True  #162 (line in Coconut source)
    __match_args__ = ('first', 'rest')  #162 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #162 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #162 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #162 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #162 (line in Coconut source)
    def __eq__(self, other):  #162 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #162 (line in Coconut source)
    def __hash__(self):  #162 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #162 (line in Coconut source)
    if not TYPE_CHECKING:  #162 (line in Coconut source)
        first: LaTeX  #162 (line in Coconut source)
        rest: LaTeX  #162 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #162 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #162 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #162 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #162 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #162 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (first, rest,) = _coconut.data_field_getters(2)  #162 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #162 (line in Coconut source)
        __reduce_ex__ = _coconut.object.__reduce_ex__  #162 (line in Coconut source)
        __reversed__ = _coconut.data_reversed  #162 (line in Coconut source)
        __iter_getitem__ = None  #162 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('first', 'rest'))  #162 (line in Coconut source)
class TeXEmpty(_coconut_union_LaTeX, _coconut.collections.namedtuple("TeXEmpty", ()), _coconut.union_variant, Monadic[Unit], Generalizable, LaTeXC):  #163 (line in Coconut source)
    __slots__ = ()  #163 (line in Coconut source)
    _coconut_is_data = True  #163 (line in Coconut source)
    __match_args__ = ()  #163 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #163 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #163 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #163 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #163 (line in Coconut source)
    def __eq__(self, other):  #163 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #163 (line in Coconut source)
    def __hash__(self):  #163 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #163 (line in Coconut source)
    if not TYPE_CHECKING:  #163 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #163 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #163 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #163 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #163 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #163 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #163 (line in Coconut source)
        __reduce_ex__ = _coconut.object.__reduce_ex__  #163 (line in Coconut source)
        __reversed__ = _coconut.data_reversed  #163 (line in Coconut source)
        __iter_getitem__ = None  #163 (line in Coconut source)


if TYPE_CHECKING:  #145 (line in Coconut source)
    LaTeX: _coconut.typing.TypeAlias = TeXRaw | TeXComm | TeXCommS | TeXEnv | TeXMath | TeXLineBreak | TeXBraces | TeXComment | TeXSeq | TeXEmpty  #145 (line in Coconut source)
else:  #145 (line in Coconut source)
    _coconut_union_LaTeX.__union_variants__ = (TeXRaw, TeXComm, TeXCommS, TeXEnv, TeXMath, TeXLineBreak, TeXBraces, TeXComment, TeXSeq, TeXEmpty)  #145 (line in Coconut source)
    _coconut_union_LaTeX.__union__ = _coconut_union_LaTeX  #145 (line in Coconut source)
    LaTeX = _coconut_union_LaTeX  #145 (line in Coconut source)

class _coconut_union_TeXArg(_coconut.union_base):  #197 (line in Coconut source)
    """
    data TeXArg = FixArg LaTeX | OptArg LaTeX | MOptArg [LaTeX] | SymArg LaTeX | MSymArg [LaTeX] | ParArg LaTeX | MParArg [LaTeX]
    -- an argument, in braces; square brackets, if it's optional; <>; or ().
    --  Those with an M are any number of them, with commas between them, or
    --  nothing at all if there aren't any
    """  #203 (line in Coconut source)
    __slots__ = ()  #197 (line in Coconut source)
    if TYPE_CHECKING:  #197 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[FixArg], _coconut.typing.Type[OptArg], _coconut.typing.Type[MOptArg], _coconut.typing.Type[SymArg], _coconut.typing.Type[MSymArg], _coconut.typing.Type[ParArg], _coconut.typing.Type[MParArg]], ...]]'  #197 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_TeXArg]]'  #197 (line in Coconut source)
    else:  #197 (line in Coconut source)
        _coconut_union_variants = ('FixArg', 'OptArg', 'MOptArg', 'SymArg', 'MSymArg', 'ParArg', 'MParArg')  #197 (line in Coconut source)

    def __render__(self: TeXArg) -> str:  # pyright: ignore[reportGeneralTypeIssues]  #213 (line in Coconut source)
        return "".join(_arg_pieces(self))  #213 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #197 (line in Coconut source)
if not TYPE_CHECKING: _coconut_union_TeXArg = _coconut.class_named(_coconut_py_str('TeXArg'))(_coconut_union_TeXArg)  #197 (line in Coconut source)
class FixArg(_coconut_union_TeXArg, _coconut.NamedTuple("FixArg", [("arg", 'LaTeX')]), _coconut.union_variant):  #204 (line in Coconut source)
    __slots__ = ()  #204 (line in Coconut source)
    _coconut_is_data = True  #204 (line in Coconut source)
    __match_args__ = ('arg',)  #204 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #204 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #204 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #204 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #204 (line in Coconut source)
    def __eq__(self, other):  #204 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #204 (line in Coconut source)
    def __hash__(self):  #204 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #204 (line in Coconut source)
    if not TYPE_CHECKING:  #204 (line in Coconut source)
        arg: LaTeX  #204 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #204 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #204 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #204 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #204 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #204 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (arg,) = _coconut.data_field_getters(1)  #204 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #204 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('arg',))  #204 (line in Coconut source)
class OptArg(_coconut_union_TeXArg, _coconut.NamedTuple("OptArg", [("arg", 'LaTeX')]), _coconut.union_variant):  #205 (line in Coconut source)
    __slots__ = ()  #205 (line in Coconut source)
    _coconut_is_data = True  #205 (line in Coconut source)
    __match_args__ = ('arg',)  #205 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #205 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #205 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #205 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #205 (line in Coconut source)
    def __eq__(self, other):  #205 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #205 (line in Coconut source)
    def __hash__(self):  #205 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #205 (line in Coconut source)
    if not TYPE_CHECKING:  #205 (line in Coconut source)
        arg: LaTeX  #205 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #205 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #205 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #205 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #205 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #205 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (arg,) = _coconut.data_field_getters(1)  #205 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #205 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('arg',))  #205 (line in Coconut source)
class MOptArg(_coconut_union_TeXArg, _coconut.NamedTuple("MOptArg", [("args", '_coconut.typing.Sequence[LaTeX]')]), _coconut.union_variant):  #206 (line in Coconut source)
    __slots__ = ()  #206 (line in Coconut source)
    _coconut_is_data = True  #206 (line in Coconut source)
    __match_args__ = ('args',)  #206 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #206 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #206 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #206 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #206 (line in Coconut source)
    def __eq__(self, other):  #206 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #206 (line in Coconut source)
    def __hash__(self):  #206 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #206 (line in Coconut source)
    if not TYPE_CHECKING:  #206 (line in Coconut source)
        args: _coconut.typing.Sequence[LaTeX]  #206 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #206 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #206 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #206 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #206 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #206 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (args,) = _coconut.data_field_getters(1)  #206 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #206 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('args',))  #206 (line in Coconut source)
class SymArg(_coconut_union_TeXArg, _coconut.NamedTuple("SymArg", [("arg", 'LaTeX')]), _coconut.union_variant):  #207 (line in Coconut source)
    __slots__ = ()  #207 (line in Coconut source)
    _coconut_is_data = True  #207 (line in Coconut source)
    __match_args__ = ('arg',)  #207 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #207 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #207 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #207 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #207 (line in Coconut source)
    def __eq__(self, other):  #207 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #207 (line in Coconut source)
    def __hash__(self):  #207 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #207 (line in Coconut source)
    if not TYPE_CHECKING:  #207 (line in Coconut source)
        arg: LaTeX  #207 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #207 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #207 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #207 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #207 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #207 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (arg,) = _coconut.data_field_getters(1)  #207 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #207 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('arg',))  #207 (line in Coconut source)
class MSymArg(_coconut_union_TeXArg, _coconut.NamedTuple("MSymArg", [("args", '_coconut.typing.Sequence[LaTeX]')]), _coconut.union_variant):  #208 (line in Coconut source)
    __slots__ = ()  #208 (line in Coconut source)
    _coconut_is_data = True  #208 (line in Coconut source)
    __match_args__ = ('args',)  #208 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #208 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #208 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #208 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #208 (line in Coconut source)
    def __eq__(self, other):  #208 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #208 (line in Coconut source)
    def __hash__(self):  #208 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #208 (line in Coconut source)
    if not TYPE_CHECKING:  #208 (line in Coconut source)
        args: _coconut.typing.Sequence[LaTeX]  #208 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #208 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #208 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #208 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #208 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #208 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (args,) = _coconut.data_field_getters(1)  #208 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #208 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('args',))  #208 (line in Coconut source)
class ParArg(_coconut_union_TeXArg, _coconut.NamedTuple("ParArg", [("arg", 'LaTeX')]), _coconut.union_variant):  #209 (line in Coconut source)
    __slots__ = ()  #209 (line in Coconut source)
    _coconut_is_data = True  #209 (line in Coconut source)
    __match_args__ = ('arg',)  #209 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #209 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #209 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #209 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #209 (line in Coconut source)
    def __eq__(self, other):  #209 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #209 (line in Coconut source)
    def __hash__(self):  #209 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #209 (line in Coconut source)
    if not TYPE_CHECKING:  #209 (line in Coconut source)
        arg: LaTeX  #209 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #209 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #209 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #209 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #209 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #209 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (arg,) = _coconut.data_field_getters(1)  #209 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #209 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('arg',))  #209 (line in Coconut source)
class MParArg(_coconut_union_TeXArg, _coconut.NamedTuple("MParArg", [("args", '_coconut.typing.Sequence[LaTeX]')]), _coconut.union_variant):  #210 (line in Coconut source)
    __slots__ = ()  #210 (line in Coconut source)
    _coconut_is_data = True  #210 (line in Coconut source)
    __match_args__ = ('args',)  #210 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #210 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #210 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #210 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #210 (line in Coconut source)
    def __eq__(self, other):  #210 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #210 (line in Coconut source)
    def __hash__(self):  #210 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #210 (line in Coconut source)
    if not TYPE_CHECKING:  #210 (line in Coconut source)
        args: _coconut.typing.Sequence[LaTeX]  #210 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #210 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #210 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #210 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #210 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #210 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (args,) = _coconut.data_field_getters(1)  #210 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #210 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('args',))  #210 (line in Coconut source)

if TYPE_CHECKING:  #197 (line in Coconut source)
    TeXArg: _coconut.typing.TypeAlias = FixArg | OptArg | MOptArg | SymArg | MSymArg | ParArg | MParArg  #197 (line in Coconut source)
else:  #197 (line in Coconut source)
    _coconut_union_TeXArg.__union_variants__ = (FixArg, OptArg, MOptArg, SymArg, MSymArg, ParArg, MParArg)  #197 (line in Coconut source)
    _coconut_union_TeXArg.__union__ = _coconut_union_TeXArg  #197 (line in Coconut source)
    TeXArg = _coconut_union_TeXArg  #197 (line in Coconut source)

@_coconut_tco  #216 (line in Coconut source)
def spine(l: LaTeX) -> _coconut.typing.Iterable[LaTeX]:  #216 (line in Coconut source)
    """What a piece of LaTeX is a sequence of, which is only itself if it's not a TeXSeq."""  #217 (line in Coconut source)
    return _coconut_tail_call_of(unfold)(_off_the_front, l)  #218 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(spine)  #216 (line in Coconut source)


if TYPE_CHECKING:  #221 (line in Coconut source)
    def _off_the_front(l: _coconut.typing.Optional[LaTeX]) -> _coconut.typing.Optional[(_coconut.typing.Tuple[LaTeX, _coconut.typing.Optional[LaTeX]])]:  #221 (line in Coconut source)

        if l is None:  #223 (line in Coconut source)
            return None  #223 (line in Coconut source)
        if _coconut.isinstance(l, TeXSeq):  #224 (line in Coconut source)
            first = l.first  #224 (line in Coconut source)
            rest = l.rest  #224 (line in Coconut source)
            return (first, rest)  #224 (line in Coconut source)
        return (l, None)  #225 (line in Coconut source)


else:  #221 (line in Coconut source)
    @_coconut_match_params('0 l', {"l": '_coconut.typing.Optional[LaTeX]', "return": '_coconut.typing.Optional[(_coconut.typing.Tuple[LaTeX, _coconut.typing.Optional[LaTeX]])]'})  #221 (line in Coconut source)
    def _off_the_front(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #221 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #221 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #221 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #221 (line in Coconut source)
        if not _coconut_match_check_0:  #223 (line in Coconut source)
            if _coconut_match_args_len == 1:  #223 (line in Coconut source)
                if _coconut_match_args[0] is None:  #223 (line in Coconut source)
                    if not _coconut_match_kwargs:  #223 (line in Coconut source)
                        _coconut_match_check_0 = True  #223 (line in Coconut source)
            if _coconut_match_check_0:  #223 (line in Coconut source)

                return None  #223 (line in Coconut source)

        if not _coconut_match_check_0:  #224 (line in Coconut source)
            if _coconut_match_args_len == 1:  #224 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[0]  #224 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_0, TeXSeq):  #224 (line in Coconut source)
                    _coconut_match_temp_1 = _coconut_match_data_fields(_coconut_match_temp_0, TeXSeq, 'TeXSeq', 2)  #224 (line in Coconut source)
                    if _coconut_match_temp_1 is not None:  #224 (line in Coconut source)
                        _coconut_match_set_name_first = _coconut_match_temp_1[0]  #224 (line in Coconut source)
                        _coconut_match_set_name_rest = _coconut_match_temp_1[1]  #224 (line in Coconut source)
                        if not _coconut_match_kwargs:  #224 (line in Coconut source)
                            _coconut_match_check_0 = True  #224 (line in Coconut source)
            if _coconut_match_check_0:  #224 (line in Coconut source)
                first = _coconut_match_set_name_first  #224 (line in Coconut source)
                rest = _coconut_match_set_name_rest  #224 (line in Coconut source)

                return (first, rest)  #224 (line in Coconut source)

        if not _coconut_match_check_0:  #225 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("l" in _coconut_match_kwargs)):  #225 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("l")  #225 (line in Coconut source)
                _coconut_match_set_name_l = _coconut_match_temp_2  #225 (line in Coconut source)
                if not _coconut_match_kwargs:  #225 (line in Coconut source)
                    _coconut_match_check_0 = True  #225 (line in Coconut source)
            if _coconut_match_check_0:  #225 (line in Coconut source)
                l = _coconut_match_set_name_l  #225 (line in Coconut source)

                return (l, None)  #225 (line in Coconut source)



        if _coconut_match_check_0 is False:  #221 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _off_the_front', _coconut_match_args, _coconut_match_kwargs)  #221 (line in Coconut source)




def _followed_by(rest: LaTeX, first: LaTeX) -> LaTeX:  #228 (line in Coconut source)
    return TeXSeq(first, rest)  #228 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_followed_by)  #228 (line in Coconut source)


if TYPE_CHECKING:  #231 (line in Coconut source)
    def _append(l: LaTeX, other: LaTeX) -> LaTeX:  #231 (line in Coconut source)
        """(<>), which keeps sequences nested to the right, however they were put together."""  #231 (line in Coconut source)

        if _coconut.isinstance(other, TeXEmpty):  #234 (line in Coconut source)
            return l  #234 (line in Coconut source)
        *_coconut_where_front_0, _coconut_where_last_0 = spine(l)  #236 (line in Coconut source)
        _coconut_where_parts_0 = _coconut_where_front_0 if _coconut_where_last_0 == TeXEmpty() else [*_coconut_where_front_0, _coconut_where_last_0]  #237 (line in Coconut source)


        return reduce(_followed_by, reversed(_coconut_where_parts_0), other)  #235 (line in Coconut source)

else:  #231 (line in Coconut source)
    @_coconut_match_params('0 l, other', {"l": 'LaTeX', "other": 'LaTeX', "return": 'LaTeX'})  #231 (line in Coconut source)
    def _append(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #231 (line in Coconut source)
        """(<>), which keeps sequences nested to the right, however they were put together."""  #231 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #231 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #231 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #231 (line in Coconut source)
        if not _coconut_match_check_1:  #234 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("l" not in _coconut_match_kwargs):  #234 (line in Coconut source)
                _coconut_match_set_name_l = _coconut_match_args[0]  #234 (line in Coconut source)
                _coconut_match_temp_3 = _coconut_match_args[1]  #234 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_3, TeXEmpty):  #234 (line in Coconut source)
                    _coconut_match_temp_4 = _coconut_match_data_fields(_coconut_match_temp_3, TeXEmpty, 'TeXEmpty', 0)  #234 (line in Coconut source)
                    if _coconut_match_temp_4 is not None:  #234 (line in Coconut source)
                        if not _coconut_match_kwargs:  #234 (line in Coconut source)
                            _coconut_match_check_1 = True  #234 (line in Coconut source)
            if _coconut_match_check_1:  #234 (line in Coconut source)
                l = _coconut_match_set_name_l  #234 (line in Coconut source)

                return l  #234 (line in Coconut source)

        if not _coconut_match_check_1:  #235 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("l" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("other" in _coconut_match_kwargs)):  #235 (line in Coconut source)
                _coconut_match_temp_5 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("l")  #235 (line in Coconut source)
                _coconut_match_temp_6 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("other")  #235 (line in Coconut source)
                _coconut_match_set_name_l = _coconut_match_temp_5  #235 (line in Coconut source)
                _coconut_match_set_name_other = _coconut_match_temp_6  #235 (line in Coconut source)
                if not _coconut_match_kwargs:  #235 (line in Coconut source)
                    _coconut_match_check_1 = True  #235 (line in Coconut source)
            if _coconut_match_check_1:  #235 (line in Coconut source)
                l = _coconut_match_set_name_l  #235 (line in Coconut source)
                other = _coconut_match_set_name_other  #235 (line in Coconut source)

                *_coconut_where_front_0, _coconut_where_last_0 = spine(l)  #236 (line in Coconut source)
                _coconut_where_parts_0 = _coconut_where_front_0 if _coconut_where_last_0 == TeXEmpty() else [*_coconut_where_front_0, _coconut_where_last_0]  #237 (line in Coconut source)


                return reduce(_followed_by, reversed(_coconut_where_parts_0), other)  #235 (line in Coconut source)


        if _coconut_match_check_1 is False:  #231 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _append', _coconut_match_args, _coconut_match_kwargs)  #231 (line in Coconut source)




if TYPE_CHECKING:  #240 (line in Coconut source)
    @_coconut_tco  #240 (line in Coconut source)
    def _mappend(l: LaTeX, other: T.Any) -> T.Any:  #240 (line in Coconut source)

        _coconut_case_instance_0 = _coconut.instance_of(LaTeX, _coconut.typing.cast(LaTeX, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #242 (line in Coconut source)
        if _coconut.is_instance(other, _coconut_case_instance_0):  #242 (line in Coconut source)
            _coconut_case_other_0 = other  #242 (line in Coconut source)
            return _append(l, _coconut_case_other_0)  #242 (line in Coconut source)
        # (an action that writes LaTeX, which this turns into too)
        return mappend((asTypeOf)(l, other), other)  #244 (line in Coconut source)


else:  #240 (line in Coconut source)
    @_coconut_tco  #240 (line in Coconut source)
    @_coconut_match_params('0 l, other', {"l": 'LaTeX', "other": 'T.Any', "return": 'T.Any'})  #240 (line in Coconut source)
    def _mappend(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #240 (line in Coconut source)

        _coconut_match_check_2 = False  # type: _coconut.bool  #240 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #240 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #240 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #240 (line in Coconut source)
        if not _coconut_match_check_2:  #242 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #242 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("l" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("other" in _coconut_match_kwargs)):  #242 (line in Coconut source)
                _coconut_match_temp_7 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("l")  #242 (line in Coconut source)
                _coconut_match_temp_8 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("other")  #242 (line in Coconut source)
                _coconut_match_set_name_l = _coconut_match_temp_7  #242 (line in Coconut source)
                if (_coconut.isinstance)(_coconut_match_temp_8, LaTeX):  #242 (line in Coconut source)
                    _coconut_match_set_name_other = _coconut_match_temp_8  #242 (line in Coconut source)
                    if not _coconut_match_kwargs:  #242 (line in Coconut source)
                        _coconut_match_check_2 = True  #242 (line in Coconut source)
            if _coconut_match_check_2:  #242 (line in Coconut source)
                l = _coconut_match_set_name_l  #242 (line in Coconut source)
                other = _coconut_match_set_name_other  #242 (line in Coconut source)

                return _coconut_tail_call_of(_append)(l, other)  #242 (line in Coconut source)


        if not _coconut_match_check_2:  #244 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #244 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("l" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("other" in _coconut_match_kwargs)):  #244 (line in Coconut source)
                _coconut_match_temp_9 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("l")  #244 (line in Coconut source)
                _coconut_match_temp_10 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("other")  #244 (line in Coconut source)
                _coconut_match_set_name_l = _coconut_match_temp_9  #244 (line in Coconut source)
                _coconut_match_set_name_other = _coconut_match_temp_10  #244 (line in Coconut source)
                if not _coconut_match_kwargs:  #244 (line in Coconut source)
                    _coconut_match_check_2 = True  #244 (line in Coconut source)
            if _coconut_match_check_2:  #244 (line in Coconut source)
                l = _coconut_match_set_name_l  #244 (line in Coconut source)
                other = _coconut_match_set_name_other  #244 (line in Coconut source)

                return _coconut_tail_call_of(mappend)((asTypeOf)(l, other), other)  #244 (line in Coconut source)



        if _coconut_match_check_2 is False:  #240 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _mappend', _coconut_match_args, _coconut_match_kwargs)  #240 (line in Coconut source)




def joined(ls: _coconut.typing.Iterable[LaTeX]) -> LaTeX:  #247 (line in Coconut source)
    """mconcat, for LaTeX."""  #248 (line in Coconut source)
    return reduce(lambda rest, l: _append(l, rest), reversed(tuple(ls)), TeXEmpty())  #249 (line in Coconut source)


# Anything as LaTeX:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(joined)  #247 (line in Coconut source)


if TYPE_CHECKING:  #255 (line in Coconut source)
    @_coconut.typing.overload  #255 (line in Coconut source)
    @_coconut_tco  #255 (line in Coconut source)
    def toLaTeXC(x: _coconut.typing.Union[str, int, float, LaTeX]) -> LaTeX:  #255 (line in Coconut source)
        """
    What a str (which is escaped), a number, or a placeholder is, as LaTeX or an action
    that writes it; anything that's one of those already stays as it is.
    """  #255 (line in Coconut source)

        _coconut_case_fields_0 = _coconut_match_fields(None, Mempty, 'Mempty', 0)  # type: _coconut_matched_fields  #267 (line in Coconut source)
        _coconut_case_instance_1 = _coconut.instance_of(LaTeX, _coconut.typing.cast(LaTeX, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #262 (line in Coconut source)
        if _coconut.is_instance(x, _coconut_case_instance_1):  #262 (line in Coconut source)
            _coconut.match_must_fit(_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Union[str, int, float, LaTeX], None)), LaTeX) or _coconut.instance_fits(_coconut.exactly(_coconut.instance_of(LaTeX, _coconut.typing.cast(LaTeX, None))), _coconut.typing.cast(str, None)) or _coconut.instance_fits(_coconut.exactly(_coconut.instance_of(LaTeX, _coconut.typing.cast(LaTeX, None))), _coconut.typing.cast(int, None)) or _coconut.instance_fits(_coconut.exactly(_coconut.instance_of(LaTeX, _coconut.typing.cast(LaTeX, None))), _coconut.typing.cast(float, None)) or _coconut.instance_fits(_coconut.exactly(_coconut.instance_of(LaTeX, _coconut.typing.cast(LaTeX, None))), _coconut.typing.cast(LaTeX, None)))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #262 (line in Coconut source)
            _coconut_case_x_0 = x  #262 (line in Coconut source)
            return _coconut_case_x_0  #262 (line in Coconut source)
        if _coconut.isinstance(x, str):  #263 (line in Coconut source)
            _coconut.match_must_fit(_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Union[str, int, float, LaTeX], None)), str) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(str, None)), _coconut.typing.cast(str, None)) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(str, None)), _coconut.typing.cast(int, None)) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(str, None)), _coconut.typing.cast(float, None)) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(str, None)), _coconut.typing.cast(LaTeX, None)))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #263 (line in Coconut source)
            _coconut_case_x_1 = x  #263 (line in Coconut source)
            return TeXRaw(protectString(_coconut_case_x_1))  #263 (line in Coconut source)
        if _coconut.bool():  #264 (line in Coconut source)
            _coconut.match_must_fit(_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Union[str, int, float, LaTeX], None)), int) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(int, None)), _coconut.typing.cast(str, None)) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(int, None)), _coconut.typing.cast(int, None)) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(int, None)), _coconut.typing.cast(float, None)) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(int, None)), _coconut.typing.cast(LaTeX, None)) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Union[str, int, float, LaTeX], None)), float) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(float, None)), _coconut.typing.cast(str, None)) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(float, None)), _coconut.typing.cast(int, None)) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(float, None)), _coconut.typing.cast(float, None)) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(float, None)), _coconut.typing.cast(LaTeX, None)) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Union[str, int, float, LaTeX], None)), _Fraction) or _coconut.instance_fits(_coconut.exactly(_coconut.instance_of(_Fraction, _coconut.typing.cast(_Fraction, None))), _coconut.typing.cast(str, None)) or _coconut.instance_fits(_coconut.exactly(_coconut.instance_of(_Fraction, _coconut.typing.cast(_Fraction, None))), _coconut.typing.cast(int, None)) or _coconut.instance_fits(_coconut.exactly(_coconut.instance_of(_Fraction, _coconut.typing.cast(_Fraction, None))), _coconut.typing.cast(float, None)) or _coconut.instance_fits(_coconut.exactly(_coconut.instance_of(_Fraction, _coconut.typing.cast(_Fraction, None))), _coconut.typing.cast(LaTeX, None)))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #264 (line in Coconut source)
            _coconut_case_x_2 = _coconut_sentinel  #264 (line in Coconut source)
            if not (_coconut.isinstance)(_coconut_case_x_2, bool):  #264 (line in Coconut source)
                raise _coconut.NotImplementedError  #264 (line in Coconut source)
        _coconut_case_instance_2 = _coconut.instance_of(Mempty, _coconut.typing.cast(Mempty, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #267 (line in Coconut source)
        if _coconut.is_instance(x, _coconut_case_instance_2):  #267 (line in Coconut source)
            _coconut.match_must_fit(_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Union[str, int, float, LaTeX], None)), Mempty) or _coconut.instance_fits(_coconut.exactly(_coconut.instance_of(Mempty, _coconut.typing.cast(Mempty, None))), _coconut.typing.cast(str, None)) or _coconut.instance_fits(_coconut.exactly(_coconut.instance_of(Mempty, _coconut.typing.cast(Mempty, None))), _coconut.typing.cast(int, None)) or _coconut.instance_fits(_coconut.exactly(_coconut.instance_of(Mempty, _coconut.typing.cast(Mempty, None))), _coconut.typing.cast(float, None)) or _coconut.instance_fits(_coconut.exactly(_coconut.instance_of(Mempty, _coconut.typing.cast(Mempty, None))), _coconut.typing.cast(LaTeX, None)))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #267 (line in Coconut source)
            return TeXEmpty()  #267 (line in Coconut source)
        _coconut_case_x_3 = _coconut_sentinel  #268 (line in Coconut source)
        if (defines)(_coconut_case_x_3, "__liftListL__"):  #268 (line in Coconut source)
            return _coconut_case_x_3  #268 (line in Coconut source)
        _coconut_case_instance_3 = _coconut.instance_of(Polymorphic, _coconut.typing.cast(Polymorphic, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #269 (line in Coconut source)
        if _coconut.is_instance(x, _coconut_case_instance_3):  #269 (line in Coconut source)
            _coconut.match_must_fit(_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Union[str, int, float, LaTeX], None)), Polymorphic) or _coconut.instance_fits(_coconut.exactly(_coconut.instance_of(Polymorphic, _coconut.typing.cast(Polymorphic, None))), _coconut.typing.cast(str, None)) or _coconut.instance_fits(_coconut.exactly(_coconut.instance_of(Polymorphic, _coconut.typing.cast(Polymorphic, None))), _coconut.typing.cast(int, None)) or _coconut.instance_fits(_coconut.exactly(_coconut.instance_of(Polymorphic, _coconut.typing.cast(Polymorphic, None))), _coconut.typing.cast(float, None)) or _coconut.instance_fits(_coconut.exactly(_coconut.instance_of(Polymorphic, _coconut.typing.cast(Polymorphic, None))), _coconut.typing.cast(LaTeX, None)))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #269 (line in Coconut source)
            _coconut.match_must_be_first(_coconut.maybe_fits((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(T.Any, None)), Polymorphic) or _coconut.instance_fits(_coconut.exactly(_coconut.instance_of(Polymorphic, _coconut.typing.cast(Polymorphic, None))), _coconut.typing.cast(T.Any, None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #269 (line in Coconut source)
            _coconut_case_x_4 = _coconut_sentinel  #269 (line in Coconut source)
            return (asTypeOf)(_coconut_case_x_4, _an_action())  #269 (line in Coconut source)
        raise _coconut.NotImplementedError  #270 (line in Coconut source)
    @_coconut.typing.overload  #255 (line in Coconut source)
    @_coconut_tco  #255 (line in Coconut source)
    def toLaTeXC(x: T.Any) -> T.Any:  #255 (line in Coconut source)
        """
    What a str (which is escaped), a number, or a placeholder is, as LaTeX or an action
    that writes it; anything that's one of those already stays as it is.
    """  #255 (line in Coconut source)

        _coconut_case_instance_4 = _coconut.instance_of(LaTeX, _coconut.typing.cast(LaTeX, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #262 (line in Coconut source)
        if _coconut.is_instance(x, _coconut_case_instance_4):  #262 (line in Coconut source)
            _coconut.match_must_fit(_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(T.Any, None)), LaTeX) or _coconut.instance_fits(_coconut.exactly(_coconut.instance_of(LaTeX, _coconut.typing.cast(LaTeX, None))), _coconut.typing.cast(T.Any, None)))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #262 (line in Coconut source)
            _coconut.match_must_be_first((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Union[str, int, float, LaTeX], None)), LaTeX) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Union[str, int, float, LaTeX], None)), _coconut.instance_of(LaTeX, _coconut.typing.cast(LaTeX, None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #262 (line in Coconut source)
            _coconut_case_x_0 = x  #262 (line in Coconut source)
            return _coconut_case_x_0  #262 (line in Coconut source)
        if _coconut.isinstance(x, str):  #263 (line in Coconut source)
            _coconut.match_must_fit(_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(T.Any, None)), str) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(str, None)), _coconut.typing.cast(T.Any, None)))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #263 (line in Coconut source)
            _coconut.match_must_be_first((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Union[str, int, float, LaTeX], None)), str) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Union[str, int, float, LaTeX], None)), _coconut.typing.cast(str, None))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #263 (line in Coconut source)
            _coconut_case_x_1 = x  #263 (line in Coconut source)
            return TeXRaw(protectString(_coconut_case_x_1))  #263 (line in Coconut source)
        _coconut_case_item_0 = x  #264 (line in Coconut source)
        if _coconut.bool():  #264 (line in Coconut source)
            _coconut.match_must_fit(_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(T.Any, None)), int) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(int, None)), _coconut.typing.cast(T.Any, None)) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(T.Any, None)), float) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(float, None)), _coconut.typing.cast(T.Any, None)) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(T.Any, None)), _Fraction) or _coconut.instance_fits(_coconut.exactly(_coconut.instance_of(_Fraction, _coconut.typing.cast(_Fraction, None))), _coconut.typing.cast(T.Any, None)))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #264 (line in Coconut source)
            _coconut.match_must_be_first((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Union[str, int, float, LaTeX], None)), int) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Union[str, int, float, LaTeX], None)), _coconut.typing.cast(int, None))) and (_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Union[str, int, float, LaTeX], None)), float) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Union[str, int, float, LaTeX], None)), _coconut.typing.cast(float, None))) and (_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Union[str, int, float, LaTeX], None)), _Fraction) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Union[str, int, float, LaTeX], None)), _coconut.instance_of(_Fraction, _coconut.typing.cast(_Fraction, None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #264 (line in Coconut source)
            _coconut_case_x_2 = _coconut_sentinel  #264 (line in Coconut source)
            if not (_coconut.isinstance)(_coconut_case_x_2, bool):  #264 (line in Coconut source)
                raise _coconut.NotImplementedError  #264 (line in Coconut source)
        _coconut_case_instance_5 = _coconut.instance_of(Mempty, _coconut.typing.cast(Mempty, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #267 (line in Coconut source)
        if _coconut.is_instance(x, _coconut_case_instance_5):  #267 (line in Coconut source)
            raise _coconut.NotImplementedError  #267 (line in Coconut source)
        if _coconut.bool():  #268 (line in Coconut source)
            raise _coconut.NotImplementedError  #268 (line in Coconut source)
        _coconut_case_instance_6 = _coconut.instance_of(Polymorphic, _coconut.typing.cast(Polymorphic, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #269 (line in Coconut source)
        if _coconut.is_instance(x, _coconut_case_instance_6):  #269 (line in Coconut source)
            _coconut.match_must_fit(_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(T.Any, None)), Polymorphic) or _coconut.instance_fits(_coconut.exactly(_coconut.instance_of(Polymorphic, _coconut.typing.cast(Polymorphic, None))), _coconut.typing.cast(T.Any, None)))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #269 (line in Coconut source)
            _coconut.match_must_be_first((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Union[str, int, float, LaTeX], None)), Polymorphic) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Union[str, int, float, LaTeX], None)), _coconut.instance_of(Polymorphic, _coconut.typing.cast(Polymorphic, None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #269 (line in Coconut source)
            _coconut.match_must_be_first(_coconut.maybe_fits((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Union[str, int, float, LaTeX], None)), Polymorphic) or _coconut.instance_fits(_coconut.exactly(_coconut.instance_of(Polymorphic, _coconut.typing.cast(Polymorphic, None))), _coconut.typing.cast(str, None)) or _coconut.instance_fits(_coconut.exactly(_coconut.instance_of(Polymorphic, _coconut.typing.cast(Polymorphic, None))), _coconut.typing.cast(int, None)) or _coconut.instance_fits(_coconut.exactly(_coconut.instance_of(Polymorphic, _coconut.typing.cast(Polymorphic, None))), _coconut.typing.cast(float, None)) or _coconut.instance_fits(_coconut.exactly(_coconut.instance_of(Polymorphic, _coconut.typing.cast(Polymorphic, None))), _coconut.typing.cast(LaTeX, None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #269 (line in Coconut source)
            _coconut_case_x_4 = _coconut_sentinel  #269 (line in Coconut source)
            return (asTypeOf)(_coconut_case_x_4, _an_action())  #269 (line in Coconut source)
        raise _coconut.NotImplementedError  #270 (line in Coconut source)
    @_coconut_tco  #255 (line in Coconut source)
    def toLaTeXC(*_coconut_args: _coconut.typing.Any, **_coconut_kwargs: _coconut.typing.Any):  #255 (line in Coconut source)
        """
    What a str (which is escaped), a number, or a placeholder is, as LaTeX or an action
    that writes it; anything that's one of those already stays as it is.
    """  #255 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #255 (line in Coconut source)
else:  #255 (line in Coconut source)
    @_coconut_tco  #255 (line in Coconut source)
    @_coconut_match_params(('0 x', '1 _coconut_match_arg_0'))  #255 (line in Coconut source)
    def toLaTeXC(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #255 (line in Coconut source)
        """
    What a str (which is escaped), a number, or a placeholder is, as LaTeX or an action
    that writes it; anything that's one of those already stays as it is.
    """  #255 (line in Coconut source)

        _coconut_match_check_3 = False  # type: _coconut.bool  #255 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #255 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #255 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #255 (line in Coconut source)
        if not _coconut_match_check_3:  #262 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #262 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #262 (line in Coconut source)
                _coconut_match_temp_11 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #262 (line in Coconut source)
                if (_coconut.isinstance)(_coconut_match_temp_11, LaTeX):  #262 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_11  #262 (line in Coconut source)
                    if not _coconut_match_kwargs:  #262 (line in Coconut source)
                        _coconut_match_check_3 = True  #262 (line in Coconut source)
            if _coconut_match_check_3:  #262 (line in Coconut source)
                x = _coconut_match_set_name_x  #262 (line in Coconut source)

                return x  #262 (line in Coconut source)

        if not _coconut_match_check_3:  #263 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #263 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #263 (line in Coconut source)
                _coconut_match_temp_12 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #263 (line in Coconut source)
                if (_coconut.isinstance)(_coconut_match_temp_12, str):  #263 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_12  #263 (line in Coconut source)
                    if not _coconut_match_kwargs:  #263 (line in Coconut source)
                        _coconut_match_check_3 = True  #263 (line in Coconut source)
            if _coconut_match_check_3:  #263 (line in Coconut source)
                x = _coconut_match_set_name_x  #263 (line in Coconut source)

                return TeXRaw(protectString(x))  #263 (line in Coconut source)

        if not _coconut_match_check_3:  #264 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #264 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #264 (line in Coconut source)
                _coconut_match_temp_13 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #264 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_13, (int, float, _Fraction)):  #264 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_13  #264 (line in Coconut source)
                    if not _coconut_match_kwargs:  #264 (line in Coconut source)
                        _coconut_match_check_3 = True  #264 (line in Coconut source)
            if _coconut_match_check_3:  #264 (line in Coconut source)
                x = _coconut_match_set_name_x  #264 (line in Coconut source)
                if not (_coconut.isinstance)(x, bool):  #264 (line in Coconut source)

                    return TeXRaw(  #264 (line in Coconut source)
                        render_number(x))  #265 (line in Coconut source)
                else:  #264 (line in Coconut source)
                    _coconut_match_check_3 = False  #264 (line in Coconut source)

        if not _coconut_match_check_3:  #267 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #267 (line in Coconut source)
            if _coconut_match_args_len == 1:  #267 (line in Coconut source)
                _coconut_match_temp_14 = _coconut_match_args[0]  #267 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_14, Mempty if TYPE_CHECKING or _coconut_type(Mempty) is _coconut_type else _coconut_checkable(Mempty)):  #267 (line in Coconut source)
                    _coconut_match_temp_15 = _coconut_match_fields(_coconut_match_temp_14, Mempty, 'Mempty', 0)  # type: _coconut_matched_fields  #267 (line in Coconut source)
                    if _coconut_match_temp_15 is not None:  #267 (line in Coconut source)
                        if not _coconut_match_kwargs:  #267 (line in Coconut source)
                            _coconut_match_check_3 = True  #267 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_15 is None:  #267 (line in Coconut source)
                        _coconut_match_check_3 = None  #267 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_14, Mempty, 'Mempty', 0, ())  #267 (line in Coconut source)
            if _coconut_match_check_3:  #267 (line in Coconut source)

                return TeXEmpty()  #267 (line in Coconut source)

        if not _coconut_match_check_3:  #268 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #268 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #268 (line in Coconut source)
                _coconut_match_temp_16 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #268 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_16  #268 (line in Coconut source)
                if not _coconut_match_kwargs:  #268 (line in Coconut source)
                    _coconut_match_check_3 = True  #268 (line in Coconut source)
            if _coconut_match_check_3:  #268 (line in Coconut source)
                x = _coconut_match_set_name_x  #268 (line in Coconut source)
                if (defines)(x, "__liftListL__"):  #268 (line in Coconut source)

                    return x  #268 (line in Coconut source)
                else:  #268 (line in Coconut source)
                    _coconut_match_check_3 = False  #268 (line in Coconut source)

        if not _coconut_match_check_3:  #269 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #269 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #269 (line in Coconut source)
                _coconut_match_temp_17 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #269 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_17, Polymorphic):  #269 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_17  #269 (line in Coconut source)
                    if not _coconut_match_kwargs:  #269 (line in Coconut source)
                        _coconut_match_check_3 = True  #269 (line in Coconut source)
            if _coconut_match_check_3:  #269 (line in Coconut source)
                x = _coconut_match_set_name_x  #269 (line in Coconut source)

                return _coconut_tail_call_of((asTypeOf))(x, _an_action())  #269 (line in Coconut source)

        if not _coconut_match_check_3:  #270 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #270 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #270 (line in Coconut source)
                _coconut_match_temp_18 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #270 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_18  #270 (line in Coconut source)
                if not _coconut_match_kwargs:  #270 (line in Coconut source)
                    _coconut_match_check_3 = True  #270 (line in Coconut source)
            if _coconut_match_check_3:  #270 (line in Coconut source)
                x = _coconut_match_set_name_x  #270 (line in Coconut source)

                return _coconut_tail_call_of(noInstance)("LaTeXC", x)  #270 (line in Coconut source)



        if not _coconut_match_check_3:  #255 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def toLaTeXC', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_3 is None and _coconut_match_left_out_0)  #255 (line in Coconut source)




@_coconut_tco  #273 (line in Coconut source)
def _an_action() -> T.Any:  #273 (line in Coconut source)
    from prelude.Text.LaTeX.Base.Writer import LaTeXT  #274 (line in Coconut source)
    return _coconut_tail_call_of(LaTeXT.__pure__)(())  #275 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_an_action)  #273 (line in Coconut source)


@_coconut_tco  #278 (line in Coconut source)
def liftListL(func: _coconut.typing.Callable[[_coconut.typing.Sequence[LaTeX]], LaTeX], ls: _coconut.typing.Iterable[T.Any]) -> T.Any:  #278 (line in Coconut source)
    """
    liftListL :: LaTeXC l => ([LaTeX] -> LaTeX) -> [l] -> l
    -- a function of pieces of LaTeX, for anything that's LaTeX: the result is an
    --  action if any of the arguments are
    """  #283 (line in Coconut source)
    _coconut_where_parts_1 = tuple(map(toLaTeXC, ls))  #285 (line in Coconut source)
    _coconut_where_example_0 = next((x for x in _coconut_where_parts_1 if not (_coconut.isinstance)(x, LaTeX)), TeXEmpty())  #286 (line in Coconut source)


    return _coconut_tail_call_of(method(_coconut_where_example_0, "__liftListL__"))(func, _coconut_where_parts_1)  #284 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(liftListL)  #278 (line in Coconut source)


@_coconut_tco  #289 (line in Coconut source)
def liftL(func: _coconut.typing.Callable[[LaTeX], LaTeX], *ls: T.Any) -> T.Any:  #289 (line in Coconut source)
    """
    liftL :: LaTeXC l => (LaTeX -> LaTeX) -> l -> l
    -- (if there are more arguments, they go one after the other)
    """  #293 (line in Coconut source)
    return _coconut_tail_call_of(liftListL)(_coconut_base_compose(joined, (func, 0, False)), ls)  #294 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(liftL)  #289 (line in Coconut source)


@_coconut_tco  #297 (line in Coconut source)
def _between(symbol: str, x: T.Any, y: T.Any) -> T.Any:  #297 (line in Coconut source)
    if TYPE_CHECKING:  #297 (line in Coconut source)
        _coconut_lambda_0 = (lambda _coconut_lambda_arg_0: ([(joined([x, TeXRaw(symbol), y])) for [x, y] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #298 (line in Coconut source)
    else:  #297 (line in Coconut source)
        @_coconut_tco  #297 (line in Coconut source)
        @_coconut_match_params('1 _coconut_match_arg_0')  #297 (line in Coconut source)
        def _coconut_lambda_0(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #297 (line in Coconut source)
            if TYPE_CHECKING:  #297 (line in Coconut source)
                _coconut_match_set_name_x = _coconut.unmatched  #297 (line in Coconut source)
                _coconut_match_set_name_y = _coconut.unmatched  #297 (line in Coconut source)
                x = _coconut.unmatched  #298 (line in Coconut source)
                y = _coconut.unmatched  #298 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #298 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #297 (line in Coconut source)
            if not (_coconut_match_args_len == 1):  #297 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((x, y))', _coconut_match_args, _coconut_match_kwargs)  #297 (line in Coconut source)
            _coconut_match_temp_19 = _coconut_match_args[0]  #297 (line in Coconut source)
            if not (((_coconut.isinstance(_coconut_match_temp_19, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_19, _coconut.list) or _coconut.isinstance(_coconut_match_temp_19, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_19, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_19) == 2)):  #297 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((x, y))', _coconut_match_args, _coconut_match_kwargs)  #297 (line in Coconut source)
            _coconut_match_set_name_x = _coconut_match_temp_19[0]  #297 (line in Coconut source)
            _coconut_match_set_name_y = _coconut_match_temp_19[1]  #297 (line in Coconut source)
            if _coconut_match_kwargs:  #297 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((x, y))', _coconut_match_args, _coconut_match_kwargs)  #297 (line in Coconut source)
            x = _coconut_match_set_name_x  #297 (line in Coconut source)
            y = _coconut_match_set_name_y  #297 (line in Coconut source)
            if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_19, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_19, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_19, _coconut.str_like_types)):  #297 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def ((x, y))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #297 (line in Coconut source)
            return _coconut_tail_call_of(joined)([x, TeXRaw(symbol), y])  #298 (line in Coconut source)

    return _coconut_tail_call_of(liftListL)(  #297 (line in Coconut source)
        (((lambda _coconut_lambda_arg_0: ([(joined([x, TeXRaw(symbol), y])) for [x, y] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_0)), (x, y))  #298 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_between)  #297 (line in Coconut source)


@_coconut_tco  #302 (line in Coconut source)
def _beside(x: T.Any, y: T.Any) -> T.Any:  #302 (line in Coconut source)
    return _coconut_tail_call_of(liftListL)(joined, (x, y))  #302 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_beside)  #302 (line in Coconut source)


def _operator(name: str) -> LaTeX:  #305 (line in Coconut source)
    return TeXComm("operatorname", (FixArg(TeXRaw(name)),))  #305 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_operator)  #305 (line in Coconut source)


@_coconut_tco  #308 (line in Coconut source)
def _fraction(x: T.Any, y: T.Any) -> T.Any:  #308 (line in Coconut source)
    if TYPE_CHECKING:  #308 (line in Coconut source)
        _coconut_lambda_1 = (lambda _coconut_lambda_arg_0: ([(TeXComm("frac", (FixArg(x), FixArg(y)))) for [x, y] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #309 (line in Coconut source)
    else:  #308 (line in Coconut source)
        @_coconut_match_params('1 _coconut_match_arg_0')  #308 (line in Coconut source)
        def _coconut_lambda_1(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #308 (line in Coconut source)
            if TYPE_CHECKING:  #308 (line in Coconut source)
                _coconut_match_set_name_x = _coconut.unmatched  #308 (line in Coconut source)
                _coconut_match_set_name_y = _coconut.unmatched  #308 (line in Coconut source)
                x = _coconut.unmatched  #309 (line in Coconut source)
                y = _coconut.unmatched  #309 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #309 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #308 (line in Coconut source)
            if not (_coconut_match_args_len == 1):  #308 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((x, y))', _coconut_match_args, _coconut_match_kwargs)  #308 (line in Coconut source)
            _coconut_match_temp_20 = _coconut_match_args[0]  #308 (line in Coconut source)
            if not (((_coconut.isinstance(_coconut_match_temp_20, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_20, _coconut.list) or _coconut.isinstance(_coconut_match_temp_20, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_20, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_20) == 2)):  #308 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((x, y))', _coconut_match_args, _coconut_match_kwargs)  #308 (line in Coconut source)
            _coconut_match_set_name_x = _coconut_match_temp_20[0]  #308 (line in Coconut source)
            _coconut_match_set_name_y = _coconut_match_temp_20[1]  #308 (line in Coconut source)
            if _coconut_match_kwargs:  #308 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((x, y))', _coconut_match_args, _coconut_match_kwargs)  #308 (line in Coconut source)
            x = _coconut_match_set_name_x  #308 (line in Coconut source)
            y = _coconut_match_set_name_y  #308 (line in Coconut source)
            if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_20, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_20, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_20, _coconut.str_like_types)):  #308 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def ((x, y))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #308 (line in Coconut source)
            return TeXComm("frac", (FixArg(x), FixArg(y)))  #309 (line in Coconut source)

    return _coconut_tail_call_of(liftListL)(  #308 (line in Coconut source)
        (((lambda _coconut_lambda_arg_0: ([(TeXComm("frac", (FixArg(x), FixArg(y)))) for [x, y] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_1)), (x, y))  #309 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_fraction)  #308 (line in Coconut source)


@_coconut_tco  #313 (line in Coconut source)
def _superscript(x: T.Any, y: T.Any) -> T.Any:  #313 (line in Coconut source)
    if TYPE_CHECKING:  #313 (line in Coconut source)
        _coconut_lambda_2 = (lambda _coconut_lambda_arg_0: ([(joined([TeXBraces(x), TeXRaw("^"), TeXBraces(y)])) for [x, y] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #314 (line in Coconut source)
    else:  #313 (line in Coconut source)
        @_coconut_tco  #313 (line in Coconut source)
        @_coconut_match_params('1 _coconut_match_arg_0')  #313 (line in Coconut source)
        def _coconut_lambda_2(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #313 (line in Coconut source)
            if TYPE_CHECKING:  #313 (line in Coconut source)
                _coconut_match_set_name_x = _coconut.unmatched  #313 (line in Coconut source)
                _coconut_match_set_name_y = _coconut.unmatched  #313 (line in Coconut source)
                x = _coconut.unmatched  #314 (line in Coconut source)
                y = _coconut.unmatched  #314 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #314 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #313 (line in Coconut source)
            if not (_coconut_match_args_len == 1):  #313 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((x, y))', _coconut_match_args, _coconut_match_kwargs)  #313 (line in Coconut source)
            _coconut_match_temp_21 = _coconut_match_args[0]  #313 (line in Coconut source)
            if not (((_coconut.isinstance(_coconut_match_temp_21, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_21, _coconut.list) or _coconut.isinstance(_coconut_match_temp_21, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_21, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_21) == 2)):  #313 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((x, y))', _coconut_match_args, _coconut_match_kwargs)  #313 (line in Coconut source)
            _coconut_match_set_name_x = _coconut_match_temp_21[0]  #313 (line in Coconut source)
            _coconut_match_set_name_y = _coconut_match_temp_21[1]  #313 (line in Coconut source)
            if _coconut_match_kwargs:  #313 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((x, y))', _coconut_match_args, _coconut_match_kwargs)  #313 (line in Coconut source)
            x = _coconut_match_set_name_x  #313 (line in Coconut source)
            y = _coconut_match_set_name_y  #313 (line in Coconut source)
            if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_21, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_21, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_21, _coconut.str_like_types)):  #313 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def ((x, y))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #313 (line in Coconut source)
            return _coconut_tail_call_of(joined)([TeXBraces(x), TeXRaw("^"), TeXBraces(y)])  #314 (line in Coconut source)

    return _coconut_tail_call_of(liftListL)(  #313 (line in Coconut source)
        (((lambda _coconut_lambda_arg_0: ([(joined([TeXBraces(x), TeXRaw("^"), TeXBraces(y)])) for [x, y] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_2)), (x, y))  #314 (line in Coconut source)


# Text:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_superscript)  #313 (line in Coconut source)


_ESCAPES = str.maketrans({  #321 (line in Coconut source)
    "#": r"\#",  #322 (line in Coconut source)
    "$": r"\$",  #323 (line in Coconut source)
    "%": r"\%",  #324 (line in Coconut source)
    "^": r"\^{}",  #325 (line in Coconut source)
    "&": r"\&",  #326 (line in Coconut source)
    "{": r"\{",  #327 (line in Coconut source)
    "}": r"\}",  #328 (line in Coconut source)
    "~": r"\~{}",  #329 (line in Coconut source)
    "\\": r"\textbackslash{}",  #330 (line in Coconut source)
    "_": r"\_{}"})  #331 (line in Coconut source)


@_coconut_tco  #335 (line in Coconut source)
def protectString(s: str) -> str:  #335 (line in Coconut source)
    """
    protectString :: String -> String
    -- escapes the characters that mean something in LaTeX
    """  #339 (line in Coconut source)
    return _coconut_tail_call_of(s.translate)(_ESCAPES)  #340 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(protectString)  #335 (line in Coconut source)


if TYPE_CHECKING:  #343 (line in Coconut source)
    @_coconut_tco  #343 (line in Coconut source)
    def render_number(x: _coconut.typing.Union[int, float, _Fraction]) -> str:  #343 (line in Coconut source)
        """A number with at most five digits after the point."""  #343 (line in Coconut source)

        if _coconut.isinstance(x, int):  #346 (line in Coconut source)
            _coconut_case_x_5 = x  #346 (line in Coconut source)
            return str(_coconut_case_x_5)  #346 (line in Coconut source)
        return showFFloat(Just(5), float(x))("").rstrip("0").rstrip(".")  #347 (line in Coconut source)


else:  #343 (line in Coconut source)
    @_coconut_tco  #343 (line in Coconut source)
    @_coconut_match_params('0 x', {"x": '_coconut.typing.Union[int, float, _Fraction]', "return": 'str'})  #343 (line in Coconut source)
    def render_number(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #343 (line in Coconut source)
        """A number with at most five digits after the point."""  #343 (line in Coconut source)

        _coconut_match_check_4 = False  # type: _coconut.bool  #343 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #343 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #343 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #343 (line in Coconut source)
        if not _coconut_match_check_4:  #346 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #346 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #346 (line in Coconut source)
                _coconut_match_temp_22 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #346 (line in Coconut source)
                if (_coconut.isinstance)(_coconut_match_temp_22, int):  #346 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_22  #346 (line in Coconut source)
                    if not _coconut_match_kwargs:  #346 (line in Coconut source)
                        _coconut_match_check_4 = True  #346 (line in Coconut source)
            if _coconut_match_check_4:  #346 (line in Coconut source)
                x = _coconut_match_set_name_x  #346 (line in Coconut source)

                return str(x)  #346 (line in Coconut source)

        if not _coconut_match_check_4:  #347 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #347 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #347 (line in Coconut source)
                _coconut_match_temp_23 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #347 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_23  #347 (line in Coconut source)
                if not _coconut_match_kwargs:  #347 (line in Coconut source)
                    _coconut_match_check_4 = True  #347 (line in Coconut source)
            if _coconut_match_check_4:  #347 (line in Coconut source)
                x = _coconut_match_set_name_x  #347 (line in Coconut source)

                return _coconut_tail_call_of(showFFloat(Just(5), float(x))("").rstrip("0").rstrip)(".")  #347 (line in Coconut source)



        if _coconut_match_check_4 is False:  #343 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def render_number', _coconut_match_args, _coconut_match_kwargs)  #343 (line in Coconut source)




def between_commas(xs: _coconut.typing.Iterable[T.Any], pieces_of: _coconut.typing.Callable[[T.Any], _coconut.typing.Iterable[str]]) -> _coconut.typing.Iterable[str]:  #350 (line in Coconut source)
    return flatten(  #350 (line in Coconut source)
        (_coconut_chain(_coconut.next(_coconut_lazy_list(_coconut_func() for _coconut_func in (lambda: ("," if i else "",), lambda: pieces_of(x))) for i, x in ((i, x),))) for i, x in enumerate(xs)))  #351 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(between_commas)  #350 (line in Coconut source)


if TYPE_CHECKING:  #355 (line in Coconut source)
    def pieces(l: LaTeX) -> _coconut.typing.Iterable[str]:  #355 (line in Coconut source)
        """The text that LaTeX is rendered as, in many strs."""  #355 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_0() -> None:  #355 (line in Coconut source)
            if _coconut.isinstance(l, TeXRaw) or _coconut.isinstance(l, TeXComm) or _coconut.isinstance(l, TeXCommS) or _coconut.isinstance(l, TeXEnv) or _coconut.isinstance(l, TeXMath) or _coconut.isinstance(l, TeXLineBreak) or _coconut.isinstance(l, TeXBraces) or _coconut.isinstance(l, TeXComment) or _coconut.isinstance(l, TeXSeq) or _coconut.isinstance(l, TeXEmpty):  #355 (line in Coconut source)
                pass  #355 (line in Coconut source)
            else:  #355 (line in Coconut source)
                _coconut.match_must_be_total(l)  #355 (line in Coconut source)
        if _coconut.isinstance(l, TeXRaw):  #358 (line in Coconut source)
            _coconut_case_text_0 = l.text  #358 (line in Coconut source)
            return [_coconut_case_text_0,]  #358 (line in Coconut source)
        if _coconut.isinstance(l, TeXComm):  #359 (line in Coconut source)
            _coconut_case_name_0 = l.name  #359 (line in Coconut source)
            _coconut_case_args_0 = l.args  #359 (line in Coconut source)
            return _coconut_chain(_coconut_lazy_list(_coconut_func() for _coconut_func in (lambda: ["\\", _coconut_case_name_0], lambda: (flatten(map(_arg_pieces, _coconut_case_args_0)) if _coconut_case_args_0 else ["{}",]))))  #360 (line in Coconut source)
        if _coconut.isinstance(l, TeXCommS):  #361 (line in Coconut source)
            _coconut_case_name_1 = l.name  #361 (line in Coconut source)
            return ["\\", _coconut_case_name_1]  #361 (line in Coconut source)
        if _coconut.isinstance(l, TeXEnv):  #362 (line in Coconut source)
            _coconut_case_name_2 = l.name  #362 (line in Coconut source)
            _coconut_case_args_1 = l.args  #362 (line in Coconut source)
            _coconut_case_body_0 = l.body  #362 (line in Coconut source)
            return flatten([  #362 (line in Coconut source)
                ["\\begin{", _coconut_case_name_2, "}"],  #363 (line in Coconut source)
                flatten(map(_arg_pieces, _coconut_case_args_1)),  #364 (line in Coconut source)
                pieces(_coconut_case_body_0),  #365 (line in Coconut source)
                ["\\end{", _coconut_case_name_2, "}"]])  #366 (line in Coconut source)
        if _coconut.isinstance(l, TeXMath):  #368 (line in Coconut source)
            kind = l.kind  #368 (line in Coconut source)
            _coconut_case_body_1 = l.body  #368 (line in Coconut source)
            _coconut_where_start_0, _coconut_where_end_0 = delimiters(kind)  #369 (line in Coconut source)
            return _coconut_chain(_coconut_lazy_list(_coconut_func() for _coconut_func in (lambda: [_coconut_where_start_0,], lambda: pieces(_coconut_case_body_1), lambda: [_coconut_where_end_0,])))  #368 (line in Coconut source)

        if _coconut.isinstance(l, TeXLineBreak):  #370 (line in Coconut source)
            space = l.space  #370 (line in Coconut source)
            starred = l.starred  #370 (line in Coconut source)
            return flatten([  #370 (line in Coconut source)
                ["\\\\*[" if starred else "\\\\[",],  #371 (line in Coconut source)
                maybe(["0em",], _measure_pieces, space),  #372 (line in Coconut source)
                ["]",]])  #373 (line in Coconut source)
        if _coconut.isinstance(l, TeXBraces):  #375 (line in Coconut source)
            _coconut_case_body_2 = l.body  #375 (line in Coconut source)
            return _coconut_chain(_coconut_lazy_list(_coconut_func() for _coconut_func in (lambda: ["{",], lambda: pieces(_coconut_case_body_2), lambda: ["}",])))  #375 (line in Coconut source)
        if _coconut.isinstance(l, TeXComment):  #376 (line in Coconut source)
            _coconut_case_text_1 = l.text  #376 (line in Coconut source)
            return (f"%{line}\n" for line in lines(_coconut_case_text_1) or ["",])  #376 (line in Coconut source)
        if _coconut.isinstance(l, TeXSeq):  #377 (line in Coconut source)
            _coconut_case_l_0 = l  #377 (line in Coconut source)
            return flatten(map(pieces, spine(_coconut_case_l_0)))  #377 (line in Coconut source)
        if _coconut.isinstance(l, TeXEmpty):  #378 (line in Coconut source)
            return []  #378 (line in Coconut source)


        raise _coconut.NotImplementedError  #355 (line in Coconut source)
else:  #355 (line in Coconut source)
    @_coconut_match_params('0 l', {"l": 'LaTeX', "return": '_coconut.typing.Iterable[str]'})  #355 (line in Coconut source)
    def pieces(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #355 (line in Coconut source)
        """The text that LaTeX is rendered as, in many strs."""  #355 (line in Coconut source)

        _coconut_match_check_5 = False  # type: _coconut.bool  #355 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #355 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #355 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #355 (line in Coconut source)
        if not _coconut_match_check_5:  #358 (line in Coconut source)
            if _coconut_match_args_len == 1:  #358 (line in Coconut source)
                _coconut_match_temp_24 = _coconut_match_args[0]  #358 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_24, TeXRaw):  #358 (line in Coconut source)
                    _coconut_match_temp_25 = _coconut_match_data_fields(_coconut_match_temp_24, TeXRaw, 'TeXRaw', 1)  #358 (line in Coconut source)
                    if _coconut_match_temp_25 is not None:  #358 (line in Coconut source)
                        _coconut_match_set_name_text = _coconut_match_temp_25[0]  #358 (line in Coconut source)
                        if not _coconut_match_kwargs:  #358 (line in Coconut source)
                            _coconut_match_check_5 = True  #358 (line in Coconut source)
            if _coconut_match_check_5:  #358 (line in Coconut source)
                text = _coconut_match_set_name_text  #358 (line in Coconut source)

                return [text,]  #358 (line in Coconut source)

        if not _coconut_match_check_5:  #359 (line in Coconut source)
            if _coconut_match_args_len == 1:  #359 (line in Coconut source)
                _coconut_match_temp_26 = _coconut_match_args[0]  #359 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_26, TeXComm):  #359 (line in Coconut source)
                    _coconut_match_temp_27 = _coconut_match_data_fields(_coconut_match_temp_26, TeXComm, 'TeXComm', 2)  #359 (line in Coconut source)
                    if _coconut_match_temp_27 is not None:  #359 (line in Coconut source)
                        _coconut_match_set_name_name = _coconut_match_temp_27[0]  #359 (line in Coconut source)
                        _coconut_match_set_name_args = _coconut_match_temp_27[1]  #359 (line in Coconut source)
                        if not _coconut_match_kwargs:  #359 (line in Coconut source)
                            _coconut_match_check_5 = True  #359 (line in Coconut source)
            if _coconut_match_check_5:  #359 (line in Coconut source)
                name = _coconut_match_set_name_name  #359 (line in Coconut source)
                args = _coconut_match_set_name_args  #359 (line in Coconut source)

                return _coconut_chain(_coconut_lazy_list(_coconut_func() for _coconut_func in (lambda: ["\\", name], lambda: (flatten(map(_arg_pieces, args)) if args else ["{}",]))))  #360 (line in Coconut source)

        if not _coconut_match_check_5:  #361 (line in Coconut source)
            if _coconut_match_args_len == 1:  #361 (line in Coconut source)
                _coconut_match_temp_28 = _coconut_match_args[0]  #361 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_28, TeXCommS):  #361 (line in Coconut source)
                    _coconut_match_temp_29 = _coconut_match_data_fields(_coconut_match_temp_28, TeXCommS, 'TeXCommS', 1)  #361 (line in Coconut source)
                    if _coconut_match_temp_29 is not None:  #361 (line in Coconut source)
                        _coconut_match_set_name_name = _coconut_match_temp_29[0]  #361 (line in Coconut source)
                        if not _coconut_match_kwargs:  #361 (line in Coconut source)
                            _coconut_match_check_5 = True  #361 (line in Coconut source)
            if _coconut_match_check_5:  #361 (line in Coconut source)
                name = _coconut_match_set_name_name  #361 (line in Coconut source)

                return ["\\", name]  #361 (line in Coconut source)

        if not _coconut_match_check_5:  #362 (line in Coconut source)
            if _coconut_match_args_len == 1:  #362 (line in Coconut source)
                _coconut_match_temp_30 = _coconut_match_args[0]  #362 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_30, TeXEnv):  #362 (line in Coconut source)
                    _coconut_match_temp_31 = _coconut_match_data_fields(_coconut_match_temp_30, TeXEnv, 'TeXEnv', 3)  #362 (line in Coconut source)
                    if _coconut_match_temp_31 is not None:  #362 (line in Coconut source)
                        _coconut_match_set_name_name = _coconut_match_temp_31[0]  #362 (line in Coconut source)
                        _coconut_match_set_name_args = _coconut_match_temp_31[1]  #362 (line in Coconut source)
                        _coconut_match_set_name_body = _coconut_match_temp_31[2]  #362 (line in Coconut source)
                        if not _coconut_match_kwargs:  #362 (line in Coconut source)
                            _coconut_match_check_5 = True  #362 (line in Coconut source)
            if _coconut_match_check_5:  #362 (line in Coconut source)
                name = _coconut_match_set_name_name  #362 (line in Coconut source)
                args = _coconut_match_set_name_args  #362 (line in Coconut source)
                body = _coconut_match_set_name_body  #362 (line in Coconut source)

                return flatten([  #362 (line in Coconut source)
                    ["\\begin{", name, "}"],  #363 (line in Coconut source)
                    flatten(map(_arg_pieces, args)),  #364 (line in Coconut source)
                    pieces(body),  #365 (line in Coconut source)
                    ["\\end{", name, "}"]])  #366 (line in Coconut source)

        if not _coconut_match_check_5:  #368 (line in Coconut source)
            if _coconut_match_args_len == 1:  #368 (line in Coconut source)
                _coconut_match_temp_32 = _coconut_match_args[0]  #368 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_32, TeXMath):  #368 (line in Coconut source)
                    _coconut_match_temp_33 = _coconut_match_data_fields(_coconut_match_temp_32, TeXMath, 'TeXMath', 2)  #368 (line in Coconut source)
                    if _coconut_match_temp_33 is not None:  #368 (line in Coconut source)
                        _coconut_match_set_name_kind = _coconut_match_temp_33[0]  #368 (line in Coconut source)
                        _coconut_match_set_name_body = _coconut_match_temp_33[1]  #368 (line in Coconut source)
                        if not _coconut_match_kwargs:  #368 (line in Coconut source)
                            _coconut_match_check_5 = True  #368 (line in Coconut source)
            if _coconut_match_check_5:  #368 (line in Coconut source)
                kind = _coconut_match_set_name_kind  #368 (line in Coconut source)
                body = _coconut_match_set_name_body  #368 (line in Coconut source)

                _coconut_where_start_0, _coconut_where_end_0 = delimiters(kind)  #369 (line in Coconut source)
                return _coconut_chain(_coconut_lazy_list(_coconut_func() for _coconut_func in (lambda: [_coconut_where_start_0,], lambda: pieces(body), lambda: [_coconut_where_end_0,])))  #368 (line in Coconut source)


        if not _coconut_match_check_5:  #370 (line in Coconut source)
            if _coconut_match_args_len == 1:  #370 (line in Coconut source)
                _coconut_match_temp_34 = _coconut_match_args[0]  #370 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_34, TeXLineBreak):  #370 (line in Coconut source)
                    _coconut_match_temp_35 = _coconut_match_data_fields(_coconut_match_temp_34, TeXLineBreak, 'TeXLineBreak', 2)  #370 (line in Coconut source)
                    if _coconut_match_temp_35 is not None:  #370 (line in Coconut source)
                        _coconut_match_set_name_space = _coconut_match_temp_35[0]  #370 (line in Coconut source)
                        _coconut_match_set_name_starred = _coconut_match_temp_35[1]  #370 (line in Coconut source)
                        if not _coconut_match_kwargs:  #370 (line in Coconut source)
                            _coconut_match_check_5 = True  #370 (line in Coconut source)
            if _coconut_match_check_5:  #370 (line in Coconut source)
                space = _coconut_match_set_name_space  #370 (line in Coconut source)
                starred = _coconut_match_set_name_starred  #370 (line in Coconut source)

                return flatten([  #370 (line in Coconut source)
                    ["\\\\*[" if starred else "\\\\[",],  #371 (line in Coconut source)
                    maybe(["0em",], _measure_pieces, space),  #372 (line in Coconut source)
                    ["]",]])  #373 (line in Coconut source)

        if not _coconut_match_check_5:  #375 (line in Coconut source)
            if _coconut_match_args_len == 1:  #375 (line in Coconut source)
                _coconut_match_temp_36 = _coconut_match_args[0]  #375 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_36, TeXBraces):  #375 (line in Coconut source)
                    _coconut_match_temp_37 = _coconut_match_data_fields(_coconut_match_temp_36, TeXBraces, 'TeXBraces', 1)  #375 (line in Coconut source)
                    if _coconut_match_temp_37 is not None:  #375 (line in Coconut source)
                        _coconut_match_set_name_body = _coconut_match_temp_37[0]  #375 (line in Coconut source)
                        if not _coconut_match_kwargs:  #375 (line in Coconut source)
                            _coconut_match_check_5 = True  #375 (line in Coconut source)
            if _coconut_match_check_5:  #375 (line in Coconut source)
                body = _coconut_match_set_name_body  #375 (line in Coconut source)

                return _coconut_chain(_coconut_lazy_list(_coconut_func() for _coconut_func in (lambda: ["{",], lambda: pieces(body), lambda: ["}",])))  #375 (line in Coconut source)

        if not _coconut_match_check_5:  #376 (line in Coconut source)
            if _coconut_match_args_len == 1:  #376 (line in Coconut source)
                _coconut_match_temp_38 = _coconut_match_args[0]  #376 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_38, TeXComment):  #376 (line in Coconut source)
                    _coconut_match_temp_39 = _coconut_match_data_fields(_coconut_match_temp_38, TeXComment, 'TeXComment', 1)  #376 (line in Coconut source)
                    if _coconut_match_temp_39 is not None:  #376 (line in Coconut source)
                        _coconut_match_set_name_text = _coconut_match_temp_39[0]  #376 (line in Coconut source)
                        if not _coconut_match_kwargs:  #376 (line in Coconut source)
                            _coconut_match_check_5 = True  #376 (line in Coconut source)
            if _coconut_match_check_5:  #376 (line in Coconut source)
                text = _coconut_match_set_name_text  #376 (line in Coconut source)

                return (f"%{line}\n" for line in lines(text) or ["",])  #376 (line in Coconut source)

        if not _coconut_match_check_5:  #377 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #377 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("l" in _coconut_match_kwargs)):  #377 (line in Coconut source)
                _coconut_match_temp_40 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("l")  #377 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_40, TeXSeq):  #377 (line in Coconut source)
                    _coconut_match_set_name_l = _coconut_match_temp_40  #377 (line in Coconut source)
                    _coconut_match_temp_41 = _coconut_match_data_fields(_coconut_match_temp_40, TeXSeq, 'TeXSeq', 2)  #377 (line in Coconut source)
                    if _coconut_match_temp_41 is not None:  #377 (line in Coconut source)
                        if not _coconut_match_kwargs:  #377 (line in Coconut source)
                            _coconut_match_check_5 = True  #377 (line in Coconut source)
            if _coconut_match_check_5:  #377 (line in Coconut source)
                l = _coconut_match_set_name_l  #377 (line in Coconut source)

                return flatten(map(pieces, spine(l)))  #377 (line in Coconut source)

        if not _coconut_match_check_5:  #378 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #378 (line in Coconut source)
            if _coconut_match_args_len == 1:  #378 (line in Coconut source)
                _coconut_match_temp_42 = _coconut_match_args[0]  #378 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_42, TeXEmpty):  #378 (line in Coconut source)
                    _coconut_match_temp_43 = _coconut_match_data_fields(_coconut_match_temp_42, TeXEmpty, 'TeXEmpty', 0)  #378 (line in Coconut source)
                    if _coconut_match_temp_43 is not None:  #378 (line in Coconut source)
                        if not _coconut_match_kwargs:  #378 (line in Coconut source)
                            _coconut_match_check_5 = True  #378 (line in Coconut source)
            if _coconut_match_check_5:  #378 (line in Coconut source)

                return []  #378 (line in Coconut source)



        if _coconut_match_check_5 is False:  #355 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def pieces', _coconut_match_args, _coconut_match_kwargs)  #355 (line in Coconut source)




if TYPE_CHECKING:  #381 (line in Coconut source)
    def delimiters(kind: MathType) -> (_coconut.typing.Tuple[str, str]):  #381 (line in Coconut source)
        """What math is between."""  #381 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_1() -> None:  #381 (line in Coconut source)
            if _coconut.isinstance(kind, Parentheses) or _coconut.isinstance(kind, Square) or _coconut.isinstance(kind, Dollar) or _coconut.isinstance(kind, DoubleDollar):  #381 (line in Coconut source)
                pass  #381 (line in Coconut source)
            else:  #381 (line in Coconut source)
                _coconut.match_must_be_total(kind)  #381 (line in Coconut source)
        if _coconut.isinstance(kind, Parentheses):  #384 (line in Coconut source)
            return (r"\(", r"\)")  #384 (line in Coconut source)
        if _coconut.isinstance(kind, Square):  #385 (line in Coconut source)
            return (r"\[", r"\]")  #385 (line in Coconut source)
        if _coconut.isinstance(kind, Dollar):  #386 (line in Coconut source)
            return ("$", "$")  #386 (line in Coconut source)
        if _coconut.isinstance(kind, DoubleDollar):  #387 (line in Coconut source)
            return ("$$", "$$")  #387 (line in Coconut source)


        raise _coconut.NotImplementedError  #381 (line in Coconut source)
else:  #381 (line in Coconut source)
    @_coconut_match_params('1 kind', {"kind": 'MathType', "return": '(_coconut.typing.Tuple[str, str])'})  #381 (line in Coconut source)
    def delimiters(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #381 (line in Coconut source)
        """What math is between."""  #381 (line in Coconut source)

        _coconut_match_check_6 = False  # type: _coconut.bool  #381 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #381 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #381 (line in Coconut source)
        if not _coconut_match_check_6:  #384 (line in Coconut source)
            if _coconut_match_args_len == 1:  #384 (line in Coconut source)
                _coconut_match_temp_44 = _coconut_match_args[0]  #384 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_44, Parentheses):  #384 (line in Coconut source)
                    _coconut_match_temp_45 = _coconut_match_temp_44 if _coconut_type(_coconut_match_temp_44) is Parentheses and _coconut.len(_coconut_match_temp_44) == 0 else _coconut_match_data_fields(_coconut_match_temp_44, Parentheses, 'Parentheses', 0)  #384 (line in Coconut source)
                    if _coconut_match_temp_45 is not None:  #384 (line in Coconut source)
                        if not _coconut_match_kwargs:  #384 (line in Coconut source)
                            _coconut_match_check_6 = True  #384 (line in Coconut source)
            if _coconut_match_check_6:  #384 (line in Coconut source)

                return (r"\(", r"\)")  #384 (line in Coconut source)

        if not _coconut_match_check_6:  #385 (line in Coconut source)
            if _coconut_match_args_len == 1:  #385 (line in Coconut source)
                _coconut_match_temp_46 = _coconut_match_args[0]  #385 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_46, Square):  #385 (line in Coconut source)
                    _coconut_match_temp_47 = _coconut_match_temp_46 if _coconut_type(_coconut_match_temp_46) is Square and _coconut.len(_coconut_match_temp_46) == 0 else _coconut_match_data_fields(_coconut_match_temp_46, Square, 'Square', 0)  #385 (line in Coconut source)
                    if _coconut_match_temp_47 is not None:  #385 (line in Coconut source)
                        if not _coconut_match_kwargs:  #385 (line in Coconut source)
                            _coconut_match_check_6 = True  #385 (line in Coconut source)
            if _coconut_match_check_6:  #385 (line in Coconut source)

                return (r"\[", r"\]")  #385 (line in Coconut source)

        if not _coconut_match_check_6:  #386 (line in Coconut source)
            if _coconut_match_args_len == 1:  #386 (line in Coconut source)
                _coconut_match_temp_48 = _coconut_match_args[0]  #386 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_48, Dollar):  #386 (line in Coconut source)
                    _coconut_match_temp_49 = _coconut_match_temp_48 if _coconut_type(_coconut_match_temp_48) is Dollar and _coconut.len(_coconut_match_temp_48) == 0 else _coconut_match_data_fields(_coconut_match_temp_48, Dollar, 'Dollar', 0)  #386 (line in Coconut source)
                    if _coconut_match_temp_49 is not None:  #386 (line in Coconut source)
                        if not _coconut_match_kwargs:  #386 (line in Coconut source)
                            _coconut_match_check_6 = True  #386 (line in Coconut source)
            if _coconut_match_check_6:  #386 (line in Coconut source)

                return ("$", "$")  #386 (line in Coconut source)

        if not _coconut_match_check_6:  #387 (line in Coconut source)
            if _coconut_match_args_len == 1:  #387 (line in Coconut source)
                _coconut_match_temp_50 = _coconut_match_args[0]  #387 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_50, DoubleDollar):  #387 (line in Coconut source)
                    _coconut_match_temp_51 = _coconut_match_temp_50 if _coconut_type(_coconut_match_temp_50) is DoubleDollar and _coconut.len(_coconut_match_temp_50) == 0 else _coconut_match_data_fields(_coconut_match_temp_50, DoubleDollar, 'DoubleDollar', 0)  #387 (line in Coconut source)
                    if _coconut_match_temp_51 is not None:  #387 (line in Coconut source)
                        if not _coconut_match_kwargs:  #387 (line in Coconut source)
                            _coconut_match_check_6 = True  #387 (line in Coconut source)
            if _coconut_match_check_6:  #387 (line in Coconut source)

                return ("$$", "$$")  #387 (line in Coconut source)



        if _coconut_match_check_6 is False:  #381 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def delimiters', _coconut_match_args, _coconut_match_kwargs)  #381 (line in Coconut source)




if TYPE_CHECKING:  #390 (line in Coconut source)
    @_coconut_tco  #390 (line in Coconut source)
    def _arg_pieces(arg: TeXArg) -> _coconut.typing.Iterable[str]:  #390 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_2() -> None:  #390 (line in Coconut source)
            if _coconut.isinstance(arg, FixArg) or _coconut.isinstance(arg, OptArg) or _coconut.isinstance(arg, SymArg) or _coconut.isinstance(arg, ParArg) or _coconut.isinstance(arg, MOptArg) or _coconut.isinstance(arg, MSymArg) or _coconut.isinstance(arg, MParArg):  #390 (line in Coconut source)
                pass  #390 (line in Coconut source)
            else:  #390 (line in Coconut source)
                _coconut.match_must_be_total(arg)  #390 (line in Coconut source)
        if _coconut.isinstance(arg, FixArg):  #392 (line in Coconut source)
            _coconut_case_l_1 = arg.arg  #392 (line in Coconut source)
            return _enclosed("{}", [_coconut_case_l_1,])  #392 (line in Coconut source)
        if _coconut.isinstance(arg, OptArg):  #393 (line in Coconut source)
            _coconut_case_l_2 = arg.arg  #393 (line in Coconut source)
            return _enclosed("[]", [_coconut_case_l_2,])  #393 (line in Coconut source)
        if _coconut.isinstance(arg, SymArg):  #394 (line in Coconut source)
            _coconut_case_l_3 = arg.arg  #394 (line in Coconut source)
            return _enclosed("<>", [_coconut_case_l_3,])  #394 (line in Coconut source)
        if _coconut.isinstance(arg, ParArg):  #395 (line in Coconut source)
            _coconut_case_l_4 = arg.arg  #395 (line in Coconut source)
            return _enclosed("()", [_coconut_case_l_4,])  #395 (line in Coconut source)
        if _coconut.isinstance(arg, MOptArg):  #396 (line in Coconut source)
            _coconut_case_ls_0 = arg.args  #396 (line in Coconut source)
            return _enclosed("[]", _coconut_case_ls_0)  #396 (line in Coconut source)
        if _coconut.isinstance(arg, MSymArg):  #397 (line in Coconut source)
            _coconut_case_ls_1 = arg.args  #397 (line in Coconut source)
            return _enclosed("<>", _coconut_case_ls_1)  #397 (line in Coconut source)
        if _coconut.isinstance(arg, MParArg):  #398 (line in Coconut source)
            _coconut_case_ls_2 = arg.args  #398 (line in Coconut source)
            return _enclosed("()", _coconut_case_ls_2)  #398 (line in Coconut source)


        raise _coconut.NotImplementedError  #390 (line in Coconut source)
else:  #390 (line in Coconut source)
    @_coconut_tco  #390 (line in Coconut source)
    @_coconut_match_params('1 arg', {"arg": 'TeXArg', "return": '_coconut.typing.Iterable[str]'})  #390 (line in Coconut source)
    def _arg_pieces(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #390 (line in Coconut source)

        _coconut_match_check_7 = False  # type: _coconut.bool  #390 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #390 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #390 (line in Coconut source)
        if not _coconut_match_check_7:  #392 (line in Coconut source)
            if _coconut_match_args_len == 1:  #392 (line in Coconut source)
                _coconut_match_temp_52 = _coconut_match_args[0]  #392 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_52, FixArg):  #392 (line in Coconut source)
                    _coconut_match_temp_53 = _coconut_match_temp_52 if _coconut_type(_coconut_match_temp_52) is FixArg and _coconut.len(_coconut_match_temp_52) == 1 else _coconut_match_data_fields(_coconut_match_temp_52, FixArg, 'FixArg', 1)  #392 (line in Coconut source)
                    if _coconut_match_temp_53 is not None:  #392 (line in Coconut source)
                        _coconut_match_set_name_l = _coconut_match_temp_53[0]  #392 (line in Coconut source)
                        if not _coconut_match_kwargs:  #392 (line in Coconut source)
                            _coconut_match_check_7 = True  #392 (line in Coconut source)
            if _coconut_match_check_7:  #392 (line in Coconut source)
                l = _coconut_match_set_name_l  #392 (line in Coconut source)

                return _coconut_tail_call_of(_enclosed)("{}", [l,])  #392 (line in Coconut source)

        if not _coconut_match_check_7:  #393 (line in Coconut source)
            if _coconut_match_args_len == 1:  #393 (line in Coconut source)
                _coconut_match_temp_54 = _coconut_match_args[0]  #393 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_54, OptArg):  #393 (line in Coconut source)
                    _coconut_match_temp_55 = _coconut_match_temp_54 if _coconut_type(_coconut_match_temp_54) is OptArg and _coconut.len(_coconut_match_temp_54) == 1 else _coconut_match_data_fields(_coconut_match_temp_54, OptArg, 'OptArg', 1)  #393 (line in Coconut source)
                    if _coconut_match_temp_55 is not None:  #393 (line in Coconut source)
                        _coconut_match_set_name_l = _coconut_match_temp_55[0]  #393 (line in Coconut source)
                        if not _coconut_match_kwargs:  #393 (line in Coconut source)
                            _coconut_match_check_7 = True  #393 (line in Coconut source)
            if _coconut_match_check_7:  #393 (line in Coconut source)
                l = _coconut_match_set_name_l  #393 (line in Coconut source)

                return _coconut_tail_call_of(_enclosed)("[]", [l,])  #393 (line in Coconut source)

        if not _coconut_match_check_7:  #394 (line in Coconut source)
            if _coconut_match_args_len == 1:  #394 (line in Coconut source)
                _coconut_match_temp_56 = _coconut_match_args[0]  #394 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_56, SymArg):  #394 (line in Coconut source)
                    _coconut_match_temp_57 = _coconut_match_temp_56 if _coconut_type(_coconut_match_temp_56) is SymArg and _coconut.len(_coconut_match_temp_56) == 1 else _coconut_match_data_fields(_coconut_match_temp_56, SymArg, 'SymArg', 1)  #394 (line in Coconut source)
                    if _coconut_match_temp_57 is not None:  #394 (line in Coconut source)
                        _coconut_match_set_name_l = _coconut_match_temp_57[0]  #394 (line in Coconut source)
                        if not _coconut_match_kwargs:  #394 (line in Coconut source)
                            _coconut_match_check_7 = True  #394 (line in Coconut source)
            if _coconut_match_check_7:  #394 (line in Coconut source)
                l = _coconut_match_set_name_l  #394 (line in Coconut source)

                return _coconut_tail_call_of(_enclosed)("<>", [l,])  #394 (line in Coconut source)

        if not _coconut_match_check_7:  #395 (line in Coconut source)
            if _coconut_match_args_len == 1:  #395 (line in Coconut source)
                _coconut_match_temp_58 = _coconut_match_args[0]  #395 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_58, ParArg):  #395 (line in Coconut source)
                    _coconut_match_temp_59 = _coconut_match_temp_58 if _coconut_type(_coconut_match_temp_58) is ParArg and _coconut.len(_coconut_match_temp_58) == 1 else _coconut_match_data_fields(_coconut_match_temp_58, ParArg, 'ParArg', 1)  #395 (line in Coconut source)
                    if _coconut_match_temp_59 is not None:  #395 (line in Coconut source)
                        _coconut_match_set_name_l = _coconut_match_temp_59[0]  #395 (line in Coconut source)
                        if not _coconut_match_kwargs:  #395 (line in Coconut source)
                            _coconut_match_check_7 = True  #395 (line in Coconut source)
            if _coconut_match_check_7:  #395 (line in Coconut source)
                l = _coconut_match_set_name_l  #395 (line in Coconut source)

                return _coconut_tail_call_of(_enclosed)("()", [l,])  #395 (line in Coconut source)

        if not _coconut_match_check_7:  #396 (line in Coconut source)
            if _coconut_match_args_len == 1:  #396 (line in Coconut source)
                _coconut_match_temp_60 = _coconut_match_args[0]  #396 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_60, MOptArg):  #396 (line in Coconut source)
                    _coconut_match_temp_61 = _coconut_match_temp_60 if _coconut_type(_coconut_match_temp_60) is MOptArg and _coconut.len(_coconut_match_temp_60) == 1 else _coconut_match_data_fields(_coconut_match_temp_60, MOptArg, 'MOptArg', 1)  #396 (line in Coconut source)
                    if _coconut_match_temp_61 is not None:  #396 (line in Coconut source)
                        _coconut_match_set_name_ls = _coconut_match_temp_61[0]  #396 (line in Coconut source)
                        if not _coconut_match_kwargs:  #396 (line in Coconut source)
                            _coconut_match_check_7 = True  #396 (line in Coconut source)
            if _coconut_match_check_7:  #396 (line in Coconut source)
                ls = _coconut_match_set_name_ls  #396 (line in Coconut source)

                return _coconut_tail_call_of(_enclosed)("[]", ls)  #396 (line in Coconut source)

        if not _coconut_match_check_7:  #397 (line in Coconut source)
            if _coconut_match_args_len == 1:  #397 (line in Coconut source)
                _coconut_match_temp_62 = _coconut_match_args[0]  #397 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_62, MSymArg):  #397 (line in Coconut source)
                    _coconut_match_temp_63 = _coconut_match_temp_62 if _coconut_type(_coconut_match_temp_62) is MSymArg and _coconut.len(_coconut_match_temp_62) == 1 else _coconut_match_data_fields(_coconut_match_temp_62, MSymArg, 'MSymArg', 1)  #397 (line in Coconut source)
                    if _coconut_match_temp_63 is not None:  #397 (line in Coconut source)
                        _coconut_match_set_name_ls = _coconut_match_temp_63[0]  #397 (line in Coconut source)
                        if not _coconut_match_kwargs:  #397 (line in Coconut source)
                            _coconut_match_check_7 = True  #397 (line in Coconut source)
            if _coconut_match_check_7:  #397 (line in Coconut source)
                ls = _coconut_match_set_name_ls  #397 (line in Coconut source)

                return _coconut_tail_call_of(_enclosed)("<>", ls)  #397 (line in Coconut source)

        if not _coconut_match_check_7:  #398 (line in Coconut source)
            if _coconut_match_args_len == 1:  #398 (line in Coconut source)
                _coconut_match_temp_64 = _coconut_match_args[0]  #398 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_64, MParArg):  #398 (line in Coconut source)
                    _coconut_match_temp_65 = _coconut_match_temp_64 if _coconut_type(_coconut_match_temp_64) is MParArg and _coconut.len(_coconut_match_temp_64) == 1 else _coconut_match_data_fields(_coconut_match_temp_64, MParArg, 'MParArg', 1)  #398 (line in Coconut source)
                    if _coconut_match_temp_65 is not None:  #398 (line in Coconut source)
                        _coconut_match_set_name_ls = _coconut_match_temp_65[0]  #398 (line in Coconut source)
                        if not _coconut_match_kwargs:  #398 (line in Coconut source)
                            _coconut_match_check_7 = True  #398 (line in Coconut source)
            if _coconut_match_check_7:  #398 (line in Coconut source)
                ls = _coconut_match_set_name_ls  #398 (line in Coconut source)

                return _coconut_tail_call_of(_enclosed)("()", ls)  #398 (line in Coconut source)



        if _coconut_match_check_7 is False:  #390 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _arg_pieces', _coconut_match_args, _coconut_match_kwargs)  #390 (line in Coconut source)




def _enclosed(ends: str, ls: _coconut.typing.Sequence[LaTeX]) -> _coconut.typing.Iterable[str]:  #401 (line in Coconut source)
    return _coconut_chain(_coconut_lazy_list(_coconut_func() for _coconut_func in (lambda: [ends[0],], lambda: between_commas(ls, pieces), lambda: [ends[1],]))) if ls else []  #402 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_enclosed)  #401 (line in Coconut source)


if TYPE_CHECKING:  #405 (line in Coconut source)
    @_coconut_tco  #405 (line in Coconut source)
    def _measure_pieces(measure: Measure) -> _coconut.typing.Iterable[str]:  #405 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_3() -> None:  #405 (line in Coconut source)
            if _coconut.isinstance(measure, Pt) or _coconut.isinstance(measure, Mm) or _coconut.isinstance(measure, Cm) or _coconut.isinstance(measure, In) or _coconut.isinstance(measure, Ex) or _coconut.isinstance(measure, Em) or _coconut.isinstance(measure, CustomMeasure):  #405 (line in Coconut source)
                pass  #405 (line in Coconut source)
            else:  #405 (line in Coconut source)
                _coconut.match_must_be_total(measure)  #405 (line in Coconut source)
        if _coconut.isinstance(measure, Pt):  #407 (line in Coconut source)
            _coconut_case_x_6 = measure.size  #407 (line in Coconut source)
            return [render_number(_coconut_case_x_6), "pt"]  #407 (line in Coconut source)
        if _coconut.isinstance(measure, Mm):  #408 (line in Coconut source)
            _coconut_case_x_7 = measure.size  #408 (line in Coconut source)
            return [render_number(_coconut_case_x_7), "mm"]  #408 (line in Coconut source)
        if _coconut.isinstance(measure, Cm):  #409 (line in Coconut source)
            _coconut_case_x_8 = measure.size  #409 (line in Coconut source)
            return [render_number(_coconut_case_x_8), "cm"]  #409 (line in Coconut source)
        if _coconut.isinstance(measure, In):  #410 (line in Coconut source)
            _coconut_case_x_9 = measure.size  #410 (line in Coconut source)
            return [render_number(_coconut_case_x_9), "in"]  #410 (line in Coconut source)
        if _coconut.isinstance(measure, Ex):  #411 (line in Coconut source)
            _coconut_case_x_10 = measure.size  #411 (line in Coconut source)
            return [render_number(_coconut_case_x_10), "ex"]  #411 (line in Coconut source)
        if _coconut.isinstance(measure, Em):  #412 (line in Coconut source)
            _coconut_case_x_11 = measure.size  #412 (line in Coconut source)
            return [render_number(_coconut_case_x_11), "em"]  #412 (line in Coconut source)
        if _coconut.isinstance(measure, CustomMeasure):  #413 (line in Coconut source)
            l = measure.size  #413 (line in Coconut source)
            return pieces(toLaTeXC(l))  #413 (line in Coconut source)


        raise _coconut.NotImplementedError  #405 (line in Coconut source)
else:  #405 (line in Coconut source)
    @_coconut_tco  #405 (line in Coconut source)
    @_coconut_match_params('1 measure', {"measure": 'Measure', "return": '_coconut.typing.Iterable[str]'})  #405 (line in Coconut source)
    def _measure_pieces(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #405 (line in Coconut source)

        _coconut_match_check_8 = False  # type: _coconut.bool  #405 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #405 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #405 (line in Coconut source)
        if not _coconut_match_check_8:  #407 (line in Coconut source)
            if _coconut_match_args_len == 1:  #407 (line in Coconut source)
                _coconut_match_temp_66 = _coconut_match_args[0]  #407 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_66, Pt):  #407 (line in Coconut source)
                    _coconut_match_temp_67 = _coconut_match_temp_66 if _coconut_type(_coconut_match_temp_66) is Pt and _coconut.len(_coconut_match_temp_66) == 1 else _coconut_match_data_fields(_coconut_match_temp_66, Pt, 'Pt', 1)  #407 (line in Coconut source)
                    if _coconut_match_temp_67 is not None:  #407 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_67[0]  #407 (line in Coconut source)
                        if not _coconut_match_kwargs:  #407 (line in Coconut source)
                            _coconut_match_check_8 = True  #407 (line in Coconut source)
            if _coconut_match_check_8:  #407 (line in Coconut source)
                x = _coconut_match_set_name_x  #407 (line in Coconut source)

                return [render_number(x), "pt"]  #407 (line in Coconut source)

        if not _coconut_match_check_8:  #408 (line in Coconut source)
            if _coconut_match_args_len == 1:  #408 (line in Coconut source)
                _coconut_match_temp_68 = _coconut_match_args[0]  #408 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_68, Mm):  #408 (line in Coconut source)
                    _coconut_match_temp_69 = _coconut_match_temp_68 if _coconut_type(_coconut_match_temp_68) is Mm and _coconut.len(_coconut_match_temp_68) == 1 else _coconut_match_data_fields(_coconut_match_temp_68, Mm, 'Mm', 1)  #408 (line in Coconut source)
                    if _coconut_match_temp_69 is not None:  #408 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_69[0]  #408 (line in Coconut source)
                        if not _coconut_match_kwargs:  #408 (line in Coconut source)
                            _coconut_match_check_8 = True  #408 (line in Coconut source)
            if _coconut_match_check_8:  #408 (line in Coconut source)
                x = _coconut_match_set_name_x  #408 (line in Coconut source)

                return [render_number(x), "mm"]  #408 (line in Coconut source)

        if not _coconut_match_check_8:  #409 (line in Coconut source)
            if _coconut_match_args_len == 1:  #409 (line in Coconut source)
                _coconut_match_temp_70 = _coconut_match_args[0]  #409 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_70, Cm):  #409 (line in Coconut source)
                    _coconut_match_temp_71 = _coconut_match_temp_70 if _coconut_type(_coconut_match_temp_70) is Cm and _coconut.len(_coconut_match_temp_70) == 1 else _coconut_match_data_fields(_coconut_match_temp_70, Cm, 'Cm', 1)  #409 (line in Coconut source)
                    if _coconut_match_temp_71 is not None:  #409 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_71[0]  #409 (line in Coconut source)
                        if not _coconut_match_kwargs:  #409 (line in Coconut source)
                            _coconut_match_check_8 = True  #409 (line in Coconut source)
            if _coconut_match_check_8:  #409 (line in Coconut source)
                x = _coconut_match_set_name_x  #409 (line in Coconut source)

                return [render_number(x), "cm"]  #409 (line in Coconut source)

        if not _coconut_match_check_8:  #410 (line in Coconut source)
            if _coconut_match_args_len == 1:  #410 (line in Coconut source)
                _coconut_match_temp_72 = _coconut_match_args[0]  #410 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_72, In):  #410 (line in Coconut source)
                    _coconut_match_temp_73 = _coconut_match_temp_72 if _coconut_type(_coconut_match_temp_72) is In and _coconut.len(_coconut_match_temp_72) == 1 else _coconut_match_data_fields(_coconut_match_temp_72, In, 'In', 1)  #410 (line in Coconut source)
                    if _coconut_match_temp_73 is not None:  #410 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_73[0]  #410 (line in Coconut source)
                        if not _coconut_match_kwargs:  #410 (line in Coconut source)
                            _coconut_match_check_8 = True  #410 (line in Coconut source)
            if _coconut_match_check_8:  #410 (line in Coconut source)
                x = _coconut_match_set_name_x  #410 (line in Coconut source)

                return [render_number(x), "in"]  #410 (line in Coconut source)

        if not _coconut_match_check_8:  #411 (line in Coconut source)
            if _coconut_match_args_len == 1:  #411 (line in Coconut source)
                _coconut_match_temp_74 = _coconut_match_args[0]  #411 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_74, Ex):  #411 (line in Coconut source)
                    _coconut_match_temp_75 = _coconut_match_temp_74 if _coconut_type(_coconut_match_temp_74) is Ex and _coconut.len(_coconut_match_temp_74) == 1 else _coconut_match_data_fields(_coconut_match_temp_74, Ex, 'Ex', 1)  #411 (line in Coconut source)
                    if _coconut_match_temp_75 is not None:  #411 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_75[0]  #411 (line in Coconut source)
                        if not _coconut_match_kwargs:  #411 (line in Coconut source)
                            _coconut_match_check_8 = True  #411 (line in Coconut source)
            if _coconut_match_check_8:  #411 (line in Coconut source)
                x = _coconut_match_set_name_x  #411 (line in Coconut source)

                return [render_number(x), "ex"]  #411 (line in Coconut source)

        if not _coconut_match_check_8:  #412 (line in Coconut source)
            if _coconut_match_args_len == 1:  #412 (line in Coconut source)
                _coconut_match_temp_76 = _coconut_match_args[0]  #412 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_76, Em):  #412 (line in Coconut source)
                    _coconut_match_temp_77 = _coconut_match_temp_76 if _coconut_type(_coconut_match_temp_76) is Em and _coconut.len(_coconut_match_temp_76) == 1 else _coconut_match_data_fields(_coconut_match_temp_76, Em, 'Em', 1)  #412 (line in Coconut source)
                    if _coconut_match_temp_77 is not None:  #412 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_77[0]  #412 (line in Coconut source)
                        if not _coconut_match_kwargs:  #412 (line in Coconut source)
                            _coconut_match_check_8 = True  #412 (line in Coconut source)
            if _coconut_match_check_8:  #412 (line in Coconut source)
                x = _coconut_match_set_name_x  #412 (line in Coconut source)

                return [render_number(x), "em"]  #412 (line in Coconut source)

        if not _coconut_match_check_8:  #413 (line in Coconut source)
            if _coconut_match_args_len == 1:  #413 (line in Coconut source)
                _coconut_match_temp_78 = _coconut_match_args[0]  #413 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_78, CustomMeasure):  #413 (line in Coconut source)
                    _coconut_match_temp_79 = _coconut_match_temp_78 if _coconut_type(_coconut_match_temp_78) is CustomMeasure and _coconut.len(_coconut_match_temp_78) == 1 else _coconut_match_data_fields(_coconut_match_temp_78, CustomMeasure, 'CustomMeasure', 1)  #413 (line in Coconut source)
                    if _coconut_match_temp_79 is not None:  #413 (line in Coconut source)
                        _coconut_match_set_name_l = _coconut_match_temp_79[0]  #413 (line in Coconut source)
                        if not _coconut_match_kwargs:  #413 (line in Coconut source)
                            _coconut_match_check_8 = True  #413 (line in Coconut source)
            if _coconut_match_check_8:  #413 (line in Coconut source)
                l = _coconut_match_set_name_l  #413 (line in Coconut source)

                return _coconut_tail_call_of(pieces)(toLaTeXC(l))  #413 (line in Coconut source)



        if _coconut_match_check_8 is False:  #405 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _measure_pieces', _coconut_match_args, _coconut_match_kwargs)  #405 (line in Coconut source)




__all__ = [  #416 (line in Coconut source)
    "between_commas",  #417 (line in Coconut source)
    "Cm",  #418 (line in Coconut source)
    "CustomMeasure",  #419 (line in Coconut source)
    "delimiters",  #420 (line in Coconut source)
    "Dollar",  #421 (line in Coconut source)
    "DoubleDollar",  #422 (line in Coconut source)
    "Em",  #423 (line in Coconut source)
    "Ex",  #424 (line in Coconut source)
    "FixArg",  #425 (line in Coconut source)
    "In",  #426 (line in Coconut source)
    "joined",  #427 (line in Coconut source)
    "LaTeX",  #428 (line in Coconut source)
    "LaTeXC",  #429 (line in Coconut source)
    "liftL",  #430 (line in Coconut source)
    "liftListL",  #431 (line in Coconut source)
    "MathType",  #432 (line in Coconut source)
    "Measure",  #433 (line in Coconut source)
    "Mm",  #434 (line in Coconut source)
    "MOptArg",  #435 (line in Coconut source)
    "MParArg",  #436 (line in Coconut source)
    "MSymArg",  #437 (line in Coconut source)
    "OptArg",  #438 (line in Coconut source)
    "ParArg",  #439 (line in Coconut source)
    "Parentheses",  #440 (line in Coconut source)
    "pieces",  #441 (line in Coconut source)
    "protectString",  #442 (line in Coconut source)
    "Pt",  #443 (line in Coconut source)
    "render_number",  #444 (line in Coconut source)
    "spine",  #445 (line in Coconut source)
    "Square",  #446 (line in Coconut source)
    "SymArg",  #447 (line in Coconut source)
    "TeXArg",  #448 (line in Coconut source)
    "TeXBraces",  #449 (line in Coconut source)
    "TeXComm",  #450 (line in Coconut source)
    "TeXComment",  #451 (line in Coconut source)
    "TeXCommS",  #452 (line in Coconut source)
    "TeXEmpty",  #453 (line in Coconut source)
    "TeXEnv",  #454 (line in Coconut source)
    "TeXLineBreak",  #455 (line in Coconut source)
    "TeXMath",  #456 (line in Coconut source)
    "TeXRaw",  #457 (line in Coconut source)
    "TeXSeq",  #458 (line in Coconut source)
    "toLaTeXC"]  #459 (line in Coconut source)
