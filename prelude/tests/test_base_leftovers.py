#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x4798e202

# Compiled with Coconut version 3.4.0-post_dev37
# This file was compiled from ../../prelude-source/tests/test_base_leftovers.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev37', '39', True)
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
from prelude.Control.Concurrent import threadWaitReadSTM  #10 (line in Coconut source)
from prelude.Control.Concurrent import forkIO  #10 (line in Coconut source)
from prelude.Control.Concurrent.MVar import newEmptyMVar  #11 (line in Coconut source)
from prelude.Control.Concurrent.MVar import addMVarFinalizer  #11 (line in Coconut source)
from prelude.Control.Exception.Base import try_  #12 (line in Coconut source)
from prelude.Control.Exception.Base import annotateIO  #12 (line in Coconut source)
from prelude.Control.Exception.Base import ErrorAnnotation  #12 (line in Coconut source)
from prelude.Control.Exception.Base import displayExceptionWithInfo  #12 (line in Coconut source)
from prelude.Control.Exception.Base import whileHandling  #12 (line in Coconut source)
from prelude.Control.Monad.ST.Strict import runST  #19 (line in Coconut source)
from prelude.Control.Monad.STM import atomically  #20 (line in Coconut source)
from prelude.Data.Bifoldable1 import bifoldMap1  #21 (line in Coconut source)
from prelude.Data.Bitraversable import firstA  #22 (line in Coconut source)
from prelude.Data.Bitraversable import secondA  #22 (line in Coconut source)
from prelude.Data.Bits import _coconut_op_U21_U3e_U3e_U2e  #23 (line in Coconut source)
from prelude.Data.Bits import _coconut_op_U21_U3c_U3c_U2e  #23 (line in Coconut source)
from prelude.Data.Bits import And  #23 (line in Coconut source)
from prelude.Data.Bits import getAnd  #23 (line in Coconut source)
from prelude.Data.Data import *  #24 (line in Coconut source)
from prelude.Data.Functor.Contravariant import _coconut_op_U3e_U24  #25 (line in Coconut source)
from prelude.Data.Functor.Contravariant import _coconut_op_U24_U3c  #25 (line in Coconut source)
from prelude.Data.Functor.Contravariant import Predicate  #25 (line in Coconut source)
from prelude.Data.Ord import Down  #26 (line in Coconut source)
from prelude.Data.Ord import getDown  #26 (line in Coconut source)
from prelude.Data.STRef.Strict import newSTRef  #27 (line in Coconut source)
from prelude.Data.STRef.Strict import readSTRef  #27 (line in Coconut source)
from prelude.Data.Type.Coercion import testCoercion as coercionOf  #28 (line in Coconut source)
from prelude.Data.Type.Coercion import coerceWith  #28 (line in Coconut source)
from prelude.Data.Typeable import typeOf  #29 (line in Coconut source)
from prelude.System.Mem.Weak import addFinalizer  #30 (line in Coconut source)
from prelude.System.Mem.Weak import setFinalizerExceptionHandler  #30 (line in Coconut source)
from prelude.System.Mem.Weak import getFinalizerExceptionHandler  #30 (line in Coconut source)
from prelude.System.Mem.Weak import printToHandleFinalizerExceptionHandler  #30 (line in Coconut source)
from prelude.Text.Printf import FieldFormat  #36 (line in Coconut source)
from prelude.Text.Printf import LeftAdjust  #36 (line in Coconut source)
from prelude.Text.Printf import SignPlus  #36 (line in Coconut source)
from prelude.Text.Printf import formatArg  #36 (line in Coconut source)
from prelude.Text.Printf import errorBadFormat  #36 (line in Coconut source)
from prelude.Text.Printf import printfString  #36 (line in Coconut source)
from prelude.Text.ParserCombinators.ReadP import readP_to_S  #37 (line in Coconut source)
from prelude.Text.Read.Lex import lexChar  #38 (line in Coconut source)
from prelude.Text.Read.Lex import Char  #38 (line in Coconut source)
from prelude.Unsafe.Coerce import unsafeCoerce  #39 (line in Coconut source)


def test_operators():  #42 (line in Coconut source)
    assert ((_coconut_op_U5e_U3e_U3e)((_coconut_complex_partial(_coconut.operator.add, {1: 1}, 2, ())), (_coconut_complex_partial(_coconut.operator.mul, {1: 2}, 2, ()))))(3) == 8 == ((_coconut_op_U3c_U3c_U5e)((_coconut_complex_partial(_coconut.operator.mul, {1: 2}, 2, ())), (_coconut_complex_partial(_coconut.operator.add, {1: 1}, 2, ()))))(3) and ((_coconut_op_U3e_U3e_U5e)((_coconut_complex_partial(_coconut.operator.add, {1: 1}, 2, ())), (_coconut_complex_partial(_coconut.operator.mul, {1: 2}, 2, ()))))(3) == 8 == ((_coconut_op_U5e_U3c_U3c)((_coconut_complex_partial(_coconut.operator.mul, {1: 2}, 2, ())), (_coconut_complex_partial(_coconut.operator.add, {1: 1}, 2, ()))))(3)  #43 (line in Coconut source)
    def _coconut_lambda_0(s: str):  #44 (line in Coconut source)
        return [s, s + "!"]  #44 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_lambda_0, None, lambda: {"str": lambda: str})  #44 (line in Coconut source)



    k = (_coconut_op_U3e_U3e_U5e)((_coconut_op_U5e_U3e_U3e)(str, Kleisli(_coconut_lambda_0)), len)  #44 (line in Coconut source)
    assert runKleisli(k)(12) == [2, 3]  #45 (line in Coconut source)
    even_ = Predicate(lambda x: x % 2 == 0)  #46 (line in Coconut source)
    assert ((_coconut_op_U3e_U24)(4, even_))("anything") and not ((_coconut_op_U24_U3c)(even_, 3))("anything")  #47 (line in Coconut source)
    assert ((_coconut_op_U21_U3e_U3e_U2e)(0b1100, 2), (_coconut_op_U21_U3c_U3c_U2e)(1, 3)) == (3, 8) and getAnd(And(5)) == 5 and getDown(Down(1)) == 1  #48 (line in Coconut source)



def test_small_functions():  #51 (line in Coconut source)
    half = lambda x: Just(x // 2) if x % 2 == 0 else nothing  #52 (line in Coconut source)
    assert firstA(half, (4, 1)) == Just((2, 1)) and secondA(half, (4, 1)) == nothing  #53 (line in Coconut source)
    assert bifoldMap1(lambda x: [x,], lambda y: [str(y),], (1, 2)) == [1, "2"]  #54 (line in Coconut source)
    assert runST((bind)(newSTRef(5), readSTRef)) == 5 and unsafeCoerce(3) == 3  #55 (line in Coconut source)
    assert (fmap)(_coconut_complex_partial(coerceWith, {1: 1}, 2, ()), coercionOf(typeOf(1), typeOf(2))) == Just(1)  #56 (line in Coconut source)
    assert coercionOf(typeOf(1), typeOf("a")) == nothing  #57 (line in Coconut source)
    assert readP_to_S(lexChar, "\\nab") == [(Char("\n"), "ab"),] and readP_to_S(lexChar, "xy") == [(Char("x"), "y"),]  #58 (line in Coconut source)



class Point(_coconut.typing.NamedTuple("Point", [("x", 'int'), ("y", 'int')])):  #61 (line in Coconut source)
    __slots__ = ()  #61 (line in Coconut source)
    _coconut_is_data = True  #61 (line in Coconut source)
    __match_args__ = ('x', 'y')  #61 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #61 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #61 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #61 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #61 (line in Coconut source)
    def __eq__(self, other):  #61 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #61 (line in Coconut source)
    def __hash__(self):  #61 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #61 (line in Coconut source)
    if not TYPE_CHECKING:  #61 (line in Coconut source)
        x: int  #61 (line in Coconut source)
        y: int  #61 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #61 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #61 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #61 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #61 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #61 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (x, y,) = _coconut.data_field_getters(2)  #61 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #61 (line in Coconut source)

    @_coconut_tco  #62 (line in Coconut source)
    def __formatArg__(self, fmt: FieldFormat) -> str:  #62 (line in Coconut source)
        if fmt.fmtChar in "dv":  #63 (line in Coconut source)
            return formatArg(self.x, fmt) + "," + formatArg(self.y, fmt)  #63 (line in Coconut source)
        return _coconut_tail_call_of(errorBadFormat)(fmt.fmtChar)  #63 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('x', 'y'))  #63 (line in Coconut source)

def test_printf_fields():  #66 (line in Coconut source)
    fmt = FieldFormat(fmtFlags="-+#")  #67 (line in Coconut source)
    assert (fmt.fmtAdjust, fmt.fmtSign, fmt.fmtAlternate) == (Just(LeftAdjust()), Just(SignPlus()), True)  #68 (line in Coconut source)
    assert (FieldFormat().fmtAdjust, FieldFormat().fmtSign) == (nothing, nothing)  #69 (line in Coconut source)
    assert printfString("<%+d>", Point(1, -2)) == "<+1,-2>"  #70 (line in Coconut source)
    with pytest.raises(ErrorCall, match="bad formatting char 's'"):  #71 (line in Coconut source)
        printfString("%s", Point(1, 2))  #72 (line in Coconut source)



def test_data_folds():  #75 (line in Coconut source)
    p = Point(1, 2)  #76 (line in Coconut source)
    assert gfoldl(lambda f, x: f(x * 10), ident, p) == Point(10, 20) and gfoldl(lambda n, _: n + 1, const(0), [1, 2, 3]) == 3  #77 (line in Coconut source)
    con = toConstr(p)  #78 (line in Coconut source)
    assert gunfold(lambda f: f(7), ident, con) == Point(7, 7)  #79 (line in Coconut source)
    assert fromConstrM([1, 2], con) == [Point(1, 1), Point(1, 2), Point(2, 1), Point(2, 2)]  #80 (line in Coconut source)
    half = lambda x: Just(x // 2) if x % 2 == 0 else nothing  #81 (line in Coconut source)
    assert [(asTypeOf)(gmapMp(half, xs), nothing) for xs in ([1, 4, 6], [1, 3])] == [Just([1, 2, 3]), nothing]  #82 (line in Coconut source)
    assert [(asTypeOf)(gmapMo(half, xs), nothing) for xs in ([1, 4, 6], [1, 3])] == [Just([1, 2, 6]), nothing]  #83 (line in Coconut source)
    values = [Just(1), nothing, [1,], [], True, 5, 2.5, "s"]  #84 (line in Coconut source)
    assert all((repConstr(dataTypeOf(x), constrRep(toConstr(x))) == toConstr(x) for x in values))  #85 (line in Coconut source)
    assert dataTypeRep(dataTypeOf(5)) == IntRep() and isNorepType(dataTypeOf({1}))  #86 (line in Coconut source)
    assert (tyconUQname("a.b.C"), tyconModule("a.b.C")) == ("C", "a.b")  #87 (line in Coconut source)



class _Key(): pass  #90 (line in Coconut source)


def test_finalizers():  #93 (line in Coconut source)
    old = (unIO)(getFinalizerExceptionHandler)  #94 (line in Coconut source)
    out = StringIO()  #95 (line in Coconut source)
    (unIO)(setFinalizerExceptionHandler(printToHandleFinalizerExceptionHandler(out)))  #96 (line in Coconut source)
    try:  #97 (line in Coconut source)
        (unIO)(addFinalizer(_Key(), IO(lambda: 1 // 0)))  #98 (line in Coconut source)
        gc.collect()  #99 (line in Coconut source)
    finally:  #100 (line in Coconut source)
        (unIO)(setFinalizerExceptionHandler(old))  #101 (line in Coconut source)
    assert "ZeroDivisionError" in out.getvalue() or "division" in out.getvalue()  #102 (line in Coconut source)
    seen = []  #103 (line in Coconut source)
    (unIO)(((bind)(newEmptyMVar, (lambda m: addMVarFinalizer(m, IO(lambda: seen.append(1)))))))  #104 (line in Coconut source)
    gc.collect()  #105 (line in Coconut source)
    assert seen == [1,]  #106 (line in Coconut source)



def _raise_twice():  #109 (line in Coconut source)
    try:  #110 (line in Coconut source)
        raise KeyError("first")  #111 (line in Coconut source)
    except KeyError:  #112 (line in Coconut source)
        raise ValueError("second")  #113 (line in Coconut source)



def test_exception_info():  #116 (line in Coconut source)
    err = (  #117 (line in Coconut source)
        (either)(ident, ident,  #120 (line in Coconut source)
        (unIO)(  #119 (line in Coconut source)
        try_(annotateIO(ErrorAnnotation("note"), IO(_raise_twice))))))  #118 (line in Coconut source)
    assert [type(w.exception) for w in whileHandling(err)] == [KeyError,]  #122 (line in Coconut source)
    info = displayExceptionWithInfo(err)  #123 (line in Coconut source)
    assert info.startswith("builtins.ValueError:\n\nsecond\n") and "While handling 'first'" in info and "note" in info  #124 (line in Coconut source)



def test_wait_stm():  #127 (line in Coconut source)
    r, w = os.pipe()  #128 (line in Coconut source)
    ready, _ = (unIO)(threadWaitReadSTM(r))  #129 (line in Coconut source)
    (unIO)(forkIO(IO(lambda: os.write(w, b"x"))))  #130 (line in Coconut source)
    assert (unIO)(atomically(ready)) == ()  #131 (line in Coconut source)
    os.close(r)  #132 (line in Coconut source)
    os.close(w)  #133 (line in Coconut source)
