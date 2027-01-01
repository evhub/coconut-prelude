#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x693712de

# Compiled with Coconut version 3.4.0-post_dev142
# This file was compiled from ../../prelude-source/tests/test_monad_catch.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""Tests for Control.Monad.Catch, Control.Monad.Trans.Control, MonadCont, and the rest of mtl and transformers."""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev142', '39', True)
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
    from __coconut__ import TYPE_CHECKING, Expected, reduce, takewhile, dropwhile, tee, count, makedata, derive_data_methods, consume, process_map, thread_map, addpattern, recursive_generator, starmap, reiterable, scan, groupsof, memoize, zip_longest, override, flatten, ident, call, safe_call, flip, const, lift_apart, all_equal, collectby, mapreduce, multi_enumerate, cartesian_product, multiset, frozendict, sentinel, cycle, iterate, unfold, windowsof, and_then, and_then_await, async_map, py_bytes, py_chr, py_dict, py_hex, py_input, py_int, py_map, py_object, py_oct, py_open, py_print, py_range, py_str, py_super, py_zip, py_filter, py_reversed, py_enumerate, py_repr, py_breakpoint, py_min, py_max, py_sum, py_pow, py_round, py_isinstance, py_issubclass, MatchError, CoconutWarning, MYPY, enumerate, filter, isinstance, issubclass, map, max, min, reversed, zip, concurrent_map, datamaker, of, parallel_map, prepattern, recursive_iterator  # pyright: ignore[reportAssignmentType, reportWildcardImportFromLibrary]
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



if TYPE_CHECKING:  #3 (line in Coconut source)
    import typing as T  #3 (line in Coconut source)
else:  #3 (line in Coconut source)
    try:  #3 (line in Coconut source)
        T = _coconut.typing  #3 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #3 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #3 (line in Coconut source)

import prelude.Control.Monad.Catch as C  #5 (line in Coconut source)
import prelude.Control.Monad.Catch.Pure as P  #6 (line in Coconut source)
import prelude.Control.Monad.Trans.RWS as RWS  #7 (line in Coconut source)
import prelude.Control.Monad.Trans.State.Lazy as St  #8 (line in Coconut source)
import prelude.Control.Monad.Trans.Writer.CPS as W  #9 (line in Coconut source)
import prelude.Control.Monad.Trans.Reader as R  #10 (line in Coconut source)
from prelude import IO  #11 (line in Coconut source)
from prelude import unIO  #11 (line in Coconut source)
from prelude import pure  #11 (line in Coconut source)
from prelude import bind  #11 (line in Coconut source)
from prelude import seqM  #11 (line in Coconut source)
from prelude import fmap  #11 (line in Coconut source)
from prelude import Just  #11 (line in Coconut source)
from prelude import nothing  #11 (line in Coconut source)
from prelude import Left  #11 (line in Coconut source)
from prelude import Right  #11 (line in Coconut source)
from prelude import mapM_  #11 (line in Coconut source)
from prelude.Control.Concurrent.STM import atomically  #12 (line in Coconut source)
from prelude.Control.Concurrent.STM import newTVarIO  #12 (line in Coconut source)
from prelude.Control.Concurrent.STM import writeTVar  #12 (line in Coconut source)
from prelude.Control.Concurrent.STM import readTVarIO  #12 (line in Coconut source)
from prelude.Control.Concurrent.STM import catchSTM  #12 (line in Coconut source)
from prelude.Control.Concurrent.STM import throwSTM  #12 (line in Coconut source)
from prelude.Control.Concurrent.STM import STM  #12 (line in Coconut source)
from prelude.Control.Exception import getMaskingState  #21 (line in Coconut source)
from prelude.Control.Exception import MaskedInterruptible  #21 (line in Coconut source)
from prelude.Control.Exception import Unmasked  #21 (line in Coconut source)
from prelude.Control.Exception import bracket as bracketIO  #21 (line in Coconut source)
from prelude.Control.Monad.Catch import ExitCaseSuccess  #27 (line in Coconut source)
from prelude.Control.Monad.Catch import ExitCaseException  #27 (line in Coconut source)
from prelude.Control.Monad.Catch import ExitCaseAbort  #27 (line in Coconut source)
from prelude.Control.Monad.Cont import evalCont  #28 (line in Coconut source)
from prelude.Control.Monad.Cont import evalContT  #28 (line in Coconut source)
from prelude.Control.Monad.Cont import callCC  #28 (line in Coconut source)
from prelude.Control.Monad.Cont import label  #28 (line in Coconut source)
from prelude.Control.Monad.Cont import label_  #28 (line in Coconut source)
from prelude.Control.Monad.Cont.Class import liftCallCC  #29 (line in Coconut source)
from prelude.Control.Monad.Except import catchError  #30 (line in Coconut source)
from prelude.Control.Monad.Except import modifyError  #30 (line in Coconut source)
from prelude.Control.Monad.Except import onError  #30 (line in Coconut source)
from prelude.Control.Monad.Except import runExcept  #30 (line in Coconut source)
from prelude.Control.Monad.Except import mapExcept  #30 (line in Coconut source)
from prelude.Control.Monad.Identity import Identity  #37 (line in Coconut source)
from prelude.Control.Monad.Identity import runIdentity  #37 (line in Coconut source)
from prelude.Control.Monad.Identity import IdentityT  #37 (line in Coconut source)
from prelude.Control.Monad.Identity import runIdentityT  #37 (line in Coconut source)
from prelude.Control.Monad.Reader.Class import ask  #38 (line in Coconut source)
from prelude.Control.Monad.Reader.Class import local  #38 (line in Coconut source)
from prelude.Control.Monad.Select import select  #39 (line in Coconut source)
from prelude.Control.Monad.Select import runSelectT  #39 (line in Coconut source)
from prelude.Control.Monad.State.Class import get  #40 (line in Coconut source)
from prelude.Control.Monad.State.Class import put  #40 (line in Coconut source)
from prelude.Control.Monad.State.Class import modify  #40 (line in Coconut source)
from prelude.Control.Monad.Trans import lift  #41 (line in Coconut source)
from prelude.Control.Monad.Trans import liftIO  #41 (line in Coconut source)
from prelude.Control.Monad.Trans.Accum import runAccumT  #42 (line in Coconut source)
from prelude.Control.Monad.Trans.Accum import add  #42 (line in Coconut source)
from prelude.Control.Monad.Trans.Control import control  #43 (line in Coconut source)
from prelude.Control.Monad.Trans.Control import controlT  #43 (line in Coconut source)
from prelude.Control.Monad.Trans.Control import liftBaseWith  #43 (line in Coconut source)
from prelude.Control.Monad.Trans.Control import liftBaseOp  #43 (line in Coconut source)
from prelude.Control.Monad.Trans.Control import liftBaseOp_  #43 (line in Coconut source)
from prelude.Control.Monad.Trans.Control import liftWith  #43 (line in Coconut source)
from prelude.Control.Monad.Trans.Control import restoreT  #43 (line in Coconut source)
from prelude.Control.Monad.Trans.Except import runExceptT  #52 (line in Coconut source)
from prelude.Control.Monad.Trans.Except import throwE  #52 (line in Coconut source)
from prelude.Control.Monad.Trans.Except import onE  #52 (line in Coconut source)
from prelude.Control.Monad.Trans.Maybe import runMaybeT  #53 (line in Coconut source)
from prelude.Control.Monad.Trans.Maybe import hoistMaybe  #53 (line in Coconut source)
from prelude.Control.Monad.Writer.Class import tell  #54 (line in Coconut source)
from prelude.Control.Monad.Writer.Class import listen  #54 (line in Coconut source)
from prelude.Control.Monad.Writer.Class import pass_  #54 (line in Coconut source)
from prelude.Control.Monad.Writer.Class import censor  #54 (line in Coconut source)
from prelude.Data.IORef import newIORef  #55 (line in Coconut source)
from prelude.Data.IORef import readIORef  #55 (line in Coconut source)
from prelude.Data.IORef import modifyIORef  #55 (line in Coconut source)
from prelude.Data.IORef import IORef  #55 (line in Coconut source)
from prelude.tests.helpers import raised  #56 (line in Coconut source)


class Boom(Exception):  #59 (line in Coconut source)
    """An exception for tests."""  #60 (line in Coconut source)


boom = Boom("boom")  #63 (line in Coconut source)


def logged(body: _coconut.typing.Callable[[_coconut.typing.Callable[[str], T.Any]], T.Any]) -> (_coconut.typing.Tuple[T.Any, T.List[str]]):  #66 (line in Coconut source)
    """What body(log) returns when run in IO (or the exception it raises), and what it logged."""  #67 (line in Coconut source)
    ref: IORef[T.List[str]] = unIO(newIORef([]))  #68 (line in Coconut source)
    result = safe_call(_coconut_implicit_lambda(lambda _=None: unIO(body(lambda msg: liftIO(modifyIORef(ref, (_coconut_complex_partial(_coconut.operator.add, {1: [msg,]}, 2, ()))))))))  #69 (line in Coconut source)
    return (  #70 (line in Coconut source)
        result.error if result.error is not None else result.result, unIO(readIORef(ref)))  #71 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(logged)  #66 (line in Coconut source)


def test_throwM() -> None:  #75 (line in Coconut source)
    assert raised(_coconut_implicit_lambda(lambda _=None: unIO(C.throwM(boom)))) is boom  #76 (line in Coconut source)
    assert ((bind)(Just(1), (lambda _: C.throwM(boom)))) == nothing  #77 (line in Coconut source)
    assert ((bind)(Right(1), (lambda _: C.throwM(boom)))) == Left(boom)  #78 (line in Coconut source)
    assert ((bind)([1, 2], (lambda _: C.throwM(boom)))) == []  #79 (line in Coconut source)
    assert runMaybeT((seqM)(lift(Right(1)), C.throwM(boom))) == Left(boom)  #80 (line in Coconut source)
    assert raised(_coconut_implicit_lambda(lambda _=None: unIO(R.runReaderT(C.throwM(boom), 0)))) is boom  #81 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_throwM)  #75 (line in Coconut source)


def test_catch_in_base_monads() -> None:  #84 (line in Coconut source)
    @_coconut_tco  #85 (line in Coconut source)
    def _coconut_lambda_0(e: ZeroDivisionError):  #86 (line in Coconut source)
        return _coconut_tail_call_of(pure)("zero")  #86 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_lambda_0, None,  #85 (line in Coconut source)
        lambda: {"ZeroDivisionError": lambda: ZeroDivisionError})  #86 (line in Coconut source)



    assert (  #85 (line in Coconut source)
        unIO(C.catch(IO(lambda: 1 // 0), _coconut_lambda_0))  #86 (line in Coconut source)
        == "zero")  #87 (line in Coconut source)
    def _coconut_lambda_builder_0(_coconut_lambda_locals_0, _coconut_lambda_refs_0):  #89 (line in Coconut source)
        if TYPE_CHECKING:  #89 (line in Coconut source)
            _ = _coconut.typing.cast(_coconut.typing.Any, None)  #89 (line in Coconut source)
        else:  #89 (line in Coconut source)
            try: _ = _coconut_lambda_locals_0['_'] if '_' in _coconut_lambda_locals_0 else _coconut_lambda_refs_0()[0]()  #89 (line in Coconut source)
            except _coconut.NameError: pass  #89 (line in Coconut source)
        @_coconut_tco  #89 (line in Coconut source)
        def _coconut_lambda_1(e: KeyError):  #90 (line in Coconut source)
            return _coconut_tail_call_of(pure)("key")  #90 (line in Coconut source)
        if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_lambda_1, None,  #89 (line in Coconut source)
            lambda: {"KeyError": lambda: KeyError})  #90 (line in Coconut source)




        return _coconut_lambda_1  #89 (line in Coconut source)
    assert ((_coconut.isinstance)(  #89 (line in Coconut source)
        raised(_coconut_implicit_lambda(lambda _=None: unIO(C.catch(IO(lambda: 1 // 0), _coconut_lambda_builder_0(_coconut.locals(), TYPE_CHECKING or (lambda: (lambda: _, ))))))),  #90 (line in Coconut source)
        ZeroDivisionError))  #91 (line in Coconut source)
    assert C.catch(Left(boom), lambda e: Right(str(e))) == Right("boom")  #93 (line in Coconut source)
    @_coconut_tco  #94 (line in Coconut source)
    def _coconut_lambda_2(e: KeyError):  #94 (line in Coconut source)
        return _coconut_tail_call_of(Right)(0)  #94 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_lambda_2, None, lambda: {"KeyError": lambda: KeyError})  #94 (line in Coconut source)



    assert C.catch(Left(boom), _coconut_lambda_2) == Left(boom)  #94 (line in Coconut source)
    tvar = unIO(newTVarIO(0))  #95 (line in Coconut source)
    unIO(  #96 (line in Coconut source)
        atomically(  #97 (line in Coconut source)
            C.catch((seqM)(writeTVar(tvar, 1), throwSTM(boom)), lambda e: writeTVar(tvar, 2))))  #98 (line in Coconut source)
    assert unIO(readTVarIO(tvar)) == 2  #101 (line in Coconut source)
    # catchSTM looks at the annotation too
    @_coconut_tco  #103 (line in Coconut source)
    def _coconut_lambda_3(e: KeyError):  #103 (line in Coconut source)
        return _coconut_tail_call_of(STM.__pure__)(1)  #103 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_lambda_3, None, lambda: {"KeyError": lambda: KeyError})  #103 (line in Coconut source)



    typed = catchSTM(throwSTM(boom), _coconut_lambda_3)  #103 (line in Coconut source)
    assert raised(_coconut_implicit_lambda(lambda _=None: unIO(atomically(typed)))) is boom  #104 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_catch_in_base_monads)  #84 (line in Coconut source)


def test_catching_functions() -> None:  #107 (line in Coconut source)
    missing = IO(lambda: open("/nonexistent/file"))  #108 (line in Coconut source)
    assert (  #109 (line in Coconut source)
        unIO(C.catchIOError(missing, lambda e: pure("io")))  #110 (line in Coconut source)
        == "io"  #111 (line in Coconut source)
        == unIO(C.handleIOError(lambda e: pure("io"), missing)))  #112 (line in Coconut source)
    assert (  #114 (line in Coconut source)
        unIO(C.catchIf(lambda e: (_coconut.isinstance)(e, FileNotFoundError), missing, lambda e: pure("if")))  #115 (line in Coconut source)
        == "if")  #116 (line in Coconut source)
    assert ((_coconut.isinstance)(  #118 (line in Coconut source)
        raised(_coconut_implicit_lambda(lambda _=None: unIO(C.catchIf(const(False), missing, lambda e: pure("if"))))),  #119 (line in Coconut source)
        OSError))  #120 (line in Coconut source)
    just = lambda e: Just("just") if (_coconut.isinstance)(e, OSError) else nothing  #122 (line in Coconut source)
    assert (  #123 (line in Coconut source)
        unIO(C.catchJust(just, missing, pure))  #124 (line in Coconut source)
        == "just"  #125 (line in Coconut source)
        == unIO(C.handleJust(just, pure, missing)))  #126 (line in Coconut source)
    assert (  #128 (line in Coconut source)
        unIO(C.tryJust(just, missing)) == Left("just")  #129 (line in Coconut source)
        and unIO(C.tryJust(just, IO.__pure__(1))) == Right(1))  #130 (line in Coconut source)
    assert (  #132 (line in Coconut source)
        unIO(C.try_(C.throwM(boom))) == Left(boom)  #133 (line in Coconut source)
        and unIO(C.try_(IO.__pure__(1))) == Right(1))  #134 (line in Coconut source)
    assert ((_coconut.isinstance)(  #136 (line in Coconut source)
        raised(_coconut_implicit_lambda(lambda _=None: unIO(C.try_(IO(lambda: 1 // 0), KeyError)))),  #137 (line in Coconut source)
        ZeroDivisionError))  #138 (line in Coconut source)
    @_coconut_tco  #140 (line in Coconut source)
    def _coconut_lambda_4(e: KeyError):  #141 (line in Coconut source)
        return _coconut_tail_call_of(pure)("key")  #141 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_lambda_4, None,  #140 (line in Coconut source)
        lambda: {"KeyError": lambda: KeyError})  #141 (line in Coconut source)



    @_coconut_tco  #140 (line in Coconut source)
    def _coconut_lambda_5(e: OSError):  #142 (line in Coconut source)
        return _coconut_tail_call_of(pure)("os")  #142 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_lambda_5, None,  #140 (line in Coconut source)
        lambda: {"OSError": lambda: OSError})  #142 (line in Coconut source)



    handlers = [  #140 (line in Coconut source)
        C.Handler(_coconut_lambda_4),  #141 (line in Coconut source)
        C.Handler(_coconut_lambda_5)]  #142 (line in Coconut source)
    assert unIO(C.catches(missing, handlers)) == "os"  #144 (line in Coconut source)
    assert raised(_coconut_implicit_lambda(lambda _=None: unIO(C.catches(C.throwM(boom), handlers)))) is boom  #145 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_catching_functions)  #107 (line in Coconut source)


def test_catch_in_transformers() -> None:  #148 (line in Coconut source)
    # exceptions roll back the state to where catch was called, as in Haskell
    action = (  #150 (line in Coconut source)
        (bind)(  #153 (line in Coconut source)
        (seqM)(  #152 (line in Coconut source)
        put(1),  #151 (line in Coconut source)
        C.catch((seqM)(put(2), C.throwM(boom)), lambda e: pure("caught"))),  #152 (line in Coconut source)
        (lambda x: fmap(lambda s: (x, s), get))))  #153 (line in Coconut source)
    assert unIO(St.runStateT(action, 0)) == (("caught", 1), 1)  #155 (line in Coconut source)
    written = (seqM)(tell("a"), C.catch((seqM)(tell("b"), C.throwM(boom)), lambda e: tell("c")))  #156 (line in Coconut source)
    assert unIO(W.execWriterT(written)) == "ac"  #157 (line in Coconut source)
    # catch sees the inner monad's exceptions, and catchError the ExceptT's errors
    both = C.catch(throwE("left"), lambda e: pure("caught"))  #159 (line in Coconut source)
    assert unIO(runExceptT(both)) == Left("left")  #160 (line in Coconut source)
    assert unIO(runExceptT(C.catch(C.throwM(boom), lambda e: throwE("left")))) == Left("left")  #161 (line in Coconut source)
    assert unIO(runMaybeT(C.catch(hoistMaybe(nothing), lambda e: pure(1)))) == nothing  #162 (line in Coconut source)
    rws = (bind)(C.catch((seqM)((seqM)(put(9), tell("x")), C.throwM(boom)), lambda e: ask),  #163 (line in Coconut source)
        (lambda r: (seqM)(tell(r), get)))  #164 (line in Coconut source)
    assert unIO(RWS.runRWST(rws, "r", 5)) == (5, 5, "r")  #166 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_catch_in_transformers)  #148 (line in Coconut source)


def test_brackets_in_transformers() -> None:  #169 (line in Coconut source)
    use = lambda log, end: C.bracket(  #170 (line in Coconut source)
        fmap((lambda _: "r"), log("acquire")),  #171 (line in Coconut source)
        lambda r: log(f"release {r}"),  #172 (line in Coconut source)
        lambda r: (seqM)(log(f"use {r}"), end))  #173 (line in Coconut source)
    order = ["acquire", "use r", "release r"]  #175 (line in Coconut source)
    assert logged(lambda log: St.runStateT(use(log, (seqM)(put(1), pure("done"))), 0)) == (  #176 (line in Coconut source)
        ("done", 1), order)  #177 (line in Coconut source)
    assert logged(lambda log: St.runStateT(use(log, C.throwM(boom)), 0)) == (boom, order)  #179 (line in Coconut source)
    assert logged(lambda log: runExceptT(use(log, throwE("left")))) == (Left("left"), order)  #180 (line in Coconut source)
    assert logged(lambda log: runMaybeT(use(log, hoistMaybe(nothing)))) == (nothing, order)  #181 (line in Coconut source)
    # onException only runs for exceptions, but onError for every kind of failure
    assert logged(lambda log: runExceptT(C.onException(throwE("left"), log("cleanup")))) == (  #183 (line in Coconut source)
        Left("left"), [])  #184 (line in Coconut source)
    assert logged(lambda log: runExceptT(C.onError(throwE("left"), log("cleanup")))) == (  #186 (line in Coconut source)
        Left("left"), ["cleanup",])  #187 (line in Coconut source)
    assert logged(lambda log: runExceptT(C.onError(pure(1), log("cleanup")))) == (  #189 (line in Coconut source)
        Right(1), [])  #190 (line in Coconut source)
    assert logged(lambda log: runMaybeT(C.finally_(pure(1), log("cleanup")))) == (  #192 (line in Coconut source)
        Just(1), ["cleanup",])  #193 (line in Coconut source)
    # nothing is released if acquiring fails
    assert (  #196 (line in Coconut source)
        logged(  #197 (line in Coconut source)
            lambda log: runExceptT(  #198 (line in Coconut source)
                C.bracket(throwE("no"), lambda _: log("release"), lambda _: log("use"))))  #199 (line in Coconut source)
        == (Left("no"), []))  #202 (line in Coconut source)
    # an error in the release wins over one in the use
    assert logged(lambda log: runExceptT(C.bracket(pure(1), lambda _: throwE("release"), lambda _: throwE("use"))))[0] == Left(  #205 (line in Coconut source)
        "release")  #206 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_brackets_in_transformers)  #169 (line in Coconut source)


def test_general_bracket() -> None:  #210 (line in Coconut source)
    # the release gets how the use ended, and its state carries on from the use's
    stateful = lambda end: C.generalBracket(  #212 (line in Coconut source)
        put(1),  #213 (line in Coconut source)
        (lambda _, exited: (seqM)(modify((_coconut_complex_partial(_coconut.operator.mul, {1: 10}, 2, ()))), pure(exited))),  #214 (line in Coconut source)
        lambda _: (seqM)(modify((_coconut_complex_partial(_coconut.operator.add, {1: 1}, 2, ()))), end))  #215 (line in Coconut source)
    assert unIO(St.runStateT(stateful(pure("x")), 0)) == (  #217 (line in Coconut source)
        ("x", ExitCaseSuccess("x")), 20)  #218 (line in Coconut source)
    seen: T.List[T.Any] = []  #220 (line in Coconut source)
    note = lambda _, exited: liftIO(IO(lambda: seen.append(exited)))  #221 (line in Coconut source)
    assert (  #222 (line in Coconut source)
        raised(  #223 (line in Coconut source)
            lambda: unIO(  #224 (line in Coconut source)
                St.runStateT(C.generalBracket(put(1), note, lambda _: C.throwM(boom)), 0)))  #225 (line in Coconut source)
        is boom)  #228 (line in Coconut source)
    assert unIO(runExceptT(C.generalBracket(pure(1), note, lambda _: throwE("e")))) == Left(  #230 (line in Coconut source)
        "e")  #231 (line in Coconut source)
    assert unIO(runMaybeT(C.generalBracket(pure(1), note, lambda x: pure(x + 1)))) == Just(  #233 (line in Coconut source)
        (2, None))  #234 (line in Coconut source)
    assert seen == [ExitCaseException(boom), ExitCaseAbort(), ExitCaseSuccess(2)]  #236 (line in Coconut source)
    # the output of every part, each once
    written = C.generalBracket(tell("a"), (lambda *_: tell("c")), lambda _: tell("b"))  #238 (line in Coconut source)
    assert unIO(W.execWriterT(written)) == "abc"  #239 (line in Coconut source)
    assert (  #240 (line in Coconut source)
        C.generalBracket(Right(1), (lambda *_: Right("released")), lambda x: Right(x + 1))  #241 (line in Coconut source)
        == Right((2, "released")))  #242 (line in Coconut source)
    assert (  #244 (line in Coconut source)
        C.generalBracket(Right(1), (lambda *_: Right("released")), lambda x: Left(boom))  #245 (line in Coconut source)
        == Left(boom))  #246 (line in Coconut source)
    tvar = unIO(newTVarIO([]))  #248 (line in Coconut source)
    log = lambda x: C.catch(writeTVar(tvar, [x,]), lambda e: pure(()))  #249 (line in Coconut source)
    assert unIO(atomically(C.bracket(log(1), lambda _: log(3), lambda _: log(2)))) == ()  #250 (line in Coconut source)
    assert unIO(readTVarIO(tvar)) == [3,]  #251 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_general_bracket)  #210 (line in Coconut source)


def test_masking_in_transformers() -> None:  #254 (line in Coconut source)
    state = liftIO(getMaskingState)  #255 (line in Coconut source)
    masked = C.mask(  #256 (line in Coconut source)
        lambda restore: (bind)(state,  #257 (line in Coconut source)
            (lambda a: (bind)(restore((seqM)(put(1), state)), (lambda b: pure((a, b)))))))  #258 (line in Coconut source)
    assert unIO(St.runStateT(masked, 0)) == ((MaskedInterruptible(), Unmasked()), 1)  #261 (line in Coconut source)
    assert unIO(runExceptT(C.mask_(state))) == Right(MaskedInterruptible())  #262 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_masking_in_transformers)  #254 (line in Coconut source)


def test_catchT() -> None:  #265 (line in Coconut source)
    assert P.runCatch(P.catch(P.throwM(boom), lambda e: pure("caught"))) == Right("caught")  #266 (line in Coconut source)
    assert P.runCatch(P.throwM(boom)) == Left(boom)  #267 (line in Coconut source)
    # an exception doesn't undo the State under a CatchT
    counted = P.bracket(  #269 (line in Coconut source)
        lift(put(1)),  #270 (line in Coconut source)
        lambda _: lift(modify((_coconut_complex_partial(_coconut.operator.mul, {1: 10}, 2, ())))),  #271 (line in Coconut source)
        lambda _: (seqM)(lift(modify((_coconut_complex_partial(_coconut.operator.add, {1: 1}, 2, ())))), P.throwM(boom)))  #272 (line in Coconut source)
    assert St.runState(P.runCatchT(P.try_(counted)), 0) == (Right(Left(boom)), 20)  #274 (line in Coconut source)
    assert runIdentity(P.runCatchT(runExceptT(throwE("e")))) == Right(Left("e"))  #275 (line in Coconut source)
    assert P.runCatch((seqM)(mapM_(pure, range(5000)), pure(1))) == Right(1)  #276 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_catchT)  #265 (line in Coconut source)


def test_control() -> None:  #279 (line in Coconut source)
    # bracketIO only knows about IO, but its body can change the state
    ref = unIO(newIORef(0))  #281 (line in Coconut source)
    acquire, release = modifyIORef(ref, (_coconut_complex_partial(_coconut.operator.add, {1: 1}, 2, ()))), modifyIORef(ref, (_coconut_complex_partial(_coconut.operator.mul, {1: 10}, 2, ())))  #282 (line in Coconut source)
    changed = liftBaseOp(  #283 (line in Coconut source)
        _coconut_lambda_partial(bracketIO, acquire, lambda _: release), lambda _: (seqM)(modify((_coconut_complex_partial(_coconut.operator.add, {1: 5}, 2, ()))), pure("ok")))  #284 (line in Coconut source)
    assert unIO(St.runStateT(changed, 1)) == ("ok", 6) and unIO(readIORef(ref)) == 10  #286 (line in Coconut source)
    stack = control(lambda run: run((seqM)(put(2), lift(throwE("e")))))  #287 (line in Coconut source)
    assert unIO(runExceptT(St.runStateT(stack, 0))) == Left("e")  #288 (line in Coconut source)
    twice = lambda io: (bind)(io, (lambda _: io))  #289 (line in Coconut source)
    # the state of the last run is the one that's restored
    assert unIO(St.runStateT(liftBaseOp_(twice, modify((_coconut_complex_partial(_coconut.operator.add, {1: 1}, 2, ())))), 0)) == ((), 1)  #291 (line in Coconut source)
    assert unIO(St.runStateT(liftBaseWith(lambda run: fmap(_coconut.operator.itemgetter((1)), run(put(7)))), 0)) == (7, 0)  #292 (line in Coconut source)
    assert runMaybeT(liftWith(lambda run: run(pure(1)))) == pure(Just(Just(1)))  #293 (line in Coconut source)
    assert St.runState(restoreT(pure(("a", 5))), 0) == ("a", 5)  #294 (line in Coconut source)
    assert runExcept(controlT(lambda run: run(throwE(1)))) == Left(1)  #295 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_control)  #279 (line in Coconut source)


def test_lifted_mtl_operations() -> None:  #298 (line in Coconut source)
    listened = R.runReaderT(runMaybeT(W.runWriterT((seqM)(tell("a"), ask))), "env")  #299 (line in Coconut source)
    assert listened == Just(("env", "a")) or runIdentity(listened) == Just(("env", "a"))  #300 (line in Coconut source)
    # listen and pass_ reach a WriterT under other transformers
    under = runExceptT((seqM)(tell("a"), listen((seqM)(tell("b"), pure(1)))))  #302 (line in Coconut source)
    assert W.runWriter(under) == (Right((1, "b")), "ab")  #303 (line in Coconut source)
    assert W.runWriter(runExceptT(pass_((seqM)(tell("ab"), pure((1, ((lambda _coconut_obj: _coconut_obj.upper()) if TYPE_CHECKING else _coconut.operator.methodcaller("upper")))))))) == (  #304 (line in Coconut source)
        Right(1), "AB")  #305 (line in Coconut source)
    assert W.runWriter(runMaybeT(pass_((seqM)(tell("ab"), hoistMaybe(nothing))))) == (  #307 (line in Coconut source)
        nothing, "ab")  #308 (line in Coconut source)
    assert W.runWriter(St.runStateT(censor(((lambda _coconut_obj: _coconut_obj.upper()) if TYPE_CHECKING else _coconut.operator.methodcaller("upper")), (seqM)(put(3), tell("x"))), 0)) == (  #310 (line in Coconut source)
        ((), 3), "X")  #311 (line in Coconut source)
    assert W.runWriter(runAccumT(listen((seqM)(add([2,]), tell("w"))), [1,])) == (  #313 (line in Coconut source)
        (((), "w"), [2,]), "w")  #314 (line in Coconut source)
    assert R.runReader(St.runStateT(local((_coconut_complex_partial(_coconut.operator.add, {1: 1}, 2, ())), (bind)(ask, put)), 0), 1) == ((), 2)  #316 (line in Coconut source)
    # catchError through a MaybeT
    assert runExcept(runMaybeT(catchError(lift(throwE("e")), lambda e: pure(e)))) == Right(  #318 (line in Coconut source)
        Just("e"))  #319 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_lifted_mtl_operations)  #298 (line in Coconut source)


def test_callCC_in_transformers() -> None:  #323 (line in Coconut source)
    # like mtl's, callCC keeps the state at the point of the escape
    early = callCC(lambda k: (seqM)((seqM)((seqM)(put(5), k("out")), put(9)), pure("end")))  #325 (line in Coconut source)
    assert evalCont(St.runStateT(early, 0)) == ("out", 5)  #326 (line in Coconut source)
    assert evalCont(runExceptT(callCC(lambda k: (bind)(lift(pure(1)), k)))) == Right(1)  #327 (line in Coconut source)
    assert evalCont(W.runWriterT((bind)((seqM)(tell("a"), callCC(lambda k: k(1))), (lambda x: (seqM)(tell("b"), pure(x)))))) == (  #328 (line in Coconut source)
        1, "ab")  #329 (line in Coconut source)
    assert evalCont((bind)(callCC(lambda k: (seqM)(k(1), pure(2))), (lambda x: pure(x + 1)))) == 2  #331 (line in Coconut source)
    # transformers' liftCallCC goes back to the state callCC was called in
    reset = St.liftCallCC(callCC, lambda k: (seqM)(put(5), k("out")))  #333 (line in Coconut source)
    keep = St.liftCallCC_(callCC, lambda k: (seqM)(put(5), k("out")))  #334 (line in Coconut source)
    assert (evalCont(St.runStateT(reset, 0)), evalCont(St.runStateT(keep, 0))) == (  #335 (line in Coconut source)
        ("out", 0), ("out", 5))  #336 (line in Coconut source)
    by_lift = liftCallCC(callCC, lambda k: (seqM)(put(5), k("out")))  #338 (line in Coconut source)
    assert evalCont(St.runStateT(by_lift, 0)) == ("out", 0)  #339 (line in Coconut source)
    # label and label_ make loops
    def _coconut_lambda_builder_1(_coconut_lambda_locals_1, _coconut_lambda_refs_1):  #341 (line in Coconut source)
        if TYPE_CHECKING:  #341 (line in Coconut source)
            n = _coconut.typing.cast(_coconut.typing.Any, None)  #341 (line in Coconut source)
        else:  #341 (line in Coconut source)
            try: n = _coconut_lambda_locals_1['n'] if 'n' in _coconut_lambda_locals_1 else _coconut_lambda_refs_1()[0]()  #341 (line in Coconut source)
            except _coconut.NameError: pass  #341 (line in Coconut source)
        @_coconut_tco  #341 (line in Coconut source)
        @_coconut_match_params('1 _coconut_match_arg_0')  #341 (line in Coconut source)
        def _coconut_lambda_6(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #341 (line in Coconut source)
            if TYPE_CHECKING:  #341 (line in Coconut source)
                _coconut_match_set_name_again = _coconut.unmatched  #341 (line in Coconut source)
                _coconut_match_set_name_i = _coconut.unmatched  #341 (line in Coconut source)
                again = _coconut.unmatched  #342 (line in Coconut source)
                i = _coconut.unmatched  #342 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #342 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #341 (line in Coconut source)
            if not (_coconut_match_args_len == 1):  #341 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((again, i))', _coconut_match_args, _coconut_match_kwargs)  #341 (line in Coconut source)
            _coconut_match_temp_0 = _coconut_match_args[0]  #341 (line in Coconut source)
            if not (((_coconut.isinstance(_coconut_match_temp_0, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_0, _coconut.list) or _coconut.isinstance(_coconut_match_temp_0, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_0, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_0) == 2)):  #341 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((again, i))', _coconut_match_args, _coconut_match_kwargs)  #341 (line in Coconut source)
            _coconut_match_set_name_again = _coconut_match_temp_0[0]  #341 (line in Coconut source)
            _coconut_match_set_name_i = _coconut_match_temp_0[1]  #341 (line in Coconut source)
            if _coconut_match_kwargs:  #341 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((again, i))', _coconut_match_args, _coconut_match_kwargs)  #341 (line in Coconut source)
            again = _coconut_match_set_name_again  #341 (line in Coconut source)
            i = _coconut_match_set_name_i  #341 (line in Coconut source)
            if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_0, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_0, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_0, _coconut.str_like_types)):  #341 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def ((again, i))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #341 (line in Coconut source)
            if i < n:  #342 (line in Coconut source)
                return _coconut_tail_call_of(again)(i + 1)  #342 (line in Coconut source)
            return _coconut_tail_call_of(pure)(i)  #342 (line in Coconut source)

        return _coconut_lambda_6  #341 (line in Coconut source)
    count_to = lambda n: (bind)(label(0), (_coconut_lambda_builder_1(_coconut.locals(), TYPE_CHECKING or  #341 (line in Coconut source)
        (lambda: (lambda: n, )))))  #342 (line in Coconut source)
    assert evalCont(count_to(5000)) == 5000  #344 (line in Coconut source)
    ref = unIO(newIORef(0))  #345 (line in Coconut source)
    loop = (bind)(label_,  #346 (line in Coconut source)
        (lambda again: (bind)(lift((seqM)(modifyIORef(ref, (_coconut_complex_partial(_coconut.operator.add, {1: 1}, 2, ()))), readIORef(ref))),  #347 (line in Coconut source)
            (lambda n: again if n < 5 else pure(n)))))  #348 (line in Coconut source)
    assert unIO(evalContT(loop)) == 5  #351 (line in Coconut source)
    # local in a ContT doesn't leak into the continuation
    scoped = (bind)(local((_coconut_complex_partial(_coconut.operator.add, {1: 1}, 2, ())), ask), (lambda a: fmap(lambda b: (a, b), ask)))  #353 (line in Coconut source)
    assert R.runReader(evalContT(scoped), 1) == (2, 1)  #354 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_callCC_in_transformers)  #323 (line in Coconut source)


def test_errors() -> None:  #357 (line in Coconut source)
    assert (  #358 (line in Coconut source)
        runExcept(onError(throwE("a"), throwE("b"))) == Left("b")  #359 (line in Coconut source)
        and runExcept(onError(throwE("a"), pure(1))) == Left("a"))  #360 (line in Coconut source)
    assert (  #362 (line in Coconut source)
        runExcept(onE(throwE("a"), pure(1))) == Left("a")  #363 (line in Coconut source)
        and runExcept(onE(pure(1), throwE("b"))) == Right(1))  #364 (line in Coconut source)
    assert runExcept(modifyError(len, throwE("abc"))) == Left(3)  #366 (line in Coconut source)
    assert runExcept(mapExcept(lambda e: Right(e.x), throwE("abc"))) == Right("abc")  #367 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_errors)  #357 (line in Coconut source)


def test_unwrapped_transformers() -> None:  #370 (line in Coconut source)
    assert St.evalState((seqM)(St.modify((_coconut_complex_partial(_coconut.operator.add, {1: 1}, 2, ()))), St.get), 1) == 2  #371 (line in Coconut source)
    assert St.execState(St.modifyM(lambda s: Identity(s + 1)), 1) == 2  #372 (line in Coconut source)
    if TYPE_CHECKING:  #373 (line in Coconut source)
        _coconut_lambda_7 = (lambda _coconut_lambda_arg_0: ([((s, a)) for [a, s] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #373 (line in Coconut source)
    else:  #373 (line in Coconut source)
        @_coconut_match_params('1 _coconut_match_arg_0')  #373 (line in Coconut source)
        def _coconut_lambda_7(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #373 (line in Coconut source)
            if TYPE_CHECKING:  #373 (line in Coconut source)
                _coconut_match_set_name_a = _coconut.unmatched  #373 (line in Coconut source)
                _coconut_match_set_name_s = _coconut.unmatched  #373 (line in Coconut source)
                a = _coconut.unmatched  #373 (line in Coconut source)
                s = _coconut.unmatched  #373 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #373 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #373 (line in Coconut source)
            if not (_coconut_match_args_len == 1):  #373 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((a, s))', _coconut_match_args, _coconut_match_kwargs)  #373 (line in Coconut source)
            _coconut_match_temp_1 = _coconut_match_args[0]  #373 (line in Coconut source)
            if not (((_coconut.isinstance(_coconut_match_temp_1, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_1, _coconut.list) or _coconut.isinstance(_coconut_match_temp_1, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_1, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_1) == 2)):  #373 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((a, s))', _coconut_match_args, _coconut_match_kwargs)  #373 (line in Coconut source)
            _coconut_match_set_name_a = _coconut_match_temp_1[0]  #373 (line in Coconut source)
            _coconut_match_set_name_s = _coconut_match_temp_1[1]  #373 (line in Coconut source)
            if _coconut_match_kwargs:  #373 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((a, s))', _coconut_match_args, _coconut_match_kwargs)  #373 (line in Coconut source)
            a = _coconut_match_set_name_a  #373 (line in Coconut source)
            s = _coconut_match_set_name_s  #373 (line in Coconut source)
            if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_1, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_1, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_1, _coconut.str_like_types)):  #373 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def ((a, s))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #373 (line in Coconut source)
            return (s, a)  #373 (line in Coconut source)

    assert St.runState(St.mapState((((lambda _coconut_lambda_arg_0: ([((s, a)) for [a, s] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_7)), St.get), 1) == (1, 1)  #373 (line in Coconut source)
    assert St.strictToLazyStateT(St.get) is St.get  #374 (line in Coconut source)
    assert R.runReader(R.mapReader((_coconut_complex_partial(_coconut.operator.add, {1: 1}, 2, ())), R.ask), 1) == 2  #375 (line in Coconut source)
    assert W.runWriter(W.listens(len, W.tell("abc"))) == (((), 3), "abc")  #376 (line in Coconut source)
    assert (  #377 (line in Coconut source)
        W.runWriter(W.pass_(W.writer(((1, ((lambda _coconut_obj: _coconut_obj.upper()) if TYPE_CHECKING else _coconut.operator.methodcaller("upper"))), "a")))) == (1, "A")  #378 (line in Coconut source)
        and W.runWriter(W.writerT(pure((1, "a")))) == (1, "a"))  #379 (line in Coconut source)
    rws = RWS.withRWS((lambda r, s: (len(r), s + 1)), RWS.rws(lambda r, s: (r, s, "w")))  #381 (line in Coconut source)
    assert RWS.runRWS(rws, "abc", 1) == (3, 2, "w")  #382 (line in Coconut source)
    assert RWS.evalRWS(RWS.listens(len, RWS.tell("ab")), 0, 0) == (((), 2), "ab")  #383 (line in Coconut source)
    assert RWS.execRWS(RWS.pass_(RWS.writer((((), ((lambda _coconut_obj: _coconut_obj.upper()) if TYPE_CHECKING else _coconut.operator.methodcaller("upper"))), "a"))), 0, 0) == (0, "A")  #384 (line in Coconut source)
    assert unIO(runIdentityT(C.catch(IdentityT(C.throwM(boom)), lambda e: pure(1)))) == 1  #385 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_unwrapped_transformers)  #370 (line in Coconut source)


def test_select_class() -> None:  #388 (line in Coconut source)
    best = select(lambda score: max([1, 2, 3], key=score))  #389 (line in Coconut source)
    picked = runSelectT(  #390 (line in Coconut source)
        St.evalStateT((bind)(best, (lambda x: (bind)(get, (lambda s: pure(x * s))))), -1), lambda x: pure(x))  #391 (line in Coconut source)
    assert picked == pure(-1)  #393 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_select_class)  #388 (line in Coconut source)


def test_what_is_raised_before_an_action_is_caught() -> None:  #396 (line in Coconut source)
    """Exceptions of plain code count, even where there's no action of the inner monad yet."""  #397 (line in Coconut source)

    def raises(_: T.Any) -> T.Any:  #399 (line in Coconut source)
        raise ValueError("early")  #400 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(raises, None, lambda: {"T": lambda: T})  #399 (line in Coconut source)


    @_coconut_tco  #402 (line in Coconut source)
    def says(exc: ValueError) -> T.Any:  #402 (line in Coconut source)
        return _coconut_tail_call_of(pure)(str(exc))  #402 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(says, None, lambda: {"ValueError": lambda: ValueError, "T": lambda: T})  #402 (line in Coconut source)


    reader = R.ReaderT(lambda _: IO.__pure__(1)).__bind__(raises)  #404 (line in Coconut source)
    asked = R.ReaderT(raises)  #405 (line in Coconut source)
    state = St.StateT(lambda s: IO.__pure__((1, s))).__bind__(raises)  #406 (line in Coconut source)
    assert unIO(R.runReaderT(C.catch(reader, says), 0)) == "early"  #407 (line in Coconut source)
    assert unIO(R.runReaderT(C.catch(asked, says), 0)) == "early"  #408 (line in Coconut source)
    assert unIO(St.evalStateT(C.catch(state, says), 0)) == "early"  #409 (line in Coconut source)
    assert (  #410 (line in Coconut source)
        unIO(  #411 (line in Coconut source)
            St.evalStateT(  #412 (line in Coconut source)
                R.runReaderT(C.catch(R.ReaderT(lambda _: St.StateT(raises)), says), 0), 0))  #413 (line in Coconut source)
        == "early")  #416 (line in Coconut source)
    assert (isinstance)(unIO(R.runReaderT(C.try_(asked), 0)), Left)  #418 (line in Coconut source)
    def _coconut_lambda_builder_2():  #419 (line in Coconut source)
        @_coconut_tco  #419 (line in Coconut source)
        def _coconut_lambda_8(exc: KeyError):  #420 (line in Coconut source)
            return _coconut_tail_call_of(pure)("other")  #420 (line in Coconut source)
        if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_lambda_8, None,  #419 (line in Coconut source)
            lambda: {"KeyError": lambda: KeyError})  #420 (line in Coconut source)




        return _coconut_lambda_8  #419 (line in Coconut source)
    assert (_coconut.isinstance)(raised(lambda: unIO(R.runReaderT(C.catch(  #419 (line in Coconut source)
        R.ReaderT(raises), _coconut_lambda_builder_2()), 0))),  #420 (line in Coconut source)
        ValueError)  #421 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_what_is_raised_before_an_action_is_caught)  #396 (line in Coconut source)
