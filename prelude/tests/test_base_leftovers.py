#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x4bbb019e

# Compiled with Coconut version 3.4.0-post_dev75
# This file was compiled from ../../prelude-source/tests/test_base_leftovers.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev75', '39', True)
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
from __coconut__ import *  # pyright: ignore[reportAssignmentType]
from __coconut__ import _coconut_tail_call_of, _coconut_tco, _coconut_async_yield_from, _coconut_async_gen_return, _coconut_returning_async_gen, _coconut_except_star, _namedtuple_of, _coconut, _coconut_Expected, _coconut_MatchError, _coconut_SupportsAdd, _coconut_SupportsMinus, _coconut_SupportsMul, _coconut_SupportsPow, _coconut_SupportsTruediv, _coconut_SupportsFloordiv, _coconut_SupportsMod, _coconut_SupportsAnd, _coconut_SupportsXor, _coconut_SupportsOr, _coconut_SupportsLshift, _coconut_SupportsRshift, _coconut_SupportsMatmul, _coconut_SupportsInv, _coconut_SupportsLt, _coconut_SupportsLe, _coconut_SupportsGt, _coconut_SupportsGe, _coconut_StdlibProtocol, _coconut_iter_getitem, _coconut_base_compose, _coconut_forward_compose, _coconut_back_compose, _coconut_forward_star_compose, _coconut_back_star_compose, _coconut_forward_dubstar_compose, _coconut_back_dubstar_compose, _coconut_pipe, _coconut_star_pipe, _coconut_dubstar_pipe, _coconut_back_pipe, _coconut_back_star_pipe, _coconut_back_dubstar_pipe, _coconut_none_pipe, _coconut_none_star_pipe, _coconut_none_dubstar_pipe, _coconut_bool_and, _coconut_bool_or, _coconut_none_coalesce, _coconut_minus, _coconut_map, _coconut_partial, _coconut_lambda_partial, _coconut_builtin_partial, _coconut_left_section, _coconut_complex_partial, _coconut_get_function_match_error, _coconut_pattern_calls, _coconut_base_pattern_func, _coconut_addpattern, _coconut_sentinel, _coconut_assert, _coconut_raise, _coconut_mark_as_match, _coconut_mark_new_as_match, _coconut_match_params, _coconut_new_match_params, _coconut_gen_return, _coconut_returning_gen, _coconut_reiterable, _coconut_self_match_types, _coconut_self_match, _coconut_iterable_types, _coconut_match_take, _coconut_match_rest, _coconut_match_iterators, _coconut_pattern_iterators, _coconut_caught, _coconut_except_if, _coconut_is_data_type, _coconut_match_fields, _coconut_match_data_fields, _coconut_matched_fields, _coconut_tuple_getitem, _coconut_tuple_len, _coconut_fields_eq, _coconut_fields_hash, _coconut_all_fields, _coconut_dict_merge, _coconut_exec, _coconut_comma_op, _coconut_chain_op, _coconut_data_reduce, _coconut_arr_concat_op, _coconut_mk_anon_namedtuple, _coconut_mk_dict, _coconut_matmul, _coconut_py_str, _coconut_flatten, _coconut_multiset, _coconut_frozendict, _coconut_back_none_pipe, _coconut_back_none_star_pipe, _coconut_back_none_dubstar_pipe, _coconut_forward_none_compose, _coconut_back_none_compose, _coconut_forward_none_star_compose, _coconut_back_none_star_compose, _coconut_forward_none_dubstar_compose, _coconut_back_none_dubstar_compose, _coconut_call_or_coefficient, _coconut_in, _coconut_not_in, _coconut_attritemgetter, _coconut_if_op, _coconut_CoconutWarning, _coconut_lazy_module, _coconut_lazy_get, _coconut_type, _coconut_assert_msg, _coconut_eager_thunk, _coconut_update, _coconut_updater, _coconut_update_target, _coconut_match_signature, _coconut_implicit_lambda, _coconut_lazy_annotate_def, _coconut_lazy_annotate_namespace, _coconut_type_alias, _coconut_star_import, _coconut_header_vars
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

import gc  #1 (line in Coconut source)
import os  #2 (line in Coconut source)
from io import StringIO  #3 (line in Coconut source)

import pytest  #5 (line in Coconut source)

from prelude import Just  #7 (line in Coconut source)
from prelude import nothing  #7 (line in Coconut source)
from prelude import unIO  #7 (line in Coconut source)
from prelude import asTypeOf  #7 (line in Coconut source)
from prelude import bind  #7 (line in Coconut source)
from prelude import IO  #7 (line in Coconut source)
from prelude import either  #7 (line in Coconut source)
from prelude.base.types import ErrorCall  #8 (line in Coconut source)
from prelude.Control.Arrow import _coconut_op_U5e_U3e_U3e  #9 (line in Coconut source)
from prelude.Control.Arrow import _coconut_op_U3e_U3e_U5e  #9 (line in Coconut source)
from prelude.Control.Arrow import _coconut_op_U5e_U3c_U3c  #9 (line in Coconut source)
from prelude.Control.Arrow import _coconut_op_U3c_U3c_U5e  #9 (line in Coconut source)
from prelude.Control.Arrow import Kleisli  #9 (line in Coconut source)
from prelude.Control.Arrow import runKleisli  #9 (line in Coconut source)
from prelude.Control.Concurrent import threadWaitReadSTM  #17 (line in Coconut source)
from prelude.Control.Concurrent import forkIO  #17 (line in Coconut source)
from prelude.Control.Concurrent.MVar import newEmptyMVar  #18 (line in Coconut source)
from prelude.Control.Concurrent.MVar import addMVarFinalizer  #18 (line in Coconut source)
from prelude.Control.Exception.Base import try_  #19 (line in Coconut source)
from prelude.Control.Exception.Base import annotateIO  #19 (line in Coconut source)
from prelude.Control.Exception.Base import ErrorAnnotation  #19 (line in Coconut source)
from prelude.Control.Exception.Base import displayExceptionWithInfo  #19 (line in Coconut source)
from prelude.Control.Exception.Base import whileHandling  #19 (line in Coconut source)
from prelude.Control.Monad.ST.Strict import runST  #26 (line in Coconut source)
from prelude.Control.Monad.STM import atomically  #27 (line in Coconut source)
from prelude.Data.Bifoldable1 import bifoldMap1  #28 (line in Coconut source)
from prelude.Data.Bitraversable import firstA  #29 (line in Coconut source)
from prelude.Data.Bitraversable import secondA  #29 (line in Coconut source)
from prelude.Data.Bits import _coconut_op_U21_U3e_U3e_U2e  #30 (line in Coconut source)
from prelude.Data.Bits import _coconut_op_U21_U3c_U3c_U2e  #30 (line in Coconut source)
from prelude.Data.Bits import And  #30 (line in Coconut source)
from prelude.Data.Bits import getAnd  #30 (line in Coconut source)
_coconut_star_import_0 = _coconut_star_import(_coconut.globals(), "prelude.Data.Data")  #31 (line in Coconut source)
from prelude.Data.Data import *  #31 (line in Coconut source)
_coconut_star_import_0.finish()  #31 (line in Coconut source)
from prelude.Data.Functor.Contravariant import _coconut_op_U3e_U24  #32 (line in Coconut source)
from prelude.Data.Functor.Contravariant import _coconut_op_U24_U3c  #32 (line in Coconut source)
from prelude.Data.Functor.Contravariant import Predicate  #32 (line in Coconut source)
from prelude.Data.Ord import Down  #33 (line in Coconut source)
from prelude.Data.Ord import getDown  #33 (line in Coconut source)
from prelude.Data.STRef.Strict import newSTRef  #34 (line in Coconut source)
from prelude.Data.STRef.Strict import readSTRef  #34 (line in Coconut source)
from prelude.Data.Type.Coercion import testCoercion as coercionOf  #35 (line in Coconut source)
from prelude.Data.Type.Coercion import coerceWith  #35 (line in Coconut source)
from prelude.Data.Typeable import typeOf  #36 (line in Coconut source)
from prelude.System.Mem.Weak import addFinalizer  #37 (line in Coconut source)
from prelude.System.Mem.Weak import setFinalizerExceptionHandler  #37 (line in Coconut source)
from prelude.System.Mem.Weak import getFinalizerExceptionHandler  #37 (line in Coconut source)
from prelude.System.Mem.Weak import printToHandleFinalizerExceptionHandler  #37 (line in Coconut source)
from prelude.Text.Printf import FieldFormat  #43 (line in Coconut source)
from prelude.Text.Printf import LeftAdjust  #43 (line in Coconut source)
from prelude.Text.Printf import SignPlus  #43 (line in Coconut source)
from prelude.Text.Printf import formatArg  #43 (line in Coconut source)
from prelude.Text.Printf import errorBadFormat  #43 (line in Coconut source)
from prelude.Text.Printf import printfString  #43 (line in Coconut source)
from prelude.Text.ParserCombinators.ReadP import readP_to_S  #51 (line in Coconut source)
from prelude.Text.Read.Lex import lexChar  #52 (line in Coconut source)
from prelude.Text.Read.Lex import Char  #52 (line in Coconut source)
from prelude.Unsafe.Coerce import unsafeCoerce  #53 (line in Coconut source)


def test_operators():  #56 (line in Coconut source)
    assert (  #57 (line in Coconut source)
        ((_coconut_op_U5e_U3e_U3e)((_coconut_complex_partial(_coconut.operator.add, {1: 1}, 2, ())), (_coconut_complex_partial(_coconut.operator.mul, {1: 2}, 2, ()))))(3) == 8 == ((_coconut_op_U3c_U3c_U5e)((_coconut_complex_partial(_coconut.operator.mul, {1: 2}, 2, ())), (_coconut_complex_partial(_coconut.operator.add, {1: 1}, 2, ()))))(3) and ((_coconut_op_U3e_U3e_U5e)((_coconut_complex_partial(_coconut.operator.add, {1: 1}, 2, ())), (_coconut_complex_partial(_coconut.operator.mul, {1: 2}, 2, ()))))(3) == 8 == ((_coconut_op_U5e_U3c_U3c)((_coconut_complex_partial(_coconut.operator.mul, {1: 2}, 2, ())), (_coconut_complex_partial(_coconut.operator.add, {1: 1}, 2, ()))  #58 (line in Coconut source)
        ))(3))  #59 (line in Coconut source)
    def _coconut_lambda_0(s: str):  #61 (line in Coconut source)
        return [s, s + "!"]  #61 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_lambda_0, None, lambda: {"str": lambda: str})  #61 (line in Coconut source)



    k = (_coconut_op_U3e_U3e_U5e)((_coconut_op_U5e_U3e_U3e)(str, Kleisli(_coconut_lambda_0)), len)  #61 (line in Coconut source)
    assert runKleisli(k)(12) == [2, 3]  #62 (line in Coconut source)
    even_ = Predicate(lambda x: x % 2 == 0)  #63 (line in Coconut source)
    assert ((_coconut_op_U3e_U24)(4, even_))("anything") and not ((_coconut_op_U24_U3c)(even_, 3))("anything")  #64 (line in Coconut source)
    assert (  #65 (line in Coconut source)
        ((_coconut_op_U21_U3e_U3e_U2e)(0b1100, 2), (_coconut_op_U21_U3c_U3c_U2e)(1, 3)) == (3, 8)  #66 (line in Coconut source)
        and getAnd(And(5)) == 5  #67 (line in Coconut source)
        and getDown(Down(1)) == 1)  #68 (line in Coconut source)



def test_small_functions():  #72 (line in Coconut source)
    half = lambda x: Just(x // 2) if x % 2 == 0 else nothing  #73 (line in Coconut source)
    assert firstA(half, (4, 1)) == Just((2, 1)) and secondA(half, (4, 1)) == nothing  #74 (line in Coconut source)
    assert bifoldMap1(lambda x: [x,], lambda y: [str(y),], (1, 2)) == [1, "2"]  #75 (line in Coconut source)
    assert runST((bind)(newSTRef(5), readSTRef)) == 5 and unsafeCoerce(3) == 3  #76 (line in Coconut source)
    assert (fmap)(_coconut_complex_partial(coerceWith, {1: 1}, 2, ()), coercionOf(typeOf(1), typeOf(2))) == Just(1)  #77 (line in Coconut source)
    assert coercionOf(typeOf(1), typeOf("a")) == nothing  #78 (line in Coconut source)
    assert (  #79 (line in Coconut source)
        readP_to_S(lexChar, "\\nab") == [(Char("\n"), "ab"),]  #80 (line in Coconut source)
        and readP_to_S(lexChar, "xy") == [(Char("x"), "y"),])  #81 (line in Coconut source)



class Point(_coconut.NamedTuple("Point", [("x", 'int'), ("y", 'int')])):  #85 (line in Coconut source)
    __slots__ = ()  #85 (line in Coconut source)
    _coconut_is_data = True  #85 (line in Coconut source)
    __match_args__ = ('x', 'y')  #85 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #85 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #85 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #85 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #85 (line in Coconut source)
    def __eq__(self, other):  #85 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #85 (line in Coconut source)
    def __hash__(self):  #85 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #85 (line in Coconut source)
    if not TYPE_CHECKING:  #85 (line in Coconut source)
        x: int  #85 (line in Coconut source)
        y: int  #85 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #85 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #85 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #85 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #85 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #85 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (x, y,) = _coconut.data_field_getters(2)  #85 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #85 (line in Coconut source)

    @_coconut_tco  #86 (line in Coconut source)
    def __formatArg__(self, fmt: FieldFormat) -> str:  #86 (line in Coconut source)
        if fmt.fmtChar in "dv":  #89 (line in Coconut source)
            return formatArg(self.x, fmt) + "," + formatArg(self.y, fmt)  #88 (line in Coconut source)
        return _coconut_tail_call_of(errorBadFormat)(fmt.fmtChar)  #90 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('x', 'y'))  #87 (line in Coconut source)

def test_printf_fields():  #94 (line in Coconut source)
    fmt = FieldFormat(fmtFlags="-+#")  #95 (line in Coconut source)
    assert (fmt.fmtAdjust, fmt.fmtSign, fmt.fmtAlternate) == (  #96 (line in Coconut source)
        Just(LeftAdjust()), Just(SignPlus()), True)  #97 (line in Coconut source)
    assert (FieldFormat().fmtAdjust, FieldFormat().fmtSign) == (nothing, nothing)  #99 (line in Coconut source)
    assert printfString("<%+d>", Point(1, -2)) == "<+1,-2>"  #100 (line in Coconut source)
    with pytest.raises(ErrorCall, match="bad formatting char 's'"):  #101 (line in Coconut source)
        printfString("%s", Point(1, 2))  #102 (line in Coconut source)



def test_data_folds():  #105 (line in Coconut source)
    p = Point(1, 2)  #106 (line in Coconut source)
    assert (  #107 (line in Coconut source)
        gfoldl(lambda f, x: f(x * 10), ident, p) == Point(10, 20)  #108 (line in Coconut source)
        and gfoldl(lambda n, _: n + 1, const(0), [1, 2, 3]) == 3)  #109 (line in Coconut source)
    con = toConstr(p)  #111 (line in Coconut source)
    assert gunfold(lambda f: f(7), ident, con) == Point(7, 7)  #112 (line in Coconut source)
    assert fromConstrM([1, 2], con) == [  #113 (line in Coconut source)
        Point(1, 1), Point(1, 2), Point(2, 1), Point(2, 2)]  #114 (line in Coconut source)
    half = lambda x: Just(x // 2) if x % 2 == 0 else nothing  #116 (line in Coconut source)
    assert [(asTypeOf)(gmapMp(half, xs), nothing) for xs in ([1, 4, 6], [1, 3])] == [  #117 (line in Coconut source)
        Just([1, 2, 3]), nothing]  #118 (line in Coconut source)
    assert [(asTypeOf)(gmapMo(half, xs), nothing) for xs in ([1, 4, 6], [1, 3])] == [  #120 (line in Coconut source)
        Just([1, 2, 6]), nothing]  #121 (line in Coconut source)
    values = [Just(1), nothing, [1,], [], True, 5, 2.5, "s"]  #123 (line in Coconut source)
    assert all(  #124 (line in Coconut source)
        (repConstr(dataTypeOf(x), constrRep(toConstr(x))) == toConstr(x) for x in values))  #125 (line in Coconut source)
    assert dataTypeRep(dataTypeOf(5)) == IntRep() and isNorepType(dataTypeOf({1}))  #127 (line in Coconut source)
    assert (tyconUQname("a.b.C"), tyconModule("a.b.C")) == ("C", "a.b")  #128 (line in Coconut source)



class _Key(): pass  #131 (line in Coconut source)


def test_finalizers():  #134 (line in Coconut source)
    old = (unIO)(getFinalizerExceptionHandler)  #135 (line in Coconut source)
    out = StringIO()  #136 (line in Coconut source)
    (unIO)(setFinalizerExceptionHandler(printToHandleFinalizerExceptionHandler(out)))  #137 (line in Coconut source)
    try:  #138 (line in Coconut source)
        (unIO)(addFinalizer(_Key(), IO(lambda: 1 // 0)))  #139 (line in Coconut source)
        gc.collect()  #140 (line in Coconut source)
    finally:  #141 (line in Coconut source)
        (unIO)(setFinalizerExceptionHandler(old))  #142 (line in Coconut source)
    assert "ZeroDivisionError" in out.getvalue() or "division" in out.getvalue()  #143 (line in Coconut source)
    seen = []  #144 (line in Coconut source)
    (unIO)(((bind)(newEmptyMVar, (lambda m: addMVarFinalizer(m, IO(lambda: seen.append(1)))))))  #145 (line in Coconut source)
    gc.collect()  #146 (line in Coconut source)
    assert seen == [1,]  #147 (line in Coconut source)



def _raise_twice():  #150 (line in Coconut source)
    try:  #151 (line in Coconut source)
        raise KeyError("first")  #152 (line in Coconut source)
    except KeyError:  #153 (line in Coconut source)
        raise ValueError("second")  #154 (line in Coconut source)



def test_exception_info():  #157 (line in Coconut source)
    err = (  #158 (line in Coconut source)
        (either)(ident, ident,  #161 (line in Coconut source)
        (unIO)(  #160 (line in Coconut source)
        try_(annotateIO(ErrorAnnotation("note"), IO(_raise_twice))))))  #159 (line in Coconut source)
    assert [type(w.exception) for w in whileHandling(err)] == [KeyError,]  #163 (line in Coconut source)
    info = displayExceptionWithInfo(err)  #164 (line in Coconut source)
    assert (  #165 (line in Coconut source)
        info.startswith("builtins.ValueError:\n\nsecond\n")  #166 (line in Coconut source)
        and "While handling 'first'" in info  #167 (line in Coconut source)
        and "note" in info)  #168 (line in Coconut source)



def test_wait_stm():  #172 (line in Coconut source)
    r, w = os.pipe()  #173 (line in Coconut source)
    ready, _ = (unIO)(threadWaitReadSTM(r))  #174 (line in Coconut source)
    (unIO)(forkIO(IO(lambda: os.write(w, b"x"))))  #175 (line in Coconut source)
    assert (unIO)(atomically(ready)) == ()  #176 (line in Coconut source)
    os.close(r)  #177 (line in Coconut source)
    os.close(w)  #178 (line in Coconut source)
