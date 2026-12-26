#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x2516bce4

# Compiled with Coconut version 3.4.0-post_dev75
# This file was compiled from ../../prelude-source/examples/pendulum.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
A command that works out how strong gravity is, from how long pendulums of some
lengths took for ten swings.

    python -m prelude.examples.pendulum "25 cm, 10.1 s" "0.5 m, 14.1 s" "1 m, 20.2 s"

The model says how such measurements come about: a swing takes 2 pi sqrt(l / g),
and each time is off by about as much as whoever held the watch was slow, which
nobody is by less than a tenth of a second. A
random walk through what could explain the measurements says what g could be.
"""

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



if TYPE_CHECKING:  #13 (line in Coconut source)
    import typing as T  #13 (line in Coconut source)
else:  #13 (line in Coconut source)
    try:  #13 (line in Coconut source)
        T = _coconut.typing  #13 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #13 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #13 (line in Coconut source)

_coconut_star_import_0 = _coconut_star_import(_coconut.globals(), "prelude")  # NOQA (everything in the Prelude)  #15 (line in Coconut source)
from prelude import *  # NOQA (everything in the Prelude)  #15 (line in Coconut source)
_coconut_star_import_0.finish()  # NOQA (everything in the Prelude)  #15 (line in Coconut source)
from prelude import _coconut_op_U3c_U2a  #16 (line in Coconut source)
from prelude.base.io import unsafePerformIO  #17 (line in Coconut source)
from prelude.Control.Monad.Bayes import factor  #18 (line in Coconut source)
from prelude.Control.Monad.Bayes import gamma  #18 (line in Coconut source)
from prelude.Control.Monad.Bayes import mcmc  #18 (line in Coconut source)
from prelude.Control.Monad.Bayes import MCMCConfig  #18 (line in Coconut source)
from prelude.Control.Monad.Bayes import Measure  #18 (line in Coconut source)
from prelude.Control.Monad.Bayes import normalPdf  #18 (line in Coconut source)
from prelude.Control.Monad.Bayes import sampler  #18 (line in Coconut source)
from prelude.Control.Monad.Bayes import uniform  #18 (line in Coconut source)
from prelude.Numeric.Units.Dimensional import _coconut_op_U2f_U7e  #28 (line in Coconut source)
from prelude.Numeric.Units.Dimensional import Unit as UnitOf  #29 (line in Coconut source)
from prelude.Numeric.Units.Dimensional.Prelude import Acceleration  #30 (line in Coconut source)
from prelude.Numeric.Units.Dimensional.Prelude import centi  #30 (line in Coconut source)
from prelude.Numeric.Units.Dimensional.Prelude import Length  #30 (line in Coconut source)
from prelude.Numeric.Units.Dimensional.Prelude import meter  #30 (line in Coconut source)
from prelude.Numeric.Units.Dimensional.Prelude import milli  #30 (line in Coconut source)
from prelude.Numeric.Units.Dimensional.Prelude import minute  #30 (line in Coconut source)
from prelude.Numeric.Units.Dimensional.Prelude import second  #30 (line in Coconut source)
from prelude.Numeric.Units.Dimensional.Prelude import Time  #30 (line in Coconut source)
from prelude.Statistics.Sample import meanVarianceUnb  #40 (line in Coconut source)
from prelude.System.Environment import getArgs  #41 (line in Coconut source)
from prelude.System.Exit import die  #42 (line in Coconut source)
from prelude.Text.Megaparsec import choice  #43 (line in Coconut source)
from prelude.Text.Megaparsec import eof  #43 (line in Coconut source)
from prelude.Text.Megaparsec import errorBundlePretty  #43 (line in Coconut source)
from prelude.Text.Megaparsec import Parsec  #43 (line in Coconut source)
from prelude.Text.Megaparsec import runParser  #43 (line in Coconut source)
from prelude.Text.Megaparsec.Char import space  #44 (line in Coconut source)
from prelude.Text.Megaparsec.Char.Lexer import lexeme  #45 (line in Coconut source)
from prelude.Text.Megaparsec.Char.Lexer import scientific  #45 (line in Coconut source)
from prelude.Text.Megaparsec.Char.Lexer import symbol  #45 (line in Coconut source)

SWINGS = 10  #47 (line in Coconut source)

class Pendulum(_coconut.NamedTuple("Pendulum", [("length", 'Length[float]'), ("time", 'Time[float]')])):  #49 (line in Coconut source)
    __slots__ = ()  #49 (line in Coconut source)
    _coconut_is_data = True  #49 (line in Coconut source)
    __match_args__ = ('length', 'time')  #49 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #49 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #49 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #49 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #49 (line in Coconut source)
    def __eq__(self, other):  #49 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #49 (line in Coconut source)
    def __hash__(self):  #49 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #49 (line in Coconut source)
    if not TYPE_CHECKING:  #49 (line in Coconut source)
        length: Length[float]  #49 (line in Coconut source)
        time: Time[float]  #49 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #49 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #49 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #49 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #49 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #49 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (length, time,) = _coconut.data_field_getters(2)  #49 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #49 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('length', 'time'))  #49 (line in Coconut source)


@do  #52 (line in Coconut source)
async def quantity(units: T.Dict[str, UnitOf[T.Any]]) -> Parsec[T.Any]:  #53 (line in Coconut source)
    """A number and one of these units."""  #54 (line in Coconut source)
    number = await lexeme(space, scientific)  #55 (line in Coconut source)
    unit = await choice(  #56 (line in Coconut source)
        [fmap(const(unit), symbol(space, name)) for name, unit in units.items()])  #57 (line in Coconut source)
    return pure(float(number) * unit)  #59 (line in Coconut source)



if not TYPE_CHECKING: _coconut_lazy_annotate_def(quantity)  #52 (line in Coconut source)


@do  #62 (line in Coconut source)
async def pendulum() -> Parsec[Pendulum]:  #63 (line in Coconut source)
    await space  #64 (line in Coconut source)
    length = await quantity({"mm": milli(meter), "cm": centi(meter), "m": meter})  #65 (line in Coconut source)
    await symbol(space, ",")  #66 (line in Coconut source)
    time = await quantity({"min": minute, "s": second})  #67 (line in Coconut source)
    return (_coconut_op_U3c_U2a)(pure(Pendulum(length, time)), eof)  #68 (line in Coconut source)



if not TYPE_CHECKING: _coconut_lazy_annotate_def(pendulum)  #62 (line in Coconut source)


def swing(  #71 (line in Coconut source)
    length: Length[float],  #72 (line in Coconut source)
    g: Acceleration[float]  #73 (line in Coconut source)
    ) -> Time[float]:  #74 (line in Coconut source)
    return 2 * pi * sqrt(length / g)  #74 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(swing)  #71 (line in Coconut source)


@do  #77 (line in Coconut source)
async def gravity(measured: _coconut.typing.Sequence[Pendulum]) -> Measure[Acceleration[float]]:  #78 (line in Coconut source)
    """How strong gravity could be, which each measurement makes more or less likely."""  #79 (line in Coconut source)
    g = await uniform(0, 30) * meter / second**2  #80 (line in Coconut source)
    slow = 0.1 + await gamma(2, 0.1)  #81 (line in Coconut source)
    await mapM_(  #82 (line in Coconut source)
        lambda p: factor(  #83 (line in Coconut source)
            normalPdf((_coconut_op_U2f_U7e)(SWINGS * swing(p.length, g), second), slow, (_coconut_op_U2f_U7e)(p.time, second))),  #84 (line in Coconut source)
        measured)  #86 (line in Coconut source)
    return pure(g)  #88 (line in Coconut source)



if not TYPE_CHECKING: _coconut_lazy_annotate_def(gravity)  #77 (line in Coconut source)


@do  #91 (line in Coconut source)
async def report(measured: _coconut.typing.Sequence[Pendulum]) -> IO[Unit]:  #92 (line in Coconut source)
    found = await sampler(  #93 (line in Coconut source)
        mcmc(MCMCConfig(numMCMCSteps=6000, numBurnIn=1000), gravity(measured)))  #94 (line in Coconut source)
    unit = meter / second**2  #96 (line in Coconut source)
    mean, variance = meanVarianceUnb([(_coconut_op_U2f_U7e)(g, unit) for g in found])  #97 (line in Coconut source)
    return putStrLn(f"g is {mean:.2f} m/s^2, give or take {sqrt(variance):.2f}")  #98 (line in Coconut source)



if not TYPE_CHECKING: _coconut_lazy_annotate_def(report)  #91 (line in Coconut source)


@do  #101 (line in Coconut source)
async def main() -> IO[Unit]:  #102 (line in Coconut source)
    args = await getArgs  #103 (line in Coconut source)
    if not args:  #104 (line in Coconut source)
        return die('usage: pendulum "LENGTH, TIME FOR TEN SWINGS"...')  #105 (line in Coconut source)
    measured: Either[T.Any, _coconut.typing.Sequence[Pendulum]] = traverse(  #106 (line in Coconut source)
        _coconut_partial(runParser, pendulum(), "measurement"), args)  #107 (line in Coconut source)
    _coconut_case_match_to_0 = measured  #109 (line in Coconut source)
    _coconut_case_match_check_0 = False  # type: _coconut.bool  #110 (line in Coconut source)
    if TYPE_CHECKING:  #110 (line in Coconut source)
        _coconut_case_match_to_0_orig = _coconut_case_match_to_0  #110 (line in Coconut source)
        _coconut_match_set_name_err = _coconut_sentinel  #110 (line in Coconut source)
        err = _coconut_sentinel  #110 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_0, Left):  #110 (line in Coconut source)
        _coconut_match_temp_0 = _coconut_match_fields(_coconut_case_match_to_0, Left, 'Left', 1)  # type: _coconut_matched_fields  #110 (line in Coconut source)
        if _coconut_match_temp_0 is not None:  #110 (line in Coconut source)
            _coconut_match_set_name_err = _coconut_match_temp_0[0]  #110 (line in Coconut source)
            _coconut_case_match_check_0 = True  #110 (line in Coconut source)
    if _coconut_case_match_check_0:  #110 (line in Coconut source)
        err = _coconut_match_set_name_err  #110 (line in Coconut source)
    if _coconut_case_match_check_0 is True:  #110 (line in Coconut source)
        return die(errorBundlePretty(err))  #111 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #112 (line in Coconut source)
        if TYPE_CHECKING:  #112 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #112 (line in Coconut source)
            _coconut_match_set_name_pendulums = _coconut_sentinel  #112 (line in Coconut source)
            pendulums = _coconut_sentinel  #112 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_0, Right):  #112 (line in Coconut source)
            _coconut_match_temp_1 = _coconut_match_fields(_coconut_case_match_to_0, Right, 'Right', 1)  # type: _coconut_matched_fields  #112 (line in Coconut source)
            if _coconut_match_temp_1 is not None:  #112 (line in Coconut source)
                _coconut_match_set_name_pendulums = _coconut_match_temp_1[0]  #112 (line in Coconut source)
                _coconut_case_match_check_0 = True  #112 (line in Coconut source)
        if _coconut_case_match_check_0:  #112 (line in Coconut source)
            pendulums = _coconut_match_set_name_pendulums  #112 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #112 (line in Coconut source)
            return report(pendulums)  #113 (line in Coconut source)


    if _coconut_case_match_check_0 is False:  #109 (line in Coconut source)
        if TYPE_CHECKING:  #109 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #109 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_0, _coconut.unhandled_data_type(Left, 1)[0] or Left) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.unhandled_data_type(Right, 1)[0] or Right):  #109 (line in Coconut source)
                _coconut.match_already_handled()  #109 (line in Coconut source)
            else:  #109 (line in Coconut source)
                _coconut.match_must_be_total(_coconut_case_match_to_0)  #109 (line in Coconut source)
                _coconut.match_unhandled(_coconut_case_match_to_0)  #109 (line in Coconut source)
            try: assert not _coconut.isinstance(measured, (_coconut.unhandled_data_type(Left, 1)[0] or Left, _coconut.unhandled_data_type(Right, 1)[0] or Right))  #109 (line in Coconut source)
            finally: pass  #109 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(main)  #101 (line in Coconut source)


if __name__ == "__main__":  #116 (line in Coconut source)
    unsafePerformIO(main())  #117 (line in Coconut source)
