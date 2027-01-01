#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xaf544f08

# Compiled with Coconut version 3.4.0-post_dev142
# This file was compiled from ../../prelude-source/tests/test_monad_random.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Tests of Control.Monad.Random (the MonadRandom package).
"""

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
from __coconut__ import *  # pyright: ignore[reportAssignmentType, reportWildcardImportFromLibrary]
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



if TYPE_CHECKING:  #5 (line in Coconut source)
    import typing as T  #5 (line in Coconut source)
else:  #5 (line in Coconut source)
    try:  #5 (line in Coconut source)
        T = _coconut.typing  #5 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #5 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #5 (line in Coconut source)
from collections import Counter  #6 (line in Coconut source)

from prelude.base.classes import asTypeOf  #8 (line in Coconut source)
from prelude.base.classes import pure  #8 (line in Coconut source)
from prelude.base.do_notation import do  #9 (line in Coconut source)
from prelude.base.io import IO  #10 (line in Coconut source)
from prelude.base.io import unIO  #10 (line in Coconut source)
from prelude.base.types import Just  #11 (line in Coconut source)
from prelude.base.types import nothing  #11 (line in Coconut source)
from prelude.Control.Exception import ErrorCall  #12 (line in Coconut source)
from prelude.Control.Monad import replicateM  #13 (line in Coconut source)
_coconut_star_import_0 = _coconut_star_import(_coconut.globals(), "prelude.Control.Monad.Random")  # NOQA (all of it is tested)  #14 (line in Coconut source)
from prelude.Control.Monad.Random import *  # NOQA (all of it is tested)  #14 (line in Coconut source)
_coconut_star_import_0.finish()  # NOQA (all of it is tested)  #14 (line in Coconut source)
from prelude.Control.Monad.State import StateT  #15 (line in Coconut source)
from prelude.Control.Monad.State import evalStateT  #15 (line in Coconut source)
from prelude.Control.Monad.State import get  #15 (line in Coconut source)
from prelude.Control.Monad.State import modify  #15 (line in Coconut source)
from prelude.Control.Monad.State import runStateT  #15 (line in Coconut source)
from prelude.Control.Monad.Trans.Random import RandGen  #16 (line in Coconut source)
from prelude.Control.Monad.Trans.Random import withRandGen  #16 (line in Coconut source)
from prelude.Control.Monad.Trans.Random import withRandGen_  #16 (line in Coconut source)
from prelude.Data.Functor.Identity import Identity  #17 (line in Coconut source)
from prelude.System.Random import randomR  #18 (line in Coconut source)
from prelude.System.Random import uniformShuffleList  #18 (line in Coconut source)
from prelude.System.Random.Stateful import uniformRM  #19 (line in Coconut source)
from prelude.tests.helpers import raised  #20 (line in Coconut source)


@do  #23 (line in Coconut source)
@_coconut_lazy_annotated  #24 (line in Coconut source)
async def roll(dice: int) -> Rand[StdGen, T.List[int]]:  #24 (line in Coconut source)
    rolls = await replicateM(dice, getRandomR((1, 6)))  #25 (line in Coconut source)
    return pure(list(rolls))  #26 (line in Coconut source)



def test_rand():  #29 (line in Coconut source)
    g = mkStdGen(7)  #30 (line in Coconut source)
    first, after = runRand(roll(2), g)  #31 (line in Coconut source)
    assert (first[0], first[1]) == (  #32 (line in Coconut source)
        randomR((1, 6), g)[0],  #33 (line in Coconut source)
        randomR((1, 6), randomR((1, 6), g)[1])[0])  #34 (line in Coconut source)
    assert evalRand(roll(2), g) == first  #36 (line in Coconut source)
    assert execRand(roll(2), g) == after  #37 (line in Coconut source)
    assert (set)(evalRand(roll(100), g)) == {1, 2, 3, 4, 5, 6}  #38 (line in Coconut source)
    assert runRand(pure(3), g) == (3, g)  #39 (line in Coconut source)



def test_kinds_of_randomness():  #42 (line in Coconut source)
    @do  #43 (line in Coconut source)
    @_coconut_lazy_annotated_in(None, lambda: {"Rand": lambda: not TYPE_CHECKING and Rand, "StdGen": lambda: not TYPE_CHECKING and StdGen, "T": lambda: not TYPE_CHECKING and T})  #44 (line in Coconut source)
    async def everything() -> Rand[StdGen, T.Any]:  #44 (line in Coconut source)
        flag = await getRandom(bool)  #45 (line in Coconut source)
        some = await getRandomRs((1, 6))  #46 (line in Coconut source)
        more = await getRandoms(bool)  #47 (line in Coconut source)
        own = await getSplit  #48 (line in Coconut source)
        shuffled = await getRandomWith(_coconut_partial(uniformShuffleList, [1, 2, 3]))  #49 (line in Coconut source)
        return pure((flag, list(_coconut_iter_getitem(some, _coconut.slice(None, 3))), list(_coconut_iter_getitem(more, _coconut.slice(None, 3))), own, sorted(shuffled)))  #50 (line in Coconut source)


    flag, some, more, own, shuffled = evalRand(everything(), mkStdGen(1))  #52 (line in Coconut source)
    assert (  #53 (line in Coconut source)
        (isinstance)(flag, bool)  #54 (line in Coconut source)
        and len(some) == len(more) == 3  #55 (line in Coconut source)
        and (isinstance)(own, StdGen))  #56 (line in Coconut source)
    assert shuffled == [1, 2, 3]  #58 (line in Coconut source)



def test_choosing():  #61 (line in Coconut source)
    @do  #62 (line in Coconut source)
    @_coconut_lazy_annotated_in(None, lambda: {"Rand": lambda: not TYPE_CHECKING and Rand, "StdGen": lambda: not TYPE_CHECKING and StdGen, "T": lambda: not TYPE_CHECKING and T})  #63 (line in Coconut source)
    async def weather() -> Rand[StdGen, T.Any]:  #63 (line in Coconut source)
        days = await replicateM(4000, fromList([("rain", 1), ("sun", 3), ("frogs", 0)]))  #64 (line in Coconut source)
        return pure(Counter(days))  #65 (line in Coconut source)


    counts = evalRand(weather(), mkStdGen(5))  #67 (line in Coconut source)
    assert set(counts) == {"rain", "sun"} and 850 < counts["rain"] < 1150  #68 (line in Coconut source)
    g = mkStdGen(3)  #69 (line in Coconut source)
    assert evalRand(uniform("a"), g) == "a"  #70 (line in Coconut source)
    assert evalRand(uniformMay([]), g) == nothing  #71 (line in Coconut source)
    assert evalRand(uniformMay({1}), g) == Just(1)  #72 (line in Coconut source)
    assert evalRand(weighted([("a", 0), ("b", 0.5)]), g) == "b"  #73 (line in Coconut source)
    assert evalRand(weightedMay([("a", 0),]), g) == nothing  #74 (line in Coconut source)
    assert evalRand(fromListMay([]), g) == nothing  #75 (line in Coconut source)
    assert (isinstance)(raised(lambda: evalRand(uniform([]), g)), ErrorCall)  #76 (line in Coconut source)



def test_transformers():  #79 (line in Coconut source)
    @do  #80 (line in Coconut source)
    @_coconut_lazy_annotated_in(None, lambda: {"StateT": lambda: not TYPE_CHECKING and StateT, "int": lambda: not TYPE_CHECKING and int, "T": lambda: not TYPE_CHECKING and T})  #81 (line in Coconut source)
    async def counting() -> StateT[int, T.Any, T.Any]:  #81 (line in Coconut source)
        n = await getRandomR((1, 6))  #82 (line in Coconut source)
        await modify(_coconut_partial((_coconut.operator.add), n))  #83 (line in Coconut source)
        total = await get  #84 (line in Coconut source)
        return pure((n, total))  #85 (line in Coconut source)


    n, total = evalRand(evalStateT(counting(), 10), mkStdGen(2))  #87 (line in Coconut source)
    assert total == n + 10  #88 (line in Coconut source)
    in_io = unIO(evalStateT(counting(), 10))  #89 (line in Coconut source)
    assert in_io[1] == in_io[0] + 10  #90 (line in Coconut source)

    @do  #92 (line in Coconut source)
    @_coconut_lazy_annotated_in(None, lambda: {"RandT": lambda: not TYPE_CHECKING and RandT, "StdGen": lambda: not TYPE_CHECKING and StdGen, "StateT": lambda: not TYPE_CHECKING and StateT, "int": lambda: not TYPE_CHECKING and int, "IO": lambda: not TYPE_CHECKING and IO, "T": lambda: not TYPE_CHECKING and T})  #93 (line in Coconut source)
    async def inside() -> RandT[StdGen, StateT[int, IO, T.Any], int]:  #93 (line in Coconut source)
        n = await getRandomR((1, 6))  #94 (line in Coconut source)
        await modify(_coconut_partial((_coconut.operator.add), n))  #95 (line in Coconut source)
        return pure(n)  #96 (line in Coconut source)


    (m, after), state = unIO(runStateT(runRandT(inside(), mkStdGen(2)), 1))  #98 (line in Coconut source)
    assert state == m + 1 and after != mkStdGen(2)  #99 (line in Coconut source)
    assert (len)(unIO(evalRandTIO(roll(3)))) == 3  #100 (line in Coconut source)
    assert (len)(unIO(evalRandIO(roll(3)))) == 3  #101 (line in Coconut source)
    assert unIO(getRandomR((2, 2))) == 2  #102 (line in Coconut source)



def test_interleave():  #105 (line in Coconut source)
    @_coconut_tco  #106 (line in Coconut source)
    def after(dice: int) -> T.Any:  #106 (line in Coconut source)
        @do  #107 (line in Coconut source)
        @_coconut_lazy_annotated_in(None, lambda: {"Rand": lambda: not TYPE_CHECKING and Rand, "StdGen": lambda: not TYPE_CHECKING and StdGen, "float": lambda: not TYPE_CHECKING and float})  #108 (line in Coconut source)
        async def program() -> Rand[StdGen, float]:  #108 (line in Coconut source)
            await interleave(roll(dice))  #109 (line in Coconut source)
            return getRandom(float)  #110 (line in Coconut source)


        return _coconut_tail_call_of(evalRand)(program(), mkStdGen(9))  #112 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(after, None, lambda: {"int": lambda: int, "T": lambda: T})  #106 (line in Coconut source)


    assert after(1) == after(50)  #114 (line in Coconut source)
    assert evalRand(evalStateT(interleave(getRandomR((3, 3))), 0), mkStdGen(9)) == 3  #115 (line in Coconut source)



def test_generators():  #118 (line in Coconut source)
    g = mkStdGen(4)  #119 (line in Coconut source)
    assert (asTypeOf)(withRandGen(g, _coconut_partial(uniformRM, (1, 6))), Identity(None)) == Identity(  #120 (line in Coconut source)
        randomR((1, 6), g))  #121 (line in Coconut source)
    assert (asTypeOf)(withRandGen_(g, _coconut_partial(uniformRM, (1, 6))), Identity(None)) == Identity(  #123 (line in Coconut source)
        randomR((1, 6), g)[0])  #124 (line in Coconut source)
    assert evalRand(liftRandT(lambda g: pure((g, g))), g) == g  #126 (line in Coconut source)
    assert evalRand(liftRand(lambda g: (1, g)), g) == 1  #127 (line in Coconut source)
    assert evalRand(withRand(const(mkStdGen(1)), roll(3)), g) == evalRand(  #128 (line in Coconut source)
        roll(3), mkStdGen(1))  #129 (line in Coconut source)
    assert evalRand(withRandT(const(mkStdGen(1)), roll(3)), g) == evalRand(  #131 (line in Coconut source)
        roll(3), mkStdGen(1))  #132 (line in Coconut source)
    if TYPE_CHECKING:  #134 (line in Coconut source)
        _coconut_lambda_0 = (lambda _coconut_lambda_arg_0: ([((len(x), g)) for [x, g] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #134 (line in Coconut source)
    else:  #134 (line in Coconut source)
        @_coconut_match_params('1 _coconut_match_arg_0')  #134 (line in Coconut source)
        def _coconut_lambda_0(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #134 (line in Coconut source)
            if TYPE_CHECKING:  #134 (line in Coconut source)
                _coconut_match_set_name_x = _coconut.unmatched  #134 (line in Coconut source)
                _coconut_match_set_name_g = _coconut.unmatched  #134 (line in Coconut source)
                x = _coconut.unmatched  #134 (line in Coconut source)
                g = _coconut.unmatched  #134 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #134 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #134 (line in Coconut source)
            if not (_coconut_match_args_len == 1):  #134 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((x, g))', _coconut_match_args, _coconut_match_kwargs)  #134 (line in Coconut source)
            _coconut_match_temp_0 = _coconut_match_args[0]  #134 (line in Coconut source)
            if not (((_coconut.isinstance(_coconut_match_temp_0, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_0, _coconut.list) or _coconut.isinstance(_coconut_match_temp_0, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_0, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_0) == 2)):  #134 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((x, g))', _coconut_match_args, _coconut_match_kwargs)  #134 (line in Coconut source)
            _coconut_match_set_name_x = _coconut_match_temp_0[0]  #134 (line in Coconut source)
            _coconut_match_set_name_g = _coconut_match_temp_0[1]  #134 (line in Coconut source)
            if _coconut_match_kwargs:  #134 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((x, g))', _coconut_match_args, _coconut_match_kwargs)  #134 (line in Coconut source)
            x = _coconut_match_set_name_x  #134 (line in Coconut source)
            g = _coconut_match_set_name_g  #134 (line in Coconut source)
            if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_0, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_0, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_0, _coconut.str_like_types)):  #134 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def ((x, g))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #134 (line in Coconut source)
            return (len(x), g)  #134 (line in Coconut source)

    assert evalRand(mapRand((((lambda _coconut_lambda_arg_0: ([((len(x), g)) for [x, g] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_0)), roll(3)), g) == 3  #134 (line in Coconut source)
    assert (asTypeOf)(evalRandT(mapRandT(ident, roll(0)), g), Identity(None)) == Identity([])  #135 (line in Coconut source)
    assert (asTypeOf)(execRandT(roll(0), g), Identity(None)) == Identity(g)  #138 (line in Coconut source)
    assert unIO(newStdGen) != unIO(newStdGen)  #139 (line in Coconut source)
    assert RandGen() == RandGen()  #140 (line in Coconut source)
