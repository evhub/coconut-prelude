#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x728d9d4

# Compiled with Coconut version 3.4.0-post_dev75
# This file was compiled from ../../prelude-source/tests/test_mwc.coco by the Coconut compiler; edit that file rather than this one.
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

import math  #1 (line in Coconut source)

import pytest  #3 (line in Coconut source)

from prelude import bind  #5 (line in Coconut source)
from prelude import unIO  #5 (line in Coconut source)
from prelude.Control.Monad import replicateM  #6 (line in Coconut source)
from prelude.Data.Vector.Mutable import freeze  #7 (line in Coconut source)
from prelude.Data.Vector.Mutable import thaw  #7 (line in Coconut source)
from prelude.Data.Word import Word8  #8 (line in Coconut source)
from prelude.Data.Word import Word32  #8 (line in Coconut source)
from prelude.Data.Int import Int8  #9 (line in Coconut source)
from prelude.System.Random import mkStdGen  #10 (line in Coconut source)
from prelude.System.Random.MWC import create  #11 (line in Coconut source)
from prelude.System.Random.MWC import createSystemRandom  #11 (line in Coconut source)
from prelude.System.Random.MWC import fromSeed  #11 (line in Coconut source)
from prelude.System.Random.MWC import initialize  #11 (line in Coconut source)
from prelude.System.Random.MWC import restore  #11 (line in Coconut source)
from prelude.System.Random.MWC import save  #11 (line in Coconut source)
from prelude.System.Random.MWC import toSeed  #11 (line in Coconut source)
from prelude.System.Random.MWC import uniform  #11 (line in Coconut source)
from prelude.System.Random.MWC import uniformR  #11 (line in Coconut source)
from prelude.System.Random.MWC import uniformVector  #11 (line in Coconut source)
from prelude.System.Random.MWC import withSystemRandomST  #11 (line in Coconut source)
from prelude.System.Random.MWC.CondensedTable import genFromTable  #23 (line in Coconut source)
from prelude.System.Random.MWC.CondensedTable import tableBinomial  #23 (line in Coconut source)
from prelude.System.Random.MWC.CondensedTable import tableFromIntWeights  #23 (line in Coconut source)
from prelude.System.Random.MWC.CondensedTable import tableFromProbabilities  #23 (line in Coconut source)
from prelude.System.Random.MWC.CondensedTable import tableFromWeights  #23 (line in Coconut source)
from prelude.System.Random.MWC.CondensedTable import tablePoisson  #23 (line in Coconut source)
from prelude.System.Random.MWC.Distributions import bernoulli  #31 (line in Coconut source)
from prelude.System.Random.MWC.Distributions import beta  #31 (line in Coconut source)
from prelude.System.Random.MWC.Distributions import binomial  #31 (line in Coconut source)
from prelude.System.Random.MWC.Distributions import categorical  #31 (line in Coconut source)
from prelude.System.Random.MWC.Distributions import chiSquare  #31 (line in Coconut source)
from prelude.System.Random.MWC.Distributions import dirichlet  #31 (line in Coconut source)
from prelude.System.Random.MWC.Distributions import exponential  #31 (line in Coconut source)
from prelude.System.Random.MWC.Distributions import gamma  #31 (line in Coconut source)
from prelude.System.Random.MWC.Distributions import geometric0  #31 (line in Coconut source)
from prelude.System.Random.MWC.Distributions import geometric1  #31 (line in Coconut source)
from prelude.System.Random.MWC.Distributions import logCategorical  #31 (line in Coconut source)
from prelude.System.Random.MWC.Distributions import normal  #31 (line in Coconut source)
from prelude.System.Random.MWC.Distributions import poisson  #31 (line in Coconut source)
from prelude.System.Random.MWC.Distributions import standard  #31 (line in Coconut source)
from prelude.System.Random.MWC.Distributions import truncatedExp  #31 (line in Coconut source)
from prelude.System.Random.MWC.Distributions import uniformPermutation  #31 (line in Coconut source)
from prelude.System.Random.MWC.Distributions import uniformShuffle  #31 (line in Coconut source)
from prelude.System.Random.MWC.Distributions import uniformShuffleM  #31 (line in Coconut source)
from prelude.System.Random.Stateful import runStateGen_  #50 (line in Coconut source)
from prelude.System.Random.Stateful import uniformRM  #50 (line in Coconut source)
from prelude.tests.helpers import raised  #51 (line in Coconut source)


def test_same_numbers_as_haskell():  #54 (line in Coconut source)
    gen = unIO(create)  #55 (line in Coconut source)
    words = [unIO(uniform(Word32, gen)) for _ in range(513)]  #56 (line in Coconut source)
    # (from mwc-random's own tests)
    assert words[:6] == [  #58 (line in Coconut source)
        2254043345, 562229898, 1034503294, 2470032534, 2831944869, 3042560015]  #59 (line in Coconut source)
    assert words[-6:] == [  #61 (line in Coconut source)
        33517291, 2660126073, 689133464, 2248134097, 3874737781, 3358012678]  #62 (line in Coconut source)



if TYPE_CHECKING:  #66 (line in Coconut source)
    Mixed = _coconut.TypeAliasType("Mixed", '(_coconut.typing.Tuple[bool, float, Word8])')  # type: _coconut.typing.TypeAlias  #66 (line in Coconut source)
else:  #66 (line in Coconut source)
    Mixed = _coconut_type_alias('Mixed', '(_coconut.typing.Tuple[bool, float, Word8])', _coconut.globals())  #66 (line in Coconut source)



def test_uniform():  #69 (line in Coconut source)
    gen = unIO(create)  #70 (line in Coconut source)
    b, x, w = unIO(uniform(Mixed, gen))  #71 (line in Coconut source)
    assert (isinstance)(b, bool) and 0 < x <= 1 and (isinstance)(w, Word8)  #72 (line in Coconut source)
    assert -(2**63) <= unIO(uniform(int, gen)) < 2**63  #73 (line in Coconut source)
    with pytest.raises(Exception, match="no Variate instance for str"):  #74 (line in Coconut source)
        unIO(uniform(str, gen))  #75 (line in Coconut source)



def test_uniform_ranges():  #78 (line in Coconut source)
    gen = unIO(create)  #79 (line in Coconut source)
    draw = lambda bounds, n: [unIO(uniformR(bounds, gen)) for _ in range(n)]  #80 (line in Coconut source)
    assert set(draw((1, 6), 500)) == set(range(1, 7))  #81 (line in Coconut source)
    assert set(draw((3, 1), 100)) == {1, 2, 3}  #82 (line in Coconut source)
    assert set(draw((Int8(-128), Int8(127)), 5000)) == set(range(-128, 128))  #83 (line in Coconut source)
    assert set(draw((False, True), 50)) == {False, True}  #84 (line in Coconut source)
    assert draw((True, True), 3) == [True,] * 3  #85 (line in Coconut source)
    assert all((2 < x <= 5 for x in draw((2.0, 5.0), 500)))  #86 (line in Coconut source)
    assert all((1 <= n <= 2 and 0 < x <= 0.5 for n, x in draw(((1, 0.0), (2, 0.5)), 100)))  #87 (line in Coconut source)
    assert -(2**63) <= draw((-(2**63), 2**63 - 1), 1)[0] < 2**63  #88 (line in Coconut source)



def test_seeds():  #91 (line in Coconut source)
    gen = unIO(initialize([1, 2, 3]))  #92 (line in Coconut source)
    unIO(uniformVector(gen, 300))  #93 (line in Coconut source)
    seed = unIO(save(gen))  #94 (line in Coconut source)
    after = unIO(uniformVector(gen, 10))  #95 (line in Coconut source)
    assert unIO((bind)(restore(seed), _coconut_complex_partial(uniformVector, {1: 10}, 2, ()))) == after  #96 (line in Coconut source)
    assert unIO((bind)(initialize(fromSeed(seed)), _coconut_complex_partial(uniformVector, {1: 10}, 2, ()))) == after  #97 (line in Coconut source)
    assert toSeed(fromSeed(seed)) == seed  #98 (line in Coconut source)
    assert unIO((bind)(initialize([1, 2, 4]), save)) != unIO(  #99 (line in Coconut source)
        (bind)(initialize([1, 2, 3]), save))  #100 (line in Coconut source)
    assert unIO((bind)(initialize([]), save)) == unIO((bind)(create, save))  #102 (line in Coconut source)



def test_system_random():  #105 (line in Coconut source)
    assert unIO((bind)(createSystemRandom, save)) != unIO((bind)(createSystemRandom, save))  #106 (line in Coconut source)
    assert unIO(withSystemRandomST(_coconut_partial(uniformR, (1, 1)))) == 1  #107 (line in Coconut source)



def test_stateful_functions():  #110 (line in Coconut source)
    # those of System.Random.Stateful work with a Gen
    gen = unIO(create)  #112 (line in Coconut source)
    assert (set)(unIO(replicateM(20, uniformRM((1, 3), gen)))) == {1, 2, 3}  #113 (line in Coconut source)


# Each distribution's mean and variance:

samplers = [  #117 (line in Coconut source)
    ("standard", standard, 0, 1),  #118 (line in Coconut source)
    ("normal", _coconut_partial(normal, 3, 2), 3, 4),  #119 (line in Coconut source)
    ("exponential", _coconut_partial(exponential, 2), 0.5, 0.25),  #120 (line in Coconut source)
    ("truncatedExp", _coconut_partial(truncatedExp, 1e-9, (1, 3)), 2, 1 / 3),  #121 (line in Coconut source)
    ("gamma", _coconut_partial(gamma, 2.5, 2), 5, 10),  #122 (line in Coconut source)
    ("small gamma", _coconut_partial(gamma, 0.4, 1), 0.4, 0.4),  #123 (line in Coconut source)
    ("chiSquare", _coconut_partial(chiSquare, 3), 3, 6),  #124 (line in Coconut source)
    ("beta", _coconut_partial(beta, 2, 3), 0.4, 0.04),  #125 (line in Coconut source)
    ("geometric0", _coconut_partial(geometric0, 0.3), 7 / 3, 0.7 / 0.09),  #126 (line in Coconut source)
    ("geometric1", _coconut_partial(geometric1, 0.3), 1 / 0.3, 0.7 / 0.09),  #127 (line in Coconut source)
    ("binomial", _coconut_partial(binomial, 10, 0.3), 3, 2.1),  #128 (line in Coconut source)
    ("likely binomial", _coconut_partial(binomial, 10, 0.8), 8, 1.6),  #129 (line in Coconut source)
    ("large binomial", _coconut_partial(binomial, 200, 0.4), 80, 48),  #130 (line in Coconut source)
    ("poisson", _coconut_partial(poisson, 4), 4, 4),  #131 (line in Coconut source)
    ("large poisson", _coconut_partial(poisson, 50), 50, 50),  #132 (line in Coconut source)
    ("bernoulli", _coconut_partial(bernoulli, 0.2), 0.2, 0.16),  #133 (line in Coconut source)
    ("categorical", _coconut_partial(categorical, [1, 2, 1]), 1, 0.5),  #134 (line in Coconut source)
    ("logCategorical", _coconut_partial(logCategorical, [-900, -900]), 0.5, 0.25),  #135 (line in Coconut source)
    ("tablePoisson", _coconut_partial(genFromTable, tablePoisson(4.5)), 4.5, 4.5),  #136 (line in Coconut source)
    ("tableBinomial", _coconut_partial(genFromTable, tableBinomial(10, 0.3)), 3, 2.1), (  #137 (line in Coconut source)
        "tableFromWeights",  #139 (line in Coconut source)
        _coconut_partial(genFromTable, tableFromWeights([(0, 3), (4, 1), (9, 0)])),  #140 (line in Coconut source)
        1,  #141 (line in Coconut source)
        3)]  #142 (line in Coconut source)


@pytest.mark.parametrize(  #147 (line in Coconut source)
    ("sampler", "mean", "variance"),  #148 (line in Coconut source)
    [t[1:] for t in samplers],  #149 (line in Coconut source)
    ids=[t[0] for t in samplers])  #150 (line in Coconut source)
def test_distributions(sampler, mean, variance):  #152 (line in Coconut source)
    n = 4000  #153 (line in Coconut source)
    gen = unIO(create)  #154 (line in Coconut source)
    xs = [float(unIO(sampler(gen))) for _ in range(n)]  #155 (line in Coconut source)
    middle = sum(xs) / n  #156 (line in Coconut source)
    # (five standard errors, from a generator that always starts the same)
    assert middle == pytest.approx(mean, abs=5 * math.sqrt(variance / n))  #158 (line in Coconut source)
    assert sum(((x - middle)**2 for x in xs)) / n == pytest.approx(variance, rel=0.2)  #159 (line in Coconut source)



def test_any_monad():  #162 (line in Coconut source)
    # a pure generator, in State
    assert runStateGen_(mkStdGen(42), standard) == runStateGen_(mkStdGen(42), standard)  #164 (line in Coconut source)



def test_dirichlet():  #167 (line in Coconut source)
    xs = unIO((bind)(create, _coconut_partial(dirichlet, [1, 2, 3])))  #168 (line in Coconut source)
    assert len(xs) == 3  #169 (line in Coconut source)
    assert sum(xs) == pytest.approx(1)  #170 (line in Coconut source)



def test_permutations():  #173 (line in Coconut source)
    gen = unIO(create)  #174 (line in Coconut source)
    assert sorted(unIO(uniformPermutation(10, gen))) == list(range(10))  #175 (line in Coconut source)
    assert sorted(unIO(uniformShuffle("hello", gen))) == sorted("hello")  #176 (line in Coconut source)
    vec = unIO(thaw((1, 2, 3, 4)))  #177 (line in Coconut source)
    unIO(uniformShuffleM(vec, gen))  #178 (line in Coconut source)
    assert sorted(unIO(freeze(vec))) == [1, 2, 3, 4]  #179 (line in Coconut source)
    assert (len)({unIO(uniformPermutation(3, gen)) for _ in range(200)}) == 6  #180 (line in Coconut source)



def test_tables():  #183 (line in Coconut source)
    gen = unIO(create)  #184 (line in Coconut source)
    table = tableFromProbabilities([("a", 0.5), ("b", 0.0), ("c", 0.5)])  #185 (line in Coconut source)
    assert {unIO(genFromTable(table, gen)) for _ in range(50)} == {"a", "c"}  #186 (line in Coconut source)
    assert (  #187 (line in Coconut source)
        {unIO(genFromTable(tableFromIntWeights([("x", 2**32),]), gen)) for _ in range(5)}  #188 (line in Coconut source)
        == {"x"})  #189 (line in Coconut source)
    with pytest.raises(Exception, match="empty table"):  #191 (line in Coconut source)
        tableFromIntWeights([])  #192 (line in Coconut source)



def test_invalid_parameters():  #195 (line in Coconut source)
    gen = unIO(create)  #196 (line in Coconut source)
    actions = [  #197 (line in Coconut source)
        lambda: gamma(-1, 1, gen),  #198 (line in Coconut source)
        lambda: binomial(0, 0.5, gen),  #199 (line in Coconut source)
        lambda: binomial(1, 2, gen),  #200 (line in Coconut source)
        lambda: geometric0(0, gen),  #201 (line in Coconut source)
        lambda: categorical([], gen),  #202 (line in Coconut source)
        lambda: chiSquare(0, gen),  #203 (line in Coconut source)
        lambda: poisson(-1, gen),  #204 (line in Coconut source)
        lambda: uniformPermutation(-1, gen)]  #205 (line in Coconut source)
    assert all(((isinstance)(raised(action), Exception) for action in actions))  #207 (line in Coconut source)
