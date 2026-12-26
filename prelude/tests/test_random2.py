#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x1ec29149

# Compiled with Coconut version 3.4.0-post_dev75
# This file was compiled from ../../prelude-source/tests/test_random2.coco by the Coconut compiler; edit that file rather than this one.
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

if TYPE_CHECKING:  #1 (line in Coconut source)
    import typing as T  #1 (line in Coconut source)
else:  #1 (line in Coconut source)
    try:  #1 (line in Coconut source)
        T = _coconut.typing  #1 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #1 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #1 (line in Coconut source)

from prelude import IO  #3 (line in Coconut source)
from prelude import Just  #3 (line in Coconut source)
from prelude import Left  #3 (line in Coconut source)
from prelude import nothing  #3 (line in Coconut source)
from prelude import asTypeOf  #3 (line in Coconut source)
from prelude import bind  #3 (line in Coconut source)
from prelude import pure  #3 (line in Coconut source)
from prelude import unIO  #3 (line in Coconut source)
from prelude import do  #3 (line in Coconut source)
from prelude.Control.Monad.STM import atomically  #4 (line in Coconut source)
from prelude.Control.Monad.IO.Class import liftIO  #5 (line in Coconut source)
_coconut_star_import_0 = _coconut_star_import(_coconut.globals(), "prelude.System.Random")  #6 (line in Coconut source)
from prelude.System.Random import *  #6 (line in Coconut source)
_coconut_star_import_0.finish()  #6 (line in Coconut source)
_coconut_star_import_1 = _coconut_star_import(_coconut.globals(), "prelude.System.Random.Stateful")  #7 (line in Coconut source)
from prelude.System.Random.Stateful import *  #7 (line in Coconut source)
_coconut_star_import_1.finish()  #7 (line in Coconut source)

g = mkStdGen(42)  #9 (line in Coconut source)


def test_lists_and_bytes():  #12 (line in Coconut source)
    xs, g2 = uniformListR(100, (1, 6), g)  #13 (line in Coconut source)
    assert (  #14 (line in Coconut source)
        xs == list(_coconut_iter_getitem(randomRs((1, 6), g), _coconut.slice(None, 100)))  #15 (line in Coconut source)
        and set(xs) == {1, 2, 3, 4, 5, 6}  #16 (line in Coconut source)
        and g2 != g)  #17 (line in Coconut source)
    assert uniformList(0, int, g) == ([], g) and uniformList(2, bool, g)[0] == list(  #19 (line in Coconut source)
        _coconut_iter_getitem(randoms(bool, g), _coconut.slice(None, 2)))  #20 (line in Coconut source)
    shuffled, _ = uniformShuffleList(range(50), g)  #22 (line in Coconut source)
    assert sorted(shuffled) == list(range(50)) and shuffled != list(range(50))  #23 (line in Coconut source)
    firsts = [uniformShuffleList("abc", mkStdGen(n))[0][0] for n in range(600)]  #24 (line in Coconut source)
    assert all((150 < firsts.count(c) < 250 for c in "abc"))  #25 (line in Coconut source)
    raw, _ = uniformByteString(13, g)  #26 (line in Coconut source)
    assert (  #27 (line in Coconut source)
        len(raw) == 13  #28 (line in Coconut source)
        and raw[:8] == genWord64(g)[0].to_bytes(8, "little")  #29 (line in Coconut source)
        and genWord8(g)[0] == raw[0])  #30 (line in Coconut source)
    assert (  #32 (line in Coconut source)
        isInRange((3, 1), 2)  #33 (line in Coconut source)
        and not isInRange(((0, 0), (1, 1)), (0, 2))  #34 (line in Coconut source)
        and genWord16(g)[0] < 65536)  #35 (line in Coconut source)



def test_seeds(tmp_path):  #39 (line in Coconut source)
    seed = toSeed(g)  #40 (line in Coconut source)
    assert (  #41 (line in Coconut source)
        fromSeed(seed) == g == fromSeed64(toSeed64(g))  #42 (line in Coconut source)
        and seedSize() == len(unSeed(seed)) == 16)  #43 (line in Coconut source)
    assert ((asTypeOf)(mkSeed(unSeed(seed)), nothing)) == Just(seed)  #45 (line in Coconut source)
    assert (asTypeOf)(mkSeed(b"123"), Left("")) == Left(  #46 (line in Coconut source)
        "Unexpected number of bytes: 3. Exactly 16 bytes is required by the StdGen")  #47 (line in Coconut source)
    x, seed2 = withSeed(seed, _coconut_partial(random, int))  #49 (line in Coconut source)
    assert (x, fromSeed(seed2)) == random(int, g)  #50 (line in Coconut source)
    path = tmp_path / "seed"  #51 (line in Coconut source)
    path.write_bytes(unSeed(seed))  #52 (line in Coconut source)
    roll = withSeedFile(str(path), lambda s: IO(lambda: withSeed(s, _coconut_partial(random, int))))  #53 (line in Coconut source)
    first, second = (unIO)(roll), (unIO)(roll)  #54 (line in Coconut source)
    assert [first, second] == uniformList(2, int, g)[0]  #55 (line in Coconut source)



@do  #58 (line in Coconut source)
async def roll(gen) -> T.Any:  #59 (line in Coconut source)
    dice = await uniformListRM(2, (1, 6), gen)  #60 (line in Coconut source)
    coin = await uniformM(bool, gen)  #61 (line in Coconut source)
    word = await uniformWord64R(9, gen)  #62 (line in Coconut source)
    x = await uniformDoublePositive01M(gen)  #63 (line in Coconut source)
    return pure((dice, coin, word, x))  #64 (line in Coconut source)



if not TYPE_CHECKING: _coconut_lazy_annotate_def(roll)  #58 (line in Coconut source)


def test_stateful():  #67 (line in Coconut source)
    expected, final = runStateGen(g, roll)  #68 (line in Coconut source)
    assert expected[0] == uniformListR(2, (1, 6), g)[0] and 0 < expected[-1] <= 1  #69 (line in Coconut source)
    assert runSTGen(g, roll) == (expected, final) and runStateGen_(g, roll) == expected  #70 (line in Coconut source)
    assert (  #71 (line in Coconut source)
        [(unIO)(((bind)(newGen(g), roll))) for newGen in (newIOGenM, newAtomicGenM)]  #72 (line in Coconut source)
        == [expected,] * 2)  #73 (line in Coconut source)
    assert (unIO)(atomically((bind)(newTGenM(g), roll))) == expected  #75 (line in Coconut source)
    io_gen = (unIO)(newIOGenM(mkStdGen(0)))  #76 (line in Coconut source)
    assert (unIO)(withMutableGen(io_gen, g, roll)) == (expected, final)  #77 (line in Coconut source)
    assert (unIO)(withSeedMutableGen(io_gen, toSeed(g), roll)) == (  #78 (line in Coconut source)
        expected, toSeed(final))  #79 (line in Coconut source)
    assert (unIO)(freezeGen(io_gen)) == mkStdGen(0)  #81 (line in Coconut source)
    (unIO)(overwriteGen(io_gen, g))  #82 (line in Coconut source)
    assert ((unIO)(splitGenM(io_gen)), (unIO)(freezeGen(io_gen))) == split(g)[::-1]  #83 (line in Coconut source)
    assert sorted((unIO)(uniformShuffleListM("abc", globalStdGen))) == ["a", "b", "c"]  #84 (line in Coconut source)

    @do  #86 (line in Coconut source)
    async def in_io(gen) -> T.Any:  #87 (line in Coconut source)
        n = await uniformRM((1, 6), gen)  #88 (line in Coconut source)
        await liftIO(IO(lambda: n))  #89 (line in Coconut source)
        return pure(n)  #90 (line in Coconut source)


    if not TYPE_CHECKING: _coconut_lazy_annotate_def(in_io, None, lambda: {"T": lambda: T})  #86 (line in Coconut source)


    assert (unIO)(runStateGenT_(g, in_io)) == randomR((1, 6), g)[0]  #92 (line in Coconut source)
