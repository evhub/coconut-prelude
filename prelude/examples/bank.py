#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x7b7b169d

# Compiled with Coconut version 3.4.0-post_dev75
# This file was compiled from ../../prelude-source/examples/bank.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Many threads that move money between accounts at once, with software
transactional memory: a transfer waits until there's enough money, and nobody
ever sees money that has left one account but not reached another.

    python -m prelude.examples.bank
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



if TYPE_CHECKING:  #9 (line in Coconut source)
    import typing as T  #9 (line in Coconut source)
else:  #9 (line in Coconut source)
    try:  #9 (line in Coconut source)
        T = _coconut.typing  #9 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #9 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #9 (line in Coconut source)

_coconut_star_import_0 = _coconut_star_import(_coconut.globals(), "prelude")  # NOQA (everything in the Prelude)  #11 (line in Coconut source)
from prelude import *  # NOQA (everything in the Prelude)  #11 (line in Coconut source)
_coconut_star_import_0.finish()  # NOQA (everything in the Prelude)  #11 (line in Coconut source)
from prelude.base.io import unsafePerformIO  #12 (line in Coconut source)
from prelude.Control.Concurrent.Async import mapConcurrently_  #13 (line in Coconut source)
from prelude.Control.Concurrent.Async import race_  #13 (line in Coconut source)
from prelude.Control.Concurrent.STM import STM  #14 (line in Coconut source)
from prelude.Control.Concurrent.STM import TVar  #14 (line in Coconut source)
from prelude.Control.Concurrent.STM import atomically  #14 (line in Coconut source)
from prelude.Control.Concurrent.STM import check  #14 (line in Coconut source)
from prelude.Control.Concurrent.STM import modifyTVar  #14 (line in Coconut source)
from prelude.Control.Concurrent.STM import newTVarIO  #14 (line in Coconut source)
from prelude.Control.Concurrent.STM import readTVar  #14 (line in Coconut source)
from prelude.Control.Monad import forever  #23 (line in Coconut source)
from prelude.Control.Monad import replicateM_  #23 (line in Coconut source)
from prelude.Control.Monad import unless  #23 (line in Coconut source)

if TYPE_CHECKING:  #25 (line in Coconut source)
    Account = _coconut.TypeAliasType("Account", 'TVar[int]')  # type: _coconut.typing.TypeAlias  #25 (line in Coconut source)
else:  #25 (line in Coconut source)
    Account = _coconut_type_alias('Account', 'TVar[int]', _coconut.globals())  #25 (line in Coconut source)



@do  #28 (line in Coconut source)
async def transfer(source: Account, target: Account, amount: int) -> STM[Unit]:  #29 (line in Coconut source)
    balance = await readTVar(source)  #30 (line in Coconut source)
    await check(balance >= amount)  # try again once the balance changes  #31 (line in Coconut source)
    await modifyTVar(source, (_coconut_complex_partial(_coconut_minus, {1: amount}, 2, ())))  #32 (line in Coconut source)
    return modifyTVar(target, (_coconut_complex_partial(_coconut.operator.add, {1: amount}, 2, ())))  #33 (line in Coconut source)



if not TYPE_CHECKING: _coconut_lazy_annotate_def(transfer)  #28 (line in Coconut source)


@do  #36 (line in Coconut source)
async def total(accounts: _coconut.typing.Sequence[Account]) -> STM[int]:  #37 (line in Coconut source)
    balances = await mapM(readTVar, accounts)  #38 (line in Coconut source)
    return pure(sum(balances))  #39 (line in Coconut source)



if not TYPE_CHECKING: _coconut_lazy_annotate_def(total)  #36 (line in Coconut source)


@do  #42 (line in Coconut source)
async def audit(accounts: _coconut.typing.Sequence[Account], expected: int) -> IO[Unit]:  #43 (line in Coconut source)
    now = await atomically(total(accounts))  #44 (line in Coconut source)
    return unless(now == expected, ioError(userError(f"the total is {now}")))  #45 (line in Coconut source)



if not TYPE_CHECKING: _coconut_lazy_annotate_def(audit)  #42 (line in Coconut source)


@do  #48 (line in Coconut source)
async def simulate(n: int, rounds: int) -> IO[T.List[int]]:  #49 (line in Coconut source)
    """
    n accounts in a circle, with a thread for each that keeps paying the next
    one, and another thread that keeps checking the total.
    """  #53 (line in Coconut source)
    # only the first account has any money, so the others have to wait for it
    accounts = await mapM(newTVarIO, [10,] + [0,] * (n - 1))  #55 (line in Coconut source)
    pay = lambda a, b: replicateM_(rounds, atomically(transfer(a, b, 10)))  #56 (line in Coconut source)
    payments = mapConcurrently_(id, map(pay, accounts, accounts[1:] + accounts[:1]))  #57 (line in Coconut source)
    await race_(forever(audit(accounts, 10)), payments)  #58 (line in Coconut source)
    return mapM(_coconut_forward_compose(readTVar, atomically), accounts)  #59 (line in Coconut source)



if not TYPE_CHECKING: _coconut_lazy_annotate_def(simulate)  #48 (line in Coconut source)


@do  #62 (line in Coconut source)
async def main() -> IO[Unit]:  #63 (line in Coconut source)
    balances = await simulate(5, 10)  #64 (line in Coconut source)
    return print(balances)  #65 (line in Coconut source)



if not TYPE_CHECKING: _coconut_lazy_annotate_def(main)  #62 (line in Coconut source)


if __name__ == "__main__":  #68 (line in Coconut source)
    unsafePerformIO(main())  #69 (line in Coconut source)
